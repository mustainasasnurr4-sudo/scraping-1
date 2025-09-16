import requests
from bs4 import BeautifulSoup

def scrape_cna_article(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
    except Exception as e:
        print("Gagal mengambil halaman:", e)
        return

    soup = BeautifulSoup(resp.text, 'html.parser')

    # Ambil judul: tag h1 dengan teks
    judul_tag = soup.find('h1')
    judul = judul_tag.get_text(strip=True) if judul_tag else "Judul tidak ditemukan"

    # Ambil deskripsi: biasanya paragraf p pertama setelah judul
    # bisa juga memakai class khusus jika ada
    # di halaman ini deskripsi ada tepat setelah judul di elemen <p>
    deskripsi_tag = judul_tag.find_next('p') if judul_tag else None
    deskripsi = deskripsi_tag.get_text(strip=True) if deskripsi_tag else "Deskripsi tidak ditemukan"

    print("Judul    :", judul)
    print("Deskripsi:", deskripsi)


if __name__ == "__main__":
    url = "https://www.inews.id/inews-tv/buletin/hadapi-gugatan-ijazah-senilai-rp125-triliun-gibran-tunjuk-3-pengacara-pribadi"
    scrape_cna_article(url)
