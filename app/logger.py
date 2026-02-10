import logging
import os
import sys

os.makedirs("logs", exist_ok=True)

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/link_shortener.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )
