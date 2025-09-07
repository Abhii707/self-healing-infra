# self_healing_test.sh
@"
#!/bin/bash

echo 'Starting Prometheus...'
sudo systemctl start prometheus
sudo systemctl status prometheus

echo 'Starting Alertmanager...'
sudo systemctl start alertmanager
sudo systemctl status alertmanager

echo 'Starting Flask webhook...'
python3 webhook/webhook.py &
"@ | Out-File -Encoding utf8 scripts\self_healing_test.sh
