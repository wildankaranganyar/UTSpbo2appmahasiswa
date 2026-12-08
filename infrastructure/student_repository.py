# infrastructure/student_repository.py
from domain.entities import Mahasiswa
import requests

class StudentRepository:
    def __init__(self, base_url: str = "https://6b0e42149c7de9cee405fce2.mockapi.io/student", timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _find_record_id_by_nim(self, nim: str) -> str:
        response = requests.get(self.base_url, timeout=self.timeout)
        response.raise_for_status()
        target_nim = str(nim).strip()
        for item in response.json():
            if str(item.get("nim", "")).strip() == target_nim:
                return str(item.get("id"))
        raise ValueError(f"Mahasiswa dengan NIM {target_nim} tidak ditemukan di API.")

    def _parse_ipk(self, raw_ipk) -> float:
        try:
            nilai = round(float(str(raw_ipk).replace(",", ".")), 2)
        except ValueError:
            nilai = 0.00
        return max(0.00, min(4.00, nilai))

    def _to_api_payload(self, mhs: Mahasiswa) -> dict:
        # Menyesuaikan key dari Entity Mahasiswa (prodi) ke skema MockAPI.io (jurusan)
        data = mhs.to_dict()
        if "prodi" in data:
            data["jurusan"] = data.pop("prodi")
        return data

    def get_all(self) -> list[Mahasiswa]:
        response = requests.get(self.base_url, timeout=self.timeout)
        response.raise_for_status()
        hasil = []
        for item in response.json():
            # Membaca key 'jurusan' dari MockAPI (atau 'prodi' sebagai cadangan)
            prodi_val = item.get("jurusan") or item.get("prodi") or ""
            hasil.append(
                Mahasiswa(
                    nim=str(item.get("nim", "")).strip(),
                    nama=str(item.get("nama", "")).strip(),
                    prodi=str(prodi_val).strip(),
                    angkatan=int(item.get("angkatan", 0)),
                    ipk=self._parse_ipk(item.get("ipk", 0.0)),
                )
            )
        return hasil

    def add(self, mhs: Mahasiswa) -> bool:
        response = requests.post(
            self.base_url,
            json=self._to_api_payload(mhs),
            timeout=self.timeout,
        )
        response.raise_for_status()
        return True

    def update(self, mhs: Mahasiswa) -> bool:
        record_id = self._find_record_id_by_nim(mhs.nim)
        response = requests.put(
            f"{self.base_url}/{record_id}",
            json=self._to_api_payload(mhs),
            timeout=self.timeout,
        )
        response.raise_for_status()
        return True

    def delete(self, nim: str) -> bool:
        record_id = self._find_record_id_by_nim(nim)
        response = requests.delete(
            f"{self.base_url}/{record_id}",
            timeout=self.timeout,
        )
        response.raise_for_status()
        return True