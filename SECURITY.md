# Security policy

This is a personal portfolio and prototype repository. Do not publish credentials, VPN private keys, SSH keys, API tokens, `.env` files, cloud access keys, endpoint secrets or private configuration.

If a credential is accidentally committed, treat it as exposed: revoke or rotate it at its provider first, then remove it from repository history as required. Deleting the file in a later commit does not invalidate a leaked secret.

CountryVPN can change routing and firewall state. PC Guardian and PC Agent can inspect processes and may offer user-directed process actions. Review code and preserve a recovery path before running system-level utilities.
