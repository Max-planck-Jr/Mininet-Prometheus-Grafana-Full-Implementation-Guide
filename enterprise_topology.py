#!/usr/bin/python3
from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import Controller
from mininet.cli import CLI
from mininet.link import TCLink

class EnterpriseTopo(Topo):
    def build(self):

        router = self.addHost('r0')
        soc = self.addHost('soc')

        u1 = self.addHost('u1')
        u2 = self.addHost('u2')

        dmz1 = self.addHost('dmz1')
        srv1 = self.addHost('srv1')

        s_lan = self.addSwitch('s1')
        s_dmz = self.addSwitch('s2')
        s_srv = self.addSwitch('s3')
        s_soc = self.addSwitch('s4')

        self.addLink(router, s_lan, cls=TCLink, bw=20)
        self.addLink(router, s_dmz, cls=TCLink, bw=10)
        self.addLink(router, s_srv, cls=TCLink, bw=10)
        self.addLink(router, s_soc, cls=TCLink, bw=10)

        self.addLink(u1, s_lan)
        self.addLink(u2, s_lan)
        self.addLink(dmz1, s_dmz)
        self.addLink(srv1, s_srv)
        self.addLink(soc, s_soc)

if __name__ == "__main__":
    topo = EnterpriseTopo()
    net = Mininet(topo=topo, controller=Controller, link=TCLink)
    net.start()
    print("*** Enterprise NSM Lab Started ***")
    CLI(net)
    net.stop()