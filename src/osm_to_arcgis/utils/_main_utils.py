"""Useful utility functions for osm_to_arcgis."""

from ._logging import get_logger

# set up module-level logger
logger = get_logger("osm_to_arcgis.utils", level="DEBUG", add_stream_handler=False)
