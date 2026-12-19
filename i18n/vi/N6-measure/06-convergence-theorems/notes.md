---
title: Ghi chú
source: content/N6-measure/06-convergence-theorems/notes.md
source_hash: "03a363f2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các bài giảng năm 1904 của Lebesgue [@lebesgue1904] đã chuyển qua giới hạn dưới dấu tích phân cho một dãy hàm có chung một chặn. Đây là một trong những cái lợi đầu tiên của tích phân mới so với tích phân Riemann. Beppo Levi chứng minh năm 1906 rằng một chuỗi các hàm không âm có thể được tích phân từng số hạng [@levi1906], đó là @prop:mct-series và do đó là định lý hội tụ đơn điệu. Cùng năm đó Pierre Fatou, trong luận án của ông về chuỗi lượng giác và chuỗi lũy thừa, chứng minh bất đẳng thức của @thm:mct-fatou [@fatou1906].

Giuseppe Vitali hỏi năm 1907 khi nào một chuỗi có thể được tích phân từng số hạng mà không cần chặn trên các số hạng [@vitali1907]. Câu trả lời của ông là một điều kiện liên tục tuyệt đối đều của các tích phân. Cùng với một chặn trên của $\int |f|$, @exr:mct-ui-equivalent chỉ ra rằng đó là tính khả tích đều trên một không gian độ đo hữu hạn, và kết quả hội tụ của @thm:mct-vitali.

Émile Borel chứng minh bổ đề thứ nhất mang tên ông ngày nay vào năm 1909, cho các biến cố độc lập [@borel1909], và Francesco Paolo Cantelli chứng minh nó năm 1917 mà không cần điều kiện độc lập [@cantelli1917].

## Đi tiếp từ đây

Chương 7 dùng định lý hội tụ đơn điệu để chứng minh định lý Tonelli, định lý này tích phân một hàm $f \ge 0$ trên một tích theo thứ tự nào cũng được. Chương 8 dùng ba định lý để nghiên cứu các không gian $L^p$. Chương 9 chứng minh rằng, dưới các điều kiện nhẹ, mọi độ đo không gán khối lượng cho các tập không của $\mu$ là một độ đo có mật độ $g \cdot \mu$, như trong @prop:mct-density-measure.

## Sách khác

[@folland1999, Chapter 2] chứng minh ba định lý theo cùng thứ tự như chương này. [@steinshakarchi2005, Chapter 2] chứng minh chúng cho độ đo Lebesgue trên $\mathbb{R}^d$. [@tao2011, Sections 1.4 and 1.5] chứng minh chúng cho các không gian độ đo trừu tượng và bàn về tính khả tích đều. [@billingsley1995] trình bày chúng với cái nhìn của xác suất.

Trong Mathlib, tích phân của một hàm $f \ge 0$ là `MeasureTheory.lintegral`, và định lý hội tụ đơn điệu là `MeasureTheory.lintegral_iSup`. Bổ đề Fatou là `MeasureTheory.lintegral_liminf_le`, và định lý hội tụ bị trội là `MeasureTheory.tendsto_integral_of_dominated_convergence`. Tích phân từng số hạng là `MeasureTheory.lintegral_tsum`. Tính khả tích đều theo nghĩa của @def:mct-uniformly-integrable là `MeasureTheory.UniformIntegrable` với $p = 1$. Định lý Vitali là `MeasureTheory.tendsto_Lp_finite_of_tendsto_ae`, định lý này giả thiết giới hạn khả tích, và một độ đo có mật độ là `MeasureTheory.Measure.withDensity` [@mathlib2026].
