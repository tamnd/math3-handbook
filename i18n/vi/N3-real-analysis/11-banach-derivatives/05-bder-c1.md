---
title: Các ánh xạ khả vi liên tục
source: content/N3-real-analysis/11-banach-derivatives/05-bder-c1.md
source_hash: "5aa608bb"
translator: agent
reviewed_by: ""
---

Định lý hàm ngược cần nhiều hơn một đạo hàm tại một điểm. Nó cần đạo hàm gần điểm đó luôn gần với đạo hàm tại điểm đó. Điều kiện tự nhiên là đạo hàm phụ thuộc liên tục vào điểm.

## Lớp $C^1$

Cho $U \subseteq X$ mở, và cho $f \colon U \to Y$ khả vi. Khi đó đạo hàm là một ánh xạ $Df \colon U \to L(X, Y)$ vào một không gian định chuẩn, và ta có thể hỏi nó có liên tục hay không.

::: definition def:bder-c1 (Ánh xạ lớp $C^1$)
Một ánh xạ $f \colon U \to Y$ là một **ánh xạ lớp $C^1$** khi nó khả vi trên $U$ và ánh xạ $Df \colon U \to L(X, Y)$ liên tục đối với chuẩn toán tử. Ta cũng nói rằng $f$ khả vi liên tục, và viết $f \in C^1(U, Y)$.
:::

::: lean def:bder-c1
:::

Tính liên tục là đối với chuẩn toán tử: $\lVert Df(x) - Df(a) \rVert \to 0$ khi $x \to a$. Với $X = Y = \mathbb{R}$, định nghĩa cho các hàm có đạo hàm liên tục. Với $X = \mathbb{R}^n$ và $Y = \mathbb{R}^m$, chuẩn toán tử tương đương với giá trị lớn nhất của các phần tử của ma trận Jacobi, nên $f$ thuộc lớp $C^1$ đúng khi các đạo hàm riêng của nó liên tục. Các ánh xạ của những mục trước đều thuộc lớp $C^1$.

1. Một ánh xạ tuyến tính bị chặn $A$ có đạo hàm hằng $A$.
2. Một ánh xạ song tuyến tính bị chặn $b$ có đạo hàm @eq:bder-bilinear, và $\lVert Db(x, y) - Db(x', y') \rVert \le 2 C \lVert (x - x', y - y') \rVert$.
3. Với $g \in C^1(\mathbb{R})$, toán tử chồng chất của @prop:bder-superposition có $\lVert DN(f) - DN(f_1) \rVert \le \lVert g' \circ f - g' \circ f_1 \rVert_\infty$. Đại lượng này tiến tới $0$ khi $f_1 \to f$ nhờ tính liên tục đều của $g'$ trên các khoảng bị chặn.
4. Phép nghịch đảo $B \mapsto B^{-1}$ của @prop:bder-inverse-operators có đạo hàm $H \mapsto -B^{-1} H B^{-1}$ tại $B$. Đạo hàm này phụ thuộc liên tục vào $B$, vì $B \mapsto B^{-1}$ liên tục.

Khi bản thân $Df$ khả vi, đạo hàm $D^2 f(a)$ của nó nằm trong $L(X, L(X, Y))$, và các lớp $C^k$ được định nghĩa theo cùng cách. Chương này chỉ cần $C^1$.

## Đạo hàm Gâteaux phụ thuộc liên tục vào điểm

@sec:bder-gateaux đã cho thấy một đạo hàm Gâteaux tại một điểm không nhất thiết là một đạo hàm Fréchet. Nếu nó tồn tại trên một tập mở và liên tục ở đó thì nó là đạo hàm Fréchet.

::: proposition prop:bder-gateaux-c1 (Đạo hàm Gâteaux liên tục)
Cho $f \colon U \to Y$ có một đạo hàm Gâteaux $G(x) \in L(X, Y)$ tại mỗi $x \in U$, và cho $G \colon U \to L(X, Y)$ liên tục. Khi đó $f$ là một ánh xạ lớp $C^1$, và $Df = G$.
:::

::: proof
Cố định $a \in U$ và $\varepsilon > 0$. Chọn $\delta > 0$ với $B(a, \delta) \subseteq U$ và $\lVert G(x) - G(a) \rVert \le \varepsilon$ với $x \in B(a, \delta)$. Cho $\lVert h \rVert < \delta$, và đặt
$$ \varphi(t) = f(a + t h) - t \, G(a) h \qquad (0 \le t \le 1) . $$
Với mỗi $t$, định nghĩa của đạo hàm Gâteaux tại $a + t h$ theo hướng $h$ cho
$$ \varphi'(t) = \lim_{s \to 0} \frac{f(a + t h + s h) - f(a + t h)}{s} - G(a) h = \big( G(a + t h) - G(a) \big) h . $$
Vậy $\varphi$ khả vi trên $[0, 1]$, do đó liên tục, và $\lVert \varphi'(t) \rVert \le \varepsilon \lVert h \rVert$. Theo @lem:bder-mean-value-curve,
$$ \lVert f(a + h) - f(a) - G(a) h \rVert = \lVert \varphi(1) - \varphi(0) \rVert \le \varepsilon \lVert h \rVert . $$
Đây là @eq:bder-frechet với $A = G(a)$. Vậy $Df(a) = G(a)$, và $Df = G$ liên tục.
:::

