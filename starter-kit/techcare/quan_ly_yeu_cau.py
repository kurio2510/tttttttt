"""Câu 3 & Câu 4: Quản lý yêu cầu hỗ trợ với chức năng Hoàn tác / Làm lại."""


class QuanLyYeuCau:
    def __init__(self):
        self.ds_yeu_cau = []
        self._lich_su = []
        self._lam_lai = []

    def them_yeu_cau(self, ma):
        """Thêm mã yêu cầu vào cuối danh sách và ghi vào lịch sử."""
        self.ds_yeu_cau.append(ma)
        self._lich_su.append(("them", ma))
        # HOAN_THIEN (Câu 4c: xoá lịch sử làm lại khi có thao tác mới)
        return True

    def xoa_yeu_cau(self, ma):
        # HOAN_THIEN (Câu 3b & Câu 4c)
        if ma in self.ds_yeu_cau:
            self.ds_yeu_cau.remove(ma)
            self._lich_su.append(("xoa", ma))
            # HOAN_THIEN (Câu 4c: xoá lịch sử làm lại khi có thao tác mới)
            return True
        return False

    def hoan_tac(self):
        # HOAN_THIEN (Câu 3c & Câu 4a)
        if self._lich_su:
            action, ma = self._lich_su.pop()
            if action == "them":
                self.ds_yeu_cau.remove(ma)
                self._lam_lai.append(("them", ma))
            elif action == "xoa":
                self.ds_yeu_cau.append(ma)
                self._lam_lai.append(("xoa", ma))
            return True
        return False    

    def lam_lai(self):
        # HOAN_THIEN (Câu 4b)
        if self._lam_lai:
            action, ma = self._lam_lai.pop()
            if action == "them":
                self.ds_yeu_cau.append(ma)
                self._lich_su.append(("them", ma))
            elif action == "xoa":
                self.ds_yeu_cau.remove(ma)
                self._lich_su.append(("xoa", ma))
            return True
        return False
