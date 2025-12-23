# Fiona

**Fiona** is a Python library that provides an API for reading and writing geospatial vector data (like Shapefiles, GeoJSON, etc.). It is the Python implementation of **GDAL/OGR** vector data reading/writing APIs. It focuses on fast and simple access to file records and metadata.

***

## Key Concepts and Structures

| Concept | Description |
| :--- | :--- |
| **`Collection`** | The main object returned when opening a raster file. It is a container that acts as an **iterator** over the file's *features* (records). |
| **`Feature`** | A Python dictionary that represents a geospatial record (like a point, line, or polygon), following the **GeoJSON** standard. Contains the keys `'geometry'` and `'properties'`. |
| **`Schema`** | A dictionary that defines the file structure, including the **geometry type** (`'geometry'`: 'Point', 'LineString', 'Polygon', etc.) and the **data types** of properties (`'properties'`). |

***

## Functions

Below are the most relevant functions and methods for interacting with vector data:

### I/O and Metadata
| Function/Method | Primary Use |
| :--- | :--- |
| **`fiona.open(path, mode='r')`** | **Opens** a vector file for reading (`'r'`), writing (`'w'`) or appending (`'a'`). **Key to the library.** |
| **`.crs`** | Attribute that returns the Coordinate Reference System (CRS) of the opened file. |
| **`.schema`** | Attribute that returns the file **schema**, crucial for creating new files. |
| **`fiona.listlayers(path)`** | Lists all layers contained in a container file (e.g., a GeoPackage or CAD file). |

### Reading and Writing
| Collection Method | Primary Use |
| :--- | :--- |
| **`list(src)`** | Allows **iterating over features** (records) in the file. Using `list(src)` reads all *features* into memory. |
| **`.read(N)`** | Reads the *N-th* record by index. |
| **`.write(feature)`** | **Writes** a GeoJSON-type *feature* dictionary to the file (when opened in `'w'` or `'a'` mode). |
| **`fiona.where()`** | Filtering *features* using an **SQL query** expression (GDAL/OGR *where* clause). |
| **`.bounds`** | Attribute that returns the **bounding box coordinates** of the *dataset*. |

### Geometries
| Concept/Function | Description |
| :--- | :--- |
| **`fiona.transform.transform()`** | Function to transform coordinates between different Coordinate Reference Systems (CRS). |
| **Geometry** | Stored as a standard **GeoJSON dictionary** within the *feature* (`'geometry': {'type': ..., 'coordinates': ...}`). |


# GeoPandas

GeoPandas is an *open source* library that facilitates working with geospatial data in Python, extending the functionality of **pandas** to allow spatial operations.

***

## Main Classes

| Class | Description |
| :--- | :--- |
| **`GeoSeries`** | A `pandas.Series` that contains geometric objects (Points, Lines, Polygons). Includes methods for geometric operations. |
| **`GeoDataFrame`** | A `pandas.DataFrame` that includes a special column of type `GeoSeries` called **`'geometry'`**. It is the main structure for vector data. |

***

## Functions

Below are the most relevant functions for geospatial data manipulation and analysis:

### I/O and Conversion
| Function/Method | Primary Use |
| :--- | :--- |
| `geopandas.read_file()` | Reading geospatial files (Shapefile, GeoJSON, etc.) into a `GeoDataFrame`. |
| `gpd.to_crs(crs)` | **Projection Transformation:** Changes the Coordinate Reference System (CRS) of the object. |
| `.to_file(path)` | Writing the `GeoDataFrame` to a geospatial file. |

### Geometric Operations and Attributes
| GeoSeries Method | Description |
| :--- | :--- |
| **`.buffer(distance)`** | Creates a buffer area around each geometry. |
| **`.area`** | Calculates the area of each geometry (useful for Polygons). |
| **`.length`** | Calculates the length of each geometry (useful for Lines). |
| **`.centroid`** | Returns the centroid (center point) of each geometry. |

### Advanced Spatial Analysis
| Function/Method | Primary Use |
| :--- | :--- |
| **`gpd.sjoin()`** | **Spatial Join:** Combines two `GeoDataFrames` based on the spatial relationship between their geometries (`intersects`, `within`, `contains`, etc.). |
| **`gpd.overlay(df1, df2, how='union')`** | **Overlay Operations:** Performs GIS-type analysis like `union`, `intersection`, `difference`, and `symmetric_difference` between two layers. |
| **`.dissolve(by='column')`** | **Dissolve Geometries:** Groups rows based on an attribute and merges their geometries into one (e.g., combine all polygons of a state). |
| **`.clip(mask)`** | Clips geometries from a `GeoDataFrame` using the boundary of another masking `GeoDataFrame`. |


# Rasterio

