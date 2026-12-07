# Capital Greenspace Website

An interactive web map for exploring carbon storage, environmental deprivation, environmental deprivation quartiles (Q1 - Q4), and poteneial tree-planting sites across Edinburgh's greenspaces.

## Project Overview

Urban trees and public greenspaces do more than add greenery-they store and help offset environmental pressures in neighborhoods that face higher deprivation. This project brings carbon stock and environmental deprivation data together on an interactive map so planners, community groups, and reviewers can explore where greenspace exists today, see where environmental need is highest, and sketch out potential planting plots.

The application is build as a self-contained single-page Webpage ('index.html') backed by static GeoJSON snapshots ('./data/carbon_quartiles.json' and .'/data/ed_quartiles.json'), allowing it to run on a local web server without needing a live database connection.

## Features 

-**Four Workspace Views**: Move between **Home**, **Proposed Planting Zones**, **Environmental Deprivation**, and **Carbon Stock** from the left sidebar or home cards.

-**Carbon Stock Exploration**: View above ground carbon patterns alongside four carbon quartile classes ('Q1' lowest to 'Q4' highest).

-**Environmental Deprivation**: Inspect neighborhood deprivation across four quartile tiers ('Q1' highest deprivation to 'Q4' lowest).

-**Proposed Planting Zones Planner**: Filter deprivation and carbon quartiles with sliders, find overlapping priority areas with Turf.js, draw and name custom planting polygons, and estimate carbon storage ('91 Mg C/ha x Area (ha) x Density (%)').

-**Automatic Static Fallback**: Queries '/api



