# API endpoints (e.g., /api/greenspaces)

from fastapi import APIRouter, HTTPException
from typing import List
from models import GreenspaceBase, GreenspaceResponse
from db_queries import (
    fetch_greenspace_carbon_metrics,
    fetch_ground_plots_geojson,
    fetch_deprivation_zones_geojson,
)

# Initialize the APIRouter
router = APIRouter(
    prefix="/api/greenspaces",
    tags=["Greenspaces & Carbon Metrics"]
)


@router.get("/", response_model=GreenspaceResponse)
def get_all_greenspaces():
    """Retrieve all Edinburgh greenspaces joined with their carbon stock results and environmental deprivation metrics."""
    try:
        data = fetch_greenspace_carbon_metrics()
        return {
            "status": "success",
            "count": len(data),
            "data": data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


# --- NEW: Ground plots GeoJSON (17 points) ---
@router.get("/plots/geojson")
def get_ground_plots_geojson():
    """Return the 17 ground-truth biomass/carbon field plots as a GeoJSON FeatureCollection."""
    try:
        return fetch_ground_plots_geojson()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching plot GeoJSON: {str(e)}")


# --- NEW: Environmental deprivation GeoJSON (Data Zones) ---
@router.get("/deprivation/geojson")
def get_deprivation_geojson():
    """Return Scottish Data Zone environmental deprivation polygons as a GeoJSON FeatureCollection."""
    try:
        return fetch_deprivation_zones_geojson()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching deprivation GeoJSON: {str(e)}")


# Keep dynamic /{greenspace_id} route LAST so it doesn't intercept /plots/geojson or /deprivation/geojson
@router.get("/{greenspace_id}", response_model=GreenspaceBase)
def get_greenspace_by_id(greenspace_id: str):
    """Retrieve metrics for a single specific greenspace by its ID."""
    try:
        data = fetch_greenspace_carbon_metrics()
        match = next((item for item in data if item["greenspace_id"] == greenspace_id), None)

        if not match:
            raise HTTPException(status_code=404, detail=f"Greenspace with ID '{greenspace_id}' not found.")

        return match
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
