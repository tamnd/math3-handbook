---
title: "Tóm tắt"
source: content/D3-graph-theory/08-turan/summary.md
source_hash: "d533ad7e"
translator: agent
reviewed_by: ""
---

- Số cực trị $\operatorname{ex}(n, H)$ là số cạnh lớn nhất của một đồ thị không chứa $H$ trên $n$ đỉnh.
- Mantel: $\operatorname{ex}(n, K_3) = \lfloor n^2/4 \rfloor$, và $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$ là đồ thị cực trị duy nhất. Một đồ thị có $m$ cạnh có ít nhất $m(4m - n^2)/(3n)$ tam giác.
- Đồ thị Turán $T_r(n)$ là đồ thị $r$-phần đầy đủ với các phần gần bằng nhau, và $t_r(n) \le (1 - \frac{1}{r}) \frac{n^2}{2}$. Turán: $\operatorname{ex}(n, K_{r+1}) = t_r(n)$, và $T_r(n)$ là đồ thị cực trị duy nhất. Các chứng minh: quy nạp trên một $K_r$, và phép đối xứng hóa Zykov, phép chép một đỉnh thành bản sao của một đỉnh có bậc lớn hơn.
- Caro-Wei: $\alpha(G) \ge \sum_v 1/(\deg v + 1)$, bằng một thứ tự ngẫu nhiên. Trong phần bù, nó cho cận Turán. Motzkin-Straus: giá trị lớn nhất của $\sum_{uv \in E} x_u x_v$ trên đơn hình là $\frac{1}{2}(1 - 1/\omega)$.
- Tính ổn định: một đồ thị không có tam giác và có $\delta > 2n/5$ là đồ thị hai phía. Đồ thị thổi phồng của $C_5$ cho thấy $2/5$ là chặt.
- Kővári-Sós-Turán: $\operatorname{ex}(n, K_{s,t}) = O(n^{2 - 1/s})$, bằng cách đếm hai cách các hình sao. Đồ thị cực $\operatorname{ER}_p$ không có $C_4$, nên $\operatorname{ex}(n, C_4) = (\frac{1}{2} + o(1)) n^{3/2}$.
- Erdős-Stone: $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ cạnh buộc có $K_{r+1}(t)$. Vậy $\operatorname{ex}(n, H) = (1 - \frac{1}{\chi(H) - 1} + o(1)) \frac{n^2}{2}$, và mật độ Turán là $\pi(H) = 1 - \frac{1}{\chi(H) - 1}$. Với $H$ hai phía, cấp của $\operatorname{ex}(n, H)$ thường vẫn còn mở.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ex}(n, H)$ | số cực trị của $H$ | @sec:tur-mantel |
| $T_r(n)$ | đồ thị Turán | @sec:tur-turan |
| $t_r(n)$ | số cạnh của $T_r(n)$ | @sec:tur-turan |
| $\operatorname{ER}_p$ | đồ thị cực trên $\mathbb{F}_p$ | @sec:tur-bipartite |
| $\pi(H)$ | mật độ Turán của $H$ | @sec:tur-erdos-stone |
