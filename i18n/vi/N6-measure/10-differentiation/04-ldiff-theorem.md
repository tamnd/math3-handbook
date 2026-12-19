---
title: "Định lý vi phân Lebesgue"
source: content/N6-measure/10-differentiation/04-ldiff-theorem.md
source_hash: "0f270a9d"
translator: agent
reviewed_by: ""
---

Theo @eq:ldiff-average-error, các trung bình hội tụ tại $x$ khi trung bình của $|f(y) - f(x)|$ trên các hình cầu nhỏ dần tới $0$. Những điểm như vậy có một tên gọi.

::: definition def:ldiff-lebesgue-point (Điểm Lebesgue)
Cho $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Một điểm $x$ là một **điểm Lebesgue** của $f$ nếu
$$ \lim_{r \to 0} \frac{1}{m(B(x, r))} \int_{B(x, r)} |f(y) - f(x)| \, dy = 0 . $$ {#eq:ldiff-lebesgue-point}
:::

Mỗi điểm liên tục của $f$ là một điểm Lebesgue, theo @eq:ldiff-average-error, và tại một điểm Lebesgue thì $A_r f(x) \to f(x)$. Với $f = \mathbf{1}_{[0, 1]}$ trung bình của $|f(y) - f(0)|$ trên $B(0, r)$ là $\frac12$ khi $r \le 1$, nên $0$ không phải là một điểm Lebesgue.

::: theorem thm:ldiff-lebesgue-differentiation (Định lý vi phân Lebesgue)
Cho $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Khi đó hầu hết mọi điểm của $\mathbb{R}^n$ là điểm Lebesgue của $f$. Nói riêng
$$ \lim_{r \to 0} \frac{1}{m(B(x, r))} \int_{B(x, r)} f \, dm = f(x) \qquad \text{với hầu hết mọi } x . $$ {#eq:ldiff-differentiation}
:::

Đây là **định lý vi phân Lebesgue**. Ý tưởng của chứng minh nằm trong @fig:ldiff-proof. Viết $f = g + h$, với $g$ liên tục và $\lVert h \rVert_1$ nhỏ. Hàm $g$ không gây khó khăn gì. Hàm $h$ chỉ có thể lớn trên một tập có độ đo nhỏ, và bất đẳng thức cực đại nói điều tương tự về các trung bình của nó.

::: figure fig:ldiff-proof {fig=n6-ldiff-proof width=0.95}
Bên trái: một hàm bậc thang $f$ với tám bậc trên $[0, 1]$ (màu mực), và một hàm liên tục $g$ với $\lVert f - g \rVert_1 \approx 0.046$ (màu nhấn), tuyến tính trên các khoảng ngắn tại các bước nhảy. Bên phải: $|h| = |f - g|$ (màu mực) và $Mh$ (màu nhấn). Các điểm có $Mh > \alpha$ với $\alpha = 0.2$ lập thành các đoạn đậm, có tổng độ dài khoảng $0.08$, dưới cận $3 \lVert h \rVert_1 / \alpha = 0.69$. Ở ngoài các đoạn đó, các trung bình của $f$ vẫn gần các trung bình của $g$.
:::

::: proof
Với $x \in \mathbb{R}^n$ cho
$$ \Omega f(x) = \limsup_{r \to 0} \frac{1}{m(B(x, r))} \int_{B(x, r)} |f(y) - f(x)| \, dy , $$
nên $x$ là một điểm Lebesgue khi $\Omega f(x) = 0$. Với $|x| < R$ và $r < 1$, hình cầu $B(x, r)$ nằm trong $B(0, R + 1)$, nên $\Omega f = \Omega (f \mathbf{1}_{B(0, R+1)})$ trên $B(0, R)$. Một hợp đếm được các tập có độ đo không có độ đo không, nên chỉ cần chứng minh định lý cho mỗi $f \mathbf{1}_{B(0, R+1)}$ với $R = 1, 2, \dots$, hàm này thuộc $L^1(\mathbb{R}^n)$. Vậy ta có thể giả sử $f \in L^1(\mathbb{R}^n)$.

Cho $\varepsilon > 0$. Theo @thm:lsp-dense có một hàm liên tục $g$ có giá compact và $\lVert f - g \rVert_1 < \varepsilon$. Đặt $h = f - g$. Theo @eq:ldiff-average-error, $\Omega g = 0$ ở mọi nơi. Vì $|f(y) - f(x)| \le |g(y) - g(x)| + |h(y)| + |h(x)|$,
$$ \Omega f(x) \le \Omega g(x) + Mh(x) + |h(x)| = Mh(x) + |h(x)| . $$
Cho $\alpha > 0$. Nếu $\Omega f(x) > 2\alpha$, thì $Mh(x) > \alpha$ hoặc $|h(x)| > \alpha$. Theo @thm:ldiff-maximal-inequality và @prop:lint-markov, tập $\{ \Omega f > 2\alpha \}$ nằm trong một tập đo được có độ đo nhiều nhất là
$$ \frac{3^n}{\alpha} \lVert h \rVert_1 + \frac{1}{\alpha} \lVert h \rVert_1 < \frac{(3^n + 1) \varepsilon}{\alpha} . $$
Điều này đúng với mỗi $\varepsilon > 0$, nên $\{ \Omega f > 2\alpha \}$ là một tập có độ đo không, và nó đo được Lebesgue. Hợp của các tập này với $\alpha = 1, \frac12, \frac13, \dots$ là tập có độ đo không $\{ \Omega f > 0 \}$. Giới hạn @eq:ldiff-differentiation đúng tại mỗi điểm Lebesgue, theo @eq:ldiff-average-error.
:::

Các trung bình không thay đổi khi $f$ thay đổi trên một tập có độ đo không, nhưng giá trị $f(x)$ trong @eq:ldiff-lebesgue-point thì có. Định lý cũng cho $|f| \le Mf$ hầu khắp nơi. Trên $\mathbb{R}$ nó là phát biểu của @rem:riem-milestone.

Với một hàm chỉ, định lý nói một điều về các tập.

::: definition def:ldiff-density-point (Điểm mật độ)
Cho $E \subseteq \mathbb{R}^n$ đo được. Một điểm $x$ là một **điểm mật độ** của $E$ nếu
$$ \lim_{r \to 0} \frac{m(E \cap B(x, r))}{m(B(x, r))} = 1 . $$
:::

::: theorem thm:ldiff-density (Định lý mật độ Lebesgue)
Cho $E \subseteq \mathbb{R}^n$ đo được. Khi đó hầu hết mọi điểm của $E$ là điểm mật độ của $E$, và tại hầu hết mọi điểm $x \notin E$ tỉ số $m(E \cap B(x, r)) / m(B(x, r))$ dần tới $0$.
:::

::: proof
Hàm $\mathbf{1}_E$ khả tích địa phương, và $A_r \mathbf{1}_E(x)$ là tỉ số đó. Áp dụng @thm:ldiff-lebesgue-differentiation.
:::

Vậy một tập đo được không thể trải đều ra được. Không có tập đo được $E \subseteq \mathbb{R}$ nào có $m(E \cap I) = \frac12 m(I)$ với mọi khoảng $I$ (@exr:ldiff-half-density). Tập Cantor béo của @ex:omeas-fat-cantor-intervals không chứa khoảng nào, nhưng hầu hết mọi điểm của nó là điểm mật độ. Tại một điểm biên tỉ số có thể dần tới một số giữa $0$ và $1$, như @fig:ldiff-density cho thấy.

::: figure fig:ldiff-density {fig=n6-ldiff-density width=0.95}
Bên trái: một tam giác đều $E$, với các hình tròn bán kính $r = 0.15$ quanh một điểm trong, một điểm trên một cạnh, một đỉnh và một điểm ngoài. Bên phải: tỉ số $m(E \cap B(x, r)) / m(B(x, r))$ theo $r$ cho bốn điểm này, mỗi đường có màu của điểm tương ứng. Khi $r \to 0$ nó dần tới $1$, $\frac12$, $\frac16$ và $0$. Đỉnh có góc $\frac{\pi}{3}$, một phần sáu của góc toàn phần.
:::

::: check chk:ldiff-theorem
1. Tìm các điểm Lebesgue của $f = \mathbf{1}_{[0, 1]}$ trên $\mathbb{R}$.
2. Cho $f = \mathbf{1}_{\mathbb{Q}}$. Điểm $0$ có phải là điểm Lebesgue của $f$ không? Của hàm $0$, bằng $f$ hầu khắp nơi, thì sao?
3. Chứng minh dùng tính liên tục của $g$ ở đâu, và dùng việc $\lVert h \rVert_1$ nhỏ ở đâu?
:::
