---
title: Các công thức cho đạo hàm Lie
source: content/G4-manifolds/07-tensors-lie-derivative/06-tlie-formulas.md
source_hash: "38a8dab9"
translator: agent
reviewed_by: ""
---

Định nghĩa của đạo hàm Lie cần đến dòng, mà các dòng thì khó tính. Mục này đưa ra các quy tắc tính $\mathcal{L}_X$ chỉ từ trường $X$, qua các đạo hàm và các móc. Mục kết thúc với tính chất làm cho đạo hàm Lie hữu ích: một trường tensor không thay đổi dọc theo dòng khi và chỉ khi đạo hàm Lie của nó bằng $0$.

## Quy tắc tích

::: proposition prop:tlie-product-rule (Quy tắc tích) {lean="none: phát biểu dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Cho $X$ là một trường vectơ trơn trên $M$, $f$ là một hàm trơn, và $A$, $B$ là các trường tensor hiệp biến trơn, với $A$ có cấp $k$.

1. $\mathcal{L}_X(fA) = (Xf) \, A + f \, \mathcal{L}_X A$.
2. $\mathcal{L}_X(A \otimes B) = (\mathcal{L}_X A) \otimes B + A \otimes (\mathcal{L}_X B)$.
3. Với các trường vectơ trơn $Y_1, \dots, Y_k$,
$$ X\big( A(Y_1, \dots, Y_k) \big) = (\mathcal{L}_X A)(Y_1, \dots, Y_k) + \sum_{i=1}^k A(Y_1, \dots, [X, Y_i], \dots, Y_k) . $$ {#eq:tlie-lie-formula}
:::

::: proof
Cố định $p$. Mọi phép kéo lùi dưới đây được lấy tại $p$, với $t$ nhỏ, và chúng trơn theo $t$. Đạo hàm của một tích song tuyến tính hay đa tuyến tính tuân theo quy tắc tích của giải tích, trong mỗi không gian hữu hạn chiều.

1. $(\theta_t^*(fA))_p = f(\theta_t(p)) \, (\theta_t^*A)_p$. Đạo hàm tại $t = 0$ là $(Xf)(p) A_p + f(p) (\mathcal{L}_X A)_p$, theo @eq:tlie-lie-function.
2. $(\theta_t^*(A \otimes B))_p = (\theta_t^*A)_p \otimes (\theta_t^*B)_p$, theo @eq:tlie-pullback-tensor, và $\otimes$ song tuyến tính.
3. Đặt $q = \theta_t(p)$. Theo định nghĩa của $\theta_t^*Y_i$, ta có $d(\theta_t)_p \, (\theta_t^*Y_i)_p = Y_{i, q}$. Vậy
$$ A(Y_1, \dots, Y_k)(\theta_t(p)) = A_q\big( d(\theta_t)_p (\theta_t^*Y_1)_p, \dots \big) = (\theta_t^*A)_p\big( (\theta_t^*Y_1)_p, \dots, (\theta_t^*Y_k)_p \big) . $$
Vế trái có đạo hàm $X_p(A(Y_1, \dots, Y_k))$ tại $t = 0$. Vế phải đa tuyến tính theo $k + 1$ đối số phụ thuộc vào $t$. Đạo hàm của nó là $(\mathcal{L}_X A)_p(Y_1, \dots, Y_k) + \sum_i A_p(\dots, (\mathcal{L}_X Y_i)_p, \dots)$. Theo @thm:tlie-lie-bracket, $\mathcal{L}_X Y_i = [X, Y_i]$.
:::

Đọc từ phải sang trái, @eq:tlie-lie-formula tính $\mathcal{L}_X A$ chỉ bằng các móc:
$$ (\mathcal{L}_X A)(Y_1, \dots, Y_k) = X\big( A(Y_1, \dots, Y_k) \big) - \sum_{i=1}^k A(Y_1, \dots, [X, Y_i], \dots, Y_k) . $$
Mỗi vectơ tại $p$ là giá trị của một trường vectơ trơn, nhờ một hàm bướu như trong @sec:tlie-tensor-bundles. Vậy công thức này xác định $(\mathcal{L}_X A)_p$, và nhiều sách lấy nó làm định nghĩa. Với một trường đối vectơ, công thức có dạng $(\mathcal{L}_X \omega)(Y) = X(\omega(Y)) - \omega([X, Y])$.

::: proposition prop:tlie-lie-d (Đạo hàm Lie giao hoán với d) {lean="none: phát biểu dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Với một hàm trơn $f$ và một trường vectơ trơn $X$, ta có $\mathcal{L}_X(df) = d(\mathcal{L}_X f) = d(Xf)$. Nói riêng, trong một bản đồ, $\mathcal{L}_X(dx^i) = dX^i$.
:::

::: proof
Với mỗi trường trơn $Y$, @eq:tlie-lie-formula cho
$$ (\mathcal{L}_X df)(Y) = X(df(Y)) - df([X, Y]) = X(Yf) - \big( X(Yf) - Y(Xf) \big) = Y(Xf) = d(Xf)(Y) . $$
Vậy $\mathcal{L}_X df$ và $d(Xf)$ bằng nhau trên mỗi trường, và do đó trên mỗi vectơ. Với $f = x^i$ trên bản đồ, $Xx^i = X^i$.
:::

Còn một chứng minh thứ hai. Theo @eq:tlie-pullback-rules, $\theta_t^*(df) = d(f \circ \theta_t)$, và đạo hàm theo $t$ tại $0$ giao hoán với các đạo hàm trong bản đồ.

Quy tắc tích và @prop:tlie-lie-d cho lại công thức @eq:tlie-lie-2-tensor, lần này không cần khai triển dòng. Viết $A = \sum_{i, j} A_{ij} \, dx^i \otimes dx^j$. Theo các mục 1 và 2,
$$ \mathcal{L}_X A = \sum_{i, j} \Big( (XA_{ij}) \, dx^i \otimes dx^j + A_{ij} \, dX^i \otimes dx^j + A_{ij} \, dx^i \otimes dX^j \Big) . $$
Thay $dX^i = \sum_k (\partial X^i/\partial x^k) \, dx^k$ và gom hệ số của $dx^k \otimes dx^l$. Kết quả là $XA_{kl} + \sum_i A_{il} \, \partial_k X^i + \sum_j A_{kj} \, \partial_l X^j$, chính là @eq:tlie-lie-2-tensor.

## Tính đạo hàm Lie của một mêtric

Công thức và dòng cho hai cách tính $\mathcal{L}_X g$, và một chương trình có thể so sánh chúng.

::: algorithm alg:tlie-lie-derivative (Đạo hàm Lie của một mêtric)
Đầu vào: các thành phần $g_{ij}$ của một mêtric và một trường $X$ trong một bản đồ, dưới dạng các hàm của $\mathbf{x}$. Thêm một điểm $\mathbf{x}$, một bước $h$ cho các sai phân, và một thời gian $t$ cùng số bước $m$ cho dòng.

1. Công thức. Tính $\partial_k g_{ij}(\mathbf{x})$ và $\partial_i X^k(\mathbf{x})$ bằng sai phân trung tâm với bước $h$, và thay chúng vào @eq:tlie-lie-2-tensor.
2. Dòng. Với $s = t$ và $s = -t$: tính $\theta_s(\mathbf{x})$ và $\theta_s(\mathbf{x} \pm h\mathbf{e}_i)$ bằng @alg:vff-flow với $m$ bước; lập ma trận $J$ có các cột $(\theta_s(\mathbf{x} + h\mathbf{e}_i) - \theta_s(\mathbf{x} - h\mathbf{e}_i))/(2h)$; đặt $P_s = J^{\mathsf T} G(\theta_s(\mathbf{x})) J$. Trả về $(P_t - P_{-t})/(2t)$.

Đầu ra: hai xấp xỉ của ma trận của $(\mathcal{L}_X g)(\mathbf{x})$. Xấp xỉ thứ nhất có sai số $O(h^2)$, và xấp xỉ thứ hai có sai số $O(t^2 + h^2/t)$, cộng với sai số của dòng.
:::

```go file=examples/G4/metric/metric.go region=lie
// partial returns the derivative of the function f along the i-th coordinate at x, by a central difference with the
// step h.
func partial(f func(x []float64) float64, x []float64, i int, h float64) float64 {
    xp := append([]float64(nil), x...)
    xm := append([]float64(nil), x...)
    xp[i] += h
    xm[i] -= h
    return (f(xp) - f(xm)) / (2 * h)
}

// LieFormula returns the matrix of L_X g at x from the formula
// (L_X g)_ij = X^k d_k g_ij + g_kj d_i X^k + g_ik d_j X^k,
// with the derivatives of g and X by central differences with the step h.
func LieFormula(g Metric, X flow.Field, x []float64, h float64) [][]float64 {
    n := len(x)
    G, V := g(x), X(x)
    dX := make([][]float64, n) // dX[k][i] = d_i X^k
    for k := 0; k < n; k++ {
        dX[k] = make([]float64, n)
        for i := 0; i < n; i++ {
            dX[k][i] = partial(func(y []float64) float64 { return X(y)[k] }, x, i, h)
        }
    }
    L := make([][]float64, n)
    for i := 0; i < n; i++ {
        L[i] = make([]float64, n)
        for j := 0; j < n; j++ {
            s := 0.0
            for k := 0; k < n; k++ {
                s += V[k] * partial(func(y []float64) float64 { return g(y)[i][j] }, x, k, h)
                s += G[k][j]*dX[k][i] + G[i][k]*dX[k][j]
            }
            L[i][j] = s
        }
    }
    return L
}

// Pullback returns the matrix of (theta_t^* g)_x = J^T g(theta_t(x)) J, where theta_t is the flow of X computed by
// flow.Flow with m steps and J is its Jacobian matrix at x by central differences with the step h.
func Pullback(g Metric, X flow.Field, x []float64, t, h float64, m int) [][]float64 {
    n := len(x)
    J := make([][]float64, n) // J[k][i] = d_i theta^k
    for k := range J {
        J[k] = make([]float64, n)
    }
    for i := 0; i < n; i++ {
        xp := append([]float64(nil), x...)
        xm := append([]float64(nil), x...)
        xp[i] += h
        xm[i] -= h
        p, q := flow.Flow(X, xp, t, m), flow.Flow(X, xm, t, m)
        for k := 0; k < n; k++ {
            J[k][i] = (p[k] - q[k]) / (2 * h)
        }
    }
    G := g(flow.Flow(X, x, t, m))
    P := make([][]float64, n)
    for i := 0; i < n; i++ {
        P[i] = make([]float64, n)
        for j := 0; j < n; j++ {
            s := 0.0
            for k := 0; k < n; k++ {
                for l := 0; l < n; l++ {
                    s += J[k][i] * G[k][l] * J[l][j]
                }
            }
            P[i][j] = s
        }
    }
    return P
}

// LieFlow returns the matrix of L_X g at x from the flow: the central difference
// (theta_t^* g - theta_{-t}^* g) / (2t), which differs from L_X g by O(t^2).
func LieFlow(g Metric, X flow.Field, x []float64, t, h float64, m int) [][]float64 {
    P, Q := Pullback(g, X, x, t, h, m), Pullback(g, X, x, -t, h, m)
    L := make([][]float64, len(x))
    for i := range L {
        L[i] = make([]float64, len(x))
        for j := range L {
            L[i][j] = (P[i][j] - Q[i][j]) / (2 * t)
        }
    }
    return L
}
```

Gói `examples/G4/flow` của Chương 5 cung cấp dòng. Các phép thử kiểm tra các trường quay $L_x$, $L_y$ và $L_z$ của $S^2$ trong bản đồ chiếu nổi, đó là $uv \, \partial_u + \frac{1}{2}(1 - u^2 + v^2) \, \partial_v$, $\frac{1}{2}(v^2 - u^2 - 1) \, \partial_u - uv \, \partial_v$ và $-v \, \partial_u + u \, \partial_v$. Trên một lưới của $[-2, 2]^2$, phần tử lớn nhất của $\mathcal{L}_X g$ vào khoảng $3 \times 10^{-10}$ theo công thức và $2 \times 10^{-8}$ theo dòng, với $X = L_x$. Với trường co giãn, cả hai cách đều cho giá trị $8(1 - u^2 - v^2)/D^3$ của @sec:tlie-lie-derivative, sai khác các sai số này. Trên xuyến tròn xoay, $\partial_u$ cho $0$, và $\partial_v$ cho $\mathcal{L}_{\partial_v} g = -2b\sin v \, (a + b\cos v) \, du^2$. Một phép thử cũng cho thấy cấp của phương pháp dòng: với $t = 0.1$, $0.05$ và $0.025$, các sai số vào khoảng $0.13$, $0.034$ và $0.0085$, nên chúng giảm theo hệ số $4$.

## Các trường tensor bất biến

Đạo hàm Lie là đạo hàm của $\theta_t^*A$ tại $t = 0$. Luật nhóm của dòng cho đạo hàm tại mọi thời điểm.

::: lemma lem:tlie-flow-derivative (Đạo hàm dọc theo dòng) {lean="none: phát biểu dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Cho $A$ là một trường tensor hiệp biến trơn và $X$ là một trường vectơ trơn với dòng $\theta \colon \mathcal{D} \to M$. Với $(t, p) \in \mathcal{D}$,
$$ \frac{d}{dt} (\theta_t^* A)_p = \big( \theta_t^* (\mathcal{L}_X A) \big)_p . $$ {#eq:tlie-flow-derivative}
:::

::: proof
Đặt $q = \theta_t(p)$. Với $s$ nhỏ, $\theta_{t + s} = \theta_s \circ \theta_t$ gần $p$ theo luật nhóm, nên $\theta_{t + s}^* = \theta_t^* \theta_s^*$, và
$$ (\theta_{t + s}^* A)_p(v_1, \dots, v_k) = (\theta_s^* A)_q\big( d(\theta_t)_p v_1, \dots, d(\theta_t)_p v_k \big) . $$
Ánh xạ $B \mapsto B(d(\theta_t)_p \, \cdot, \dots)$ từ $T^k(T_q^*M)$ đến $T^k(T_p^*M)$ là tuyến tính và không phụ thuộc vào $s$. Vậy đạo hàm theo $s$ tại $0$ là $(\mathcal{L}_X A)_q(d(\theta_t)_p v_1, \dots) = (\theta_t^*(\mathcal{L}_X A))_p(v_1, \dots, v_k)$.
:::

Một trường tensor $A$ là bất biến dưới dòng của $X$ khi $\theta_t^* A = A$ trên miền xác định của $\theta_t$, với mọi $t$.

::: theorem thm:tlie-invariance (Các trường tensor bất biến) {lean="none: phát biểu dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Cho $X$ là một trường vectơ trơn và $A$ là một trường tensor hiệp biến trơn trên $M$. Khi đó $A$ bất biến dưới dòng của $X$ khi và chỉ khi $\mathcal{L}_X A = 0$.
:::

::: proof
Nếu $\theta_t^*A = A$ với mọi $t$ thì đạo hàm tại $t = 0$ bằng $0$. Ngược lại, giả sử $\mathcal{L}_X A = 0$, và cố định $p$. Các thời điểm $t$ với $(t, p) \in \mathcal{D}$ tạo thành một khoảng mở $J$ chứa $0$. Theo @eq:tlie-flow-derivative, đường cong $t \mapsto (\theta_t^* A)_p$ trong không gian vectơ $T^k(T_p^*M)$ có đạo hàm $0$ trên $J$. Vậy nó là hằng, và $(\theta_t^* A)_p = (\theta_0^* A)_p = A_p$.
:::

Cùng chứng minh đó áp dụng được cho các trường vectơ, với $\mathcal{L}_X Y = [X, Y]$. Một trường $Y$ bất biến dưới dòng của $X$ khi và chỉ khi $[X, Y] = 0$, đó là @thm:vff-commuting-flows dưới một dạng khác. Với một hàm, định lý nói rằng $f$ là hằng dọc theo các đường cong tích phân của $X$ khi và chỉ khi $Xf = 0$. Với một mêtric $g$, định lý nói rằng dòng gồm các phép đẳng cự khi và chỉ khi $\mathcal{L}_X g = 0$. Các trường này là chủ đề của mục tiếp theo.

::: check chk:tlie-formulas
1. Dùng quy tắc tích để tính $\mathcal{L}_X(x \, dy)$ với trường quay $X = -y \, \partial_x + x \, \partial_y$ trên $\mathbb{R}^2$.
2. Giả sử $Xf = 0$. Chứng minh rằng $\mathcal{L}_X(df) = 0$. Chiều đảo có đúng không?
3. Dùng @eq:tlie-lie-2-tensor để tính $\mathcal{L}_X(dx^2 + dy^2)$ với $X = x \, \partial_x$ trên $\mathbb{R}^2$. Dòng của $X$ có gồm các phép đẳng cự không?
:::
