---
title: "Tính chính quy và xấp xỉ"
source: content/N6-measure/12-riesz-representation/05-rmk-regularity.md
source_hash: "ce7dc456"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}^n$ ta không cần kiểm tra tính chính quy của một độ đo. Một tập là $\sigma$-compact nếu nó là một hợp đếm được các tập compact.

::: theorem thm:rmk-regular (Các độ đo hữu hạn trên các tập compact)
Giả sử mọi tập mở của $X$ là $\sigma$-compact, và cho $\mu$ là một độ đo Borel trên $X$ sao cho $\mu(K) < \infty$ với mọi $K$ compact. Khi đó $\mu$ là một độ đo Radon, và nó chính quy trong trên mọi tập Borel.
:::

::: proof
Theo ví dụ 4 của @ex:rmk-functionals, $\Lambda f = \int f \, d\mu$ là một phiếm hàm dương trên $C_c(X)$. Cho $\nu$ là độ đo Radon của nó theo @thm:rmk-riesz.

Trước hết, $\mu(U) = \nu(U)$ với mọi $U$ mở. Viết $U$ dưới dạng hợp của các tập compact $K_1 \subseteq K_2 \subseteq \dots$; hợp của hữu hạn tập compact là compact. Theo @thm:rmk-urysohn-lch có các $f_n$ với $K_n \cup \operatorname{supp} f_{n-1} \prec f_n \prec U$, trong đó $\operatorname{supp} f_0 = \varnothing$. Khi đó $f_n \le f_{n+1}$, và $f_n \to \mathbf{1}_U$ theo từng điểm, như trong @fig:rmk-regular. Theo định lý hội tụ đơn điệu (@thm:mct-monotone) cho $\mu$ và cho $\nu$,
$$ \mu(U) = \lim_n \int f_n \, d\mu = \lim_n \Lambda f_n = \lim_n \int f_n \, d\nu = \nu(U) . $$

Tiếp theo, cho $E$ là một tập Borel và $\varepsilon > 0$. Ta tìm một tập mở $U \supseteq E$ và một tập đóng $F \subseteq E$ với $\nu(U \setminus F) < \varepsilon$. Viết $X = \bigcup_j K_j$ với các $K_j$ compact. Vì $\nu(E \cap K_j) < \infty$, tính chính quy ngoài cho các tập mở $U_j \supseteq E \cap K_j$ với $\nu(U_j \setminus (E \cap K_j)) < \varepsilon 2^{-j-1}$. Khi đó $U = \bigcup_j U_j$ mở, $U \supseteq E$, và $\nu(U \setminus E) < \varepsilon/2$. Làm như vậy với $X \setminus E$ ta được một tập mở $W \supseteq X \setminus E$ với $\nu(W \cap E) < \varepsilon/2$. Đặt $F = X \setminus W$.

Bây giờ $U \setminus F$ mở, nên $\mu(U \setminus F) = \nu(U \setminus F) < \varepsilon$. Điều này cho $\mu(U) < \mu(E) + \varepsilon$ và $\mu(F) > \mu(E) - \varepsilon$ khi $\mu(E) < \infty$, và $\mu(F) = \infty$ khi $\mu(E) = \infty$. Tập đóng $F$ là hợp của các tập compact $F \cap (K_1 \cup \dots \cup K_j)$, nên độ đo của chúng dần tới $\mu(F)$ theo @thm:salg-continuity. Vậy $\mu$ chính quy ngoài và chính quy trong trên $E$.
:::

::: figure fig:rmk-regular {fig=n6-rmk-regular width=0.95}
Các hàm tăng tới hàm chỉ thị của $U = (0, 4)$ (tô bóng). Các tập compact $L_n = [2^{-n}, 4 - 2^{-n}]$ tăng tới $U$. Hàm $f_n$ bằng $1$ trên $L_n$ và bằng $0$ ở ngoài $L_{n+1}$, nên $L_n \prec f_n \prec U$, và $f_{n+1} = 1$ trên giá của $f_n$. Được vẽ với $n = 1, \dots, 4$, với $\int f_n \, dx = 4 - 3 \cdot 2^{-n-1}$.
:::

Trong $\mathbb{R}^n$ mọi tập mở $U \ne \mathbb{R}^n$ là hợp của các tập compact gồm các điểm $x \in U$ với $|x| \le k$ và $d(x, \mathbb{R}^n \setminus U) \ge 1/k$. Vậy mọi độ đo Borel trên $\mathbb{R}^n$ hữu hạn trên các tập compact là một độ đo Radon. Điều này đúng với độ đo Lebesgue, với các độ đo Lebesgue-Stieltjes của @def:omeas-stieltjes, và với $\mu(E) = \int_E g \, dm_n$ trong đó $g \ge 0$ khả tích trên mọi tập bị chặn. Nó cũng đúng trên mọi tập con mở hoặc đóng của $\mathbb{R}^n$.

## Xấp xỉ bằng các hàm liên tục

::: theorem thm:rmk-cc-dense (Tính trù mật của các hàm liên tục)
Cho $\mu$ là một độ đo Radon trên $X$ và $1 \le p < \infty$. Khi đó $C_c(X)$ trù mật trong $L^p(\mu)$.
:::

::: proof
Một hàm $f \in C_c(X)$ có $|f|^p \le \lVert f \rVert_X^p \mathbf{1}_{\operatorname{supp} f}$, nên $f \in L^p(\mu)$. Theo phần 1 của @thm:lsp-dense và bất đẳng thức Minkowski, chỉ cần xấp xỉ $\mathbf{1}_E$ với một tập Borel $E$ có $\mu(E) < \infty$. Cho $\varepsilon > 0$. @prop:rmk-inner-finite cho một tập compact $K \subseteq E$ với $\mu(E \setminus K) < \varepsilon$, và tính chính quy ngoài cho một tập mở $U \supseteq E$ với $\mu(U \setminus E) < \varepsilon$. Lấy $g$ với $K \prec g \prec U$. Khi đó $|g - \mathbf{1}_E| \le \mathbf{1}_{U \setminus K}$, nên $\lVert g - \mathbf{1}_E \rVert_p^p \le \mu(U \setminus K) < 2 \varepsilon$.
:::

Với $p = \infty$ định lý không đúng (@exr:rmk-cc-not-dense-linf). Một hàm trong $L^p$ gần một hàm liên tục theo chuẩn. Định lý Lusin nói nhiều hơn: một hàm đo được là liên tục sau khi ta bỏ đi một tập có độ đo nhỏ.

::: proposition prop:rmk-lusin (Định lý Lusin)
Cho $\mu$ là một độ đo Radon trên $X$, và cho $f : X \to \mathbb{R}$ đo được Borel với $f = 0$ ở ngoài một tập có độ đo hữu hạn. Với mọi $\varepsilon > 0$ có một $g \in C_c(X)$ với $\mu(\{f \ne g\}) < \varepsilon$.
:::

Chứng minh là @exr:rmk-lusin. Trên $[0, 1]$ với độ đo Lebesgue, hàm chỉ thị của các số hữu tỉ bằng $g = 0$ ở ngoài một tập có độ đo không, nhưng nó không liên tục tại điểm nào.

::: check chk:rmk-regularity
1. Viết $U = (0, 1)$ dưới dạng một hợp các tập compact tăng dần.
2. Mọi tập mở của $\mathbb{R}$ là $\sigma$-compact. Vì sao $\mu = \sum_{k \ge 1} \delta_{1/k}$ không phải là một độ đo Radon trên $\mathbb{R}$?
3. Chứng minh của @thm:rmk-cc-dense không còn đúng ở đâu khi $p = \infty$?
:::
