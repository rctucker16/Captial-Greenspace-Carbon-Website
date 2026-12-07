# Put all citations here 

Code for creating tabs, w3 schools, https://www.w3schools.com/howto/howto_js_tabs.asp

# CGS Website — Technical & Methods Log (Appendix Notes)

## 1. System Architecture & Data Pipeline
* **Backend Framework:** Python 3 & Flask (`backend/app.py`) serving static frontend assets (`frontend/index.html`) and REST API endpoints (`/api/carbon-quartiles`, `/api/ed-quartiles`) on port `8000`.
* **Database Integration:** `python-oracledb` (`backend/db_queries.py`) querying University of Edinburgh Oracle schema `Student_ID` (`CGS_CARBON_QUARTILE`, `CGS_ED_QUARTILE`, `CGS_ENVDEP_RESULT`).
* **Spatial Join Strategy:** Attribute records (444 carbon greenspace rows; 588 environmental deprivation data zones) are retrieved dynamically from Oracle and matched by `fid` and `zone_code` to local `.geojson` boundary geometries to build GeoJSON `FeatureCollection` responses.
* **Raster Layer:** Above-ground carbon GeoTIFF (`AGC_20m_2m.tif`) served directly to the map interface.

---

## 2. Proposed Planting Zones Tab — Design & Spatial Logic
* **Independent Quartile Sliders (25% increments: `0%`, `25%`, `50%`, `75%`, `100% / All zones`):**
  * **Environmental Deprivation Slider:** Filters progressively from most deprived to least deprived zones (`0%` = none, `25%` = top 25% most deprived, `50%` = top 50%, `75%` = top 75%, `100%` = all zones).
  * **Carbon Storage Slider:** Filters progressively from lowest to highest existing carbon storage (`0%` = none, `25%` = lowest 25% carbon storage, `50%` = lowest 50%, `75%` = lowest 75%, `100%` = all greenspace zones).
* **Spatial Overlay (`Generate` Button):** Uses `turf.intersect()` (Turf.js) on the active filtered polygon layers to isolate overlapping priority areas where high environmental deprivation coincides with low existing carbon storage.
* **Interactive Plot Drawing & Multi-Plot Persistence:**
  * Users draw custom planting polygons onto a persistent Leaflet `FeatureGroup` (`userPlotsLayer`) so multiple candidate plots remain visible simultaneously.
  * **Drawing Scope Decision:**
  * **Planting Density Control:** Defaults to `50%` canopy/planting density unless manually adjusted; polygon fill color dynamically scales across a green gradient (`hsl(140, 55%, L%)`) to visually distinguish density levels.

---

## 3. Carbon Sequestration Estimation Formula
* **Equation:**
  $$\text{Carbon Storage Estimation (Mg C)} = 91\text{ Mg C ha}^{-1} \times \text{Area (ha)} \times \left(\frac{\text{Density (\%)}}{100}\right)$$
* **Area Calculation:** Computed dynamically in square meters from drawn polygon coordinates via `turf.area()` and converted to hectares ($\div 10{,}000$).
* **Website Footnote (`*`) Justification:**
  * *Placeholder to fill in:* `[Insert exact literature source, Woodland Carbon Code / UK forestry benchmark, or empirical plot reference justifying 91 Mg C/ha, along with assumptions on tree maturity/species mix].`

---

## 4. Software, Libraries & Code Attribution Log
| Component | Source / Library | URL / Reference | How Used in Project |
| :--- | :--- | :--- | :--- |
| **Web Mapping Engine** | Leaflet.js | https://leafletjs.com/ | Base map rendering, GeoJSON layer styling, popups, custom slider controls, and polygon layers. |
| **Client-Side Spatial Analysis** | Turf.js (`@turf/turf`) | https://turfjs.org/ | Polygon intersection (`turf.intersect`) for priority zones and geodesic area calculation (`turf.area`) for drawn plots. |
| **Polygon Drawing** | Leaflet.draw / Custom Leaflet Handler | https://github.com/Leaflet/Leaflet.draw | Interactive drawing of user planting plots on the map canvas. |
| **Database Driver** | `python-oracledb` | https://python-oracledb.readthedocs.io/ | Connecting Flask backend to Oracle database `GLRNLIVE_PRMY`. |
| **Web Server** | Flask | https://flask.palletsprojects.com/ | Routing frontend HTML/data files and JSON API endpoints. |
| **UI / Code Scaffolding** | Team Wireframes & AI Assistance (Gemini) | Conversation logs (Dec 2026) | Adapted slider UI structure, `L.control` slider boilerplate, and Turf.js intersection/carbon calculation helpers. |
| **91 Mg C/ha Coefficient** | Stubbings, M. / University of Edinburgh, 2026 | Result derived from: https://github.com/marcistubbings-cell/Lidar-processing | Carbon storage per hectare used in plot estimator (`*` Estimated from LiDAR data processing via a linear regression model of 17 field plots - based on a variation of tree species and ages). |

---

## 5. Change Log (Milestones)
* **2026-12-04:** Resolved Oracle connection and local GeoJSON boundary join in `backend/db_queries.py` (444/444 carbon features and 588/588 ED features verified via Flask API).
* **2026-12-05:** Designed dual quartile sliders, Turf.js intersection workflow, multi-plot density estimator (`91 Mg C/ha`), and appendix documentation structure.

* Google Gemini was used as a technical brainstorming and coding assistant while building the Capital Greenspace web application to help troubleshoot Oracle-to-GeoJSON data integration in db_queries.py, structure Leaflet and Turf.js interactions in index.html, and organize project notes. All spatial design decisions, data verification, code integration, testing, and final edits were carried out and reviewed by the author.
