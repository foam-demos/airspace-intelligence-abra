# Geospatial Ingest Service

Python service that normalizes and indexes geospatial data from 100+ external feeds (FAA SWIM, ADS-B, weather APIs). Uses asyncio for concurrent ingestion and PostGIS for spatial indexing. Run with `python -m src.main` after configuring feed credentials.