"""TensorFlow 2 beginner quickstart.
https://www.tensorflow.org/tutorials/quickstart/beginner
"""
import tensorflow as tf
print("TensorFlow version:", tf.__version__)

# 1. Load and prepare the MNIST dataset (pixel values 0-255 -> 0.0-1.0)
mnist = tf.keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()
x_train, x_test = x_train / 255.0, x_test / 255.0

# 2. Build a sequential model
model = tf.keras.models.Sequential([
    tf.keras.layers.Flatten(input_shape=(28, 28)),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(10),
])

# Peek at raw logits / softmax probabilities for the first example
predictions = model(x_train[:1]).numpy()
print("Initial logits:", predictions)
print("Initial probs :", tf.nn.softmax(predictions).numpy())

loss_fn = tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True)
print("Initial loss  :", loss_fn(y_train[:1], predictions).numpy())

# 3. Compile
model.compile(optimizer='adam', loss=loss_fn, metrics=['accuracy'])

# 4. Train
model.fit(x_train, y_train, epochs=5)

# 5. Evaluate
print("\n=== Evaluation on test set ===")
model.evaluate(x_test, y_test, verbose=2)

# 6. Wrap with softmax to return probabilities
probability_model = tf.keras.Sequential([model, tf.keras.layers.Softmax()])
print("\nProbabilities for first 5 test images:")
print(probability_model(x_test[:5]).numpy().round(3))
print("True labels:", y_test[:5])
