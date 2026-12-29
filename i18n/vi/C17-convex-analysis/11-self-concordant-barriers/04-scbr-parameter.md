---
title: "Tham số của một hàm chắn"
source: content/C17-convex-analysis/11-self-concordant-barriers/04-scbr-parameter.md
source_hash: "9ece3064"
translator: agent
reviewed_by: ""
---

Với $-\log x$ ta đã thấy $\phi'(x)^2 = \phi''(x)$: trong thước đo của chính nó, độ dốc có độ lớn $1$. Với $\phi(x) = -\log x + x^2$ trên $(0, \infty)$, độ dốc $2x - 1/x$ tăng như $2x$, nhưng $\sqrt{\phi''} = \sqrt{2 + 1/x^2}$ vẫn gần $\sqrt2$. Ở xa vách, hàm này dốc trong thước đo của chính nó. Vì sao điều đó quan trọng, và ta đo nó thế nào?

::: definition def:scbr-barrier (Hàm chắn tự tương hợp) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\nu \ge 0$. Một **hàm chắn tự tương hợp** với tham số $\nu$, hay một $\nu$-hàm chắn, trên $Q$ là một hàm tự tương hợp đóng $\phi$ trên $Q$ thỏa mãn
$$ \langle \phi'(x), h \rangle^2 \le \nu \lVert h \rVert_x^2 \qquad \text{với mọi } x \in Q , \ h \in \mathbb{R}^n . $$ {#eq:scbr-barrier}
Số $\nu$ nhỏ nhất như vậy là **tham số của hàm chắn** $\phi$.
:::

Dọc theo một đường thẳng, @eq:scbr-barrier có dạng $\psi'^2 \le \nu \psi''$. Nếu $\phi$ không suy biến, nó nói rằng $\lambda(x)^2 \le \nu$ với mọi $x$. Hàm $-\log x$ là một $1$-hàm chắn trên $(0, \infty)$. Hàm $-\log x + x^2$ không phải là hàm chắn, vì $\psi'^2/\psi''$ không bị chặn. Trong Chương 12, tham số quyết định một bước Newton có thể đi xa đến đâu dọc theo [[central-path|đường trung tâm]], nên $\nu$ nhỏ nghĩa là ít bước.

::: proposition prop:scbr-barrier-rules (Các quy tắc cho hàm chắn) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
1. Nếu $\phi_i$ là một $\nu_i$-hàm chắn trên $Q_i$ với $i = 1, 2$, và $Q_1 \cap Q_2 \ne \emptyset$, thì $\phi_1 + \phi_2$ là một $(\nu_1 + \nu_2)$-hàm chắn trên $Q_1 \cap Q_2$.
2. Nếu $\phi$ là một $\nu$-hàm chắn trên $Q \subseteq \mathbb{R}^n$, và $A(u) = B u + d$ là một ánh xạ afin từ $\mathbb{R}^m$ vào $\mathbb{R}^n$ với $A(\mathbb{R}^m) \cap Q \ne \emptyset$, thì $\phi \circ A$ là một $\nu$-hàm chắn trên $A^{-1}(Q)$.
3. Nếu $\phi_i$ là một $\nu_i$-hàm chắn trên $Q_i \subseteq \mathbb{R}^{n_i}$ thì $\phi_1(u) + \phi_2(v)$ là một $(\nu_1 + \nu_2)$-hàm chắn trên $Q_1 \times Q_2$.
4. Nếu $\phi$ là một $\nu$-hàm chắn và $a \ge 1$ thì $a \phi$ là một $a\nu$-hàm chắn.
:::

::: proof
Phần 1. Tổng là tự tương hợp theo @prop:ipm-self-concordant-calculus. Giả sử $x_k \to \bar x \in \partial (Q_1 \cap Q_2)$. Khi đó $\bar x$ nằm trong cả hai bao đóng nhưng không đồng thời nằm trong hai tập mở, chẳng hạn $\bar x \in \partial Q_1$. Vậy $\phi_1(x_k) \to \infty$. Một hàm lồi bị chặn dưới trên các tập bị chặn, vì $\phi_2(y) \ge \phi_2(x_0) + \langle \phi_2'(x_0), y - x_0 \rangle$. Vậy $\phi_1 + \phi_2 \to \infty$, và tổng là đóng. Với $a_i = \lVert h \rVert_{x, i}$ là chuẩn địa phương của $\phi_i$, bất đẳng thức Cauchy-Schwarz cho
$$ \lvert \langle \phi_1'(x) + \phi_2'(x), h \rangle \rvert \le \sqrt{\nu_1} \, a_1 + \sqrt{\nu_2} \, a_2 \le \sqrt{\nu_1 + \nu_2} \, \sqrt{a_1^2 + a_2^2} , $$
và $a_1^2 + a_2^2$ là bình phương của chuẩn địa phương của tổng.

