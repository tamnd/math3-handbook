---
title: "Lời giải"
source: content/N6-measure/10-differentiation/solutions.md
source_hash: "35d7fb31"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ldiff-averages
1. $A_r f(x) = \frac{1}{2r} \int_{x - r}^{x + r} y^2 \, dy = x^2 + \frac{r^2}{3}$.
2. Nửa mặt phẳng chứa một nửa hình tròn $B(0, r)$, nên $A_r f(0) = \frac12$ với mọi $r$, trong khi $f(0) = 1$.
3. Có. Nó bị chặn trên $\{ |x| \ge 1 \}$, và $\int_{-1}^{1} |x|^{-1/2} \, dx = 4$. Vậy tích phân của nó trên mỗi tập bị chặn là hữu hạn.
:::

::: answer chk:ldiff-vitali-lemma
1. Các bán kính là $1.5$, $1$ và $0.5$, nên thứ tự là $(1, 4)$, $(0, 2)$, $(3.5, 4.5)$. Thuật toán chọn $(1, 4)$, và hai khoảng kia giao nó. Khi đó $3B = (-2, 7)$ chứa hợp $(0, 4.5)$, và $4.5 \le 3 \cdot 3 = 9$.
2. Lấy $I = (0, 1)$ và $J = (0, 10)$. Nếu $I$ đứng trước, thì $J$ giao $I$ và không được chọn, nhưng $J$ không nằm trong $3I = (-1, 2)$.
:::

::: answer chk:ldiff-maximal
1. $B(3, 3) = (0, 6)$ chứa $[0, 1]$ trừ điểm $0$, nên trung bình của $f$ trên nó là $\frac16$. Vậy $Mf(3) \ge \frac16$.
2. Theo @prop:ldiff-continuous-averages, $A_r |f|(x) \to |f(x)|$ khi $r \to 0$, và $Mf(x) \ge A_r |f|(x)$ với mỗi $r$.
3. Tại điểm giữa, cửa sổ $k = 0$ cho $3$. Tại mỗi đầu, cửa sổ $k = 1$ cho $\frac33 = 1$, và các cửa sổ lớn hơn cho $\frac{3}{2k + 1} \le 1$. Vậy $Ma = (1, 3, 1)$.
:::

::: answer chk:ldiff-theorem
1. Mọi điểm trừ $0$ và $1$. Gần các điểm khác $f$ là hằng số. Tại $0$ và $1$ trung bình của $|f - f(x)|$ trên $B(x, r)$ là $\frac12$ khi $r \le 1$.
2. Không: $f(0) = 1$, và $|f(y) - 1| = 1$ với hầu hết mọi $y$, nên trung bình là $1$. Với hàm $0$ thì điểm $0$ là một điểm Lebesgue.
3. Tính liên tục của $g$ cho $\Omega g = 0$, qua @eq:ldiff-average-error. Chuẩn nhỏ $\lVert h \rVert_1$ làm cho các tập $\{ Mh > \alpha \}$ và $\{ |h| > \alpha \}$ nhỏ, qua @thm:ldiff-maximal-inequality và @prop:lint-markov.
:::

::: answer chk:ldiff-nicely
1. Có. Khoảng $(x + h, x + 2h)$ nằm trong $B(x, 2h)$, và độ dài $h$ của nó bằng $\frac14$ độ dài $4h$ của hình cầu. Vậy $r = 2h$ và $\kappa = \frac14$.
2. Có, với cả hai. Với $B(x, h^2)$ lấy $r = h^2$ và $\kappa = 1$. Hình tròn $B(x + (h, 0), h)$ nằm trong $B(x, 2h)$, và diện tích của nó bằng $\frac14$ diện tích của $B(x, 2h)$, nên $\kappa = \frac14$.
:::

::: answer chk:ldiff-ftc
1. $F(x) = \min(x, \frac12)$. Khi đó $F'(x) = f(x)$ tại mọi $x \in (0, 1)$ trừ $\frac12$, nơi $F$ không có đạo hàm. Đây là các điểm Lebesgue của $f$ trong $(0, 1)$.
2. Với một khoảng, $k = 1$, định nghĩa nói rằng một hàm liên tục tuyệt đối thì liên tục.
3. Không. Một hàm Lipschitz thì liên tục tuyệt đối, còn $c$ thì không (@prop:ldiff-cantor). Chẳng hạn, $c$ tăng thêm $2^{-j}$ trên $[0, 3^{-j}]$, và $(3/2)^j \to \infty$.
:::

