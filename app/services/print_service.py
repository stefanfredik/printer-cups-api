import cups
import os
from uuid import uuid4
from typing import Dict, Any


class PrintService:
    def __init__(self):
        self.conn = cups.Connection()
        self.jobs: Dict[str, Dict[str, Any]] = {}

    async def print_file(self, file_path: str, pages: str = "all") -> str:
        """
        Print a file and return the job ID
        Args:
            file_path: Path to the file to print
            pages: Page range to print (e.g. "1,3,5" or "2-4")
        Returns:
            str: Job ID for tracking the print job
        """
        try:
            # Get the default printer
            printers = self.conn.getPrinters()
            if not printers:
                raise Exception("No printers found")

            default_printer = self.conn.getDefault()
            if not default_printer:
                # If no default printer, use the first available printer
                default_printer = list(printers.keys())[0]

            # Set print options
            options = {}
            if pages != "all":
                options["page-ranges"] = pages

            # Submit the print job
            cups_job_id = self.conn.printFile(
                default_printer, file_path, os.path.basename(file_path), options
            )

            # Generate our internal job ID
            job_id = str(uuid4())

            # Store job information
            self.jobs[job_id] = {
                "file_path": file_path,
                "cups_job_id": cups_job_id,
                "printer": default_printer,
                "status": "pending",
                "pages": pages,
            }

            return job_id

        except Exception as e:
            raise Exception(f"Printing error: {str(e)}")

    def get_job_status(self, job_id: str) -> dict:
        """
        Get the status of a print job
        Args:
            job_id: The ID of the job to check
        Returns:
            dict: Job status information
        """
        if job_id not in self.jobs:
            raise Exception("Job not found")

        job_info = self.jobs[job_id]

        # Get current status from CUPS
        try:
            cups_jobs = self.conn.getJobs()
            cups_job_id = job_info["cups_job_id"]

            if cups_job_id in cups_jobs:
                current_job = cups_jobs[cups_job_id]
                # Map CUPS job state to our status
                state_map = {
                    cups.IPP_JOB_PENDING: "pending",
                    cups.IPP_JOB_HELD: "held",
                    cups.IPP_JOB_PROCESSING: "printing",
                    cups.IPP_JOB_STOPPED: "stopped",
                    cups.IPP_JOB_CANCELED: "canceled",
                    cups.IPP_JOB_ABORTED: "aborted",
                    cups.IPP_JOB_COMPLETED: "completed",
                }
                job_info["status"] = state_map.get(current_job["state"], "unknown")
            else:
                # If job is not in CUPS queue, assume it's completed
                job_info["status"] = "completed"

        except Exception as e:
            # If we can't get status from CUPS, return last known status
            pass

        return job_info

    def get_all_jobs(self) -> Dict[str, Dict[str, Any]]:
        """
        Get status of all jobs
        Returns:
            dict: Dictionary of all jobs and their status
        """
        # Update status for all jobs
        for job_id in self.jobs:
            self.get_job_status(job_id)
        return self.jobs
