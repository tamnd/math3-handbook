---
title: "Một lược đồ giữ được nguyên lý cực đại"
source: content/N11-elliptic-equations/10-krylov-safonov/08-eks-computing.md
source_hash: "7fb706bb"
translator: agent
reviewed_by: ""
---

## Các trọng số không âm

Lấy $n = 2$ và $h = \frac1N$. Ta muốn giải $-A : D^2 u = f$ trên một lưới có bước $h$. Sai phân cấp hai theo hướng của một vectơ $e$ có các tọa độ nguyên là
$$ \delta_e^2 u(x) = u(x + he) - 2u(x) + u(x - he) . $$
Với $u$ trơn, nó gần bằng $h^2 \, D^2 u(x) e \cdot e$. Vậy nếu $A = \sum_e w_e \, e \otimes e$, thì
$$ L_h u(x) = - \frac{1}{h^2} \sum_e w_e(x) \, \delta_e^2 u(x) $$ {#eq:eks-scheme}
gần bằng $-A : D^2 u$. Trong ma trận của $L_h$, các phần tử nằm ngoài đường chéo là $-\frac{w_e}{h^2}$. Theo @prop:emx-discrete, nguyên lý cực đại rời rạc đúng nếu mọi $w_e \ge 0$. Một lược đồ @eq:eks-scheme với $w_e \ge 0$ là một **lược đồ đơn điệu**: giá trị tại $x$ là một hàm tăng của các giá trị tại các điểm kề với $x$.

Với một ma trận không phải là ma trận đường chéo, các hướng $e_1$ và $e_2$ là không đủ. Lựa chọn tiếp theo dùng tám điểm gần nhất, với bốn hướng
$$ (1, 0) , \quad (0, 1) , \quad (1, 1) , \quad (1, -1) . $$

::: proposition prop:eks-nine-points (Những ma trận nào dùng được chín điểm)
1. Một ma trận đối xứng $A$ kích thước $2 \times 2$ có một biểu diễn $A = \sum_e w_e \, e \otimes e$ với bốn hướng này và với mọi $w_e \ge 0$ khi và chỉ khi
$$ a_{11} \ge |a_{12}| \quad \text{và} \quad a_{22} \ge |a_{12}| . $$ {#eq:eks-dominant}
Khi đó $a_{11} - |a_{12}|$, $a_{22} - |a_{12}|$, $\max(a_{12}, 0)$ và $\max(-a_{12}, 0)$ là các trọng số như vậy.
2. Giả sử $\kappa \ge 1$. Mọi ma trận có các giá trị riêng $1$ và $\kappa$ đều thỏa mãn @eq:eks-dominant khi và chỉ khi $\kappa \le 3 + 2 \sqrt2 = 5.828$.
:::

::: proof
*Phần 1.* Gọi các trọng số là $w_1, \dots, w_4$ theo thứ tự của các hướng. Phương trình $A = \sum_e w_e \, e \otimes e$ nói rằng
$$ a_{11} = w_1 + w_3 + w_4 , \qquad a_{22} = w_2 + w_3 + w_4 , \qquad a_{12} = w_3 - w_4 . $$
Nếu mọi $w_e \ge 0$, thì $|a_{12}| \le w_3 + w_4$, và số này không vượt quá $a_{11}$ và không vượt quá $a_{22}$. Ngược lại, các trọng số trong mệnh đề thỏa mãn ba phương trình trên.

*Phần 2.* Nếu trục ứng với $\kappa$ có góc $\theta$, thì $a_{11} = \frac{\kappa + 1}{2} + \frac{\kappa - 1}{2} \cos 2 \theta$ và $a_{12} = \frac{\kappa - 1}{2} \sin 2 \theta$. Với $a_{22}$, dấu của côsin đổi. Giá trị lớn nhất của $|\sin 2\theta| - \cos 2\theta$ trên mọi $\theta$ là $\sqrt2$. Vậy @eq:eks-dominant đúng với mọi $\theta$ khi và chỉ khi $\kappa + 1 \ge \sqrt2 \, (\kappa - 1)$. Điều này nói rằng $\kappa \le \frac{\sqrt2 + 1}{\sqrt2 - 1} = (1 + \sqrt2)^2$.
:::

::: example ex:eks-hundred (Các giá trị riêng 1 và 100)
Lấy $A$ có giá trị riêng $100$ theo hướng $(2, 1)$ và $1$ theo hướng vuông góc với nó. Khi đó
$$ A = I + \tfrac{99}{5} \, (2, 1) \otimes (2, 1) = \begin{pmatrix} 80.2 & 39.6 \\ 39.6 & 20.8 \end{pmatrix} . $$
Ở đây $a_{22} < a_{12}$. Công thức của mệnh đề cho các trọng số $40.6$, $-18.8$, $39.6$ và $0$. Điều gì xảy ra nếu ta dùng chúng? Lấy một điểm trong duy nhất với $f = 0$, giá trị biên $1$ ở phía trên và phía dưới nó, và $0$ tại các điểm kề còn lại. Lược đồ cho $u = \frac{-18.8}{61.4} = -0.306$. Một xác suất hay một nhiệt độ sẽ là số âm. Theo phần 1, không cách chọn trọng số nào khác trên chín điểm khắc phục được điều này. Nhưng chính công thức thứ nhất của $A$ đã là một biểu diễn: các trọng số $1$, $1$ và $19.8$ theo các hướng $(1, 0)$, $(0, 1)$ và $(2, 1)$. Các điểm kề theo hướng $(2, 1)$ ở xa hơn. Với trục $(1, 1)$ thì không có trở ngại gì: ma trận có các giá trị riêng $1$ và $100$ có $a_{11} = a_{22} = 50.5$ và $a_{12} = 49.5$.
:::

@fig:eks-stencil cho thấy khuôn này và hai khuôn khác.

::: figure fig:eks-stencil {fig=n11-eks-stencil width=0.95}
Các hướng và các trọng số của ba ma trận. (a) Ma trận đơn vị. (b) Ma trận có các hàng $(3, 2)$ và $(2, 3)$, với các giá trị riêng $1$ và $5$. (c) Ma trận của @ex:eks-hundred cần một điểm kề cách hai bước sang phải và một bước lên trên.
:::

Motzkin và Wasow chứng tỏ rằng có một khuôn đủ rộng dùng được cho mọi ma trận với các cận $a_0$ và $a_1$ cho trước [@motzkinwasow1952]. Độ rộng tăng theo $\frac{a_1}{a_0}$, và ở gần biên, các điểm kề ở xa cần được xử lý cẩn thận.

## Chương trình

::: algorithm alg:eks-scheme (Chín điểm và phép kiểm tra dấu)
Đầu vào: một số $N$, một ma trận $A(x)$ tại mỗi điểm trong của lưới trên hình vuông đơn vị, các hàm $f$ và $g$, và một dung sai. Đầu ra: nghiệm của $L_h u = f$ với $u = g$ trên biên, hoặc thông báo thất bại. Tại mỗi điểm trong, tính bốn trọng số của @prop:eks-nine-points. Nếu một trọng số âm, dừng lại và báo thất bại. Bắt đầu với $u = 0$ ở bên trong. Đi qua các điểm trong theo từng hàng, và thay $u(x)$ bằng
$$ \frac{h^2 f(x) + \sum_e w_e \, \big( u(x + he) + u(x - he) \big)}{2 \sum_e w_e} . $$
Lặp lại cho tới khi không giá trị nào thay đổi quá dung sai.
:::

```go file=examples/N11/nondivergence/nondivergence.go region=scheme
// Weights returns the weights of the nine-point scheme for m in the directions
// (1,0), (0,1), (1,1), (1,-1), and false if one of them is negative.
func Weights(m Matrix) (w [4]float64, ok bool) {
    d := math.Abs(m.A12)
    w = [4]float64{m.A11 - d, m.A22 - d, math.Max(m.A12, 0), math.Max(-m.A12, 0)}
    return w, w[0] >= 0 && w[1] >= 0
}

// Solve finds the solution of -a:D^2 u = f at the points (i/n, j/n) of the unit
// square, with u = g on the boundary, by sweeps until no value changes by more
// than tol. It returns false if a weight is negative.
func Solve(n int, a func(i, j int) Matrix, f, g func(i, j int) float64, tol float64) ([][]float64, bool) {
    u, w := make([][]float64, n+1), make([][][4]float64, n+1)
    for i := range u {
        u[i], w[i] = make([]float64, n+1), make([][4]float64, n+1)
        for j := range u[i] {
            if i == 0 || j == 0 || i == n || j == n {
                u[i][j] = g(i, j)
                continue
            }
            var ok bool
            if w[i][j], ok = Weights(a(i, j)); !ok {
                return nil, false
            }
        }
    }
    h2 := 1 / float64(n*n)
    for change := math.Inf(1); change > tol; {
        change = 0
        for i := 1; i < n; i++ {
            for j := 1; j < n; j++ {
                c := w[i][j]
                s := h2*f(i, j) + c[0]*(u[i+1][j]+u[i-1][j]) + c[1]*(u[i][j+1]+u[i][j-1]) +
                    c[2]*(u[i+1][j+1]+u[i-1][j-1]) + c[3]*(u[i+1][j-1]+u[i-1][j+1])
                v := s / (2 * (c[0] + c[1] + c[2] + c[3]))
                change = math.Max(change, math.Abs(v-u[i][j]))
                u[i][j] = v
            }
        }
    }
    return u, true
}
```

Mỗi bước thay một giá trị bằng một trung bình của các giá trị tại các điểm kề, và điều này giải thích tốc độ của thuật toán. Ở gần biên, các lượt quét ổn định nhanh, còn ở giữa thì thông tin từ biên cần khoảng $N^2$ lượt quét mới tới nơi. Với $N$ lớn, một phương pháp giải trực tiếp tốt hơn.

Nghiệm này tốt đến mức nào? Nếu $u$ trơn, thì tính đơn điệu biến một sai số nhỏ trong phương trình thành một sai số nhỏ của $u$, với một hằng số chỉ phụ thuộc vào $a_0$ và $a_1$.

::: proposition prop:eks-convergence (Sai số của lược đồ)
Đặt $U = (0, 1)^2$. Giả sử $A(x)$ thỏa mãn @eq:eks-dominant tại mỗi $x \in U$ và có các cận $a_0$ và $a_1$. Giả sử $u$ thuộc lớp $C^4$ trên $\bar U$ với $-A : D^2 u = f$, và gọi $D$ là giá trị tuyệt đối lớn nhất của một đạo hàm cấp bốn của $u$ theo một hướng có độ dài $1$. Nghiệm $u_h$ của @alg:eks-scheme khi tính chính xác và với dung sai $0$ thỏa mãn
$$ |u_h - u| \le \frac{a_1 D}{24 \, a_0} \, h^2 \qquad \text{tại mọi điểm lưới.} $$ {#eq:eks-convergence}
:::

::: proof
*Sai số trong phương trình.* Từ công thức Taylor trên đoạn thẳng từ $x - he$ đến $x + he$ ta được $|\delta_e^2 u - h^2 D^2 u \, e \cdot e| \le \frac{h^4}{12} |e|^4 D$. Ta có $|e|^2 \le 2$ và $\sum_e w_e |e|^2 = \operatorname{tr} A \le 2 a_1$. Vậy $|L_h u - f| \le \frac{h^2}{12} \cdot 2 \cdot 2 a_1 D = \frac{a_1 D}{3} h^2 = T$.

*Một hàm so sánh.* Các trọng số không cùng bằng $0$, vì $A \ne 0$. Nếu $w_e > 0$ tại $x$, ta có thể đi từ $x$ đến $x + he$. Với mỗi hướng trong bốn hướng, hoặc tọa độ thứ nhất tăng, hoặc nó giữ nguyên và tọa độ thứ hai tăng. Vậy sau hữu hạn bước đi ta tới biên, và @prop:emx-discrete áp dụng được. Đặt $\psi(x) = |x - (\frac12, \frac12)|^2$. Với một đa thức bậc $2$, các tỉ sai phân là chính xác, nên $L_h \psi = -2 \operatorname{tr} A \le -4 a_0$. Các hàm $W = \pm (u_h - u) + \frac{T}{4 a_0} \psi$ thỏa mãn $L_h W \le T - T = 0$, và trên biên $0 \le W \le \frac{T}{4 a_0} \cdot \frac12$. Vậy $W \le \frac{T}{8 a_0}$ khắp nơi, và đó là @eq:eks-convergence.
:::

Với $u = \sin(2x_1 + x_2) \, e^{x_2}$ và một ma trận có các giá trị riêng $1$ và $5$ mà trục của nó xoay theo $x$, các phép thử cho các sai số lớn nhất $0.00375$, $0.00091$ và $0.000226$ với $N = 8$, $16$ và $32$. Các tỉ số gần bằng $4$. Nếu $A$ thô, thì $u$ không thuộc lớp $C^4$, và mệnh đề không cho biết gì. Nguyên lý cực đại vẫn đúng, và @exr:eks-compute xem xét tính liên tục Hölder.

## Tìm tập tiếp xúc bằng máy tính

Chương trình thứ hai tìm tập tiếp xúc của một hàm trong mặt phẳng, theo nghĩa của @def:eks-contact. Khi số chiều là $1$, hàm lõm nhỏ nhất nằm phía trên các điểm của một đồ thị là cạnh trên của một bao lồi, và một lượt đi từ trái sang phải tìm được nó. Khi số chiều là $2$, ta dùng các độ dốc: với mỗi $p$ trong một danh sách, đặt $\beta(p) = \max_x (u(x) - p \cdot x)$. Mặt phẳng $\beta(p) + p \cdot x$ chạm vào đồ thị từ phía trên. Giá trị nhỏ nhất trên mọi $p$ trong danh sách là một hàm lõm nằm phía trên $u$, và những nơi nó bằng $u$, sai khác cỡ bước của danh sách, là các điểm tiếp xúc.

::: algorithm alg:eks-contact (Tập tiếp xúc trên và các độ dốc)
Đầu vào: các giá trị của $u$ trên một lưới và tại các điểm của biên, và hai danh sách các số $p_1$ và $p_2$. Đầu ra: hàm $E(x) = \min_p (\beta(p) + p \cdot x)$, và số các độ dốc $p$ mà giá trị lớn nhất $\beta(p)$ ở bên trong lớn hơn ở trên biên. Với mỗi $p_1$, trước hết tính $\max_{x_1} (u(x) - p_1 x_1)$ với mỗi $x_2$. Sau đó với mỗi $p_2$, việc tìm giá trị lớn nhất theo $x_2$ chỉ cần một lượt đi qua một cột.
:::

```go file=examples/N11/nondivergence/nondivergence.go region=contact
// Point is a point of the plane with the value of a function there.
type Point struct{ X, Y, U float64 }

// Contact takes the values u[i][j] at the points (xs[i], ys[j]), with NaN
// outside the domain, values on the boundary, and lists of slopes. It returns
// the smallest function env[i][j] >= u[i][j] that is a minimum of planes with
// these slopes, and the number of slopes for which the maximum of u(x) - p x is
// larger inside than on the boundary.
func Contact(xs, ys []float64, u [][]float64, edge []Point, ps, qs []float64) (env [][]float64, inner int) {
    env = make([][]float64, len(xs))
    for i := range env {
        env[i] = make([]float64, len(ys))
        for j := range env[i] {
            env[i][j] = math.Inf(1)
        }
    }
    row, low := make([]float64, len(ys)), make([]float64, len(ys))
    for _, p := range ps {
        for j := range ys { // the maximum over x for each y
            row[j], low[j] = math.Inf(-1), math.Inf(1)
            for i, x := range xs {
                if v := u[i][j] - p*x; v > row[j] {
                    row[j] = v
                }
            }
        }
        for _, q := range qs {
            in, out := math.Inf(-1), math.Inf(-1)
            for j, y := range ys {
                if v := row[j] - q*y; v > in {
                    in = v
                }
            }
            for _, e := range edge {
                if v := e.U - p*e.X - q*e.Y; v > out {
                    out = v
                }
            }
            if in > out {
                inner++
            }
            top := math.Max(in, out) // the plane top + p x + q y lies above u
            for j, y := range ys {
                if v := top + q*y; v < low[j] {
                    low[j] = v
                }
            }
        }
        for i, x := range xs {
            for j := range ys {
                env[i][j] = math.Min(env[i][j], low[j]+p*x)
            }
        }
    }
    return env, inner
}
```

Vòng lặp thứ nhất làm cho chương trình nhanh: $m$ giá trị của $p_1$ và $m$ giá trị của $p_2$ trên một lưới có $m^2$ điểm cần khoảng $m^3$ bước, chứ không phải $m^4$.

Nhờ đó ta có thể kiểm tra @sec:eks-abp bằng số. Với $u = 1 - |x|^2$ trên đĩa đơn vị, diện tích của tập các độ dốc được đếm là $12.485$, và giá trị chính xác là $4 \pi = 12.566$. Với hàm trong @fig:eks-slopes, diện tích của tập các độ dốc là $61.9$ và tích phân của $|\det D^2 u|$ trên tập tiếp xúc là $63.2$, trên một lưới gồm $200 \times 200$ ô. Chương trình tính ra rằng tập tiếp xúc chiếm $63$ phần trăm của đĩa. Tỉ lệ chính xác là $1 - \frac{1.2}{2.2 \sqrt2}$, khoảng $61$ phần trăm.

## Một bước ngẫu nhiên {#sec:eks-p4-link link=P4}

Phần này là tùy chọn, và nối chương này với P4 Quá trình ngẫu nhiên. Phần còn lại của cuốn sách không phụ thuộc vào nó.

Các trọng số cho các xác suất. Cho một điểm đi trên lưới. Từ $x$ nó bước đến $x + he$ hoặc đến $x - he$, mỗi bước với xác suất
$$ P(x, x \pm he) = \frac{w_e(x)}{2 S(x)} , \qquad S(x) = \sum_e w_e(x) . $$ {#eq:eks-walk}
Điểm dừng lại tại thời điểm đầu tiên $\tau$ mà nó ở trên biên. Với $A = I$, đó là bước ngẫu nhiên đơn giản. Phương trình $L_h u = f$ cũng chính là
$$ u(x) = \sum_y P(x, y) \, u(y) + \frac{h^2 f(x)}{2 S(x)} . $$
Với $f = 0$, điều này nói rằng $u$ điều hòa đối với bước ngẫu nhiên (@def:drift-harmonic). Với $f \ge 0$ và $g \ge 0$, @thm:drift-minimal-solution cho một công thức của nghiệm, dưới dạng kỳ vọng trên các đường đi xuất phát từ $x$:
$$ u(x) = \mathbb{E}_x \Big[ g(X_\tau) + \sum_{k < \tau} \frac{h^2 f(X_k)}{2 S(X_k)} \Big] . $$ {#eq:eks-expectation}
@ex:drift-two-ends là công thức này khi số chiều là $1$ và $f = 0$. Một trọng số âm không phải là một xác suất. Vậy điều kiện @eq:eks-dominant cũng quyết định xem bước ngẫu nhiên có tồn tại hay không. @fig:eks-walk cho thấy các đường đi với hai ma trận.

::: figure fig:eks-walk {fig=n11-eks-walk width=0.9}
Ba đường đi của bước ngẫu nhiên @eq:eks-walk từ tâm của một đĩa đến biên của nó. (a) $A = I$. (b) Ma trận $A$ có các hàng $(3, 2)$ và $(2, 3)$, và các đường đi thiên về hướng $(1, 1)$, hướng ứng với giá trị riêng $5$.
:::

Một bước có trung bình $0$ và ma trận các mômen cấp hai $\frac{h^2}{S(x)} A(x)$. Với $A = I$, các đường đi tiến gần tới một chuyển động Brown (@def:bmc-brownian-rd) khi $h \to 0$. Với $A$ tổng quát, giới hạn là một quá trình khuếch tán, và P6 xây dựng nó từ một phương trình ngẫu nhiên. Với một quá trình $X_t$ như vậy, trong đó $A = \frac12 \sigma \sigma^T$, các định lý của chương này là các phát biểu về các đường đi.

- *Nguyên lý cực đại Alexandrov.* Lấy $f = \mathbf{1}_E$ và $g = 0$. Khi đó $u(x)$ là kỳ vọng của thời gian mà đường đi ở trong $E$ trước khi rời $U$. Vậy thời gian này không vượt quá $C d \, |E|^{1/n}$. Đường đi không dành thời gian nào cho một tập có độ đo $0$, dù ma trận thế nào đi nữa. Krylov đã chứng minh các ước lượng như vậy cho các quá trình.
- *Ước lượng độ đo.* Nếu đường đi xuất phát trong $Q_3$, thì nó chạm vào mỗi tập có độ đo gần như đầy đủ trong $Q_1$ với xác suất ít nhất là $\frac1M$ trước khi rời $Q_{4 \sqrt n}$. Tên bài báo năm 1979 của Krylov và Safonov nói về chính điều này [@krylovsafonov1979].
- *Ước lượng Hölder.* Hai đường đi xuất phát gần nhau có các xác suất gần như bằng nhau. Điều này trả lời câu hỏi ở đầu chương, với $\frac{a_1}{a_0} = 5$.

::: check chk:eks-computing
1. Tìm bốn trọng số của ma trận có các hàng $(2, -1)$ và $(-1, 3)$.
2. Giả sử $A$ có các giá trị riêng $1$ và $\kappa$, và trục ứng với $\kappa$ là $(1, 1)$. Với những $\kappa$ nào thì chín điểm là đủ?
3. Trong @prop:eks-convergence, lấy $u$ là một đa thức bậc $3$. Sai số bằng bao nhiêu?
4. Trong @alg:eks-contact, giả sử danh sách các độ dốc chỉ có $p = 0$. Khi đó $E$ là gì và số đếm được là bao nhiêu?
:::
