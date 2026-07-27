import os
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
from sklearn.metrics import confusion_matrix, classification_report
from tensorflow.keras.datasets import fashion_mnist
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.preprocessing import image

print("Версия TensorFlow:", tf.__version__)


# -----------------------------
# 2. Загрузка данных
# -----------------------------
(x_train, y_train_raw), (x_test, y_test_raw) = fashion_mnist.load_data()

classes = [
    'Футболка/топ',
    'Брюки',
    'Пуловер',
    'Платье',
    'Пальто',
    'Сандалии',
    'Рубашка',
    'Кроссовки',
    'Сумка',
    'Ботинки'
]

print(f"Размер обучающей выборки: {len(x_train)}")
print(f"Размер тестовой выборки: {len(x_test)}")
print(f"Размер одного изображения: {x_train[0].shape}")

unique, counts = np.unique(y_train_raw, return_counts=True)
print("\nРаспределение классов в обучающей выборке:")
for label, count in zip(unique, counts):
    print(f"{classes[label]}: {count} ({count / len(y_train_raw) * 100:.1f}%)")

print("\nПримеры изображений:")
plt.figure(figsize=(10, 5))
for i in range(10):
    plt.subplot(2, 5, i + 1)
    plt.imshow(x_train[i], cmap='gray')
    plt.title(classes[y_train_raw[i]], fontsize=9)
    plt.axis('off')
plt.tight_layout()
plt.show()


# -----------------------------
# 4. Предобработка данных
# -----------------------------
# Переводим изображения из матриц 28x28 в векторы длины 784
x_train = x_train.reshape(60000, 784).astype('float32')
x_test = x_test.reshape(10000, 784).astype('float32')

x_train /= 255.0
x_test /= 255.0

y_train = keras.utils.to_categorical(y_train_raw, 10)
y_test = keras.utils.to_categorical(y_test_raw, 10)


# -----------------------------
# 5. Построение модели
# -----------------------------
model = keras.Sequential([
    keras.Input(shape=(28 * 28,)),
    keras.layers.Dense(256, activation='relu', name='hidden_layer_1'),
    keras.layers.Dropout(0.3, name='dropout_layer'),
    keras.layers.Dense(10, activation='softmax', name='output_layer')
])

print("\nАрхитектура модели:")
model.summary()


# -----------------------------
# 6. Параметры обучения
# -----------------------------
model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=0.001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

early_stopping = EarlyStopping(
    monitor='val_loss',
    patience=5,
    restore_best_weights=True,
    verbose=1
)

history = model.fit(
    x_train,
    y_train,
    epochs=30,
    batch_size=256,
    validation_split=0.2,
    callbacks=[early_stopping],
    verbose=1
)


# -----------------------------
# 8. Оценка качества модели
# -----------------------------
test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
print(f"\nТочность на тестовых данных: {test_accuracy:.4f} ({test_accuracy * 100:.2f}%)")
print(f"Потери на тестовых данных: {test_loss:.4f}")

predictions = model.predict(x_test, verbose=0)
predicted_labels = np.argmax(predictions, axis=1)
true_labels = np.argmax(y_test, axis=1)

cm = confusion_matrix(true_labels, predicted_labels)
print("\nОтчет о классификации:")
print(classification_report(true_labels, predicted_labels, target_names=classes))


# -----------------------------
# 9. Анализ обучения
# -----------------------------
history_dict = history.history
epochs = range(1, len(history_dict['loss']) + 1)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(epochs, history_dict['loss'], 'bo-', label='Тренировочные потери')
plt.plot(epochs, history_dict['val_loss'], 'ro-', label='Валидационные потери')
plt.title('Потери во время обучения')
plt.xlabel('Эпоха')
plt.ylabel('Loss')
plt.legend()
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
plt.plot(epochs, history_dict['accuracy'], 'bo-', label='Тренировочная точность')
plt.plot(epochs, history_dict['val_accuracy'], 'ro-', label='Валидационная точность')
plt.title('Точность во время обучения')
plt.xlabel('Эпоха')
plt.ylabel('Accuracy')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()


# -----------------------------
# 10. Матрица ошибок
# -----------------------------
plt.figure(figsize=(10, 8))
plt.imshow(cm, cmap='Blues')
plt.title('Матрица ошибок')
plt.xlabel('Предсказанные метки')
plt.ylabel('Истинные метки')
plt.xticks(np.arange(len(classes)), classes, rotation=45, ha='right')
plt.yticks(np.arange(len(classes)), classes)

for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):
        plt.text(j, i, str(cm[i, j]), ha='center', va='center')

plt.colorbar()
plt.tight_layout()
plt.show()


# -----------------------------
# 11. Примеры предсказаний на тестовых данных
# -----------------------------
print("\nПримеры распознавания на тестовых данных:")
plt.figure(figsize=(12, 6))
for i in range(8):
    plt.subplot(2, 4, i + 1)
    plt.imshow(x_test[i].reshape(28, 28), cmap='gray')
    predicted_class = predicted_labels[i]
    true_class = true_labels[i]
    plt.title(f"Прогноз: {classes[predicted_class]}\nИстина: {classes[true_class]}", fontsize=8)
    plt.axis('off')
plt.tight_layout()
plt.show()


# -----------------------------
# 12. Функция для распознавания своей картинки
# -----------------------------
def predict_clothing(img_path, model, class_names):
    img = image.load_img(img_path, target_size=(28, 28), color_mode='grayscale')
    x = image.img_to_array(img)
    x = x.reshape(1, 784)
    x = 255 - x  # инверсия, как в примере notebook
    x = x.astype('float32') / 255.0

    prediction = model.predict(x, verbose=0)
    predicted_index = np.argmax(prediction)
    confidence = float(np.max(prediction))

    plt.figure(figsize=(3, 3))
    plt.imshow(img, cmap='gray')
    plt.title(f"{class_names[predicted_index]}\nУверенность: {confidence:.2%}")
    plt.axis('off')
    plt.show()

    print(f"Предсказанный класс: {class_names[predicted_index]}")
    print(f"Уверенность модели: {confidence:.2%}")


# -----------------------------
# 13. Проверка на собственной картинке
# -----------------------------
# Чтобы протестировать сеть на своей картинке,
# положите файл в папку со скриптом и раскомментируйте строки ниже.
# Например, можно использовать имя tshirt.jpg
#
# custom_image = 'tshirt.jpg'
# if os.path.exists(custom_image):
#     predict_clothing(custom_image, model, classes)
# else:
#     print(f"Файл {custom_image} не найден")


# -----------------------------
# 14. Сохранение модели
# -----------------------------
model.save('fashion_mnist_model.keras')
print("\nМодель сохранена в файл fashion_mnist_model.keras")
