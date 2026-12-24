---
title: "Ghi chú"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/notes.md
source_hash: "5f9e20b7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1882, Lindemann chứng minh rằng $\pi$ siêu việt, và ông phát biểu định lý tổng quát trong cùng bài báo [@lindemann1882]. Weierstrass công bố một chứng minh đầy đủ và đơn giản hơn vào năm 1885 [@weierstrass1885b]. Chứng minh với một tích phân cho mỗi số mũ có trong cuốn sách của Baker [@baker1975b, Chapter 1], được tái bản năm 1990 [@baker1990]. Cuốn sách của Niven có một chứng minh chi tiết cho bạn đọc biết ít đại số hơn [@niven1956, Chapter 9].

Siegel đưa ra các hàm $E$ vào năm 1929 [@siegel1929]. Ông xử lý được các hàm Bessel, nhưng phương pháp của ông cần một điều kiện khó kiểm tra. Shidlovskii loại bỏ khó khăn này trong những năm 1950, và cuốn sách của ông trình bày lý thuyết đầy đủ [@shidlovskii1989].

Giả thuyết Schanuel được biết đến qua cuốn sách của Lang [@lang1966]. Trang của Sutherland [@sutherland2026schanuel] ghi lại những kiểm tra nào đã được thực hiện đối với chứng minh hình thức tháng 12 năm 2026, và những gì mà chúng không bao quát.

## Đi tiếp từ đây

Chương 5 chứng minh rằng $2^{\sqrt2}$ và $e^\pi$ siêu việt, bằng một kiểu hàm phụ trợ mới. Chương 6 xét các dạng tuyến tính của các lôgarit và cho các cận dưới thay cho “khác không”. T22 chứng minh định lý của Siegel và Shidlovskii.

Trong Mathlib [@mathlib2026], phần giải tích của chứng minh nằm trong tệp `NumberTheory/Transcendental/Lindemann/AnalyticalPart.lean`. Phát biểu chính ở đó là `LindemannWeierstrass.exp_polynomial_approx`. Vành các tổng hình thức là `AddMonoidAlgebra`. Phiên bản ngày 24 tháng 12 năm 2026 còn có định lý đầy đủ, dưới các tên `linearIndependent_exp` và `algebraicIndependent_exp`. Phiên bản mà quyển sách này dùng không có định lý đó.

## Sách khác

Tài liệu [@baker1975b] ngắn và chính xác. Tài liệu [@niven1956] là sách dễ đọc nhất về định lý này. Tài liệu [@shidlovskii1989] là tài liệu tham khảo cho các hàm $E$. Cuốn sách của Bugeaud [@bugeaud2004] có các độ đo tính siêu việt, làm mạnh “khác không” thành một cận dưới.
