# usecases/student_usecase.py
from domain.entities import Mahasiswa
from infrastructure.student_repository import StudentRepository

class StudentUseCase:
    def __init__(self, repository):
        self.repository = repository

    def _parse_ipk(self, ipk_input) -> float:
        teks = str(ipk_input).strip().replace(",", ".")
        if not teks:
            raise ValueError("IPK wajib diisi!")
        try:
            nilai = round(float(teks), 2)
        except ValueError:
            raise ValueError("IPK harus berupa angka (contoh: 3.75)!")
        if not (0.00 <= nilai <= 4.00):
            raise ValueError("IPK harus berada di rentang 0.00 hingga 4.00!")
        return nilai

    def list_students(self):
        return self.repository.get_all()

    def create_student(self, nim: str, nama: str, prodi: str, angkatan, ipk):
        if not str(nim).strip() or not str(nama).strip() or not str(prodi).strip() or not str(angkatan).strip():
            raise ValueError("Semua field wajib diisi!")
        ipk_valid = self._parse_ipk(ipk)
        mhs = Mahasiswa(
            nim=str(nim).strip(),
            nama=str(nama).strip(),
            prodi=str(prodi).strip(),
            angkatan=int(str(angkatan).strip()),
            ipk=ipk_valid,
        )
        return self.repository.add(mhs)

    def update_student(self, nim: str, nama: str, prodi: str, angkatan, ipk):
        if not str(nim).strip() or not str(nama).strip() or not str(prodi).strip() or not str(angkatan).strip():
            raise ValueError("Semua field wajib diisi!")
        ipk_valid = self._parse_ipk(ipk)
        mhs = Mahasiswa(
            nim=str(nim).strip(),
            nama=str(nama).strip(),
            prodi=str(prodi).strip(),
            angkatan=int(str(angkatan).strip()),
            ipk=ipk_valid,
        )
        return self.repository.update(mhs)

    def delete_student(self, nim: str):
        if not str(nim).strip():
            raise ValueError("NIM tidak boleh kosong!")
        return self.repository.delete(str(nim).strip())