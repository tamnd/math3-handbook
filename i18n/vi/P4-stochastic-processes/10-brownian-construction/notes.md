---
title: Ghi chú
source: content/P4-stochastic-processes/10-brownian-construction/notes.md
source_hash: "e3474241"
translator: agent
reviewed_by: ""
---

## Lịch sử

Louis Bachelier dùng các số gia chuẩn độc lập cho giá cả năm 1900 [@bachelier1900], và Albert Einstein dùng chúng cho các hạt trong chất lỏng năm 1905 [@einstein1905]. Norbert Wiener dựng độ đo trên các quỹ đạo liên tục năm 1923 [@wiener1923]. Raymond Paley, Wiener và Antoni Zygmund chứng minh năm 1933 rằng hầu như không quỹ đạo nào có đạo hàm [@paley1933b], và @exr:bmc-paley1933 có một chứng minh. Cuốn sách năm 1948 của Paul Lévy nghiên cứu chính các quỹ đạo [@levy1948].

Định lý của Mục 10.3 mang tên Andrey Kolmogorov và Nikolai Chentsov. Bài báo năm 1956 của Chentsov bàn về sự hội tụ yếu của các quá trình mà quỹ đạo có thể có bước nhảy [@chentsov1956]. @exr:bmc-chentsov1956 chứng minh một tiêu chuẩn mômen cho các quỹ đạo liên tục.

## Đi tiếp từ đây

Chương tiếp theo nghiên cứu các không điểm, các cực đại và cỡ chính xác của các bước của các quỹ đạo này. Mục 10.7 chuẩn bị cho giới hạn của các bước ngẫu nhiên dưới dạng một mệnh đề trên không gian quỹ đạo. Các tập về giải tích ngẫu nhiên cần các bản sửa đổi liên tục cho các tích phân và cho nghiệm của các phương trình.

## Sách khác

Peter Mörters và Yuval Peres (2010) bắt đầu từ cách dựng của Lévy và đi sâu vào các quỹ đạo [@morters2010]. Patrick Billingsley (1999) trình bày sự hội tụ yếu trên các không gian quỹ đạo [@billingsley1999]. Rick Durrett (2019) có cách dựng bằng mômen [@durrett2019].

## Lean

Mathlib có `ProbabilityTheory.IsPreBrownianReal` cho các phân phối hữu hạn chiều và `ProbabilityTheory.IsBrownianReal` cho các quỹ đạo liên tục hầu chắc chắn. Điều kiện mômen là `ProbabilityTheory.IsKolmogorovProcess`. Trong phiên bản của @exr:bmc-lean, chúng tôi không tìm thấy định lý liên tục nào và cũng không tìm thấy chứng minh nào rằng chuyển động Brown tồn tại [@mathlib2026].
