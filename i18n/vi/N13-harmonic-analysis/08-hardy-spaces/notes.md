---
title: "Ghi chú"
source: content/N13-harmonic-analysis/08-hardy-spaces/notes.md
source_hash: "3c6788ee"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các không gian Hardy cổ điển gồm các hàm giải tích trong hình tròn. Hardy và F. Riesz đứng ở điểm khởi đầu của lý thuyết đó, một chủ đề của N29. Năm 1972 Fefferman và Stein đặc trưng $H^1(\mathbb{R}^n)$ bằng các hàm cực đại và bằng các phép biến đổi Riesz, và họ chứng minh tính đối ngẫu với BMO [@feffermanstein1972]. Fefferman đã công bố tính đối ngẫu này vào năm 1971 [@fefferman1971b]. Coifman tìm ra phân tích nguyên tử trên đường thẳng vào năm 1974 [@coifman1974], và Latter mở rộng nó lên $\mathbb{R}^n$ vào năm 1978 [@latter1978]. Năm 2005 Bownik chỉ ra rằng một cận đều cho các nguyên tử không kéo theo một cận trong $H^1$ [@bownik2005].

Bổ đề div-curl của Murat và Tartar dùng sự khử nhau trong $E \cdot B$ cho các giới hạn yếu [@murat1978]. Cho $E^k \to E$ và $B^k \to B$ yếu trong $L^2$ với $\operatorname{div} E^k = 0$ và $\operatorname{curl} B^k = 0$. Khi đó $E^k \cdot B^k \to E \cdot B$ theo nghĩa phân bố. Coifman, Lions, Meyer và Semmes chứng minh vào năm 1993 rằng các tích như vậy thuộc $H^1$ [@coifmanlions1993].

## Đi tiếp từ đây

Chương 9 chặn các toán tử Calderón-Zygmund trên $L^p$ với các hàm trọng. N29 trình bày các không gian Hardy của hình tròn, và N11 dùng các định thức của các đạo hàm cấp hai cho các phương trình phi tuyến.

## Sách khác

Cuốn [@stein1993, Chapters III and IV] trình bày $H^p$ với mọi $p \le 1$ và tính đối ngẫu với BMO. Cuốn [@grafakos2014b, Chapters 2 and 3] có nhiều chi tiết hơn.

Mathlib có các không gian $L^p$ và các tích chập [@mathlib2026], nhưng không có nguyên tử và không có không gian $H^1(\mathbb{R}^n)$.
