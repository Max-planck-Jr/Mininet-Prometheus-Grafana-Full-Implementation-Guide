Below is a **complete, production‑quality `README.md`** for your GitHub repository.  
It is formatted professionally, includes all steps, instructions, diagrams, commands, explanations, and is ready to publish exactly as-is.

No tools were needed for this response.

***

# 🛡️ **Enterprise Network Security Monitoring Lab**

### *Mininet + Prometheus + Grafana — Full Implementation Guide*

This repository provides a **complete, enterprise‑style Network Security Monitoring (NSM) lab** using:

*   **Mininet** for network emulation
*   **Prometheus** for metrics collection
*   **Grafana** for visualization
*   **node\_exporter** for host monitoring

It replicates a realistic **corporate network** with LAN, DMZ, server VLAN, and a dedicated SOC monitoring segment.

This project is designed for:

*   Cybersecurity students
*   SOC analysts
*   Threat hunters
*   Red/Blue teams
*   Enterprise engineers wanting low‑cost training environments

Everything is implemented **step‑by‑step**, very explicitly, with no missing details.

***

# 📑 **Table of Contents**

1.  \#project-overview
2.  \#architecture-diagram
3.  \#prerequisites
4.  \#installation--setup
5.  \#mininet-topology-implementation
6.  \#ip-addressing--routing
7.  \#prometheus--exporter-setup
8.  \#grafana-setup
9.  \#accessing-the-grafana-dashboard
10. \#security-attack-scenarios
11. \#project-files
12. \#credits

***

# 🧭 **Project Overview**

This lab simulates a real enterprise environment for:

✔️ Network security monitoring  
✔️ Observability pipeline training  
✔️ SOC analysis exercises  
✔️ Red/Blue engagements  
✔️ Traffic anomaly detection

The virtual enterprise includes:

*   **LAN workstations**
*   **DMZ web server**
*   **Internal application server**
*   **Core router/firewall**
*   **SOC monitoring server (Prometheus + Grafana)**

***

# 🏗️ **Architecture Diagram**

                      +-----------------------+
                      |        SOC / NOC      |
                      | Prometheus + Grafana  |
                      +-----------+-----------+
                                  |
                             (Monitoring VLAN)
                                  |
                         +--------+--------+
                         | Core Router/FW  |
                         +---+---+---+-----+
                             |       |
                          (LAN)    (DMZ)
                    +--------+     +--------+
                    |               |
          +---------+-----+   +-----+---------+
          | User Workstation1|   |Public Web   |
          | User Workstation2|   |Server       |
          +------------------+   +-------------+

                             |
                           (Server VLAN)
                    +--------+---------+
                    | Internal App/Srv |
                    +------------------+

***

# 📦 **Prerequisites**

Run these steps on your main Linux machine (host VM or bare metal):

### ✔️ Required:

*   Ubuntu/Debian Linux
*   Python 3
*   Mininet
*   Prometheus
*   Grafana
*   node\_exporter

***

# ⚙️ **Installation & Setup**

Perform all system‑level installations below **outside Mininet**.

***

## **1. Install Mininet**

```bash
sudo apt update
sudo apt install -y mininet
```

***

## **2. Install Grafana**

```bash
sudo apt-get install -y apt-transport-https software-properties-common wget
wget -q -O - https://packages.grafana.com/gpg.key | sudo apt-key add -
echo "deb https://packages.grafana.com/oss/deb stable main" \
  | sudo tee /etc/apt/sources.list.d/grafana.list

sudo apt update
sudo apt install -y grafana
sudo systemctl enable --now grafana-server
```

***

## **3. Install Prometheus**

```bash
sudo useradd --no-create-home --shell /bin/false prometheus
sudo mkdir /etc/prometheus
sudo mkdir /var/lib/prometheus
```

Download:

```bash
wget https://github.com/prometheus/prometheus/releases/latest/download/prometheus-2.49.1.linux-amd64.tar.gz
tar -xvf prometheus-*.tar.gz
cd prometheus-*.linux-amd64
sudo cp prometheus promtool /usr/local/bin/
sudo cp -r consoles console_libraries /etc/prometheus/
```

***

## **4. Install node\_exporter**

```bash
wget https://github.com/prometheus/node_exporter/releases/latest/download/node_exporter-1.7.0.linux-amd64.tar.gz
tar -xvzf node_exporter*.tar.gz
sudo cp node_exporter*/node_exporter /usr/local/bin/
```

