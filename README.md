# Captial Greenspace - Edinburgh WebGIS 

An interactive web map for exploring carbon storage, environmental deprivation, environmental deprivation quartiles (Q1 - Q4), and poteneial tree-planting sites across Edinburgh's greenspaces.

# Project Overview

Urban trees and public greenspaces do more than add greenery-they store and help offset environmental pressures in neighborhoods that face higher deprivation. This project brings carbon stock and environmental deprivation data together on an interactive map so planners, community groups, and reviewers can explore where greenspace exists today, see where environmental need is highest, and sketch out potential planting plots.

The application is build as a self-contained single-page Webpage ('index.html') backed by static GeoJSON snapshots ('./data/carbon_quartiles.json' and .'

# Key UI Features & Capabilities 

Interactive Map & Zoning: Full-screen map of Edinburgh with public greenspaces highlighted in green, brownspaces in brown, and surrounding areas in neutral tones.

KPI Tracker: A top-screen progress counter tracking city-wide tree-planting progress toward the 1-million-tree goal. 

# Layer Toggling & Analysis
Layer 1 (Current Carbon Stock): Purple gradient choropleth highlighting high vs. low carbon storage.

Layer 2 (Environmental Deprivation Index): Visualizes local socioeconomic need to identify underserved neighborhoods.

Layer 3 (Proposed Planting Zones): A dual-color gradient heatmap highlighting high-priority intervention zones (e.g., high deprivation paired with low canopy cover).

Equity vs Carbon Slider: A 5-step priority weighting slider allowing users to dynamically shift between Prioritize Carbon Capture and Prioritize Social Equity. 



