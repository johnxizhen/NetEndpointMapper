from telemetry.modules import collector,parser,resolver
from telemetry.models import SwitchInventory
import asyncio



def update_switch_inventory():
    sw_collector = collector.SwitchCollector()
    nb_store_switches = collector.import_switch("Store Core Switch") + collector.import_switch("Store LAN Switch")
    store_switches = parser.parse_switch(nb_store_switches)
    store_switches = sw_collector.get_trunk(store_switches)
    resolver.update_switch_table(store_switches)


def refresh_arp_table():
    store_core_switches = list(SwitchInventory.objects.filter(role="Store Core Switch").values("location","name","ip"))
    arp_collector = collector.ArpMacCollector()
    raw_output = asyncio.run(arp_collector.get_arp(store_core_switches))
    parsed_objects = parser.parse_arp(raw_output)
    resolver.purge_refresh_arp_table(parsed_objects)


def refresh_mac_table():
    store_switches = list(SwitchInventory.objects.values("location","name","ip","trunk"))
    mac_collector = collector.ArpMacCollector()
    raw_output = asyncio.run(mac_collector.get_mac(store_switches))
    parsed_objects = parser.parse_mac(raw_output)
    resolver.purge_refresh_mac_table(parsed_objects)


def refresh_endpoint_table():
    resolver.purge_refresh_endpoint_table()





