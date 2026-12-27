---
title: "Phương pháp Newton tắt dần và độ giảm Newton"
source: content/C4-optimization/08-newton-quasi-newton/02-qnwt-damped.md
source_hash: "7f5f15df"
translator: agent
reviewed_by: ""
---

Phương pháp Newton thuần trên hàm Rosenbrock đã làm $f$ tăng từ $4.73$ lên $1411.8$ trong một bước. Cách chữa là phép tìm kiếm theo đường của Chương 6: giữ hướng của bước Newton, và rút ngắn bước cho tới khi $f$ giảm đủ.

::: proposition prop:qnwt-descent (Bước Newton là một hướng giảm)
Nếu $\nabla^2 f(x)$ xác định dương và $\nabla f(x) \ne 0$ thì bước Newton $p = -\nabla^2 f(x)^{-1} \nabla f(x)$ là một hướng giảm của $f$ tại $x$ (@def:gdes-descent-direction).
:::

::: proof
Nghịch đảo của một ma trận xác định dương là xác định dương. Vậy $\nabla f(x)^{\mathsf T} p = - \nabla f(x)^{\mathsf T} \nabla^2 f(x)^{-1} \nabla f(x) < 0$.
:::

::: lean prop:qnwt-descent
:::

Đây là trường hợp $D = \nabla^2 f(x)^{-1}$ của nhận xét sau @def:gdes-descent-direction.

## Độ giảm Newton

Số $-\nabla f(x)^{\mathsf T} p$ trong chứng minh đo khoảng cách từ $x$ tới điểm cực tiểu, theo một cách không phụ thuộc vào hệ tọa độ.

