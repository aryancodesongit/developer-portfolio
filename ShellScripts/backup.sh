#!/bin/bash
# Q2: Backup Script

SOURCE="Linux"
DEST="Backup_$(date +%Y-%m-%d_%H-%M-%S)"

echo "Backup start ho raha hai..."
mkdir -p "$DEST"
cp -r "$SOURCE" "$DEST/"
echo "Backup ho gaya: $DEST"
ls -lh "$DEST"
