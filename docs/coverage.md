# Coverage

Measured 2026-12-01 by `scripts/harvest.py` against the portals' own catalogue APIs. These numbers come from the publishers, not from this project. They show how much each portal holds and how much of it this list features.

## Portal sizes

| Portal | Where | Platform | Datasets (API count) | Publishers | Featured here | Query |
|---|---|---|---|---|---|---|
| Open Government Portal (open.canada.ca) | Canada | ckan | 48379 | 133 | 109 |  |
| BC Data Catalogue | British Columbia | ckan | 3373 | 164 | 9 |  |
| Alberta Open Government Portal | Alberta | ckan | 3021 | 51 | 5 | `type:opendata` |
| Données Québec | Quebec | ckan | 1621 | 121 | 10 |  |
| Edmonton Open Data Portal | Alberta | socrata | 1426 | – | 7 |  |
| Ontario Data Catalogue | Ontario | ckan | 1148 | 28 | 8 | `access_level:open` |
| Nova Scotia Open Data Portal | Nova Scotia | socrata | 712 | – | 9 |  |
| City of Toronto Open Data | Ontario | ckan | 557 | 1 | 8 |  |
| Open Calgary | Alberta | socrata | 414 | – | 7 |  |
| Portail données ouvertes de Montréal | Quebec | ckan | 405 | – | 6 |  |
| GNWT Open Data Portal | Northwest Territories | ckan | 341 | 10 | 0 |  |
| Open Ottawa | Ontario | arcgis-hub | 302 | 1 | 0 |  |
| Halifax Open Data | Nova Scotia | arcgis-hub | 248 | 2 | 0 |  |
| Ontario GeoHub (Land Information Ontario) | Ontario | arcgis-hub | 246 | 16 | 0 |  |
| Mississauga Open Data | Ontario | arcgis-hub | 241 | 1 | 0 |  |
| Winnipeg Open Data | Manitoba | socrata | 237 | – | 6 |  |
| Saint John Open Data | New Brunswick | arcgis-hub | 231 | 1 | 0 |  |
| City of Vancouver Open Data Portal | British Columbia | opendatasoft | 200 | 2 | 7 |  |
| London Open Data | Ontario | arcgis-hub | 131 | 2 | 0 |  |
| Saskatchewan GeoHub | Saskatchewan | arcgis-hub | 128 | 6 | 0 |  |
| Manitoba GeoPortal | Manitoba | arcgis-hub | 122 | 26 | 0 |  |
| Toronto Police Service Public Safety Data Portal | Ontario | arcgis-hub | 71 | 1 | 0 |  |
| Moncton Open Data | New Brunswick | arcgis-hub | 56 | 1 | 0 |  |
| Hydro-Québec open data | Quebec | opendatasoft | 26 | 1 | 0 |  |

Notes:
- Alberta's portal also holds about 35,000 publications. The count above is filtered to `type:opendata`.
- Ontario's catalogue inventories about 3,000 records. The count above is filtered to `access_level:open`; the rest are listed as restricted or under review.
- ArcGIS Hub portals report one publisher when the city publishes everything under one account.

## What the national portal contains

open.canada.ca holds 48,379 records: 36,331 federal, 11,762 provincial (harvested from provincial portals) and 286 municipal. Harvested copies are listed here at their original publisher.

## Largest federal-portal publishers

Publishers ranked by record count on open.canada.ca, and how many entries here come from each.

