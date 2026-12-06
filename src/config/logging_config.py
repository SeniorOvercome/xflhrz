# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
# src/config/logging_config.py

import logging

def configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
