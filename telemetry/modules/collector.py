import os,re
from pynautobot import api
import asyncio,asyncssh


class AsyncFunc():

    def __init__(self):
        self.ssh_user = os.environ.get("CISCO_SA_USERNAME")
        self.ssh_pass = os.environ.get("CISCO_SA_PASSWORD")
        self.ssh_kex_algs = '+diffie-hellman-group1-sha1'
        self.ssh_encryption_algs = '+aes128-cbc'
        self.ssh_mac_algs = '+hmac-sha1'

    async def run_client(self,host,cmd):
        async with asyncssh.connect(host,username=self.ssh_user,password=self.ssh_pass,known_hosts=None,kex_algs=self.ssh_kex_algs,encryption_algs=self.ssh_encryption_algs,mac_algs=self.ssh_mac_algs) as conn:
            try:
                result = await conn.run(cmd, check=True)
                return result
            except asyncssh.PermissionDenied:
                return {"host": host, "error": "auth"}
            except asyncio.TimeoutError:
                return {"host": host, "error": "timeout"}
            except Exception as e:
                return {"host": host, "error": str(e)}




class SwitchCollector(AsyncFunc):

    def __init__(self):
        super().__init__()
        self.nb_api_token = os.environ.get("NB_API_TOKEN")
        self.nb_url= os.environ.get("NB_URL")
        self.cmd = "show int trunk | include trunking      999"


    def import_switch(self, role):
        self.role = role
        nautobot = api(self.nb_url,self.nb_api_token)
        if self.role == "Store Core Switch":
            self.nb_switches = nautobot.dcim.devices.filter(role="Store Core Switch",name__nic="CORESW2",tenant="London Drugs",status="Active")
        elif self.role == "Store LAN Switch":
            self.nb_switches = nautobot.dcim.devices.filter(role="Store LAN Switch",tenant="London Drugs",status="Active",location__n="Offsite Storage Facility - 254")
        return self.nb_switches


    async def get_trunk(self, switches):
        tasks = []
        succeeded_switches = []
        cmd = self.cmd
        for switch in switches:
            ip = switch["ip"]
            tasks.append(self.run_client(ip,cmd))
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for i, result in enumerate(results):
            task = f'Task {i+1} to host {switches[i]}'
            if isinstance(result,Exception):
                print(f'{task} failed: {result}')
            elif result.exit_status != 0:
                print(f'{task} exited with status {result.exit_status}:')
                print(result.stderr,end='')
            else:
                print(f'{task} succeed')
                output = result.stdout
                trunk = re.findall(r"^((?:Po\d+|G(?:i)?\d+(?:/\d+){1,2}))",output,re.M)
                trunk = "_|".join(trunk) + "_"
                switches[i]["trunk"] = trunk
                succeeded_switches.append(switches[i])
        return succeeded_switches





class ArpMacCollector(AsyncFunc):

    def __init__(self):
        super().__init__()
        self.cmd_obj = {"get_arp_table" : "show arp | exclude Protocol|Incomplete",
                        "get_mac_table" : "show mac address-table dynamic | exclude Mac|CPU|-|Vl1|" }



    async def get_arp(self, core_switches):
        tasks = []
        succeeded_switches = []
        cmd = self.cmd_obj["get_arp_table"]       
        for core_switch in core_switches:
            ip = core_switch["ip"]
            tasks.append(self.run_client(ip,cmd))
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for i, result in enumerate(results):
            task = f'Task {i+1} to host {core_switches[i]}'
            if isinstance(result,Exception):
                print(f'{task} failed: {result}')
            elif result.exit_status != 0:
                print(f'{task} exited with status {result.exit_status}:')
                print(result.stderr,end='')
            else:
                print(f'{task} succeed')
                core_switches[i]["arp"] = result.stdout
                succeeded_switches.append(core_switches[i])
        return succeeded_switches





    async def get_mac(self, switches):
        tasks = []
        succeeded_switches = []
        for switch in switches:
            ip = switch["ip"]
            cmd = self.cmd_obj["get_mac_table"] + switch["trunk"]
            tasks.append(self.run_client(ip,cmd))
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for i, result in enumerate(results):
            task = f'Task {i+1} to host {switches[i]}'
            if isinstance(result,Exception):
                print(f'{task} failed: {result}')
            elif result.exit_status != 0:
                print(f'{task} exited with status {result.exit_status}:')
                print(result.stderr,end='')
            else:
                print(f'{task} succeed')
                output = result.stdout
                switches[i]["mac"] =  output
                succeeded_switches.append(switches[i])
        return  succeeded_switches   






    

    

    

    
        