Phần 2. Tính tự tương hợp là phần 3 của @prop:ipm-self-concordant-calculus. Một đường thẳng trong $\mathbb{R}^m$ được ánh xạ thành một đường thẳng hoặc một điểm trong $\mathbb{R}^n$, nên @eq:scbr-barrier được giữ nguyên. Tập $A^{-1}(Q)$ mở, lồi và khác rỗng. Nếu $u_k \to \bar u \in \partial A^{-1}(Q)$ thì $A u_k \to A \bar u$, và điểm này nằm trong bao đóng của $Q$ nhưng không nằm trong $Q$. Vậy $\phi(A u_k) \to \infty$.

Phần 3 suy ra từ phần 1 và phần 2 với các phép chiếu $(u, v) \mapsto u$ và $(u, v) \mapsto v$. Phần 4: $a\phi$ tự tương hợp theo @prop:ipm-self-concordant-calculus, và $\langle a\phi', h \rangle^2 \le a^2 \nu \lVert h \rVert_x^2 = a\nu \cdot a \lVert h \rVert_x^2$.
:::

Vậy $-\sum_{i=1}^m \log (b_i - \langle a_i, x \rangle)$ là một $m$-hàm chắn trên $\{ x : \langle a_i, x \rangle < b_i \text{ với mọi } i \}$ khi tập này khác rỗng. Tham số đếm số hàng, không phải số chiều.

## Tham số kiểm soát điều gì

Nếu $\nu = 0$ thì @eq:scbr-barrier cho $\phi' = 0$, nên một $0$-hàm chắn là hằng. Một hàm hằng chỉ đóng khi $Q = \mathbb{R}^n$. Vậy $\nu > 0$ với mọi $\nu$-hàm chắn trên $Q \ne \mathbb{R}^n$.

::: proposition prop:scbr-semiboundedness (Tính nửa bị chặn) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\phi$ là một $\nu$-hàm chắn trên $Q$ với $\nu > 0$, và cho $x \in Q$. Khi đó $\langle \phi'(x), y - x \rangle < \nu$ với mọi $y \in Q$, và $\langle \phi'(x), y - x \rangle \le \nu$ với mọi $y$ thuộc bao đóng của $Q$.
:::

::: proof
Cho $y \in Q$ và $g(t) = \langle \phi'(x + t(y - x)), y - x \rangle$ với $t \in [0, 1]$. Khi đó $g'(t) = \lVert y - x \rVert_{x + t(y - x)}^2 \ge g(t)^2/\nu$ theo @eq:scbr-barrier. Nếu $g(0) \le 0$ thì ta chứng minh xong. Trong trường hợp còn lại, $g$ tăng và dương trên $[0, 1]$, và $(-1/g)' = g'/g^2 \ge 1/\nu$. Vậy $1/g(0) - 1/g(1) \ge 1/\nu$, và $1/g(0) > 1/\nu$. Với $y$ thuộc bao đóng, các điểm $x + s(y - x)$ với $s < 1$ nằm trong $Q$, vì $Q$ mở và lồi. Cho $s \to 1$.
:::

::: theorem thm:scbr-centre (Tâm giải tích) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\phi$ là một $\nu$-hàm chắn trên một tập bị chặn $Q$. Khi đó $\phi$ không suy biến, và nó có duy nhất một điểm cực tiểu $x_\phi$. Hơn nữa
$$ W(x_\phi) \subseteq Q \subseteq W(x_\phi, \nu + 2\sqrt\nu) . $$
:::

Điểm $x_\phi$ là **tâm giải tích** của $Q$ ứng với $\phi$. Nó phụ thuộc vào $\phi$, không chỉ vào $Q$ (@ex:scbr-two-squares).

