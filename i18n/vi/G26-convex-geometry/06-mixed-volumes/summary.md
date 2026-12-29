---
title: "Tóm tắt"
source: content/G26-convex-geometry/06-mixed-volumes/summary.md
source_hash: "012266a5"
translator: agent
reviewed_by: ""
---

- Vật thể song song $Q + tB$ của một hình lập phương có thể tích là một đa thức theo $t$ (@ex:mixv-cube). Một đa diện lồi thỏa mãn $n \operatorname{vol}(P) = \sum_u h_P(u) |F(P, u)|_{n-1}$ (@prop:mixv-cone-formula), và các mặt tối đa của nó cân bằng (@prop:mixv-closed).
- Thể tích của $\lambda_1 K_1 + \dots + \lambda_m K_m$ là một đa thức thuần nhất bậc $n$ theo $\lambda \ge 0$ (@thm:mixv-polynomial). Các hệ số đối xứng của nó là các thể tích hỗn hợp, và các tổng đan dấu của các thể tích cho các hệ số này (@prop:mixv-alternating).
- Thể tích hỗn hợp đối xứng, tuyến tính theo từng vật thể, bất biến qua phép tịnh tiến, liên tục, không âm và đơn điệu (@thm:mixv-rules). Nó dương khi và chỉ khi các vật thể chứa các đoạn thẳng độc lập (@prop:mixv-positive). Bất đẳng thức thứ nhất của Minkowski đúng (@thm:mixv-first).
- Các hộp cho vĩnh thức (@prop:mixv-boxes), các zonotope cho tổng các định thức (@thm:mixv-zonotope), và thể tích hỗn hợp của các đa diện Newton đếm số không điểm của các hệ tổng quát (@thm:mixv-bernstein, phát biểu không chứng minh).
- $nV(K_1, \dots, K_{n-1}, L) = \int h_L \, dS(K_1, \dots, K_{n-1}, \cdot)$ với đúng một độ đo, độ đo diện tích hỗn hợp (@thm:mixv-area-measure). Hình cầu có $S_B = \sigma$ (@prop:mixv-ball-measure).
- Công thức Steiner $\operatorname{vol}(K + tB) = \sum_j \binom{n}{j} W_j(K) t^j$ (@thm:mixv-steiner) cho các tích phân quermass và các thể tích nội tại, và các thể tích nội tại không phụ thuộc vào không gian (@prop:mixv-intrinsic).
- Công thức Cauchy cho diện tích trung bình của các bóng dưới dạng một bội của $S(K)$ (@thm:mixv-cauchy). Công thức Kubota cho $V_j$ dưới dạng một bội của thể tích trung bình của các hình chiếu lên các không gian con có số chiều $j$ (@thm:mixv-kubota).
- Nếu $h_K$ thuộc lớp $C^2$, thì $S_K$ có mật độ $\det H_K$ và $\operatorname{vol}(K) = \frac1n \int h_K \det H_K \, d\sigma$. Các độ đo diện tích hỗn hợp có mật độ là các biệt thức hỗn hợp (@thm:mixv-smooth).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa_n$ | thể tích của hình cầu đơn vị $B$ của $\mathbb{R}^n$ | @sec:mixv-opening |
| $U(P)$ | tập các pháp tuyến ngoài đơn vị của các mặt tối đa của một đa diện lồi $P$ | @sec:mixv-cones |
| $\lvert A \rvert_k$ | thể tích $k$ chiều của một tập $A$ nằm trong một không gian con afin $k$ chiều | @sec:mixv-cones |
| $V(K_1, \dots, K_n)$ | thể tích hỗn hợp của $n$ vật thể lồi | @sec:mixv-polynomial |
| $V(K[j], L[n - j])$ | thể tích hỗn hợp với $j$ bản sao của $K$ và $n - j$ bản sao của $L$ | @sec:mixv-polynomial |
| $v(F_1, \dots, F_{n-1})$ | thể tích hỗn hợp của các mặt nằm trong một siêu phẳng | @sec:mixv-rules |
| $S(K_1, \dots, K_{n-1}, \cdot)$ | độ đo diện tích hỗn hợp | @sec:mixv-area |
| $S_K$ | độ đo diện tích $S(K, \dots, K, \cdot)$ của $K$ | @sec:mixv-area |
| $W_j(K)$ | tích phân quermass thứ $j$, $V(K[n - j], B[j])$ | @sec:mixv-steiner |
| $S(K)$ | diện tích mặt $nW_1(K)$ | @sec:mixv-steiner |
| $V_j(K)$ | thể tích nội tại thứ $j$ | @sec:mixv-steiner |
| $M_j(K)$ | thể tích trung bình của các hình chiếu của $K$ lên các không gian con có số chiều $j$ | @sec:mixv-projections |
| $H_K(u)$ | thu hẹp của $D^2 h_K(u)$ lên $u^\perp$ | @sec:mixv-smooth |
| $D(A_1, \dots, A_k)$ | biệt thức hỗn hợp của $k$ ánh xạ tuyến tính | @sec:mixv-smooth |
