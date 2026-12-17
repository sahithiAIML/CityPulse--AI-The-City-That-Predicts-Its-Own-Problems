import ee
import requests
import os

PROJECT_ID = "citypulse-ai-518009"

ee.Initialize(project=PROJECT_ID)

area = ee.Geometry.Point([78.4867, 17.3850]).buffer(10000)

image = (
    ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
    .filterBounds(area)
    .filterDate("2026-01-01", "2026-12-17")
    .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 20))
    .sort("CLOUDY_PIXEL_PERCENTAGE")
    .first()
)

if image is None:
    print("No satellite image found.")
else:
    thumbnail_url = image.getThumbURL({
        "bands": ["B4", "B3", "B2"],
        "min": 0,
        "max": 3000,
        "dimensions": 800,
        "region": area,
        "format": "png"
    })

    response = requests.get(thumbnail_url)
    response.raise_for_status()

    os.makedirs("datasets", exist_ok=True)

    with open("datasets/hyderabad_satellite.png", "wb") as file:
        file.write(response.content)

    print("Satellite image saved successfully!")