# Public repository publication checklist

- [ ] Inspect every file and commit for API keys, tokens, .env files and passwords.
- [ ] Exclude WireGuard private keys, peer configuration secrets, SSH keys and cloud credentials.
- [ ] Remove personal machine paths, sensitive IP addresses and private server identifiers.
- [ ] Check dependency licences and include third-party notices when required.
- [ ] Add actual application source only after review.
- [ ] Run the documented test suite from a clean environment and save the output.
- [ ] Label planned, implemented, tested and incomplete features separately.
- [ ] Review screenshots for personal information and network details.
- [ ] Confirm no accidental secrets remain in earlier Git commits.
