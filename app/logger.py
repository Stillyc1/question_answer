import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='app.log',
    filemode='w',
    encoding="utf-8",
)

api_logger = logging.getLogger('app.api')
repositories_logger = logging.getLogger('app.repositories')
services_logger = logging.getLogger('app.services')
