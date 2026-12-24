---
title: "Tóm tắt"
source: content/C1-numerical-analysis/12-stiffness/summary.md
source_hash: "36b9cc89"
translator: agent
reviewed_by: ""
---

- *Tính cứng.* Một bài toán là cứng khi tính ổn định, chứ không phải độ chính xác, giới hạn bước của một phương pháp hiện, nên một phương pháp ẩn giải nó với ít công sức hơn nhiều. Ma trận Jacobi của nó có các trị riêng với phần thực âm lớn bên cạnh các trị riêng chậm, như trong bài toán Robertson @eq:stf-robertson.
- *Hàm ổn định.* Trên phương trình thử $y' = \lambda y$ (@def:stf-test-equation), một phương pháp Runge-Kutta cho $y_1 = R(z) y_0$ với $z = h \lambda$ (@def:stf-stability-function). $R$ là một đa thức với các phương pháp hiện và một hàm hữu tỉ với các phương pháp ẩn (@thm:stf-stability-function). Với một hệ tuyến tính chéo hóa được, phương pháp ổn định khi mọi $h \lambda_k$ nằm trong miền (@prop:stf-linear-system).
- *Các miền.* Miền ổn định tuyệt đối $\mathcal{S}$ là tập các $z$ mà tại đó các nghiệm của phương trình thử bị chặn (@def:stf-region). Với một phương pháp đa bước, biên của nó nằm trên quỹ tích biên (@prop:stf-boundary-locus). Các miền Adams nhỏ và bị chặn, còn các miền BDF là phần bên ngoài của một tập bị chặn.
- *Tính A-ổn định.* Một phương pháp là A-ổn định khi miền của nó chứa nửa mặt phẳng trái (@def:stf-a-stable), L-ổn định khi thêm nữa $R(\infty) = 0$ (@def:stf-l-stable), và A($\alpha$)-ổn định khi miền chứa một hình quạt quanh trục âm (@def:stf-a-alpha). Các phương pháp hiện có miền bị chặn và không bao giờ A-ổn định (@thm:stf-explicit-not-a-stable). Với một $R$ hữu tỉ không có cực điểm trong nửa mặt phẳng trái, trục ảo quyết định (@prop:stf-maximum-principle).
- *Rào cản thứ hai.* Một phương pháp đa bước tuyến tính A-ổn định có bậc không quá 2, và nếu có bậc 2 thì hằng số sai số của nó thỏa $C \le -\frac{1}{12}$, với dấu bằng cho phương pháp hình thang (@thm:stf-second-barrier). Các sao bậc cho một cách nhìn thứ hai về kết quả này.
- *Các phương pháp Runge-Kutta ẩn.* Các phương pháp collocation có hàm ổn định $N/D$ và bậc $s + r$ khi $M$ trực giao với các đa thức bậc nhỏ hơn $r$ (@def:stf-collocation, @thm:stf-collocation-order). Các phương pháp Gauss có bậc $2 s$ và A-ổn định (@thm:stf-gauss-a-stable), còn các phương pháp Radau IIA có bậc $2 s - 1$ và L-ổn định (@prop:stf-radau-l-stable). Mỗi bước giải một hệ cỡ $s n$ bằng phương pháp Newton đơn giản hóa.
- *Thực hành.* Trên bài toán Robertson, Radau IIA bậc 5 cần 23 bước, BDF2 cần 393 bước, và cặp hiện Dormand-Prince cần 36140 bước. Các chương trình cho bài toán cứng dùng các phương pháp BDF có đổi bậc, hoặc các phương pháp Runge-Kutta ẩn như Radau IIA.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R(z)$ | hàm ổn định của một phương pháp, thừa số với $y_1 = R(z) y_0$ trên phương trình thử $y' = \lambda y$, $z = h\lambda$ | @sec:stf-regions |
| $\mathcal{S}$ | miền ổn định tuyệt đối của một phương pháp, tập các $z$ trong $\mathbb{C}$ mà với chúng các nghiệm của $y' = \lambda y$ với $h \lambda = z$ bị chặn | @sec:stf-regions |
