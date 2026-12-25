---
title: "Tóm tắt"
source: content/C8-classical-mechanics/06-rigid-bodies/summary.md
source_hash: "da289518"
translator: agent
reviewed_by: ""
---

- Các vị trí của một vật rắn với một điểm cố định lập thành $SO(3)$ (@def:rigb-rigid-body). Các góc Euler là các tọa độ bên ngoài hai đường tròn (@prop:rigb-euler-chart).
- Vận tốc $R'$ là một vectơ với hai bộ thành phần, $\boldsymbol{\Omega}$ trong vật và $\boldsymbol{\Omega}_s = R\boldsymbol{\Omega}$ trong không gian (@prop:rigb-angular-velocity).
- Tensor quán tính cho $T = \frac12\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega}$ và $\mathbf{M} = \mathbb{I}\boldsymbol{\Omega}$. Các trị riêng của nó thỏa mãn các bất đẳng thức tam giác (@prop:rigb-triangle).
- Với một vật tự do $\mathbf{M}_s$ không đổi trong không gian, nên $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$ trong vật (@thm:rigb-euler-equations). $E$ và $\lvert\mathbf{M}\rvert^2$ không đổi (@prop:rigb-integrals).
- Các phép quay quanh trục của mômen nhỏ nhất hoặc lớn nhất là ổn định trong vật nếu ba mômen khác nhau, còn các phép quay quanh trục giữa thì không (@thm:rigb-stability). Thời gian giữa hai lần lật là một tích phân eliptic (@prop:rigb-quadrature).
- Ellipsoid quán tính lăn không trượt trên một mặt phẳng cố định (@prop:rigb-poinsot).
- Con quay Lagrange có ba tích phân (@prop:rigb-top-integrals). Trục của nó chương động giữa hai đường tròn và tiến động (@prop:rigb-top-reduction).
- Một con quay có thể ngủ khi và chỉ khi $I_3^2\Omega_3^2 \ge 4I_1mgl$ (@prop:rigb-sleeping-top).
- Một tích của các phép quay ở lại trong $SO(3)$, còn một tổng nói chung thì không (@alg:rigb-lie-step).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R$, $\mathbf{b}$, $\mathbf{x} = R\mathbf{b}$ | vị trí của vật, và một điểm trong vật và trong không gian | @sec:rigb-opening |
| $\varphi, \theta, \psi$ | các góc Euler | @sec:rigb-opening |
| $\boldsymbol{\Omega}$, $\boldsymbol{\Omega}_s$ | vận tốc góc trong vật và trong không gian | @sec:rigb-angular-velocity |
| $\mathbb{I}$, $I_1, I_2, I_3$ | tensor quán tính và các mômen quán tính chính | @sec:rigb-inertia |
| $\mathbf{M}$, $\mathbf{M}_s$ | mômen động lượng trong vật và trong không gian | @sec:rigb-inertia |
| $\sigma$ | tốc độ tăng tại trục giữa với $\lvert\boldsymbol{\Omega}\rvert = 1$ | @sec:rigb-euler-poinsot |
| $T_f$ | thời gian giữa hai lần lật | @sec:rigb-quadrature |
| $\boldsymbol{\gamma}$, $l$ | hướng lên trên trong vật, khoảng cách của khối tâm | @sec:rigb-top |
| $M_3$, $M_z$, $E_*$ | các hằng số của con quay Lagrange | @sec:rigb-top |
