# Automation utilities

## Project backup
`backup_project.py` creates a timestamped ZIP archive, skips common dependency/cache/build directories, and retains the newest N backups.

```bash
python backup_project.py ./my-project --destination ./backups --keep 10
```

Review exclusions before using it: folders such as `assets` or `data` are intentionally not excluded by default. Keep backups on a separate drive/cloud location for disaster recovery.
