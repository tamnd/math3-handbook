---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/07-spectral-theory/notes.md
source_hash: "ec4cb71f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1931, Koopman chuyển một dòng thành một nhóm các toán tử unita [@koopman1931]. Một năm sau, ông và von Neumann mô tả tính trộn yếu bằng việc không có trị riêng [@koopmanvonneumann1932]. Halmos và von Neumann chứng minh @thm:kpm-halmos-von-neumann năm 1942 [@halmosvonneumann1942]. Herglotz tìm ra @thm:kpm-herglotz năm 1911, cho các chuỗi lũy thừa có phần thực dương [@herglotz1911]. Về @thm:kpm-wiener, hãy xem cuốn sách của Wiener [@wiener1933].

Năm 1927, Wiener nghiên cứu phổ của một dãy qua các tương quan của nó [@wiener1927]. Trong phần thứ hai của cùng bài báo đó, Mahler xét dãy cho tính chẵn lẻ của số các chữ số một trong cơ số $2$, và ông tìm ra các quy tắc @eq:kpm-morse-rules [@mahler1927]. Năm 1938, Wiener và Wintner dựng các độ đo kỳ dị có các hệ số dần tới $0$ [@wienerwintner1938]. Kakutani nghiên cứu các phép dịch của các dãy kiểu Thue-Morse năm 1967 [@kakutani1967].

## Đi tiếp đến đâu

Chương 8 định nghĩa entropy, và entropy phân biệt được các hệ có cùng toán tử. Chương 9 nghiên cứu các đẳng cấu, và Chương 10 nghiên cứu các nhân tử thuộc một loại tổng quát hơn. Định lý Herglotz được xét lại trong N8. Định lý phổ cho mọi toán tử chuẩn tắc bị chặn nằm trong N12, và các đặc trưng của các nhóm compact nằm trong N13. Về các quá trình ngẫu nhiên có một độ đo phổ, hãy xem P4.

Cũng có các hệ trộn với một hàm $f$ mà độ đo $\sigma_f$ không có mật độ, chẳng hạn một số hệ Gauss. Một hệ Gauss được tạo từ một độ đo đối xứng trên đường tròn. Hãy xem Chương 14 trong cuốn sách của Cornfeld, Fomin và Sinai [@cornfeld1982].

## Sách khác

Các bài giảng của Halmos là một cuốn sách ngắn và ra đời sớm về chủ đề này [@halmos1956]. Walters trình bày đẳng cấu phổ trong Chương 2 và phổ rời rạc trong Chương 3 [@walters1982], còn Cornfeld, Fomin và Sinai có cả một phần về phổ [@cornfeld1982]. Cuốn sách của Queffélec nói về các phép thế [@queffelec2010]. Hãy xem thêm Einsiedler và Ward [@einsiedler2011] và Petersen [@petersen1983].

Mathlib có toán tử $U_T$ dưới dạng phép đẳng cự `MeasureTheory.Lp.compMeasurePreservingₗᵢ` [@mathlib2026].