| Publisher | Records on open.canada.ca | Entries here |
|---|---|---|
| Statistics Canada | 10,273 | 24 |
| Natural Resources Canada | 10,257 | 18 |
| Health Canada | 2,987 | 6 |
| Government of Yukon | 2,965 | 3 |
| Government of Alberta | 2,901 | 3 |
| Global Affairs Canada | 2,316 | 0 |
| Government of British Columbia | 1,685 | 5 |
| Government and Municipalities of Québec | 1,529 | 0 |
| Environment and Climate Change Canada | 1,224 | 11 |
| Government of Ontario | 993 | 2 |
| Fisheries and Oceans Canada | 938 | 6 |
| Public Health Agency of Canada | 761 | 1 |
| Government of Nova Scotia | 751 | 10 |
| Parks Canada | 599 | 0 |
| Department of Justice Canada | 551 | 2 |
| Transportation Safety Board of Canada | 451 | 1 |
| Government of Saskatchewan | 413 | 2 |
| Agriculture and Agri-Food Canada | 401 | 1 |
| Office of the Auditor General of Canada | 382 | 0 |
| Canada Revenue Agency | 349 | 2 |
| Communications Security Establishment Canada | 341 | 0 |
| Treasury Board of Canada Secretariat | 316 | 9 |
| Canadian Food Inspection Agency | 292 | 0 |
| Correctional Service of Canada | 285 | 0 |
| Employment and Social Development Canada | 269 | 9 |
| Government of Manitoba | 264 | 2 |
| Public Services and Procurement Canada | 242 | 1 |
| Government of New Brunswick | 234 | 4 |
| Canadian Nuclear Safety Commission | 204 | 0 |
| National Defence | 176 | 1 |

## Most downloaded federal datasets

Source: the portal's own [Open Government Analytics](https://open.canada.ca/data/en/dataset/2916fad5-ebcc-4c86-b0f3-4f619b29f412) (top 100 per month), summed over 2025-12 to 2026-11. **77 listed, 23 excluded with a reason, 0 missing.** Exclusions live in `data/curation/exclusions.yaml`.

