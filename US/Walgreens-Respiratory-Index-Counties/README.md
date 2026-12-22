# All states: Walgreens Respiratory Index (counties)

The same weekly surge scores as the [states version](../Walgreens-Respiratory-Index-States/), for about 3,400 counties. See that README for what the data is and why we save it.

- **Table we save:** https://services5.arcgis.com/cd1xypoX1AbRtEm7/arcgis/rest/services/Respiratory_Index_CountyStateData/FeatureServer/0

## Columns

| Column | Meaning |
|---|---|
| `CNTY_FIPS`, `CNTY_NAME`, `STATE_NAME_ABBV` | The county |
| `FluScore`, `CovidScore`, `OverallScore`, `Cold_Flu_SalesScore` | Surge scores, as in the states version |
| `UpdateDate` | The week the scores describe (its Saturday), e.g. `12/19/2026` |
| `Shape__Area`, `Shape__Length` | Map details |
