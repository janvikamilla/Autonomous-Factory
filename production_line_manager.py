
class ProductionStation:
    def __init__(self, station_id, station_name):
        self.station_id = station_id
        self.station_name = station_name
        self.status = "Idle"
        self.current_job = None
        self.completed_jobs = 0

    def start_job(self, job_id):
        if self.status != "Idle":
            print(f"{self.station_name} is busy!")
            return False

        self.current_job = job_id
        self.status = "Working"

        print(
            f"Job {job_id} started at {self.station_name}."
        )
        return True

    def complete_job(self):
        if self.status != "Working":
            print("No active job to complete.")
            return False

        print(
            f"Job {self.current_job} completed at "
            f"{self.station_name}."
        )

        self.completed_jobs += 1
        self.current_job = None
        self.status = "Idle"

        return True


class ProductionLineManager:
    def __init__(self):
        self.stations = {}

    def add_station(self, station_id, station_name):
        if station_id in self.stations:
            print("Station already exists!")
            return

        self.stations[station_id] = ProductionStation(
            station_id, station_name
        )

        print(f"{station_name} registered.")

    def assign_job(self, station_id, job_id):
        station = self.stations.get(station_id)

        if station is None:
            print("Station not found!")
            return False

        return station.start_job(job_id)

    def complete_job(self, station_id):
        station = self.stations.get(station_id)

        if station is None:
            print("Station not found!")
            return False

        return station.complete_job()

    def show_production_report(self):
        print("\n===== PRODUCTION LINE REPORT =====")

        for station in self.stations.values():
            print(f"\nStation: {station.station_name}")
            print(f"Status: {station.status}")
            print(f"Current Job: {station.current_job}")
            print(f"Completed Jobs: {station.completed_jobs}")


if __name__ == "__main__":
    production = ProductionLineManager()

    production.add_station("S01", "Assembly Station")
    production.add_station("S02", "Packaging Station")

    production.assign_job("S01", "JOB-101")
    production.assign_job("S02", "JOB-102")

    production.complete_job("S01")

    production.show_production_report()
  
