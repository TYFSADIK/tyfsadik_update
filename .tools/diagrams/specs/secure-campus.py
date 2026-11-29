from svgdiagram import Bars, Flow, Sequence, Stack, Timeline

PAGE = "work/defence/national-defence-secure-campus.html"

topology = (
    Flow("ndsc-topology", "Three buildings, two cores",
         "A simulated internet on top. Two core firewalls share every gateway address with VRRP and form one "
         "STP domain. Each building switch has an uplink to each core; STP blocks the core-b uplink until it is "
         "needed. The server room in building 1 holds campus-ops, its database, RADIUS and Wazuh.", cols=3)
    .node("net", "Simulated internet", "public web and DNS, VPN users' home networks", at=(0, 0), span=3, color="grey")
    .node("ca", "core-a (active)", "nftables, VRRP, DHCP, WireGuard, Suricata", at=(1, 0), color="orange")
    .node("srv", "B1 server room", "campus-ops, PostgreSQL, radius-1, Wazuh", at=(1, 1), color="purple")
    .node("cb", "core-b (standby)", "same configuration, takes over in 9 s", at=(1, 2), color="orange")
    .group("B1 Headquarters and CIS", rows=(2, 3), cols=(0, 0), color="green")
    .node("s1", "sw-b1", "802.1X, MAB, guest lobby port", at=(2, 0), color="green")
    .node("e1", "staff, admin, door, camera, air handler", "plus a visitor", at=(3, 0), color="green")
    .group("B2 Secure Operations", rows=(2, 3), cols=(1, 1), color="blue")
    .node("s2", "sw-b2", "802.1X, MAB, BPDU guard", at=(2, 1), color="blue")
    .node("e2", "operations, secure-room door, camera", "radius-2 and the backup store", at=(3, 1), color="blue")
    .group("B3 Support", rows=(2, 3), cols=(2, 2), color="cyan")
    .node("s3", "sw-b3", "802.1X, MAB, isolated device ports", at=(2, 2), color="cyan")
    .node("e3", "clinic, lab, fridge, meter, generator", "magazine and plant doors", at=(3, 2), color="cyan")
    .edge("ca", "net").edge("cb", "net").edge("srv", "ca")
    .edge("s1", "ca").edge("s2", "ca").edge("s3", "ca")
    .edge("e1", "s1").edge("e2", "s2").edge("e3", "s3")
)

nac = (
    Sequence("ndsc-nac", "Plugging in: 802.1X and MAB",
             "hostapd on the switch port speaks 802.1X; the NAC agent relays RADIUS to whichever server answers, reads "
             "the VLAN from the Accept and moves the port before the reply reaches hostapd. A device that never "
             "speaks 802.1X is checked by its MAC address, bound to its switch port.",
             [("ep", "Endpoint", "grey"), ("ha", "hostapd (port)", "green"), ("nac", "NAC agent", "orange"),
              ("r1", "radius-1 (B1)", "purple"), ("r2", "radius-2 (B2)", "blue")])
    .note("port starts in quarantine (VLAN 999)", over=("ep", "ha"))
    .msg("ep", "ha", "EAP-PEAP, campus CA checked")
    .msg("ha", "nac", "RADIUS Access-Request")
    .msg("nac", "r1", "relay unchanged")
    .msg("r1", "nac", "Accept, VLAN of the department", dashed=True)
    .msg("nac", "nac", "move the port into that VLAN")
    .msg("nac", "ha", "Accept passed on", dashed=True)
    .msg("ha", "ep", "EAP-Success; DHCP in the new VLAN", dashed=True)
    .note("radius-1 silent: the agent asks radius-2 (4 s)", over=("nac", "r2"))
)

response = (
    Sequence("ndsc-response", "A compromised door controller, caught",
             "The door controller scans the server VLAN. Suricata on the core flags it, Wazuh raises a level 10 alert, "
             "both cores drop the address, and campus-ops opens an incident with a P1 work order. The door keeps "
             "deciding from its cached list and queues its events.",
             [("door", "Door controller", "red"), ("core", "Core (Suricata)", "orange"), ("wz", "Wazuh", "purple"),
              ("ops", "campus-ops", "green")])
    .msg("door", "core", "SYN to admin and database ports")
    .msg("core", "wz", "eve.json alert, 0.08 s")
    .msg("wz", "core", "active response: quarantine on both cores, 1.8 s")
    .msg("wz", "ops", "incident and P1 work order, 2.2 s")
    .note("badge swipes still decided at the door, queued", over=("door", "core"))
    .msg("door", "ops", "queue delivered after release", dashed=True)
)

layers = (
    Stack("ndsc-layers", "One system, five layers",
          "Every layer is rendered from one campus file and configured by the same Ansible run.")
    .layer("Access", ["802.1X PEAP\nper person", "MAB bound\nto the port", "Quarantine and\nguest fallback"], "green")
    .layer("Network", ["14 VLANs\nper-building devices", "VRRP + STP\ntwo cores", "WireGuard\nthree groups"], "orange")
    .layer("Policy", ["nftables\ndefault deny", "OPNsense config\nsame policy", "Drop logs\nto JSON"], "cyan")
    .layer("Detection", ["Suricata\ncampus rules", "Wazuh\ncorrelation", "Active response\nboth cores"], "purple")
    .layer("Facilities", ["Assets, zones\n9 profiles", "Doors and\ntwo-person rule", "Work orders,\ninspections", "Audit chain,\nbackups"], "blue")
)

outages = (
    Bars("ndsc-outages", "Longest outage per failure (s)",
         "Longest run of failed probes seen by endpoints probing every 0.2 s, final rehearsal run.", unit="s", max_value=30)
    .bar("core-a power loss", 8.8, "every building", "yellow")
    .bar("core-a power loss, VPN user", 15.3, "WireGuard re-handshake", "orange")
    .bar("core-a returns (preempt)", 8.0, "6 to 8 s", "yellow")
    .bar("building uplink cut", 8.0, "802.1D STP", "yellow")
    .bar("campus-ops database dropped", 4.7, "restored from building 2", "green")
    .bar("firewall wiped", 26.7, "Ansible restore", "orange")
)

timeline = (
    Timeline("ndsc-timeline", "Build status",
             "The code and the rehearsal are done and measured; the Proxmox build and the OPNsense core come next.")
    .phase("Code", "render, NAC agent, campus-ops; 31 tests", "done")
    .phase("Rehearsal", "30 nodes, 110 of 110 checks", "done")
    .phase("Proxmox build", "LXC per node, one bridge per link", "next")
    .phase("OPNsense core", "CARP pair, same policy", "next")
    .phase("Real hardware", "a managed switch and a door reader", "next")
)

DIAGRAMS = [topology, layers, nac, response, outages, timeline]
