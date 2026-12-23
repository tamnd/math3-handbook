---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/01-turan-stability/summary.md
source_hash: "89c724b5"
translator: agent
reviewed_by: ""
---

- Một đồ thị có $n$ đỉnh và $\lfloor n^2/4 \rfloor + 1$ cạnh có ít nhất $\lfloor n/2 \rfloor$ tam giác (@thm:tstb-rademacher). Đồ thị Turán thêm một cạnh có đúng số tam giác này.
- Nếu $k_s(G) > 0$ và $s \ge 2$ thì $\frac{k_{s+1}}{k_s} \ge \frac{1}{s^2 - 1} \left( \frac{s^2 k_s}{k_{s-1}} - n \right)$ (@thm:tstb-moon-moser). Vậy một đồ thị có nhiều hơn cận Turán $\varepsilon \frac{n^2}{2}$ cạnh thì có ít nhất $c\, n^{r+1}$ bản sao của $K_{r+1}$, trong đó $c > 0$ chỉ phụ thuộc vào $r$ và $\varepsilon$ (@cor:tstb-many-cliques).
- Với một đồ thị $G$ không chứa $K_{r+1}$, có một đồ thị đa phần đầy đủ $H$ có nhiều nhất $r$ phần trên cùng các đỉnh đó với $d_H(v) \ge d_G(v)$ cho mỗi $v$ (@thm:tstb-degree-majorization). Mỗi phần gồm một đỉnh có bậc lớn nhất trong phần còn lại và các đỉnh không kề với nó trong phần còn lại. Từ đó suy ra định lý Turán, cùng với trường hợp đẳng thức.
- Một đồ thị không chứa $K_{r+1}$ và có $t_r(n) - t$ cạnh trở thành đồ thị $r$-phần sau khi xóa không quá $t$ cạnh (@thm:tstb-furedi).
- Với mỗi $\varepsilon > 0$, một đồ thị không chứa $K_{r+1}$ và có ít nhất $t_r(n) - \delta n^2$ cạnh có khoảng cách chỉnh sửa không quá $\varepsilon n^2$ đến $T_r(n)$, với $\delta = \min \left( \frac{\varepsilon}{6}, \frac{\varepsilon^2}{2r} \right)$ (@thm:tstb-stability).
- Một đồ thị không có tam giác và không phải là đồ thị hai phía có nhiều nhất $\lfloor \frac{(n-1)^2}{4} \rfloor + 1$ cạnh (@prop:tstb-nonbipartite). Với mọi $r$, cận là $t_r(n) - \lfloor \frac{n}{r} \rfloor + 1$ khi $n \ge 2r + 1$, theo một định lý của Brouwer mà ta chỉ phát biểu.
- Một đồ thị có $n$ đỉnh và $m$ cạnh, và phải xóa ít nhất $D$ cạnh để trở thành đồ thị hai phía, có ít nhất $\frac{n}{6} \left( m + D - \frac{n^2}{4} \right)$ tam giác (@lem:tstb-far).
- Một đồ thị không chứa $K_{r+1}$ và có $\delta(G) > \frac{3r - 4}{3r - 1}\, n$, với $r \ge 2$, là đồ thị $r$-phần (@thm:tstb-aes). Đồ thị nối của đồ thị thổi phồng của chu trình 5 đỉnh và các tập độc lập cho thấy con số này là tốt nhất (@ex:tstb-join).
- Một đồ thị không có tam giác trở thành đồ thị hai phía sau khi xóa không quá $\min \left( \frac{m}{2}, m - \frac{4m^2}{n^2} \right) \le \frac{n^2}{16}$ cạnh (@thm:tstb-efps). Erdős nêu giả thuyết về cận $\frac{n^2}{25}$, và điều này còn mở.
- Các phần được tìm bằng một thuật toán ngắn (@alg:tstb-partition). Tìm số chính xác các cạnh phải xóa là một bài toán lát cắt cực đại, và một chương trình giải được nó cho các đồ thị nhỏ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e(G)$ | số cạnh của đồ thị $G$; $e(V_i)$ đếm các cạnh nằm bên trong tập $V_i$ | @sec:tstb-furedi |
| $k_s(G)$ | số đồ thị con đầy đủ trên $s$ đỉnh | @sec:tstb-supersaturation |
| $N(v)$ | lân cận của đỉnh $v$ | @sec:tstb-supersaturation |
| $T_r(n)$ | đồ thị Turán có $r$ phần trên $n$ đỉnh | @sec:tstb-supersaturation |
| $t_r(n)$ | số cạnh của đồ thị Turán $T_r(n)$ | @sec:tstb-majorization |
| $t(v)$ | số tam giác chứa đỉnh $v$ | @sec:tstb-stability |
| $\delta(G)$ | bậc nhỏ nhất của đồ thị $G$ | @sec:tstb-minimum-degree |
