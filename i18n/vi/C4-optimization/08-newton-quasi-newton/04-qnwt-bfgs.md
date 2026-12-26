---
title: "Các phương pháp tựa Newton và BFGS"
source: content/C4-optimization/08-newton-quasi-newton/04-qnwt-bfgs.md
source_hash: "a989e545"
translator: agent
reviewed_by: ""
---

Một bước Newton cần ma trận Hesse và một phép giải cỡ $n^3$. Các phương pháp của mục này giữ một xấp xỉ $B_k$ của ma trận Hesse và sửa nó bằng các gradient mà chúng vẫn phải tính.

## Phương trình cát tuyến

Viết $s_k = x_{k+1} - x_k$ và $y_k = \nabla f(x_{k+1}) - \nabla f(x_k)$. Khi đó $y_k = \int_0^1 \nabla^2 f(x_k + \theta s_k) s_k \, d\theta$, gần với $\nabla^2 f(x_{k+1}) s_k$ khi $s_k$ ngắn.

::: definition def:qnwt-secant-equation (Phương trình cát tuyến)
**Phương trình cát tuyến** cho $B_{k+1}$ là
$$ B_{k+1} s_k = y_k . $$ {#eq:qnwt-secant}
Một **phương pháp tựa Newton** đi các bước $x_{k+1} = x_k + t_k p_k$ với $B_k p_k = -\nabla f(x_k)$, trong đó mỗi $B_{k+1}$ đối xứng xác định dương và thỏa mãn @eq:qnwt-secant.
:::

::: lean def:qnwt-secant-equation
:::

Trong một biến, phương trình này làm $b_{k+1}$ thành hệ số góc của một cát tuyến của $f'$ (@exr:qnwt-secant-one-dim). Vì $s_k^{\mathsf T} y_k = s_k^{\mathsf T} B_{k+1} s_k$, một phương pháp tựa Newton cần $s_k^{\mathsf T} y_k > 0$ ở mọi bước.

## Cập nhật BFGS

Với $n > 1$ phương trình cát tuyến không xác định duy nhất $B_{k+1}$. Ta chọn một phép sửa hạng hai.

::: definition def:qnwt-bfgs (Cập nhật BFGS)
Cho $B_k$ đối xứng xác định dương và $s_k^{\mathsf T} y_k > 0$. Cập nhật BFGS là
$$ B_{k+1} = B_k - \frac{B_k s_k s_k^{\mathsf T} B_k}{s_k^{\mathsf T} B_k s_k} + \frac{y_k y_k^{\mathsf T}}{y_k^{\mathsf T} s_k} . $$ {#eq:qnwt-bfgs-b}
**Phương pháp BFGS** là phương pháp tựa Newton với cập nhật này. Tên của nó lấy từ Broyden, Fletcher, Goldfarb và Shanno, những người tìm ra nó năm 1970 [@broyden1970; @fletcher1970; @goldfarb1970; @shanno1970].
:::

::: lean def:qnwt-bfgs
:::

Cập nhật này thỏa mãn phương trình cát tuyến, vì $B_{k+1} s_k = B_k s_k - B_k s_k + y_k$. Trong các ma trận đối xứng thỏa mãn phương trình đó, $B_{k+1}^{-1}$ gần $B_k^{-1}$ nhất theo một chuẩn Frobenius có trọng số [@nocedal2006, Section 6.1]. Dưới đây ta viết $s = s_k$, $y = y_k$ và $\sigma_k = 1/(y^{\mathsf T} s)$.

::: proposition prop:qnwt-bfgs-inverse (Cập nhật nghịch đảo) {lean="none: đồng nhất thức ma trận cho nghịch đảo là dài để kiểm tra trong Lean, và Mathlib không có kết quả về BFGS"}
Cho $B_k$ đối xứng xác định dương, $H_k = B_k^{-1}$ và $s^{\mathsf T} y > 0$. Khi đó $B_{k+1}$ của @eq:qnwt-bfgs-b khả nghịch, và nghịch đảo của nó là
$$ H_{k+1} = (I - \sigma_k s y^{\mathsf T}) \, H_k \, (I - \sigma_k y s^{\mathsf T}) + \sigma_k s s^{\mathsf T} . $$ {#eq:qnwt-bfgs-h}
:::

::: proof
Viết $\sigma = \sigma_k$ và $V = I - \sigma y s^{\mathsf T}$, để $H_{k+1} = V^{\mathsf T} H_k V + \sigma s s^{\mathsf T}$. Vì $V y = 0$, ta được $H_{k+1} y = s$, và do đó $H_{k+1} B_{k+1} s = H_{k+1} y = s$. Bây giờ cho $s^{\mathsf T} B_k z = 0$. Khi đó $V B_k z = B_k z$ và $B_{k+1} z = B_k z + \sigma (y^{\mathsf T} z) y$, nên
$$ H_{k+1} B_{k+1} z = V^{\mathsf T} z + \sigma (y^{\mathsf T} z) s = z . $$
Vectơ $s$ và các $z$ này sinh ra $\mathbb{R}^n$, vì $s^{\mathsf T} B_k s > 0$. Vậy $H_{k+1} B_{k+1} = I$.
:::

Với @eq:qnwt-bfgs-h, bước $p_k = -H_k \nabla f(x_k)$ không cần giải hệ tuyến tính nào, và mỗi lần cập nhật tốn $O(n^2)$ phép toán.

::: proposition prop:qnwt-bfgs-positive (BFGS giữ tính xác định dương)
Nếu $H_k$ đối xứng xác định dương và $s^{\mathsf T} y > 0$, thì $H_{k+1}$ của @eq:qnwt-bfgs-h đối xứng xác định dương.
:::

::: proof
$H_{k+1}$ đối xứng do dạng của nó. Cho $z \in \mathbb{R}^n$ và $w = (I - \sigma_k y s^{\mathsf T}) z = z - \sigma_k (s^{\mathsf T} z) y$. Khi đó
$$ z^{\mathsf T} H_{k+1} z = w^{\mathsf T} H_k w + \sigma_k (s^{\mathsf T} z)^2 . $$
Cả hai số hạng đều không nhỏ hơn $0$. Nếu tổng bằng $0$, thì $s^{\mathsf T} z = 0$ và $w = 0$. Nhưng khi đó $w = z$, nên $z = 0$.
:::

::: lean prop:qnwt-bfgs-positive
:::

## Điều kiện Wolfe

Tìm kiếm quay lui (@alg:gdes-backtracking) không bảo đảm $s^{\mathsf T} y > 0$. Một điều kiện thứ hai bảo đảm điều đó. Cho $p$ là một [[descent-direction|hướng giảm]] tại $x$, để $\varphi(t) = f(x + tp)$ có $\varphi'(0) = \nabla f(x)^{\mathsf T} p < 0$.

::: definition def:qnwt-wolfe (Điều kiện Wolfe)
Cho $0 < c_1 < c_2 < 1$. Một bước $t > 0$ thỏa mãn **điều kiện Wolfe** nếu
$$ f(x + tp) \le f(x) + c_1 t \nabla f(x)^{\mathsf T} p , $$ {#eq:qnwt-armijo-w}
$$ \nabla f(x + tp)^{\mathsf T} p \ge c_2 \nabla f(x)^{\mathsf T} p . $$ {#eq:qnwt-curvature}
Điều kiện thứ nhất là [[armijo-condition|điều kiện Armijo]] @eq:gdes-armijo, và điều kiện thứ hai là **điều kiện độ cong**. Các điều kiện Wolfe mạnh thay @eq:qnwt-curvature bằng $\lvert \nabla f(x + tp)^{\mathsf T} p \rvert \le c_2 \lvert \nabla f(x)^{\mathsf T} p \rvert$ [@wolfe1969].
:::

::: lean def:qnwt-wolfe
:::

Điều kiện độ cong loại các bước quá ngắn, tức là các bước mà sau đó $\varphi$ vẫn còn giảm dốc. Với $s = tp$ nó cho $s^{\mathsf T} y = t (\varphi'(t) - \varphi'(0)) \ge (c_2 - 1) t \varphi'(0) > 0$. Vậy theo @prop:qnwt-bfgs-positive, BFGS với các bước Wolfe giữ mọi $H_k$ xác định dương. Các hằng số thường dùng là $c_1 = 10^{-4}$ và $c_2 = 0.9$ [@nocedal2006, Section 3.1]. @fig:qnwt-wolfe cho thấy các bước thỏa mãn cả hai điều kiện.

::: figure fig:qnwt-wolfe {fig=c4-qnwt-wolfe width=0.8}
Các bước Wolfe cho $\varphi(t) = 1 - 1.35 t + 1.8 t^2 - 0.85 t^3 + 0.125 t^4$ với $c_1 = 0.1$ (lớn, để thấy rõ đường thẳng) và $c_2 = 0.5$. Điều kiện độ cong không thỏa với $t < 0.220$. Đường nét đứt của @eq:qnwt-armijo-w nằm dưới $\varphi$ trên $(1.578, 1.8)$ và với $t > 3.422$. Còn lại các bước được tô màu $[0.220, 1.578] \cup [1.8, 3.422]$.
:::

::: theorem thm:qnwt-wolfe-exists (Các bước Wolfe tồn tại) {lean="none: chứng minh cần một lập luận dài với định lý giá trị trung gian và định lý giá trị trung bình"}
Cho $f$ khả vi liên tục, $\nabla f(x)^{\mathsf T} p < 0$, và $\varphi(t) = f(x + tp)$ bị chặn dưới trên $(0, \infty)$. Nếu $0 < c_1 < c_2 < 1$, thì có một khoảng mở các bước $t > 0$ thỏa mãn các điều kiện Wolfe mạnh, và do đó thỏa mãn các điều kiện Wolfe.
:::

Chứng minh có ba bước [@nocedal2006, Lemma 3.1]; @exr:qnwt-wolfe-exists-proof yêu cầu viết chi tiết.

1. Đường thẳng $\ell(t) = \varphi(0) + c_1 t \varphi'(0)$ không bị chặn dưới, và $\varphi < \ell$ gần $0^+$. Vậy có một $t' > 0$ nhỏ nhất với $\varphi(t') = \ell(t')$.
2. Theo định lý giá trị trung bình có $t'' \in (0, t')$ với $\varphi'(t'') = (\varphi(t') - \varphi(0))/t' = c_1 \varphi'(0)$. Khi đó $c_2 \varphi'(0) < \varphi'(t'') < 0$.
3. Vậy $t''$ thỏa mãn ngặt cả hai điều kiện Wolfe mạnh, và theo tính liên tục mỗi $t$ gần $t''$ cũng vậy.

## Một phép tìm kiếm theo đường cho điều kiện Wolfe

::: algorithm alg:qnwt-wolfe-search (Tìm kiếm theo đường cho các điều kiện Wolfe mạnh) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $\varphi(t) = f(x + tp)$ và $\varphi'$ với $\varphi'(0) < 0$, và $0 < c_1 < c_2 < 1$.
1. đặt $t_- = 0$ và $t = 1$
2. lặp lại:
3. | nếu @eq:qnwt-armijo-w không thỏa, hoặc $t_- > 0$ và $\varphi(t) \ge \varphi(t_-)$: trả về zoom$(t_-, t)$
4. | nếu $\lvert \varphi'(t) \rvert \le c_2 \lvert \varphi'(0) \rvert$: trả về $t$
5. | nếu $\varphi'(t) \ge 0$: trả về zoom$(t, t_-)$
6. | đặt $t_- = t$ và $t = 2t$
7. zoom$(lo, hi)$: lặp lại:
8. | đặt $t = (lo + hi)/2$
9. | nếu @eq:qnwt-armijo-w không thỏa hoặc $\varphi(t) \ge \varphi(lo)$: đặt $hi = t$
10. | ngược lại: nếu $\lvert \varphi'(t) \rvert \le c_2 \lvert \varphi'(0) \rvert$, trả về $t$; nếu $\varphi'(t)(hi - lo) \ge 0$, đặt $hi = lo$; đặt $lo = t$
:::

Phép tìm kiếm nhân đôi $t$ cho đến khi nó kẹp được một bước chấp nhận được, rồi chia đôi khoảng kẹp. Trong zoom, $lo$ là bước tốt nhất cho đến lúc đó thỏa mãn @eq:qnwt-armijo-w. Hàm `Wolfe` trong `examples/C4/newton/` làm theo thuật toán này và dừng sau $60$ lần chia đôi.

Nocedal và Wright chọn các bước thử bằng nội suy [@nocedal2006, Algorithms 3.5 and 3.6]. Trên hàm Rosenbrock từ $(-1.2, 1)$ theo $-\nabla f$, với $c_1 = 10^{-4}$ và $c_2 = 0.9$, hàm `Wolfe` trả về $t = 2^{-10}$ sau $12$ giá trị (`TestWolfe` ghi lại chúng).

## Phương pháp BFGS

::: algorithm alg:qnwt-bfgs (Phương pháp BFGS) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, một điểm xuất phát $x_0$ và một dung sai $\varepsilon$.
1. đặt $x = x_0$, $H = I$ và $g = \nabla f(x)$
2. với $k = 0, 1, 2, \dots$ trong khi $\lVert g \rVert \ge \varepsilon$:
3. | đặt $p = -H g$, và tìm $t$ bằng @alg:qnwt-wolfe-search với $c_1 = 10^{-4}$ và $c_2 = 0.9$
4. | đặt $s = tp$, $x = x + s$, $y = \nabla f(x) - g$ và $g = \nabla f(x)$
5. | nếu $k = 0$, đặt $H = (s^{\mathsf T} y / y^{\mathsf T} y) \, I$
6. | cập nhật $H$ bằng @eq:qnwt-bfgs-h
7. trả về $x$
:::

Bước 5 co giãn $H_0$ theo nghịch đảo ma trận Hesse dọc theo bước đầu tiên [@nocedal2006, eq. (6.20)]. Hàm `BFGS` khai triển @eq:qnwt-bfgs-h:

```go file=examples/C4/newton/newton.go region=bfgs
sy := convex.Dot(s, y) // positive under the Wolfe conditions
if k == 0 {
    for i := range H { // scale H_0 = I to the size of the Hessian along s
        H[i][i] = sy / convex.Dot(y, y)
    }
}
sigma, Hy := 1/sy, matVec(H, y)
c := sigma*sigma*convex.Dot(y, Hy) + sigma
for i := range H { // H = (I − σ s yᵀ) H (I − σ y sᵀ) + σ s sᵀ
    for j := range H {
        H[i][j] += -sigma*(Hy[i]*s[j]+s[i]*Hy[j]) + c*s[i]*s[j]
    }
}
```

Trên hàm Rosenbrock từ $(-1.2, 1)$, BFGS đưa $\lVert \nabla f \rVert$ xuống dưới $10^{-8}$ sau $33$ bước, và xuống dưới $10^{-10}$ sau $34$ bước với $99$ giá trị của $f$. Phương pháp Newton tắt dần cần $21$ bước và phương pháp hạ gradient cần $19435$ bước (`TestRosenbrock`).

Trên một hàm bậc hai lồi ngặt với tìm kiếm theo đường chính xác, BFGS tới điểm cực tiểu sau nhiều nhất $n$ bước. Nếu nó cần đúng $n$ bước, thì $B_n$ là ma trận Hesse [@nocedal2006, Chapter 6] (@fig:qnwt-bfgs).

::: figure fig:qnwt-bfgs {fig=c4-qnwt-bfgs width=0.7}
Các elip $z^{\mathsf T} B_k z = 1$ của BFGS trên $\frac12 x^{\mathsf T} A x$, với $A$ có các hàng $(6, 2)$ và $(2, 3)$, từ $x_0 = (1, 1.5)$, $B_0 = I$, với tìm kiếm theo đường chính xác. $B_1$ có các trị riêng $0.985$ và $6.978$, và $B_2 = A$. Vì $B_1 s_0 = A s_0$, các elip của $B_1$ và $A$ gặp nhau trên đường thẳng của $s_0$ (nét đứt).
:::

Cập nhật DFP cũ hơn [@davidon1959] là @eq:qnwt-bfgs-h với $B$ thay cho $H$ và $y$ đổi chỗ với $s$. Nó sửa một ma trận kém chậm hơn [@nocedal2006, Section 6.1]. Cập nhật đối xứng hạng một $B_{k+1} = B_k + v v^{\mathsf T} / (v^{\mathsf T} s)$, $v = y - B_k s$, thỏa mãn phương trình cát tuyến, nhưng nó có thể mất tính xác định dương (@exr:qnwt-sr1).

## Hội tụ siêu tuyến tính

Một dãy $x_k \to x^*$ có **hội tụ siêu tuyến tính** nếu $\lVert x_{k+1} - x^* \rVert / \lVert x_k - x^* \rVert \to 0$, tức là nhanh hơn mọi tốc độ tuyến tính.

::: proposition prop:qnwt-dennis-more (Dennis và Moré) {lean="none: Mathlib không có kết quả về hội tụ siêu tuyến tính"}
Cho $f$ khả vi liên tục hai lần, và cho $x_{k+1} = x_k + p_k$ với $B_k p_k = -\nabla f(x_k)$ và $p_k \ne 0$. Cho $x_k \to x^*$, trong đó $\nabla f(x^*) = 0$ và $\nabla^2 f(x^*)$ xác định dương. Khi đó sự hội tụ là siêu tuyến tính khi và chỉ khi
$$ \lim_{k \to \infty} \frac{\lVert (B_k - \nabla^2 f(x^*)) \, p_k \rVert}{\lVert p_k \rVert} = 0 . $$ {#eq:qnwt-dennis-more}
:::

Chúng ta không chứng minh mệnh đề này [@dennis1974]. Các ma trận $B_k$ không cần hội tụ tới ma trận Hesse; chúng phải trở nên đúng dọc theo các bước.

::: theorem thm:qnwt-bfgs-superlinear (Sự hội tụ của BFGS) {lean="none: Mathlib không có kết quả hội tụ cho phương pháp BFGS"}
Chạy BFGS trên một hàm $f$ khả vi liên tục hai lần với các bước Wolfe, $c_1 < \frac12$, và bước $t = 1$ được thử trước.

1. Nếu tập mức $\{ x : f(x) \le f(x_0) \}$ lồi và $m I \preceq \nabla^2 f(x) \preceq M I$ trên nó với $m > 0$, thì $x_k$ hội tụ tới điểm cực tiểu $x^*$ từ mọi $H_0$ đối xứng xác định dương.
2. Nếu $x_k \to x^*$, trong đó $\nabla^2 f(x^*)$ xác định dương và $\nabla^2 f$ Lipschitz gần $x^*$, và $\sum_k \lVert x_k - x^* \rVert < \infty$, thì $t_k = 1$ với mọi $k$ đủ lớn, và sự hội tụ là siêu tuyến tính.
:::

Chúng ta phát biểu định lý mà không chứng minh [@nocedal2006, Theorems 6.5 and 6.6]. Dưới các giả thiết của phần 1, các điểm lặp hội tụ tuyến tính, nên tổng trong phần 2 hữu hạn, và chứng minh của phần 2 kiểm tra @eq:qnwt-dennis-more. Trên hàm Rosenbrock, chuẩn của gradient giảm từ $1.1$ sau bước $26$ xuống dưới $10^{-8}$ sau bước $33$ (@fig:qnwt-rates). Với $f$ không lồi, chưa có kết quả toàn cục tổng quát nào cho BFGS.

::: check chk:qnwt-bfgs
Trong một biến cho $b_k = 2$, $s_k = 1$ và $y_k = 3$. Tính $b_{k+1}$ bằng @eq:qnwt-bfgs-b và $h_{k+1}$ bằng @eq:qnwt-bfgs-h. Điều gì sai nếu $y_k = -1$, và điều kiện nào của một phép tìm kiếm theo đường Wolfe ngăn điều đó?
:::