Điều này cho một phép thử thực hành. Để chứng minh một ánh xạ thuộc lớp $C^1$, hãy tính các đạo hàm theo hướng, kiểm tra rằng chúng tạo thành một ánh xạ tuyến tính bị chặn, và kiểm tra rằng ánh xạ này phụ thuộc liên tục vào điểm. Không cần chặn phần dư. Với các ánh xạ trên $\mathbb{R}^n$, một phép thử yếu hơn là đủ: N2 chứng minh rằng các đạo hàm riêng liên tục cho một ánh xạ lớp $C^1$.

## Đạo hàm ngặt

Định lý hàm ngược dùng một hệ quả của $C^1$: ánh xạ tuyến tính $Df(a)$ xấp xỉ các hiệu $f(x) - f(x')$ với mọi cặp điểm gần $a$, không chỉ với các cặp có $x' = a$.

::: definition def:bder-strict (Đạo hàm ngặt)
Một ánh xạ $f \colon U \to Y$ có **đạo hàm ngặt** $A \in L(X, Y)$ tại $a \in U$ khi
$$ \lim_{\substack{x, x' \to a \\ x \ne x'}} \frac{\lVert f(x) - f(x') - A (x - x') \rVert}{\lVert x - x' \rVert} = 0 . $$ {#eq:bder-strict}
Khi đó ta nói rằng $f$ khả vi ngặt tại $a$.
:::

::: lean def:bder-strict
:::

Với $x' = a$, @eq:bder-strict chính là @eq:bder-frechet, nên một đạo hàm ngặt là một đạo hàm Fréchet. Chiều ngược lại không đúng. Hàm $f(x) = x^2 \sin(1/x)$ với $f(0) = 0$ có $f'(0) = 0$, vì $|f(x)| \le x^2$. Lấy $x_n = 1/(2\pi n)$ và $x_n' = 1/(2\pi n + \pi/2)$. Khi đó $f(x_n) = 0$ và $f(x_n') = x_n'^2$, và
$$ \frac{f(x_n) - f(x_n')}{x_n - x_n'} = -\frac{x_n'^2}{x_n - x_n'} = -\frac{2\pi n}{(2\pi n + \pi/2)(\pi/2)} \to -\frac{2}{\pi} . $$
Các hệ số góc của cát tuyến gần $0$ không tiến tới $f'(0) = 0$, nên $f$ không khả vi ngặt tại $0$. Một đạo hàm ngặt có ý nghĩa đối với tính đơn ánh. Hàm $x + 2 x^2 \sin(1/x)$ có đạo hàm $1$ tại $0$, nhưng nó không là đơn ánh trên bất kỳ khoảng nào quanh $0$ (@exr:bder-strict-needed).

::: proposition prop:bder-c1-strict (Ánh xạ lớp $C^1$ khả vi ngặt)
Cho $f \colon U \to Y$ là một ánh xạ lớp $C^1$, và cho $a \in U$. Khi đó $f$ khả vi ngặt tại $a$ với đạo hàm ngặt $Df(a)$. Hơn nữa, với mỗi $\varepsilon > 0$ có $\delta > 0$ với
$$ \lVert f(x) - f(x') \rVert \le (\lVert Df(a) \rVert + \varepsilon) \lVert x - x' \rVert \qquad \text{với } x, x' \in B(a, \delta) . $$
:::

::: proof
Cho $\varepsilon > 0$. Do tính liên tục của $Df$, có $\delta > 0$ với $B(a, \delta) \subseteq U$ và $\lVert Df(z) - Df(a) \rVert \le \varepsilon$ với $z \in B(a, \delta)$. Hình cầu là lồi, nên với $x, x' \in B(a, \delta)$, đoạn thẳng $[x', x]$ nằm trong nó. Dạng @eq:bder-mean-value của bất đẳng thức giá trị trung bình với $T = Df(a)$ cho
$$ \lVert f(x) - f(x') - Df(a)(x - x') \rVert \le \varepsilon \lVert x - x' \rVert . $$
Đây là @eq:bder-strict. Bất đẳng thức tam giác cho cận Lipschitz.
:::

::: lean prop:bder-c1-strict
:::

Ước lượng trong chứng minh là dạng mà định lý hàm ngược dùng giả thiết. Mathlib phát biểu định lý hàm ngược của nó cho các ánh xạ có đạo hàm ngặt, một giả thiết yếu hơn $C^1$.

::: check chk:bder-c1
1. Chứng minh rằng $f(x) = x |x|$ thuộc lớp $C^1$ trên $\mathbb{R}$, và tìm đạo hàm ngặt của nó tại $0$.
2. Đặt $F(f) = \int_0^1 f^2$ trên $C[0, 1]$. Chứng minh rằng $\lVert DF(f) - DF(g) \rVert = 2 \lVert f - g \rVert_1$.
3. Cho $f$ khả vi ngặt tại $a$ với $Df(a) = 0$. Chứng minh rằng với mỗi $\varepsilon > 0$, ánh xạ $f$ là Lipschitz với hằng số $\varepsilon$ trên một hình cầu quanh $a$.
:::
