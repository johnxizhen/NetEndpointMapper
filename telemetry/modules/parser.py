import re

    
def parse_switch(nb_switches):
    switches = []
    for switch in nb_switches:
        switch_attr = {}
        switch_attr["location"] = switch.location.name
        switch_attr["name"] = switch.name
        switch_attr["ip"] = switch.primary_ip4.address.replace('/24','')
        switch_attr["role"] = switch.role.name
        switch_attr["platform"] = switch.platform.name
        switch_attr["model"] =switch.device_type.model
        switches.append(switch_attr)
    return switches



def parse_arp(core_switches):
    ArpTable = []
    for core_switch in core_switches:
        lines = core_switch["arp"].splitlines()
        for line in lines:
            ip_match = re.search(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",line)
            mac_match = re.search(r"([0-9a-fA-F]{4}\.[0-9a-fA-F]{4}\.[0-9a-fA-F]{4})",line)
            vlan_match = re.search(r"Vlan(\d{1,4})",line)
            if ip_match and mac_match and vlan_match:
                ip = ip_match.group(0)
                mac = mac_match.group(0)
                vlan = vlan_match.group(1)
                location = core_switch["location"]                           
                ArpTable.append({"location":location,"ip":ip,"mac":mac,"vlan":vlan})
    return ArpTable

def parse_mac(switches):
    MacTable = []
    for switch in switches:
        if len(switch["mac"]) != 0:  
            lines = switch["mac"].splitlines()[1:]         
            for line in lines:
                mac_match = re.search(r"([0-9a-fA-F]{4}\.[0-9a-fA-F]{4}\.[0-9a-fA-F]{4})",line)
                vlan_match = re.search(r"^\s*(\d+)\s*[0-9a-fA-F]{4}\.",line)
                interface_match =  re.search(r"(?:Gi|G|Fa|Po)\d+(?:/\d+){0,2}",line)
                if mac_match and vlan_match and interface_match:
                    mac = mac_match.group(0) 
                    vlan = vlan_match.group(1)
                    int_name = interface_match.group(0)
                    sw_name = switch["name"]
                    location = switch["location"]
                    MacTable.append({"mac":mac,"vlan":vlan,"interface":int_name,"switch":sw_name,"location":location})
    return MacTable
