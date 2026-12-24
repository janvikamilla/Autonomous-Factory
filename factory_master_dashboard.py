
class FactoryMasterDashboard:

    def __init__(
        self,
        robot_monitor=None,
        machine_monitor=None,
        production_tracker=None,
        warehouse_manager=None,
        maintenance_scheduler=None
    ):
        self.robot_monitor = robot_monitor
        self.machine_monitor = machine_monitor
        self.production_tracker = production_tracker
        self.warehouse_manager = warehouse_manager
        self.maintenance_scheduler = maintenance_scheduler

    def show_section(self, title):
        print("\n" + "=" * 45)
        print(title)
        print("=" * 45)

    def show_robots(self):
        self.show_section("ROBOT FLEET STATUS")

        if self.robot_monitor:
            self.robot_monitor.show_robot_status()
        else:
            print("Robot monitoring unavailable.")

    def show_machines(self):
        self.show_section("MACHINE HEALTH")

        if self.machine_monitor:
            self.machine_monitor.show_machine_status()
        else:
            print("Machine monitoring unavailable.")

    def show_production(self):
        self.show_section("PRODUCTION STATUS")

        if self.production_tracker:
            self.production_tracker.show_report()
        else:
            print("Production tracking unavailable.")

    def show_warehouse(self):
        self.show_section("WAREHOUSE INVENTORY")

        if self.warehouse_manager:
            self.warehouse_manager.show_inventory()
        else:
            print("Warehouse management unavailable.")

    def show_maintenance(self):
        self.show_section("MAINTENANCE SCHEDULE")

        if self.maintenance_scheduler:
            self.maintenance_scheduler.show_schedule()
        else:
            print("Maintenance scheduling unavailable.")

    def show_dashboard(self):
        print("\n######## FACTORY MASTER DASHBOARD ########")

        self.show_robots()
        self.show_machines()
        self.show_production()
        self.show_warehouse()
        self.show_maintenance()

        print("\n######## DASHBOARD COMPLETE ########")


if __name__ == "__main__":
    from robot_monitor import RobotMonitor
    from machine_health_monitor import MachineHealthMonitor
    from production_tracker import ProductionTracker
    from warehouse_manager import WarehouseManager
    from machine_maintenance_scheduler import MachineMaintenanceScheduler

    robots = RobotMonitor()
    robots.register_robot("R01", (1, 1), 95)

    machines = MachineHealthMonitor()
    machines.register_machine("M01")
    machines.update_readings("M01", 45, 2)

    production = ProductionTracker(100)
    production.record_production(60)

    warehouse = WarehouseManager()
    warehouse.add_product("Steel", 100)

    maintenance = MachineMaintenanceScheduler(machines)

    dashboard = FactoryMasterDashboard(
        robots,
        machines,
        production,
        warehouse,
        maintenance
    )

    maintenance.check_machines()
    dashboard.show_dashboard()
    