::: answer chk:ldiff-monotone
1. $F' = 0$ tại mọi $x \ne \frac12$. Vậy $\int_0^1 F' = 0 < 1 = F(1) - F(0)$.
2. $F' = 1 + c' = 1$ hầu khắp nơi, nên $\int_0^1 F' = 1$, trong khi $F(1) - F(0) = 2$.
3. Phần 1 cần một họ hữu hạn các hình cầu. Để có một họ như vậy, chứng minh của @thm:ldiff-maximal-inequality lấy một tập compact bên trong một tập đo được. Ta chưa biết $F_\alpha$ có đo được hay không. Phần 2 lấy cả họ vô hạn, và nó chặn trực tiếp độ đo ngoài $m^*(F_\alpha)$.
:::

## Bài tập

::: solution exr:ldiff-indicator-maximal
Với $0 < x < 1$, các hình cầu nhỏ quanh $x$ nằm trong $[0, 1]$, nên $Mf(x) = 1$, giá trị lớn nhất. Cho $x \le 0$ và $s = |x|$. Với $r \le s$ trung bình trên $(x - r, x + r)$ là $0$. Với $s \le r \le s + 1$ nó là $\frac{r - s}{2r}$, tăng theo $r$. Với $r \ge s + 1$ nó là $\frac{1}{2r}$, giảm theo $r$. Vậy $Mf(x) = \frac{1}{2(1 + s)}$. Trường hợp $x \ge 1$ cũng vậy theo tính đối xứng qua $\frac12$, nên
$$ Mf(x) = 1 \text{ trên } (0, 1) , \qquad Mf(x) = \frac{1}{1 + |2x - 1|} \text{ ở những chỗ khác} . $$
Tại $0$ và $1$ giá trị là $\frac12$, dù $f = 1$ ở đó. Tập $\{ Mf > \alpha \}$ rỗng khi $\alpha \ge 1$, nó là $(0, 1)$ khi $\frac12 \le \alpha < 1$, và nó là khoảng mở $|2x - 1| < \frac1\alpha - 1$ khi $\alpha < \frac12$. Vậy $Mf$ nửa liên tục dưới. Vì $Mf(x) \ge \frac{1}{4|x|}$ với $x \le -1$, $Mf$ không khả tích.
:::

::: solution exr:ldiff-step-points
Đặt $c_0 = c_{k+1} = 0$, để gần $t_i$ ta có $f = c_i$ bên trái $t_i$ và $f = c_{i+1}$ tại $t_i$ và bên phải nó. Mỗi điểm không phải là một trong $t_0, \dots, t_k$ có một lân cận trên đó $f$ là hằng số, nên nó là một điểm Lebesgue. Tại $t_i$ và với $r$ nhỏ, trung bình của $|f - f(t_i)|$ trên $B(t_i, r)$ là $\frac12 |c_i - c_{i+1}|$. Vậy $t_i$ là một điểm Lebesgue khi và chỉ khi $c_i = c_{i+1}$.
:::

::: solution exr:ldiff-square-corner
Cho $r < \frac12$. Tại góc, $E \cap B(x, r)$ là một phần tư hình tròn, nên tỉ số là $\frac14$. Tại $(\frac12, 0)$ nó là một nửa hình tròn, nên tỉ số là $\frac12$.
:::

::: solution exr:ldiff-sqrt
Hàm $f(t) = \frac{1}{2\sqrt{t}}$ thuộc $L^1[0, 1]$, với tích phân $1$, và $\sqrt{x} = \int_0^x f$. Một tích phân có dạng này liên tục tuyệt đối. Nhưng $\frac{\sqrt{h} - \sqrt{0}}{h} = h^{-1/2}$ dần tới $\infty$ khi $h \to 0$, nên không có hằng số Lipschitz nào dùng được.
:::

