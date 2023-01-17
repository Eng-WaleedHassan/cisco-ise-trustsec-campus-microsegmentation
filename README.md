# Cisco ISE & TrustSec Campus Micro-Segmentation

Zero-Trust wired & wireless campus access architecture using **Cisco Identity Services Engine (ISE)**, **IBNS 2.0 802.1X/MAB**, **Cisco TrustSec (SGT / SGACL)** micro-segmentation, **Catalyst 9300 IOS-XE** templates, and a **Python ISE ERS REST API posture auditor**.

## Architecture Overview

![Cisco ISE & TrustSec Architecture](docs/images/architecture.png)

## Deployment Workflow

![Cisco ISE Deployment Flow](docs/images/deployment-flow.png)

## Repository Contents

| Path | Description |
|---|---|
| `configs/catalyst-9300-ibns2-cts.cfg` | Complete Cisco IOS-XE IBNS 2.0 policy-map, RADIUS/CoA server group, Device-Tracking, and Cisco TrustSec (CTS) SGT enforcement config. |
| `policies/trustsec-sgt-sgacl-matrix.json` | Enterprise SGT tag assignments and East-West SGACL enforcement matrix (Employees, IT-Admins, IoT-Devices, Guests, Quarantine). |
| `automation/ise_endpoint_posture_audit.py` | Python auditor parsing ISE endpoint/session JSON exports or live ERS API responses to flag MAB fallbacks, failed 802.1X authentications, and unknown profiled devices. |
| `samples/ise_sessions_sample.json` | Realistic ISE active sessions JSON dataset for immediate offline testing of the Python auditor. |
| `runbooks/ise-monitor-to-closed-mode-sop.md` | Safe phased migration from Open -> Low-Impact -> Closed Mode without locking out printers or corporate laptops. |


## Practical Notes

- Keep Catalyst access ports in Monitor Mode for at least two full business weeks before enabling Closed Mode so silent printers, badge readers, and lab instruments are profiled cleanly into MAB policies.

## Real-World Enterprise Context (Saudi Arabia & Egypt)

Zero-Trust campus microsegmentation in Riyadh HQ / Cairo office using Cisco ISE 3.2+ IBNS 2.0 (802.1X/MAB) and TrustSec SGT/SGACL policies on Catalyst 9300 switches to isolate Corporate, Contractor, IoT, and Printer endpoints.

## Prerequisites & Target Environment

| Requirement | Specification |
|---|---|
| **Appliances** | Cisco ISE 3.2+ (PAN/MnT/PSN) integrated with AD DS & Two-Tier AD CS PKI |
| **Switches** | Cisco Catalyst 9300/9200 running IOS-XE 17.6+ with DNA Advantage license |
| **Automation** | Python 3.10+ with ISE ERS API credentials (`ERS Admin` role) |
| **Ports** | UDP 1812/1813 (RADIUS), UDP 3799 (CoA), TCP 9060 (ISE ERS API), TCP 636 (LDAPS) |

## Quick-Start Implementation Steps

1. **Clone & Review Parameters:**
   ```bash
   git clone https://github.com/Eng-WaleedHassan/cisco-ise-trustsec-campus-microsegmentation.git
   cd cisco-ise-trustsec-campus-microsegmentation
   ```
2. **Stage & Apply Network/Firewall Configurations:**
   Take a full configuration backup first, update site IPs/ASNs/PSKs in `configs/catalyst-9300-ibns2-cts.cfg`, and apply during the Friday 02:00–05:00 maintenance window.
3. **Execute Python Tooling / Audits:**
   ```bash
   python3 automation/ise_endpoint_posture_audit.py
   ```
4. **Import Policies, Queries & Dashboards:**
   Import `policies/trustsec-sgt-sgacl-matrix.json`, `samples/ise_sessions_sample.json` into Microsoft Sentinel / Defender XDR / Entra ID / Intune / Grafana and validate in Report-Only / Audit mode before enforcement.

## Post-Deployment Verification Commands

```bash
show authentication sessions interface Gi1/0/10 details
show cts role-based sgt-map all && show cts role-based permissions
Verify ISE Live Logs show Green AuthC/AuthZ with assigned SGT tag
```

## KSA & Egypt Multi-Site Topology & IP Plan

![cisco-ise-trustsec-campus-microsegmentation Topology](docs/images/topology-and-matrix.png)

## Enterprise IP Addressing & VLAN Allocation Plan (KSA & Egypt)

| Site / Segment | Subnet / CIDR | VLAN | Purpose & Security Zone |
|---|---|---|---|
| **Riyadh HQ — Core Servers & AD** | `10.10.10.0/24` | VLAN 10 | Domain Controllers, AD CS PKI, DNS/DHCP, Management |
| **Riyadh HQ — ERP & App Tier** | `10.10.20.0/24` | VLAN 20 | SQL Always On, VMware vCenter, ERP/SharePoint/RDS |
| **Riyadh HQ — Backup & Storage** | `10.10.30.0/24` | VLAN 30 | Veeam v12 Hardened Linux Immutable Repo, iSCSI/vSAN |
| **Cairo Operations / DR Site** | `10.20.10.0/24` | VLAN 10 | Cairo Local DC, Branch File Sync, Secondary Firewall |
| **Regional Branches (Jeddah/Dammam/Alex)** | `10.30.0.0/16` | VLAN 40 | Branch Users, POS/Kiosk, Branch Switching & Wi-Fi |
| **Azure UAE North Hub & Spokes** | `10.100.0.0/16` | Cloud VNet | GatewaySubnet, Azure Firewall, Private Endpoints, AVD |
| **Isolated OT / Medical IoT / Quarantine** | `10.90.0.0/24` | VLAN 90/999 | Zero-Trust Isolated Zone (No Direct Internet Egress) |


## Notion Workspace Integration

Import the bundled `notion/` folder (`notion/Notion-Project-Hub.md` + `notion/implementation-tasks.csv`) directly into **Notion** (*Settings → Import → Markdown & CSV*) for an interactive project hub and task board.

## Author, Services & Direct Contact

**Waleed Abdel Wanis Hassan Hassanin** — *Senior IT Infrastructure & Systems Engineer | Founder of ServaSpace*  
12+ years of hands-on enterprise experience across **Saudi Arabia (Riyadh — Council of Cooperative Societies, 2015–2024; Al Sabiqat Technical Consultant, 2024–Present)** and **Egypt (Cairo — Independent Senior Consultant & Founder of ServaSpace)**.

- **Personal CV & Portfolio Website:** [https://waleedhassan.servaspace.com](https://waleedhassan.servaspace.com) *(Official ATS Executive CV & PDF)*
- **Enterprise IT & Cloud Services:** [https://servaspace.com](https://servaspace.com)
- **WhatsApp (Primary):** [+20 103 7777 823](https://wa.me/201037777823)
- **WhatsApp (Secondary):** [+20 155 44 82 882](https://wa.me/201554482882)
- **LinkedIn:** [https://www.linkedin.com/in/Eng-WaleedHassan](https://www.linkedin.com/in/Eng-WaleedHassan)
- **GitHub:** [https://github.com/Eng-WaleedHassan](https://github.com/Eng-WaleedHassan)
- **Email:** [eng.waleedhassan12@gmail.com](mailto:eng.waleedhassan12@gmail.com)
- **Certifications:** Fortinet NSE 4 FortiOS (2026) | Microsoft SC-300, AZ-104, MD-102 (2026) | Cisco CCNP Enterprise | MCSE (Cloud, Productivity, SharePoint, Server) | MCSA | Veeam & VMware Enterprise Specialist
