<div align="center">

<img src="docs/assets/banner.svg" alt="Canada Open Data: public data from every level of government, verified link by link" width="100%">

### A curated, verifiable catalogue of Canadian public data

Portals, live APIs and the most-used datasets from federal, provincial, territorial and municipal governments.
Each entry records its publisher, licence, formats, update frequency and the date its link was checked.

[![Weekly verification](https://github.com/saad-git-007/canada-open-data/actions/workflows/weekly.yml/badge.svg)](https://github.com/saad-git-007/canada-open-data/actions/workflows/weekly.yml) ![Entries](https://img.shields.io/badge/entries-371-1f6feb) ![Links verified](https://img.shields.io/badge/links%20verified-2026--12--02-2ea44f) ![Open licence](https://img.shields.io/badge/open%20licence-93%25-0e8a16) [![Data: CC0](https://img.shields.io/badge/data-CC0-lightgrey)](data/LICENSE.md) [![Code: MIT](https://img.shields.io/badge/code-MIT-lightgrey)](LICENSE)

**[Browse by category](#the-catalogue)** · **[By province and territory](docs/by-province.md)** · **[Coverage report](docs/coverage.md)** · **[JSON](site/catalog.json)** · **[Contribute](CONTRIBUTING.md)**

</div>

## At a glance

| | |
|---|---|
| **371** entries | 74 portals · 22 APIs · 266 datasets · 9 bulk downloads |
| **13 / 13** provinces and territories | plus 41 cities and regions |
| **93%** openly licensed | the rest are clearly marked with their terms |
| **365 / 371** entry links confirmed | checked 2026-12-02; 6 sit behind human-verification pages |
| **78 / 100** | of open.canada.ca's most-downloaded datasets are listed; the other 22 are excluded with a reason |
| **58 / 100** | of GEO.ca's most-viewed geospatial records are listed; the other 42 are excluded with a reason |

## Start here

Six national sources that answer most questions before you go deeper:

| | Source | What you get |
|---|---|---|
| `Portal` | **[Open Government Portal (open.canada.ca)](https://open.canada.ca/en/open-data)** | The national catalogue: federal records plus many harvested provincial and municipal ones, searchable through a public CKAN API. |
| `API` | **[Statistics Canada Web Data Service (WDS)](https://www.statcan.gc.ca/en/developers/wds)** | REST API for every Statistics Canada table: metadata, series by vector or coordinate, and full-table CSV downloads. |
| `Portal` | **[GEO.ca (Canadian Geospatial Data Infrastructure)](https://geo.ca/home/)** | Single search across 100,000+ federal, provincial and territorial geospatial records of the Canadian Geospatial Data Infrastructure. |
| `API` | **[MSC GeoMet OGC API (api.weather.gc.ca)](https://api.weather.gc.ca/)** | OGC API for current conditions, climate stations, hydrometric levels and forecasts across Canada. |
| `API` | **[Bank of Canada Valet API](https://www.bankofcanada.ca/valet/docs)** | Exchange rates, policy and bond yields, money supply and other Bank of Canada series as a free REST API. |
| `Bulk download` | **[2021 Census boundary files](https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm)** | Digital and cartographic boundaries for every 2021 Census geography, from provinces down to dissemination areas. |

## Browse by province and territory

| Region | Entries | Portals | APIs | Main portal |
|---|--:|--:|--:|---|
| [**Alberta**](docs/by-province.md#alberta) | 32 | 8 | 1 | [Alberta Energy Regulator data and reports](https://www.aer.ca/data-and-performance-reports) |
| [**British Columbia**](docs/by-province.md#british-columbia) | 30 | 7 | 4 | [BC Data Catalogue](https://catalogue.data.gov.bc.ca/) |
| [**Manitoba**](docs/by-province.md#manitoba) | 11 | 3 | 2 | [Manitoba Bureau of Statistics](https://www.gov.mb.ca/mbs/) |
| [**New Brunswick**](docs/by-province.md#new-brunswick) | 11 | 5 | 1 | [GeoNB data catalogue](https://www.gnb.ca/en/campaign/geonb.html) |
| [**Newfoundland and Labrador**](docs/by-province.md#newfoundland-and-labrador) | 3 | 1 | 1 | [Newfoundland and Labrador Open Data](https://opendata.gov.nl.ca/) |
| [**Nova Scotia**](docs/by-province.md#nova-scotia) | 13 | 2 | 0 | [Nova Scotia Open Data Portal](https://data.novascotia.ca/) |
| [**Northwest Territories**](docs/by-province.md#northwest-territories) | 4 | 4 | 0 | [GNWT Open Data Portal](https://opendata.gov.nt.ca/) |
| [**Nunavut**](docs/by-province.md#nunavut) | 2 | 1 | 0 | [Nunavut Bureau of Statistics](https://www.gov.nu.ca/en/nunavummit-kiglisiniartiit-nunavut-bureau-statistics) |
| [**Ontario**](docs/by-province.md#ontario) | 40 | 17 | 3 | [Ontario Data Catalogue](https://data.ontario.ca/) |
| [**Prince Edward Island**](docs/by-province.md#prince-edward-island) | 3 | 3 | 0 | [PEI Statistics Bureau](https://www.princeedwardisland.ca/en/topic/statistics) |
| [**Quebec**](docs/by-province.md#quebec) | 27 | 7 | 1 | [Hydro-Québec open data](https://donnees.hydroquebec.com/) |
| [**Saskatchewan**](docs/by-province.md#saskatchewan) | 6 | 3 | 0 | [Saskatchewan GeoHub](https://geohub.saskatchewan.ca/) |
| [**Yukon**](docs/by-province.md#yukon) | 5 | 3 | 1 | [Yukon Bureau of Statistics](https://yukon.ca/en/statistics-and-data) |
| **Canada-wide** | 184 | 10 | 8 | [Open Government Portal](https://open.canada.ca/en/open-data) |

## How every entry is verified

```mermaid
flowchart LR
  A["Portal catalogue APIs<br/>CKAN · Socrata · ODS · ArcGIS Hub"] --> B["Selection<br/>download and view statistics"]
  B --> C["enrich.py<br/>metadata from the publisher record"]
  C --> D["check_links.py<br/>HTTP · StatCan WDS"]
  D --> E["browser_check.py<br/>real Chromium via nodriver"]
  E --> F["build.py<br/>schema · vocabularies · duplicates"]
  F --> G["README · province pages · JSON"]
  H["harvest.py<br/>coverage vs portal APIs"] --> G
```

- **Raw sources, not other lists.** Federal datasets are chosen from the Open Government Portal's own download statistics, and city datasets from each portal's view counts.
- **Publisher metadata.** French titles, publishers, licences, formats and update frequencies are read from each dataset's own catalogue record. Categories are the Government of Canada subject codes.
- **Explicit licences.** IDs follow the federal licence registry. Public sources that are not openly licensed, such as Indigenous data governed by OCAP® principles, are labelled and explained.
- **No duplicates.** Provincial and municipal records harvested into open.canada.ca are listed once, at their original publisher. The build fails if two entries point at the same resource.
- **Checked every week.** Links are tried over HTTP, then in a real Chromium with no WebDriver ([nodriver](https://github.com/ultrafunkamsterdam/nodriver)). [lychee](https://github.com/lycheeverse/lychee) checks them independently. Verification challenges are never solved automatically; a person confirms those links and the date is recorded.

## The catalogue

**Link column** (checked 2026-12-02): ✓ reachable · ↪ redirects to another site · ⊘ still behind a human-verification page · ✗ broken · … timed out · ! connection error. Each link is tried over plain HTTP first. Statistics Canada tables are confirmed through Statistics Canada's Web Data Service (WDS). Anything still unconfirmed is opened in a real Chromium without a WebDriver (browser). Links that only a person could confirm show the date of that check (manual). **Licence**: ⚠ marks sources that are public but not under an open licence; read the linked terms before reuse.

| Category | Catégorie | Entries |
|---|---|--:|
| [Portals and catalogues](#portals-and-catalogues) | Portails et catalogues | 74 |
| [Agriculture](#agriculture) | Agriculture | 9 |
| [Economics and Industry](#economics-and-industry) | Économie et industrie | 49 |
| [Education and Training](#education-and-training) | Éducation et formation | 7 |
| [Government and Politics](#government-and-politics) | Gouvernement et vie politique | 30 |
| [Health and Safety](#health-and-safety) | Santé et sécurité | 25 |
| [History and Archaeology](#history-and-archaeology) | Histoire et archéologie | 2 |
| [Information and Communications](#information-and-communications) | Information et communication | 6 |
| [Labour](#labour) | Travail et emploi | 15 |
| [Language and Linguistics](#language-and-linguistics) | Langue et linguistique | 3 |
| [Law](#law) | Droit | 8 |
| [Military](#military) | Histoire et science militaire | 1 |
| [Nature and Environment](#nature-and-environment) | Nature et environnement | 64 |
| [Persons](#persons) | Personnes | 3 |
| [Science and Technology](#science-and-technology) | Sciences et technologie | 12 |
| [Society and Culture](#society-and-culture) | Société et culture | 24 |
| [Transport](#transport) | Transport | 39 |

### Portals and catalogues

Start here to search beyond this list. Each portal links to thousands of further datasets.

<details>
<summary><b>National and federal</b> · 10 portals</summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Canadian Space Agency Open Science and Data Platform](https://donnees-data.asc-csa.gc.ca/)** | Satellite, space-weather and space-science datasets from Canadian missions, including RADARSAT Constellation products. | Canada | Portal | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, HDF5, GeoTIFF · As Needed | ✓ (manual 2026-12-02) |
| **[CMHC Housing Market Information Portal](https://www03.cmhc-schl.gc.ca/hmip-pimh/en)** | Housing starts, completions, rents and vacancy rates by metro area and neighbourhood, from CMHC surveys. | Canada | Portal | [Terms of use ⚠](https://www.cmhc-schl.gc.ca/about-us/terms-conditions) | XLSX, CSV · Monthly | ✓ |
| **[Earth Observation Data Management System (EODMS)](https://www.eodms-sgdot.nrcan-rncan.gc.ca/index-en.html)** ([docs](https://www.eodms-sgdot.nrcan-rncan.gc.ca/wes/rapi/collections)) | Search and download of Canadian satellite and air-photo archives: RADARSAT Constellation, RADARSAT-1/2, Sentinel-1, NAPL. | Canada | Portal | [Mixed](https://open.canada.ca/en/open-government-licence-canada) | GeoTIFF, SAFE, REST API · Continual · account | ✓ |
| **[GEO.ca (Canadian Geospatial Data Infrastructure)](https://geo.ca/home/)** ([docs](https://geo.ca/getting-started/)) | Single search across 100,000+ federal, provincial and territorial geospatial records of the Canadian Geospatial Data Infrastructure. | Canada | Portal | [Mixed](https://open.canada.ca/en/open-government-licence-canada) | WMS, WFS, CSW, SHP · Continual | ✓ |
| **[Health Infobase](https://health-infobase.canada.ca/)** | Interactive public-health data tools (chronic disease, opioids, respiratory virus surveillance) with downloadable tables. | Canada | Portal | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XLSX · As Needed | ✓ |
| **[Open Government Portal (open.canada.ca)](https://open.canada.ca/en/open-data)** ([docs](https://open.canada.ca/data/api/action/package_search?rows=0)) | The national catalogue: federal records plus many harvested provincial and municipal ones, searchable through a public CKAN API. | Canada | Portal | [Mixed](https://open.canada.ca/en/open-government-licence-canada) | CKAN API, CSV, JSON, XML · Continual | ✓ |
| **[Open Maps](https://open.canada.ca/en/open-maps)** | Geospatial subset of the Open Government Portal with map previews and OGC web services for federal layers. | Canada | Portal | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, WFS, ESRI REST, SHP · Continual | ✓ |
| **[Statistics Canada data tables](https://www150.statcan.gc.ca/n1/en/type/data)** | Thousands of official statistical tables (population, prices, labour, trade, health, justice) downloadable in full. | Canada | Portal | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, XML · Continual | ⊘ (browser) |
| **[CIHI data and reports](https://www.cihi.ca/en/access-data-and-reports)** | Health-system statistics (wait times, spending, workforce, hospital stays); aggregate tables are open, record-level data needs an application. | Canada | Portal | [OGL-CIHI](https://www.cihi.ca/en/terms-of-use) | XLSX, CSV · Annually | ✓ |
| **[First Nations Information Governance Centre](https://fnigc.ca/)** | Regional Health Survey and other First Nations-governed data; access is by request under the First Nations principles of OCAP®. | Canada | Portal | [Restricted ⚠](https://fnigc.ca/ocap-training/) | Tables, microdata on request · Irregular · application | ✓ |

</details>

<details>
<summary><b>Provincial and territorial</b> · 25 portals</summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Alberta Energy Regulator data and reports](https://www.aer.ca/data-and-performance-reports)** | Well licences, production, facility and pipeline statistics (ST reports) for Alberta oil, gas and oil sands. | Alberta | Portal | [Terms of use ⚠](https://www.aer.ca/copyright-disclaimer) | CSV, XLSX, PDF · Daily | ✓ |
| **[Hydro-Québec open data](https://donnees.hydroquebec.com/)** | Electricity demand, production, outages and charging stations from Hydro-Québec, with an API. | Quebec | Portal | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | CSV, JSON, API (ODS) · Real time | ✓ |
| **[Alberta Open Government Portal](https://open.alberta.ca/opendata)** | Alberta's catalogue of about 3,000 datasets (plus 35,000 publications) from all ministries, with a CKAN API. | Alberta | Portal | [OGL-AB](https://open.alberta.ca/licence) | CKAN API, CSV, XLSX, SHP · Continual | ✓ |
| **[GeoDiscover Alberta](https://geodiscover.alberta.ca/)** | Provincial geospatial catalogue: base mapping, land use, resources and environmental layers with web services. | Alberta | Portal | [OGL-AB](https://open.alberta.ca/licence) | SHP, WMS, ESRI REST · Continual | ✓ |
| **[BC Data Catalogue](https://catalogue.data.gov.bc.ca/)** | DataBC's catalogue of provincial data, including the BC Geographic Warehouse, with a public CKAN API. | British Columbia | Portal | [Mixed](https://open.canada.ca/en/open-government-licence-canada) | CKAN API, CSV, SHP, WMS · Continual | ✓ |
| **[BC Stats](https://www2.gov.bc.ca/gov/content/data/statistics)** | Provincial statistics agency: population projections, labour market, trade and regional socio-economic profiles. | British Columbia | Portal | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | CSV, XLSX · Monthly | ✓ |
| **[Manitoba Bureau of Statistics](https://www.gov.mb.ca/mbs/)** | Manitoba population, labour and economic statistics and community profiles. | Manitoba | Portal | [OpenMB](https://manitoba.ca/asset_library/en/legal/OpenMB-Information-Data-Use-Licence.pdf) | XLSX, CSV · Monthly | ✓ |
| **[Manitoba GeoPortal](https://geoportal.gov.mb.ca/)** | Manitoba's open data and geospatial hub (ArcGIS Hub) for provincial datasets and maps. | Manitoba | Portal | [OpenMB](https://manitoba.ca/asset_library/en/legal/OpenMB-Information-Data-Use-Licence.pdf) | SHP, CSV, GeoJSON, ESRI REST · Continual | ✓ |
| **[GeoNB data catalogue](https://www.gnb.ca/en/campaign/geonb.html)** | Provincial geographic data: property, roads, lidar, orthophotos and regional service commission boundaries. | New Brunswick | Portal | [OGL-NB](http://www.snb.ca/e/2000/data-E.html) | SHP, LAS, GeoTIFF · Continual | ✓ |
| **[Government of New Brunswick open data](https://www2.gnb.ca/content/gnb/en/departments/erd/open-data.html)** | Entry point to New Brunswick open data, including datasets published under the open-by-default directive. | New Brunswick | Portal | [OGL-NB](http://www.snb.ca/e/2000/data-E.html) | CSV, XLSX, SHP · Continual | ✓ |
| **[Newfoundland and Labrador Open Data](https://opendata.gov.nl.ca/)** | Provincial open data catalogue with datasets and applications from Newfoundland and Labrador departments. | Newfoundland and Labrador | Portal | [OGL-NL](https://opendata.gov.nl.ca/public/opendata/page/?page-id=licence) | CSV, XLSX, SHP · Continual | ✓ |
| **[Nova Scotia Open Data Portal](https://data.novascotia.ca/)** | Nova Scotia's Socrata portal of about 700 datasets, each with a live SODA API. | Nova Scotia | Portal | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, GeoJSON, API (SODA) · Continual | ✓ |
| **[Ontario Data Catalogue](https://data.ontario.ca/)** | Ontario's inventory of about 3,000 records: roughly 1,150 open, the rest listed as restricted or under review, via CKAN. | Ontario | Portal | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | CKAN API, CSV, XLSX · Continual | ✓ |
| **[Ontario GeoHub (Land Information Ontario)](https://geohub.lio.gov.on.ca/)** | Provincial geospatial data: hydrology, roads, protected areas, wetlands and imagery. | Ontario | Portal | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | SHP, GeoJSON, ESRI REST · Continual | ✓ |
| **[PEI Statistics Bureau](https://www.princeedwardisland.ca/en/topic/statistics)** | Population, economic and annual statistical review tables for Prince Edward Island. | Prince Edward Island | Portal | [OGL-PE](https://www.princeedwardisland.ca/en/information/finance/open-government-licence-prince-edward-island) | XLSX, PDF · Monthly | ⊘ (browser) |
| **[Prince Edward Island Open Data](https://data.princeedwardisland.ca/)** | PEI government open data catalogue covering health, environment, transport and finance. | Prince Edward Island | Portal | [OGL-PE](https://www.princeedwardisland.ca/en/information/finance/open-government-licence-prince-edward-island) | CSV, JSON, SHP · Continual | ✓ |
| **[Données Québec](https://www.donneesquebec.ca/)** | Shared catalogue for the Québec government and many municipalities (Montréal, Québec, Laval, Gatineau...), CC BY 4.0. | Quebec | Portal | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | CKAN API, CSV, GeoJSON, SHP · Continual | ✓ |
| **[Institut de la statistique du Québec](https://statistique.quebec.ca/en)** | Québec's statistics agency: demography, labour, income, health and regional profiles. | Quebec | Portal | [Terms of use ⚠](https://statistique.quebec.ca/fr/institut/nous-joindre/droits-auteur-permission-reproduction) | XLSX, CSV · Monthly | ✓ |
| **[Saskatchewan GeoHub](https://geohub.saskatchewan.ca/)** | The province's open data and geospatial hub, with layers from ministries and partners. | Saskatchewan | Portal | [SK Unrestricted](https://gisappl.saskatchewan.ca/Html5Ext/Resources/GOS_Standard_Unrestricted_Use_Data_Licence_v2.0.pdf) | SHP, CSV, GeoJSON, ESRI REST · Continual | ✓ |
| **[GNWT Open Data Portal](https://opendata.gov.nt.ca/)** | Northwest Territories catalogue of territorial government datasets, with a CKAN API. | Northwest Territories | Portal | [OGL-NT](https://www.gov.nt.ca/en/open-government-licence-northwest-territories) | CKAN API, CSV, XLSX · Continual | ✓ |
| **[NWT Bureau of Statistics](https://www.statsnwt.ca/)** | Population, labour, prices, health and community statistics for the Northwest Territories. | Northwest Territories | Portal | [OGL-NT](https://www.gov.nt.ca/en/open-government-licence-northwest-territories) | XLSX, CSV · Monthly | ✓ |
| **[NWT Centre for Geomatics](https://www.geomatics.gov.nt.ca/)** | Territorial spatial data and imagery: base maps, permafrost, fire history and land administration. | Northwest Territories | Portal | [OGL-NT](https://www.gov.nt.ca/en/open-government-licence-northwest-territories) | SHP, WMS, GeoTIFF · As Needed | ✓ (browser) |
| **[Nunavut Bureau of Statistics](https://www.gov.nu.ca/en/nunavummit-kiglisiniartiit-nunavut-bureau-statistics)** | Nunavut has no open data portal; its statistics agency publishes population, labour, economic and social tables. | Nunavut | Portal | [Terms of use ⚠](https://www.gov.nu.ca/copyright) | XLSX, PDF · Annually | ⊘ (browser) |
| **[Yukon Bureau of Statistics](https://yukon.ca/en/statistics-and-data)** | Population, labour, prices and business statistics for Yukon. | Yukon | Portal | [OGL-YT](https://open.yukon.ca/open-government-licence-yukon) | XLSX, PDF · Monthly | ⊘ (browser) |
| **[Yukon Open Government](https://open.yukon.ca/data)** | Yukon's catalogue of datasets and publications; about 3,000 records are also harvested to open.canada.ca. | Yukon | Portal | [OGL-YT](https://open.yukon.ca/open-government-licence-yukon) | CSV, XLSX, SHP · Continual | ⊘ (browser) |

</details>

<details>
<summary><b>Municipal and regional</b> · 39 portals</summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Durham Region Open Data](https://opendata.durham.ca/)** | Durham Region open data hub with regional infrastructure and planning data. | Durham Region, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Peel Region Open Data](https://data.peelregion.ca/)** | Peel Region open data hub covering health, housing, waste and planning. | Peel Region, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Region of Waterloo Open Data](https://rowopendata-rmw.opendata.arcgis.com/)** | Regional data for Kitchener, Waterloo and Cambridge, including Grand River Transit GTFS. | Region of Waterloo, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP, GTFS · Continual | ✓ |
| **[York Region Open Data](https://insights-york.opendata.arcgis.com/)** | York Region open data: roads, transit, water, planning and community services. | York Region, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Open Calgary](https://data.calgary.ca/)** | City of Calgary Socrata portal of about 400 datasets with live APIs. | Calgary, AB | Portal | [City OGL](https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa) | CSV, JSON, GeoJSON, API (SODA) · Continual | ✓ |
| **[Edmonton Open Data Portal](https://data.edmonton.ca/)** | City of Edmonton Socrata portal of about 1,400 datasets with live APIs. | Edmonton, AB | Portal | [City OGL](https://data.edmonton.ca/stories/s/City-of-Edmonton-Open-Data-Terms-of-Use/msh8-if28) | CSV, JSON, GeoJSON, API (SODA) · Continual | ✓ |
| **[Lethbridge Open Data](https://opendata.lethbridge.ca/)** | City of Lethbridge open data hub with property, transportation and recreation data. | Lethbridge, AB | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Red Deer Open Data](https://data.reddeer.ca/)** | City of Red Deer open datasets covering infrastructure, parks, elections and finance. | Red Deer, AB | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, SHP, KML · Continual | ✓ |
| **[Strathcona County Open Data](https://opendata-strathconacounty.hub.arcgis.com/)** | Strathcona County ArcGIS Hub with land use, transit and municipal service data. | Strathcona County, AB | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Kelowna Open Data](https://opendata.kelowna.ca/)** | City of Kelowna open data hub with planning, utility and transportation layers. | Kelowna, BC | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Nanaimo maps and open data](https://www.nanaimo.ca/your-government/maps-data)** | City of Nanaimo open data catalogue and map downloads. | Nanaimo, BC | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, SHP, KML · Continual | ✓ |
| **[Surrey Open Data](https://opendata-surrey.hub.arcgis.com/)** | City of Surrey open data hub with infrastructure, planning and community datasets. | Surrey, BC | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[City of Vancouver Open Data Portal](https://opendata.vancouver.ca/)** | City of Vancouver OpenDataSoft portal of about 200 datasets with a full Explore API. | Vancouver, BC | Portal | [City OGL](https://opendata.vancouver.ca/pages/licence/) | CSV, JSON, GeoJSON, API (ODS) · Continual | ✓ |
| **[Victoria Open Data](https://opendata.victoria.ca/)** | City of Victoria open data hub: parcels, bike lanes, parks and civic facilities. | Victoria, BC | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Winnipeg Open Data](https://data.winnipeg.ca/)** | City of Winnipeg Socrata portal of about 240 datasets with live APIs. | Winnipeg, MB | Portal | [City OGL](https://data.winnipeg.ca/stories/s/Open-Data-Licence/5a9n-ppgi) | CSV, JSON, GeoJSON, API (SODA) · Continual | ✓ |
| **[Fredericton Open Data](https://data-fredericton.opendata.arcgis.com/)** | City of Fredericton open data hub with transit, property and recreation data. | Fredericton, NB | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Moncton Open Data](https://open.moncton.ca/)** | City of Moncton open data hub with about 60 datasets. | Moncton, NB | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Saint John Open Data](https://catalogue-saintjohn.opendata.arcgis.com/)** | City of Saint John open data hub, including flood risk and property data. | Saint John, NB | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Halifax Open Data](https://data-hrm.hub.arcgis.com/)** | Halifax Regional Municipality hub: civic addresses, crime, transit GTFS, trees and more. | Halifax, NS | Portal | [City OGL](https://data-hrm.hub.arcgis.com/pages/open-data-licence) | CSV, GeoJSON, SHP, GTFS · Continual | ✓ |
| **[Yellowknife Open Data](https://opendata.yellowknife.ca/)** | City of Yellowknife open data hub with property, zoning and infrastructure layers. | Yellowknife, NT | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Brampton GeoHub](https://geohub.brampton.ca/)** | City of Brampton open data hub with planning, transit and recreation layers. | Brampton, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Burlington Open Data](https://navburl-burlington.opendata.arcgis.com/)** | City of Burlington open data hub. | Burlington, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Guelph Open Data](https://explore.guelph.ca/)** | City of Guelph open data and maps hub. | Guelph, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Open Hamilton](https://open.hamilton.ca/)** | City of Hamilton open data hub covering property, transit, parks and public works. | Hamilton, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Kitchener Open Data](https://open-kitchenergis.opendata.arcgis.com/)** | City of Kitchener open data hub with property, parks and infrastructure layers. | Kitchener, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[London Open Data](https://opendata.london.ca/)** | City of London (Ontario) hub of about 130 datasets. | London, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Mississauga Open Data](https://data.mississauga.ca/)** | City of Mississauga hub of about 240 datasets including MiWay transit GTFS. | Mississauga, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP, GTFS · Continual | ✓ |
| **[Explore Oakville](https://portal-exploreoakville.opendata.arcgis.com/)** | Town of Oakville open data hub. | Oakville, ON | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Open Ottawa](https://open.ottawa.ca/)** | City of Ottawa ArcGIS Hub of about 300 datasets: 311, permits, transit, elections, parks. | Ottawa, ON | Portal | [City OGL](https://ottawa.ca/en/city-hall/open-transparent-and-accountable-government/open-data) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[City of Toronto Open Data](https://open.toronto.ca/)** | City of Toronto catalogue of about 550 datasets with a CKAN API and data-quality scores. | Toronto, ON | Portal | [City OGL](https://open.toronto.ca/open-data-licence/) | CKAN API, CSV, JSON, GeoJSON · Continual | ✓ |
| **[Toronto Police Service Public Safety Data Portal](https://data.tps.ca/)** | Major crime indicators, shootings, traffic collisions and calls for service at neighbourhood level. | Toronto, ON | Portal | [City OGL](https://data.tps.ca/pages/licence) | CSV, GeoJSON, SHP · Quarterly | ✓ |
| **[Charlottetown Open Data](https://data-charlottetown.opendata.arcgis.com/)** | City of Charlottetown open data hub. | Charlottetown, PE | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Ville de Gatineau données ouvertes](https://www.gatineau.ca/donneesouvertes)** | City of Gatineau open data page linking its datasets on Données Québec. | Gatineau, QC | Portal | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | CSV, SHP, KML · Continual | ✓ |
| **[Ville de Laval open data](https://www.donneesquebec.ca/organisation/ville-de-laval/)** | Laval's datasets, published through the shared Données Québec catalogue. | Laval, QC | Portal | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[Portail données ouvertes de Montréal](https://donnees.montreal.ca/)** | City of Montréal catalogue of about 400 datasets (CC BY 4.0) with a CKAN API. | Montréal, QC | Portal | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | CKAN API, CSV, GeoJSON, SHP · Continual | ✓ |
| **[Ville de Québec open data](https://www.donneesquebec.ca/organisation/ville-de-quebec/)** | Québec City's datasets, published through the shared Données Québec catalogue. | Québec City, QC | Portal | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | CSV, GeoJSON, SHP · Continual | ✓ |
| **[City of Regina Open Data](https://www.regina.ca/city-government/open-data/)** | Saskatchewan's first municipal open data program (2012): property, transit, elections, budget. The open.regina.ca catalogue address no longer resolves. | Regina, SK | Portal | [City OGL](https://www.regina.ca/city-government/open-data/open-government-licence/) | CSV, SHP, KML · Continual | ✓ |
| **[City of Saskatoon Open Data](https://www.saskatoon.ca/services-residents/connect-your-city/open-data)** | City of Saskatoon open data catalogue, including Saskatoon Transit GTFS and permit data. | Saskatoon, SK | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, KML, GTFS · Continual | ✓ |
| **[Whitehorse Open Data](https://data.whitehorse.ca/)** | City of Whitehorse open data catalogue. | Whitehorse, YT | Portal | [City OGL](https://open.canada.ca/en/open-government-licence-canada) | CSV, SHP, KML · Continual | ✓ |

</details>

### Agriculture

<details>
<summary><b>9 entries</b> · <i>Agriculture</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Annual Crop Inventory](https://open.canada.ca/data/en/dataset/ba2645d5-4458-414d-b196-6303ac06c1c9)** | Satellite-derived crop-type maps of Canadian farmland at 30 m resolution, every year since 2009. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | GEOTIF, ESRI REST, PDF, CSV · Annually | ✓ |
| **[Biomass Inventory Mapping and Analysis – Business Data](https://open.canada.ca/data/en/dataset/1a759d95-3008-4078-87af-5bb1bdf657b3)** | Biomass and bioenergy businesses in Canada from AAFC's Biomass Inventory Mapping and Analysis Tool. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, FGDB/GDB, GEOJSON, CSV · Not Planned | ✓ |
| **[Commercial Fisheries - Seafisheries Landings - Canada](https://open.canada.ca/data/en/dataset/6e16f703-9c57-46c9-9194-6573398c17e6)** | Commercial sea fisheries landings by species, quantity and landed value. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Annually | ✓ |
| **[Current valid British Columbia aquaculture licence holders](https://open.canada.ca/data/en/dataset/522d1b67-30d8-4a34-9b62-5da99b1035e6)** | Valid federal aquaculture licence holders in British Columbia, by species and site. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · As Needed | ✓ |
| **[Extreme Weather Indices: Precipitation](https://open.canada.ca/data/en/dataset/0a2e22a2-a7a1-47d4-9249-3eaafe1c815b)** | AAFC extreme weather indices for Canadian farmland; this record covers precipitation, with sibling heat indices. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, GEOTIF · Daily | ✓ |
| **[Farm cash receipts (32-10-0045-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3210004501)** | Farm income from crops, livestock and program payments, by commodity and province. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Annually | ✓ (WDS) |
| **[Grain Elevators in Canada](https://open.canada.ca/data/en/dataset/05870f11-a52a-4bf4-bc15-910fd0b8a1a3)** | Licensed grain elevators in Canada with location, type and storage capacity. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | GEOJSON, FGDB/GDB, PDF, ESRI REST · Annually | ✓ |
| **[National Aquaculture Public Reporting Data](https://open.canada.ca/data/en/dataset/288b6dc4-16dc-43cc-80a4-2a45b1f93383)** | Public reporting on aquaculture: drugs and pesticides use, deposits and fish health events at farm sites. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, CSV, XLSX · Annually | ✓ |
| **[Prairie Agricultural Landscapes](https://open.canada.ca/data/en/dataset/0b2303be-ef05-49a8-8082-44a3eabcfa57)** | Agricultural landscape classification of the Prairie provinces from Agriculture and Agri-Food Canada. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | FGDB/GDB, GEOJSON, PDF, ESRI REST · Not Planned | ✓ |

</details>

### Economics and Industry

<details>
<summary><b>49 entries</b> · 3 APIs · <i>Économie et industrie</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Canada’s Energy Future 2026: Energy Supply and Demand Projections to 2050](https://open.canada.ca/data/en/dataset/07c42deb-9435-43b9-a416-7ce316f3893d)** | Canada Energy Regulator projections of energy supply and demand to 2050 under several scenarios. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · As Needed | ✓ |
| **[Canadian Importers Database (2024)](https://open.canada.ca/data/en/dataset/e5eae1d4-687c-4db2-9273-a8d2d711144c)** | Companies importing into Canada, by product (HS code), city and country of origin. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX · Annually | ✓ |
| **[Canadian International Merchandise Trade Web Application (CIMT), 2023 - 2026](https://open.canada.ca/data/en/dataset/2909a648-5753-4924-878a-b069392d9cde)** | Canadian International Merchandise Trade detailed imports and exports by HS code, country and province. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Monthly | ✓ |
| **[Consumer Price Index, monthly (18-10-0004-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401)** | Official inflation measure: monthly CPI for Canada, provinces and major cities, by product group. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Monthly | ✓ (WDS) |
| **[Critical minerals advanced projects, mines and processing facilities in Canada](https://open.canada.ca/data/en/dataset/22b2db8a-dc12-47f2-9737-99d3da921751)** | Advanced critical-mineral projects, mines and processing facilities in Canada, with commodity and stage. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, WMS, FGDB/GDB, MXD · Annually | ✓ |
| **[Customs Single Window, Integrated Import Declaration (IID) - Regulated Commodities - Data Element Matching Criteria Table](https://open.canada.ca/data/en/dataset/791de1ec-7fc8-48f1-a4e4-8bbaebc67080)** | Data elements required by each government department for regulated imports in the CBSA Integrated Import Declaration. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, DOCX · As Needed | ✓ |
| **[Federal Corporations](https://open.canada.ca/data/en/dataset/0032ce54-c5dd-4b66-99a0-320a7b5e99f2)** | Bulk file of all federally incorporated businesses with status, addresses, directors and filings. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Daily | ✓ |
| **[Financial Performance Data (2024)](https://open.canada.ca/data/en/dataset/3f9e1080-4a08-4c0f-ace7-1b94a1afd61d)** | Average revenues, expenses and balance sheet ratios of small and medium businesses by industry. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | DOCX, TXT, CSV · Annually | ✓ |
| **[GDP at basic prices by industry, monthly (36-10-0434-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3610043401)** | Real gross domestic product by North American Industry Classification System sector, monthly. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Monthly | ✓ (WDS) |
| **[Insolvency Statistics in Canada](https://open.canada.ca/data/en/dataset/4444b25a-cd38-46b8-bfb8-15e5d28ba4e7)** | Monthly consumer and business bankruptcies and proposals by province and industry. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, XLS · Quarterly | ✓ |
| **[International merchandise trade, monthly (12-10-0011-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1210001101)** | Imports, exports and trade balance with principal trading partners, customs and balance-of-payments basis. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Monthly | ✓ (WDS) |
| **[Major Canadian Natural Gas and Oil Pipeline Tolls](https://open.canada.ca/data/en/dataset/e00172b8-35c2-4651-a8c5-13ab30bd7236)** | Tolls charged on major federally regulated natural gas and oil pipelines. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · As Needed | ✓ |
| **[Major Projects Inventory](https://open.canada.ca/data/en/dataset/f5f2db55-31e4-42fb-8c73-23e1c44de9b2)** | Resource and energy projects planned or under construction in the next 10 years, with value and status. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, SHP, XLSX, WMS · Annually | ✓ |
| **[New Housing Price Index, monthly (18-10-0205-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810020501)** | Contractors' selling prices of new homes, split into house and land, for 27 metropolitan areas. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Monthly | ✓ (WDS) |
| **[Pipeline Throughput and Capacity Data](https://open.canada.ca/data/en/dataset/dc343c43-a592-4a27-8ee7-c77df56afb34)** | Daily throughput and capacity at key points of major Canadian oil and gas pipelines. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Quarterly | ✓ |
| **[Principal Mineral Areas, Producing Mines, and Oil and Gas Fields (900A)](https://open.canada.ca/data/en/dataset/000183ed-8864-42f0-ae43-c4313a860720)** | Map 900A: producing mines, metallurgical works, oil sands and oil and gas fields across Canada, with yearly production statistics. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, WMS, FGDB/GDB, MXD · Annually | ✓ |
| **[Remote Communities Energy Database](https://open.canada.ca/data/en/dataset/0e76433c-7aeb-46dc-a019-11db10ee28dd)** | Remote and off-grid communities in Canada with population, electricity source and fuel use. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST · As Needed | ✓ |
| **[Statistics Canada SDMX REST API](https://www.statcan.gc.ca/en/developers/sdmx/user-guide)** | SDMX 2.1 access to Statistics Canada data cubes for tools that speak the international statistical exchange standard. | Canada | API | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | SDMX-ML, SDMX-JSON, CSV · Daily | ✓ |
| **[Statistics Canada Web Data Service (WDS)](https://www.statcan.gc.ca/en/developers/wds)** ([docs](https://www.statcan.gc.ca/en/developers/wds/user-guide)) | REST API for every Statistics Canada table: metadata, series by vector or coordinate, and full-table CSV downloads. | Canada | API | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | JSON, CSV, SDMX · Daily | ✓ |
| **[Who we regulate](https://open.canada.ca/data/en/dataset/b27ec3ef-7338-4e76-a6fd-128339a92df5)** | Banks, insurers, trust and loan companies and pension plans regulated by OSFI. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, DOCX · Monthly | ✓ |
| **[AESO electricity market data](https://www.aeso.ca/market/market-and-system-reporting/)** | Alberta pool price, supply and demand, generation by fuel and interchange, in real time and historically. | Alberta | Dataset | [Terms of use ⚠](https://www.aeso.ca/legal/) | CSV, API · Real time | ✓ |
| **[Bank of Canada Valet API](https://www.bankofcanada.ca/valet/docs)** | Exchange rates, policy and bond yields, money supply and other Bank of Canada series as a free REST API. | Canada | API | [Terms of use ⚠](https://www.bankofcanada.ca/terms/) | JSON, CSV, XML · Daily | ✓ |
| **[IESO public reports](https://reports-public.ieso.ca/public/)** | Ontario electricity demand, prices, generator output by fuel and intertie flows, hourly and real time. | Ontario | Bulk download | [Terms of use ⚠](https://www.ieso.ca/en/Terms-of-Use) | XML, CSV · Real time | ✓ |
| **[Alberta Economic Dashboard](https://economicdashboard.alberta.ca/)** | Key Alberta economic indicators (employment, oil prices, housing starts, retail) with downloadable series. | Alberta | Dataset | [OGL-AB](https://open.alberta.ca/licence) | CSV, XLSX · Monthly | ✓ |
| **[BC Liquor Store Product Price List - Historical Prices](https://catalogue.data.gov.bc.ca/dataset/bc-liquor-store-product-price-list-historical-prices)** | Historical product price lists for BC Liquor Stores. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | CSV · Unknown | ✓ |
| **[ParcelMap BC Parcel Fabric](https://catalogue.data.gov.bc.ca/dataset/parcelmap-bc-parcel-fabric)** | ParcelMap BC: the province-wide cadastral fabric of legal land parcels. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | FGDB, WMS, KML, ARCGIS_REST · Unknown | ✓ |
| **[Mineral Occurrence](https://open.canada.ca/data/en/dataset/058b74e9-de96-77c5-f196-e679a3d7ea38)** | Mineral occurrences in New Brunswick with commodity, deposit type and references. | New Brunswick | Dataset | [OGL-NB](http://www.snb.ca/e/2000/data-E.html) | CSV, GEOJSON, KML, KMZ · Unknown | ✓ |
| **[Licensed Lenders in Nova Scotia](https://open.canada.ca/data/en/dataset/000a51f1-3781-a262-35f2-ff83df4898d9)** | Businesses licensed to lend money in Nova Scotia, with location and licence details. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, GEOJSON, KML, KMZ · Quarterly | ✓ |
| **[Unclaimed Estate or Trust Funds Database](https://data.novascotia.ca/d/367t-nqiz)** | Unclaimed estate and trust funds held by the Public Trustee of Nova Scotia. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · Unknown | ✓ |
| **[Personal income tax rates and credits](https://data.ontario.ca/dataset/personal-income-tax-rates-and-credits)** | Ontario personal income tax rates, brackets and credit amounts by year. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | CSV, XLSX · Annually | ✓ |
| **[Liste des licences actives de la Régie du bâtiment du Québec](https://www.donneesquebec.ca/recherche/dataset/licencesactives)** | Active licences issued by the Régie du bâtiment du Québec to contractors. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | JSON, PDF, CSV · Daily | ✓ |
| **[Registre des entreprises](https://www.donneesquebec.ca/recherche/dataset/registre-des-entreprises)** | Québec enterprise register: every registered business with status, address and activity. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | ZIP, PDF · Unknown | ✓ |
| **[Rôle d'évaluation foncière du Québec](https://www.donneesquebec.ca/recherche/dataset/roles-d-evaluation-fonciere-du-quebec)** | Municipal property assessment rolls for all of Québec. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | FGDB, GPKG, CSV, ZIP · Annually | ✓ |
| **[Saskatchewan Dashboard](https://dashboard.saskatchewan.ca/)** | Key provincial indicators (economy, health, education, environment) with downloadable data. | Saskatchewan | Dataset | [SK Unrestricted](https://gisappl.saskatchewan.ca/Html5Ext/Resources/GOS_Standard_Unrestricted_Use_Data_Licence_v2.0.pdf) | CSV · Monthly | ✓ |
| **[Saskatchewan Mining and Petroleum GeoAtlas](https://gisappl.saskatchewan.ca/Html5Ext/?viewer=GeoAtlas)** | Mineral dispositions, wells, geology and pipelines for Saskatchewan, with layer downloads. | Saskatchewan | Dataset | [SK Unrestricted](https://gisappl.saskatchewan.ca/Html5Ext/Resources/GOS_Standard_Unrestricted_Use_Data_Licence_v2.0.pdf) | SHP, KML · Daily | ✓ |
| **[Building Permits](https://data.calgary.ca/d/c2es-76ed)** | Building permits issued in Calgary with type, value, location and status (portal's most viewed). | Calgary, AB | Dataset | [City OGL](https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa) | CSV, JSON, API (SODA) · Daily | ✓ |
| **[Calgary Business Licenses](https://data.calgary.ca/d/vdjc-pybd)** | Active business licences in Calgary by type and location. | Calgary, AB | Dataset | [City OGL](https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa) | CSV, JSON, API (SODA) · Daily | ✓ |
| **[Current Year Property Assessments (Parcel)](https://data.calgary.ca/d/4bsw-nn7w)** | Current-year assessed values for every property parcel in Calgary. | Calgary, AB | Dataset | [City OGL](https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa) | CSV, JSON, API (SODA) · Weekly | ✓ |
| **[City of Edmonton - Business Licences](https://data.edmonton.ca/d/qhi4-bdpu)** | Business licences issued by the City of Edmonton. | Edmonton, AB | Dataset | [City OGL](https://data.edmonton.ca/stories/s/City-of-Edmonton-Open-Data-Terms-of-Use/msh8-if28) | CSV, JSON, API (SODA) · Daily | ✓ |
| **[General Building Permits](https://data.edmonton.ca/d/24uj-dj8v)** | General building permits issued in Edmonton (portal's most viewed). | Edmonton, AB | Dataset | [City OGL](https://data.edmonton.ca/stories/s/City-of-Edmonton-Open-Data-Terms-of-Use/msh8-if28) | CSV, JSON, API (SODA) · Daily | ✓ |
| **[Property Assessment Data (Current Calendar Year)](https://data.edmonton.ca/d/q7d6-ambg)** | Assessed value, zoning and location for every property in Edmonton this year. | Edmonton, AB | Dataset | [City OGL](https://data.edmonton.ca/stories/s/City-of-Edmonton-Open-Data-Terms-of-Use/msh8-if28) | CSV, JSON, API (SODA) · Weekly | ✓ |
| **[Business licences](https://opendata.vancouver.ca/explore/dataset/business-licences/)** | Business licences issued in Vancouver with type and location. | Vancouver, BC | Dataset | [City OGL](https://opendata.vancouver.ca/pages/licence/) | CSV, JSON, GEOJSON, API (ODS) · Unknown | ✓ |
| **[Issued building permits](https://opendata.vancouver.ca/explore/dataset/issued-building-permits/)** | Building permits issued since 2017 with project value, type and address (most popular dataset). | Vancouver, BC | Dataset | [City OGL](https://opendata.vancouver.ca/pages/licence/) | CSV, JSON, GEOJSON, API (ODS) · Unknown | ✓ |
| **[Property tax report](https://opendata.vancouver.ca/explore/dataset/property-tax-report/)** | Assessed land and improvement values and property tax levied for each property. | Vancouver, BC | Dataset | [City OGL](https://opendata.vancouver.ca/pages/licence/) | CSV, JSON, GEOJSON, API (ODS) · Unknown | ✓ |
| **[Zoning districts and labels](https://opendata.vancouver.ca/explore/dataset/zoning-districts-and-labels/)** | Zoning district boundaries and labels for the City of Vancouver. | Vancouver, BC | Dataset | [City OGL](https://opendata.vancouver.ca/pages/licence/) | CSV, JSON, GEOJSON, API (ODS) · Unknown | ✓ |
| **[Assessment Parcels](https://data.winnipeg.ca/d/d4mq-wa44)** | Assessment parcels with assessed values and property characteristics (portal's most viewed). | Winnipeg, MB | Dataset | [City OGL](https://data.winnipeg.ca/stories/s/Open-Data-Licence/5a9n-ppgi) | CSV, JSON, API (SODA) · Daily | ✓ |
| **[Detailed Building Permit Data](https://data.winnipeg.ca/d/it4w-cpf4)** | Detailed building permit data for Winnipeg. | Winnipeg, MB | Dataset | [City OGL](https://data.winnipeg.ca/stories/s/Open-Data-Licence/5a9n-ppgi) | CSV, JSON, API (SODA) · Monthly | ✓ |
| **[Building Permits - Active Permits](https://open.toronto.ca/dataset/building-permits-active-permits/)** | Active building permits in Toronto with work type, value and address. | Toronto, ON | Dataset | [City OGL](https://open.toronto.ca/open-data-licence/) | CSV, XML, JSON · Daily | ✓ |
| **[Permis de construction, transformation et démolition](https://donnees.montreal.ca/dataset/permis-construction)** | Construction, transformation and demolition permits issued in Montréal. | Montréal, QC | Dataset | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | WEB, CSV, GEOJSON, SHP · Weekly | ✓ |

</details>

### Education and Training

<details>
<summary><b>7 entries</b> · <i>Éducation et formation</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Postsecondary enrolments (37-10-0011-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3710001101)** | College and university enrolments by field of study, credential, gender and student status. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Annually | ✓ (WDS) |
| **[SSHRC’s Expenditures File](https://open.canada.ca/data/en/dataset/b4e2b302-9bc6-4b33-b880-6496f8cef0f1)** | SSHRC research grants and scholarships paid, by recipient, institution, program and discipline. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Annually | ✓ |
| **[Temporary Residents: Study Permit Holders – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/90115b00-f9b8-49e8-afa3-b4cff8facaee)** | Monthly study permit holders by country of citizenship, province, institution level and study level. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV, XLS · Monthly | ✓ |
| **[The Open Database of Educational Facilities](https://open.canada.ca/data/en/dataset/4dd64c98-b12a-49c7-be29-21c77d22b675)** | Schools, colleges and universities across Canada with level, type and location in one harmonised file. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ZIP · Unknown | ✓ |
| **[Provincial Achievement Test results (school)](https://open.alberta.ca/opendata/achievement-exam-results-school)** | Provincial Achievement Test results for grades 6 and 9 by school, subject and year. | Alberta | Dataset | [OGL-AB](https://open.alberta.ca/licence) | XLSX · Annually | ✓ |
| **[BC Schools - Student Enrolment and FTE by Grade](https://catalogue.data.gov.bc.ca/dataset/bc-schools-student-enrolment-and-fte-by-grade)** | Student headcount and full-time equivalents by grade, school and district. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | XLSX, CSV, PDF · Unknown | ✓ |
| **[School information and student demographics](https://data.ontario.ca/dataset/school-information-and-student-demographics)** | Every Ontario school with board, address, enrolment and student demographic and achievement indicators. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | XLSX · Monthly | ✓ |

</details>

### Government and Politics

<details>
<summary><b>30 entries</b> · 1 APIs · <i>Gouvernement et vie politique</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[44th General Election: Official Voting Results](https://open.canada.ca/data/en/dataset/065439a9-c194-4259-9c95-245a852be4a1)** | Official poll-by-poll results of the 44th federal general election (2021). | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · As Needed | ✓ |
| **[CanadaBuys award notices](https://open.canada.ca/data/en/dataset/a1acb126-9ce8-40a9-b889-5da2b1dd20cb)** | Federal contract award notices: supplier, value and procurement method. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XML, CSV · Daily | ✓ |
| **[CanadaBuys contract history](https://open.canada.ca/data/en/dataset/4fe645a1-ffcd-40c1-9385-2c771be956a4)** | History of contracts issued by Public Services and Procurement Canada, including amendments. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XML, CSV · Monthly | ✓ |
| **[CanadaBuys tender notices](https://open.canada.ca/data/en/dataset/6abd20d4-7a1c-4b38-baa2-9525d0bb2fd2)** | Open and closed federal tender notices from CanadaBuys, refreshed daily. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XML, CSV · Daily | ✓ |
| **[City rate limits for accommodation of federal public servants](https://open.canada.ca/data/en/dataset/7f5b2c8f-f3e8-47b2-a5b6-0f736f3613eb)** | Maximum nightly hotel rates for federal employees on travel, by city and month. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XML · Annually | ✓ |
| **[Detailed information on Transfer Payments, as per the Public Accounts of Canada](https://open.canada.ca/data/en/dataset/69bdc3eb-e919-4854-bc52-a435a3e19092)** | Transfer payments by recipient as reported in Volume III of the Public Accounts of Canada. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XML · Annually | ✓ |
| **[GC InfoBase - Open Datasets](https://open.canada.ca/data/en/dataset/a35cf382-690c-4221-a971-cf0fd189a46f)** | Federal spending, people and results by department and program, as published in GC InfoBase. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · As Needed | ✓ |
| **[Goods and Services Identification Number](https://open.canada.ca/data/en/dataset/2ce347e5-02fd-4487-975d-67a435efdf9b)** | Goods and Services Identification Numbers: the classification federal buyers use for everything they procure. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XML, CSV · As Needed | ✓ |
| **[Government of Canada AI Register (Minimum Viable Product)](https://open.canada.ca/data/en/dataset/fcbc0200-79ba-4fa4-94a6-00e32facea6b)** | Register of artificial-intelligence systems used by federal institutions, with purpose and status. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, PDF · Not Planned | ✓ |
| **[Government of Canada Employee Contact Information](https://open.canada.ca/data/en/dataset/8ec4a9df-b76b-4a67-8f93-cdbc2e040098)** | Government Electronic Directory Services: names, titles and contact details of federal employees. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, JSON · Daily | ✓ |
| **[Historical Transfer Tables: 1980 to present](https://open.canada.ca/data/en/dataset/4eee1558-45b7-4484-9336-e692897d393f)** | Federal transfers to provinces and territories (CHT, CST, equalization) since 1980. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ZIP, CSV · Biannually | ✓ |
| **[Lobbying Registrations](https://open.canada.ca/data/en/dataset/70ef2117-1095-4d77-80eb-b87f2bada2a4)** | All federal lobbyist registrations: clients, subject matters and institutions lobbied. | Canada | Dataset | [OCL Open Data](https://lobbycanada.gc.ca/en/open-data/open-data-licence-agreement/) | CSV, XLS · Weekly | ✓ |
| **[Operational Processing – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/9b34e712-513f-44e9-babf-9df4f7256550)** | Monthly volumes of applications received, finalized and in inventory across IRCC lines of business. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX · Monthly | ✓ |
| **[Proactive Disclosure - Grants and Contributions](https://open.canada.ca/data/en/dataset/432527ab-7aac-45b5-81d6-7597107a7013)** | Federal grants and contributions over $25,000 with recipient, amount, program and location. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | JSON, XLSX, CSV · Quarterly | ✓ |
| **[Proactive Publication - Contracts](https://open.canada.ca/data/en/dataset/d8f85d91-7dec-4fd1-8055-483b77225d8b)** | Every federal contract over $10,000 disclosed by departments, consolidated government-wide. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PBIX, CSV, JSON, XLSX · Quarterly | ✓ |
| **[Standing Offers and Supply Arrangements](https://open.canada.ca/data/en/dataset/f5c8a5a0-354d-455a-99ab-8276aa38032e)** | Active standing offers and supply arrangements that federal buyers can call up. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XML, CSV · Weekly | ✓ |
| **[Elections Canada official results](https://www.elections.ca/content.aspx?section=res&dir=rep/off&document=index&lang=e)** | Poll-by-poll official voting results for federal general elections and by-elections. | Canada | Bulk download | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | CSV, XLSX · As Needed | ✓ |
| **[House of Commons open data](https://www.ourcommons.ca/en/open-data)** | Members, votes, committee meetings, Hansard and expenditures of the House of Commons in machine-readable form. | Canada | API | [Terms of use ⚠](https://www.ourcommons.ca/en/important-notices) | XML, JSON, CSV · Daily | ✓ |
| **[Public disclosure of salary and severance](https://open.alberta.ca/opendata/public-disclosure-of-salary-and-severance)** | Names, positions and pay of Alberta public servants and agency employees earning above the disclosure threshold. | Alberta | Dataset | [OGL-AB](https://open.alberta.ca/licence) | URI, CSV, SVC · Unknown | ✓ |
| **[CRF Detailed Schedules of Payments - Employees with a gross salary of $75,000 or more](https://catalogue.data.gov.bc.ca/dataset/crf-detailed-schedules-of-payments-employees-with-a-gross-salary-of-75-000-or-more)** | BC public servants paid $75,000 or more, with remuneration and expenses, from the Public Accounts. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | CSV · Unknown | ✓ |
| **[2025 - Employee Salaries](https://open.canada.ca/data/en/dataset/8c387c19-9411-c58c-89d3-9e222ea3f50a)** | Salaries of New Brunswick government employees for 2025 by department and position. | New Brunswick | Dataset | [OGL-NB](http://www.snb.ca/e/2000/data-E.html) | CSV, RDF, RSS, XML · Unknown | ✓ |
| **[Awarded Public Tenders](https://data.novascotia.ca/d/m6ps-8j6u)** | Public tenders awarded by Nova Scotia public sector entities, with vendor and amount. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · Monthly | ✓ |
| **[Municipal Property Tax Rates](https://data.novascotia.ca/d/ure8-3w7m)** | Residential and commercial property tax rates for every Nova Scotia municipality by year. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · Annually | ✓ |
| **[Public sector salary disclosure (sunshine list)](https://www.ontario.ca/page/public-sector-salary-disclosure)** | Ontario public sector employees paid $100,000 or more, by employer and year (the sunshine list); 1996–2018 also on the catalogue. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | CSV, XLSX · Annually | ✓ |
| **[ServiceOntario wait times (in-person)](https://data.ontario.ca/dataset/serviceontario-wait-times-in-person)** | Wait times at ServiceOntario in-person centres. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | XLSX · Quarterly | ✓ |
| **[Répertoire des municipalités du Québec](https://www.donneesquebec.ca/recherche/dataset/repertoire-des-municipalites-du-quebec)** | Directory of Québec municipalities with codes, population, area and contacts. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | CSV, XML · Daily | ✓ |
| **[Employee remuneration and expenses (earning over $75,000)](https://opendata.vancouver.ca/explore/dataset/employee-remuneration-and-expenses-earning-over-75000/)** | City employees earning over $75,000 with remuneration and expenses. | Vancouver, BC | Dataset | [City OGL](https://opendata.vancouver.ca/pages/licence/) | CSV, JSON, GEOJSON, API (ODS) · Unknown | ✓ |
| **[311 Call Wait Times](https://data.winnipeg.ca/d/vrzk-mj7v)** | Wait times for calls to Winnipeg's 311 contact centre. | Winnipeg, MB | Dataset | [City OGL](https://data.winnipeg.ca/stories/s/Open-Data-Licence/5a9n-ppgi) | CSV, JSON, API (SODA) · Real time | ✓ |
| **[311 Service Requests - Customer Initiated](https://open.toronto.ca/dataset/311-service-requests-customer-initiated/)** | Customer-initiated 311 service requests by type, ward and status. | Toronto, ON | Dataset | [City OGL](https://open.toronto.ca/open-data-licence/) | ZIP, XLSX · Monthly | ✓ |
| **[Demandes de services citoyennes (Requêtes 311)](https://donnees.montreal.ca/dataset/requete-311)** | Requests and complaints made to Montréal's 311 service. | Montréal, QC | Dataset | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | WEB, CSV · Daily | ✓ |

</details>

### Health and Safety

<details>
<summary><b>25 entries</b> · 1 APIs · <i>Santé et sécurité</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Canada's National Earthquake Scenario Catalogue](https://open.canada.ca/data/en/dataset/085024ac-5a48-427a-a2ea-d62af73f2142)** | Modelled earthquake scenarios for Canadian regions with ground shaking, damage, casualties and economic loss. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF · As Needed | ✓ |
| **[Canadian Disaster Database](https://open.canada.ca/data/en/dataset/1c3d15f9-9cfa-4010-8462-0d67e493d9b9)** | Canadian Disaster Database: floods, fires, storms and other disasters since 1900 with deaths and costs. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX · Annually | ✓ |
| **[Canadian Nutrient File, 2026](https://open.canada.ca/data/en/dataset/1b6139bd-ed7e-4043-bc28-ff00e10f3109)** | Canadian Nutrient File: nutrient values for thousands of foods commonly eaten in Canada. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ZIP, CSV, PDF · As Needed | ✓ |
| **[CIHR Grants and Awards](https://open.canada.ca/data/en/dataset/49edb1d7-5cb4-4fa7-897c-515d1aad5da3)** | Grants and awards funded by the Canadian Institutes of Health Research since 2000. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX · Quarterly | ✓ |
| **[Drug Product Database API](https://health-products.canada.ca/api/documentation/dpd-documentation-en.html)** | Every human, veterinary and disinfectant drug product authorized in Canada, with ingredients, companies and status. | Canada | API | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | JSON, XML · Daily | ✓ |
| **[Floods in Canada - Cartographic Product Collection](https://open.canada.ca/data/en/dataset/08b810c2-7c81-40f1-adb1-c32c8a2c9f50)** | Flood extent maps produced from satellite imagery during Canadian flood events, organised by year and event. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | Collection (formats per member record) · Irregular | ✓ |
| **[Historical Flood Events (HFE)](https://open.canada.ca/data/en/dataset/fe83a604-aa5a-4e46-903c-685f8b0cc33c)** | Recorded flood events in Canada with dates, causes, affected places and sources. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, WMS, FGDB/GDB, PDF · Irregular | ✓ |
| **[Leading causes of death (13-10-0394-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1310039401)** | Deaths and age-specific mortality rates by ranked leading cause, from the vital statistics death database. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Annually | ✓ (WDS) |
| **[Licensed Natural Health Products Database (LNHPD)](https://open.canada.ca/data/en/dataset/1e7f1c59-794e-49df-a256-6bb8658f5058)** | Licensed Natural Health Products Database: product licences, ingredients, doses and claims. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML (links to files) · As Needed | ✓ |
| **[Medical Devices Active Licence Listing (MDALL)](https://open.canada.ca/data/en/dataset/c801a084-210b-4cd2-8513-26a00b66eb6f)** | Medical Devices Active Licence Listing: every licensed medical device and its manufacturer. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | JSON, XML · Daily | ✓ |
| **[Open Database of Healthcare Facilities](https://open.canada.ca/data/en/dataset/543fe07a-fd79-40e9-a829-ccd697526765)** | Hospitals, clinics and other health facilities nationwide with type and location, harmonised from public lists. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ZIP · Irregular | ✓ |
| **[Pest Management Regulatory Agency (PMRA) List of Formulants ](https://open.canada.ca/data/en/dataset/ededff77-a021-48d6-89a5-cdbcd75fb4ff)** | Formulants (non-active ingredients) permitted in pest control products, with their regulatory status. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Biannually | ✓ |
| **[Radionuclide Releases - Nuclear Processing Facilities / Direct Discharge](https://open.canada.ca/data/en/dataset/0c25772d-da22-4ac1-b130-c1d97b935f6f)** | Radionuclide releases to air and water from Canadian nuclear facilities, reported to the CNSC. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, ESRI REST, WMS · Annually | ✓ |
| **[Recalls and Safety Alerts](https://open.canada.ca/data/en/dataset/d38de914-c94c-429b-8ab1-8776c31643e3)** | Recalls and safety alerts for food, health products, consumer products and vehicles. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | JSON, CSV · Continual | ✓ |
| **[The Canadian Radiological Monitoring Network – Airborne Radioactivity](https://open.canada.ca/data/en/dataset/21b821cf-0f1c-40ee-8925-eab12d357668)** | Canadian Radiological Monitoring Network measurements of airborne radioactivity at stations across the country. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, ESRI REST, WMS, TXT · As Needed | ✓ |
| **[MSP Blue Book](https://catalogue.data.gov.bc.ca/dataset/msp-blue-book)** | Medical Services Plan payments to practitioners and groups each fiscal year (the MSP Blue Book). | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | CSV · Unknown | ✓ |
| **[2025 - Payments to Medical Practitioners](https://open.canada.ca/data/en/dataset/fa349b87-f7af-1b65-2aa3-f1dffa7b6e3c)** | Payments by New Brunswick Medicare to each medical practitioner in 2025. | New Brunswick | Dataset | [OGL-NB](http://www.snb.ca/e/2000/data-E.html) | CSV, RDF, RSS, XML · Unknown | ✓ |
| **[Death registrations in Ontario (by location)](https://data.ontario.ca/dataset/death-registrations-in-ontario-by-location)** | Death registrations in Ontario by place of death and year. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | CSV · Quarterly | ✓ |
| **[Chirurgies - Portrait de la liste d'attente](https://www.donneesquebec.ca/recherche/dataset/chirurgies-portrait-de-la-liste-d-attente)** | Surgical waiting lists by hospital, specialty and wait duration. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | CSV, PDF · Monthly | ✓ |
| **[Flood zones](https://open.canada.ca/data/en/dataset/12c51ab4-e22a-4abd-bf90-eaeb274a98c9)** | Mapped flood zones for Québec municipalities, used to regulate land use in flood-prone areas. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | CSV, ESRI REST, GEOJSON, KML · As Needed | ✓ |
| **[Indices of deprivation](https://open.canada.ca/data/en/dataset/004de02c-19f1-4da0-9af8-33f893e41972)** | Material and social deprivation indices for small areas of Québec, calculated from census data. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | CSV, FGDB/GDB, GEOJSON, GPKG · Annually | ✓ |
| **[Zone potentiellement exposée aux glissements de terrain (ZPEGT) - Carte de contrainte](https://www.donneesquebec.ca/recherche/dataset/zone-potentiellement-exposee-aux-glissements-de-terrain-zpegt)** | Areas potentially exposed to landslides in Québec. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | GEOJSON, SHP, GPKG, WMS · As Needed | ✓ |
| **[Fire Response_Current and Historical](https://data.edmonton.ca/d/7hsn-idqi)** | Fire Rescue Services events with type, dispatch and response times. | Edmonton, AB | Dataset | [City OGL](https://data.edmonton.ca/stories/s/City-of-Edmonton-Open-Data-Terms-of-Use/msh8-if28) | CSV, JSON, API (SODA) · Daily | ✓ |
| **[WFPS Call Logs](https://data.winnipeg.ca/d/yg42-q284)** | Winnipeg Fire Paramedic Service call logs with incident type and time. | Winnipeg, MB | Dataset | [City OGL](https://data.winnipeg.ca/stories/s/Open-Data-Licence/5a9n-ppgi) | CSV, JSON, API (SODA) · Real time | ✓ |
| **[Dinesafe™](https://open.toronto.ca/dataset/dinesafe/)** | DineSafe food premises inspections with infractions and outcomes. | Toronto, ON | Dataset | [City OGL](https://open.toronto.ca/open-data-licence/) | XML, JSON, ZIP, CSV · Daily | ✓ |

</details>

### History and Archaeology

<details>
<summary><b>2 entries</b> · <i>Histoire et archéologie</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Canadian Geographical Names - CGN](https://open.canada.ca/data/en/dataset/e27c6eba-3c5d-4051-9db2-082dc6411c2c)** | Official names of places, lakes, rivers and features in Canada from the Canadian Geographical Names Database. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, ESRI REST, WMS, CSV · Weekly | ✓ |
| **[Collection of Temporal Series of the National Air Photo Library (NAPL)](https://open.canada.ca/data/en/dataset/114417c3-41a4-4cf7-8acd-2eb9d16c97f3)** | Georeferenced historical air-photo mosaics of Canadian places from the National Air Photo Library, decade by decade. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | Collection (formats per member record) · Not Planned | ✓ |

</details>

### Information and Communications

<details>
<summary><b>6 entries</b> · 1 APIs · <i>Information et communication</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[National Broadband Data](https://open.canada.ca/data/en/dataset/00a331db-121b-445d-b119-35dbbe3eedd9)** | Availability of high-speed internet and mobile service by hexagon and road segment across Canada. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | TAB, GPKG, CSV, ZIP · As Needed | ✓ |
| **[Open Data Portal Catalogue](https://open.canada.ca/data/en/dataset/c4c5c7f1-bfa6-4ff6-b4a0-c164cb2060f7)** | Daily dump of the whole Open Government Portal catalogue (every record's metadata) as JSON Lines and CSV. | Canada | Bulk download | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | JSONL, XLSX, JSON, CSV · Daily | ✓ |
| **[Open Government Analytics](https://open.canada.ca/data/en/dataset/2916fad5-ebcc-4c86-b0f3-4f619b29f412)** | Portal usage statistics, including the monthly top 100 downloaded datasets used to select entries here. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, ZIP · Monthly | ✓ |
| **[Television program logs](https://open.canada.ca/data/en/dataset/800106c1-0b08-401e-8be2-ac45d62e662e)** | Program logs filed by Canadian television stations with the CRTC: what aired, when, and its origin. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ZIP, CSV, XLSX · Quarterly | ✓ |
| **[BC Address Geocoder API](https://www2.gov.bc.ca/gov/content/data/geographic-data-services/location-services/geocoder)** | Free REST geocoder for BC civic addresses and intersections, with batch geocoding and site lookups. | British Columbia | API | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | JSON, GeoJSON, CSV · Monthly | ✓ |
| **[Address Points (Municipal) - Toronto One Address Repository](https://open.toronto.ca/dataset/address-points-municipal-toronto-one-address-repository/)** | Toronto's authoritative address points with coordinates. | Toronto, ON | Dataset | [City OGL](https://open.toronto.ca/open-data-licence/) | GEOJSON, CSV, SHP, GPKG · Daily | ✓ |

</details>

### Labour

<details>
<summary><b>15 entries</b> · <i>Travail et emploi</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[2024 Public Service Employee Survey Results](https://open.canada.ca/data/en/dataset/7f625e97-9d02-4c12-a756-1ddebb50e69f)** | 2024 Public Service Employee Survey results by question, department and demographic group. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XLSX, PBIX · As Needed | ✓ |
| **[3-Year Employment Outlooks](https://open.canada.ca/data/en/dataset/b0e112e9-cf53-4e79-8838-23cd98debe5b)** | Three-year employment prospects (limited to very good) for each occupation by economic region. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XLSX · Annually | ✓ |
| **[Canadian Occupational Projection System (COPS) - 2026 to 2035 projections](https://open.canada.ca/data/en/dataset/e80851b8-de68-43bd-a85c-c72e1b3a3890)** | Ten-year national projections of labour demand and supply by occupation (Canadian Occupational Projection System). | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, TXT · Every two years | ✓ |
| **[Express Entry Permanent Residents – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/52e4b14b-597a-4ecf-a184-23a6e69b0d57)** | Permanent residents admitted through Express Entry each month, by program, country and province. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Monthly | ✓ |
| **[Express Entry-Invited Candidates – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/593e9165-c6ce-4f9b-b519-03d315f92cd4)** | Invitations to apply issued through Express Entry rounds, by program and Comprehensive Ranking System score. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Monthly | ✓ |
| **[Job Postings Advertised on Canada's National Job Bank Website](https://open.canada.ca/data/en/dataset/ea639e28-c0fc-48bf-b5dd-b8899bd43072)** | Job postings advertised on Job Bank with occupation, location, wage and employment type. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Monthly | ✓ |
| **[Labour force characteristics by province, monthly (14-10-0287-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1410028701)** | Employment, unemployment rate and participation from the Labour Force Survey, seasonally adjusted. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Monthly | ✓ (WDS) |
| **[National Occupational Classification (NOC) 2021 Version 1.0](https://open.canada.ca/data/en/dataset/1feee3b5-8068-4dbb-b361-180875837593)** | National Occupational Classification 2021: the official structure, codes and descriptions of every occupation. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, CSV · As Needed | ✓ |
| **[Occupational and Skills Information System (OaSIS) - 2025 Version 1.0](https://open.canada.ca/data/en/dataset/10ce43bd-fb58-4969-806b-4bffebc87bec)** | Skills, abilities, work context and interests profiled for each occupation (Occupational and Skills Information System). | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, PDF · As Needed | ✓ |
| **[Temporary Foreign Worker Program (TFWP): Negative Labour Market Impact Assessment (LMIA) Employers List](https://open.canada.ca/data/en/dataset/f82f66f2-a22b-4511-bccf-e1d74db39ae5)** | Employers who received a negative LMIA decision, by occupation and location. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XLSX, XLS · Quarterly | ✓ |
| **[Temporary Foreign Worker Program (TFWP): Positive Labour Market Impact Assessment (LMIA) Employers List](https://open.canada.ca/data/en/dataset/90fed587-1364-4f33-a9ee-208181dc0b97)** | Employers who received a positive LMIA, with occupation, location and approved positions (most downloaded federal dataset). | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XLSX, XLS · Quarterly | ✓ |
| **[Temporary Foreign Worker Program Labour Market Impact Assessment Statistics 2018-2025](https://open.canada.ca/data/en/dataset/76defa14-473e-41e2-abfa-60021c4d934b)** | Quarterly LMIA statistics: positions and employers approved by stream, occupation and province since 2018. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Annually | ✓ |
| **[Temporary Residents: Temporary Foreign Worker Program (TFWP) and International Mobility Program (IMP) Work Permit Holders – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/360024f2-17e9-4558-bfc1-3616485d65b9)** | Work permit holders under the TFWP and International Mobility Program, by program, country and province. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Monthly | ✓ |
| **[Wages](https://open.canada.ca/data/en/dataset/adad580f-76b0-4502-bd05-20c125de9116)** | Low, median and high hourly wages by occupation (NOC) and economic region, as published on Job Bank. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · As Needed | ✓ |
| **[City of Edmonton - Salary Ranges by Job Title](https://data.edmonton.ca/d/q683-6mqe)** | Salary ranges for every City of Edmonton job title. | Edmonton, AB | Dataset | [City OGL](https://data.edmonton.ca/stories/s/City-of-Edmonton-Open-Data-Terms-of-Use/msh8-if28) | CSV, JSON, API (SODA) · Unknown | ✓ |

</details>

### Language and Linguistics

<details>
<summary><b>3 entries</b> · <i>Langue et linguistique</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Canadian Charter of Rights and Freedoms in various languages](https://open.canada.ca/data/en/dataset/06d31e10-a2a8-4d53-9ff3-567714a0a9f3)** | The Canadian Charter of Rights and Freedoms translated into dozens of languages. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF · Unknown | ✓ |
| **[Stories from the land: Indigenous Place Names in Canada](https://open.canada.ca/data/en/dataset/0a309f2c-4f11-4ddb-bce1-e7ba6f8c20cf)** | Indigenous place names across Canada from the national geographical names database, with the language of each name. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, WMS, FGDB/GDB, MXD · As Needed | ✓ |
| **[TERMIUM Plus®, the Government of Canada's terminology and linguistic data bank](https://open.canada.ca/data/en/dataset/94fc74d6-9b9a-4c2e-9c6c-45a5092453aa)** | TERMIUM Plus: the federal terminology bank of about 4 million English, French, Spanish and Portuguese terms. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XML · Annually | ✓ |

</details>

### Law

<details>
<summary><b>8 entries</b> · 1 APIs · <i>Droit</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Aboriginal Lands of Canada Legislative Boundaries](https://open.canada.ca/data/en/dataset/522b07b9-78e2-4819-b736-ad9208eb1067)** | Legislative boundaries of First Nations reserves, settlement lands and other Indigenous lands from the Canada Lands Survey System. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, ESRI REST, KMZ, SHP · Monthly | ✓ |
| **[Consolidated federal Acts and regulations - Bulk XML file](https://open.canada.ca/data/en/dataset/ff56de85-f8b9-4719-8dff-ecf362adf0af)** | Bulk XML file of consolidated federal Acts and regulations in English and French. | Canada | Bulk download | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML (links to files) · Every two weeks | ✓ |
| **[Consolidated federal laws (XML on GitHub)](https://github.com/justicecanada/laws-lois-xml)** | Point-in-time XML of all consolidated federal Acts and regulations, versioned in a public Git repository. | Canada | Bulk download | [Federal Laws Order](https://laws-lois.justice.gc.ca/eng/regulations/SI-97-5/FullText.html) | XML · Every two weeks | ✓ |
| **[Incident-based crime statistics (35-10-0177-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3510017701)** | Police-reported crime by detailed violation for Canada, provinces, territories and metropolitan areas. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Annually | ✓ (WDS) |
| **[Refugee Protection Division (RPD) Decisions](https://open.canada.ca/data/en/dataset/6e47f705-71ed-41f0-8fd5-d1a8508a3b63)** | Refugee Protection Division decisions and acceptance rates by country of persecution. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Quarterly | ✓ |
| **[LEGISinfo bills data](https://www.parl.ca/legisinfo/en/overview)** | Status, sponsors and stages of every bill before Parliament, with JSON/XML exports of search results. | Canada | API | [Terms of use ⚠](https://www.parl.ca/legisinfo/en/about) | JSON, XML · Daily | ✓ |
| **[Crime Statistics - Crime Severity Index](https://data.novascotia.ca/d/w64p-5ue3)** | Crime Severity Index for Nova Scotia police jurisdictions. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · Annually | ✓ |
| **[Actes criminels](https://donnees.montreal.ca/dataset/actes-criminels)** | Criminal acts reported by the SPVM by category, date, time of day and approximate location. | Montréal, QC | Dataset | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | CSV, GEOJSON, ZIP · Daily | ✓ |

</details>

### Military

<details>
<summary><b>1 entries</b> · <i>Histoire et science militaire</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Historical and current Canadian Armed Forces  pay scale adjustments for Regular Force and Class C Non-Commissioned Members (NCMs)](https://open.canada.ca/data/en/dataset/ceb1ab5a-7d7c-4491-a2f7-560c47c4e22f)** | Historical and current Canadian Armed Forces pay rates and adjustments for the Regular Force. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX · Annually | ✓ |

</details>

### Nature and Environment

<details>
<summary><b>64 entries</b> · 3 APIs · <i>Nature et environnement</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[100 Class - Canadian Ecological Domain Classification from Satellite Data.](https://open.canada.ca/data/en/dataset/01e01816-9f08-49eb-a5ac-7480195d90d4)** | 100-class ecological domain classification of Canada derived from satellite data. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, ZIP, PDF · As Needed | ✓ |
| **[2020 Land Cover of Canada](https://open.canada.ca/data/en/dataset/ee1580ab-a23d-4f86-a09b-79763677eb47)** | 30 m land-cover map of Canada for 2020 (forest, cropland, urban, wetland, water) from Landsat. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | TIFF, WMS, PDF · As Needed | ✓ |
| **[CABIN Canadian Aquatic Biomonitoring Network](https://open.canada.ca/data/en/dataset/13564ca4-e330-40a5-9521-bfb1be767147)** | Benthic invertebrate samples from streams nationwide, used to assess freshwater ecosystem health. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, CSV, JPG · Monthly | ✓ |
| **[Canada Wide Vegetation Maps from Medium Resolution Satellite Imagery - Collection](https://open.canada.ca/data/en/dataset/033ac0b8-653c-43b2-a843-171fa1c9ace4)** | Canada-wide vegetation and land-cover maps classified from medium-resolution satellite imagery. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF · As Needed | ✓ |
| **[Canada's Air Pollutant Emissions Inventory](https://open.canada.ca/data/en/dataset/fa1c88a8-bf78-4fcb-9c1e-2a5534b92131)** | Canada's Air Pollutant Emissions Inventory of 17 pollutants by sector and province since 1990. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML (links to files) · As Needed | ✓ |
| **[Canadian Breeding Bird Census Plots](https://open.canada.ca/data/en/dataset/0a2dfadd-57eb-4d64-a56d-ff53c431aaaa)** | Locations and survey results of Canadian Breeding Bird Census plots. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | FGDB/GDB, PDF, XLS, CSV · Not Planned | ✓ |
| **[Canadian Climate Normals](https://climate.weather.gc.ca/climate_normals/index_e.html)** | 30-year averages of temperature, precipitation and other variables by station, the baseline for 'normal' weather. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Irregular | ✓ |
| **[Canadian Protected and Conserved Areas Database (CPCAD)](https://open.canada.ca/data/en/dataset/6c343726-1e92-451a-876a-76e17d398a1c)** | Boundaries and attributes of every protected and conserved area in Canada: federal, provincial, territorial and Indigenous. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, WMS, FGDB/GDB, PDF · Annually | ✓ |
| **[Canadian Weather Energy and Engineering Datasets (CWEEDS)](https://open.canada.ca/data/en/dataset/005494f2-1848-48d5-abe4-a76a7846f035)** | Canadian Weather Energy and Engineering Datasets: hourly weather years for building-energy and solar simulation. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, PDF, WMS · As Needed | ✓ |
| **[Canadian Wildland Fire Information System datamart](https://cwfis.cfs.nrcan.gc.ca/datamart)** | Daily fire weather, fire danger, hotspots and national fire perimeters, plus the historical National Fire Database. | Canada | Bulk download | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, SHP, GeoTIFF · Daily | ✓ |
| **[Climate Moisture Index for Canada - Long-term (2071-2100) under RCP 2.6](https://open.canada.ca/data/en/dataset/01f88afc-5002-4dee-9ed9-fd26e32bd643)** | Projected climate moisture index for Canada, 2071 to 2100 under RCP 2.6, for drought and forest planning. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, TIFF, FGDB/GDB, ESRI REST · As Needed | ✓ |
| **[Critical Habitat for Aquatic Species at Risk - Canada](https://open.canada.ca/data/en/dataset/db177a8c-5d7d-49eb-8290-31e6a45d786c)** | Mapped critical habitat for aquatic species at risk across Canadian waters. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, FGDB/GDB, ESRI REST · As Needed | ✓ |
| **[Environment Canada Hydrometric stations and network information, 1850-](https://open.canada.ca/data/en/dataset/0b30719a-f7a6-4f3c-ae37-000acfe9f5a3)** | Metadata and locations of all hydrometric stations in the national network. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML (links to files) · As Needed | ✓ |
| **[Federal Contaminated Sites Inventory](https://open.canada.ca/data/en/dataset/1d42f7b9-1549-40aa-8ac6-0e0302ff2902)** | Federal Contaminated Sites Inventory: location, contaminants and remediation status of federal sites. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XML, RTF · Daily | ✓ |
| **[Great Lakes Fish Biodiversity Database](https://open.canada.ca/data/en/dataset/02bf1fca-2fda-11e9-a466-1860247f53e3)** | Fish species occurrence records from the Canadian waters of the Great Lakes. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, CSV · Annually | ✓ |
| **[Greenhouse Gas Reporting Program (GHGRP) - Greenhouse Gas (GHG) Emissions Data by Facility](https://open.canada.ca/data/en/dataset/a8ba14b7-7f23-462a-bdbb-83b0ef629823)** | Greenhouse gas emissions reported by large facilities (10 kt CO2e and over), by gas, company and location. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML (links to files) · Annually | ✓ |
| **[Groundwater Composition, Groundwater Geoscience Program](https://open.canada.ca/data/en/dataset/04887d9f-5612-0038-e444-787b5ae0da13)** | Groundwater chemistry samples from Canadian aquifers compiled by the Groundwater Geoscience Program. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, PDF · Unknown | ✓ |
| **[High Resolution Digital Elevation Model Mosaic (HRDEM Mosaic) - CanElevation Series](https://open.canada.ca/data/en/dataset/0fe65119-e96e-4a57-8bfe-9d9245fba06b)** | Seamless 1 m and 2 m lidar elevation mosaic of Canada (terrain and surface models) served as cloud-optimized GeoTIFF and WCS. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, WCS, FGDB/GDB, PDF · Unknown | ✓ |
| **[High resolution forest change for Canada  (Change Year) 1985-2011](https://open.canada.ca/data/en/dataset/5a316fdc-3237-4ace-831e-67b4ca26a248)** | 30 m maps of forest change across Canada, 1985 to 2011, with the year and type of each disturbance. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, ZIP · As Needed | ✓ |
| **[High-resolution wetland year count for Canada (1984-2016)](https://open.canada.ca/data/en/dataset/02c992bb-9692-4bff-9517-7a92b09676c7)** | Number of years each 30 m pixel was mapped as wetland, 1984 to 2016, from Landsat imagery. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, ZIP, PDF · As Needed | ✓ |
| **[Historical climate data](https://climate.weather.gc.ca/historical_data/search_historic_data_e.html)** | Hourly, daily and monthly observations from over 8,000 weather stations, some going back to the 1840s. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XML · Daily | ✓ |
| **[Hydrogeological Units, Groundwater Geoscience Program](https://open.canada.ca/data/en/dataset/34c0dbf2-9595-84f3-679c-7d2d7c90ecfe)** | Hydrogeological units (aquifer types) mapped across Canada by the Groundwater Geoscience Program. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, PDF · As Needed | ✓ |
| **[Land Surface Evapotranspiration for Canada's Landmass](https://open.canada.ca/data/en/dataset/0005301b-624e-4000-8dad-a1a1ac6b46c2)** | Satellite-derived land-surface evapotranspiration for Canada's landmass, for water-balance and drought analysis. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, JSON, GEOTIF · Irregular | ✓ |
| **[MODIS 10-daily composite surface albedo time series of Canada - Revision 0](https://open.canada.ca/data/en/dataset/02fd8f1b-d5d5-6073-e107-28c038ddcc9c)** | Time series of 10-day composite surface albedo for Canada from MODIS satellite imagery. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST · Unknown | ✓ |
| **[MSC Datamart](https://dd.weather.gc.ca/)** ([docs](https://eccc-msc.github.io/open-data/msc-datamart/readme_en/)) | Raw feed of weather model output, warnings, radar, observations and citypage forecasts, updated continuously. | Canada | Bulk download | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | GRIB2, XML, CSV, NetCDF · Real time | ✓ |
| **[MSC GeoMet OGC API (api.weather.gc.ca)](https://api.weather.gc.ca/)** ([docs](https://eccc-msc.github.io/open-data/msc-geomet/readme_en/)) | OGC API for current conditions, climate stations, hydrometric levels and forecasts across Canada. | Canada | API | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | GeoJSON, JSON, CSV, WMS · Real time | ✓ |
| **[National Hydro Network - NHN - GeoBase Series](https://open.canada.ca/data/en/dataset/a4b190fe-e090-4e6d-881e-b87956c07977)** | GeoBase National Hydro Network: lakes, rivers and watercourses with flow direction. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, GPKG, PDF, KMZ · As Needed | ✓ |
| **[National Water Data Archive (HYDAT)](https://www.canada.ca/en/environment-climate-change/services/water-overview/quantity/monitoring/survey/data-products-services/national-archive-hydat.html)** | Validated historical water levels and river flows for about 2,800 active and 5,000 discontinued hydrometric stations. | Canada | Bulk download | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | SQLite · Quarterly | ✓ |
| **[NuSEDS-New Salmon Escapement Database System](https://open.canada.ca/data/en/dataset/c48669a3-045b-400d-b730-48aafe8c5ee6)** | Pacific salmon spawning escapement counts by stream and species since the 1950s. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XLSX, PDF, RTF · Quarterly | ✓ |
| **[Orthoimages of Canada, 2005-2010](https://open.canada.ca/data/en/dataset/d799c202-603d-4e5c-b1eb-d058803f80f9)** | Orthorectified satellite imagery covering Canada, 2005 to 2010. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | GEOTIF, SHP, PDF, KMZ · Not Planned | ✓ |
| **[Priority Places for Species at Risk (Terrestrial)](https://open.canada.ca/data/en/dataset/91269ac2-edb8-48a8-8a58-16f6db46920b)** | Priority places for terrestrial species at risk, where federal and partner conservation work is focused. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | FGDB/GDB, ESRI REST, WMS · As Needed | ✓ |
| **[Real-time hydrometric data](https://wateroffice.ec.gc.ca/)** | Provisional water level and discharge readings, updated every few minutes, from the national hydrometric network. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Real time | ✓ |
| **[Reporting facilities – pollutant release and transfer data](https://open.canada.ca/data/en/dataset/7f9d942b-20dd-4c92-acbb-bfa04d7c294e)** | National Pollutant Release Inventory: pollutant releases, disposals and transfers by reporting facility. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML (links to files) · Annually | ✓ |
| **[Surficial geology index map](https://open.canada.ca/data/en/dataset/cebc283f-bae1-4eae-a91f-a26480cd4e4a)** | Index of Geological Survey of Canada surficial geology maps, with a link to each map. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, WMS, FGDB/GDB, MXD · Biannually | ✓ |
| **[Tides and water levels API (IWLS)](https://api-iwls.dfo-mpo.gc.ca/swagger-ui/index.html)** | Observed and predicted tides and water levels for Canadian Hydrographic Service stations on all three coasts. | Canada | API | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | JSON · Real time | ✓ |
| **[Topographic Data of Canada - CanVec Series](https://open.canada.ca/data/en/dataset/8ba2aa2a-7bb9-4448-b4d7-f164409fe056)** | CanVec topographic vector data for all of Canada: roads, rail, hydrography, buildings, boundaries and land cover. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, WMS, FGDB/GDB, SHP · Not Planned | ✓ |
| **[Vegetation Zones of Canada: a Biogeoclimatic Perspective](https://open.canada.ca/data/en/dataset/22b0166b-9db3-46b7-9baf-6584a3acc7b1)** | Vegetation zones of Canada from a biogeoclimatic perspective: a national ecological framework layer. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, ESRI REST, FGDB/GDB, GPKG · As Needed | ✓ |
| **[Nunavut Planning Commission public registry](https://lupit.nunavut.ca/portal/registry.php)** | Public registry of land-use project proposals and conformity determinations in the Nunavut Settlement Area. | Nunavut | Dataset | [Terms of use ⚠](https://www.nunavut.ca/) | HTML, PDF, SHP · Continual | ✓ |
| **[Alberta Ground Cover Classification Mosaic](https://open.canada.ca/data/en/dataset/16b91c76-2c11-4232-a913-c1b20232132a)** | Ground cover classification mosaic of Alberta from satellite imagery. | Alberta | Dataset | [OGL-AB](https://open.alberta.ca/licence) | XML, ZIP · Continual | ✓ |
| **[Alberta Rivers – real-time water data](https://rivers.alberta.ca/)** | Real-time river levels, flows, precipitation and snowpack at stations across Alberta, with advisories. | Alberta | Dataset | [OGL-AB](https://open.alberta.ca/licence) | CSV · Real time | ✓ |
| **[Fish stocking report](https://open.alberta.ca/opendata/fish-stocking-list)** | Lakes and ponds stocked with fish in Alberta, with species, numbers and dates. | Alberta | Dataset | [OGL-AB](https://open.alberta.ca/licence) | PDF · Unknown | ✓ |
| **[Historical wildfire data : 2006 to 2025](https://open.alberta.ca/opendata/wildfire-data)** | Alberta wildfires since 2006 with cause, size, location and response times. | Alberta | Dataset | [OGL-AB](https://open.alberta.ca/licence) | CSV, PDF · Irregular | ✓ |
| **[BC Environmental Monitoring Locations](https://open.canada.ca/data/en/dataset/634ee4e0-c8f7-4971-b4de-12901b0b4be6)** | Environmental monitoring sites registered with British Columbia's environment ministry. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | KML, WMS · Irregular | ✓ |
| **[BC Geographic Warehouse web services (openmaps)](https://openmaps.gov.bc.ca/geo/pub/ows?service=WFS&request=GetCapabilities)** | OGC WMS/WFS endpoint serving hundreds of provincial spatial layers straight from the BC Geographic Warehouse. | British Columbia | API | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | WFS, WMS, GeoJSON · Daily | ✓ |
| **[BC Wildfire Fire Perimeters - Current](https://catalogue.data.gov.bc.ca/dataset/bc-wildfire-fire-perimeters-current)** | Current-season wildfire perimeters from the BC Wildfire Service, updated during fire season. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | MULTIPLE, ARCGIS_REST, SHP, WMS · Unknown | ✓ |
| **[BC Wildfire Fire Perimeters - Historical](https://catalogue.data.gov.bc.ca/dataset/bc-wildfire-fire-perimeters-historical)** | Mapped perimeters of BC wildfires since 1917. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | MULTIPLE, KMZ, WMS, KML · Unknown | ✓ |
| **[BEC Map](https://catalogue.data.gov.bc.ca/dataset/bec-map)** | Biogeoclimatic Ecosystem Classification zones, subzones and variants mapped across BC. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | MULTIPLE, WMS, KML, PDF · Unknown | ✓ |
| **[Province of British Columbia - Boundary Terrestrial](https://open.canada.ca/data/en/dataset/30aeb5c1-4285-46c8-b60b-15b1a6f4258b)** | Official terrestrial boundary polygon of British Columbia. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | FGDB/GDB, ZIP · As Needed | ✓ |
| **[VRI - 2025 - Forest Vegetation Composite Rank 1 Layer (R1)](https://catalogue.data.gov.bc.ca/dataset/vri-2025-forest-vegetation-composite-rank-1-layer-r1-)** | Vegetation Resources Inventory: forest stand polygons with species, age and height across BC. | British Columbia | Dataset | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | FGDB, MULTIPLE, WMS, KML · Unknown | ✓ |
| **[Wetlands](https://open.canada.ca/data/en/dataset/006771a7-cbe0-f0fc-5aa3-4af1e8d11306)** | Mapped wetlands of New Brunswick, the provincial reference layer for wetland regulation. | New Brunswick | Dataset | [OGL-NB](http://www.snb.ca/e/2000/data-E.html) | CSV, GEOJSON, KML, KMZ · Unknown | ✓ |
| **[Crown Land](https://data.novascotia.ca/d/3nka-59nz)** | Crown land parcels in Nova Scotia (the portal's most viewed dataset). | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · Monthly | ✓ |
| **[Extreme Flow Statistics](https://open.canada.ca/data/en/dataset/126ba69b-f646-4f3b-8c2d-6984f2af82d7)** | Flood and low-flow frequency statistics for Ontario streamflow gauges. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | PDF, ZIP · As Needed | ✓ |
| **[Well Records](https://data.ontario.ca/dataset/well-records)** | Water well records for Ontario: location, depth, construction and geology for every reported well. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | ZIP, SHP, PDF · Biannually | ✓ |
| **[Cartographie de l’occupation des terres du Québec](https://www.donneesquebec.ca/recherche/dataset/cartographie-de-l-occupation-des-terres-du-quebec)** | Land-cover and land-use mapping of Québec's territory (Données Québec's most viewed record). | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | GEOTIFF, GEOJSON, CSV, FGDB · As Needed | ✓ |
| **[Feux de forêt](https://www.donneesquebec.ca/recherche/dataset/feux-de-foret)** | Forest fires in Québec: history and current-season fire locations and perimeters. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | GPKG, FGDB, SHP, WMS · Annually | ✓ |
| **[Géobase des bathymétries de lac du Québec (GBLQ)](https://www.donneesquebec.ca/recherche/dataset/bathymetries-lacs)** | Bathymetric surveys of Québec lakes, consolidated in a single geobase. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | FGDB, GPKG, GEOJSON, CSV · As Needed | ✓ |
| **[Système d'information hydrogéologique (SIH)](https://www.donneesquebec.ca/recherche/dataset/eau-souterraines-sih-index)** | Hydrogeological information system: wells and boreholes with groundwater data. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | FGDB, PDF, GPKG, WMS · Monthly | ✓ |
| **[GeoYukon](https://mapservices.gov.yk.ca/GeoYukon/)** | Yukon spatial data viewer with downloadable layers: land, mining claims, environment and infrastructure. | Yukon | Dataset | [OGL-YT](https://open.yukon.ca/open-government-licence-yukon) | SHP, KML · Continual | ✓ |
| **[Public Trees](https://data.calgary.ca/d/tfs4-3wwa)** | City-owned trees with species, diameter and location. | Calgary, AB | Dataset | [City OGL](https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa) | CSV, JSON, API (SODA) · Weekly | ✓ |
| **[River Levels and Flows](https://data.calgary.ca/d/5fdg-ifgr)** | River levels and flows at monitoring stations on the Bow and Elbow rivers. | Calgary, AB | Dataset | [City OGL](https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa) | CSV, JSON, API (SODA) · Daily | ✓ |
| **[Public trees](https://opendata.vancouver.ca/explore/dataset/public-trees/)** | Inventory of about 180,000 street trees with species, height and diameter. | Vancouver, BC | Dataset | [City OGL](https://opendata.vancouver.ca/pages/licence/) | CSV, JSON, GEOJSON, API (ODS) · Unknown | ✓ |
| **[Recycling, Garbage and Yard Waste Collection Days](https://data.winnipeg.ca/d/6rcy-9uik)** | Garbage, recycling and yard waste collection days by address area. | Winnipeg, MB | Dataset | [City OGL](https://data.winnipeg.ca/stories/s/Open-Data-Licence/5a9n-ppgi) | CSV, JSON, API (SODA) · Weekly | ✓ |
| **[Tree Inventory](https://data.winnipeg.ca/d/hfwk-jp4h)** | City-owned trees with species, size and location. | Winnipeg, MB | Dataset | [City OGL](https://data.winnipeg.ca/stories/s/Open-Data-Licence/5a9n-ppgi) | CSV, JSON, API (SODA) · Weekly | ✓ |
| **[Arbres publics sur le territoire de la Ville](https://donnees.montreal.ca/dataset/arbres)** | Public trees on Montréal streets and in parks with species and diameter. | Montréal, QC | Dataset | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | CSV, PDF · Monthly | ✓ |

</details>

### Persons

<details>
<summary><b>3 entries</b> · <i>Personnes</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[First names at birth by sex at birth, selected indicators](https://open.canada.ca/data/en/dataset/1fa48a83-8bec-4de5-a7b0-342a1c0a42fd)** | Frequency of first names given at birth by sex and year, from the Canadian Vital Statistics Birth Database. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XML · Annually | ✓ |
| **[Frequency and ranking of baby names by year and gender](https://open.alberta.ca/opendata/frequency-and-ranking-of-baby-names-by-year-and-gender)** | Every baby name registered in Alberta each year with frequency and rank, by gender. | Alberta | Dataset | [OGL-AB](https://open.alberta.ca/licence) | XLSX · Annually | ✓ |
| **[Ontario top baby names (female)](https://data.ontario.ca/dataset/ontario-top-baby-names-female)** | Top female baby names registered in Ontario by year since 1917 (male list published separately). | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | CSV · Annually | ✓ |

</details>

### Science and Technology

<details>
<summary><b>12 entries</b> · <i>Sciences et technologie</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Automatically Extracted Buildings](https://open.canada.ca/data/en/dataset/7a5cda52-c7df-427f-9ced-26f19a8a64d6)** | Building footprints automatically extracted from aerial imagery and lidar for many Canadian regions. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, GPKG, SHP, KMZ · As Needed | ✓ |
| **[Canada Mosaic - RADARSAT-2](https://open.canada.ca/data/en/dataset/65720669-2903-418b-a149-199bba914aad)** | Canada-wide mosaic of RADARSAT-2 synthetic aperture radar imagery. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | KML · As Needed | ✓ |
| **[Canadian Wind Turbine Database](https://open.canada.ca/data/en/dataset/79fdad93-9025-49ad-ba16-c26d718cc070)** | Every wind turbine installed in Canada with location, capacity, model and commissioning date. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | FGDB/GDB, XLSX, MXD, WMS · Irregular | ✓ |
| **[Earthquakes Canada search](https://earthquakescanada.nrcan.gc.ca/stndon/NEDB-BNDS/bulletin-en.php)** | Searchable national earthquake database with location, depth and magnitude, exportable for any date range. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, KML, QuakeML · Real time | ✓ |
| **[EnerGuide Rating System Open Data](https://open.canada.ca/data/en/dataset/0a7619fd-2ffe-44b5-9027-3dfcec0866fd)** | EnerGuide home evaluations: anonymised energy ratings, envelope and equipment for evaluated houses. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Biannually | ✓ |
| **[High Resolution Digital Elevation Model (HRDEM) - CanElevation Series](https://open.canada.ca/data/en/dataset/957782bf-847c-4644-a757-e383c0057995)** | High-resolution (1–2 m) digital elevation models derived from airborne lidar (CanElevation series). | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | GEOTIF, PDF, JSON, SHP · Unknown | ✓ |
| **[Indexes of the National Topographic System of Canada](https://open.canada.ca/data/en/dataset/055919c2-101e-4329-bfd7-1d0c333c0e62)** | Index grids of the National Topographic System map sheets at 1:50,000 and 1:250,000. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, SHP, KMZ, TIFF · Not Planned | ✓ |
| **[LiDAR Point Clouds - CanElevation Series](https://open.canada.ca/data/en/dataset/7069387e-9986-4297-9f55-0288e9676947)** | Classified airborne lidar point clouds for lidar projects across Canada (CanElevation series). | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, PDF, LAS, SHP · Unknown | ✓ |
| **[Medium Resolution Digital Elevation Model (MRDEM) - CanElevation Series](https://open.canada.ca/data/en/dataset/18752265-bda3-498c-a4ba-9dfe68cb98da)** | Seamless 30 m national digital elevation and surface models (CanElevation series). | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, JSON, WMS · Unknown | ✓ |
| **[NSERC's Awards Data](https://open.canada.ca/data/en/dataset/c1b0f627-8c29-427c-ab73-33968ad9176e)** | All NSERC research grants and scholarships awarded, with recipient, institution and amount. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Annually | ✓ |
| **[Photovoltaic Potential and Solar Resource Maps of Canada](https://open.canada.ca/data/en/dataset/8b434ac7-aedb-4698-90df-ba77424a551f)** | Photovoltaic potential and solar resource maps for municipalities across Canada. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | FGDB/GDB, CSV, ESRI REST · As Needed | ✓ |
| **[Time zones in Canada](https://open.canada.ca/data/en/dataset/cb2400fb-aee0-4b58-a88e-e6de32c43c16)** | Polygon boundaries of the time zones observed across Canada. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, JPG, PDF, SHP · Not Planned | ✓ |

</details>

### Society and Culture

<details>
<summary><b>24 entries</b> · <i>Société et culture</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[2021 Census boundary files](https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm)** | Digital and cartographic boundaries for every 2021 Census geography, from provinces down to dissemination areas. | Canada | Bulk download | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | SHP, GML, FGDB · Every five years | ⊘ (browser) |
| **[2025 List of charities](https://open.canada.ca/data/en/dataset/4b60228a-2b78-45d3-8e05-f7150b8fe8d8)** | Annual T3010 return data for every registered charity: revenue, spending, programs and directors. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, CSV · Annually | ✓ |
| **[Asylum Claimants – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/b6cbcf4d-f763-4924-a2fb-8cc4a06e3de4)** | Monthly asylum claims by country of citizenship, claim office type and province. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Monthly | ✓ |
| **[Canada Child Benefit Statistics - 2022-2023 Benefit Year](https://open.canada.ca/data/en/dataset/faec2e23-b4e1-4be1-9922-8c02d501a329)** | Canada Child Benefit recipients and amounts by province, income range and family type. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, PDF · Annually | ✓ |
| **[Canadian Index of Multiple Deprivation 2021](https://open.canada.ca/data/en/dataset/ec6dc8e7-2fa0-4e49-8969-38541ca0a34d)** | Canadian Index of Multiple Deprivation 2021: neighbourhood-level scores for four dimensions of deprivation. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, WMS, MXD, FGDB/GDB · As Needed | ✓ |
| **[Census Profile, 2021 Census of Population](https://open.canada.ca/data/en/dataset/750e6035-adf8-4426-966f-4c25b12a999e)** | Full 2021 Census profile (population, language, income, housing, immigration) for every census geography. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV · Every five years | ✓ |
| **[Community Well-Being Index](https://open.canada.ca/data/en/dataset/56578f58-a775-44ea-9cc5-9bf7c78410e6)** | Community Well-Being Index scores (education, labour, income, housing) for First Nations, Inuit and other communities. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, WMS, ESRI REST, WFS · As Needed | ✓ |
| **[First Nation Profiles](https://fnp-ppn.aadnc-aandc.gc.ca/fnp/Main/index.aspx?lang=eng)** | Per-First Nation profiles: reserves, registered population, governance, and federal funding. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML, CSV · As Needed | ✓ |
| **[First Nations Location](https://open.canada.ca/data/en/dataset/b6567c5c-8339-4055-99fa-63f92114d9e4)** | Point locations and names of First Nations communities across Canada, with band numbers. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, CSV, GPKG, WFS · Daily | ✓ |
| **[GeoSuite](https://open.canada.ca/data/en/dataset/010079a8-b93c-4616-984e-c84b7f1c8ae1)** | Census 2021 geographic hierarchy: codes, names and relationships of every standard geographic area, for linking tables. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, ZIP · As Needed | ✓ |
| **[Inuit Communities Location](https://open.canada.ca/data/en/dataset/2bcf34b5-4e9a-431b-9e43-1eace6c873bd)** | Locations and names of the Inuit communities of Inuit Nunangat, with their region. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, KML, CSV, GPKG · Annually | ✓ |
| **[Old Age Security (OAS) - Table of Benefit Amounts by marital status and income level](https://open.canada.ca/data/en/dataset/dfa4daf1-669e-4514-82cd-982f27707ed0)** | Old Age Security, GIS and Allowance payment amounts by marital status and income, updated quarterly. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | PDF, RTF, XLSX, CSV · Quarterly | ✓ |
| **[Permanent Residents – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/f7e5498e-0ad8-4417-85c9-9b8aff9b9eda)** | Monthly admissions of permanent residents by category, source country and destination province. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Monthly | ✓ |
| **[Population estimates, quarterly (17-10-0009-01)](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1710000901)** | Official quarterly population of Canada, the provinces and territories since 1946. | Canada | Dataset | [StatCan Open](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | CSV, SDMX, API (WDS) · Quarterly | ✓ (WDS) |
| **[Statistics Canada: The National Address Register Release, 2021](https://open.canada.ca/data/en/dataset/849db3e4-6e26-462a-b7dd-db0e6c8325fe)** | Validated civic addresses with coordinates for all of Canada, built from administrative and census sources. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML (links to files) · As Needed | ✓ |
| **[The Open Database of Buildings](https://open.canada.ca/data/en/dataset/40e37a0f-1393-4e91-bd00-334dceb26e34)** | Building footprints from municipal and provincial sources, harmonised into one national open file. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | HTML (links to files) · Irregular | ✓ |
| **[Transition from Temporary Resident to Permanent Resident Status – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/1b026aab-edb3-4d5d-8231-270a09ed4e82)** | Temporary residents (workers, students, asylum claimants) who became permanent residents, monthly. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · Monthly | ✓ |
| **[NL Statistics Agency (Community Accounts)](https://nl.communityaccounts.ca/)** | Community, regional and provincial indicators for income, population, health and well-being in NL. | Newfoundland and Labrador | Dataset | [Terms of use ⚠](https://nl.communityaccounts.ca/) | CSV, XLSX · Annually | ✓ |
| **[NS Births and Deaths with Rates and Natural Increase](https://data.novascotia.ca/d/r794-fttm)** | Nova Scotia births, deaths, rates and natural increase by year. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · Annually | ✓ |
| **[Built-Up Area](https://open.canada.ca/data/en/dataset/289a0f56-b04d-4742-b1b7-353270e837c0)** | Built-up areas of Ontario mapped from imagery, for urban growth and land-use analysis. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | ESRI REST, ZIP · Unknown | ✓ |
| **[Registered marriage officiants](https://data.ontario.ca/dataset/registered-marriage-officiants)** | Registered marriage officiants in Ontario (the catalogue's most viewed record). | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | CSV, XLS · Weekly | ✓ |
| **[City of Edmonton - Neighbourhoods](https://data.edmonton.ca/d/65fr-66s6)** | Neighbourhood boundaries used across City of Edmonton data. | Edmonton, AB | Dataset | [City OGL](https://data.edmonton.ca/stories/s/City-of-Edmonton-Open-Data-Terms-of-Use/msh8-if28) | CSV, JSON, API (SODA) · Weekly | ✓ |
| **[Daily Shelter & Overnight Service Occupancy & Capacity](https://open.toronto.ca/dataset/daily-shelter-overnight-service-occupancy-capacity/)** | Daily occupancy and capacity of Toronto shelters and overnight services. | Toronto, ON | Dataset | [City OGL](https://open.toronto.ca/open-data-licence/) | CSV, XML, JSON · Daily | ✓ |
| **[Neighbourhood Profiles](https://open.toronto.ca/dataset/neighbourhood-profiles/)** | Census-based demographic profiles for Toronto's 158 neighbourhoods. | Toronto, ON | Dataset | [City OGL](https://open.toronto.ca/open-data-licence/) | XLSX, CSV, XML, JSON · Unknown | ✓ |

</details>

### Transport

<details>
<summary><b>39 entries</b> · 12 APIs · <i>Transport</i></summary>

| Name | What it is | Where | Type | Licence | Formats · updates | Link |
|---|---|---|---|---|---|---|
| **[Airports](https://open.canada.ca/data/en/dataset/3a1eb6ef-6054-4f9d-b1f6-c30322cd7abf)** | Locations and attributes of airports and aerodromes across Canada. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ESRI REST, SHP, WMS, FGDB/GDB · As Needed | ✓ |
| **[Canadian Register of Large Vessels](https://open.canada.ca/data/en/dataset/bf00b7f4-e370-46b7-94e4-0bdedc98531b)** | Canadian Register of Large Vessels: registered ships with owner, tonnage and build details. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, PDF, JSON, XML · Continual | ✓ |
| **[Canadian Vehicle Specifications (CVS)](https://open.canada.ca/data/en/dataset/913f8940-036a-45f2-a5f2-19bde76c1252)** | Canadian Vehicle Specifications: dimensions and weights of passenger vehicle models since 1971. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLS, PDF, CSV · Annually | ✓ |
| **[Civil Aviation Daily Occurrence Report System](https://open.canada.ca/data/en/dataset/a348c1d1-2392-4595-b5e2-c6a244a7e87f)** | Civil Aviation Daily Occurrence Reporting System: reported aviation incidents and occurrences. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | TXT, CSV · Daily | ✓ |
| **[Electronic Navigational Chart (ENC) Maritime Chart Service DFO](https://open.canada.ca/data/en/dataset/12b769c8-48b8-4562-80fb-4a2e5ee9b45b)** | Canadian Hydrographic Service electronic navigational charts served as a web map service. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, ESRI REST · Weekly | ✓ |
| **[Fuel consumption ratings](https://open.canada.ca/data/en/dataset/98f1a129-f628-4ce4-b24d-6f16bf24dd64)** | Fuel consumption and CO2 ratings for new light-duty vehicles sold in Canada since 1995, including EVs. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | XLSX, CSV · As Needed | ✓ |
| **[Grade Crossings Inventory](https://open.canada.ca/data/en/dataset/d0f54727-6c0b-4e5a-aa04-ea1463cf9f4c)** | Inventory of public and private railway grade crossings with location, protection and traffic. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, XLS, PDF · Annually | ✓ |
| **[National Collision Database](https://open.canada.ca/data/en/dataset/1eb9eba7-71d1-4b30-9fb1-30cbdab7e63a)** | National Collision Database: police-reported motor vehicle collisions with injuries or deaths since 1999. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | CSV, PDF, XLSX · Not Planned | ✓ |
| **[National Railway Network - NRWN - GeoBase Series](https://open.canada.ca/data/en/dataset/ac26807e-a1e8-49fa-87bf-451175a859b8)** | GeoBase National Railway Network: track segments, stations, crossings and junctions for all of Canada. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | WMS, SHP, PDF, KMZ · Irregular | ✓ |
| **[National Road Network - NRN - GeoBase Series](https://open.canada.ca/data/en/dataset/3d282116-e556-400c-9306-ca1a3cada77f)** | GeoBase National Road Network: road centrelines with names, classes and address ranges. | Canada | Dataset | [OGL-Canada](https://open.canada.ca/en/open-government-licence-canada) | ZIP, WMS, ESRI REST, GPKG · Annually | ✓ |
| **[511 Alberta developer API](https://511.alberta.ca/developers/doc)** | Live road events, construction, road conditions, cameras, rest areas and message signs on Alberta highways. | Alberta | API | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | JSON, XML · Real time · free key | ✓ |
| **[DriveBC Open511 API](https://api.open511.gov.bc.ca/help)** | Road events, closures and construction on BC highways using the Open511 standard, no key required. | British Columbia | API | [OGL-BC](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc) | JSON, XML · Real time | ✓ |
| **[Manitoba 511 developer API](https://www.manitoba511.ca/developers/doc)** | Live road conditions, events, cameras and construction on Manitoba highways. | Manitoba | API | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | JSON, XML · Real time · free key | ✓ |
| **[New Brunswick 511 developer API](https://511.gnb.ca/developers/doc)** | Live highway events, road conditions and cameras for New Brunswick. | New Brunswick | API | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | JSON, XML · Real time · free key | ✓ |
| **[New Brunswick Road Network (NBRN)](https://open.canada.ca/data/en/dataset/dee6d758-0297-da7b-8557-15930b67aa9e)** | New Brunswick Road Network: road centrelines with names, classes and ownership. | New Brunswick | Dataset | [OGL-NB](http://www.snb.ca/e/2000/data-E.html) | FGDB/GDB, GIF, SHP · Unknown | ✓ |
| **[Newfoundland and Labrador 511 developer API](https://511nl.ca/developers/doc)** | Live road conditions, events and cameras for Newfoundland and Labrador highways. | Newfoundland and Labrador | API | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | JSON, XML · Real time · free key | ✓ |
| **[511 Nova Scotia](https://511.novascotia.ca/)** | Live highway events, road conditions, cameras and ferry status for Nova Scotia; no public developer API is documented. | Nova Scotia | Dataset | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | HTML · Real time | ✓ |
| **[Ferry Schedules](https://data.novascotia.ca/d/7izn-s679)** | Schedules for provincial ferries in Nova Scotia. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · As Needed | ✓ |
| **[Nova Scotia Road Network (NSRN)](https://data.novascotia.ca/d/484g-adjn)** | Nova Scotia Road Network: provincial road centrelines with attributes. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · Monthly | ✓ |
| **[Traffic Volumes - Provincial Highway System](https://data.novascotia.ca/d/8524-ec3n)** | Annual average daily traffic counts on the provincial highway system. | Nova Scotia | Dataset | [OGL-NS](https://novascotia.ca/opendata/licence.asp) | CSV, JSON, API (SODA) · Annually | ✓ |
| **[Incidents and closures](https://data.ontario.ca/dataset/incidents-and-closures)** | Road incidents and closures on Ontario provincial highways. | Ontario | Dataset | [OGL-ON](https://www.ontario.ca/page/open-government-licence-ontario) | WEB · Unknown | ✓ |
| **[Ontario 511 developer API](https://511on.ca/developers/doc)** | Live incidents, closures, construction, cameras and winter road conditions on Ontario highways. | Ontario | API | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | JSON, XML · Real time · free key | ✓ |
| **[Québec 511](https://www.quebec511.info/en/)** | Road conditions, closures and construction in Québec; underlying data published on Données Québec. | Quebec | Dataset | [CC BY 4.0 (QC)](https://www.donneesquebec.ca/fr/licence/) | HTML, GeoJSON · Real time | ✓ (browser) |
| **[Saskatchewan Highway Hotline](https://hotline.gov.sk.ca/)** | Road conditions, closures and construction on Saskatchewan highways. | Saskatchewan | Dataset | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | HTML, JSON · Real time | ✓ |
| **[511 Yukon developer API](https://511yukon.ca/developers/doc)** | Live road conditions, events and cameras on Yukon highways. | Yukon | API | [Terms of use ⚠](https://open.canada.ca/en/open-government-licence-canada) | JSON, XML · Real time · free key | ✓ |
| **[BC Transit open data](https://www.bctransit.com/open-data)** | GTFS and real-time feeds for BC Transit systems in Victoria, Kelowna, Nanaimo and other communities. | British Columbia (outside Metro Vancouver), BC | Dataset | [Terms of use ⚠](https://www.bctransit.com/open-data/terms-of-use) | GTFS, GTFS-RT · Weekly | ✓ |
| **[TransLink Open API and GTFS](https://developer.translink.ca/)** | Metro Vancouver transit schedules (GTFS) and real-time vehicle positions and trip updates. | Metro Vancouver, BC | API | [Terms of use ⚠](https://www.translink.ca/about-us/doing-business-with-translink/app-developer-resources/gtfs/gtfs-data) | GTFS, GTFS-RT, JSON · Real time · free key | ✓ |
| **[GO Transit and UP Express GTFS](https://www.gotransit.com/en/partner-with-us/software-developers)** | GO Transit and UP Express schedules plus a real-time API for trains and buses. | Greater Toronto and Hamilton Area, ON | API | [Terms of use ⚠](https://www.gotransit.com/en/partner-with-us/software-developers) | GTFS, GTFS-RT, JSON · Real time · free key | ✓ |
| **[Calgary Transit Routes](https://data.calgary.ca/d/hpnd-riq4)** | Calgary Transit bus and CTrain route geometries. | Calgary, AB | Dataset | [City OGL](https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa) | CSV, JSON, API (SODA) · Daily | ✓ |
| **[Traffic Incidents](https://data.calgary.ca/d/35ra-9556)** | Current and historical traffic incidents in Calgary with location and description. | Calgary, AB | Dataset | [City OGL](https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa) | CSV, JSON, API (SODA) · Continual | ✓ |
| **[Edmonton Transit Service GTFS](https://data.edmonton.ca/Transit/ETS-Bus-Schedule-GTFS-Data-Feed-Schedules/urjq-fvmq)** | Static GTFS schedules for Edmonton buses and LRT, with GTFS-realtime feeds listed alongside. | Edmonton, AB | Dataset | [City OGL](https://data.edmonton.ca/stories/s/City-of-Edmonton-Open-Data-Terms-of-Use/msh8-if28) | GTFS, GTFS-RT · Weekly | ✓ |
| **[Road Ahead current road closures](https://opendata.vancouver.ca/explore/dataset/road-ahead-current-road-closures/)** | Current road closures and construction in Vancouver. | Vancouver, BC | Dataset | [City OGL](https://opendata.vancouver.ca/pages/licence/) | CSV, JSON, GEOJSON, API (ODS) · Unknown | ✓ |
| **[Winnipeg Transit Open Data Web Service](https://api.winnipegtransit.com/)** | Real-time bus arrival estimates, stops, routes and trip planning for Winnipeg Transit. | Winnipeg, MB | API | [Terms of use ⚠](https://api.winnipegtransit.com/home/api/v3) | JSON, XML, GTFS · Real time · free key | ✓ |
| **[OC Transpo developer resources](https://www.octranspo.com/en/plan-your-trip/travel-tools/developers/)** | GTFS schedules and real-time GTFS feeds for Ottawa buses and O-Train. | Ottawa, ON | API | [Terms of use ⚠](https://www.octranspo.com/en/plan-your-trip/travel-tools/developers/) | GTFS, GTFS-RT · Real time · free key | ✓ |
| **[Bike Share Toronto Ridership Data](https://open.toronto.ca/dataset/bike-share-toronto-ridership-data/)** | Trip-level ridership data for Bike Share Toronto. | Toronto, ON | Dataset | [City OGL](https://open.toronto.ca/open-data-licence/) | XLSX, ZIP · Monthly | ✓ |
| **[TTC Routes and Schedules](https://open.toronto.ca/dataset/ttc-routes-and-schedules/)** | TTC routes, stops and schedules in GTFS. | Toronto, ON | Dataset | [City OGL](https://open.toronto.ca/open-data-licence/) | ZIP · Monthly | ✓ |
| **[Collisions routières](https://donnees.montreal.ca/dataset/collisions-routieres)** | Road collisions reported by the SPVM since 2012 with severity and location. | Montréal, QC | Dataset | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | WEB, CSV, GEOJSON, SHP · Irregular | ✓ |
| **[Compteurs cyclistes permanents](https://donnees.montreal.ca/dataset/cyclistes)** | Counts from permanent automatic bicycle counters on Montréal's cycling network. | Montréal, QC | Dataset | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | CSV · Daily | ✓ |
| **[STM developer area (GTFS and real time)](https://www.stm.info/en/about/developers)** | Montréal bus and metro schedules (GTFS) and real-time vehicle positions and trip updates. | Montréal, QC | API | [Terms of use ⚠](https://www.stm.info/en/about/developers) | GTFS, GTFS-RT · Real time · free key | ✓ |

</details>

## Entry format

Every source is one YAML record in [`data/catalog/`](data/catalog/), validated against [`schema/entry.schema.json`](schema/entry.schema.json):

```yaml
- id: toronto-dinesafe
  name: Dinesafe™
  description: DineSafe food premises inspections with infractions and outcomes.
  url: https://open.toronto.ca/dataset/dinesafe/
  type: dataset
  publisher: City of Toronto
  jurisdiction: {level: municipal, region: 'ON', place: Toronto}
  subjects: [health_and_safety]
  licence: municipal-ogl
  formats: [XML, JSON, ZIP, CSV]
  frequency: P1D
  auth: none
  verified: {date: 2026-12-01, status: ok, code: 200, via: http}
```

## Repository layout

```text
data/catalog/        one YAML file per jurisdiction (source of truth)
data/vocab/          subjects, frequencies and licences
data/curation/       exclusions and manual link checks, each with a reason or date
data/generated/      link report and coverage measurements
schema/              JSON Schema for an entry
scripts/             enrich · check_links · browser_check · harvest · build
docs/                generated province pages and coverage report
site/catalog.json    the whole catalogue as one JSON file
```

Run it locally:

```sh
pip install -r requirements.txt
python scripts/enrich.py && python scripts/check_links.py && python scripts/harvest.py && python scripts/build.py
```

## Contributing

Suggest a source with the [issue form](../../issues/new/choose) or open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md). The README is generated, so edit `data/catalog/` instead.

## Licence

Code: [MIT](LICENSE). Catalogue records: [CC0 1.0](data/LICENSE.md). Each listed source keeps its own licence, linked in its entry.
