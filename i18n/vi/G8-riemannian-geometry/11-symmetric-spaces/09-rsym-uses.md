---
title: "Ứng dụng và tính toán"
source: content/G8-riemannian-geometry/11-symmetric-spaces/09-rsym-uses.md
source_hash: "588b5a2e"
translator: agent
reviewed_by: ""
---

Không gian $\mathcal{P}_n^1$ là một đa tạp Hadamard mà $\mathrm{SL}(n, \mathbb{R})$ tác động lên. Vậy các kết quả về đa tạp Hadamard cho các kết quả về ma trận.

## Các nhóm con compact tối đại

::: corollary cor:rsym-maximal-compact (Các nhóm ma trận compact)
Cho $n \ge 2$, và cho $C \subseteq \mathrm{SL}(n, \mathbb{R})$ là một nhóm con compact. Có một $h \in \mathrm{SL}(n, \mathbb{R})$ với $h^{-1}Ch \subseteq \mathrm{SO}(n)$. Không nhóm con compact nào của $\mathrm{SL}(n, \mathbb{R})$ chứa thực sự $\mathrm{SO}(n)$.
:::

::: proof
Nhóm $C$ tác động lên $\mathcal{P}_n^1$ bằng các phép đẳng cự $A \mapsto gAg^{\mathsf{T}}$. Theo @thm:chad-cartan-fixed-point, có một $P \in \mathcal{P}_n^1$ sao cho $gPg^{\mathsf{T}} = P$ với mọi $g \in C$. Đặt $h = P^{1/2}$, nên $\det h = 1$. Với $k = h^{-1}gh$, ta được $kk^{\mathsf{T}} = h^{-1}gPg^{\mathsf{T}}h^{-1} = 1$.

Bây giờ giả sử $\mathrm{SO}(n) \subseteq C$. Khi đó $kPk^{-1} = P$ với mọi $k \in \mathrm{SO}(n)$. Vậy mỗi không gian riêng của $P$ được mọi phép quay bảo toàn, và $P$ là một bội của $1$. Vì $\det P = 1$, ta có $P = 1$. Vậy $gg^{\mathsf{T}} = 1$ với mọi $g \in C$.
:::

Phần thứ nhất cũng suy ra được từ việc lấy trung bình một tích trong trên $C$. Chứng minh hình học đúng trong mỗi không gian đối xứng có kiểu không compact.

## Khối tâm

Trung bình cộng của các số là điểm mà tại đó tổng các bình phương khoảng cách đạt giá trị nhỏ nhất. Điều này có nghĩa trong mỗi không gian mêtric.

::: definition def:rsym-mean (Khối tâm)
Cho $H$ là một đa tạp Hadamard, $a_1, \dots, a_m \in H$, và cho $w_i > 0$ với $\sum w_i = 1$. **Khối tâm Riemann** của các điểm $a_i$ với các trọng số $w_i$ là điểm mà tại đó hàm $f(x) = \frac{1}{2} \sum_i w_i \, d(x, a_i)^2$ đạt giá trị nhỏ nhất.
:::

::: proposition prop:rsym-mean (Sự tồn tại và sai số)
1. Hàm $f$ đạt giá trị nhỏ nhất tại đúng một điểm $c$. Đó là không điểm duy nhất của $\operatorname{grad} f(x) = -\sum_i w_i \exp_x^{-1}(a_i)$.
2. Ta có $d(x, c) \le |\operatorname{grad} f(x)|$ với mọi $x \in H$.
3. Với mỗi phép đẳng cự $\varphi$ của $H$, khối tâm của các điểm $\varphi(a_i)$ là $\varphi(c)$.
:::

::: proof
Theo @prop:chad-convex, $f$ trơn và $\operatorname{Hess} f \ge g$. Công thức của gradient là biến phân bậc nhất @thm:rgeo-first-variation. Vì $f(x) \to \infty$ khi $d(x, a_1) \to \infty$ và các hình cầu đóng là compact, giá trị nhỏ nhất đạt được tại một điểm $c$, và $\operatorname{grad} f(c) = 0$. Cho $c$ là một không điểm bất kỳ của gradient, và $x \ne c$. Cho $\gamma \colon [0, 1] \to H$ là đường trắc địa từ $c$ đến $x$, có độ dài $L$. Khi đó $h = f \circ \gamma$ có $h'' \ge L^2$ và $h'(0) = 0$, nên
$$ L^2 \le h'(1) = \langle \operatorname{grad} f(x), \gamma'(1) \rangle \le |\operatorname{grad} f(x)| \, L . $$
Đây là phần 2, và nó cho thấy gradient chỉ có một không điểm. Phần 3 đúng vì $\varphi$ bảo toàn $d$.
:::

Nói chung, điểm này không phải là tâm của hình cầu nhỏ nhất ở Mục 8.5: với $0, \frac{1}{4}, 1$ trong $\mathbb{R}$, hai điểm đó là $\frac{5}{12}$ và $\frac{1}{2}$.

