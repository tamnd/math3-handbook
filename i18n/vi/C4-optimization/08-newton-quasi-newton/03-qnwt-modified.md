---
title: "Phương pháp Newton cải biên và vùng tin cậy"
source: content/C4-optimization/08-newton-quasi-newton/03-qnwt-modified.md
source_hash: "5147e368"
translator: agent
reviewed_by: ""
---

Ở xa một điểm cực tiểu của một hàm $f$ không lồi, ma trận Hesse có thể có trị riêng âm, và hệ Newton @eq:qnwt-newton-system có thể chỉ về phía một điểm yên ngựa hoặc một điểm cực đại. Một cách sửa là thay đổi ma trận. Cách kia là giới hạn độ dài của bước.

## Một ma trận Hesse không xác định

Cho $f(x, y) = \frac14 x^4 - \frac12 x^2 + \frac12 y^2$. Khi đó $\nabla f = (x^3 - x, y)$ và $\nabla^2 f = \operatorname{diag}(3x^2 - 1, 1)$. Các điểm cực tiểu là $(\pm 1, 0)$ với $f = -\frac14$, và $(0, 0)$ là một [[saddle-point|điểm yên ngựa]] với ma trận Hesse $\operatorname{diag}(-1, 1)$.

Tại $(0.3, 1)$, gradient là $(-0.273, 1)$ và ma trận Hesse là $\operatorname{diag}(-0.73, 1)$, một ma trận không xác định. Bước Newton $p = (-0.3740, -1)$ rơi vào $(-0.0740, 0)$, sát điểm yên ngựa: theo $x$, mô hình có độ cong âm, và bước đi tới điểm cực đại của nó. Với $0.73$ thay cho $-0.73$, bước là $(0.3740, -1)$, hướng về điểm cực tiểu $(1, 0)$ (@fig:qnwt-indefinite).

::: figure fig:qnwt-indefinite {fig=c4-qnwt-indefinite width=0.8}
Các đường mức của $f$ với $f = -0.2$, $-0.1$, $0$, $0.2$ và $0.6$; đường $f = 0$ là một hình số tám đi qua điểm yên ngựa (điểm rỗng). Từ $(0.3, 1)$, bước Newton đi tới $(-0.074, 0)$, và bước cải biên đi tới $(0.674, 0)$.
:::

Ở đây $p$ vẫn là một [[descent-direction|hướng giảm]]. Tại $(0.3, 0.1)$ thì không: ở đó $p = (-0.3740, -0.1)$ và $\nabla f^{\mathsf T} p = 0.102 - 0.01 > 0$, nên không phép tìm kiếm theo đường nào giúp được.

## Ba cách cải biên

Viết $H = \nabla^2 f(x_k)$ và $g = \nabla f(x_k)$. Mỗi cách cải biên thay $H$ bằng một ma trận [[positive-definite|xác định dương]] $\tilde H$ và lấy $p = -\tilde H^{-1} g$, một hướng giảm theo @prop:qnwt-descent. Phép tìm kiếm theo đường của @alg:qnwt-damped-newton áp dụng mà không cần thay đổi.

1. Dịch chuyển. Dùng $\tilde H = H + \tau I$ với $\tau > -\lambda_{\min}(H)$. Hàm `Direction` thử $\tau = 0$, $10^{-3}$, $10^{-2}, \dots$ cho tới khi phân tích Cholesky thành công:

```go file=examples/C4/newton/newton.go region=direction
L, ok := Cholesky(H)
for t := 1e-3; !ok; t *= 10 { // H is not positive definite: shift it
    tau = t
    L, ok = Cholesky(shift(H, tau))
}
```

Trên ví dụ này, $\tau = 1$ là lần thành công đầu tiên (`TestIndefinite`), với $\tilde H = \operatorname{diag}(0.27, 2)$ và $p = (1.011, -0.5)$. Mỗi lần thử tốn một [[cholesky-factorization|phân tích Cholesky]], khoảng $n^3/3$ phép toán. Một $\tau$ lớn cho gần như bước gradient ngắn $-g/\tau$.

