---
title: "Tính các chuẩn"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/09-hip-computing.md
source_hash: "fc69ae47"
translator: agent
reviewed_by: ""
---

Chuẩn của một ma trận $A$ cho trước từ $\ell^p$ đến $\ell^q$ lớn đến đâu? Ba trường hợp có công thức. Từ $\ell^1$ đến $\ell^q$ nó là chuẩn $\ell^q$ lớn nhất của một cột. Từ $\ell^p$ đến $\ell^\infty$ nó là chuẩn $\ell^{p'}$ lớn nhất của một hàng. Từ $\ell^2$ đến $\ell^2$ nó là giá trị kỳ dị lớn nhất. Nói chung $\lVert Ax \rVert_q$ có thể có nhiều cực đại địa phương trên mặt cầu đơn vị của $\ell^p$.

Với một vectơ $y \ne 0$ và $1 < q < \infty$ gọi $D_q(y)$ là vectơ có các thành phần $\operatorname{sgn}(y_i) |y_i|^{q-1}$, chia cho chuẩn của nó trong $\ell^{q'}$. Đây là trường hợp dấu bằng trong bất đẳng thức Hölder: $D_q(y)$ là vectơ $u$ duy nhất với $\lVert u \rVert_{q'} = 1$ và $\sum_i y_i \overline{u_i} = \lVert y \rVert_q$.

::: algorithm alg:hip-norm (Phương pháp lũy thừa cho một chuẩn)
1. đầu vào: một ma trận $A \ne 0$, các số mũ $1 < p, q < \infty$, một vectơ ban đầu $x$ với $\lVert x \rVert_p = 1$ và $Ax \ne 0$, và số bước $N$
2. lặp lại $N$ lần: đặt $u = D_q(Ax)$, rồi $z = A^* u$, rồi $x = D_{p'}(z)$
3. trả về $\lVert Ax \rVert_q$ và $x$
:::

```go file=examples/N13/interpolation/interpolation.go region=power
value := Norm(Mul(a, x), q)
for k := 0; k < steps && value > 0; k++ {
    u := Dual(Mul(a, x), q)
    x = Dual(MulAdj(a, u), Conj(p))
    value = Norm(Mul(a, x), q)
}
```

Với $p = q = 2$ đây là phương pháp lũy thừa thông thường cho ma trận $A^* A$.

::: proposition prop:hip-power (Phương pháp tìm được gì) {lean="none: Mathlib has no norms of matrices between two different spaces of this kind computed by iteration"}
Cho $1 < p, q < \infty$, và gọi $\lVert A \rVert$ là chuẩn của $A \ne 0$ từ $\ell^p$ đến $\ell^q$.

1. Các giá trị $\lVert Ax \rVert_q$ không bao giờ giảm từ bước này sang bước sau, và không giá trị nào lớn hơn $\lVert A \rVert$.
2. Cho $A$ có các phần tử không nhỏ hơn $0$, và cho $p \ge q$. Giả sử một vectơ $x$ với các thành phần $x_j > 0$ và $\lVert x \rVert_p = 1$ thỏa mãn $A^{T} (Ax)^{q-1} = \lambda^q x^{p-1}$ với $\lambda > 0$, ở đó các lũy thừa lấy theo từng thành phần. Khi đó $\lVert A \rVert = \lambda$.
3. Nếu mọi phần tử của $A$ đều dương và $p \ge q$, thì các giá trị hội tụ tới $\lVert A \rVert$ từ mỗi vectơ ban đầu có các thành phần không nhỏ hơn $0$.
:::

::: proof
1. Đặt $y = Ax$, $u = D_q(y)$, $z = A^* u$ và $x^+ = D_{p'}(z)$. Theo bất đẳng thức Hölder
$$ \lVert Ax \rVert_q = \sum_i y_i \overline{u_i} = \sum_j x_j \overline{z_j} \le \lVert z \rVert_{p'} = \sum_j x_j^+ \overline{z_j} = \sum_i (A x^+)_i \overline{u_i} \le \lVert A x^+ \rVert_q . $$ {#eq:hip-power}

2. Cho $f$ là một vectơ. Vì $|Af| \le A|f|$, ta có thể lấy $f_j \ge 0$. Đặt $y = Ax$. Hàm $t \mapsto t^q$ lồi, và $\sum_j a_{ij} x_j = y_i$. Vậy bất đẳng thức Jensen cho
$$ (Af)_i^q = \Big( \sum_j a_{ij} x_j \, \frac{f_j}{x_j} \Big)^q \le y_i^{q-1} \sum_j a_{ij} x_j \Big( \frac{f_j}{x_j} \Big)^q . $$
Lấy tổng theo $i$ và dùng phương trình của $x$, ta có $\lVert Af \rVert_q^q \le \lambda^q \sum_j x_j^p (f_j / x_j)^q$. Vì $\sum_j x_j^p = 1$ và $q \le p$, tổng này không quá $\big( \sum_j x_j^p (f_j / x_j)^p \big)^{q/p} = \lVert f \rVert_p^q$. Với $f = x$ mọi bước đều là đẳng thức.

3. Đây là phần thứ nhất của @exr:hip-hilbert-compute.
:::

::: example ex:hip-power (Ba lần chạy)
Cho $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, $p = 3$ và $q = 2$, với vectơ ban đầu $(1, 0)$. Các giá trị là $3.162278$, $6.089615$, $6.089672$, và giới hạn là $6.089671801$, tại $x = (0.719185, 0.856362)$. Theo phần 3 giới hạn này là chuẩn. Với các đầu mút $\ell^2 \to \ell^2$ và $\ell^\infty \to \ell^2$, @thm:hip-riesz-thorin cho cận $5.4650^{2/3} \cdot 7.6158^{1/3} = 6.1042$.

Với ma trận của @ex:hip-real-complex, $p = 4$ và $q = \frac43$, vectơ tốt nhất trong 20 vectơ ban đầu thực cho $1.732051$, và vectơ tốt nhất trong 20 vectơ ban đầu phức cho $2$. Ma trận có một phần tử âm, nên một lần chạy chỉ cho một cận dưới.

Với toán tử đồng nhất từ $\ell^2$ đến $\ell^4$, vectơ ban đầu $\frac{1}{\sqrt2} (1, 1)$ không thay đổi. Giá trị của nó là $0.8409$, nhưng chuẩn là $1$. Ở đây $p < q$.
:::

::: check chk:hip-computing
1. Chuẩn của $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ từ $\ell^1$ đến $\ell^2$, và từ $\ell^2$ đến $\ell^\infty$, bằng bao nhiêu?
2. Một lần chạy cho một ma trận có các phần tử mang cả hai dấu kết thúc ở giá trị $5$. Bạn biết gì về chuẩn?
3. Bước nào của chứng minh phần 2 không còn đúng với $p < q$?
:::
