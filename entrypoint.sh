#!/bin/bash
echo "10.10.9.100      sot.netops.ld.corp.local" >> /etc/hosts
python manage.py migrate || exit 1

exec "$@"