::: solution exr:ldiff-maximal-log
Với $0 < y < 1$, đạo hàm của $-\frac{1}{\log t}$ là $\frac{1}{t \log^2 t}$, nên $\int_0^y f = \frac{1}{|\log y|}$ khi $y \le \frac12$. Nói riêng $\lVert f \rVert_1 = \frac{1}{\log 2}$. Với $0 < x < \frac14$, hình cầu $B(x, x) = (0, 2x)$ cho
$$ Mf(x) \ge \frac{1}{2x} \int_0^{2x} f = \frac{1}{2x \lvert \log 2x \rvert} \ge \frac{1}{2x \lvert \log x \rvert} , $$
vì $|\log 2x| = |\log x| - \log 2$. Tích phân của $\frac{1}{2x |\log x|}$ trên $(0, \frac14)$ là vô hạn, vì $-\frac12 \log |\log x|$ là một nguyên hàm, và nó dần tới $-\infty$ khi $x \to 0$. Vậy $Mf$ không khả tích trên tập bị chặn $(0, \frac14)$.
:::

::: solution exr:ldiff-two-indicators
Hàm đối xứng qua $\frac32$. Tại $\frac32$, hình cầu bán kính $r$ chứa khối lượng $0$ khi $r \le \frac12$, khối lượng $2(r - \frac12)$ khi $\frac12 \le r \le \frac32$, và khối lượng $2$ khi $r$ lớn hơn. Trung bình $\frac{r - 1/2}{r}$ tăng tới $\frac23$ tại $r = \frac32$, và $\frac1r$ giảm sau đó. Vậy $Mf(\frac32) = \frac23$.

Cho $x \ge 3$. Hình cầu tốt nhất chỉ chạm tới $[2, 3]$ là $B(x, x - 2)$, với trung bình $\frac{1}{2(x - 2)}$. Hình cầu tốt nhất chạm tới cả hai khoảng là $B(x, x)$, với trung bình $\frac1x$. Một hình cầu chứa một phần của một khoảng có thể lớn lên để chứa cả khoảng đó, với một trung bình lớn hơn. Vậy
$$ Mf(x) = \max\Big( \frac{1}{2(x - 2)}, \frac1x \Big) , $$
bằng $\frac{1}{2(x - 2)}$ trên $[3, 4]$ và bằng $\frac1x$ khi $x \ge 4$. Trên $[0, 3]$ ta có $Mf \ge \frac12$. Vậy với $\alpha \le \frac14$, $\{ Mf > \alpha \} = (3 - \frac1\alpha, \frac1\alpha)$, có độ dài $\frac2\alpha - 3$. Cận của @thm:ldiff-maximal-inequality là $\frac{3}{\alpha} \lVert f \rVert_1 = \frac6\alpha$, lớn hơn khoảng ba lần.
:::

::: solution exr:ldiff-window-average
Ta có $\varphi_\varepsilon(x - y) = \frac{1}{2\varepsilon}$ khi $|x - y| \le \varepsilon$ và bằng $0$ trong trường hợp khác. Vậy
$$ f * \varphi_\varepsilon(x) = \frac{1}{2\varepsilon} \int_{x - \varepsilon}^{x + \varepsilon} f(y) \, dy = A_\varepsilon f(x) , $$
vì hai đầu mút lập thành một tập có độ đo không. Với $f = \mathbf{1}_{[0, 1]}$ và $\varepsilon \le 1$, $f * \varphi_\varepsilon(0) = \frac12$, nên giới hạn là $\frac12 \ne f(0)$.
:::

::: solution exr:ldiff-ac-bv
Lấy $\delta$ ứng với $\varepsilon = 1$, và cắt $[a, b]$ thành $j$ khoảng có độ dài nhỏ hơn $\delta$. Cho $P$ là một phân hoạch, và thêm $j - 1$ điểm cắt vào nó. Điều này không làm $V(F, P)$ nhỏ đi. Các mảnh của phân hoạch mới nằm trong một trong $j$ khoảng đó rời nhau và có tổng độ dài nhỏ hơn $\delta$, nên tổng của chúng nhỏ hơn $1$. Vậy $V(F, P) < j$, và $V_a^b(F) \le j$.

Hàm $\mathbf{1}_{[1/2, 1]}$ có biến phân $1$ trên $[0, 1]$, nhưng nó không liên tục, nên nó không liên tục tuyệt đối.
:::

::: solution exr:ldiff-half-density
Giả sử $m(E) > 0$. Theo @thm:ldiff-density, hầu hết mọi điểm của $E$ là điểm mật độ của $E$, nên có một điểm $x$ như vậy. Khi đó $m(E \cap (x - r, x + r)) / 2r \to 1$, nên tỉ số này lớn hơn $\frac12$ với một $r$ nhỏ. Điều này trái với giả thiết, nên $m(E) = 0$.
:::

