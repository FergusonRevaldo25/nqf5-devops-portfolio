### Issue 4: Permission denied when accessing system logs
**Observation:** Script works but shows "Permission denied" for `/var/log/chrony`, `/var/log/private`
**Root Cause:** System logs are owned by root, regular user can't modify them
**Solution (for production):** Run with sudo or create a dedicated log user
```bash
# Option 1: Run with sudo (for system logs)
sudo ./scripts/archiver.sh /var/log ./backup 7

# Option 2: Create dedicated log user
sudo useradd -r -s /bin/bash logrotator
sudo setfacl -R -m u:logrotator:rx /var/log

---

## ✅ Cron Is Configured Correctly

Your crontab entry:

**This will run daily at 2:00 AM** and log all output to `cron.log`.

---

## 🧪 Final Verification

Let's check that your archive was actually created:

```bash
# List backup contents
ls -lh ~/projects/log-archiver/backup/

# View what's inside the archive (without extracting)
tar -tzf ~/projects/log-archiver/backup/logs_archive_*.tar.gz | head -20

# Check file size details
du -sh ~/projects/log-archiver/backup/
