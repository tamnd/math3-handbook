---
title: "Bình phương tối thiểu phi tuyến"
source: content/C4-optimization/08-newton-quasi-newton/06-qnwt-gauss-newton.md
source_hash: "1a311667"
translator: agent
reviewed_by: ""
---

Một mô hình với các tham số $x \in \mathbb{R}^n$ dự đoán $N \ge n$ phép đo. Các độ lệch tạo thành ánh xạ phần dư $r : \mathbb{R}^n \to \mathbb{R}^N$, và ta cực tiểu hóa $f(x) = \frac12 \lVert r(x) \rVert^2$. Cho $J(x)$ là [[jacobian-matrix|ma trận Jacobi]] cỡ $N \times n$ của $r$, với các hàng $\nabla r_i(x)^{\mathsf T}$. Quy tắc dây chuyền cho
$$ \nabla f(x) = J(x)^{\mathsf T} r(x) , \qquad \nabla^2 f(x) = J(x)^{\mathsf T} J(x) + \sum_{i=1}^N r_i(x) \, \nabla^2 r_i(x) . $$ {#eq:qnwt-ls-hessian}
Số hạng thứ nhất chỉ cần đạo hàm bậc nhất. Số hạng thứ hai nhỏ khi các phần dư nhỏ hoặc khi $r$ gần với một ánh xạ afin.

## Phương pháp Gauss-Newton

::: definition def:qnwt-gauss-newton (Phương pháp Gauss-Newton)
Viết $r_k = r(x_k)$ và $J_k = J(x_k)$, và cho $J_k$ có hạng cột đầy đủ. **Phương pháp Gauss-Newton** đặt $x_{k+1} = x_k + d_k$, trong đó
$$ J_k^{\mathsf T} J_k \, d_k = -J_k^{\mathsf T} r_k . $$ {#eq:qnwt-gn}
:::

::: lean def:qnwt-gauss-newton
:::

Đây là hệ Newton @eq:qnwt-newton-system không có số hạng thứ hai của @eq:qnwt-ls-hessian. Theo @thm:normal-equations, @eq:qnwt-gn là hệ phương trình chuẩn của bài toán bình phương tối thiểu tuyến tính $\min_d \lVert J_k d + r_k \rVert^2$. Vậy $d_k$ cực tiểu hóa tuyến tính hóa $r_k + J_k d$ của $r(x_k + d)$; trong thực hành QR giải bài toán này (@thm:least-squares-qr).

Ma trận $J_k^{\mathsf T} J_k$ xác định dương (@thm:ata-invertible) ngay cả ở nơi $\nabla^2 f$ không xác định dương. Nếu $\nabla f(x_k) \ne 0$, thì $\nabla f(x_k)^{\mathsf T} d_k = -d_k^{\mathsf T} J_k^{\mathsf T} J_k d_k < 0$, và $d_k$ là một hướng giảm (@def:gdes-descent-direction).

## Hội tụ địa phương

::: theorem thm:qnwt-gauss-newton (Hội tụ địa phương của Gauss-Newton) {lean="none: Mathlib không có kết quả hội tụ cho phương pháp Gauss Newton"}
Cho $r$ khả vi liên tục trên một tập mở chứa một hình cầu đóng $B$ quanh $x^*$, và cho $J(x^*)^{\mathsf T} r(x^*) = 0$. Giả sử với mọi $x, y \in B$
$$ J(x)^{\mathsf T} J(x) \succeq s^2 I , \quad \lVert J(x) - J(y) \rVert \le L \lVert x - y \rVert , \quad \lVert J(x) \rVert \le \beta , \quad \lVert (J(x) - J(x^*))^{\mathsf T} r(x^*) \rVert \le \nu \lVert x - x^* \rVert , $$
với $s > 0$ và $\nu < s^2$. Khi đó với $x \in B$ điểm Gauss-Newton $x_+ = x + d$ thỏa mãn
$$ \lVert x_+ - x^* \rVert \le \frac{\nu}{s^2} \lVert x - x^* \rVert + \frac{\beta L}{2 s^2} \lVert x - x^* \rVert^2 . $$ {#eq:qnwt-gn-rate}
:::

::: proof
Viết $J = J(x)$, $r = r(x)$ và $e = x - x^*$. Theo @eq:qnwt-gn, $x_+ - x^* = (J^{\mathsf T} J)^{-1} J^{\mathsf T} (J e - r)$. Vì $J(x^*)^{\mathsf T} r(x^*) = 0$, ta có $J^{\mathsf T} r(x^*) = (J - J(x^*))^{\mathsf T} r(x^*)$, nên
$$ J^{\mathsf T} (J e - r) = J^{\mathsf T} \bigl( r(x^*) - r(x) + J e \bigr) - (J - J(x^*))^{\mathsf T} r(x^*) . $$
Đoạn thẳng từ $x$ đến $x^*$ nằm trong $B$, và $r(x^*) - r(x) + J e = \int_0^1 \bigl( J(x - te) - J \bigr) (-e) \, dt$. Theo cận Lipschitz, chuẩn của nó không vượt quá $\int_0^1 L t \lVert e \rVert^2 \, dt = \frac{L}{2} \lVert e \rVert^2$. Số hạng cuối có chuẩn không vượt quá $\nu \lVert e \rVert$, và $\lVert (J^{\mathsf T} J)^{-1} \rVert \le 1/s^2$. Cùng với $\lVert J^{\mathsf T} \rVert \le \beta$, điều này cho @eq:qnwt-gn-rate.
:::

Nếu $r$ khả vi hai lần, giá trị $\nu$ tốt nhất gần $x^*$ xấp xỉ chuẩn của số hạng bị bỏ $S = \sum_i r_i(x^*) \nabla^2 r_i(x^*)$. Gần $x^*$, vế phải của @eq:qnwt-gn-rate nhỏ hơn $q \lVert x - x^* \rVert$ với $q < 1$, và các điểm lặp hội tụ. Có ba trường hợp [@nocedal2006, Section 10.3].

- Phần dư bằng không, $r(x^*) = 0$: khi đó $\nu = 0$, và sự hội tụ là bậc hai.
- Phần dư nhỏ, $\nu \ll s^2$: hội tụ tuyến tính nhanh với hệ số khoảng $\nu/s^2$.
- Phần dư lớn, $\nu \ge s^2$: phương pháp có thể không hội tụ ngay cả gần $x^*$, và các phương pháp Newton hay tựa Newton tốt hơn.

### Khớp một đường tròn

Ta khớp một đường tròn với tâm $c$ và bán kính $R$ vào các điểm $p_1, \dots, p_N$ trong mặt phẳng. Các ẩn là $x = (c_1, c_2, R)$, và $r_i(x) = \lVert p_i - c \rVert - R$ là khoảng cách có dấu từ $p_i$ tới đường tròn. Phép khớp của @ex:lsq-circle trong A1 đo một sai số khác, tuyến tính theo các ẩn khác.

Các điểm $(4, 2)$, $(1, 5)$, $(-2, 2)$ và $(1 + 3\cos 1, 2 + 3\sin 1)$ nằm trên đường tròn tâm $(1, 2)$ bán kính $3$, nên phần dư tại nghiệm bằng không. Từ $(0, 0, 1)$ các giá trị của $f$ là $25.04$, $2.854$, $0.04366$, $7.86 \cdot 10^{-6}$, $5.6 \cdot 10^{-13}$, $6 \cdot 10^{-27}$ và $0$. Số mũ gần như gấp đôi sau mỗi bước, và phương pháp khôi phục $(1, 2, 3)$ tới $10^{-10}$ (`TestCircle`).

@fig:qnwt-circle-fit có 14 điểm có nhiễu, và tại nghiệm khớp $\lvert r_i \rvert$ lớn nhất là $0.226$. Các sai số $\lVert x_k - x^* \rVert$ giảm từ $3.0$ xuống $2.7 \cdot 10^{-12}$ trong sáu bước. Từ $k = 3$ trở đi, mỗi sai số khoảng $0.003$ lần sai số trước: hội tụ tuyến tính nhưng nhanh. Tại $x^*$ ta có $s^2 = 1.604$ và $\lVert S \rVert / s^2 = 0.012$, nên @eq:qnwt-gn-rate cho phép hệ số $0.012$.

::: figure fig:qnwt-circle-fit {fig=c4-qnwt-circle-fit width=0.8}
Gauss-Newton khớp một đường tròn vào 14 điểm có nhiễu. Đường tròn nét đứt là điểm xuất phát $x_0 = (0, 0, 1)$, đường tròn nét chấm là $x_1$, và đường tròn liền là phép khớp $x^*$, với tâm $c = (1.034, 1.987)$ và bán kính $3.004$.
:::

## Phương pháp Levenberg-Marquardt

Xa $x^*$, hoặc khi $J_k$ gần suy biến hạng, bước Gauss-Newton có thể quá dài. Levenberg [@levenberg1944] và Marquardt [@marquardt1963] cộng thêm một bội của ma trận đơn vị vào $J_k^{\mathsf T} J_k$.

::: proposition prop:qnwt-levenberg-marquardt (Bước Levenberg-Marquardt) {lean="none: các tính chất của bước tắt dần cần đại số ma trận dài mà Mathlib không có"}
Cho $J \in \mathbb{R}^{N \times n}$ và $r \in \mathbb{R}^N$ với $J^{\mathsf T} r \ne 0$. Với $\lambda > 0$ đặt
$$ d(\lambda) = -(J^{\mathsf T} J + \lambda I)^{-1} J^{\mathsf T} r . $$ {#eq:qnwt-lm}

1. $d(\lambda)$ là điểm cực tiểu duy nhất của $\lVert J d + r \rVert^2 + \lambda \lVert d \rVert^2$.
2. $d(\lambda)$ cực tiểu hóa $\lVert J d + r \rVert^2$ trên hình cầu $\lVert d \rVert \le \lVert d(\lambda) \rVert$.
3. $\lVert d(\lambda) \rVert$ giảm ngặt theo $\lambda$, và $\lambda d(\lambda) \to -J^{\mathsf T} r$ khi $\lambda \to \infty$. Nếu $J$ có hạng cột đầy đủ, $d(\lambda)$ tiến tới bước Gauss-Newton khi $\lambda \to 0$.
:::

::: proof
(1) Hàm $\lVert J d + r \rVert^2 + \lambda \lVert d \rVert^2$ là một hàm bậc hai với ma trận $J^{\mathsf T} J + \lambda I$, có các trị riêng không nhỏ hơn $\lambda > 0$. Vậy nó lồi ngặt, và gradient $2 (J^{\mathsf T} J + \lambda I) d + 2 J^{\mathsf T} r$ của nó chỉ bằng không tại $d(\lambda)$.

(2) Cho $\lVert d \rVert \le \lVert d(\lambda) \rVert$. Theo (1),
$$ \lVert J d + r \rVert^2 \ge \lVert J d(\lambda) + r \rVert^2 + \lambda \bigl( \lVert d(\lambda) \rVert^2 - \lVert d \rVert^2 \bigr) \ge \lVert J d(\lambda) + r \rVert^2 . $$

(3) Theo @thm:spectral-real, $J^{\mathsf T} J = Q \operatorname{diag}(\theta_1, \dots, \theta_n) Q^{\mathsf T}$ với $Q$ trực giao và mọi $\theta_i \ge 0$. Đặt $c = Q^{\mathsf T} J^{\mathsf T} r \ne 0$. Khi đó
$$ \lVert d(\lambda) \rVert^2 = \sum_{i=1}^n \frac{c_i^2}{(\theta_i + \lambda)^2} , \qquad \lambda d(\lambda) = -Q \operatorname{diag}\Bigl( \frac{\lambda}{\theta_i + \lambda} \Bigr) c . $$
Mỗi số hạng của tổng giảm theo $\lambda$, giảm ngặt khi $c_i \ne 0$. Khi $\lambda \to \infty$, $\lambda d(\lambda) \to -Q c = -J^{\mathsf T} r$. Với hạng cột đầy đủ mọi $\theta_i > 0$, và $d(\lambda) \to -Q \operatorname{diag}(1/\theta_i) c = -(J^{\mathsf T} J)^{-1} J^{\mathsf T} r$.
:::

Theo (2), $d(\lambda)$ là bước vùng tin cậy của @sec:qnwt-modified cho mô hình $\frac12 \lVert J d + r \rVert^2$ với bán kính $\lVert d(\lambda) \rVert$. Phương pháp điều khiển $\lambda$ thay cho bán kính. Theo (3), $\lambda$ lớn cho một bước ngắn gần với bước gradient $-\nabla f / \lambda$, và $\lambda$ nhỏ cho bước Gauss-Newton. **Phương pháp Levenberg-Marquardt** đi các bước @eq:qnwt-lm. Nó giảm $\lambda_k$ sau một bước làm giảm $f$, và nó tăng $\lambda_k$ rồi thử lại sau một bước không làm được điều đó.

::: algorithm alg:qnwt-gauss-newton (Levenberg-Marquardt, với Gauss-Newton khi $\lambda_0 = 0$) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $r$ và $J$, một điểm xuất phát $x_0$, tham số $\lambda_0 \ge 0$ và một số bước $n$.
1. đặt $x = x_0$ và $\lambda = \lambda_0$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $g = J(x)^{\mathsf T} r(x)$ và $A = J(x)^{\mathsf T} J(x) + \lambda I$
4. | giải $A d = -g$ bằng Cholesky; dừng nếu $A$ không xác định dương
5. | nếu $\lambda_0 = 0$ hoặc $f(x + d) < f(x)$: đặt $x = x + d$ và $\lambda = \lambda/10$
6. | ngược lại: đặt $\lambda = 10 \lambda$
7. trả về $x$
:::

Hàm `LevenbergMarquardt` trong `examples/C4/newton/` làm theo thuật toán này. Thân vòng lặp của nó là

```go file=examples/C4/newton/newton.go region=gauss-newton
for i := range A { // A = J^T J + λ I
    for j := range A {
        for l := range J {
            A[i][j] += J[l][i] * J[l][j]
        }
    }
    A[i][i] += lambda
}
L, ok := Cholesky(A)
if !ok {
    break // J has dependent columns and λ = 0
}
d := CholSolve(L, axpy(make([]float64, len(g)), -1, g))
y := axpy(x, 1, d)
ry := p.R(y)
if lambda0 == 0 || half(ry) < half(r) {
    x, r = y, ry // take the step
    lambda /= 10
} else {
    lambda *= 10 // reject it and move toward a short gradient step
}
```

### Một hàm suy giảm mũ

Cho $t_i = i$ với $i = 0, \dots, 9$ và $y_i = 2 e^{-t_i/2} + \epsilon_i$, với nhiễu $\epsilon = (0.03, -0.02, 0.04, -0.01, 0.02, -0.03, 0.01, 0, -0.02, 0.01)$. Ta khớp $x_1 e^{x_2 t}$, nên $r_i(x) = x_1 e^{x_2 t_i} - y_i$.

- Từ $(1, 0)$, Gauss-Newton và Levenberg-Marquardt với $\lambda_0 = 10^{-3}$ đều đạt $x^* = (2.02261179, -0.50265704)$ với $f(x^*) = 0.00212862354$ (`TestExpFit`).
- Từ $(1, -1)$, Gauss-Newton thất bại. Bước đầu tiên của nó đi tới khoảng $(2.00, 0.599)$, một hàm mũ tăng với $f \approx 1.4 \cdot 10^5$. Ở bước thứ sáu $f$ nhảy lên khoảng $10^{29}$, và các bước sau bị tràn số.
- Từ $(1, -1)$, Levenberg-Marquardt từ chối ba bước thử và tăng $\lambda$ lên $1$. Sau đó mỗi bước đều được chấp nhận cho đến khi $f$ thôi thay đổi. Giá trị $f$ giảm từ $1.204$ xuống $0.220$, $0.0203$, $0.00228$ và $0.0021286$, và phương pháp đạt cùng $x^*$ (`TestExpFit`).

::: check chk:qnwt-gauss-newton
Cho $r(x) = (x^2 - 4, \, x - 2)$ với $x \in \mathbb{R}$. Từ $x_0 = 1$, tính bước Gauss-Newton và bước Levenberg-Marquardt với $\lambda = 5$, và so sánh $f$ tại hai điểm mới. @thm:qnwt-gauss-newton cho tốc độ nào gần $x^* = 2$, và tại sao?
:::
