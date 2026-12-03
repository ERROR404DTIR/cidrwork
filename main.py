#!/usr/bin/env python3
"""Offline IPv4/IPv6 CIDR planning utilities."""
import argparse, ipaddress, json, sys

def describe(value):
    net=ipaddress.ip_network(value, strict=False)
    if net.version==4 and net.prefixlen<=30:
        first,last=str(net.network_address+1),str(net.broadcast_address-1)
        usable=net.num_addresses-2
    else:
        first,last=str(net.network_address),str(net.broadcast_address)
        usable=net.num_addresses
    return {"network":str(net),"version":net.version,"prefix":net.prefixlen,"netmask":str(net.netmask),"wildcard":str(net.hostmask),"first_address":str(net.network_address),"last_address":str(net.broadcast_address),"first_usable":first,"last_usable":last,"addresses":net.num_addresses,"usable_addresses":usable}

def split_network(value,new_prefix):
    net=ipaddress.ip_network(value,strict=False)
    if not net.prefixlen<=new_prefix<=net.max_prefixlen: raise ValueError(f"new prefix must be between {net.prefixlen} and {net.max_prefixlen}")
    return [str(part) for part in net.subnets(new_prefix=new_prefix)]

def overlaps(values):
    nets=[ipaddress.ip_network(v,strict=False) for v in values]; found=[]
    for i,left in enumerate(nets):
        for right in nets[i+1:]:
            if left.version==right.version and left.overlaps(right): found.append((str(left),str(right)))
    return found

def main(argv=None):
    p=argparse.ArgumentParser(description="Offline IPv4/IPv6 CIDR planner"); s=p.add_subparsers(dest="command",required=True)
    a=s.add_parser("info"); a.add_argument("network")
    b=s.add_parser("split"); b.add_argument("network"); b.add_argument("new_prefix",type=int)
    c=s.add_parser("overlap"); c.add_argument("networks",nargs="+")
    x=p.parse_args(argv)
    try:
        result=describe(x.network) if x.command=="info" else split_network(x.network,x.new_prefix) if x.command=="split" else [{"left":a,"right":b} for a,b in overlaps(x.networks)]
        print(json.dumps(result,indent=2)); return 0
    except ValueError as e: print(f"cidrwork: {e}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