2. Phân tích Cholesky cải biên. Phương pháp của Gill và Murray chạy @alg:cholesky một lần và tăng mỗi phần tử trụ quá nhỏ. Nó cho $L L^{\mathsf T} = H + E$ với một ma trận đường chéo $E \succeq 0$, và $E = 0$ khi $H$ xác định dương một cách an toàn [@nocedal2006, Section 3.4].

3. Trị riêng. Theo @thm:spectral-real, $H = Q \operatorname{diag}(\lambda_i) Q^{\mathsf T}$ với $Q$ trực giao. Đặt $\tilde H = Q \operatorname{diag}(\max(\lvert \lambda_i \rvert, \delta)) Q^{\mathsf T}$ với một $\delta > 0$ nhỏ. Dọc theo một vectơ riêng của một trị riêng âm, bước lúc này đi xuống dốc. Trên ví dụ này, mọi $\delta \le 0.73$ đều cho $\operatorname{diag}(0.73, 1)$.

Gần một điểm cực tiểu có ma trận Hesse xác định dương, cả ba cách cải biên đều giữ nguyên $H$, nên @thm:qnwt-local-quadratic vẫn áp dụng được.

## Vùng tin cậy

Một phép tìm kiếm theo đường chọn một hướng rồi chọn một độ dài. Một phương pháp vùng tin cậy chặn độ dài trước, rồi cực tiểu hóa mô hình bên trong cận đó.

