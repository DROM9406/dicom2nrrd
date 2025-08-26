def convert_dicom_to_nrrd(dicom_path, output_path, output_filename=None):
    """
    Converts DICOM (file or series) to NRRD format.
    Works for both single DICOM files and DICOM series directories.
    """
    try:
        if os.path.isfile(dicom_path):
            # Single DICOM file
            image = sitk.ReadImage(dicom_path)
            print(f"Single file - Dimensions: {image.GetDimension()}D, Size: {image.GetSize()}")
            
            if output_filename:
                output_file = os.path.join(output_path, output_filename)
            else:
                base_name = os.path.splitext(os.path.basename(dicom_path))[0]
                output_file = os.path.join(output_path, base_name + '.nrrd')
                
        elif os.path.isdir(dicom_path):
            # DICOM series directory
            reader = sitk.ImageSeriesReader()
            dicom_names = reader.GetGDCMSeriesFileNames(dicom_path)
            reader.SetFileNames(dicom_names)
            image = reader.Execute()
            print(f"Series - Dimensions: {image.GetDimension()}D, Size: {image.GetSize()}")
            
            if output_filename:
                output_file = os.path.join(output_path, output_filename)
            else:
                dir_name = os.path.basename(os.path.normpath(dicom_path))
                output_file = os.path.join(output_path, dir_name + '.nrrd')
        else:
            raise ValueError(f"Path not found: {dicom_path}")

        # Write NRRD file
        sitk.WriteImage(image, output_file)
        print(f'Converted: {output_file}')
        print(f'Spacing: {image.GetSpacing()}')
        
    except Exception as e:
        print(f'Failed conversion for {dicom_path}: {e}')
