#!/bin/bash

# ============================================
# Automated Log Archiver
# NQF 5 Systems Development Portfolio Project
# ============================================

# Configuration
LOG_SOURCE_DIR="$1"
BACKUP_DIR="$2"
RETENTION_DAYS="${3:-7}"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Show usage
usage() {
    echo "Usage: $0 <log_source_directory> <backup_directory> [retention_days]"
    echo "Example: $0 /var/log ./backup 7"
    exit 1
}

# Check arguments
if [ -z "$LOG_SOURCE_DIR" ] || [ -z "$BACKUP_DIR" ]; then
    echo -e "${RED}Error: Missing required arguments${NC}"
    usage
fi

# Check source directory
if [ ! -d "$LOG_SOURCE_DIR" ]; then
    echo -e "${RED}Error: Source directory '$LOG_SOURCE_DIR' does not exist${NC}"
    exit 1
fi

# Create backup directory if needed
if [ ! -d "$BACKUP_DIR" ]; then
    echo -e "${YELLOW}Backup directory doesn't exist. Creating...${NC}"
    mkdir -p "$BACKUP_DIR"
fi

# Generate timestamp and archive name
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
ARCHIVE_NAME="logs_archive_${TIMESTAMP}.tar.gz"
ARCHIVE_PATH="${BACKUP_DIR}/${ARCHIVE_NAME}"

echo -e "${GREEN}[$(date '+%Y-%m-%d %H:%M:%S')] Starting log archiving...${NC}"

# Find all .log files
LOG_FILES=$(find "$LOG_SOURCE_DIR" -name "*.log" -type f 2>/dev/null)

if [ -z "$LOG_FILES" ]; then
    echo -e "${YELLOW}Warning: No .log files found in $LOG_SOURCE_DIR${NC}"
    exit 0
fi

# Count and compress
FILE_COUNT=$(echo "$LOG_FILES" | wc -l)
echo -e "Found ${FILE_COUNT} log file(s). Compressing..."

tar -czf "$ARCHIVE_PATH" -C "$LOG_SOURCE_DIR" $(find "$LOG_SOURCE_DIR" -name "*.log" -printf "%P\n") 2>/dev/null

if [ $? -eq 0 ]; then
    FILE_SIZE=$(du -h "$ARCHIVE_PATH" | cut -f1)
    echo -e "${GREEN}✓ Archive created: $ARCHIVE_NAME (Size: $FILE_SIZE)${NC}"
    echo -e "✓ Archive saved to: $ARCHIVE_PATH"
else
    echo -e "${RED}✗ Failed to create archive${NC}"
    exit 1
fi

# Delete old logs
if [ "$RETENTION_DAYS" -gt 0 ]; then
    echo -e "Cleaning up log files older than ${RETENTION_DAYS} days..."
    find "$LOG_SOURCE_DIR" -name "*.log" -type f -mtime +$RETENTION_DAYS -delete
    echo -e "${GREEN}✓ Old logs removed${NC}"
fi

# Clean old archives (older than 30 days)
find "$BACKUP_DIR" -name "logs_archive_*.tar.gz" -type f -mtime +30 -delete 2>/dev/null

echo -e "${GREEN}[$(date '+%Y-%m-%d %H:%M:%S')] Log archiving completed successfully${NC}"
echo "============================================"