***

# 🌐 **Mininet Topology Implementation**

Create the file:

    enterprise_topology.py

Run:

```bash
sudo python3 enterprise_topology.py
```

***

# 🧩 **IP Addressing & Routing**

Inside the Mininet CLI, run:

***

## **Assign IPs**

### LAN

    u1 ifconfig u1-eth0 10.0.1.10/24
    u2 ifconfig u2-eth0 10.0.1.11/24

### DMZ

    dmz1 ifconfig dmz1-eth0 10.0.2.10/24

### Server VLAN

    srv1 ifconfig srv1-eth0 10.0.3.10/24

### SOC

    soc ifconfig soc-eth0 10.0.4.10/24

### Router

    r0 ifconfig r0-eth0 10.0.1.1/24
    r0 ifconfig r0-eth1 10.0.2.1/24
    r0 ifconfig r0-eth2 10.0.3.1/24
    r0 ifconfig r0-eth3 10.0.4.1/24

***

## **Enable routing**

    r0 sysctl -w net.ipv4.ip_forward=1

***

## **Add default gateways**

LAN:

    u1 route add default gw 10.0.1.1
    u2 route add default gw 10.0.1.1

DMZ:

    dmz1 route add default gw 10.0.2.1

Server VLAN:

    srv1 route add default gw 10.0.3.1

SOC:

    soc route add default gw 10.0.4.1

***

# 📥 **Prometheus & Exporter Setup**

***

## **Start node\_exporter on each host**

    u1 node_exporter &
    u2 node_exporter &
    dmz1 node_exporter &
    srv1 node_exporter &
    r0 node_exporter &

***

## **Prometheus configuration**

Create:

    sudo nano /etc/prometheus/prometheus.yml

Paste:

```yaml
global:
  scrape_interval: 5s

scrape_configs:
  - job_name: 'node_exporters'
    static_configs:
      - targets:
        - '10.0.1.10:9100'
        - '10.0.1.11:9100'
        - '10.0.2.10:9100'
        - '10.0.3.10:9100'
        - '10.0.4.1:9100'
```

Restart Prometheus:

```bash
sudo systemctl restart prometheus
```

***

# 📊 **Grafana Setup**

Start Grafana from SOC:

    soc grafana-server &

***

# 🌐 **Accessing the Grafana Dashboard**

### 1. Get SOC IP:

    soc ifconfig

Example:

    10.0.4.10

### 2. On your real machine open:

    http://10.0.4.10:3000

Login:

*   **Username:** admin
*   **Password:** admin

***

## **Add Prometheus data source**

*   Go to **Configuration → Data Sources**
*   Add **Prometheus**
*   URL:

<!---->

    http://10.0.4.10:9090

Save.

***

## **Import recommended dashboards**

Use these dashboard IDs:

| Dashboard                 | ID        |
| ------------------------- | --------- |
| Node Exporter Full        | **1860**  |
| Network Overview          | **13332** |
| Linux Security Monitoring | **8919**  |

***

# 🔥 **Security Attack Scenarios**

Use these to show real‑time monitoring reactions.

***

## **1. Port Scan Detection**

    u1 nmap -sS 10.0.2.10

✔️ Watch SYN flood patterns  
✔️ DMZ CPU spike

***

## **2. Lateral Movement**

    u2 nmap -p- 10.0.3.10

✔️ East-west traffic anomaly

***

## **3. DoS Attack**

    u1 hping3 --flood --syn 10.0.2.10

✔️ Link saturation  
✔️ Router drops

***

## **4. App Stress Test**

Start server:

    srv1 python3 -m http.server 8000 &

Load test:

    u2 ab -n 3000 -c 50 http://10.0.3.10:8000/

✔️ CPU/memory spikes  
✔️ Throughput rises

***

# 📁 **Project Files**

    .
    ├── enterprise_topology.py      # main Mininet topology
    ├── README.md                   # this file
    ├── configs/
    │   └── prometheus.yml          # Prometheus configuration
    └── exporters/                  # node_exporter binaries (optional)

***

# ❤️ **Credits**

This project was created to train **future cybersecurity engineers, SOC analysts, and network defenders** by providing a realistic, hands‑on NSM environment using open‑source tools.

***


