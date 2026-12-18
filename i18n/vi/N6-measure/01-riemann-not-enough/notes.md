---
title: Ghi chú
source: content/N6-measure/01-riemann-not-enough/notes.md
source_hash: "7d2bda30"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tích phân Riemann xuất hiện năm 1867, trong luận án của ông về chuỗi lượng giác [@riemann1867]. Những giới hạn của nó lộ ra chỉ trong vài năm. Năm 1875 Henry Smith dựng một tập không đâu trù mật có độ dài dương [@smith1875], tập Cantor béo của @fig:riem-volterra. Năm 1881 Vito Volterra dùng một tập như vậy cho một hàm có đạo hàm bị chặn nhưng không khả tích Riemann [@volterra1881]. Thomas Hawkins lần theo cách mà các ví dụ này, lý thuyết chuỗi lượng giác và việc nghiên cứu dung lượng đã dẫn tới độ đo [@hawkins1970].

Henri Lebesgue định nghĩa độ đo và tích phân của ông trong luận án năm 1902 [@lebesgue1902]. Ông phát biểu bài toán độ đo dưới dạng của @exr:riem-lebesgue-problem và giải nó cho các tập đo được, để ngỏ câu hỏi liệu mọi tập có đo được hay không. Các bài giảng năm 1904 của ông giải thích tích phân bằng các lát cắt của miền giá trị, như trong @fig:riem-opening, và đưa ra lời giải cho bài toán của Volterra [@lebesgue1904]. Giuseppe Vitali trả lời câu hỏi bỏ ngỏ đó vào năm 1905 bằng tập của @sec:riem-vitali [@vitali1905].

Năm 1914 Felix Hausdorff phát hiện rằng mặt cầu, bỏ đi một tập đếm được, là nghịch lý dưới các phép quay [@hausdorff1914]. Năm 1923 Stefan Banach chứng minh rằng đường thẳng và mặt phẳng có những độ đo bất biến cộng tính hữu hạn trên mọi tập con [@banach1923], và cùng với Alfred Tarski, năm 1924 ông chứng minh nghịch lý của @thm:riem-banach-tarski [@banachtarski1924].

## Sách khác

[@tao2011, Chapter 1] bắt đầu từ dung lượng Jordan, như N2 và N3, và dùng tập Vitali để chỉ ra vì sao độ đo Lebesgue không thể được định nghĩa trên mọi tập. [@tomkowiczwagon2016] trình bày đầy đủ về các phân tích nghịch lý. Trong Mathlib, độ đo Lebesgue trên $\mathbb{R}$ là `MeasureTheory.volume`, các tập đếm được có độ đo không theo `Set.Countable.measure_zero`, và tính bất biến tịnh tiến là lớp `MeasureTheory.Measure.IsAddLeftInvariant` [@mathlib2026].
