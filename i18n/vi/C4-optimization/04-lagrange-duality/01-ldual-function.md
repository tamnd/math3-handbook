---
title: "Hàm đối ngẫu"
source: content/C4-optimization/04-lagrange-duality/01-ldual-function.md
source_hash: "6634c51c"
translator: agent
reviewed_by: ""
---

Bài toán của chương này là @eq:kkt-problem của Chương 3:
$$ \text{cực tiểu hóa } f(x) \quad \text{với ràng buộc} \quad g_i(x) \le 0 \ (i = 1, \dots, m) , \quad h_j(x) = 0 \ (j = 1, \dots, p) . $$
Bây giờ các hàm có thể nhận giá trị $+\infty$, để có thể gộp một miền xác định vào trong chúng. Cho $D$ là tập các điểm tại đó $f$ và mọi $g_i$ và $h_j$ hữu hạn, và giả sử $D$ khác rỗng. Tập chấp nhận được là $S = \{ x \in D : g_i(x) \le 0, \ h_j(x) = 0 \}$, và $p^* = \inf_{x \in S} f(x)$, với $p^* = +\infty$ khi $S$ rỗng. Trong chương này bài toán được gọi là **bài toán gốc**. [[lagrange-function|Hàm Lagrange]] là
$$ \mathcal{L}(x, \lambda, \nu) = f(x) + \sum_{i=1}^m \lambda_i g_i(x) + \sum_{j=1}^p \nu_j h_j(x) , \qquad x \in D , \ \lambda \in \mathbb{R}^m , \ \nu \in \mathbb{R}^p . $$ {#eq:ldual-lagrange}

::: definition def:ldual-dual-function (Hàm đối ngẫu)
**Hàm đối ngẫu** của bài toán là
$$ q(\lambda, \nu) = \inf_{x \in D} \mathcal{L}(x, \lambda, \nu) , \qquad \lambda \in \mathbb{R}^m , \ \nu \in \mathbb{R}^p . $$ {#eq:ldual-dual-function}
Nó có thể nhận giá trị $-\infty$.
:::

::: lean def:ldual-dual-function
:::

Infimum lấy trên toàn bộ $D$, không có ràng buộc nào. Các ràng buộc chỉ đi vào qua các giá $\lambda_i$ và $\nu_j$ của chúng. Ta dùng chữ $q$ để chữ $g$ còn dành cho các ràng buộc.

::: proposition prop:ldual-concave (Hàm đối ngẫu là hàm lõm)
Hàm đối ngẫu là hàm lõm, bất kể các hàm $f$, $g_i$ và $h_j$ là gì.
:::

::: proof
Với một $x \in D$ cố định, ánh xạ $(\lambda, \nu) \mapsto \mathcal{L}(x, \lambda, \nu)$ là afin. Vậy $-q$ là cận trên đúng của các hàm afin $-\mathcal{L}(x, \cdot, \cdot)$, và nó lồi theo @prop:cvxf-supremum.
:::

::: lean prop:ldual-concave
:::

@fig:ldual-dual-function vẽ điều này cho @eq:ldual-running. Mỗi $x$, chấp nhận được hay không, cho một đường thẳng $\lambda \mapsto f(x) + \lambda g(x)$, và $q$ là bờ dưới của tất cả các đường thẳng này. Một điểm có $g(x) > 0$ cho một đường đi lên, và một điểm có $g(x) < 0$ cho một đường đi xuống.

::: figure fig:ldual-dual-function {fig=c4-ldual-dual-function width=0.75}
Các đường thẳng $\lambda \mapsto x^2 + 1 + \lambda (x - 2)(x - 4)$ với $x = 0, 1, 1.5, 2, 2.5$ và $3$, và bao dưới $q(\lambda)$ của chúng (màu nhấn). Đường thẳng của $x = 2$ nằm ngang ở độ cao $5$, vì ràng buộc tích cực tại đó. Nó tiếp xúc với $q$ tại giá trị lớn nhất $q(2) = 5$.
:::

## Bốn ví dụ

Với nhiều bài toán, hàm đối ngẫu có dạng tường minh. Trong mỗi ví dụ dưới đây, việc cực tiểu hóa theo $x$ là cực tiểu hóa không có ràng buộc.

::: proposition prop:ldual-lp-dual (Bài toán đối ngẫu của một quy hoạch tuyến tính)
Với quy hoạch tuyến tính "cực tiểu hóa $\langle c, x \rangle$ với ràng buộc $Ax = b$ và $x \ge 0$", với một ma trận $A$ cỡ $m \times n$,
$$ q(\lambda, \nu) = \begin{cases} -\langle b, \nu \rangle & \text{nếu } c + A^{\mathsf T} \nu - \lambda = 0 , \\ -\infty & \text{trong trường hợp khác.} \end{cases} $$
:::

::: proof
Các ràng buộc là $-x_i \le 0$ với các nhân tử $\lambda_i$ và $Ax - b = 0$ với $\nu$. Vậy
$$ \mathcal{L}(x, \lambda, \nu) = \langle c, x \rangle - \langle \lambda, x \rangle + \langle \nu, Ax - b \rangle = -\langle b, \nu \rangle + \langle c + A^{\mathsf T} \nu - \lambda, x \rangle . $$
Một hàm afin của $x$ chỉ bị chặn dưới trên $\mathbb{R}^n$ khi nó là hằng.
:::

::: lean prop:ldual-lp-dual
:::

*Chuẩn nhỏ nhất.* Với "cực tiểu hóa $\lVert x \rVert^2$ với ràng buộc $Ax = b$", hàm Lagrange $\lVert x \rVert^2 + \langle \nu, Ax - b \rangle$ là một hàm bậc hai lồi của $x$. Gradient $2x + A^{\mathsf T} \nu$ của nó bằng không tại $x = -\frac12 A^{\mathsf T} \nu$, nên
$$ q(\nu) = -\tfrac14 \lVert A^{\mathsf T} \nu \rVert^2 - \langle b, \nu \rangle . $$ {#eq:ldual-least-norm}
Đây là một hàm bậc hai lõm của $\nu$, không có ràng buộc.

*Một quy hoạch toàn phương lồi.* Cho $Q$ xác định dương, và cực tiểu hóa $\frac12 \langle x, Qx \rangle + \langle c, x \rangle$ với ràng buộc $Ax \le b$. Gradient theo $x$ của hàm Lagrange là $Qx + c + A^{\mathsf T} \lambda$, bằng không tại $x(\lambda) = -Q^{-1}(c + A^{\mathsf T} \lambda)$. Thế vào để được
$$ q(\lambda) = -\tfrac12 \langle c + A^{\mathsf T} \lambda, Q^{-1} (c + A^{\mathsf T} \lambda) \rangle - \langle b, \lambda \rangle . $$ {#eq:ldual-qp-dual}
Bài toán đối ngẫu lại là một bài toán bậc hai, giờ với các ràng buộc đơn giản $\lambda \ge 0$ thay cho $Ax \le b$. Một chương trình có thể tính $q$ bằng cách giải một hệ tuyến tính.

::: algorithm alg:ldual-dual-value (Hàm đối ngẫu qua một bài toán cực tiểu hóa bên trong) {lean="none: thủ tục giải một hệ tuyến tính với số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $Q$ xác định dương, $c$, $A$, $b$, và các giá $\lambda \ge 0$.
1. giải $Q x = -(c + A^{\mathsf T} \lambda)$
2. $q \leftarrow \frac12 \langle x, Qx \rangle + \langle c, x \rangle + \langle \lambda, Ax - b \rangle$
3. trả về $q$, và $Ax - b$, gradient của $q$ tại $\lambda$
:::

Bước 3 đúng vì $\nabla_x \mathcal{L} = 0$ tại $x(\lambda)$. Vậy quy tắc dây chuyền cho $\nabla q(\lambda) = Ax(\lambda) - b$, đạo hàm của $\mathcal{L}$ theo $\lambda$. Với gradient này, chương trình trong `examples/C4/dual/` leo lên $q$ theo các bước $\lambda \leftarrow \max(\lambda + s (Ax - b), 0)$. Với điểm của tam giác gần $(2, 1)$ nhất trong @exr:kkt-triangle, viết với $Q = I$ và $c = -(2, 1)$, bước $s = \frac13$ cho $q(\lambda)$ cách $f(x^*) = -\frac32$ không quá $10^{-8}$ sau $200$ bước. Ngoài ra $\lambda$ dần tới các nhân tử $(0, 0, 1)$ của Chương 3.

```go file=examples/C4/dual/dual.go region=dual-value
r := make([]float64, len(p.C)) // r = −(c + Aᵀλ)
for k := range r {
    r[k] = -p.C[k]
}
for i, a := range p.A {
    addScaled(r, -lam[i], a)
}
x = f.Solve(r) // step 1: Qx = −(c + Aᵀλ)
q = 0.5*dot(x, matVec(p.Q, x)) + dot(p.C, x)
grad = make([]float64, len(p.A))
for i, a := range p.A {
    grad[i] = dot(a, x) - p.B[i] // g_i(x(λ)), the partial derivative of q in λ_i
    q += lam[i] * grad[i]
}
```

*Phân hoạch hai phần.* Bài toán thứ tư không lồi. Cho $W$ là một ma trận đối xứng cỡ $n \times n$, và cực tiểu hóa $\langle x, Wx \rangle$ với ràng buộc $x_i^2 = 1$ với mọi $i$. Một $x$ chấp nhận được có các thành phần $\pm 1$, nên nó chia $\{ 1, \dots, n \}$ thành hai phần, và $\langle x, Wx \rangle = \sum_{i, j} W_{ij} x_i x_j$ tính $W_{ij}$ với dấu $+$ trong cùng một phần và dấu $-$ giữa hai phần. Có $2^n$ điểm chấp nhận được, và chưa có phương pháp nào được biết là tìm nhanh điểm tốt nhất với mọi $W$. Dù vậy hàm đối ngẫu vẫn dễ tính:
$$ \mathcal{L}(x, \nu) = \langle x, Wx \rangle + \sum_i \nu_i (x_i^2 - 1) = \langle x, (W + \operatorname{diag} \nu) x \rangle - \sum_i \nu_i . $$
Một dạng toàn phương bị chặn dưới khi và chỉ khi ma trận của nó [[positive-semidefinite|nửa xác định dương]], và khi đó infimum của nó là $0$. Vậy
$$ q(\nu) = \begin{cases} -\sum_i \nu_i & \text{nếu } W + \operatorname{diag} \nu \text{ nửa xác định dương,} \\ -\infty & \text{trong trường hợp khác.} \end{cases} $$ {#eq:ldual-partition-dual}

::: proposition prop:ldual-partition-bound (Cận trị riêng cho bài toán phân hoạch) {lean="none: cận giá trị riêng cho dạng toàn phương cần lý thuyết phổ của ma trận đối xứng ở một dạng dài để dùng"}
Cho $\lambda_{\min}$ là trị riêng nhỏ nhất của $W$. Ở đây $\lambda_{\min}$ và các trị riêng $\lambda_k$ của $W$ không phải là nhân tử. Khi đó $\langle x, Wx \rangle \ge n \lambda_{\min}$ với mọi $x \in \{ -1, 1 \}^n$, và $q(\nu) = n \lambda_{\min}$ tại $\nu = -\lambda_{\min} (1, \dots, 1)$.
:::

::: proof
Với $\nu$ này, ma trận $W + \operatorname{diag} \nu = W - \lambda_{\min} I$ có các trị riêng $\lambda_k - \lambda_{\min} \ge 0$, nên $q(\nu) = n \lambda_{\min}$ theo @eq:ldual-partition-dual. Bất đẳng thức cũng là định lý Rayleigh: $\langle x, Wx \rangle \ge \lambda_{\min} \lVert x \rVert^2 = n \lambda_{\min}$ theo @thm:rayleigh, vì $\lVert x \rVert^2 = n$.
:::

## Hàm đối ngẫu qua các liên hợp

Khi các ràng buộc tuyến tính, hàm đối ngẫu thực chất là [[convex-conjugate|liên hợp]] của $f$. Nhắc lại từ @def:cvxf-conjugate rằng $f^*(y) = \sup_x ( \langle y, x \rangle - f(x) )$.

::: proposition prop:ldual-conjugate-form (Hàm đối ngẫu qua liên hợp)
Với "cực tiểu hóa $f(x)$ với ràng buộc $Ax \le b$ và $Cx = d$",
$$ q(\lambda, \nu) = -f^*(-A^{\mathsf T} \lambda - C^{\mathsf T} \nu) - \langle b, \lambda \rangle - \langle d, \nu \rangle . $$
:::

::: proof
Gom các số hạng chứa $x$:
$$ q(\lambda, \nu) = \inf_x \big( f(x) + \langle A^{\mathsf T} \lambda + C^{\mathsf T} \nu, x \rangle \big) - \langle b, \lambda \rangle - \langle d, \nu \rangle , $$
và $\inf_x ( f(x) - \langle y, x \rangle ) = -f^*(y)$ với $y = -A^{\mathsf T} \lambda - C^{\mathsf T} \nu$.
:::

::: lean prop:ldual-conjugate-form
:::

Vậy một bảng các liên hợp là một bảng các bài toán đối ngẫu. Với "cực tiểu hóa $\lVert x \rVert$ với ràng buộc $Ax = b$", với một chuẩn bất kỳ, liên hợp của chuẩn là hàm chỉ của quả cầu đơn vị của chuẩn đối ngẫu $\lVert \cdot \rVert_*$ trong @sec:cvxf-conjugate. Hàm đối ngẫu là $q(\nu) = -\langle b, \nu \rangle$ khi $\lVert A^{\mathsf T} \nu \rVert_* \le 1$, và $-\infty$ trong trường hợp khác. Thay $\nu$ bằng $-\nu$, bài toán đối ngẫu trở thành "cực đại hóa $\langle b, \nu \rangle$ với ràng buộc $\lVert A^{\mathsf T} \nu \rVert_* \le 1$".

::: check chk:ldual-function
Tính hàm đối ngẫu của "cực tiểu hóa $x^2$ với ràng buộc $2 - x \le 0$". Nó lớn nhất ở đâu, và giá trị lớn nhất là bao nhiêu?
:::
