---
title: "Các phương pháp giảm"
source: content/C4-optimization/06-gradient-descent/01-gdes-descent.md
source_hash: "af292a84"
translator: agent
reviewed_by: ""
---

N2 đã giới thiệu [[gradient-descent|phương pháp hạ gradient]], bước $x_{k+1} = x_k - t_k \nabla f(x_k)$ của @eq:ext-descent-step với một bước $t_k$ tìm bằng cách chia đôi (@alg:gradient-descent). Các tốc độ hội tụ của chương này phụ thuộc vào hằng số $L$ của một hàm L-trơn (@def:cvxf-l-smooth) và môđun $\mu$ của một hàm lồi mạnh (@def:cvxf-strongly-convex).

Trong cả chương, $f \colon \mathbb{R}^n \to \mathbb{R}$ khả vi, $f^* = \inf f$, và $x^*$ là một điểm cực tiểu khi có điểm như vậy. Ta viết $g_k = \nabla f(x_k)$ cho gradient tại điểm lặp $x_k$.

## Hướng giảm và bước

::: definition def:gdes-descent-direction (Hướng giảm)
Một vectơ $d \in \mathbb{R}^n$ là một **hướng giảm** của $f$ tại điểm $x$ khi $\langle \nabla f(x), d \rangle < 0$.
:::

::: lean def:gdes-descent-direction
:::

Theo một hướng giảm, $f$ giảm với mọi bước đủ nhỏ: $\varphi(t) = f(x + t d)$ có $\varphi'(0) = \langle \nabla f(x), d \rangle < 0$. Trong các vectơ đơn vị $d$, bất đẳng thức Cauchy-Schwarz cho $\langle \nabla f(x), d \rangle \ge - \lVert \nabla f(x) \rVert$, với dấu bằng khi và chỉ khi $d = -\nabla f(x) / \lVert \nabla f(x) \rVert$. Vậy hướng ngược gradient là hướng giảm dốc nhất. Với một ma trận đối xứng xác định dương $D$ và $\nabla f(x) \ne 0$, vectơ $-D \nabla f(x)$ cũng là một hướng giảm; phương pháp Newton ở Chương 8 lấy $D$ là nghịch đảo của ma trận Hesse.