::: definition def:qnwt-trust-region (Phương pháp vùng tin cậy)
Cho $f$ khả vi liên tục hai lần, cho $B_k$ đối xứng, chẳng hạn $\nabla^2 f(x_k)$, và cho $m_k(p) = f(x_k) + \nabla f(x_k)^{\mathsf T} p + \frac12 p^{\mathsf T} B_k p$. Cố định $\eta \in [0, \frac14)$ và $\Delta_{\max} > 0$. Với $\Delta_k \in (0, \Delta_{\max}]$ cho trước, **phương pháp vùng tin cậy** lấy một nghiệm xấp xỉ $p_k$ của
$$ \min_p \; m_k(p) \quad \text{subject to} \quad \lVert p \rVert \le \Delta_k , $$ {#eq:qnwt-tr-sub}
với $m_k(p_k) < m_k(0)$, và tỉ số giữa mức giảm thực tế và mức giảm dự đoán
$$ \rho_k = \frac{f(x_k) - f(x_k + p_k)}{m_k(0) - m_k(p_k)} . $$ {#eq:qnwt-ratio}
Nó đặt $x_{k+1} = x_k + p_k$ nếu $\rho_k > \eta$, và $x_{k+1} = x_k$ trong trường hợp ngược lại. Nó đặt $\Delta_{k+1} = \Delta_k / 4$ nếu $\rho_k < \frac14$, $\Delta_{k+1} = \min(2 \Delta_k, \Delta_{\max})$ nếu $\rho_k > \frac34$ và $\lVert p_k \rVert = \Delta_k$, và $\Delta_{k+1} = \Delta_k$ trong các trường hợp còn lại.
:::

::: lean def:qnwt-trust-region
:::

Hình cầu $\lVert p \rVert \le \Delta_k$ là vùng tin cậy. Nó compact, nên @eq:qnwt-tr-sub có điểm cực tiểu ngay cả khi $B_k$ không xác định. Một tỉ số gần $1$ cho biết mô hình tốt trên hình cầu, và một tỉ số nhỏ cho biết mô hình kém.

## Điểm Cauchy

Bước hữu ích rẻ nhất cực tiểu hóa mô hình dọc theo $-g$ trong hình cầu. Từ đây trở đi $g = \nabla f(x_k) \ne 0$, $B = B_k$, $\Delta = \Delta_k$ và $m(p) = g^{\mathsf T} p + \frac12 p^{\mathsf T} B p$, bỏ đi hằng số $f(x_k)$.

::: proposition prop:qnwt-cauchy-point (Điểm Cauchy) {lean="none: Mathlib không có kết quả về vùng tin cậy, và việc xét các trường hợp của mô hình một chiều là dài"}
Cho $B$ đối xứng, $g \ne 0$ và $\Delta > 0$. Đặt $\tau = 1$ nếu $g^{\mathsf T} B g \le 0$, và $\tau = \min \big( \lVert g \rVert^3 / (\Delta \, g^{\mathsf T} B g), 1 \big)$ trong trường hợp ngược lại. Khi đó điểm Cauchy $p^C = -\tau (\Delta / \lVert g \rVert) \, g$ cực tiểu hóa $m$ trên đoạn $\{ -s g / \lVert g \rVert : 0 \le s \le \Delta \}$, và
$$ m(0) - m(p^C) \ge \frac12 \lVert g \rVert \min \Big( \Delta, \frac{\lVert g \rVert}{\lVert B \rVert} \Big) , $$ {#eq:qnwt-cauchy-decrease}
trong đó giá trị nhỏ nhất là $\Delta$ nếu $B = 0$.
:::

::: proof
Cho $u = g / \lVert g \rVert$ và $c = u^{\mathsf T} B u$, khi đó $\lvert c \rvert \le \lVert B \rVert$ và $\varphi(s) = m(-s u) = -s \lVert g \rVert + \frac12 c s^2$.

Trường hợp 1: $c \le 0$. Khi đó $\varphi$ giảm trên $[0, \Delta]$, điểm cực tiểu của nó ở đó là $s = \Delta$ ($\tau = 1$), và mức giảm là $\Delta \lVert g \rVert - \frac12 c \Delta^2 \ge \Delta \lVert g \rVert$.

Trường hợp 2: $c > 0$. Parabol $\varphi$ có điểm cực tiểu tại $s^* = \lVert g \rVert / c = \lVert g \rVert^3 / g^{\mathsf T} B g$. Nếu $s^* \le \Delta$ thì $s^* = \tau \Delta$, và mức giảm là $\lVert g \rVert^2 / (2c) \ge \lVert g \rVert^2 / (2 \lVert B \rVert)$. Nếu $s^* > \Delta$ thì $\tau = 1$, $\varphi$ giảm trên $[0, \Delta]$, và $c \Delta < \lVert g \rVert$, nên mức giảm là $\Delta \lVert g \rVert - \frac12 c \Delta^2 > \frac12 \Delta \lVert g \rVert$.

Mỗi trường hợp đều cho @eq:qnwt-cauchy-decrease.
:::

## Đường dogleg

Cho $B$ xác định dương. Mô hình có điểm cực tiểu tại điểm Newton $p^B = -B^{-1} g$, và dọc theo $-g$ tại $p^U = -(g^{\mathsf T} g / g^{\mathsf T} B g) \, g$. Đường dogleg đi từ $0$ tới $p^U$ rồi đi thẳng tới $p^B$. Bước dogleg là $p^B$ nếu $\lVert p^B \rVert \le \Delta$, là điểm Cauchy $-\Delta g / \lVert g \rVert$ nếu $\lVert p^U \rVert \ge \Delta$, và trong trường hợp còn lại là điểm $p^U + s (p^B - p^U)$, $0 < s < 1$, tại đó đường đi rời khỏi hình cầu (@fig:qnwt-trust-region).

Trên đoạn thứ hai, $m$ là một hàm bậc hai lồi theo $s$ với đạo hàm $\nabla m(p^B)^{\mathsf T} (p^B - p^U) = 0$ tại $s = 1$. Vậy $m$ giảm dọc theo đường đi, và bước dogleg làm mô hình giảm ít nhất bằng điểm Cauchy. Chuẩn tăng dọc theo đường đi [@nocedal2006, Lemma 4.2], nên đường đi rời khỏi hình cầu đúng một lần. Hàm `Dogleg` là

```go file=examples/C4/newton/newton.go region=dogleg
cauchy := func() []float64 { // the minimizer of the model along −g in the ball
    tau := 1.0
    if gBg > 0 {
        tau = math.Min(gn*gn*gn/(delta*gBg), 1)
    }
    return axpy(make([]float64, len(g)), -tau*delta/gn, g)
}
L, ok := Cholesky(B)
if !ok {
    return cauchy()
}
minus := axpy(make([]float64, len(g)), -1, g)
pB := CholSolve(L, minus) // the Newton step
if convex.Norm2(pB) <= delta {
    return pB
}
pU := axpy(make([]float64, len(g)), -gn*gn/gBg, g) // the minimizer along −g
if convex.Norm2(pU) >= delta {
    return cauchy()
}
// the point where the segment from pU to pB leaves the ball: |pU + s (pB − pU)| = delta
dd := axpy(pB, -1, pU)
a, b, c := convex.Dot(dd, dd), 2*convex.Dot(pU, dd), convex.Dot(pU, pU)-delta*delta
s := (-b + math.Sqrt(b*b-4*a*c)) / (2 * a)
return axpy(pU, s, dd)
```

::: figure fig:qnwt-trust-region {fig=c4-qnwt-trust-region width=0.8}
Đường dogleg với $g = (-1.5, -2)$, $B = \operatorname{diag}(1, 4)$ và $\Delta = 1.1$, cùng các đường mức của mô hình quanh $p^B = (1.5, 0.5)$. Điểm $p^U = (0.514, 0.685)$ nằm trong hình cầu, nên nó là điểm Cauchy. Tại điểm dogleg $(0.916, 0.610)$, mô hình bằng $-1.430$, so với $-1.070$ tại $p^U$.
:::

## Thuật toán

::: algorithm alg:qnwt-trust-region (Phương pháp vùng tin cậy với bước dogleg) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ cùng gradient và ma trận Hesse của nó, một điểm xuất phát $x_0$, các bán kính $0 < \Delta_0 \le \Delta_{\max}$, $\eta \in [0, \frac14)$ và một dung sai $\varepsilon$.
1. đặt $x = x_0$ và $\Delta = \Delta_0$
2. trong khi $\lVert \nabla f(x) \rVert \ge \varepsilon$:
3. | đặt $g = \nabla f(x)$, $B = \nabla^2 f(x)$, và $p$ là bước dogleg (điểm Cauchy nếu $B$ không xác định dương)
4. | đặt $\rho = (f(x) - f(x + p)) / (m(0) - m(p))$
5. | nếu $\rho < \frac14$, đặt $\Delta = \Delta / 4$; nếu $\rho > \frac34$ và $\lVert p \rVert = \Delta$, đặt $\Delta = \min(2 \Delta, \Delta_{\max})$
6. | nếu $\rho > \eta$, đặt $x = x + p$
7. trả về $x$
:::

Hàm `TrustRegion` trong `examples/C4/newton/` làm theo thuật toán từng dòng một.

Trên hàm Rosenbrock @eq:kkt-rosenbrock từ $(-1.2, 1)$, với $\Delta_0 = 1$, $\Delta_{\max} = 10$ và $\eta = 0.1$, nó đưa $\lVert \nabla f \rVert$ xuống dưới $10^{-8}$ sau $24$ lần lặp, kể cả các lần bị từ chối, so với $21$ của phương pháp Newton tắt dần (`TestRosenbrock`).

Lý thuyết chỉ cần mức giảm Cauchy. Cho $f$ bị chặn dưới với gradient Lipschitz gần tập mức của $x_0$, và cho $\lVert B_k \rVert$ bị chặn. Cho mỗi bước làm mô hình giảm một phần cố định của @eq:qnwt-cauchy-decrease, như bước dogleg làm. Khi đó $\liminf_k \lVert \nabla f(x_k) \rVert = 0$ với $\eta = 0$, và $\lim_k \lVert \nabla f(x_k) \rVert = 0$ với $\eta > 0$ [@nocedal2006, Theorems 4.5 and 4.6]. Gần một điểm cực tiểu có ma trận Hesse xác định dương, phương pháp đi các bước Newton trọn và hội tụ bậc hai [@nocedal2006, Section 4.4].

::: check chk:qnwt-modified
Với mô hình của @fig:qnwt-trust-region và $\Delta = 0.5$, bước dogleg là bước nào? So sánh giá trị mô hình của nó với cận @eq:qnwt-cauchy-decrease.
:::
