from celery import shared_task
from telemetry.modules import orchestrator



@shared_task
def run_update_switch_inventory():
    return orchestrator.update_switch_inventory()

@shared_task
def run_refresh_arp_table():
    return orchestrator.refresh_arp_table()

@shared_task
def run_refresh_mac_table():
    return orchestrator.refresh_mac_table()

@shared_task
def run_refresh_endpoint_table():
    return orchestrator.refresh_endpoint_table()



        

