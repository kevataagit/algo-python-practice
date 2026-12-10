def hitung_domain_email(emails):
    hasil = {}
    for email in emails:
        domain = email.split("@")[1]
        hasil[domain] = hasil.get(domain, 0) + 1
    return hasil

daftar_email = [
    "andi@gmail.com",
    "budi@student.trunojoyo.ac.id",
    "citra@yahoo.com",
    "dewi@student.trunojoyo.ac.id",
    "eko@gmail.com"
]

print(hitung_domain_email(daftar_email))