---
title: Khi mômen bậc hai thất bại
source: content/D4-probabilistic-method/03-second-moment/07-smm-limits.md
source_hash: "0f6440c5"
translator: agent
reviewed_by: ""
---

Khi một vài kết cục hiếm mang phần lớn trung bình, phương sai lớn và phương pháp thất bại. Ta tìm toàn bộ khoảng giá trị của $p$ mà điều này xảy ra với đồ thị của @sec:fmm-limits.

## Một đồ thị có một phần dày

Cho $H$ là $K_4$ trên các đỉnh 1, 2, 3, 4, cùng với một đỉnh 5 nữa nối với đỉnh 1. Nó có $v = 5$ đỉnh và $e = 7$ cạnh, nên $e/v = 7/5$. Phần $K_4$ của nó có $6/4 = 3/2$ cạnh trên mỗi đỉnh, nhiều hơn chính $H$. @fig:smm-unbalanced vẽ $H$ và các số mũ của $n$ trong trung bình của hai số đếm.

::: figure fig:smm-unbalanced {fig=d4-smm-unbalanced width=1}
(a) Đồ thị $H$: một $K_4$ trên các đỉnh 1 đến 4, vẽ đậm, và một cạnh treo tới đỉnh 5. Nó có $7/5$ cạnh trên mỗi đỉnh, và $K_4$ của nó có $3/2$. (b) Với $p = n^{-a}$, số mũ $5 - 7a$ của $n$ trong $\mathbb{E} X_H$ và số mũ $4 - 6a$ trong $\mathbb{E} X_{K_4}$, với $0.6 \le a \le 0.8$. Trong dải $2/3 < a < 5/7$ số mũ thứ nhất dương và số mũ thứ hai âm.
:::

::: proposition prop:smm-unbalanced (Trung bình lớn mà không có bản sao nào) {lean="none: copies of a fixed graph in `G(n, p)` and asymptotics; the proof is long"}
Cho $H$ là đồ thị ở trên, và cho $p = n^{-a}$ với $2/3 < a < 5/7$. Gọi $X_H$ là số bản sao của $H$ trong $G(n, p)$. Khi đó
$$ \mathbb{E} X_H \to \infty , \qquad \mathbb{P}(X_H > 0) \to 0 , \qquad \frac{\operatorname{Var} X_H}{(\mathbb{E} X_H)^2} \to \infty . $$
:::

::: proof
Các tự đẳng cấu của $H$ giữ cố định các đỉnh 1 và 5 và hoán vị 2, 3 và 4, nên $a_H = 6$. Theo @eq:smm-xh-mean,
$$ \mathbb{E} X_H = \frac{n (n - 1)(n - 2)(n - 3)(n - 4)}{6} \, p^7 \ge \frac{n^5 p^7}{6 \cdot 2^5} = \frac{n^{5 - 7a}}{192} $$
với $n \ge 8$. Đại lượng này dần tới vô cùng vì $a < 5/7$. Mỗi bản sao của $H$ chứa một bản sao của $K_4$. Vậy, theo mômen bậc nhất và @eq:smm-k4-mean,
$$ \mathbb{P}(X_H > 0) \le \mathbb{P}(X_{K_4} > 0) \le \mathbb{E} X_{K_4} \le \frac{n^{4 - 6a}}{24} \to 0 , $$
vì $a > 2/3$. Với khẳng định cuối, trường hợp $\theta = 0$ của @thm:smm-paley-zygmund cho $\mathbb{E}[X_H^2] / (\mathbb{E} X_H)^2 \ge 1 / \mathbb{P}(X_H > 0) \to \infty$. Tỉ số $\operatorname{Var} X_H / (\mathbb{E} X_H)^2$ bằng thương này trừ 1.
:::

Nếu một số đếm bằng 0 whp thì mômen bậc hai của nó lớn hơn nhiều so với bình phương trung bình của nó. Phương sai đến từ biến cố hiếm là $G$ có một $K_4$. Khi đó $X_H$ xấp xỉ $4np \to \infty$, vì mỗi đỉnh của $K_4$ có khoảng $np$ láng giềng bên ngoài nó. Hai bản sao của $H$ có cùng $K_4$ và có cạnh treo tại cùng một đỉnh thì chung 6 trong 7 cạnh của chúng, và các cặp này làm $\Delta$ lớn.

Vậy ngưỡng của $H$ không phải là $n^{-5/7}$, nơi trung bình của nó trở nên lớn. Ngưỡng là $n^{-2/3}$, tức ngưỡng của phần dày nhất của nó. Phía trên $n^{-2/3}$ một $K_4$ xuất hiện, và cùng với nó là một bản sao của $H$. Chương 4 chứng minh rằng ngưỡng của mọi đồ thị cố định đều được xác định theo cách này bởi phần dày nhất của nó.

## Các giới hạn khác

Phương pháp mômen bậc hai không cho giới hạn của $\mathbb{P}(X = 0)$ khi $\mathbb{E} X$ vẫn bị chặn, như tại ngưỡng của $K_4$. Chương 9 tìm giới hạn đó bằng các bất đẳng thức Janson. Chúng cũng cho các cận nhỏ theo hàm mũ cho $\mathbb{P}(X = 0)$ ở những chỗ mà @thm:smm-second-moment chỉ cho một lũy thừa của $n$.

Với số $\omega(n)$ các ước nguyên tố, mômen bậc hai cho sự tập trung của @thm:smm-hardy-ramanujan, nhưng chứng minh của @prop:smm-erdos-kac bằng phương pháp mômen dùng mọi mômen. Sắc số của $G(n, 1/2)$ không phải là số đếm các cấu trúc nhỏ. Chương 7 chứng minh sự tập trung của nó bằng các martingale của P3, và Chương 9 tìm giá trị bậc nhất $n / (2 \log_2 n)$ của nó.

::: check chk:smm-limits
1. Với $p = n^{-0.7}$, các số mũ của $n$ trong $\mathbb{E} X_H$ và $\mathbb{E} X_{K_4}$ là bao nhiêu?
2. Cho $H'$ là một tam giác với một cạnh treo. Dải giá trị của $p$ mà trong đó $\mathbb{E} X_{H'} \to \infty$ và $X_{H'} = 0$ whp nằm ở đâu?
3. Vì sao $X = 0$ whp buộc $\operatorname{Var} X / (\mathbb{E} X)^2 \to \infty$ khi $\mathbb{E} X > 0$?
:::
