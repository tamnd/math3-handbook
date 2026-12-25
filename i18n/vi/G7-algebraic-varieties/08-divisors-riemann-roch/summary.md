---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/summary.md
source_hash: "33a6204d"
translator: agent
reviewed_by: ""
---

- Mọi ánh xạ hữu tỉ từ một đường cong xạ ảnh trơn vào một đa tạp xạ ảnh đều là một cấu xạ (@prop:cdiv-extend). Mọi trường hữu hạn sinh có bậc siêu việt $1$ trên $k$ là trường hàm của một đường cong xạ ảnh trơn, duy nhất sai khác một đẳng cấu (@thm:cdiv-model).
- Một cấu xạ khác hằng bậc $n$ có $n$ điểm trong mỗi thớ, đếm theo các chỉ số phân nhánh (@thm:cdiv-degree). Vì vậy ước của một hàm có bậc $0$ (@cor:cdiv-degree-zero).
- Độ hụt $\deg D + 1 - l(D)$ bị chặn từ phía trên, và giá trị lớn nhất của nó là giống $g$. Với $\deg D$ lớn, độ hụt bằng $g$ (@thm:cdiv-riemann).
- Chỉ số đặc biệt $i(D) = l(D) - \deg D - 1 + g$ là số các điều kiện độc lập trên các phần chính (@prop:cdiv-index). Các dạng tuyến tính trên các phân bố thuộc $\Omega$ lập thành một không gian có số chiều $1$ trên $k(C)$ (@prop:cdiv-dual), và các ước của chúng là lớp chính tắc.
- Định lý Riemann-Roch: $l(D) - l(K - D) = \deg D + 1 - g$ (@thm:cdiv-riemann-roch). Vậy $l(K) = g$ và $\deg K = 2g - 2$, và $l(D) = \deg D + 1 - g$ nếu $\deg D \ge 2g - 1$ (@cor:cdiv-canonical-degree).
- Nếu $\deg D \ge 2g + 1$ thì $\varphi_D$ nhúng đường cong vào một không gian xạ ảnh (@prop:cdiv-large-degree). Các đường cong có giống $0$ đẳng cấu với $\mathbb{P}^1$, và các đường cong có giống $1$ đẳng cấu với các đường bậc ba phẳng trơn (@prop:cdiv-low-genus).
- Trong đặc số $0$ các thặng dư của một vi phân có tổng $0$ (@prop:cdiv-residues), và các ước của các vi phân khác không là các ước chính tắc (@prop:cdiv-canonical).
- Một đường cong phẳng trơn bậc $d$ có giống $(d - 1)(d - 2)/2$ (@thm:cdiv-plane-genus).
- Trong đặc số $0$ một cấu xạ $C \to C'$ bậc $n \ge 1$ cho $2g(C) - 2 = n(2g(C') - 2) + \sum_p(e_p - 1)$ (@thm:cdiv-hurwitz).
- Trên $\mathbb{C}$ giống là số quai của mặt Riemann (@prop:cdiv-link).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ord}_p f$ | cấp của $f$ tại điểm $p$ | @sec:cdiv-curves |
| $\operatorname{div} f$ | ước của hàm $f$ | @sec:cdiv-degree |
| $n_p(D)$ | hệ số của $p$ trong ước $D$ | @sec:cdiv-degree |
| $e_p$ | chỉ số phân nhánh tại $p$ | @sec:cdiv-degree |
| $D \sim E$ | $D - E$ là ước của một hàm | @sec:cdiv-degree |
| $\operatorname{Cl}(C)$ | nhóm các lớp ước, với phần $\operatorname{Cl}^0(C)$ gồm các lớp bậc $0$ | @sec:cdiv-degree |
| $L(D)$ | không gian Riemann-Roch: các hàm $f$ với $\operatorname{div} f + D \ge 0$, và $0$ | @sec:cdiv-spaces |
| $l(D)$ | số chiều của $L(D)$ | @sec:cdiv-spaces |
| $\lvert D\rvert$ | hệ tuyến tính gồm các ước hữu hiệu $E \sim D$ | @sec:cdiv-spaces |
| $\varphi_D$ | ánh xạ vào một không gian xạ ảnh, cho bởi một cơ sở của $L(D)$ | @sec:cdiv-spaces |
| $s(D)$ | độ hụt $\deg D + 1 - l(D)$ | @sec:cdiv-riemann |
| $g$ | giống | @sec:cdiv-riemann |
| $\mathcal{R}$ | các phân bố | @sec:cdiv-repartitions |
| $\mathcal{R}(D)$ | các phân bố có các cực điểm mà $D$ cho phép | @sec:cdiv-repartitions |
| $i(D)$ | chỉ số đặc biệt | @sec:cdiv-repartitions |
| $\Omega(D)$ | các dạng tuyến tính trên các phân bố, bằng $0$ trên $\mathcal{R}(D)$ và trên $k(C)$ | @sec:cdiv-repartitions |
| $\Omega$ | hợp của các không gian $\Omega(D)$ | @sec:cdiv-repartitions |
| $K$ | một ước chính tắc | @sec:cdiv-repartitions |
| $\operatorname{Res}_p\omega$ | thặng dư của $\omega$ tại $p$ | @sec:cdiv-differentials |
