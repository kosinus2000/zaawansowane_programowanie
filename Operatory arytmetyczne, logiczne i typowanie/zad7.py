from dataclasses import dataclass
import requests
API_URL = "https://api.openbrewerydb.org/v1/breweries"


@dataclass
class Brewery:
    id: str
    name: str
    brewery_type: str
    address_1: str | None
    address_2: str | None
    address_3: str | None
    city: str
    state_province: str
    postal_code: str
    country: str
    longitude: int | None
    latitude: int | None
    phone: str | None
    website_url: str | None
    state: str
    street: str | None

    def __str__(self) -> str:
        return f'''
      Id: {self.id}
      Nazwa:  {self.name}
      Rodzaj browaru: {self.brewery_type}
      Miasto: {self.city}
      Adres: {self.address_1}, {self.state_province}
      Kod pocztowy: {self.postal_code}
      Kraj: {self.country}
      Telefon: {self.phone}
      Strona internetowa: {self.website_url}
      Ulica: {self.street}
      '''


response = requests.get(API_URL, params={"per_page": 20})
data = response.json()
lista = []
for item in data:
    lista.append(Brewery(**item))

for ele in lista:
    print(ele)
    print("------------------------------------------------------------------------------------------------------------------------------")
