---
title: Tóm tắt
source: content/N9-partial-differential-equations/01-examples-classification/summary.md
source_hash: "d04962a6"
translator: agent
reviewed_by: ""
---

- Nghiệm của một phương trình đạo hàm riêng chứa các hàm tự do. Các số hạng cấp cao nhất cho cấp của phương trình và quyết định nó có tựa tuyến tính hay không (@def:pcl-order-linear).
- Một định luật cân bằng là phương trình $u_t + \operatorname{div} \mathbf{F} = f$ (@prop:pcl-balance). Cùng với một định luật cho thông lượng, nó cho các phương trình vận chuyển, truyền nhiệt, sóng và Laplace.
- Với hai biến, dấu của $b^2 - ac$ cho loại, và loại không phụ thuộc vào tọa độ (@def:pcl-types, @prop:pcl-invariant). Gần một điểm mà loại không đổi, có các dạng chính tắc: $v_{\xi\eta}$, $v_{\eta\eta}$ hoặc $v_{\xi\xi} + v_{\eta\eta}$ cộng các số hạng cấp thấp (@thm:pcl-canonical).
- Với $n$ biến, loại đến từ dấu của các trị riêng của ký hiệu chính (@def:pcl-symbol, @def:pcl-types-n, @prop:pcl-sylvester).
- Dữ kiện Cauchy và phương trình cho mọi đạo hàm cấp hai trên một mặt nếu mặt đó không đặc trưng (@def:pcl-characteristic-surface, @prop:pcl-cauchy-data).
- Một bài toán đặt chỉnh nếu nó có đúng một nghiệm, và nghiệm phụ thuộc liên tục vào dữ kiện (@def:pcl-well-posed). Bài toán Cauchy cho phương trình Laplace đặt không chỉnh (@prop:pcl-hadamard).
- Một hệ tuyến tính $u_t = Lu$ cấp $1$ theo $x$ với hệ số và dữ kiện chỉnh hình có nghiệm $\sum t^k L^k u_0/k!$ với $|t| < \delta/(eC)$, và không có nghiệm chỉnh hình nào khác (@thm:pcl-kovalevskaya). Các phương trình cấp hai giải được theo $u_{tt}$ có dạng này (@cor:pcl-second-order).
- Với phương trình truyền nhiệt, $t = 0$ là đặc trưng, và dữ kiện $1/(1 + x^2)$ cho một chuỗi phân kỳ với mỗi $t \ne 0$ (@prop:pcl-heat-diverges).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D^\alpha u$ | đạo hàm riêng của $u$ theo đa chỉ số $\alpha$ | @sec:pcl-opening |
| $\nu$ | pháp tuyến đơn vị hướng ra ngoài của một biên, hoặc pháp tuyến đơn vị của một mặt | @sec:pcl-models |
| $Q$ | dạng toàn phương $a p^2 + 2b\, pq + c q^2$ của các số hạng cấp 2 | @sec:pcl-two-variables |
| $\sigma(x, \xi)$ | ký hiệu chính của một toán tử tuyến tính | @sec:pcl-principal-symbol |
| $n_+$ | số trị riêng dương, tính cả bội, của ma trận của một ký hiệu chính cấp 2 | @sec:pcl-principal-symbol |
| $n_-$ | số trị riêng âm, tính cả bội, của ma trận của một ký hiệu chính cấp 2 | @sec:pcl-principal-symbol |
| $n_0$ | bội của trị riêng 0 của ma trận của một ký hiệu chính cấp 2 | @sec:pcl-principal-symbol |
| $P_r$ | đa đĩa bán kính $r$ tâm 0 | @sec:pcl-kovalevskaya |
| $\lVert v \rVert_r$ | độ lớn lớn nhất của các thành phần của $v$ trên $P_r$ | @sec:pcl-kovalevskaya |