Trong $\mathcal{P}_n$, viết một vectơ tiếp xúc $V$ tại $X$ dưới dạng $S = X^{-1/2}VX^{-1/2}$. Khi đó $|V|_X^2 = \operatorname{tr} S^2$, và theo @thm:rsym-spd, $\exp_X^{-1}(A)$ trở thành $\log(X^{-1/2}AX^{-1/2})$. Vậy khối tâm $X$ của $A_1, \dots, A_m$ là nghiệm của phương trình
$$ \sum_{i=1}^m w_i \log \big( X^{-1/2} A_i X^{-1/2} \big) = 0 . $$ {#eq:rsym-karcher}
Lấy vết, ta được $\log\det X = \sum w_i \log\det A_i$. Với trung bình cộng, định thức có thể lớn hơn nhiều.

::: example ex:rsym-means (Các trung bình có công thức)
Với hai ma trận có trọng số bằng nhau, khối tâm là trung điểm $\gamma(\frac{1}{2})$ của đường trắc địa. Với $1$ và $\operatorname{diag}(4, 9)$, nó là $\operatorname{diag}(2, 3)$, còn trung bình cộng là $\operatorname{diag}(2.5, 5)$. Nếu mọi $A_i$ giao hoán với nhau, thì $X = \exp(\sum w_i \log A_i)$ là nghiệm của @eq:rsym-karcher. Nó là trung bình nhân của các trị riêng trong một cơ sở riêng chung.
:::

## Tính toán

::: algorithm alg:rsym-spd (Khoảng cách và đường trắc địa)
Đầu vào: $A, B \in \mathcal{P}_n$ và $t \in \mathbb{R}$.

1. Tính $A^{\pm 1/2}$ từ các trị riêng và một cơ sở riêng trực chuẩn của $A$.
2. Theo cùng cách đó, tính $S = \log(A^{-1/2}BA^{-1/2})$.
3. Trả về $d(A, B) = (\operatorname{tr} S^2)^{1/2}$ và $\gamma(t) = A^{1/2}e^{tS}A^{1/2}$.
:::

```go file=examples/G8/symmetric/symmetric.go region=spd
// Fn returns f(A) for a symmetric matrix A: it applies f to the eigenvalues.
func Fn(A Mat, f func(float64) float64) Mat {
    x, U := Eigen(A)
    for i := range x {
        x[i] = f(x[i])
    }
    return Mul(U, Diag(x...), U.T())
}

func invRoot(x float64) float64 { return 1 / math.Sqrt(x) }

// Log returns S = log(A^(-1/2) B A^(-1/2)), the velocity at A of the geodesic [0, 1] from A to B.
func Log(A, B Mat) Mat {
    r := Fn(A, invRoot)
    return Fn(Mul(r, B, r), math.Log)
}

// Exp returns the end A^(1/2) exp(S) A^(1/2) of the geodesic [0, 1] from A with the velocity S.
func Exp(A, S Mat) Mat {
    r := Fn(A, math.Sqrt)
    return Mul(r, Fn(S, math.Exp), r)
}

// Dist returns the distance from A to B.
func Dist(A, B Mat) float64 { return Norm(Log(A, B)) }

// Geodesic returns the point at the time t of the geodesic from A at the time 0 to B at the time 1.
func Geodesic(A, B Mat, t float64) Mat {
    return Exp(A, Fn(Log(A, B), func(x float64) float64 { return t * x }))
}
```

::: algorithm alg:rsym-mean (Khối tâm)
Đầu vào: $A_1, \dots, A_m \in \mathcal{P}_n$, các trọng số $w_i$, một điểm xuất phát $X$, một sai số $\varepsilon > 0$, và số bước lớn nhất.

1. Tính $S = \sum w_i \log(X^{-1/2}A_iX^{-1/2})$ và $r = (\operatorname{tr} S^2)^{1/2}$.
2. Nếu $r \le \varepsilon$ hoặc đã đạt số bước lớn nhất, trả về $X$ và $r$.
3. Thay $X$ bằng $X^{1/2}e^SX^{1/2}$, và quay lại bước 1.
:::

```go file=examples/G8/symmetric/symmetric.go region=mean
// Pull returns the sum of w_i Log(X, A_i). This is minus the gradient at X of the function whose least point is the mean.
func Pull(X Mat, A []Mat, w []float64) Mat {
    S := Zero(len(X))
    for i := range A {
        S = Add(S, w[i], Log(X, A[i]))
    }
    return S
}

// Mean goes from X in the direction Pull, until this vector has length at most eps, or for at most limit steps. It returns
// the last point, the length there, which bounds the distance to the mean, and the number of steps.
func Mean(X Mat, A []Mat, w []float64, eps float64, limit int) (Mat, float64, int) {
    for n := 0; ; n++ {
        S := Pull(X, A, w)
        if r := Norm(S); r <= eps || n == limit {
            return X, r, n
        }
        X = Exp(X, S)
    }
}
```

Theo @prop:rsym-mean, số $r$ được trả về là một cận đã được chứng minh của khoảng cách đến khối tâm, cho dù các bước diễn ra thế nào. Ta không chứng minh rằng $r$ tiến đến $0$. Với các ma trận của @fig:rsym-mean, chương trình cần $13$ bước cho $\varepsilon = 10^{-10}$, xuất phát từ $A_1$. Trong @exr:rsym-newton, ta dùng dạng Hesse của $f$ và cần ít bước hơn.

::: figure fig:rsym-mean {fig=g8-rsym-mean width=0.95}
Năm ma trận xác định dương được vẽ thành các elip (màu nhạt) có chung một tâm, và các trung bình của chúng với trọng số bằng nhau. (a) Khối tâm. Elip của nó có diện tích $0.884\pi$, là trung bình nhân của năm diện tích. (b) Trung bình cộng, có diện tích $1.327\pi$.
:::

::: check chk:rsym-uses
1. Nhóm $\mathrm{O}(n)$ có phải là một nhóm con compact tối đại của $\mathrm{GL}(n, \mathbb{R})$ không?
2. Phần 1 của @prop:rsym-mean có đúng trên $S^1$ với hai điểm đối nhau không?
3. Tìm khối tâm của $1$, $1$ và $\operatorname{diag}(8, 27)$ với trọng số bằng nhau.
:::