::: solution exr:ldiff-jump-derivative
Hàm $J$ tăng và liên tục phải, và $J(x) \le \sum_k d_k$. Độ đo Lebesgue-Stieltjes $\mu_J$ của nó đặt khối lượng $d_k$ tại mỗi $x_k$, vì nó cho $(s, t]$ khối lượng $\sum_{s < x_k \le t} d_k$. Độ đo $\mu_J$ tập trung trên tập đếm được $\{ x_1, x_2, \dots \}$, là tập có độ đo không, nên $\mu_J \perp m$, và $g = 0$ trong @prop:ldiff-measure-derivative. Các khoảng $(x, x + h]$ và $(x - h, x]$ co lại đều về $x$, và $\mu_J$ cho chúng các khối lượng $J(x + h) - J(x)$ và $J(x) - J(x - h)$. Vậy với hầu hết mọi $x$ cả hai thương sai phân một phía đều dần tới $0$, và $J'(x) = 0$.
:::

::: solution exr:ldiff-vitali-proof
Cho $R$ là cận trên đúng của các bán kính, và cho $\mathcal{F}_j$ chứa các hình cầu của $\mathcal{F}$ có bán kính trong $(2^{-j-1} R, 2^{-j} R]$, với $j \ge 0$. Theo bổ đề Zorn, cho $\mathcal{G}_0$ là một họ con rời nhau tối đại của $\mathcal{F}_0$. Với $j \ge 1$, cho $\mathcal{G}_j$ là một họ con rời nhau tối đại của các hình cầu trong $\mathcal{F}_j$ không giao hình cầu nào của $\mathcal{G}_0 \cup \dots \cup \mathcal{G}_{j-1}$. Cho $\mathcal{G}$ là hợp của mọi $\mathcal{G}_j$. Các hình cầu của nó rời nhau.

Cho $B = B(x, r)$ thuộc $\mathcal{F}_j$. Nếu $B$ không giao hình cầu nào của $\mathcal{G}_0 \cup \dots \cup \mathcal{G}_j$, ta có thể thêm nó vào $\mathcal{G}_j$. Vậy $B$ giao một hình cầu $B' = B(x', r')$ của $\mathcal{G}_i$ với $i \le j$. Khi đó $r' > 2^{-i-1} R \ge 2^{-j-1} R \ge \frac{r}{2}$, nên $r \le 2r'$. Một điểm $y \in B$ có $|y - x'| < 2r + r' \le 5r'$, nên $B \subseteq 5B'$.

Các hình cầu rời nhau chứa các điểm khác nhau có tọa độ hữu tỉ, nên $\mathcal{G}$ đếm được.
:::

::: solution exr:ldiff-dyadic-maximal
Tập $\{ M_d f > \alpha \}$ là hợp của các khoảng nhị phân $Q$ với $\frac{1}{m(Q)} \int_Q |f| > \alpha$. Một $Q$ như vậy có $m(Q) < \lVert f \rVert_1 / \alpha$. Các khoảng nhị phân chứa một $Q$ cho trước lập thành một xích có độ dài tăng gấp đôi, nên chỉ hữu hạn khoảng trong chúng có tính chất này, và $Q$ nằm trong một khoảng lớn nhất. Hai khoảng nhị phân hoặc rời nhau hoặc khoảng này chứa khoảng kia. Vậy các khoảng lớn nhất $Q_1, Q_2, \dots$ rời nhau, và chúng phủ tập đó. Khi đó
$$ m\{ M_d f > \alpha \} = \sum_j m(Q_j) \le \sum_j \frac{1}{\alpha} \int_{Q_j} |f| \le \frac{1}{\alpha} \lVert f \rVert_1 . $$
:::

