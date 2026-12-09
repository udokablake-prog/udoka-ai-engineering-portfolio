# CountryVPN — Windows VPN prototype

**Status:** Personal prototype; complete source is not included in this repository yet.

## Purpose
A Python desktop application concept for managing a WireGuard-based VPN connection on Windows, with a country/server-selection concept and connection diagnostics.

## Work undertaken
- Python / Tkinter desktop-interface prototype.
- WireGuard tunnel configuration and key-based authentication workflow.
- IPv4 route setup and connectivity checks against an Alpine-based server environment.
- DNS, latency and connection diagnostics.
- Windows Filtering Platform (WFP) kill-switch concept to reduce unintended traffic outside the VPN tunnel.
- Tests of a Sweden/Stockholm AWS endpoint were part of the development history; private endpoint details are intentionally omitted.

## Observed engineering challenge
The VPN tunnel could connect while internet sharing through USB tethering or the Windows hotspot lost connectivity for connected devices. The exact root cause was not established in the available development notes. Investigation areas include WFP policy scope, Windows Internet Connection Sharing, forwarding, NAT, DNS and route selection. This is documented as an unresolved issue, not a claimed fix.

## Safety priorities
- Store private keys outside source control and restrict file permissions.
- Track only firewall filters owned by the application; never delete unrelated WFP filters.
- Record pre-change routing and adapter state so rollback is possible.
- Keep an explicit route to the VPN endpoint over the physical internet interface.
- Test DNS and IPv6 leak behaviour independently of simple tunnel connectivity.
- Preserve existing NAT, hotspot and Hyper-V configurations unless the user explicitly approves a change.

## Next verification
- [ ] Migrate the actual local source code.
- [ ] Remove credentials, private keys, endpoint secrets and local machine configuration.
- [ ] Reproduce the tethering/hotspot failure and isolate the responsible subsystem.
- [ ] Add tests for connect, disconnect, reconnect, route restoration and kill-switch behaviour.
- [ ] Document supported Windows versions and installation prerequisites.

This is a personal proof of concept, not a production VPN service or a claim of independently audited leak protection.
