import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '0'

print("Step 1: Importing tensorflow...")
import tensorflow as tf
print("TF Version:", tf.__version__)

print("Step 2: Loading model...")
try:
    model = tf.keras.models.load_model("model/dog_skin_model.h5")
    print("Step 3: Success!")
    print("Output shape:", model.output_shape)
    print("Number of classes:", model.output_shape[-1])
except Exception as e:
    print("FAILED:", str(e))

print("Done.")