import argparse,getpass
from netmiko import ConnectHandler
p=argparse.ArgumentParser();p.add_argument('host');p.add_argument('username');p.add_argument('platform',choices=['cisco_ios','juniper_junos']);a=p.parse_args()
with ConnectHandler(host=a.host,username=a.username,password=getpass.getpass(),device_type=a.platform,ssh_strict=True,system_host_keys=True) as c:
    for cmd in (['show ip ospf neighbor','show interfaces'] if a.platform=='cisco_ios' else ['show ospf neighbor','show interfaces terse']): print(c.send_command(cmd))