::: proof
Nếu $\phi''(x) h = 0$ với $h \ne 0$ thì $\psi(0) = 0$ trong chứng minh của @thm:scbr-dikin, và bước 2 của chứng minh đó cho thấy cả đường thẳng $x + \mathbb{R} h$ nằm trong $Q$. Điều này không thể xảy ra khi $Q$ bị chặn. Cố định $x_0 \in Q$. Tập $\{ y : \phi(y) \le \phi(x_0) \}$ đóng trong $\mathbb{R}^n$, như trong chứng minh của @prop:scbr-minimum, và bị chặn, nên $\phi$ đạt giá trị nhỏ nhất trên tập này. Điểm cực tiểu là duy nhất do tính lồi ngặt, và $W(x_\phi) \subseteq Q$ theo @thm:scbr-dikin.

Với bao hàm thức ngoài, trước hết để ý rằng $\nu > 0$, vì $Q \ne \mathbb{R}^n$. Cho $y \in Q$, $h = y - x_\phi$ và $r = \lVert h \rVert_{x_\phi} > 0$. Với $t \in [0, 1]$, đặt $z = x_\phi + th$ và $g(t) = \langle \phi'(z), h \rangle$. Vì $\phi'(x_\phi) = 0$, phần 3 của @thm:scbr-dikin áp dụng cho cặp $x_\phi$, $z$ cho ta $t g(t) \ge t^2 r^2/(1 + tr)$. Tính nửa bị chặn tại $z$ theo hướng $y$ cho $(1 - t) g(t) < \nu$. Vậy
$$ (1 - t) \frac{t r^2}{1 + tr} < \nu \qquad \text{với } 0 \le t \le 1 . $$
Nếu $r \le \sqrt\nu$ thì khẳng định đúng. Trong trường hợp còn lại, đặt $t = \sqrt\nu / r < 1$. Bất đẳng thức trở thành $(r - \sqrt\nu) \sqrt\nu < \nu (1 + \sqrt\nu)$, tức là $r < \nu + 2\sqrt\nu$.
:::

Elip ngoài thường lớn hơn nhiều so với cần thiết. Với đa giác của cuốn sách, $\nu = 5$ và $\nu + 2\sqrt\nu \approx 9.47$ (@fig:scbr-centre), nhưng mỗi đỉnh có khoảng cách địa phương đến tâm không quá $3.15$, theo phép thử `TestVolumeCentre` của chương trình. Tuy vậy, với khối lập phương $(0, 1)^n$ và hàm chắn lôgarit, các đỉnh có khoảng cách địa phương $\sqrt{2n}$ đến tâm (@exr:scbr-symmetric), và tham số là $n$ (@exr:scbr-box). Vậy bán kính phải tăng theo $\nu$.

::: figure fig:scbr-centre {fig=c17-scbr-centre width=0.65}
Đa giác của @ex:scbr-volume-centre với tâm giải tích của nó, elip $W(x_\phi)$ ở bên trong, và elip $W(x_\phi, \nu + 2\sqrt\nu)$ với $\nu = 5$ ở bên ngoài. Đa giác thật nằm trong khoảng cách địa phương $3.15$ tính từ tâm.
:::

*Hàm Minkowski* của $Q$ tại $x \in Q$ là $\pi_x(y) = \inf \{ t > 0 : x + (y - x)/t \in Q \}$, tức là [[minkowski-functional|phiếm hàm Minkowski]] của $Q - x$ tại $y - x$. Với $y \in Q$, giá trị của nó nằm trong $[0, 1)$. Nó là tỉ lệ của quãng đường từ $x$ tới biên theo tia đi qua $y$ mà $y$ đã đi được. Cận tiếp theo nói rằng một hàm chắn tăng không nhanh hơn $\nu \log$ của nghịch đảo khoảng cách đến biên.

::: proposition prop:scbr-minkowski (Sự tăng gần biên) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\phi$ là một $\nu$-hàm chắn trên $Q$ và $x, y \in Q$. Khi đó $\phi(y) \le \phi(x) + \nu \log \frac{1}{1 - \pi_x(y)}$.
:::

