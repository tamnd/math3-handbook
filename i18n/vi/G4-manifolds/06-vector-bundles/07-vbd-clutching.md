---
title: Phép dán
source: content/G4-manifolds/06-vector-bundles/07-vbd-clutching.md
source_hash: "1216a5bd"
translator: agent
reviewed_by: ""
---

Mặt cầu $S^2$ là hai đĩa dán với nhau dọc theo xích đạo. Một phân thớ trên mỗi đĩa là một tích, và cả phân thớ được xác định bởi cách dán hai tích đó dọc theo xích đạo. Cách dán là một vòng ma trận. Mục này đọc phân thớ tiếp xúc $TS^2$ theo cách đó, và chứng minh @thm:vbd-ts2-nontrivial.

## Phân thớ từ các vòng ma trận

Dùng các bản đồ chiếu nổi $\varphi_N$ trên $S^2 \setminus \{ N \}$ và $\varphi_S$ trên $S^2 \setminus \{ S \}$ của @eq:smf-stereographic. Phần giao $S^2 \setminus \{ N, S \}$ của chúng là một bản sao của $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ trong tọa độ $\mathbf{u} = \varphi_N(p)$, và xích đạo là đường tròn $\lVert \mathbf{u} \rVert = 1$, trên đó $\varphi_S = \varphi_N$ theo @eq:smf-inversion. Ta viết các điểm của $S^1$ dưới dạng $\mathbf{u} = (\cos\theta, \sin\theta)$.

