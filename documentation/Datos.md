# Fundamentals of Geospatial Data: Vector vs. Raster

Geospatial information is fundamentally organized into two key structures: **Vector Data** and **Raster Data**.

---

## 1. Vector Data

Vector data represents geospatial information through **discrete geometric entities** (points, lines, and polygons). Each entity is defined by its **spatial coordinates** and associated **attributes**, allowing for high positional precision.

[Image of vector data illustration showing points, lines, and polygons]


| Geometry Type | Description | Common Examples |
| :--- | :--- | :--- |
| **Points** | Represent discrete locations in space (X, Y coordinate). | Cities, water wells, store locations. |
| **Lines** | Represent linear elements that connect two or more points. | Roads, rivers, administrative boundaries, transportation routes. |
| **Polygons** | Represent closed and defined areas or regions. | Land parcels, countries, national parks, lakes. |

### Common Vector Formats

| Format | Base | Primary Use |
| :--- | :--- | :--- |
| **Shapefile (ESRI)** | Consists of multiple files (.shp, .shx, .dbf, etc.) that contain the geometry and attribute table. | It is the **most common** vector format and widely compatible in GIS systems due to its versatility. |
| **GeoJSON** | Based on the **JSON** standard. It is a lightweight text format, readable by both humans and machines. | Widely used in **web applications** (WebGIS) and data exchange platforms for its simplicity. |

**GeoJSON Example:**

```json
{
  "type": "Feature",
  "geometry": {
    "type": "Point",
    "coordinates": [125.6, 10.1]
  },
  "properties": {
    "name": "Dinagat Islands"
  }
}
```

| **KML (Keyhole Markup Language)** | Based on **XML**. | Primarily used for **visualization** of geospatial data in applications like Google Earth. |

---

## 2. Raster Data

Raster data represents geospatial information as a **matrix of cells or pixels** regularly spaced in a grid. Each cell contains a **unique value** that represents a property or attribute at that location.

| Raster Type | Cell Value Description | Applications |
| :--- | :--- | :--- |
| **Satellite Images** | The value represents **color or light intensity** (spectral bands). | Remote sensing, vegetation monitoring, land use classification. |
| **Digital Elevation Models (DEM)** | The value represents **altitude or elevation** at that point. | Terrain profile generation, slope calculation, visibility analysis. |
| **Climate Maps** | The value represents a climatic variable (temperature, precipitation) in the cell area. | Spatial pattern analysis and climatic predictive models. |

### Common Raster Formats

| Format | Key Characteristics | Considerations |
| :--- | :--- | :--- |
| **TIFF (Tagged Image File Format)** | Commonly used in GIS. Stores data in grid form and can contain a **single band** (e.g., elevation) or **multiple bands** (e.g., RGB color). | It is a flexible format that allows storage of various types of geographic information. |
| **JPEG (Joint Photographic Experts Group)** | Format optimized for image compression. | Although used in GIS, its **lossy compression** can reduce quality and precision of geographic data compared to lossless formats. |