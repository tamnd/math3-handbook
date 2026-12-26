---
title: "Bất đẳng thức Pinsker"
source: content/P5-information-theory/02-divergence-information/07-mutu-pinsker.md
source_hash: "d55290fe"
translator: agent
reviewed_by: ""
---

Một độ phân kỳ $0.03$ bit nghe có vẻ nhỏ. Nhưng con số đó nói gì về các biến cố mà ta có thể thấy? Xác suất của một biến cố dưới $p$ và dưới $q$ có thể khác nhau đến đâu?

P1 đo sự khác nhau này bằng [[total-variation-distance|khoảng cách biến phân toàn phần]] $d_{TV}(p, q)$, tức là giá trị lớn nhất của $\lvert p(A) - q(A) \rvert$ trên mọi tập $A \subseteq \mathcal{X}$. Theo @prop:markov-tv-formula, khoảng cách này bằng một nửa tổng của mọi số $\lvert p(x) - q(x) \rvert$, và tập $A = \{x : p(x) > q(x)\}$ đạt được giá trị lớn nhất đó.

::: theorem thm:mutu-pinsker (Bất đẳng thức Pinsker) {lean="none: chưa có trong Mathlib"}
Với mọi phân phối $p$ và $q$ trên $\mathcal{X}$,
$$ D(p \,\Vert\, q) \ge \frac2{\ln 2} \, d_{TV}(p, q)^2 . $$ {#eq:mutu-pinsker}
Nếu $\mathcal{X}$ có ít nhất hai chữ cái, thì hằng số $\frac2{\ln 2} = 2.885$ là hằng số lớn nhất để bất đẳng thức này đúng với mọi $p$ và $q$.
:::

::: proof
*Hai điểm là đủ.* Đặt $A = \{x : p(x) > q(x)\}$, $a = p(A)$ và $b = q(A)$. Khi đó $d_{TV}(p, q) = a - b$. Theo @thm:mutu-divergence-processing, $D(p \,\Vert\, q) \ge d(a \,\Vert\, b)$. Vậy ta cần
$$ d(a \,\Vert\, b) \ge \frac2{\ln 2} (a - b)^2 \quad \text{với mọi } a, b \in [0, 1] . $$ {#eq:mutu-pinsker-two}

*Hai đầu mút.* Nếu $b = 0$ hoặc $b = 1$, thì $d(a \,\Vert\, b) = \infty$ với $a \ne b$, và cả hai vế bằng $0$ với $a = b$.

*Trường hợp $0 < b < 1$.* Cố định $a$ và đặt $g(b) = d(a \,\Vert\, b) - \frac2{\ln 2} (a - b)^2$. Đạo hàm của $d(a \,\Vert\, b)$ theo $b$ là $\frac1{\ln 2} \big( {-\frac ab} + \frac{1 - a}{1 - b} \big) = \frac{b - a}{\ln 2 \cdot b(1 - b)}$. Vậy
$$ g'(b) = \frac{b - a}{\ln 2} \Big( \frac1{b(1 - b)} - 4 \Big) . $$ {#eq:mutu-pinsker-derivative}
Vì $b(1 - b) \le \frac14$, nên biểu thức trong ngoặc không âm. Vậy $g$ giảm với $b < a$ và tăng với $b > a$, theo @prop:derivative-sign-monotone. Nếu $0 < a < 1$, thì giá trị nhỏ nhất là $g(a) = 0$. Nếu $a = 0$, thì $g$ tăng trên $(0, 1)$. Trên khoảng này, $g(b) = -\log(1 - b) - \frac2{\ln 2} b^2$ tiến tới $0$ khi $b \to 0$, nên $g \ge 0$. Trường hợp $a = 1$ suy ra bằng cách đổi chỗ hai mặt của các đồng xu.

*Hằng số.* Lấy hai chữ cái của $\mathcal{X}$, và gán xác suất $0$ cho các chữ cái khác dưới cả hai phân phối. Với các đồng xu $a = \frac12 + \varepsilon$ và $b = \frac12$, khoảng cách biến phân toàn phần là $\varepsilon$. Hàm $a \mapsto d(a \,\Vert\, \frac12)$ có giá trị $0$ và đạo hàm $0$ tại $\frac12$, và đạo hàm cấp hai của hàm tại điểm này là $\frac4{\ln 2}$. Vậy $d(\frac12 + \varepsilon \,\Vert\, \frac12)/\varepsilon^2 \to \frac2{\ln 2}$ khi $\varepsilon \to 0$, theo @thm:taylor-lagrange. Không thể có hằng số lớn hơn.
:::

Tính bằng nat, bất đẳng thức là $D \ge 2 \, d_{TV}^2$. @fig:mutu-pinsker cho thấy trường hợp $b = \frac12$.

::: figure fig:mutu-pinsker {fig=p5-mutu-pinsker width=1.0 panels=2}
Bên trái: độ phân kỳ $d(a \,\Vert\, \frac12)$ và parabol $\frac2{\ln 2} (a - \frac12)^2$. Bên phải: thương của hai hàm này. Thương bằng $1$ trong giới hạn $a = \frac12$, và tăng đến $2 \ln 2 = 1.386$ ở cả hai đầu.
:::

::: example ex:mutu-pinsker-numbers (Gần dấu bằng, và xa dấu bằng)
Với các đồng xu $0.6$ và $0.5$, độ phân kỳ là $0.02905$, và cận là $2.885 \cdot 0.1^2 = 0.02885$. Cận này gần như chính xác. Với $0.9$ và $0.5$, các giá trị là $0.531$ và $0.462$. Theo chiều kia, $d(0.5 \,\Vert\, 0.9) = 0.737$, so với cùng cận $0.462$.
:::

## Cần bao nhiêu lần tung để phân biệt hai đồng xu?

Bất đẳng thức Pinsker và quy tắc dây chuyền cho một cận dưới đúng với mỗi kiểm định có thể có. Đây là một cách dùng phổ biến của độ phân kỳ: độ phân kỳ cộng dồn theo các mẫu, còn khoảng cách biến phân toàn phần thì không.

::: example ex:mutu-coins-count (Các đồng xu 0.5 và 0.6)
Ta tung một đồng xu $n$ lần. Đồng xu này ra mặt ngửa với xác suất $0.5$ (phân phối $p$) hoặc $0.6$ (phân phối $q$). Một kiểm định là một tập $A$ gồm các từ, và với một từ trong $A$ ta nói “$p$”. Hai sai số là $p^n(A^c)$ và $q^n(A)$. Tổng của chúng là
$$ p^n(A^c) + q^n(A) = 1 - \big( p^n(A) - q^n(A) \big) \ge 1 - d_{TV}(p^n, q^n) . $$ {#eq:mutu-error-sum}
Ta muốn tổng này không vượt quá $0.1$. Khi đó $d_{TV}(p^n, q^n) \ge 0.9$. Theo @thm:mutu-pinsker và @prop:mutu-divergence-chain,
$$ n \, D(q \,\Vert\, p) = D(q^n \,\Vert\, p^n) \ge \frac2{\ln 2} \cdot 0.9^2 = 2.337 . $$
Ở đây $D(q \,\Vert\, p) = 0.02905$, nên $n \ge 81$. Không kiểm định nào với $80$ lần tung là đủ tốt, dù kiểm định đó khôn khéo đến đâu.

Con số chính xác do chương trình tính: tổng tốt nhất của hai sai số lần đầu tiên giảm xuống $0.1$ tại $n = 267$. Cận có cấp độ lớn đúng, và nhỏ hơn giá trị thật khoảng ba lần.
:::

Cùng bước đó chặn sự phụ thuộc giữa hai biến. Nếu $I(X; Y) \le \varepsilon$, thì trên mỗi tập các cặp, phân phối đồng thời khác phân phối của hai biến độc lập không quá $\sqrt{\varepsilon \ln 2/2}$. Với $\varepsilon = 0.01$, số này là $0.059$.

## Không có bất đẳng thức theo chiều kia

Khoảng cách biến phân toàn phần nhỏ không làm cho độ phân kỳ nhỏ. Cho $p$ là đồng xu với xác suất $\varepsilon$, và cho $q$ là đồng xu với xác suất $0$. Khi đó $d_{TV}(p, q) = \varepsilon$, nhưng $D(p \,\Vert\, q) = \infty$.

Nếu $q$ không có giá trị nào bằng không, thì độ phân kỳ hữu hạn, nhưng vẫn có thể lớn. Với $\varepsilon \in (0, \frac12)$ và $q(1) = 2^{-1/\varepsilon^2}$,
$$ d(\varepsilon \,\Vert\, q(1)) \ge \varepsilon \log \frac1{q(1)} - h(\varepsilon) \ge \frac1\varepsilon - 1 , $$
trong khi khoảng cách biến phân toàn phần nhỏ hơn $\varepsilon$. Một cận theo chiều kia cần có một cận dưới cho $q$. @exr:mutu-chi-square chứng minh một cận như vậy: nếu $q(x) \ge q_0 > 0$ với mọi $x$, thì $D(p \,\Vert\, q) \le \frac2{q_0 \ln 2} d_{TV}(p, q)^2$.

::: check chk:mutu-pinsker
1. Hai phân phối có độ phân kỳ $D(p \,\Vert\, q) = 0.001$. Một biến cố có xác suất $0.3$ dưới $q$. Theo bất đẳng thức Pinsker, xác suất của biến cố này dưới $p$ có thể nhận những giá trị nào?
2. Với $a$ nào thì vế phải của @eq:mutu-pinsker-two với $b = \frac12$ bằng vế trái?
3. Vì sao cận dưới cho $n$ trong @ex:mutu-coins-count dùng $D(q \,\Vert\, p)$ mà không dùng $D(p \,\Vert\, q)$?
:::