::: definition def:vbd-clutching (Hàm dán)
Một **hàm dán** là một ánh xạ trơn $c \colon S^1 \to \mathrm{GL}(k, \mathbb{R})$. Phân thớ $E_c$ trên $S^2$ là phân thớ của @thm:vbd-cocycle ứng với phủ $S^2 \setminus \{ N \}$, $S^2 \setminus \{ S \}$ và hàm chuyển
$$ g_{SN}(p) = c\Big( \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert} \Big) , \qquad \mathbf{u} = \varphi_N(p) \ne \mathbf{0} . $$ {#eq:vbd-clutching}
Ngược lại, nếu $E$ là một phân thớ hạng $k$ trên $S^2$ với các tầm thường hóa địa phương trên $S^2 \setminus \{ N \}$ và $S^2 \setminus \{ S \}$, thì hàm dán của $E$ là hàm chuyển $g_{SN}$ của nó trên xích đạo.
:::

Với hai tập, điều kiện đối chu trình chỉ đòi hỏi $g_{NS} = g_{SN}^{-1}$, nên mỗi ánh xạ trơn $c$ cho một phân thớ. Vòng hằng $c = I$ cho phân thớ tầm thường. Với $k = 2$, các vòng $R_m(\theta)$, tức phép quay một góc $m\theta$ với một số nguyên $m$, cho các phân thớ $E_{R_m}$ hạng $2$. Với phân thớ tiếp xúc cùng các tầm thường hóa tọa độ, @eq:vbd-ts2-transition cho hàm dán
$$ c_{TS^2}(\theta) = I - 2\mathbf{u}\mathbf{u}^{\mathsf T} = \begin{pmatrix} -\cos 2\theta & -\sin 2\theta \\ -\sin 2\theta & \cos 2\theta \end{pmatrix} . $$ {#eq:vbd-ts2-clutching}
Đây là phép phản xạ qua đường thẳng trực giao với $\mathbf{u}$. Trên đường tròn $\lVert \mathbf{u} \rVert = r$, hàm chuyển bằng $r^{-2}$ nhân với cùng ma trận đó.

## Số vòng quấn của một vòng ma trận

Với một vòng $A \colon [0, 2\pi] \to \mathrm{GL}(2, \mathbb{R})$ có $A(0) = A(2\pi)$, cột thứ nhất $A(\theta)\mathbf{e}_1$ không bao giờ bằng $\mathbf{0}$. Do đó nó là một đường cong đóng trong $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$. Ta gọi [[winding-number|số vòng quấn]] của nó quanh $\mathbf{0}$ là số vòng quấn $w(A)$ của vòng. Định thức của $A(\theta)$ không bao giờ bằng $0$, nên nó giữ nguyên một dấu dọc theo vòng.

::: example ex:vbd-winding-examples (Ba số vòng quấn)
1. Vòng các phép quay $R_m$ có cột thứ nhất $(\cos m\theta, \sin m\theta)$, nên $w(R_m) = m$, và $\det R_m = 1$.
2. Cột thứ nhất của @eq:vbd-ts2-clutching là $(-\cos 2\theta, -\sin 2\theta)$, tức điểm ứng với góc $2\theta + \pi$. Nó đi hai vòng quanh gốc tọa độ, nên $w(c_{TS^2}) = 2$, và $\det c_{TS^2} = -1$.
3. Một vòng hằng có số vòng quấn $0$.
:::

::: lemma lem:vbd-winding-homotopy (Biến dạng giữ nguyên số vòng quấn)
Cho $A_s(\theta)$, với $0 \le s \le 1$ và $0 \le \theta \le 2\pi$, là các ma trận $2 \times 2$ khả nghịch với $A_s(0) = A_s(2\pi)$, sao cho $A_s(\theta)$ và $\partial_\theta A_s(\theta)$ liên tục theo $(s, \theta)$. Khi đó $w(A_s)$ không phụ thuộc vào $s$.
:::

::: proof
Đặt $\boldsymbol{\gamma}_s(\theta) = A_s(\theta)\mathbf{e}_1 = (x, y)$. Theo @eq:li-winding,
$$ w(A_s) = \frac{1}{2\pi} \int_0^{2\pi} \frac{x \, \partial_\theta y - y \, \partial_\theta x}{x^2 + y^2} \, d\theta . $$
Hàm dưới dấu tích phân liên tục trên hình chữ nhật compact $[0, 1] \times [0, 2\pi]$, vì mẫu số không bao giờ bằng $0$. Do đó nó liên tục đều, và tích phân là một hàm liên tục theo $s$. Theo @thm:winding-integer, hàm này nhận giá trị nguyên. Một hàm liên tục từ $[0, 1]$ vào $\mathbb{Z}$ là hằng, theo định lý giá trị trung gian.
:::

::: proposition prop:vbd-clutching-degree (Hàm dán của TS^2 quay hai vòng)
Hàm dán @eq:vbd-ts2-clutching của $TS^2$ có số vòng quấn $2$ và định thức $-1$. Trên mỗi đường tròn $\lVert \mathbf{u} \rVert = r$, hàm chuyển $g_{SN}$ cũng có số vòng quấn $2$.
:::

::: proof
Phần đầu là @ex:vbd-winding-examples. Trên đường tròn bán kính $r$, ma trận là $r^{-2} c_{TS^2}(\theta)$, và thừa số dương không làm thay đổi góc của cột thứ nhất.
:::

@fig:vbd-clutching cho thấy hai bán cầu cùng các khung tọa độ của chúng, và cột thứ nhất của $c_{TS^2}$ khi nó quay hai vòng.

::: figure fig:vbd-clutching {fig=g4-vbd-clutching width=1.0}
(a) Mặt cầu với vectơ tọa độ $\partial/\partial u^1$ của $\varphi_N$ (xanh lam) và của $\varphi_S$ (cam) tại mười hai điểm trên xích đạo. Hai khung được dán bởi @eq:vbd-ts2-clutching. (b) Cột thứ nhất của $c_{TS^2}(\theta)$, vẽ tại điểm $(\cos\theta, \sin\theta)$ với mười hai giá trị của $\theta$. Nó quay hai vòng khi điểm đi một vòng.
:::

Máy tính đọc số vòng quấn từ các mẫu. Bước góc từ một mẫu sang mẫu kế tiếp được lấy trong $(-\pi, \pi]$, và các bước được cộng lại.

::: algorithm alg:vbd-clutching (Số vòng quấn của một vòng ma trận)
Đầu vào: một vòng $A$ gồm các ma trận $2 \times 2$ khả nghịch, và số mẫu $n$.

1. Với $j = 0, 1, \dots, n$, đặt $\theta_j = 2\pi j / n$ và gọi $\mathbf{a}_j$ là cột thứ nhất của $A(\theta_j)$. Kiểm tra rằng $\det A(\theta_j)$ cùng dấu với $\det A(0)$.
2. Với $j = 1, \dots, n$, gọi $\delta_j$ là góc từ $\mathbf{a}_{j-1}$ đến $\mathbf{a}_j$ trong $(-\pi, \pi]$, tính bằng $\operatorname{atan2}$ của tích có hướng và tích vô hướng.

Đầu ra: $w = \frac{1}{2\pi} \sum_j \delta_j$, và dấu của định thức.
:::

```go file=examples/G4/bundle/bundle.go region=clutching
// Loop is a loop of invertible 2 by 2 matrices, a map of the angle t in [0, 2 pi] with Loop(2 pi) = Loop(0).
type Loop func(t float64) Mat2

// Det returns the determinant of A.
func Det(A Mat2) float64 { return A[0][0]*A[1][1] - A[0][1]*A[1][0] }

// ErrDet reports a loop whose determinant is 0 or changes its sign at a sample point.
var ErrDet = errors.New("bundle: the determinant vanishes or changes its sign along the loop")

// Winding returns the winding number of the loop A, sampled at the n angles 2 pi k/n, and the sign of its
// determinant. The determinant must keep one sign, so the loop stays in one of the two parts of GL(2, R). The winding
// number is the sum of the angle steps of the first column, each step taken in (-pi, pi], divided by 2 pi. It is
// correct when each true step is less than pi in size, which holds for n large enough.
func Winding(A Loop, n int) (w float64, sign int, err error) {
    col := func(t float64) Vec2 { M := A(t); return Vec2{M[0][0], M[1][0]} }
    d0 := Det(A(0))
    if d0 == 0 {
        return 0, 0, ErrDet
    }
    sum := 0.0
    prev := col(0)
    for k := 1; k <= n; k++ {
        t := 2 * math.Pi * float64(k) / float64(n)
        if Det(A(t))*d0 <= 0 {
            return 0, 0, ErrDet
        }
        c := col(t)
        sum += math.Atan2(prev[0]*c[1]-prev[1]*c[0], prev[0]*c[0]+prev[1]*c[1])
        prev = c
    }
    sign = 1
    if d0 < 0 {
        sign = -1
    }
    return sum / (2 * math.Pi), sign, nil
}

// TS2Clutching is the clutching map of TS^2 for the stereographic charts: the transition from North to South on the
// circle |u| = r, at the angle t. On the equator r = 1 it is the reflection I - 2 u u^T.
func TS2Clutching(r float64) Loop {
    return func(t float64) Mat2 { return InversionJacobian(Vec2{r * math.Cos(t), r * math.Sin(t)}) }
}

// Rotation returns the loop of rotations by the angle k t.
func Rotation(k float64) Loop {
    return func(t float64) Mat2 {
        c, s := math.Cos(k*t), math.Sin(k*t)
        return Mat2{{c, -s}, {s, c}}
    }
}
```

Phép thử `TestWinding` tìm được $w = 2.000000000000$ với dấu định thức $-1$ cho hàm chuyển trên các đường tròn $r = 0.3$, $1$ và $2.5$, với $n = 100$. Phương pháp cho kết quả đúng khi mỗi bước góc thật nhỏ hơn $\pi$. Với $n = 3$, các bước thật của $c_{TS^2}$ là $4\pi/3$, mỗi bước được đọc thành $-2\pi/3$, và đầu ra là $-1$. Với $n = 5$ và $n = 8$, đầu ra lại là $2$ (@exr:vbd-compute).

## Phân thớ tiếp xúc của S^2 không tầm thường

Bây giờ ta chứng minh @thm:vbd-ts2-nontrivial. Giả sử $X_1, X_2$ là một khung toàn cục của $TS^2$. Trên $S^2 \setminus \{ N \}$, viết $X_j = \sum_i a_{ij} \, \partial/\partial u^i$ trong các tọa độ của $\varphi_N$. Điều này cho một ánh xạ trơn $a \colon S^2 \setminus \{ N \} \to \mathrm{GL}(2, \mathbb{R})$, nhận giá trị trong $\mathrm{GL}(2, \mathbb{R})$ vì $X_1, X_2$ là một cơ sở. Tương tự, các tọa độ của $\varphi_S$ cho một ánh xạ trơn $b \colon S^2 \setminus \{ S \} \to \mathrm{GL}(2, \mathbb{R})$. Trên phần giao, các cột của $b$ là các cột của $a$ được biến đổi bởi $g_{SN}$, nên $b = g_{SN} \, a$, và
$$ g_{SN}(p) = b(p) \, a(p)^{-1} , \qquad p \in S^2 \setminus \{ N, S \} . $$ {#eq:vbd-frame-split}
Bây giờ ta co xích đạo về các cực. Với $0 \le s \le 1$, đặt
$$ A_s(\theta) = b\big( \varphi_S^{-1}((1 - s)\mathbf{u}) \big) \, a\big( \varphi_N^{-1}((1 - s)\mathbf{u}) \big)^{-1} , \qquad \mathbf{u} = (\cos\theta, \sin\theta) . $$
Điểm $\varphi_S^{-1}((1 - s)\mathbf{u})$ di chuyển từ xích đạo đến $N$, nơi $b$ xác định, và $\varphi_N^{-1}((1 - s)\mathbf{u})$ di chuyển đến $S$, nơi $a$ xác định. Do đó $A_s(\theta)$ khả nghịch và trơn theo $(s, \theta)$. Tại $s = 0$, cả hai điểm đều là điểm $\mathbf{u}$ của xích đạo, và $A_0 = c_{TS^2}$ theo @eq:vbd-frame-split. Tại $s = 1$, vòng $A_1(\theta) = b(N) \, a(S)^{-1}$ là hằng. Theo @lem:vbd-winding-homotopy, $w(c_{TS^2}) = w(A_1) = 0$. Điều này mâu thuẫn với @prop:vbd-clutching-degree, nên không có khung toàn cục nào.

Lập luận này còn cho thấy nhiều hơn. Nếu một phân thớ trên $S^2$ với các tầm thường hóa trên hai chỏm là tầm thường, thì hàm dán của nó có thể biến dạng về một vòng hằng, và số vòng quấn của nó bằng $0$. Do đó $E_{R_m}$ không tầm thường khi $m \ne 0$. Người ta có thể chứng minh rằng các lớp đẳng cấu của các phân thớ có định hướng hạng $2$ trên $S^2$ tương ứng với các số nguyên, thông qua số vòng quấn của một hàm dán có định thức dương [@steenrod1951]. Nếu ta thay bản đồ $\varphi_S$ bằng cách hợp với phép phản xạ $(u^1, u^2) \mapsto (u^1, -u^2)$, thì hàm dán của $TS^2$ trở thành một vòng các phép quay với số vòng quấn $-2$ (@exr:vbd-clutching-ts2). Con số $2$, sai khác một dấu do các bản đồ quyết định, không phải là ngẫu nhiên: nó là đặc trưng Euler của $S^2$, mà Chương 10 sẽ gặp lại.

## Phân thớ đường thẳng trên đường tròn

Đường tròn là hai cung dán với nhau tại hai chỗ, và một phân thớ đường thẳng trên nó được xác định bởi hai dấu. Định lý tiếp theo nói rằng chỉ có hai phân thớ đường thẳng trên $S^1$.

::: theorem thm:vbd-line-bundles-circle (Phân thớ đường thẳng trên đường tròn)
Mỗi phân thớ đường thẳng trơn trên $S^1$ đẳng cấu với mặt trụ $E_0$ hoặc với dải Möbius $E_1$, và không đẳng cấu với cả hai.
:::

::: proof
Cho $L$ là một phân thớ đường thẳng trên $S^1$. Mỗi điểm có một lân cận mà trên đó $L$ tầm thường. Cố định $\eta = 0.1$. Do tính compact, với $m \ge 3$ đủ lớn, $L$ tầm thường trên mỗi cung mở $I_j$ gồm các góc nằm giữa $(2\pi(j - 1) - \eta)/m$ và $(2\pi j + \eta)/m$, với $j = 1, \dots, m$. Khi đó $I_j$ chỉ giao với $I_{j-1}$ và $I_{j+1}$, với các chỉ số lấy theo modulo $m$, và mỗi phần giao $I_j \cap I_{j+1}$ là một cung ngắn, nên liên thông. Cố định các tầm thường hóa địa phương $\Phi_j$ trên $I_j$.

Hàm chuyển $g_{j, j+1}$ là một hàm liên tục trên cung liên thông $I_j \cap I_{j+1}$ và không triệt tiêu tại điểm nào, nên nó có một dấu không đổi $\epsilon_j$. Đặt $\epsilon(L) = \epsilon_1 \cdots \epsilon_m$. Mỗi tầm thường hóa khác trên $I_j$ có dạng $\lambda_j \Phi_j$, trong đó $\lambda_j$ không triệt tiêu tại điểm nào trên cung $I_j$, nên có dấu không đổi. Các hàm chuyển mới là $\lambda_j g_{j, j+1} / \lambda_{j+1}$. Mỗi $\lambda_j$ xuất hiện hai lần trong tích, nên $\epsilon(L)$ không phụ thuộc vào các tầm thường hóa. Một đẳng cấu $L \to L'$ chuyển các tầm thường hóa của $L'$ thành các tầm thường hóa của $L$ với cùng các hàm chuyển, nên $\epsilon(L) = \epsilon(L')$.

Giả sử $\epsilon(L) = 1$. Đổi dấu $\Phi_2$ nếu $\epsilon_1 = -1$, rồi đổi dấu $\Phi_3$ nếu giá trị mới $\epsilon_2 = -1$, và cứ thế cho đến $\Phi_m$. Khi đó $\epsilon_1 = \dots = \epsilon_{m-1} = 1$, và $\epsilon_m = \epsilon(L) = 1$. Bây giờ mọi hàm chuyển đều dương. Đặt $\sigma_j = \Phi_j^{-1}(\cdot, 1)$ trên $I_j$, và cho $\psi_j$ là một phân hoạch đơn vị trơn trên $S^1$ với $\operatorname{supp} \psi_j \subseteq I_j$, theo @thm:pou-partition-exists. Lát cắt $s = \sum_j \psi_j \sigma_j$ trơn. Tại một điểm $p \in I_l$, giá trị của nó trong tầm thường hóa $\Phi_l$ là $\sum_j \psi_j(p) \, g_{lj}(p)$, một tổng lấy trên các $j$ có $p \in I_j$. Mỗi $g_{lj}(p)$ đều dương và các $\psi_j(p)$ không âm với tổng bằng $1$, nên giá trị này dương. Do đó $s$ không triệt tiêu tại điểm nào, và $L$ tầm thường theo @thm:vbd-frame-trivial.

Với dải Möbius, lấy $\Phi_j$ từ @eq:vbd-mobius-chart với các góc của $I_j$ trong khoảng ở trên. Trên $I_j \cap I_{j+1}$ với $j < m$, cả hai dùng cùng một góc, nên $g_{j, j+1} = 1$. Trên $I_m \cap I_1$, góc của $\Phi_1$ bằng góc của $\Phi_m$ trừ $2\pi$, và như trong chứng minh của @prop:vbd-mobius, $g_{m, 1} = -1$. Vậy $\epsilon(E_1) = -1$, trong khi $\epsilon(E_0) = 1$, và hai phân thớ không đẳng cấu.

Giả sử $\epsilon(L) = -1$. Phân thớ $\mathrm{Hom}(E_1, L)$ có các hàm chuyển $g^L_{j, j+1} / g^{E_1}_{j, j+1}$, theo @sec:vbd-constructions, với các dấu $\epsilon_j(L) \, \epsilon_j(E_1)$. Tích của chúng là $(-1)(-1) = 1$, nên $\mathrm{Hom}(E_1, L)$ tầm thường, và nó có một lát cắt $F$ không triệt tiêu tại điểm nào. Khi đó $F$ là một đồng cấu phân thớ $E_1 \to L$ là đẳng cấu trên mỗi thớ, nên là một đẳng cấu theo @lem:vbd-fibrewise-iso.
:::

Vậy tích dấu $\epsilon(L)$ là một bất biến đầy đủ của các phân thớ đường thẳng trên đường tròn. Tích tensor của các phân thớ đường thẳng nhân các tích dấu với nhau, vì các hàm chuyển nhân với nhau. Do đó ta lại có $E_1 \otimes E_1 \cong E_0$, và các phân thớ đường thẳng trên $S^1$ tạo thành một nhóm hai phần tử với phép toán $\otimes$. Chương 9 sẽ gặp lại dấu này, dưới dạng tính định hướng được của một phân thớ.

::: check chk:vbd-clutching
1. Số vòng quấn của vòng $\theta \mapsto \operatorname{diag}(e^{\cos\theta}, 1) \, R_3(\theta)$ là bao nhiêu?
2. Tìm $\epsilon(L)$ của phân thớ đường thẳng trên $S^1$ với phủ gồm ba cung và các dấu chuyển $\epsilon_1 = -1$, $\epsilon_2 = -1$, $\epsilon_3 = 1$. Đó là phân thớ nào?
3. Chứng minh rằng $w(R_m R_l) = m + l$ với các vòng phép quay.
:::
