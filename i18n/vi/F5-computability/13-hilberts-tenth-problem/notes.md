---
title: "Ghi chú"
source: content/F5-computability/13-hilberts-tenth-problem/notes.md
source_hash: "76d504cf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert đặt bài toán ở vị trí thứ mười trong danh sách năm 1900 của ông [@hilbert1902b]. Davis đưa ra dạng chuẩn của mình năm 1953 và phỏng đoán rằng các tập c.e. là Diophantus [@davis1953]. Robinson nghiên cứu sự tăng trưởng theo hàm mũ năm 1952 [@robinson1952], và Putnam tìm ra mẹo cho các giá trị dương [@putnam1960]. Davis, Putnam và Robinson chứng minh năm 1961 rằng các tập c.e. là Diophantus mũ [@davisputnamrobinson1961], và Matiyasevich hoàn tất chứng minh năm 1970 [@matiyasevich1970]. Bài trình bày năm 1973 của Davis, với các dãy Pell thay cho các số Fibonacci, là chứng minh của chương này [@davis1973]. Jones, Sato, Wada và Wiens viết ra đa thức cho các số nguyên tố [@jones1976], Jones viết ra các phương trình phổ dụng [@jones1982], còn Jones và Matiyasevich đưa ra chứng minh bằng máy thanh ghi [@jonesmatiyasevich1984].

## Đi tiếp từ đây

Chương 14 hỏi một phép tính kéo dài bao lâu. Với bài toán trên $\mathbb{Q}$, tính đến tháng 12 năm 2026 chưa có câu trả lời nào đã được bình duyệt (@sec:mrdp-link-t1), còn trên các vành số nguyên thì nó đã được giải quyết năm 2024.

## Sách khác

[@matiyasevich1993] là cuốn sách của chính Matiyasevich về bài toán này, với nhiều cải tiến. [@mathlib2026] có `Dioph` với `Dioph.ex_dioph`, các dãy Pell `Pell.xn` và `Pell.yn` với `Pell.pell_eq`, các định nghĩa Diophantus của chúng `Dioph.xn_dioph` và `Dioph.pell_dioph`, và bổ đề Matiyasevich `Pell.matiyasevic`. Nó chứng minh rằng phép lũy thừa là Diophantus dưới tên `Pell.eq_pow_of_pell` và `Dioph.pow_dioph`. Nó không có @thm:mrdp-mrdp.