**Rasterio** is a Python library for reading and writing geospatial raster data (like GeoTIFF, satellite images, and elevation models) efficiently. It provides an API based on **NumPy** N-dimensional *arrays* and **GeoJSON** objects, acting as a high-level *wrapper* for GDAL.

***

## Key Concepts and Structures

| Concept | Description |
| :--- | :--- |
| **Dataset** | The main object representing the opened raster file. Contains pixel data and all **geospatial metadata** (CRS, Affine Transform). |
| **Bands** | Individual raster layers (e.g., red, green, blue, infrared bands). Read/write methods operate on them. |
| **`profile`** | A dictionary that defines the raster structure (e.g., width, height, number of bands, CRS, data type, *nodata*). Essential for writing. |
| **`transform`** | The **Affine Transform** (3x3 matrix) that maps array row and column coordinates (pixel space) to geographic coordinates (map space). |

***

## Functions

Below are the most relevant functions and methods for raster data handling:

### I/O and Metadata
| Function/Method | Primary Use |
| :--- | :--- |
| **`rasterio.open(path)`** | **Opens** a raster file (like a GeoTIFF) as a **Dataset** object for reading, writing, or both. Recommended to use as context manager (`with`). |
| **`.read(band_index)`** | Reads pixel data from one or more bands and returns them as a **NumPy array**. |
| **`.write(array, band_index)`** | Writes a **NumPy array** to a raster file band. |
| **`.profile`** | Attribute that returns the metadata dictionary (profile) of the file. |
| **`.crs`** | Attribute that returns the Coordinate Reference System (CRS) of the raster. |

### Processing and Manipulation
| Function/Method | Primary Use |
| :--- | :--- |
| **`rasterio.merge()`** | Combines multiple raster files or arrays into a single raster. |
| **`rasterio.mask()`** | **Clips a raster** using vector geometries (e.g., GeoJSON or GeoPandas shapes). Areas outside geometries are set to *nodata*. |
| **`rasterio.warp.reproject()`** | **Reprojection:** Changes the CRS and optionally the resolution and area of a raster. |
| **`rasterio.features.shapes()`** | Extracts vector geometries (polygons) from pixel values in a raster (useful for vectorizing masks or classifications). |
| **`rasterio.windows.Window`** | Allows defining a raster subregion (a "window") for **efficient reading and writing**, without loading the entire file into memory. |


### Mercantile
**Mercantile** is a specialized library for working with the **Web Mercator tile grid (EPSG:3857)**, following the standard commonly used by web map services like Google Maps, OpenStreetMap, or Bing.

| Object/Function | Primary Use |
| :--- | :--- |
| **`mercantile.tile()`** | Calculates the **tile** (coordinates $x, y, z$) that contains given latitude and longitude. |
| **`mercantile.bounds()`** | Calculates the **bounding box** in WGS84 coordinates for a specific tile. |
| **`mercantile.tiles()`** | Generates an **iterator** of all tiles within a bounding box or zoom range. |
| **`mercantile.feature()`** | Returns the tile as a **GeoJSON** geometry for visualization or processing. |
| **Focus** | Essential for **synchronizing data** with web map servers, *caching*, and *tiling* processing. |

---

### Cartopy
**Cartopy** is a library for **map creation and geospatial data visualization** in Python. It is an extension of `matplotlib`, specialized in coordinate systems and cartographic projections.

| Class/Method | Primary Use |
| :--- | :--- |
| **`cartopy.crs`** | Core module for defining and interacting with **Coordinate Reference Systems (CRS)** and **Projections** (e.g., `PlateCarree`, `Orthographic`). |
| **`ax.set_global()`** | Adjusts map bounds to show the complete globe in the selected projection. |
| **`ax.coastlines()`** | Adds coastlines to the map, loading predefined vector data. |
| **`ax.add_feature()`** | Adds predefined geographic features (countries, lakes, rivers, borders) to the map. |
| **Focus** | Provide precise and elegant projections for **scientific publications and meteorological/climatic analysis**. |

---

### GeoViews
**GeoViews** is an extension of the interactive visualization library **HoloViews**, optimized for geospatial data. It allows visualization of **GeoPandas** and **xarray** data (with `rioxarray`) with **interactive capabilities** for *zoom*, *pan*, and selection.

| Class/Function | Primary Use |
| :--- | :--- |
| **`gviews.Points(data)`** | Creating visualization elements for point data (e.g., coordinates). |
| **`gviews.Polygons(data)`** | Creating visualization elements for polygon or vector data. |
| **`gviews.Image(data)`** | Visualization of raster data (`xarray.DataArray`). |
| **`gviews.operation.reproject()`** | Interactive reprojection of visualization elements on the canvas. |
| **Focus** | Generate complex **interactive visualizations** with minimal code and the ability to link multiple views (chart + map). |