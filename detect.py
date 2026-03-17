import joblib
import sys

# Load trained model
model = joblib.load("phishing_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")


def predict_url(url):
    url_vec = vectorizer.transform([url])
    prediction = model.predict(url_vec)

    return prediction[0]


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python detect.py <URL>")
        sys.exit()

    url = sys.argv[1]

    result = predict_url(url)

    print("\nScanning URL:", url)
    print("Prediction:", result.upper())