| Rank | Dataset | Downloads (12 mo) | Status |
|---|---|---|---|
| 1 | [Temporary Foreign Worker Program (TFWP): Positive Labour Market Impact Assessment (LMIA) Employers List](https://open.canada.ca/data/en/dataset/90fed587-1364-4f33-a9ee-208181dc0b97) | 68,989 | listed as `ogp-lmia-positive` |
| 2 | [Old Age Security (OAS) - Table of Benefit Amounts by marital status and income level](https://open.canada.ca/data/en/dataset/dfa4daf1-669e-4514-82cd-982f27707ed0) | 43,926 | listed as `ogp-oas-benefit-amounts` |
| 3 | [Permanent Residents – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/f7e5498e-0ad8-4417-85c9-9b8aff9b9eda) | 18,091 | listed as `ogp-permanent-residents` |
| 4 | [Who we regulate](https://open.canada.ca/data/en/dataset/b27ec3ef-7338-4e76-a6fd-128339a92df5) | 14,884 | listed as `ogp-osfi-regulated` |
| 5 | [Temporary Residents: Study Permit Holders – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/90115b00-f9b8-49e8-afa3-b4cff8facaee) | 11,784 | listed as `ogp-study-permits` |
| 6 | [Temporary Residents: Temporary Foreign Worker Program (TFWP) and International Mobility Program (IMP) Work Permit Holders – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/360024f2-17e9-4558-bfc1-3616485d65b9) | 9,324 | listed as `ogp-work-permits` |
| 7 | [Single Window Initiative, Integrated Import Declaration (IID) - Regulated Commodities - Data Element Matching Criteria Table](https://open.canada.ca/data/en/dataset/791de1ec-7fc8-48f1-a4e4-8bbaebc67080) | 7,968 | listed as `ogp-cbsa-iid-commodities` |
| 8 | [CanadaBuys tender notices](https://open.canada.ca/data/en/dataset/6abd20d4-7a1c-4b38-baa2-9525d0bb2fd2) | 7,732 | listed as `ogp-canadabuys-tenders` |
| 9 | [CRF Detailed Schedules of Payments - Employees with a gross salary of $75,000 or more](https://open.canada.ca/data/en/dataset/e8a3fc19-6016-4c90-a5c0-eb35233d708e) | 7,624 | listed as `bc-crf-salaries` |
| 10 | [Standing Offers and Supply Arrangements](https://open.canada.ca/data/en/dataset/f5c8a5a0-354d-455a-99ab-8276aa38032e) | 7,509 | listed as `ogp-standing-offers` |
| 11 | [Wages](https://open.canada.ca/data/en/dataset/adad580f-76b0-4502-bd05-20c125de9116) | 6,879 | listed as `ogp-jobbank-wages` |
| 12 | [Historical and current Canadian Armed Forces  pay scale adjustments for Regular Force and Class C Non-Commissioned Members (NCMs)](https://open.canada.ca/data/en/dataset/ceb1ab5a-7d7c-4491-a2f7-560c47c4e22f) | 6,603 | listed as `ogp-caf-pay` |
| 13 | [Pipeline Throughput and Capacity Data](https://open.canada.ca/data/en/dataset/dc343c43-a592-4a27-8ee7-c77df56afb34) | 6,349 | listed as `ogp-pipeline-throughput` |
| 14 | [Banks](https://open.canada.ca/data/en/dataset/91ed76b4-a1a2-4f87-9c4c-59cd64f7a9de) | 6,064 | excluded: Subset of OSFI 'Who we regulate' (ogp-osfi-regulated) |
| 15 | [High Resolution Digital Elevation Model (HRDEM) - CanElevation Series](https://open.canada.ca/data/en/dataset/957782bf-847c-4644-a757-e383c0057995) | 5,599 | listed as `ogp-hrdem` |
| 16 | [Operational Processing – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/9b34e712-513f-44e9-babf-9df4f7256550) | 5,548 | listed as `ogp-ircc-processing` |
| 17 | [Canadian Nutrient File, 2026](https://open.canada.ca/data/en/dataset/1b6139bd-ed7e-4043-bc28-ff00e10f3109) | 4,771 | listed as `ogp-nutrient-file` |
| 18 | [Fuel consumption ratings](https://open.canada.ca/data/en/dataset/98f1a129-f628-4ce4-b24d-6f16bf24dd64) | 4,237 | listed as `ogp-fuel-consumption` |
| 19 | [Asylum Claimants – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/b6cbcf4d-f763-4924-a2fb-8cc4a06e3de4) | 4,133 | listed as `ogp-asylum-claimants` |
| 20 | [MSP Blue Book](https://open.canada.ca/data/en/dataset/c7413d9f-112e-4a26-bbd1-ae2711856629) | 3,495 | listed as `bc-msp-blue-book` |
| 21 | [Temporary Foreign Worker Program (TFWP): Negative Labour Market Impact Assessment (LMIA) Employers List](https://open.canada.ca/data/en/dataset/f82f66f2-a22b-4511-bccf-e1d74db39ae5) | 3,362 | listed as `ogp-lmia-negative` |
| 22 | [Provinces/Territories, Cartographic Boundary File - 2016 Census](https://open.canada.ca/data/en/dataset/a883eb14-0c0e-45c4-b8c4-b54c4a819edb) | 3,321 | excluded: 2016 Census boundaries; superseded by the 2021 boundary files (census-2021-boundary-files) |
| 23 | [NSERC's Awards Data](https://open.canada.ca/data/en/dataset/c1b0f627-8c29-427c-ab73-33968ad9176e) | 3,317 | listed as `ogp-nserc-awards` |
| 24 | [2025 - Employee Salaries](https://open.canada.ca/data/en/dataset/8c387c19-9411-c58c-89d3-9e222ea3f50a) | 3,204 | listed as `nb-employee-salaries-2025` |
| 25 | [First Nations Location](https://open.canada.ca/data/en/dataset/b6567c5c-8339-4055-99fa-63f92114d9e4) | 3,128 | listed as `ogp-first-nations-location` |
| 26 | [Temporary Foreign Worker Program Labour Market Impact Assessment Statistics 2024Q1-2025Q2](https://open.canada.ca/data/en/dataset/e8745429-21e7-4a73-b3f5-90a779b78d1e) | 3,120 | excluded: Period subset of LMIA statistics 2018-2025 (ogp-lmia-statistics) |
| 27 | [Life insurance companies](https://open.canada.ca/data/en/dataset/1358284b-26e7-4c69-abd8-398d3da2c270) | 3,078 | excluded: Subset of OSFI 'Who we regulate' (ogp-osfi-regulated) |
| 28 | [Property and casualty companies](https://open.canada.ca/data/en/dataset/4c6c515f-7c44-4bb6-ab56-c5f79f75f705) | 3,052 | excluded: Subset of OSFI 'Who we regulate' (ogp-osfi-regulated) |
| 29 | [CanadaBuys contract history](https://open.canada.ca/data/en/dataset/4fe645a1-ffcd-40c1-9385-2c771be956a4) | 2,977 | listed as `ogp-canadabuys-contract-history` |
| 30 | [National Road Network - NRN - GeoBase Series](https://open.canada.ca/data/en/dataset/3d282116-e556-400c-9306-ca1a3cada77f) | 2,889 | listed as `ogp-national-road-network` |
| 31 | [2024 List of charities](https://open.canada.ca/data/en/dataset/80c00cdb-1358-415c-bb8b-0de7f12675b8) | 2,703 | excluded: Superseded edition (2024); the 2025 List of charities is listed |
| 32 | [Unclaimed Estate or Trust Funds Database](https://open.canada.ca/data/en/dataset/4dab5b98-b97b-7ba7-9c23-b3eaf8e8d762) | 2,678 | listed as `ns-unclaimed-estates` |
| 33 | [Public disclosure of salary and severance](https://open.canada.ca/data/en/dataset/094c9b54-a1ca-4aad-935e-2541e5a23b3f) | 2,658 | listed as `ab-salary-disclosure` |
| 34 | [Canadian Charter of Rights and Freedoms in various languages](https://open.canada.ca/data/en/dataset/06d31e10-a2a8-4d53-9ff3-567714a0a9f3) | 2,499 | listed as `ogp-charter-languages` |
| 35 | [Historical and current Canadian Armed Forces pay scales for Regular Force and Class C Officers](https://open.canada.ca/data/en/dataset/742b4dcb-b834-46c9-93b7-6878bb0ae295) | 2,466 | excluded: Variant of Canadian Armed Forces pay scales (ogp-caf-pay) |
| 36 | [2023 List of charities](https://open.canada.ca/data/en/dataset/05b3abd0-e70f-4b3b-a9c5-acc436bd15b6) | 2,460 | excluded: Superseded edition (2023); the 2025 List of charities is listed |
| 37 | [Canadian International Merchandise Trade Web Application (CIMT), 2023 - 2025](https://open.canada.ca/data/en/dataset/2909a648-5753-4924-878a-b069392d9cde) | 2,458 | listed as `ogp-cimt` |
| 38 | [Government of Canada AI Register (Minimum Viable Product)](https://open.canada.ca/data/en/dataset/fcbc0200-79ba-4fa4-94a6-00e32facea6b) | 2,334 | listed as `ogp-ai-register` |
| 39 | [Job Postings Advertised on Canada's National Job Bank Website](https://open.canada.ca/data/en/dataset/ea639e28-c0fc-48bf-b5dd-b8899bd43072) | 2,333 | listed as `ogp-jobbank-postings` |
| 40 | [ServiceOntario wait times (in-person)](https://open.canada.ca/data/en/dataset/809e4442-983a-4943-a2a0-382ba39c227a) | 2,279 | listed as `on-serviceontario-wait-times` |
| 41 | [Occupational and Skills Information System (OaSIS) - 2025 Version 1.0](https://open.canada.ca/data/en/dataset/10ce43bd-fb58-4969-806b-4bffebc87bec) | 2,273 | listed as `ogp-oasis` |
| 42 | [City rate limits for accommodation of federal public servants](https://open.canada.ca/data/en/dataset/7f5b2c8f-f3e8-47b2-a5b6-0f736f3613eb) | 2,257 | listed as `ogp-travel-rate-limits` |
| 43 | [Express Entry-Invited Candidates – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/593e9165-c6ce-4f9b-b519-03d315f92cd4) | 2,146 | listed as `ogp-express-entry-invitations` |
| 44 | [CanadaBuys award notices](https://open.canada.ca/data/en/dataset/a1acb126-9ce8-40a9-b889-5da2b1dd20cb) | 2,126 | listed as `ogp-canadabuys-awards` |
| 45 | [2020 Land Cover of Canada](https://open.canada.ca/data/en/dataset/ee1580ab-a23d-4f86-a09b-79763677eb47) | 2,113 | listed as `ogp-land-cover-2020` |
| 46 | [Canada’s Energy Future 2026: Energy Supply and Demand Projections to 2050](https://open.canada.ca/data/en/dataset/07c42deb-9435-43b9-a416-7ce316f3893d) | 2,087 | listed as `ogp-energy-futures-2026` |
| 47 | [Canadian Wind Turbine Database](https://open.canada.ca/data/en/dataset/79fdad93-9025-49ad-ba16-c26d718cc070) | 2,081 | listed as `ogp-wind-turbines` |
| 48 | [Air Cargo Security (ACS) Program - Members List](https://open.canada.ca/data/en/dataset/d9391250-c2fa-47ed-9216-aa38eb449aaf) | 2,052 | excluded: Narrow administrative membership list |
| 49 | [3-Year Employment Outlooks](https://open.canada.ca/data/en/dataset/b0e112e9-cf53-4e79-8838-23cd98debe5b) | 2,005 | listed as `ogp-employment-outlooks` |
| 50 | [Federal Corporations](https://open.canada.ca/data/en/dataset/0032ce54-c5dd-4b66-99a0-320a7b5e99f2) | 1,972 | listed as `ogp-federal-corporations` |
| 51 | [National Broadband Data](https://open.canada.ca/data/en/dataset/00a331db-121b-445d-b119-35dbbe3eedd9) | 1,948 | listed as `ogp-broadband` |
| 52 | [Radionuclide Information Booklet](https://open.canada.ca/data/en/dataset/ac988c2a-ce33-4e8e-bf64-2c052c50892f) | 1,920 | excluded: Reference booklet (publication), not a dataset |
| 53 | [Government of Canada Employee Contact Information](https://open.canada.ca/data/en/dataset/8ec4a9df-b76b-4a67-8f93-cdbc2e040098) | 1,864 | listed as `ogp-geds` |
| 54 | [Canadian Anti-Fraud Centre's Annual Reports](https://open.canada.ca/data/en/dataset/69c68f22-8a2a-43d1-8f4e-4017e3ffebba) | 1,828 | excluded: Annual reports (publications), not a dataset |
| 55 | [Open Data Portal Catalogue](https://open.canada.ca/data/en/dataset/c4c5c7f1-bfa6-4ff6-b4a0-c164cb2060f7) | 1,740 | listed as `ogp-open-data-catalogue` |
| 56 | [Insolvency Statistics in Canada](https://open.canada.ca/data/en/dataset/4444b25a-cd38-46b8-bfb8-15e5d28ba4e7) | 1,695 | listed as `ogp-insolvency-statistics` |
| 57 | [National Collision Database](https://open.canada.ca/data/en/dataset/1eb9eba7-71d1-4b30-9fb1-30cbdab7e63a) | 1,689 | listed as `ogp-collision-database` |
| 58 | [Historical Transfer Tables: 1980 to present](https://open.canada.ca/data/en/dataset/4eee1558-45b7-4484-9336-e692897d393f) | 1,660 | listed as `ogp-transfer-tables` |
| 59 | [Canadian Importers Database (2023)](https://open.canada.ca/data/en/dataset/873cfcb0-1c9b-4a48-a366-076697069bb9) | 1,635 | excluded: Superseded edition (2023); the 2024 Canadian Importers Database is listed |
| 60 | [Historical and current Canadian Armed Forces pay scale adjustments for Class A & Class B Non-Commissioned Members](https://open.canada.ca/data/en/dataset/3b070a33-c13e-4a1f-a5ce-63e3a4d616bc) | 1,597 | excluded: Variant of Canadian Armed Forces pay scales (ogp-caf-pay) |
| 61 | [Quebec property assessment rolls](https://open.canada.ca/data/en/dataset/061c8cb7-ca4e-45be-a990-61fce7e7d2dc) | 1,586 | listed as `qc-property-assessment` |
| 62 | [2024 - Employee Salaries](https://open.canada.ca/data/en/dataset/29122e72-5762-25f0-732f-c6377f11763f) | 1,542 | excluded: Superseded edition (2024); New Brunswick 2025 employee salaries are listed |
| 63 | [Current valid British Columbia aquaculture licence holders](https://open.canada.ca/data/en/dataset/522d1b67-30d8-4a34-9b62-5da99b1035e6) | 1,523 | listed as `ogp-bc-aquaculture-licences` |
| 64 | [Province of British Columbia - Boundary Terrestrial](https://open.canada.ca/data/en/dataset/30aeb5c1-4285-46c8-b60b-15b1a6f4258b) | 1,446 | listed as `bc-boundary-terrestrial` |
| 65 | [National Occupational Classification (NOC) 2021 Version 1.0](https://open.canada.ca/data/en/dataset/1feee3b5-8068-4dbb-b361-180875837593) | 1,414 | listed as `ogp-noc-2021` |
| 66 | [Goods and Services Identification Number](https://open.canada.ca/data/en/dataset/2ce347e5-02fd-4487-975d-67a435efdf9b) | 1,409 | listed as `ogp-gsin` |
| 67 | [NuSEDS-New Salmon Escapement Database System](https://open.canada.ca/data/en/dataset/c48669a3-045b-400d-b730-48aafe8c5ee6) | 1,372 | listed as `ogp-nuseds` |
| 68 | [Medium Resolution Digital Elevation Model (MRDEM) - CanElevation Series](https://open.canada.ca/data/en/dataset/18752265-bda3-498c-a4ba-9dfe68cb98da) | 1,348 | listed as `ogp-mrdem` |
| 69 | [Express Entry Permanent Residents – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/52e4b14b-597a-4ecf-a184-23a6e69b0d57) | 1,339 | listed as `ogp-express-entry-prs` |
| 70 | [2024 Public Service Employee Survey Results](https://open.canada.ca/data/en/dataset/7f625e97-9d02-4c12-a756-1ddebb50e69f) | 1,291 | listed as `ogp-pses-2024` |
| 71 | [Canadian Disaster Database](https://open.canada.ca/data/en/dataset/1c3d15f9-9cfa-4010-8462-0d67e493d9b9) | 1,265 | listed as `ogp-disaster-database` |
| 72 | [TERMIUM Plus®, the Government of Canada's terminology and linguistic data bank](https://open.canada.ca/data/en/dataset/94fc74d6-9b9a-4c2e-9c6c-45a5092453aa) | 1,256 | listed as `ogp-termium` |
| 73 | [CIHR Grants and Awards](https://open.canada.ca/data/en/dataset/49edb1d7-5cb4-4fa7-897c-515d1aad5da3) | 1,252 | listed as `ogp-cihr-grants` |
| 74 | [Open Government Analytics](https://open.canada.ca/data/en/dataset/2916fad5-ebcc-4c86-b0f3-4f619b29f412) | 1,248 | listed as `ogp-open-government-analytics` |
| 75 | [National Defence and the Canadian Armed Forces Manual of Abbreviations](https://open.canada.ca/data/en/dataset/976bb4f8-2b63-4150-910c-1f8e094cc83a) | 1,181 | excluded: Internal abbreviations manual |
| 76 | [Financial Performance Data (2024)](https://open.canada.ca/data/en/dataset/3f9e1080-4a08-4c0f-ace7-1b94a1afd61d) | 1,147 | listed as `ogp-financial-performance` |
| 77 | [Transition from Temporary Resident to Permanent Resident Status – Monthly IRCC Updates](https://open.canada.ca/data/en/dataset/1b026aab-edb3-4d5d-8231-270a09ed4e82) | 1,037 | listed as `ogp-tr-to-pr-transitions` |
| 78 | [Television program logs](https://open.canada.ca/data/en/dataset/800106c1-0b08-401e-8be2-ac45d62e662e) | 1,034 | listed as `ogp-tv-program-logs` |
| 79 | [Grade Crossings Inventory](https://open.canada.ca/data/en/dataset/d0f54727-6c0b-4e5a-aa04-ea1463cf9f4c) | 1,012 | listed as `ogp-grade-crossings` |
| 80 | [GC InfoBase - Open Datasets](https://open.canada.ca/data/en/dataset/a35cf382-690c-4221-a971-cf0fd189a46f) | 1,010 | listed as `ogp-gc-infobase` |
| 81 | [Indexes of the National Topographic System of Canada](https://open.canada.ca/data/en/dataset/055919c2-101e-4329-bfd7-1d0c333c0e62) | 1,007 | listed as `ogp-nts-indexes` |
| 82 | [EnerGuide Rating System Open Data](https://open.canada.ca/data/en/dataset/0a7619fd-2ffe-44b5-9027-3dfcec0866fd) | 961 | listed as `ogp-energuide-homes` |
| 83 | [Canadian Vehicle Specifications (CVS)](https://open.canada.ca/data/en/dataset/913f8940-036a-45f2-a5f2-19bde76c1252) | 954 | listed as `ogp-vehicle-specifications` |
| 84 | [Lakes and Rivers (polygons), Boundary files - 2016 Census](https://open.canada.ca/data/en/dataset/d0cdef71-9343-46c3-b2e7-c1ded5907686) | 942 | excluded: 2016 Census boundary layer; superseded by 2021 boundary files and the National Hydro Network |
| 85 | [Annual Crop Inventory](https://open.canada.ca/data/en/dataset/ba2645d5-4458-414d-b196-6303ac06c1c9) | 858 | listed as `ogp-annual-crop-inventory` |
| 86 | [ISED AI Engagement task force reports](https://open.canada.ca/data/en/dataset/df68c04c-c156-44b1-8cf7-cdf532a2ce9b) | 826 | excluded: Consultation reports (publications), not a dataset |
| 87 | [Temporary Foreign Worker Program Labour Market Impact Assessment Statistics 2018-2025](https://open.canada.ca/data/en/dataset/76defa14-473e-41e2-abfa-60021c4d934b) | 775 | listed as `ogp-lmia-statistics` |
| 88 | [High Resolution Digital Elevation Model Mosaic (HRDEM Mosaic) - CanElevation Series](https://open.canada.ca/data/en/dataset/0fe65119-e96e-4a57-8bfe-9d9245fba06b) | 772 | excluded: Mosaic product of HRDEM (ogp-hrdem) |
| 89 | [LiDAR Point Clouds - CanElevation Series](https://open.canada.ca/data/en/dataset/7069387e-9986-4297-9f55-0288e9676947) | 754 | listed as `ogp-lidar-point-clouds` |
| 90 | [Pest Management Regulatory Agency (PMRA) List of Formulants](https://open.canada.ca/data/en/dataset/ededff77-a021-48d6-89a5-cdbcd75fb4ff) | 725 | listed as `ogp-pmra-formulants` |
| 91 | [SSHRC’s Expenditures File](https://open.canada.ca/data/en/dataset/b4e2b302-9bc6-4b33-b880-6496f8cef0f1) | 693 | listed as `ogp-sshrc-expenditures` |
| 92 | [Production and disposition of eggs, monthly](https://open.canada.ca/data/en/dataset/91128b7e-bae0-4659-929e-6fb4bbe8a12a) | 664 | excluded: Single Statistics Canada table; every table is reachable through statcan-wds |
| 93 | [Registered marriage officiants](https://open.canada.ca/data/en/dataset/38ddc983-1bf0-4bee-ad18-07dac8cfe884) | 596 | listed as `on-marriage-officiants` |
| 94 | [Report on the Royal Canadian Mounted Police Pension Plan](https://open.canada.ca/data/en/dataset/d9dbefff-89d7-4618-a824-8884e52f26cb) | 576 | excluded: Annual pension plan report (publication), not a dataset |
| 95 | [2025 - Payments to Medical Practitioners](https://open.canada.ca/data/en/dataset/fa349b87-f7af-1b65-2aa3-f1dffa7b6e3c) | 575 | listed as `nb-medical-practitioner-payments` |
| 96 | [Proactive Publication - Contracts](https://open.canada.ca/data/en/dataset/d8f85d91-7dec-4fd1-8055-483b77225d8b) | 562 | listed as `ogp-proactive-contracts` |
| 97 | [Proactive Disclosure - Grants and Contributions](https://open.canada.ca/data/en/dataset/432527ab-7aac-45b5-81d6-7597107a7013) | 553 | listed as `ogp-proactive-grants` |
| 98 | [Mapping of Goods and Services Identification Number to United Nations Standard Products and Services Code](https://open.canada.ca/data/en/dataset/588eab5b-7b16-4a26-b996-23b955965ffa) | 545 | excluded: Crosswalk companion to GSIN (ogp-gsin) |
| 99 | [Trust companies](https://open.canada.ca/data/en/dataset/203bb08d-fdff-46f6-93ec-00e5d1d76a81) | 537 | excluded: Subset of OSFI 'Who we regulate' (ogp-osfi-regulated) |
| 100 | [Revenues from domestic sales of environmental and clean technology goods and services, by type of good and service, Canada and regions](https://open.canada.ca/data/en/dataset/fc78a825-3386-487a-8d9a-984bf17a4dba) | 529 | excluded: Single Statistics Canada table; every table is reachable through statcan-wds |