::: solution exr:ldiff-lp-points
Với mỗi số hữu tỉ $q$, $|f - q|^p \le 2^{p-1} (|f|^p + |q|^p)$ khả tích địa phương. Theo @thm:ldiff-lebesgue-differentiation có một tập có độ đo không $Z_q$ mà ở ngoài nó $A_r(|f - q|^p)(x) \to |f(x) - q|^p$. Hợp $Z$ của mọi $Z_q$ có độ đo không. Cho $x \notin Z$ và $\varepsilon > 0$, và lấy một số hữu tỉ $q$ với $|f(x) - q| < \varepsilon$. Trên $B(x, r)$ với độ đo $m / m(B(x, r))$, @thm:lsp-minkowski cho
$$ \big( A_r(|f - f(x)|^p)(x) \big)^{1/p} \le \big( A_r(|f - q|^p)(x) \big)^{1/p} + |q - f(x)| . $$
Khi $r \to 0$ vế phải dần tới $2 |f(x) - q| < 2\varepsilon$. Vậy vế trái dần tới $0$.
:::

::: solution exr:ldiff-ftc-proof
Theo @thm:ldiff-ftc, $F(t) - F(s) = \int_s^t F'$. Với một phân hoạch $P$,
$$ V(F, P) = \sum_i \Big| \int_{x_{i-1}}^{x_i} F' \Big| \le \int_a^b |F'| , $$
nên $V_a^b(F) \le \int_a^b |F'|$. Chứng minh của @thm:ldiff-ftc cho thấy hàm biến phân $v$ liên tục tuyệt đối, và nó tăng. Vậy $v(b) - v(a) = \int_a^b v'$, với $v(a) = 0$ và $v(b) = V_a^b(F)$. Với $h > 0$, phân hoạch $\{ a, x, x + h \}$ của $[a, x + h]$ cho $|F(x + h) - F(x)| \le v(x + h) - v(x)$. Vậy $|F'(x)| \le v'(x)$ ở mọi nơi cả hai đạo hàm tồn tại, tức là hầu khắp nơi. Khi đó $\int_a^b |F'| \le \int_a^b v' = V_a^b(F)$.
:::

::: solution exr:ldiff-hardylittlewood1930
Cho $G(x) = \int_0^x |f| - \alpha x$, một hàm liên tục, với tích phân lấy có dấu khi $x < 0$. Một điểm $x$ có $M^+ f(x) > \alpha$ khi và chỉ khi $G(y) > G(x)$ với một $y > x$ nào đó. Cho $O$ là tập các điểm này. Nó mở, vì $G$ liên tục.

Khi $x \to \infty$, $G(x) \le \lVert f \rVert_1 - \alpha x \to -\infty$, và khi $x \to -\infty$, $G(x) \ge \alpha |x| - \lVert f \rVert_1 \to \infty$. Cho $(a, b)$ là một phần liên thông lớn nhất có thể của $O$. Nếu $b = \infty$, lấy $x > a$ và một điểm $z \ge x$ tại đó $G$ lớn nhất trên $[x, \infty)$. Khi đó $z \in O$, điều này không thể xảy ra. Vậy $b$ hữu hạn và $b \notin O$, tức là $G(y) \le G(b)$ với mọi $y > b$.

Đây là bổ đề mặt trời mọc: $G \le G(b)$ trên $(a, b)$. Giả sử $G(x) > G(b)$ với một $x \in (a, b)$ nào đó, và cho $z$ là một điểm tại đó $G$ lớn nhất trên $[x, b]$. Khi đó $z < b$ và $z \in O$, nên có $y > z$ với $G(y) > G(z) \ge G(x) > G(b)$. Khi đó $y > b$, điều này không thể xảy ra.

Vì $G \to \infty$ tại $-\infty$, $a$ hữu hạn. Khi đó $a \notin O$ cho $G(b) \le G(a)$, và tính liên tục cho $G(a) \le G(b)$. Vậy $G(a) = G(b)$, tức là $\int_a^b |f| = \alpha (b - a)$. Cộng trên các phần rời nhau $(a_k, b_k)$ của $O$,
$$ m\{ M^+ f > \alpha \} = \sum_k (b_k - a_k) = \frac{1}{\alpha} \sum_k \int_{a_k}^{b_k} |f| \le \frac{1}{\alpha} \lVert f \rVert_1 . $$
:::

