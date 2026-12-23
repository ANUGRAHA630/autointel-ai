# Data Sources

## NHTSA vehicle complaints

- Publisher: National Highway Traffic Safety Administration (NHTSA)
- Information page: https://www.nhtsa.gov/nhtsa-datasets-and-apis
- Endpoint: https://api.nhtsa.gov/complaints/complaintsByVehicle
- Initial scope: make=honda, model=cr-v, modelYear=2019
- Format: JSON, with records in the `results` array
- Record grain: one complaint, identified by `odiNumber` (to be validated)
- Acquisition date: 2026-12-22
- Filename: nhtsa_complaints_honda_crv_2019_20261222.json
- Reported record count: 1116
- Actual record count: Pending verification
- File size: Approximately 1.1 MB
- Acquisition method: HTTP GET using curl
- SHA-256: 7b77be9dd8a16743c1dfc6762de99b054eb5d6f14f80074109f0b2fc6d5a6984
- Usage terms: to be reviewed

## Limitations

- Complaints are consumer reports, not verified defects.
- Counts are not risk rates; they do not account for vehicles on the road.
- The source is live, so counts can change between downloads.
- Summaries may contain personal information; review before publishing.