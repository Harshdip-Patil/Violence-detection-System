import h5py

# Load the .h5 file
with h5py.File('violence_detection_model.h5', 'r') as f:
    # Check attributes for training information
    if 'keras_version' in f.attrs:
        keras_version = f.attrs['keras_version']
        print("Keras version:", keras_version)
    if 'backend' in f.attrs:
        backend = f.attrs['backend']
        print("Backend:", backend)
