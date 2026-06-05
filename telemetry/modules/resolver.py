from django.db.models import OuterRef,Subquery
from telemetry.models import SwitchInventory,ArpTable,MacTable,WxcTable,DhcpTable,EndpointTable




    


def update_switch_table(switches):
    for switch in switches:
        SwitchInventory.objects.update_or_create (
            name = switch["name"],
            defaults={
                "location": switch["location"],
                "role": switch["role"],
                "ip": switch["ip"],
                "model": switch["model"],
                "platform": switch["platform"],
                "trunk": switch["trunk"]                
            }
        )



def purge_refresh_arp_table(objects):
    ArpTable.objects.all().delete()    
    arp_objects = []
    for obj in objects:
        arp_objects.append(
            ArpTable(
                location=obj["location"],
                ip=obj["ip"],
                mac=obj["mac"],
                vlan=obj["vlan"],
            )
        )
    ArpTable.objects.bulk_create(arp_objects)


def purge_refresh_mac_table(objects):  
    MacTable.objects.all().delete()  
    mac_objects = []
    for obj in objects:
        mac_objects.append(
            MacTable(
                location=obj["location"],
                switch = obj["switch"],
                interface = obj["interface"],
                mac=obj["mac"],
                vlan=obj["vlan"],                
            )
        )
    MacTable.objects.bulk_create(mac_objects)

def purge_refresh_endpoint_table():
    EndpointTable.objects.all().delete()
    subquery = ArpTable.objects.filter(
        mac=OuterRef("mac"),
        location=OuterRef("location"),
        vlan=OuterRef("vlan"),
    )

    queryset = MacTable.objects.annotate(
        ip=Subquery(subquery.values("ip")[:1]),
    ).filter(ip__isnull=False)

    for endpoint in queryset:
        EndpointTable.objects.update_or_create(
            ip = endpoint.ip,
            defaults={
                "location": endpoint.location,
                "mac": endpoint.mac,
                "vlan": endpoint.vlan,
                "switch": endpoint.switch,
                "interface": endpoint.interface,
            }
        )







