import requests

def test_update_user():
    url = "https://reqres.in/api/users/2"
    payload = { "name": "John", "job": "Developer" }

    response = requests.put(url, json=payload)

    if response.status_code == 200:
        data = response.json()
        if data.get("job") == "Developer":
            print("✅ Test réussi : Utilisateur mis à jour avec succès.")
        else:
            print("❌ Test échoué : Le champ 'job' est incorrect :", data.get("job"))
    else:
        print("❌ Test échoué : Status code inattendu :", response.status_code)

if __name__ == "__main__":
    test_update_user()