::: definition def:qnwt-decrement (Độ giảm Newton)
Cho $\nabla^2 f(x)$ xác định dương. **Độ giảm Newton** của $f$ tại $x$ là
$$ \lambda(x) = \big( \nabla f(x)^{\mathsf T} \nabla^2 f(x)^{-1} \nabla f(x) \big)^{1/2} . $$ {#eq:qnwt-decrement}
:::

::: lean def:qnwt-decrement
:::

Với bước Newton $p$, ta có $\lambda(x)^2 = -\nabla f(x)^{\mathsf T} p = p^{\mathsf T} \nabla^2 f(x) p$. Vậy $\lambda(x)$ là độ dài của bước Newton trong chuẩn $(v^{\mathsf T} \nabla^2 f(x) v)^{1/2}$ cho bởi ma trận Hesse. Nó bất biến afin: với $g(y) = f(Ay + b)$, các công thức trong chứng minh của @prop:qnwt-affine-invariance cho $\lambda_g(y) = \lambda_f(Ay + b)$ (@exr:qnwt-affine-decrement).

::: proposition prop:qnwt-decrement-bound (Độ giảm đo khoảng cách giá trị) {lean="none: phần thứ hai cần các cận của ma trận Hesse cho hàm nhiều biến, mà Mathlib không có"}
Cho $\nabla^2 f(x)$ xác định dương.

1. Mô hình @eq:qnwt-model tại $x$ có giá trị nhỏ nhất $f(x) - \frac12 \lambda(x)^2$.
2. Nếu $\mu I \preceq \nabla^2 f(y) \preceq M I$ với mọi $y \in \mathbb{R}^n$, với $0 < \mu \le M$, và $f^* = \min f$, thì
$$ \frac{\mu}{2M} \lambda(x)^2 \le f(x) - f^* \le \frac{M}{2\mu} \lambda(x)^2 . $$
:::

::: proof
1. Điểm cực tiểu của mô hình là bước Newton $p$. Với $\nabla f(x)^{\mathsf T} p = -\lambda^2$ và $p^{\mathsf T} \nabla^2 f(x) p = \lambda^2$, mô hình có giá trị $f(x) - \lambda^2 + \frac12 \lambda^2$ tại đó.
2. Viết $g = \nabla f(x)$ và $H = \nabla^2 f(x)$. Các trị riêng của $H^{-1}$ nằm trong $[1/M, 1/\mu]$, nên $\lVert g \rVert^2 / M \le \lambda^2 \le \lVert g \rVert^2 / \mu$. Theo @prop:cvxf-hessian-bounds, $f$ lồi mạnh với môđun $\mu$ và L-trơn với hằng số $M$. Bất đẳng thức @eq:cvxf-pl cho $f(x) - f^* \le \lVert g \rVert^2 / (2\mu) \le M \lambda^2 / (2\mu)$. Bổ đề giảm (@thm:cvxf-descent-lemma) tại điểm $x - g/M$ cho $f^* \le f(x) - \lVert g \rVert^2 / (2M)$, nên $f(x) - f^* \ge \lVert g \rVert^2 / (2M) \ge \mu \lambda^2 / (2M)$.
:::

Phần 1 nói rằng $\frac12 \lambda(x)^2$ là mức giảm mà mô hình dự đoán. Với $f$ bậc hai, nó chính là khoảng cách giá trị $f(x) - f^*$. Vì vậy các phương pháp dừng khi $\frac12 \lambda(x)^2 \le \varepsilon$. Phần 2 biện minh cho phép thử này với sai khác một hệ số $M/\mu$, và lý thuyết các hàm tự tương hợp loại bỏ hệ số này (xem bên dưới).

## Phương pháp Newton tắt dần

Điều kiện Armijo @eq:gdes-armijo dọc theo bước Newton có dạng $f(x + tp) \le f(x) - \alpha t \lambda(x)^2$, vì $\nabla f(x)^{\mathsf T} p = -\lambda(x)^2$. Phép tìm kiếm quay lui thử $t = 1$ trước, nên phương pháp đi trọn bước Newton mỗi khi bước đó làm $f$ giảm đủ.

::: algorithm alg:qnwt-damped-newton (Phương pháp Newton tắt dần) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$, gradient và ma trận Hesse của nó, một điểm xuất phát $x_0$, các hằng số $\alpha \in (0, \frac12)$ và $\beta \in (0, 1)$, một dung sai $\varepsilon > 0$ và một số bước $n$.
1. đặt $x = x_0$
2. với $k = 0, 1, \dots, n - 1$:
3. | giải $\nabla^2 f(x) \, p = -\nabla f(x)$ bằng Cholesky, và đặt $\lambda^2 = -\nabla f(x)^{\mathsf T} p$
4. | nếu $\lambda^2 / 2 \le \varepsilon$: trả về $x$
5. | đặt $t = 1$
6. | trong khi $f(x + t p) > f(x) - \alpha t \lambda^2$:
7. | | đặt $t = \beta t$
8. | đặt $x = x + t p$
9. trả về $x$
:::

Hàm `Damped` trong `examples/C4/newton/` có thân vòng lặp

```go file=examples/C4/newton/newton.go region=damped-newton
d, lam2, _ := Direction(p.Hess(x), g) // solve the Newton system by Cholesky
tr.Dec = append(tr.Dec, math.Sqrt(lam2))
if lam2/2 <= eps { // the decrement bounds f(x) − f*: stop
    break
}
t := 1.0
for p.F(axpy(x, t, d)) > fx-alpha*t*lam2 { // backtracking on the Newton step
    t *= beta
    tr.Evals++
}
x = axpy(x, t, d)
```

Trên hàm Rosenbrock từ $(-1.2, 1)$ với $\alpha = 10^{-4}$ và $\beta = \frac12$, bước đầu tiên là bước trọn, và $f$ giảm từ $24.2$ xuống $4.732$. Bước thứ hai bị cắt còn $t = \frac18$. Tổng cộng, phương pháp đi $21$ bước và dùng $50$ giá trị của $f$ để đưa gradient xuống dưới $10^{-8}$ (`TestRosenbrock`). Ở đây và về sau, số giá trị đếm mọi lần gọi $f$ trong mã, kể cả các lần gọi lặp lại tại cùng một điểm. Hàm `Direction` cũng dịch chuyển một ma trận Hesse không xác định dương, như @sec:qnwt-modified giải thích.

## Hai pha

Lý thuyết hội tụ của Boyd và Vandenberghe [@boyd2004, Section 9.5.3] chia quá trình chạy thành hai pha. Khi gradient còn lớn, mỗi bước làm $f$ giảm ít nhất một lượng cố định. Khi gradient đã nhỏ, bước trọn được chấp nhận và sự hội tụ là bậc hai.

::: theorem thm:qnwt-damped (Hai pha của phương pháp Newton tắt dần) {lean="none: Mathlib không có kết quả hội tụ cho phương pháp Newton tắt dần"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$, và cho $0 < \mu \le M$ và $L > 0$ là các hằng số sao cho, với mọi $x, y \in \mathbb{R}^n$,
$$ \mu I \preceq \nabla^2 f(x) \preceq M I , \qquad \lVert \nabla^2 f(x) - \nabla^2 f(y) \rVert \le L \lVert x - y \rVert . $$
Chạy các bước của @alg:qnwt-damped-newton, không có phép thử dừng, với $\alpha \in (0, \frac12)$ và $\beta \in (0, 1)$, và đặt
$$ \eta = \min \big( 1, 3 (1 - 2\alpha) \big) \frac{\mu^2}{L} , \qquad \gamma = \alpha \beta \eta^2 \frac{\mu}{M^2} . $$

1. Nếu $\lVert \nabla f(x_k) \rVert \ge \eta$ thì $f(x_{k+1}) \le f(x_k) - \gamma$.
2. Nếu $\lVert \nabla f(x_k) \rVert < \eta$ thì phép tìm kiếm theo đường lấy $t = 1$, $\lVert \nabla f(x_{k+1}) \rVert < \eta$, và
$$ \frac{L}{2\mu^2} \lVert \nabla f(x_{k+1}) \rVert \le \Big( \frac{L}{2\mu^2} \lVert \nabla f(x_k) \rVert \Big)^2 . $$
Cho $f^* = \min f$, $\varepsilon_0 = 2\mu^3 / L^2$ và $0 < \varepsilon \le \varepsilon_0 / 2$. Khi đó $f(x_k) - f^* \le \varepsilon$ với mọi $k$ không nhỏ hơn
$$ \frac{f(x_0) - f^*}{\gamma} + \log_2 \log_2 \frac{\varepsilon_0}{\varepsilon} . $$ {#eq:qnwt-count}
:::

Kế hoạch chứng minh như sau, và @exr:qnwt-damped-proof yêu cầu các chi tiết. Viết $g = \nabla f(x_k)$, $p$ cho bước Newton và $\lambda = \lambda(x_k)$.

1. Theo cận $\nabla^2 f \preceq M I$ và $\lVert p \rVert^2 \le \lambda^2 / \mu$, ta được $f(x_k + tp) \le f(x_k) - t \lambda^2 + \frac{M}{2\mu} t^2 \lambda^2$. Vậy mọi $t \le \mu / M$ đều qua phép thử Armijo, và phép tìm kiếm quay lui dừng với $t \ge \beta \mu / M$. Mức giảm ít nhất là $\alpha \beta (\mu / M) \lambda^2 \ge \alpha \beta \mu \lVert g \rVert^2 / M^2 \ge \gamma$.
2. Cận Lipschitz của ma trận Hesse dọc theo tia cho $f(x_k + p) \le f(x_k) - \lambda^2 \big( \frac12 - \frac{L \lambda}{6 \mu^{3/2}} \big)$. Với $\lVert g \rVert < \eta$, biểu thức trong ngoặc ít nhất là $\alpha$, nên $t = 1$ qua phép thử. Khi đó $\nabla f(x_k + p) = \int_0^1 \big( \nabla^2 f(x_k + sp) - \nabla^2 f(x_k) \big) p \, ds$, với chuẩn không quá $\frac{L}{2} \lVert p \rVert^2 \le \frac{L}{2\mu^2} \lVert g \rVert^2$.
3. Vì $f$ giảm, phần 1 đúng cho nhiều nhất $(f(x_0) - f^*)/\gamma$ bước. Sau đó phần 2 đúng mãi mãi, số $\frac{L}{2\mu^2} \lVert g \rVert$ được bình phương ở mỗi bước, bắt đầu từ một giá trị không quá $\frac12$, và @eq:cvxf-pl biến điều này thành một cận cho $f(x_k) - f^*$.

Số hạng thứ hai của @eq:qnwt-count là nhỏ: với $\varepsilon = 10^{-20} \varepsilon_0$, nó khoảng $6.1$. Số hạng thứ nhất là một chỉ dẫn kém. Các hằng số $\mu$, $M$ và $L$ phụ thuộc vào hệ tọa độ, còn phương pháp thì không (@prop:qnwt-affine-invariance), và $\gamma$ thường rất nhỏ. Với các hàm tự tương hợp, tức là các hàm mà thu hẹp $\varphi$ lên mỗi đường thẳng thỏa mãn $\lvert \varphi''' \rvert \le 2 (\varphi'')^{3/2}$, hai pha như trên vẫn đúng với một $\gamma$ chỉ phụ thuộc vào $\alpha$ và $\beta$ [@boyd2004, Section 9.6], [@nesterov2018]. Chương 9 dùng lý thuyết này.

## Hai pha trong một lần chạy

Cho $f(x, y) = \log (e^{x + y} + e^{-x} + e^{-y})$, lồi ngặt với điểm cực tiểu $(0, 0)$ và $f^* = \log 3$. Ở xa gốc tọa độ, một hàm mũ chiếm ưu thế, và ma trận Hesse gần bằng $0$. Tại $(10, 2)$, bước Newton có độ dài $8.9 \cdot 10^8$. Với $\alpha = \frac14$ và $\beta = \frac12$, phép tìm kiếm quay lui cắt nó còn $t = 2^{-26}$, và điểm tiếp theo là $(-1.87, 7.93)$. Các bước là
$$ 2^{-26}, \; 2^{-15}, \; \tfrac18, \; 1, \; 1, \; 1, \; 1 , $$
và các độ giảm $\lambda(x_k)$ là $1.996 \cdot 10^4$, $367.2$, $2.952$, $0.6347$, $0.1782$, $0.008457$, $2.56 \cdot 10^{-5}$ và $2.32 \cdot 10^{-10}$ (`TestDampedPhases`). Từ $k = 3$ trở đi, $\lambda(x_{k+1}) \le \lambda(x_k)^2$. Hàm này không lồi mạnh trên toàn $\mathbb{R}^2$, nên định lý không áp dụng nguyên văn, nhưng @fig:qnwt-damped cho thấy hai pha. Phương pháp Newton thuần từ $(6, 6)$ nhảy tới khoảng $(-7.3 \cdot 10^6, -7.3 \cdot 10^6)$.

::: figure fig:qnwt-damped {fig=c4-qnwt-damped width=0.8}
Độ giảm Newton $\lambda(x_k)$ trên thang lôgarit cho phương pháp Newton tắt dần trên $\log (e^{x + y} + e^{-x} + e^{-y})$ với $\alpha = \frac14$ và $\beta = \frac12$, từ ba điểm xuất phát. Các điểm rỗng đánh dấu một bước bị cắt ($t < 1$) từ $x_k$. Đường chấm đánh dấu chỗ bắt đầu pha thuần của lần chạy từ $(10, 2)$. Từ $(6, 6)$ các bước là $2^{-20}$, $\frac14$, $1$, $1$, và từ $(-8, 4)$ chúng là $2^{-12}$, $\frac12$, $1$, $1$, $1$.
:::

::: check chk:qnwt-damped
Cho $f(x) = x - \log x$, với $f(x) = +\infty$ khi $x \le 0$. Tại $x_0 = 3$, tính bước Newton và $\lambda(x_0)$. Tìm bước $t$ mà phép tìm kiếm quay lui với $\alpha = \frac14$ và $\beta = \frac12$ chấp nhận. Tại điểm mới $x_1$, so sánh $\frac12 \lambda(x_1)^2$ với $f(x_1) - f^*$.
:::
