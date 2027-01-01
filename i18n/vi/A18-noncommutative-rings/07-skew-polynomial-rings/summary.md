---
title: "Tóm tắt"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/summary.md
source_hash: "34ced1d0"
translator: agent
reviewed_by: ""
---

- $R[x; \sigma, \delta]$ có cơ sở $1, x, x^2, \dots$ trên $R$, với các hệ số ở bên trái và $x r = \sigma(r) x + \delta(r)$. Ở đây $\sigma$ là một tự đồng cấu và $\delta$ là một $\sigma$-đạo hàm (@def:skpl-skew-polynomial-ring). Vành này tồn tại với mọi $\sigma$, $\delta$ như vậy và có một tính chất phổ dụng (@prop:skpl-existence).
- Nếu $R$ là một miền và $\sigma$ là đơn ánh, thì bậc của tích bằng tổng các bậc và vành là một miền (@prop:skpl-domain). Trên một vành chia, phép chia bên trái luôn thực hiện được, còn phép chia bên phải cần $\sigma$ là toàn ánh (@prop:skpl-division).
- Nếu $\sigma$ là một tự đẳng cấu và $R$ là Noether trái (phải), thì $R[x; \sigma, \delta]$ cũng vậy (@thm:skpl-hilbert). Với $\sigma(y) = y^2$, điều này sai (@ex:skpl-not-onto).
- Mặt phẳng lượng tử có $y x = q x y$ và cơ sở $x^i y^j$. Tâm của nó là $k$, hoặc là $k[x^l, y^l]$ nếu $q$ có cấp $l$ (@prop:skpl-centre). Hình xuyến lượng tử là đơn khi và chỉ khi $q$ không là căn của đơn vị (@thm:skpl-torus-simple).
- Nếu $y x = q x y$, thì $(x + y)^n = \sum_i \binom{n}{i}_{q} x^i y^{n-i}$, và $(x + y)^l = x^l + y^l$ với $q$ có cấp $l \geq 2$ (@prop:skpl-binomial).
- Nếu $R$ là một $\mathbb{Q}$-đại số $\delta$-đơn và $\delta$ không là đạo hàm trong, thì $R[x; \delta]$ là đơn (@thm:skpl-derivation-simple). Điều này cho lại tính đơn của $A_n$ (@ex:skpl-weyl-simple).
- Trong đại số Weyl lượng tử, $y x - q x y = 1$. Với $q \neq 0, 1$, phần tử $1 + (q - 1) x y$ là chuẩn tắc và vành không đơn (@prop:skpl-quantum-weyl).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R[x; \sigma, \delta]$ | vành đa thức xoắn | @sec:skpl-construction |
| $L_n$ | tập các hệ số cao nhất bậc $n$ của một iđêan, cùng với $0$ | @sec:skpl-hilbert |
| $k_q[x, y]$ | mặt phẳng lượng tử | @sec:skpl-quantum-plane |
| $k_q[x^{\pm 1}, y^{\pm 1}]$ | hình xuyến lượng tử | @sec:skpl-quantum-plane |
| $\binom{n}{i}_{q}$ | hệ số nhị thức Gauss | @sec:skpl-binomial |
| $[m]_q$, $[m]_q!$ | $q$-số nguyên và giai thừa của nó | @sec:skpl-binomial |
| $A_1^q(k)$ | đại số Weyl lượng tử | @sec:skpl-quantum-weyl |
