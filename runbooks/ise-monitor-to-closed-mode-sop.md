# Cisco ISE Phased Rollout SOP (Monitor -> Closed Mode)

1. **Monitor Mode (2–4 Weeks)**: Enable `authentication open` on access ports; collect 100% of endpoint MACs, certificates, and profiler signatures without dropping traffic.
2. **Low-Impact Mode (2 Weeks)**: Apply Pre-Auth ACL permitting only DHCP/DNS/AD/PKI before authentication.
3. **Closed Mode**: Remove `authentication open`, verify `CRITICAL_AUTH_VLAN` survives simulated PSN outage, and enforce SGT/SGACL matrix.
