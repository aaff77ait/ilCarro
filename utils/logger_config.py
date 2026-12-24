import logging

logger = logging.getLogger(__name__)


def configure_logger():
    # базовые настройки логирования
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
