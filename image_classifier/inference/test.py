from classifier import ImageClassifier

classifier = ImageClassifier()

result = classifier.predict(
    "test.jpeg"
)

print(result.label)
print(result.confidence)