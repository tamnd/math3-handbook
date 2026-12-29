---
title: "Tóm tắt"
source: content/D9-boolean-functions/02-influences/summary.md
source_hash: "e4605e2e"
translator: agent
reviewed_by: ""
---

- Độ ảnh hưởng $\operatorname{Inf}_i[f]$ của một hàm Boole $f$ là xác suất để $i$ là tọa độ then chốt, tức là $f(x) \ne f(x^{\oplus i})$. Tổng độ ảnh hưởng $\mathbf{I}[f]$ là số trung bình các tọa độ then chốt (@def:infl-influence).
- Với đạo hàm $D_i f$, $\operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2] = \sum_{S \ni i} \hat{f}(S)^2$ và $\mathbf{I}[f] = \sum_k k \, W^k[f]$ (@prop:infl-fourier). Với hàm Boole tăng $f$, $\operatorname{Inf}_i[f] = \hat{f}(\{i\})$ (@prop:infl-monotone).
- Bất đẳng thức Poincaré $\operatorname{Var}(f) \le \mathbf{I}[f]$ đạt dấu bằng khi và chỉ khi bậc không quá $1$ (@thm:infl-poincare).
- Trong các hàm Boole tăng của $n$ bit, với $n$ lẻ, hàm đa số có tổng độ ảnh hưởng lớn nhất, xấp xỉ $\sqrt{2n/\pi}$ (@thm:infl-majority).
- Một tập gồm $a$ điểm có không quá $\frac{1}{2} a \log_2 a$ cạnh bên trong, và các hình lập phương con đạt dấu bằng, nên $\mathbf{I}[f] \ge 2 \alpha \log_2 (1/\alpha)$ (@thm:infl-edge-isoperimetry).
- Với $s_w$ bộ lạc, mỗi bộ lạc $w$ bit, hàm bộ lạc gần cân bằng, và mỗi độ ảnh hưởng là $\frac{\ln n}{n}(1 + o(1))$ (@prop:infl-tribes).
- Trên một tích của các không gian xác suất, $\operatorname{Inf}_i[f] = \mathbb{E}[\operatorname{Var}_i f]$ và $\operatorname{Var}(f) \le \mathbf{I}[f]$ với $f \in L^2$ (@prop:infl-product).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Inf}_i[f]$ | độ ảnh hưởng của tọa độ $i$ lên $f$ | @sec:infl-influence |
| $\mathbf{I}[f]$ | tổng độ ảnh hưởng của $f$, tổng các độ ảnh hưởng của các tọa độ của nó | @sec:infl-influence |
| $\operatorname{MaxInf}[f]$ | độ ảnh hưởng lớn nhất của một tọa độ lên $f$ | @sec:infl-influence |
| $D_i f$ | đạo hàm rời rạc của $f$ theo hướng $i$ | @sec:infl-derivative |
| $L_i f$ | toán tử Laplace theo hướng $i$ áp dụng cho $f$, tức là hàm $f - \mathbb{E}_i f$ | @sec:infl-derivative |
| $e(A)$ | số cạnh của hình lập phương có cả hai đầu trong tập $A$ | @sec:infl-edges |
| $\partial A$ | biên cạnh của một tập $A$ các điểm của hình lập phương, gồm các cạnh có đúng một đầu trong $A$ | @sec:infl-edges |
| $\mathrm{Tribes}_{w, s}$ | hàm bộ lạc với $s$ bộ lạc, mỗi bộ lạc $w$ tọa độ | @sec:infl-tribes |
| $\operatorname{Var}_i f$ | phương sai của $f$ theo tọa độ $i$, một hàm của các tọa độ khác | @sec:infl-product |