::: proof
Nếu $\nu = 0$ thì $\phi$ là hằng, và khẳng định đúng. Giả sử $\nu > 0$ và đặt $\pi = \pi_x(y)$. Nếu $x + (y - x)/t \in Q$ và $t' > t$ thì $x + (y - x)/t'$ nằm trên đoạn thẳng từ $x$ đến điểm đó, nên nó cũng thuộc $Q$. Đặt $y_s = x + s(y - x)$ và $f(s) = \phi(y_s)$ với $s \in [0, 1]$. Khi đó $f'(s) = \langle \phi'(y_s), y - x \rangle$. Nếu $\pi > 0$, điểm $p = x + (y - x)/\pi$ nằm trong bao đóng của $Q$. Tính nửa bị chặn tại $y_s$ theo hướng $p$, với $p - y_s = (1/\pi - s)(y - x)$, cho $f'(s) \le \nu \pi/(1 - s\pi)$. Lấy tích phân trên $[0, 1]$ ta được $f(1) - f(0) \le -\nu \log (1 - \pi)$. Nếu $\pi = 0$, cùng lập luận với $x + T(y - x)$ thay cho $p$ cho $f'(s) \le \nu/(T - s)$ với mọi $T > 1$, nên $f' \le 0$ và $f(1) \le f(0)$.
:::

::: example ex:scbr-halflog (Một hàm giống hàm chắn nhưng không tự tương hợp)
Cho $\phi(x) = \frac12 (-\log x - \log(1 - x))$ trên $(0, 1)$. Hàm này lồi, tiến tới $\infty$ tại cả hai đầu, và có điểm cực tiểu $\frac12$. Nhưng
$$ \phi'' = \frac12 \Big( \frac{1}{x^2} + \frac{1}{(1 - x)^2} \Big) , \qquad \phi''' = \frac{1}{(1 - x)^3} - \frac{1}{x^3} . $$
Khi $x \to 0$, tỉ số $\lvert \phi''' \rvert / \phi''^{3/2}$ tiến tới $x^{-3} / (2x^2)^{-3/2} = 2\sqrt2 > 2$. Vậy $\phi$ không tự tương hợp. Nguyên nhân là hệ số $\frac12 < 1$: phần 4 của @prop:scbr-barrier-rules cần $a \ge 1$. Chương trình xác nhận giá trị $2.83$ tại $x = 0.001$ (`TestHalfLog`), và giá trị $2.0000$ cho mọi hàm chắn của chương này trên $20\,000$ đường thẳng ngẫu nhiên (`TestRatios`).
:::

```go file=examples/C17/barriers/barriers.go region=ratios
third = math.Abs(j.D3) / math.Pow(j.D2, 1.5) // |φ'''| / (φ'')^{3/2}, at most 2
param = j.D1 * j.D1 / j.D2                   // (φ')² / φ'', at most ν
```

Chương trình tính $\psi$, $\psi'$, $\psi''$ và $\psi'''$ một cách chính xác bằng các jet. Một jet mang một giá trị và ba đạo hàm, và mỗi phép toán áp dụng quy tắc tích và quy tắc dây chuyền.

::: example ex:scbr-two-squares (Hai cách mô tả một hình vuông)
Hình vuông mở $(0, 1)^2$ có $4$-hàm chắn $-\log x_1 - \log(1 - x_1) - \log x_2 - \log(1 - x_2)$, với tâm $(\frac12, \frac12)$ theo tính đối xứng. Thêm hàng $x_1 + x_2 < 3$, hàng này đúng trên toàn bộ hình vuông. $5$-hàm chắn $\phi + (-\log(3 - x_1 - x_2))$ đối xứng qua phép đổi chỗ $x_1 \leftrightarrow x_2$, nên tâm của nó là $(s, s)$, với
$$ -\frac1s + \frac{1}{1 - s} + \frac{1}{3 - 2s} = 0 , \qquad \text{tức là} \quad 5s^2 - 9s + 3 = 0 . $$
Vậy $s = (9 - \sqrt{21})/10 \approx 0.4417$. Tập vẫn như cũ, nhưng tâm đã dời ra xa đường thẳng mới, về phía góc $(0, 0)$. Tâm giải tích là một tính chất của cách mô tả, không phải của tập.
:::

::: check chk:scbr-parameter
1. Theo @prop:scbr-barrier-rules, tham số của $-\log x_1 - \log x_2 - \log(1 - x_1 - x_2)$ trên tam giác là bao nhiêu?
2. Với $\phi = -\log x$ và $x = 1$, kiểm tra tính nửa bị chặn với $y = 5$. Điều gì xảy ra với $y$ thuộc bao đóng $[0, \infty)$?
3. Vì sao nghiệm $s = (9 + \sqrt{21})/10$ trong @ex:scbr-two-squares không cho tâm?
:::
