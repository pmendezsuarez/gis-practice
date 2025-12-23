# PostGIS: Key Technical Documentation

PostGIS is an extension that adds **spatial objects** capabilities to the **PostgreSQL** relational database, allowing storing, indexing, and querying geospatial data directly in SQL.

## Key Functions

PostGIS power resides in its extensive collection of SQL functions. Here are some of the most used ones, grouped by their functionality:

### A. Constructors and Geometry

| Function | Description | Usage Example (SQL) |
| :--- | :--- | :--- |
| **`ST_GeomFromText()`** | Creates a *geometry* object from its text representation (WKT, WKB). **Essential** for data insertion. | `SELECT ST_GeomFromText('POINT(-74 40)', 4326);` |
| **`ST_AsGeoJSON()`** | Converts a geometry to GeoJSON format (useful for web APIs). | `SELECT ST_AsGeoJSON(geom_col);` |
| **`ST_SRID()`** | Returns the Spatial Reference System (SRID) of a geometry. | `SELECT ST_SRID(geom_col);` |
| **`ST_Transform()`** | Reprojects a geometry from one SRID to another. | `SELECT ST_Transform(geom_col, 3857);` |

### B. Spatial Relations (Searches and Filters)

These functions return `TRUE` or `FALSE` and are the basis for spatial filters, leveraging the GiST index.

| Function | Description | Usage Example (SQL) |
| :--- | :--- | :--- |
| **`ST_Intersects()`** | Verifies if two geometries overlap or touch. | `SELECT * FROM layers WHERE ST_Intersects(geom_a, geom_b);` |
| **`ST_Contains()`** | Verifies if geometry A completely contains geometry B. | `SELECT * FROM countries WHERE ST_Contains(country, city);` |
| **`ST_DWithin()`** | One of the most important: verifies if two geometries are within a specified distance (ideal for indexed proximity queries). | `SELECT * FROM wells WHERE ST_DWithin(well_geom, 'POINT(x y)', 1000);` |
| **`ST_Distance()`** | Calculates the minimum distance between two geometries. | `SELECT ST_Distance(geom_a, geom_b);` |

### C. Analysis and Geoprocessing

These functions modify or create new geometries.

| Function | Description | Usage Example (SQL) |
| :--- | :--- | :--- |
| **`ST_Buffer()`** | Creates a buffer area around a geometry. | `SELECT ST_Buffer(geom_col, 50);` |
| **`ST_Union()`** | Combines multiple geometries into a single one (dissolve). | `SELECT ST_Union(geom_col) FROM tables;` |
| **`ST_Area()` / `ST_Length()`** | Calculates the area of a polygon or the length of a line. | `SELECT ST_Area(geom_col);` |
| **`ST_Centroid()`** | Calculates the centroid (center point) of a geometry. | `SELECT ST_Centroid(geom_col);` |