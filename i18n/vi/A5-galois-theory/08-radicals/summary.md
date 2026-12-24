---
title: Tóm tắt
source: content/A5-galois-theory/08-radicals/summary.md
source_hash: "03d92aed"
translator: agent
reviewed_by: ""
---

- Công thức Cardano viết một nghiệm của $x^3 + px + q$ thành $u + v$, trong đó $u^3 = -q/2 + d$ với $d^2 = q^2/4 + p^3/27$, và $v = -p/(3u)$ (@prop:kumm-cardano, @alg:kumm-cardano). Với $x^3 - 15x - 4$, nghiệm 4 là $(2 + i) + (2 - i)$, một tổng các căn bậc ba của $2 \pm 11i$ (@ex:kumm-bombelli).
- Mỗi bước của một tháp căn thêm một căn bậc $n$ của một phần tử của bước trước. Một đa thức $f$ giải được bằng căn thức trên $K$ khi một trường phân rã của $f$ nằm trong đỉnh của một tháp như vậy (@def:kumm-radical-extension, @def:kumm-solvable-radicals). Bao đóng chuẩn tắc của một mở rộng căn là mở rộng căn (@prop:kumm-radical-galois-closure).
- Nếu $K$ chứa một căn nguyên thủy bậc $n$ của đơn vị thì việc thêm một nghiệm của $x^n - a$ cho một mở rộng Galois. Nhóm của nó nhúng vào $\mathbb{Z}/n$, nên nó là cyclic có cấp chia hết $n$ (@thm:kumm-pure). Một mở rộng như vậy là một mở rộng Kummer (@def:kumm-kummer). Trên $\mathbb{Q}$, nhóm của $x^5 - 2$ là $F_{20}$, nhóm các ánh xạ $k \mapsto ak + b$ của $\mathbb{Z}/5$ (@prop:kumm-x5-minus-2).
- Giải thức Lagrange $(\zeta, \theta) = \sum_k \zeta^k\sigma^k(\theta)$ bị nhân với $\zeta^{-1}$ dưới $\sigma$, nên lũy thừa bậc $n$ của nó nằm trong $K$ (@def:kumm-resolvent). Cùng với tính độc lập của các đặc trưng, điều này chứng minh chiều ngược lại: một mở rộng cyclic bậc $n$ của một trường chứa các căn bậc $n$ của đơn vị là $K(\beta)$ với $\beta^n \in K$ (@thm:kumm-cyclic).
- Trong một mở rộng Galois, chuẩn là tích các liên hợp (@prop:kumm-norm-product). Định lý 90 của Hilbert: trong một mở rộng cyclic với phần tử sinh $\sigma$, một phần tử có chuẩn 1 đúng khi nó bằng $\gamma/\sigma(\gamma)$ (@thm:kumm-hilbert90). Với $\mathbb{Q}(i)$, định lý cho mọi điểm hữu tỉ của đường tròn đơn vị và mọi bộ ba Pythagore (@prop:kumm-pythagorean).
- Trong đặc số $p$, các mở rộng cyclic bậc $p$ sinh bởi các nghiệm của $x^p - x - a$, các mở rộng Artin-Schreier (@prop:kumm-artin-schreier).
- Tiêu chuẩn Galois: trong đặc số 0, $f$ giải được bằng căn thức đúng khi nhóm Galois của trường phân rã của nó giải được (@thm:kumm-criterion). Mọi đa thức có bậc không quá 4 đều giải được bằng căn thức.
- Với phương trình bậc ba, các giải thức $r_1, r_2$ thỏa $r_1r_2 = -3p$ và $r_1^3 + r_2^3 = -27q$, và các bước của công thức Cardano đi theo $S_3 \supset A_3 \supset 1$ (@thm:kumm-cubic). Với phương trình bậc bốn, các tổng theo cặp $s_i$ có bình phương là $-\theta_i$, các nghiệm của đa thức bậc ba $R$, và các bước đi theo $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$ (@thm:kumm-quartic, @alg:kumm-ferrari).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N_{L/K}(\beta)$ | chuẩn của mở rộng của $\beta$, định thức của phép nhân với $\beta$ | @sec:kumm-hilbert90 |
