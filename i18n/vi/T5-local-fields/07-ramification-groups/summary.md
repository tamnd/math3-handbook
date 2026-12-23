---
title: "Tóm tắt"
source: content/T5-local-fields/07-ramification-groups/summary.md
source_hash: "5dd7ac45"
translator: agent
reviewed_by: ""
---

- Nếu mở rộng thặng dư của $L/K$ tách được thì $\mathcal{O}_L = \mathcal{O}_K[x]$ với một phần tử $x$ (@thm:lrmg-monogenic). Do đó chỉ cần một phần tử để đo mọi tự đẳng cấu.
- Nhóm $G_i$ gồm các tự đẳng cấu tác động tầm thường trên $\mathcal{O}_L/\Pi^{i + 1}$. Nhóm thương $G/G_0$ là nhóm Galois của mở rộng thặng dư, và $H_i = H \cap G_i$ với mỗi nhóm con $H$ (@prop:lrmg-lower).
- Nhóm thương $G_0/G_1$ đẳng cấu với một nhóm con của $\ell^\times$, và $G_i/G_{i + 1}$ đẳng cấu với một nhóm con của $\ell$ khi $i \geq 1$ (@thm:lrmg-quotients). Do đó $G_1$ là $p$-nhóm con Sylow duy nhất của $G_0$, và mọi nhóm Galois hữu hạn trên một trường địa phương đều giải được (@cor:lrmg-solvable).
- Ảnh của $G_u$ trong một nhóm thương $G/H$ có số thứ tự $\varphi_{L/M}(u)$ (@thm:lrmg-herbrand). Trong một tháp mở rộng, hàm Herbrand là hợp của các hàm Herbrand của từng tầng (@prop:lrmg-tower).
- Theo cách đánh số trên, các nhóm chuyển sang nhóm thương mà số thứ tự không đổi (@thm:lrmg-upper), kể cả với các mở rộng vô hạn (@cor:lrmg-infinite). Với nhóm abel, các điểm nhảy trên là số nguyên. Đây là định lý Hasse-Arf, được phát biểu không kèm chứng minh (@thm:lrmg-hasse-arf).
- Với $\mathbb{Q}_p(\zeta_{p^n})$, nhóm $G^v$ với $v \geq 0$ gồm các $a \equiv 1 \pmod{p^m}$, trong đó $m$ là số nguyên nhỏ nhất $\geq v$ (@prop:lrmg-cyclotomic).
- Với một mở rộng cyclic có bậc nguyên tố $r$ của các trường địa phương, nhóm chuẩn có chỉ số $r$ (@thm:lrmg-norm-index). Chuẩn là song ánh trên mỗi mức của nhóm các phần tử khả nghịch, trừ mức tại điểm nhảy (@lem:lrmg-norm-filtration).
- Đa giác Newton của $g(\Pi x + \Pi)$ với một đa thức Eisenstein $g(x)$ cho thấy mọi điểm nhảy (@prop:lrmg-ramification-polygon, @alg:lrmg-breaks).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $i_G(\sigma)$ | định giá nhỏ nhất của $\sigma(y) - y$ với $y \in \mathcal{O}_L$ | @sec:lrmg-lower |
| $G_u$ | nhóm phân nhánh theo cách đánh số dưới | @sec:lrmg-lower |
| $\theta_i$ | ánh xạ $\sigma \mapsto \frac{\sigma(\Pi)}\Pi$ trên $G_i/G_{i + 1}$ | @sec:lrmg-quotients |
| $\varphi_{L/K}$ | hàm Herbrand | @sec:lrmg-herbrand |
| $\psi_{L/K}$ | hàm ngược của hàm Herbrand | @sec:lrmg-herbrand |
| $G^v$ | nhóm phân nhánh theo cách đánh số trên | @sec:lrmg-upper |
| $N_m$ | chuẩn trên mức $m$ của nhóm các phần tử khả nghịch | @sec:lrmg-norm-index |

## Các ví dụ chính

| Mở rộng | cấp của $G_0, G_1, \dots$ | điểm nhảy dưới | điểm nhảy trên |
| --- | --- | --- | --- |
| trường $\mathbb{Q}_2(\sqrt3)$ trên $\mathbb{Q}_2$ | $2, 2, 1$ | $1$ | $1$ |
| trường $\mathbb{Q}_2(\sqrt2)$ trên $\mathbb{Q}_2$ | $2, 2, 2, 1$ | $2$ | $2$ |
| trường $\mathbb{Q}_2(\zeta_8)$ trên $\mathbb{Q}_2$ | $4, 4, 2, 2, 1$ | $1, 3$ | $1, 2$ |
| trường $\mathbb{Q}_3(\zeta_9)$ trên $\mathbb{Q}_3$ | $6, 3, 3, 1$ | $0, 2$ | $0, 1$ |
| trường $\mathbb{Q}_3(\sqrt[3]2, \zeta_3)$ trên $\mathbb{Q}_3$ | $6, 3, 1$ | $0, 1$ | $0, \frac12$ |
| trường $\mathbb{Q}_3(\sqrt[3]3, \zeta_3)$ trên $\mathbb{Q}_3$ | $6, 3, 3, 3, 1$ | $0, 3$ | $0, \frac32$ |
