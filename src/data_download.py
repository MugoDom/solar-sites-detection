from sentinelhub import SHConfig, BBox, CRS, SentinelHubRequest, DataCollection, MimeType, bbox_to_dimensions

def download_sentinel2_data(bbox_coords, start_date, end_date, resolution=10, output_folder='sentinel_data'):
    # Define bounding box
    bbox = BBox(bbox=bbox_coords, crs=CRS.WGS84)
    image_width, image_height = bbox_to_dimensions(bbox, resolution=resolution)

    # Sentinel Hub config (no credentials needed for public collections)
    config = SHConfig()
    config.sh_client_id = ''
    config.sh_client_secret = ''

    # Evalscript for RGB
    evalscript = """
    // Simple RGB script
    function setup() {
      return {
        input: ["B04", "B03", "B02"],
        output: { bands: 3 }
      };
    }
    function evaluatePixel(sample) {
      return [sample.B04, sample.B03, sample.B02];
    }
    """

    request = SentinelHubRequest(
        data_folder=output_folder,
        evalscript=evalscript,
        input_data=[
            SentinelHubRequest.input_data(
                data_collection=DataCollection.SENTINEL2_L2A,
                time_interval=(start_date, end_date)
            )
        ],
        responses=[SentinelHubRequest.output_response('default', MimeType.TIFF)],
        bbox=bbox,
        size=(image_width, image_height),
        config=config
    )

    response = request.get_data(save_data=True)
    print(f"Downloaded {len(response)} image(s) to '{output_folder}' folder.")