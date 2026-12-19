---
title: "Các tập co lại đều"
source: content/N6-measure/10-differentiation/05-ldiff-nicely.md
source_hash: "206efd2e"
translator: agent
reviewed_by: ""
---

Các hình cầu trong @thm:ldiff-lebesgue-differentiation có thể được thay bằng các tập khác. Chúng không cần chứa $x$, hay có tâm tại $x$. Chúng chỉ cần lấp đầy một phần cố định của một hình cầu quanh $x$.

::: definition def:ldiff-shrink-nicely (Các tập co lại đều)
Một dãy các tập đo được $E_1, E_2, \dots$ trong $\mathbb{R}^n$ **co lại đều** về $x$ nếu có các bán kính $r_k \to 0$ và một hằng số $\kappa > 0$ với
$$ E_k \subseteq B(x, r_k) \qquad \text{và} \qquad m(E_k) \ge \kappa \, m(B(x, r_k)) \qquad \text{với mọi } k . $$
:::

::: proposition prop:ldiff-nicely (Trung bình trên các tập co lại đều)
Cho $x$ là một điểm Lebesgue của $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, và cho $E_k$ co lại đều về $x$. Khi đó
$$ \lim_{k \to \infty} \frac{1}{m(E_k)} \int_{E_k} f \, dm = f(x) . $$
:::

::: proof
Như trong @eq:ldiff-average-error, với $B_k = B(x, r_k)$,
$$ \Big| \frac{1}{m(E_k)} \int_{E_k} f \, dm - f(x) \Big| \le \frac{1}{\kappa \, m(B_k)} \int_{B_k} |f(y) - f(x)| \, dy , $$
và vế phải dần tới $0$ theo @eq:ldiff-lebesgue-point.
:::

Trên $\mathbb{R}$ các khoảng $(x, x + h_k]$ và $(x - h_k, x]$ với $h_k \to 0$ co lại đều về $x$, với $r_k = 2h_k$ và $\kappa = \frac14$. Các khoảng nhị phân cũng vậy: với mỗi $k$, $x$ nằm trong một khoảng $I_k = (j 2^{-k}, (j + 1) 2^{-k}]$, và $I_k \subseteq B(x, 2^{1-k})$ với $m(I_k) = \frac14 m(B(x, 2^{1-k}))$. Với $\nu = g \cdot m$ trong đó $g$ khả tích trên $[0, 1]$, các tỉ số nhị phân $\nu(I_k) / m(I_k)$ của @fig:radn-ratios do đó dần tới $g(x)$ tại mỗi điểm Lebesgue của $g$, nên hầu khắp nơi. Đây là điều đã hứa ở @sec:radn-theorem.

Trong $\mathbb{R}^2$, các hình vuông $[0, h]^2$ co lại đều về góc $0$ khi $h \to 0$. Các hình chữ nhật mảnh thì không, như @fig:ldiff-nicely cho thấy. Điều kiện $m(E_k) \ge \kappa \, m(B(x, r_k))$ giữ cho các tập không mảnh hơn hình cầu quá nhiều.

::: figure fig:ldiff-nicely {fig=n6-ldiff-nicely width=0.95}
Bên trái: các khoảng nhị phân $I_k$ chứa $x = 0.3$ với $k = 1, \dots, 5$ (màu nhấn), mỗi khoảng nằm trong cửa sổ $B(x, 2^{1-k})$ (màu xám). Bên phải: các hình chữ nhật $[0, h] \times [0, h^2]$ với $h = 1$, $0.7$ và $0.45$, và các cung phần tư đường tròn tâm $0$ đi qua các góc xa của chúng (nét đứt). Một hình tròn $B(0, r)$ chứa một hình chữ nhật như vậy có $r \ge h$, nên hình chữ nhật lấp đầy nhiều nhất phần $\frac{h}{\pi}$ của nó. Phần này dần tới $0$, và các hình chữ nhật không co lại đều.
:::

Các trung bình có trọng số cũng là các trung bình địa phương. Điều này bao gồm các hàm làm trơn của @def:lsp-mollifier.

::: proposition prop:ldiff-approximate-identity (Đơn vị xấp xỉ)
Cho $\varphi$ là một hàm đo được bị chặn trên $\mathbb{R}^n$, bằng $0$ ở ngoài $B(0, 1)$, với $\int \varphi = 1$, và cho $\varphi_\varepsilon(x) = \varepsilon^{-n} \varphi(x / \varepsilon)$. Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, $f * \varphi_\varepsilon(x) \to f(x)$ khi $\varepsilon \to 0$ tại mọi điểm Lebesgue $x$ của $f$, nên hầu khắp nơi.
:::

::: proof
Cho $|\varphi| \le L$. Khi đó $\varphi_\varepsilon$ bằng $0$ ở ngoài $B(0, \varepsilon)$, $|\varphi_\varepsilon| \le L \varepsilon^{-n}$, và $\int \varphi_\varepsilon = 1$ theo @prop:lint-translation. Vậy
$$ |f * \varphi_\varepsilon(x) - f(x)| = \Big| \int (f(x - y) - f(x)) \, \varphi_\varepsilon(y) \, dy \Big| \le \frac{L}{\varepsilon^n} \int_{B(0, \varepsilon)} |f(x - y) - f(x)| \, dy . $$
Ánh xạ $y \mapsto x - y$ biến $B(0, \varepsilon)$ lên $B(x, \varepsilon)$ và giữ nguyên độ đo Lebesgue (@prop:omeas-dilation). Vậy vế phải bằng $L \, m(B(0, 1))$ nhân với trung bình của $|f(z) - f(x)|$ trên $B(x, \varepsilon)$, và trung bình này dần tới $0$.
:::

Với một hàm làm trơn $\varphi$ và $f \in L^p(\mathbb{R}^n)$ với $1 \le p < \infty$, $f * \varphi_\varepsilon \to f$ trong $L^p$ (@prop:lsp-mollify), và bây giờ còn hội tụ hầu khắp nơi.

::: check chk:ldiff-nicely
1. Các khoảng $(x + h, x + 2h)$ có co lại đều về $x$ khi $h \to 0$ không? Với $r$ và $\kappa$ nào?
2. Các hình tròn $B(x, h^2)$ có co lại đều về $x$ trong $\mathbb{R}^2$ khi $h \to 0$ không? Còn các hình tròn $B(x + (h, 0), h)$ thì sao?
:::
