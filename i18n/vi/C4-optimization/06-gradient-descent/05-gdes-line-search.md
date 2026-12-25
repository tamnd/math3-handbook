---
title: "Tìm kiếm theo đường"
source: content/C4-optimization/06-gradient-descent/05-gdes-line-search.md
source_hash: "36f4db22"
translator: agent
reviewed_by: ""
---

Bước $1/L$ của @sec:gdes-convex cần hằng số $L$, mà ít khi biết được, và hằng số này mô tả chỗ tệ nhất. Một phép [[line-search|tìm kiếm theo đường]] chọn bước $t_k$ từ các giá trị của $f$ dọc theo tia $x_k - t \nabla f(x_k)$. Mục này xét tìm kiếm theo đường chính xác trên một hàm bậc hai và tìm kiếm quay lui với điều kiện Armijo, như trong @alg:gradient-descent của N2.

## Tìm kiếm theo đường chính xác

Cho $A$ đối xứng xác định dương và $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$. Tại một điểm $x$ có gradient $g = Ax - b \ne 0$, hàm dọc theo tia là một parabol theo $t$:
$$ f(x - t g) = f(x) - t \, g^{\mathsf T} g + \frac{t^2}{2} \, g^{\mathsf T} A g . $$
Cực tiểu của nó đạt tại
$$ t = \frac{g^{\mathsf T} g}{g^{\mathsf T} A g} . $$ {#eq:gdes-exact-step}
Đây là phương pháp hạ gradient với tìm kiếm theo đường chính xác. Hàm `Exact` của gói tính bước này:

```go file=examples/C4/gradient/gradient.go region=exact
t := gg / convex.Dot(g, mulVec(q.A, g)) // the minimum of the parabola t ↦ f(x − t g)
```

::: proposition prop:gdes-exact-line-search (Tốc độ của tìm kiếm theo đường chính xác) {lean="none: chứng minh cần bất đẳng thức Kantorovich, mà Mathlib không có"}
Cho $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ với $A$ đối xứng xác định dương, $\mu$ và $L$ là trị riêng nhỏ nhất và lớn nhất của $A$, và $\kappa = L/\mu$. Phương pháp hạ gradient với các bước @eq:gdes-exact-step thỏa
$$ f(x_{k+1}) - f^* \le \Big( \frac{\kappa - 1}{\kappa + 1} \Big)^2 \big( f(x_k) - f^* \big) . $$
:::

::: proof
Điểm cực tiểu là $x^* = A^{-1} b$. Theo @prop:itm-quadratic, $f(x) - f^* = \frac12 \lVert x - x^* \rVert_A^2$ và $\nabla f(x) = -r(x)$, với phần dư $r(x) = b - Ax$. Vậy bước $x_{k+1} = x_k + t_k r_k$ với $t_k = r_k^{\mathsf T} r_k / r_k^{\mathsf T} A r_k$ là bước của phương pháp đường dốc nhất trong C1 (@def:itm-steepest-descent). Theo @thm:itm-descent-rate, các sai số $e_k = x^* - x_k$ thỏa $\lVert e_{k+1} \rVert_A \le \frac{\kappa - 1}{\kappa + 1} \lVert e_k \rVert_A$. Bình phương lên và nhân với $\frac12$.
:::

Cận này không làm tốt hơn được: trên thung lũng @eq:gdes-valley từ $(\kappa, 1)$, mỗi bước nhân $f$ với hệ số của mệnh đề (@exr:gdes-exact-worst). Với $\kappa = 10$ mọi bước đều bằng $2/11$, $f$ giảm theo hệ số $\frac{81}{121}$ ở mỗi bước, và $28$ bước đưa nó xuống dưới $10^{-3}$ (`TestExactZigzag`). Đây là đường zigzag của @fig:gdes-opening.

Hệ số này là hệ số của bước cố định tốt nhất $2/(\mu + L)$ ở @prop:gdes-optimal-step, và từ $(10, 1)$ hai cách cho cùng các điểm lặp. Tìm kiếm theo đường chính xác không cần $\mu$ cũng không cần $L$, nhưng với một hàm không bậc hai thì cực tiểu dọc theo tia không có công thức, và một phép tìm kỹ cực tiểu đó tốn nhiều giá trị của $f$. Các phương pháp thực hành chấp nhận mọi bước làm $f$ giảm đủ nhiều.

## Điều kiện Armijo

::: definition def:gdes-armijo (Điều kiện Armijo)
Cho $d$ là một hướng giảm của $f$ tại $x$ (@def:gdes-descent-direction), và $c \in (0, 1)$. Một bước $t > 0$ thỏa **điều kiện Armijo** khi
$$ f(x + t d) \le f(x) + c \, t \, \langle \nabla f(x), d \rangle . $$ {#eq:gdes-armijo}
Với hướng $d = -g$ trong đó $g = \nabla f(x)$, điều kiện là $f(x - t g) \le f(x) - c \, t \lVert g \rVert^2$.
:::

::: lean def:gdes-armijo
:::

Điều kiện này còn được gọi là điều kiện giảm đủ. Với $\varphi(t) = f(x + t d)$, nó đòi đồ thị của $\varphi$ nằm dưới đường thẳng qua $(0, \varphi(0))$ có hệ số góc $c \varphi'(0)$, ít dốc hơn tiếp tuyến. Vì $\varphi(t) = \varphi(0) + t \varphi'(0) + o(t)$ và $\varphi'(0) < c \varphi'(0)$, điều kiện đúng với mọi $t > 0$ nhỏ. @fig:gdes-armijo cho thấy hình ảnh này.

Một phép **tìm kiếm theo đường** là một quy tắc chọn bước $t_k$ từ các giá trị của $f$, và đôi khi của $\nabla f$, dọc theo tia. Quy tắc đơn giản nhất thử một bước rồi làm nó ngắn lại cho đến khi điều kiện Armijo đúng.

::: algorithm alg:gdes-backtracking (Tìm kiếm quay lui) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, một điểm $x$ với $g = \nabla f(x) \ne 0$, một bước thử $t_0 > 0$, một hệ số $\beta \in (0, 1)$ và một hằng số $c \in (0, 1)$.
1. đặt $t = t_0$
2. trong khi $f(x - t g) > f(x) - c \, t \lVert g \rVert^2$:
3. | đặt $t = \beta t$
4. trả về $t$ và điểm mới $x - t g$
:::

Phương pháp hạ gradient với tìm kiếm quay lui chạy thuật toán này tại mỗi điểm lặp, từ cùng một $t_0$. Với $\beta = \frac12$ đây là @alg:gradient-descent của N2, nơi gợi ý $c = 10^{-4}$. Hàm `Backtracking` của gói làm theo thuật toán:

```go file=examples/C4/gradient/gradient.go region=backtracking
t := t0
for {
    for i := range x {
        y[i] = x[i] - t*g[i]
    }
    if p.F(y) <= fx-c*t*gg { // the Armijo condition
        break
    }
    t *= beta // the step was too long: shrink it
}
```

::: figure fig:gdes-armijo {fig=c4-gdes-armijo width=0.8}
Điều kiện Armijo trên thung lũng $\frac12 (x^2 + 10 y^2)$ tại $(10, 1)$, nơi $g = (10, 10)$. Đường cong là $\varphi(t) = f(x - t g) = 55 - 200 t + 550 t^2$. Đường liền mảnh là tiếp tuyến $55 - 200 t$, và đường nét đứt là đường Armijo $55 - 100 t$ với $c = \frac12$. Các bước được chấp nhận tạo thành khoảng $[0, \frac{2}{11}]$. Tìm kiếm quay lui từ $t_0 = 1$ với $\beta = \frac12$ loại $1$, $\frac12$ và $\frac14$, và chấp nhận $\frac18$.
:::

## Các bước không quá ngắn

Riêng điều kiện Armijo thì cho phép những bước rất nhỏ. Tìm kiếm quay lui ngăn điều đó, vì nó chỉ làm ngắn một bước sau một lần thất bại, và một lần thất bại cho thấy bước đó dài.

::: proposition prop:gdes-armijo-step-bound (Tìm kiếm quay lui tìm được một bước đủ dài)
Cho $f$ là L-trơn, $g = \nabla f(x) \ne 0$ và $c \in (0, 1)$.

1. Mọi bước $t$ với $0 < t \le 2(1 - c)/L$ thỏa điều kiện Armijo cho $d = -g$.
2. @alg:gdes-backtracking dừng sau hữu hạn lần rút ngắn, và bước $t$ mà nó trả về thỏa
$$ t \ge \min \Big( t_0 , \frac{2 \beta (1 - c)}{L} \Big) . $$
Với $c = \frac12$ cận này là $t \ge \min(t_0, \beta/L)$.
:::

::: proof
1. Theo @prop:gdes-one-step, $f(x - t g) \le f(x) - t (1 - Lt/2) \lVert g \rVert^2$. Nếu $t \le 2(1 - c)/L$ thì $Lt/2 \le 1 - c$, nên $1 - Lt/2 \ge c$, và điều kiện Armijo đúng.
2. Thuật toán thử các bước $t_0, \beta t_0, \beta^2 t_0, \dots$. Vì $\beta^j t_0 \to 0$, có một lần thử không quá $2(1 - c)/L$, và theo phần 1 vòng lặp dừng tại lần thử đó hoặc sớm hơn. Nếu nó chấp nhận $t_0$ thì cận đúng. Nếu không, nó chấp nhận $t = \beta^j t_0$ với $j \ge 1$, và lần thử $t/\beta$ trước đó đã thất bại. Theo phần 1, $t/\beta > 2(1 - c)/L$, nên $t > 2 \beta (1 - c)/L$.
:::

::: lean prop:gdes-armijo-step-bound
:::

Bước được chấp nhận có thể dài hơn $2/L$, vì độ cong dọc theo tia thực tế có thể nhỏ hơn $L$ nhiều. Trên thung lũng với $\kappa = 10$ từ $(10, 1)$, với $t_0 = 1$ và $\beta = c = \frac12$, các bước lặp lại mẫu $0.125, 0.5, 0.0625$, đều ít nhất là $\beta/L = 0.05$ (`TestBacktracking`). Giá trị xuống dưới $10^{-3}$ tại $k = 18$, so với $52$ bước cho bước cố định $1/L$.

::: theorem thm:gdes-backtracking (Các tốc độ với tìm kiếm quay lui) {lean="none: Mathlib không có tốc độ hội tụ cho các phương pháp gradient với tìm kiếm theo đường"}
Cho $f$ là L-trơn, và chạy phương pháp hạ gradient với @alg:gdes-backtracking tại mỗi điểm lặp, với $c = \frac12$, một bước thử $t_0$ và một hệ số $\beta$. Đặt $t_{\min} = \min(t_0, \beta/L)$ và $g_k = \nabla f(x_k)$.

1. Mọi bước thỏa $t_k \ge t_{\min}$ và $f(x_{k+1}) \le f(x_k) - \frac{t_{\min}}{2} \lVert g_k \rVert^2$.
2. Nếu $f$ bị chặn dưới bởi $f_{\inf}$ thì
$$ \min_{0 \le j < k} \lVert g_j \rVert^2 \le \frac{2 \big( f(x_0) - f_{\inf} \big)}{t_{\min} \, k} . $$
3. Nếu $f$ là $\mu$-lồi mạnh thì
$$ f(x_k) - f^* \le (1 - \mu t_{\min})^k \big( f(x_0) - f^* \big) . $$
4. Nếu $f$ lồi và có một điểm cực tiểu $x^*$ thì
$$ f(x_k) - f^* \le \frac{\lVert x_0 - x^* \rVert^2}{2 t_{\min} \, k} . $$
:::

::: proof
1. Cận của $t_k$ là phần 2 của @prop:gdes-armijo-step-bound với $c = \frac12$. Điều kiện Armijo cho $f(x_{k+1}) \le f(x_k) - \frac{t_k}{2} \lVert g_k \rVert^2$, và $t_k \ge t_{\min}$.
2. Cộng phần 1 với $j = 0, \dots, k - 1$. Tổng rút gọn được:
$$ \frac{t_{\min}}{2} \sum_{j = 0}^{k - 1} \lVert g_j \rVert^2 \le f(x_0) - f(x_k) \le f(x_0) - f_{\inf} . $$
Số hạng nhỏ nhất trong $k$ số hạng không vượt quá trung bình của chúng.
3. Theo @eq:cvxf-pl, $\lVert g_k \rVert^2 \ge 2 \mu \big( f(x_k) - f^* \big)$. Thay vào phần 1 và trừ $f^*$:
$$ f(x_{k+1}) - f^* \le (1 - \mu t_{\min}) \big( f(x_k) - f^* \big) . $$
Ở đây $0 < \mu t_{\min} \le \mu \beta / L < 1$, vì $\mu \le L$. Quy nạp theo $k$ cho khẳng định.
4. Chứng minh đi theo chứng minh của @thm:gdes-convex-rate, có chú ý đến các bước thay đổi. Đó là @exr:gdes-backtracking-proof.
:::

Khi $t_0 \ge \beta/L$, các cận là các cận của @thm:gdes-nonconvex-rate, @thm:gdes-strong-rate và @thm:gdes-convex-rate với $L$ thay bằng $L/\beta$. Với $\beta = \frac12$ thì mất nhiều nhất một hệ số $2$, và không cần biết hằng số nào. Số lần thử tại một bước không quá $1 + \log_{1/\beta} (t_0/t_{\min})$. Với $c$ tổng quát, các tốc độ chỉ thay đổi ở hằng số; @exr:gdes-armijo-rule đi theo phân tích của Armijo [@armijo1966].

Boyd và Vandenberghe thử tìm kiếm quay lui trên hàm
$$ f(x, y) = e^{x + 3y - 0.1} + e^{x - 3y - 0.1} + e^{-x - 0.1} , $$
với $f^* = 2 \sqrt2 \, e^{-0.1}$ [@boyd2004, Section 9.3]. Hàm này lồi mạnh và L-trơn trên mọi tập bị chặn, nên phân tích của phần 3 áp dụng được với các hằng số của một quả cầu chứa các điểm lặp và các điểm thử. Từ $(-1, 1)$ với $t_0 = 1$ và $\beta = c = \frac12$, khoảng cách giá trị $f(x_k) - f^*$ là $6.6$ tại $k = 0$, $7.9 \cdot 10^{-5}$ tại $k = 10$ và $9.7 \cdot 10^{-14}$ tại $k = 30$: một tốc độ tuyến tính với hệ số khoảng $0.36$, như phần 3 gợi ý.

## Các bước khác

Năm 1988, J. Barzilai và J. Borwein đề xuất một bước lấy từ hai điểm lặp cuối [@barzilai1988]. Với $s = x_k - x_{k-1}$ và $y = g_k - g_{k-1}$, bước là
$$ t_k = \frac{s^{\mathsf T} s}{s^{\mathsf T} y} . $$
Trên một hàm bậc hai, $1/t_k$ là một thương Rayleigh của $A$, độ cong dọc theo bước cuối. Bước này không làm $f$ giảm ở mỗi bước, và các tốc độ của chương này không áp dụng cho nó, nhưng trên nhiều bài toán nó nhanh hơn nhiều. Các phương pháp không quay lui thêm vào điều kiện Armijo một phép thử rằng hệ số góc $\varphi'(t)$ đã tăng đủ; hai phép thử đó là các điều kiện Wolfe [@nocedal2006].

::: check chk:gdes-line-search
Cho $f(x) = x^2$ trên $\mathbb{R}$, $x_0 = 1$, $t_0 = 1$ và $\beta = c = \frac12$. @alg:gdes-backtracking loại những bước thử nào, và chấp nhận bước nào? Tìm $x_1$, và so sánh bước đó với cận của @prop:gdes-armijo-step-bound.
:::
