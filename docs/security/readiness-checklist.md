# Security & Production Readiness Checklist

- [ ] No private keys, tokens, `.tfstate`, or secrets committed to Git.
- [ ] SSH restricted via `admin_source_ip` in `greengrid-nsg`.
- [ ] VM uses key-based auth and system-assigned managed identity (`e9110ff3-1a1a-4b5e-a6ba-2ce622764b33`).
- [ ] Configuration (`APP_VERSION`, `FAIL_MODE`) injected via environment, not hardcoded.
- [ ] Backup/restore and rollback procedures verified in `evidence/`.