::: definition def:gdes-step-size (Cỡ bước)
Phương pháp hạ gradient từ một điểm $x_0$ là phép lặp
$$ x_{k+1} = x_k - t_k \nabla f(x_k) , \qquad k = 0, 1, 2, \dots $$ {#eq:gdes-iteration}
Số $t_k > 0$ là **cỡ bước** của bước $k$.
:::

::: lean def:gdes-step-size
:::

Trong học máy, cỡ bước được gọi là tốc độ học. Nó có thể cố định, $t_k = t$; chính xác, tức là cực tiểu hóa $t \mapsto f(x_k - t g_k)$ trên $t \ge 0$; hoặc được tìm bằng một phép tìm kiếm theo đường như phép quay lui của @alg:gradient-descent. @sec:gdes-line-search xét hai cách sau.

Một **phương pháp bậc nhất** là một phương pháp chỉ dùng các giá trị $f(x)$ và các gradient $\nabla f(x)$ tại những điểm nó đi qua. Phương pháp hạ gradient là một phương pháp như vậy. Chương 7 tìm tốc độ tốt nhất mà một phương pháp như thế có thể đạt.

## Một bước với cỡ bước cố định

Bổ đề giảm (@thm:cvxf-descent-lemma) tại $y = x - t \nabla f(x)$ cho ước lượng cơ bản của một bước.

::: proposition prop:gdes-one-step (Một bước với cỡ bước cố định)
Cho $f$ là L-trơn, cho $x \in \mathbb{R}^n$, và cho $g = \nabla f(x)$. Khi đó với mỗi $t > 0$
$$ f(x - t g) \le f(x) - t \Big( 1 - \frac{L t}{2} \Big) \lVert g \rVert^2 . $$ {#eq:gdes-one-step}
Nói riêng, $f(x - t g) < f(x)$ khi $0 < t < 2/L$ và $g \ne 0$.
:::

::: proof
Theo @eq:cvxf-descent với $y - x = -t g$,
$$ f(x - t g) \le f(x) + \langle g, -t g \rangle + \frac{L}{2} \lVert t g \rVert^2 = f(x) - t \lVert g \rVert^2 + \frac{L t^2}{2} \lVert g \rVert^2 , $$
đó là @eq:gdes-one-step. Với $0 < t < 2/L$ thừa số $t(1 - Lt/2)$ dương.
:::

::: lean prop:gdes-one-step
:::

Thừa số $t(1 - Lt/2)$ lớn nhất tại $t = 1/L$, nơi nó bằng $1/(2L)$. Đây là mức giảm đủ @eq:cvxf-sufficient-decrease, $f(x_{k+1}) \le f(x_k) - \frac{1}{2L} \lVert g_k \rVert^2$. Trong @fig:gdes-descent-lemma, bước $1/L$ đi tới điểm thấp nhất của parabol @eq:cvxf-descent, parabol này nằm trên đồ thị của $f$. @exr:gdes-lean-step kiểm tra phần đại số bằng Lean.

::: figure fig:gdes-descent-lemma {fig=c4-gdes-descent-lemma width=0.8}
Một bước của phương pháp hạ gradient với $t = 1/L$ trên $f(x) = \log(1 + e^x) + \frac{1}{10} x^2$, với $L = 0.45$. Parabol $u$ là cận trên @eq:cvxf-descent tại $x_k = 3$. Điểm cực tiểu của nó là $x_{k+1} = x_k - f'(x_k)/L \approx -0.450$, nơi $u$ có giá trị $f(x_k) - f'(x_k)^2/(2L) \approx 1.270$. Giá trị $f(x_{k+1}) \approx 0.514$ còn thấp hơn nữa.
:::

## Thuật toán với bước cố định

::: algorithm alg:gdes-fixed (Phương pháp hạ gradient với bước cố định) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, một điểm xuất phát $x_0$, một bước $t > 0$ và một số bước $n$.
1. đặt $x = x_0$ và $g = \nabla f(x)$; ghi lại $f(x)$ và $\lVert g \rVert$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $x = x - t g$ và $g = \nabla f(x)$
4. | ghi lại $f(x)$ và $\lVert g \rVert$
5. trả về $x$ và bản ghi
:::

Hàm `Fixed` trong `examples/C4/gradient/` làm theo thuật toán. Thân vòng lặp của nó là

```go file=examples/C4/gradient/gradient.go region=fixed
for i := range x {
    x[i] -= t * g[i] // x_{k+1} = x_k − t ∇f(x_k)
}
g = p.Grad(x)
```

Trong thực hành, vòng lặp dừng khi $\lVert g \rVert$ nhỏ (@sec:gdes-practice).

## Phương pháp trên một thung lũng

Thung lũng @eq:gdes-valley, $f(x, y) = \frac12 (x^2 + \kappa y^2)$ với $\kappa \ge 1$, có $\mu = 1$, $L = \kappa$ và $f^* = 0$ (@prop:cvxf-hessian-bounds). Một bước cỡ $t$ biến
$$ (x, y) \mapsto \big( (1 - t) x, \, (1 - \kappa t) y \big) . $$ {#eq:gdes-valley-step}
Hướng dốc cần $\lvert 1 - \kappa t \rvert \le 1$, tức là $t \le 2/L$. Khi đó thừa số theo hướng thoải $1 - t$ ít nhất là $1 - 2/\kappa$, gần 1 khi $\kappa$ lớn.

@fig:gdes-step-sizes vẽ bốn bước cố định với $\kappa = 10$ từ $(10, 1)$. Với $t = 1/L = 0.1$, bước đầu tiên xóa $y$, rồi $x_k = 10 \cdot 0.9^k$, nên
$$ f(x_k, y_k) = 50 \cdot 0.81^k \qquad (k \ge 1) . $$
Giá trị này lần đầu xuống dưới $10^{-3}$ tại $k = 52$. Với $\kappa = 100$ từ $(1, 1)$ và $t = 1/100$, $f = \frac12 \cdot 0.99^{2k}$ lần đầu xuống dưới $10^{-6}$ tại $k = 653$. Các phép thử `TestFixedKappa10` và `TestFixedKappa100` kiểm tra cả hai số bước.

::: figure fig:gdes-step-sizes {fig=c4-gdes-step-sizes width=1.0}
Phương pháp hạ gradient trên $f(x, y) = \frac12 (x^2 + 10 y^2)$ từ $(10, 1)$ với bốn bước cố định; ở đây $L = 10$. Mỗi ô vẽ $x_0, \dots, x_{12}$ và các tập mức $f = 55$, $20$, $5$ và $1$. (a) $t = 0.5/L$: các thừa số là $0.95$ và $0.5$. (b) $t = 1/L$: $y$ mất đi sau một bước. (c) $t = 2/L$: $y$ nhảy giữa $1$ và $-1$, và $f(x_k)$ dần tới $5$. (d) $t = 2.1/L$: thừa số $-1.1$ làm $y$ tăng, và phương pháp phân kỳ. Sau 200 bước, $f$ nhỏ hơn $10^{-3}$ ở (a), nhỏ hơn $10^{-8}$ ở (b), bằng $5$ trong dấu phẩy động ở (c) và lớn hơn $10^3$ ở (d) (`TestStepSizes`).
:::

Bước $2/L$ đưa $x$ đi nhanh hơn bước $1/L$, nhưng không bao giờ xóa được $y$. Bước cố định tốt nhất cân bằng hai thừa số; @sec:gdes-strong tìm ra nó, $2/(\mu + L) = 2/11$. Với các bước chính xác, đường đi có dạng zigzag (@fig:gdes-opening).

## Tốc độ hội tụ là gì

Một tốc độ hội tụ chặn một sai số sau $k$ bước, như một hàm của $k$, cho cả một lớp hàm. Ba loại sai số là khoảng cách giá trị $f(x_k) - f^*$, khoảng cách $\lVert x_k - x^* \rVert$ và chuẩn $\lVert \nabla f(x_k) \rVert$. Trên thung lũng với $t = 1/L$, khoảng cách giá trị là $f(x_k) - f^* = c q^k$ với $q = (1 - 1/\kappa)^2$, nên
$$ \log_{10} \big( f(x_k) - f^* \big) = \log_{10} c + k \log_{10} q . $$
Theo $k$, đây là một đường thẳng có hệ số góc $\log_{10} q < 0$: mỗi bước thu thêm cùng một số chữ số. Đây là [[order-of-convergence|hội tụ tuyến tính]] theo nghĩa của N1, được chứng minh cho hàm lồi mạnh ở @sec:gdes-strong. Với hàm lồi, khoảng cách giá trị có thể giảm như $1/k$, một đường thẳng theo $\log k$ (@sec:gdes-convex).

::: check chk:gdes-descent
Cho $f(x, y) = x^2 + 2y^2$. Vectơ $d = (1, -1)$ có phải là một hướng giảm tại điểm $(1, 1)$ không? Hằng số $L$ của $f$ là bao nhiêu? Với những bước cố định $t$ nào thì @prop:gdes-one-step bảo đảm rằng $f$ giảm tại $(1, 1)$, và $t$ nào cho bảo đảm tốt nhất?
:::
