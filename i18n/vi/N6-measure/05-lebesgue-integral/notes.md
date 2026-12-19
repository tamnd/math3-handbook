---
title: Ghi chú
source: content/N6-measure/05-lebesgue-integral/notes.md
source_hash: "32ceacb0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Henri Lebesgue định nghĩa tích phân của ông trong luận án năm 1902 [@lebesgue1902]. Với một hàm đo được bị chặn, ông chia miền giá trị thành các khoảng nhỏ, nhân mỗi khoảng với độ đo của nghịch ảnh của nó, và cho các nhát chia nhỏ dần, như trong @exr:lint-lebesgue-1904. Các bài giảng năm 1904 của ông [@lebesgue1904] trình bày lý thuyết cho đông đảo người đọc hơn và so sánh nó với tích phân của Cauchy và của Riemann. Các sách về sau lấy cận trên đúng theo các hàm đơn giản của @def:lint-nonnegative làm định nghĩa thông dụng.

Những con đường khác dẫn tới cùng một tích phân. Năm 1918 Percy Daniell bắt đầu từ một ánh xạ tuyến tính trên một không gian các hàm đơn giản với một điều kiện liên tục, và mở rộng nó [@daniell1918], như trong @exr:lint-daniell-1918. Năm 1920 Frigyes Riesz xây dựng tích phân từ các hàm bậc thang mà không dùng lý thuyết độ đo [@riesz1920]. N3 đi theo con đường của ông, và @thm:lint-riemann chỉ ra rằng hai tích phân trùng nhau. [@hawkins1970] kể lại câu chuyện của những ý tưởng này và của các bài toán về chuỗi Fourier và về nguyên hàm đã dẫn tới chúng.

Khi Kolmogorov đặt xác suất trên nền độ đo năm 1933 [@kolmogorov1933], kỳ vọng trở thành tích phân của chương này, như trong mục Liên kết ở trên.

## Đi tiếp từ đây

Chương 6 biến @thm:lint-simple-increasing thành định lý hội tụ đơn điệu, và chứng minh bổ đề Fatou và định lý hội tụ bị trội. Chương đó cũng chỉ ra rằng $A \mapsto \int_A f \, d\mu$ là một độ đo. Chương 7 chứng minh công thức bánh nhiều tầng, công thức tính $\int |f| \, d\mu$ từ hàm phân phối. Chương 8 biến các hàm khả tích thành không gian định chuẩn $L^1$, trong đó các hàm bằng nhau hầu khắp nơi là một phần tử, như @prop:lint-zero-ae gợi ý. Tích phân Riemann của N1 Chương 10 và tích phân suy rộng của N1 Chương 12 là các trường hợp riêng theo @thm:lint-riemann và @thm:lint-improper, và N3 Chương 13 đi tới cùng tích phân đó từ các hàm bậc thang.

## Sách khác

[@folland1999, Chapter 2] định nghĩa tích phân là một cận trên đúng theo các hàm đơn giản, như ở đây, nhưng chứng minh định lý hội tụ đơn điệu trước tính cộng tính. [@steinshakarchi2005, Chapter 2] xây dựng tích phân qua bốn giai đoạn: hàm đơn giản, hàm bị chặn trên một tập có độ đo hữu hạn, hàm không âm, và hàm khả tích. [@tao2011, Section 1.3] so sánh tích phân đơn giản, tích phân dưới và tích phân trên. [@billingsley1995] coi kỳ vọng là một tích phân theo một độ đo xác suất.

Trong Mathlib, tích phân của một hàm đơn giản là `MeasureTheory.SimpleFunc.lintegral`, và tích phân của một hàm vào $[0, \infty]$ là `MeasureTheory.lintegral`, viết là `∫⁻ x, f x ∂μ`. Một hàm khả tích thỏa `MeasureTheory.Integrable`, và tích phân của nó là `MeasureTheory.integral`. Tính cộng tính và tính tuyến tính là `MeasureTheory.lintegral_add_left`, `MeasureTheory.integral_add` và `MeasureTheory.integral_smul`. Bất đẳng thức Markov là `MeasureTheory.mul_meas_ge_le_lintegral`, và `MeasureTheory.ae_lt_top` cho @prop:lint-finite-ae. Mathlib không có dạng trực tiếp của @thm:lint-riemann. Kết quả `MeasureTheory.IntegrableOn.hasBoxIntegral` đi theo chiều ngược lại: một hàm khả tích Lebesgue trên một hộp có tích phân hộp kiểu McShane với cùng giá trị [@mathlib2026].
