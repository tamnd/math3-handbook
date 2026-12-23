---
title: Ghi chú
source: content/N6-measure/07-fubini-tonelli/notes.md
source_hash: "89b51a85"
translator: agent
reviewed_by: ""
---

## Lịch sử

Luận án năm 1902 của Lebesgue [@lebesgue1902] đã chứng minh, cho một hàm đo được bị chặn trên một hình chữ nhật, rằng tích phân kép bằng hai tích phân lặp.

Guido Fubini mở rộng điều này năm 1907 cho mọi hàm khả tích, trong một ghi chú ngắn bảy trang [@fubini1907]. Leonida Tonelli chỉ ra năm 1909 rằng với một hàm $f \ge 0$ không cần phép kiểm tra khả tích nào [@tonelli1909]. Bài báo của ông viết về tích phân từng phần, chính là @exr:fub-parts ở dạng cho hai độ đo.

Wacław Sierpiński dựng tập của @sec:fub-counterexamples năm 1920 [@sierpinski1920]. Dưới giả thuyết continuum, nó chỉ ra rằng các lát cắt đo được và các tích phân lặp hữu hạn không làm cho một tập đo được trong mặt phẳng. Không có giả thuyết continuum, các tiên đề thông thường của lý thuyết tập hợp không quyết định được một tập như vậy có tồn tại hay không.

Émile Borel chứng minh năm 1909 rằng hầu hết mọi số đều chuẩn tắc [@borel1909], và nhờ đó mở đầu việc nghiên cứu các dãy vô hạn phép thử độc lập. Các chữ số của @thm:fub-binary-digits cho một mô hình của các phép thử như vậy trên $[0, 1)$ với độ đo Lebesgue. Cuốn sách năm 1933 của Kolmogorov [@kolmogorov1933] dựng các xác suất trên không gian các dãy vô hạn từ các phân phối hữu hạn chiều của chúng. Nasrollah Etemadi đưa ra chứng minh ngắn của @thm:fub-strong-law năm 1981 [@etemadi1981]. Nó chỉ cần tính độc lập từng đôi, và Mathlib theo chứng minh này.

## Đi tiếp từ đây

Chương 8 mở rộng @prop:fub-convolution-l1 thành bất đẳng thức Young $\|f * g\|_p \le \|f\|_1 \|g\|_p$, và làm trơn các hàm bằng tích chập. Chương 11 đổi biến trong $\mathbb{R}^n$, đưa ra chứng minh bằng tọa độ cực của $\int e^{-x^2} \, dx = \sqrt\pi$, và tìm mật độ của tổng các biến độc lập dưới dạng một tích chập. Trong xác suất, P3 bàn về tính độc lập và luật mạnh ở dạng tổng quát.

## Sách khác

[@folland1999, Chapter 2] chứng minh các định lý Fubini và Tonelli qua các lớp đơn điệu. [@steinshakarchi2005, Chapter 2] chỉ làm việc trên $\mathbb{R}^n$ với độ đo Lebesgue. [@tao2011, Section 1.7] dựng độ đo tích từ các tiền độ đo trên đại số của @exr:fub-rectangle-algebra. [@billingsley1995, Sections 18 and 20] chứng minh các định lý cho mục đích xác suất, và dựng các dãy độc lập như trong @prop:fub-independent-sequences.

Trong Mathlib, độ đo tích là `MeasureTheory.Measure.prod`, và `MeasureTheory.Measure.prod_apply` cùng `MeasureTheory.Measure.prod_apply_symm` là hai vế của @eq:fub-cavalieri [@mathlib2026]. Định lý Tonelli là `MeasureTheory.lintegral_prod` và `MeasureTheory.lintegral_lintegral_swap`, và định lý Fubini là `MeasureTheory.integral_prod` và `MeasureTheory.integral_integral_swap`. Mathlib đòi hỏi các độ đo s-hữu hạn, một lớp chứa các độ đo σ-hữu hạn. Công thức bánh nhiều tầng là `MeasureTheory.lintegral_eq_lintegral_meas_lt`, tích chập là `MeasureTheory.convolution`, luật mạnh là `ProbabilityTheory.strong_law_ae`, và tích vô hạn của các độ đo xác suất là `MeasureTheory.Measure.infinitePi`.
