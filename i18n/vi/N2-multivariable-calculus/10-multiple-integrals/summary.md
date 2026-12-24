---
title: Tóm tắt
source: content/N2-multivariable-calculus/10-multiple-integrals/summary.md
source_hash: "97cb3d64"
translator: agent
reviewed_by: ""
---

- Một hộp trong $\mathbb{R}^n$ là tích của $n$ khoảng đóng, có thể tích $v(Q)$ bằng tích các độ dài cạnh (@def:box). Một phân hoạch của một hộp cắt mỗi cạnh, và tổng thể tích các hộp con bằng $v(Q)$ (@def:box-partition, @lem:mult-volume-sum).
- Tổng dưới và tổng trên, tích phân dưới và tích phân trên, và tiêu chuẩn Riemann chuyển nguyên văn từ N1 sang (@def:riemann-integral-box, @prop:mult-riemann-criterion). Một hàm liên tục trên một hộp là khả tích, và các tổng Riemann của nó hội tụ về tích phân khi các hộp con co lại (@thm:continuous-integrable-box).
- Một tập có thể tích không nếu có hữu hạn hộp với tổng thể tích nhỏ tùy ý phủ nó (@def:content-zero). Đồ thị của các hàm liên tục có thể tích không (@prop:content-zero-graph). Một hàm bị chặn có các điểm gián đoạn nằm trong một tập có thể tích không là khả tích (@thm:mult-integrable-content-zero).
- Một tập bị chặn là đo được Jordan nếu biên của nó có thể tích không (@def:jordan-measurable). Tích phân trên một miền $D$ như vậy là tích phân trên một hộp của hàm bằng 0 bên ngoài $D$ (@def:integral-over-region), và thể tích của $D$ là tích phân của 1.
- Định lý Fubini tính một tích phân bội như một tích phân lặp, mỗi lần một biến, theo thứ tự nào cũng được khi $f$ liên tục (@thm:fubini-box). Trên một miền nằm giữa hai đồ thị, các cận của tích phân trong là hai đồ thị đó (@thm:fubini-region). Đổi thứ tự lấy tích phân có thể biến một tích phân không tính được thành một tích phân dễ, và việc này cần một mô tả mới của miền (@pit:mult-order-bounds).
- Với các hàm không bị chặn, các tích phân lặp có thể khác nhau (@pit:mult-fubini-unbounded).
- Khối tâm và mômen quán tính của một vật là các tích phân của các tọa độ và của bình phương khoảng cách tới một trục, có trọng số là mật độ (@def:centre-of-mass, @def:moment-of-inertia).
- Một công thức tích trên một hộp dùng $k^n$ điểm, và công thức trung điểm có sai số cấp $k^{-2} = N^{-2/n}$ với $N$ điểm (@alg:cubature, @prop:mult-midpoint-error). Phương pháp Monte Carlo có sai số $\sigma \, v(Q)/\sqrt N$ trong mọi số chiều (@alg:monte-carlo-integral), nên nó thắng khi số chiều lớn.
- Tích phân suy rộng của các hàm không âm là giới hạn trên các miền lớn dần, và mọi họ miền lấp đầy mặt phẳng đều cho cùng một giới hạn. Tích phân trên mặt phẳng của $e^{-x^2 - y^2}$ bằng $\pi$ (@ex:mult-gaussian). Với các hàm có cả hai dấu, giới hạn và thứ tự lấy tích phân có thể có ảnh hưởng (@pit:mult-improper-sign). Tích phân Lebesgue loại bỏ phần lớn các giới hạn này (@rem:mult-lebesgue).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $v(Q)$ | thể tích của một hộp $Q$, tích các độ dài cạnh của nó; với một tập đo được Jordan $D$, thể tích của nó | @sec:mult-boxes |
| $\int_Q f$ | tích phân của $f$ trên một hộp hoặc một tập đo được Jordan $Q$ của $\mathbb{R}^n$ | @sec:mult-boxes |
| $\iint_D f \, dA$ | tích phân kép của $f$ trên một tập $D$ của mặt phẳng | @sec:mult-boxes |
| $\iiint_D f \, dV$ | tích phân bội ba của $f$ trên một tập $D$ của không gian | @sec:mult-boxes |
| $\bar{\mathbf{x}}$ | khối tâm của một vật | @sec:mult-mass |
| $I$ | mômen quán tính của một vật đối với một trục | @sec:mult-mass |
