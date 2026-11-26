# Source record template

Add a JSON object with these fields to `catalog/sources.json`:

```json
{
  "id": "stable-unique-id",
  "application_id": "application-id",
  "kind": "exported_artifact | calibration | official_documentation | historical_notes",
  "title": "Human-readable title",
  "availability": "committed | controlled_location | results_recorded | unavailable",
  "evidence_status": "confirmed_export | confirmed_calibration | official_documentation | historical_unverified",
  "version": "exact version or unknown",
  "captured_at": "YYYY-MM-DD",
  "notes": "Scope, sanitization and limitations"
}
```

Optional fields may be added when useful, but do not place credentials, access tokens or sensitive production values in the catalog.