::: solution exr:ldiff-vitali1908
Cho $U$ là một khoảng mở bị chặn chứa $E$. Các khoảng của $\mathcal{V}$ nằm trong $U$ vẫn lập thành một phủ Vitali của $E$, nên ta chỉ dùng các khoảng này. Chọn $I_1$. Nếu $I_1, \dots, I_k$ đã được chọn và không phủ $E$, cho $s_k$ là cận trên đúng của độ dài các khoảng của $\mathcal{V}$ không giao khoảng nào trong chúng. Một điểm của $E$ ở ngoài tập đóng $I_1 \cup \dots \cup I_k$ nằm trong các khoảng như vậy, nên $0 < s_k \le m(U)$. Chọn $I_{k+1}$ trong số chúng có độ dài lớn hơn $\frac12 s_k$. Nếu phép chọn dừng lại, $E$ đã được phủ. Nếu không, các $I_k$ rời nhau và nằm trong $U$, nên $\sum_k m(I_k) \le m(U)$, và $m(I_k) \to 0$.

Cố định $j$, và cho $x \in E$ nằm ngoài $I_1 \cup \dots \cup I_j$. Có $I \in \mathcal{V}$ chứa $x$ và không giao khoảng nào trong $I_1, \dots, I_j$. Nếu $I$ không giao $I_k$ nào, thì $m(I) \le s_k < 2 m(I_{k+1})$ với mọi $k$, nên $m(I) = 0$, điều này không thể xảy ra. Cho $k > j$ là chỉ số đầu tiên với $I \cap I_k \ne \emptyset$. Khi đó $I$ không giao khoảng nào trong $I_1, \dots, I_{k-1}$, nên $m(I) \le s_{k-1} < 2 m(I_k)$. Một khoảng giao $I_k$ và dài chưa đến hai lần $I_k$ thì nằm trong $5 I_k$, khoảng có cùng tâm và dài gấp $5$ lần. Vậy
$$ m^*\Big( E \setminus \bigcup_k I_k \Big) \le \sum_{k > j} 5 \, m(I_k) , $$
và vế phải dần tới $0$ khi $j \to \infty$.
:::

::: solution exr:ldiff-compute
Dãy có $13$ số một, nên $\sum_j |a_j| = 13$, và không có hai số một nào kề nhau. Các số đếm được là:

| $\alpha$ | $\#\{ Ma > \alpha \}$ | $\frac{3}{\alpha} \sum_j \lvert a_j \rvert$ |
| --- | --- | --- |
| $0.05$ | $255$ | $780$ |
| $0.1$ | $119$ | $390$ |
| $0.25$ | $39$ | $156$ |
| $0.5$ | $13$ | $78$ |

Một số một đơn lẻ tại $j$ cho $Ma(i) \ge \frac{1}{2|i - j| + 1}$, với dấu bằng khi không có số một nào khác ở gần. Vậy với $\alpha = \frac12$ chỉ $13$ số một được đếm, và với $\alpha = \frac14$ mỗi số một thêm chính nó và $2$ điểm kề nó, $3 \cdot 13 = 39$. Với $\alpha = 0.1$ các khoảng cách $|i - j| \le 4$ cho $9 \cdot 13 = 117$ điểm. Đếm từ $0$, các số một tại $245$ và $253$ có chung điểm $249$. Các số một tại $879$ và $891$ thêm $3$ điểm nằm giữa các vùng của chúng, vì $\frac{2}{13} > 0.1$. Vậy số đếm là $119$.
:::

::: solution exr:ldiff-lean
Theo `MeasureTheory.setAverage_const`, trung bình `⨍ x in s, c` của một hằng số trên một tập có độ đo dương hữu hạn là chính hằng số đó. Chúng tôi đã kiểm tra điều này với Lean 4.36.0 và Mathlib.

```lean
import Mathlib.MeasureTheory.Integral.Average
import Mathlib.MeasureTheory.Covering.Differentiation
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open MeasureTheory

theorem average_const_ball (x : ℝ) {r : ℝ} (hr : 0 < r) (c : ℝ) :
    ⨍ _ in Metric.ball x r, c = c :=
  setAverage_const (Metric.measure_ball_pos volume x hr).ne' measure_ball_lt_top.ne c

#check @VitaliFamily.ae_tendsto_average
```

Lệnh `#check` in ra định lý cho một họ Vitali `v`, tên của Mathlib cho một cách chọn các tập quanh mỗi điểm co lại về điểm đó và có một tính chất phủ. Nếu `f` khả tích địa phương, thì với hầu hết mọi `x` các trung bình `⨍ y in a, f y ∂μ` dần tới `f x` dọc theo `v.filterAt x`.
:::
