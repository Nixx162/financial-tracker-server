import logging

from application.app import create_app
from application.config import BaseConfig

# Setup logging first
# If any logging happens before basicConfig, Python sets up a default handler, and basicConfig does nothing after that
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

app, _ = create_app(BaseConfig)

if __name__ == "__main__":
    app.run(debug=True, port=8001)
