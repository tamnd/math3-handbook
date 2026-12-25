---
title: "Tính toán"
source: content/G12-lie-groups/03-closed-subgroups/09-gsub-computing.md
source_hash: "40fdaec2"
translator: agent
reviewed_by: ""
---

Mục này tính số chiều của một quỹ đạo, và hai nhân tử của phân tích cực.

## Số chiều của một quỹ đạo

Cho $G$ tác động tuyến tính lên $\mathbb{R}^n$, và cho các phần tử của một cơ sở của $\mathfrak{g}$ tác động bằng các ma trận $n \times n$ $X_1, \dots, X_d$. Theo phần 1 của @prop:gsub-orbit, số chiều của quỹ đạo của $v$ là số chiều của không gian sinh bởi $X_1v, \dots, X_dv$. Vậy nó là hạng của một ma trận.

::: algorithm alg:gsub-orbit-dimension (Số chiều của một quỹ đạo)
Đầu vào: các ma trận hữu tỉ $n \times n$ $X_1, \dots, X_d$, tác động của một cơ sở của $\mathfrak{g}$, và $v \in \mathbb{Q}^n$. Đầu ra: $\dim Gv$.

1. Tính các vectơ $X_1v, \dots, X_dv$.
2. Viết chúng thành các hàng của một ma trận $d \times n$, và tìm hạng của nó bằng rút gọn hàng trên $\mathbb{Q}$.
3. Trả về hạng.
:::

Gói mã của Chương 1 có phép rút gọn hàng. Hạng là $n$ trừ số chiều của không gian null.

```go file=examples/G12/subgroups/orbit.go region=orbit
func OrbitDimension(xs []Matrix, v []*big.Rat) int {
    rows := liealgebra.New(len(xs), len(v))
    for i, x := range xs {
        for r := range v {
            for c := range v {
                p := new(big.Rat).Mul(x[r][c], v[c])
                rows[i][r].Add(rows[i][r], p)
            }
        }
    }
    return len(v) - len(liealgebra.NullSpace(rows, len(v)))
}
```

::: example ex:gsub-binary-cubics (Các dạng bậc ba hai biến)
$SL(2, \mathbb{R})$ tác động lên không gian các dạng $ax^3 + bx^2y + cxy^2 + dy^3$, có số chiều $4$, bằng các phép đổi biến tuyến tính. Sai khác dấu, đại số Lie tác động bởi $y\partial_x$, $x\partial_y$ và $x\partial_x - y\partial_y$. Với $f = x^3$, điều này cho $3x^2y$, $0$ và $3x^3$, nên quỹ đạo có số chiều $2$. Với $x^2y$, ta được $2xy^2$, $x^3$ và $x^2y$, và số chiều là $3$. Với $x^3 + y^3$, nó cũng là $3$. Không quỹ đạo nào có số chiều $4$, vì $\dim SL(2, \mathbb{R}) = 3$.
:::

## Nhân tử cực

A2 tính nhân tử unita của một ma trận khả nghịch $A$ bằng phép lặp Newton
$$ X_0 = A , \qquad X_{k+1} = \tfrac12\big( X_k + (X_k^*)^{-1} \big) , $$ {#eq:gsub-newton}
và phác thảo vì sao nó hội tụ (@alg:spec-polar-newton). Ở đây ta tìm sai số chính xác, và một phép kiểm thử cho biết khi nào thì dừng. Cho $s_1, \dots, s_n > 0$ là các [[singular-value|giá trị kỳ dị]] của $A$. Với một ma trận $M$, cho $\lVert M \rVert$ là chuẩn toán tử.

::: proposition prop:gsub-newton (Sai số của phép lặp Newton) {lean="none: phát biểu dùng phân tích cực của một ma trận, mà Mathlib không có"}
Cho $A$ là một ma trận phức $n \times n$ khả nghịch với $A = UP$, ở đó $U$ unita và $P$ xác định dương. Khi đó mọi $X_k$ của @eq:gsub-newton khả nghịch, và $X_k \to U$. Với $\tau = \max_i |s_i - 1|/(s_i + 1) < 1$,
$$ \lVert X_k - U \rVert = \frac{2\tau^{2^k}}{1 - \tau^{2^k}} \quad (k \ge 1) , \qquad \lVert X_{k+1} - U \rVert \le \lVert X_{k+1} - X_k \rVert^2 \quad (k \ge 0) . $$ {#eq:gsub-newton-error}
:::

::: proof
Viết $P = V\operatorname{diag}(s_1, \dots, s_n)V^{-1}$ với $V$ unita. Nếu $X_k = UV\operatorname{diag}(s_i^{(k)})V^{-1}$ với $s_i^{(k)} > 0$ thì $(X_k^*)^{-1} = UV\operatorname{diag}(1/s_i^{(k)})V^{-1}$. Vậy $X_{k+1}$ có cùng dạng với
$$ s_i^{(k+1)} = \frac12\Big( s_i^{(k)} + \frac{1}{s_i^{(k)}} \Big) > 0 . $$
Do đó mọi $X_k$ khả nghịch. Đặt $t_i^{(k)} = (s_i^{(k)} - 1)/(s_i^{(k)} + 1)$. Khi đó $|t_i^{(k)}| < 1$, và công thức cho $s_i^{(k+1)}$ cho $t_i^{(k+1)} = (t_i^{(k)})^2$. Vậy $t_i^{(k)} = (t_i^{(0)})^{2^k} \to 0$. Vì $U$ và $V$ unita, $\lVert X_k - U \rVert = \max_i |s_i^{(k)} - 1|$, và $s - 1 = 2t/(1 - t)$. Với $k \ge 1$, mọi $t_i^{(k)}$ ít nhất là $0$. Hàm $2t/(1 - t)$ tăng trên $[0, 1)$, và điều này cho công thức thứ nhất.

Với công thức thứ hai, cho $s > 0$ là một trong các $s_i^{(k)}$ và $s' = \frac12(s + 1/s)$. Khi đó $s' - 1 = (s - 1)^2/(2s)$ và $s - s' = (s - 1)(s + 1)/(2s)$. Vậy
$$ s' - 1 = (s - s')^2 \, \frac{2s}{(s + 1)^2} \le \tfrac12(s - s')^2 , $$
vì $4s \le (s + 1)^2$. Lấy giá trị lớn nhất theo $i$.
:::

Số chữ số đúng tăng gấp đôi sau mỗi bước, khi $\tau^{2^k}$ đã nhỏ. Nếu một bước đổi ma trận $10^{-8}$ thì sai số mới nhỏ hơn $10^{-16}$ trong số học chính xác. Nếu $A$ không khả nghịch thì $X_1$ không tồn tại. Chương trình trả về một lỗi nếu nó gặp một phần tử trụ bằng $0$, nhưng việc làm tròn có thể che giấu một ma trận suy biến.

::: algorithm alg:gsub-polar (Phân tích cực trong một nhóm)
Đầu vào: một phần tử $A$ của một nhóm $G$ như trong @thm:gsub-polar, và một dung sai $\delta > 0$. Đầu ra: các xấp xỉ của $k \in K$ và $P = e^X$ với $A = ke^X$.

1. Đặt $Y = A$.
2. Tính $Y' = \frac12(Y + (Y^*)^{-1})$, và cho $c$ là chuẩn Frobenius của $Y' - Y$. Đặt $Y = Y'$.
3. Nếu $c > \delta$, lặp lại bước 2.
4. Trả về $k = Y$ và $P = k^*A$.
:::

Chuẩn Frobenius ít nhất bằng chuẩn toán tử, nên phép kiểm thử nằm về phía an toàn. Ma trận $X$ là lôgarit của $P$, tính từ các trị riêng của $P$. Theo @thm:gsub-polar, giới hạn $k$ nằm trong $K$. Các ma trận lặp $X_1, X_2, \dots$ không nhất thiết nằm trong $G$.

```go file=examples/G12/subgroups/polar.go region=polar
func Polar(a Mat, tol float64) (Mat, int, error) {
    x := a
    for k := 1; k <= 100; k++ {
        y, err := step(x)
        if err != nil {
            return nil, k, err
        }
        if y.Dist(x) <= tol {
            return y, k, nil
        }
        x = y
    }
    return nil, 100, ErrSlow
}

func step(x Mat) (Mat, error) {
    inv, err := x.Inverse()
    if err != nil {
        return nil, err
    }
    y := inv.Star()
    for i := range y {
        for j := range y {
            y[i][j] = (x[i][j] + y[i][j]) / 2
        }
    }
    return y, nil
}
```

::: example ex:gsub-polar-shear (Năm bước)
Cho $A = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$. Ma trận $\begin{pmatrix} 3 & 1 \\ -1 & 3 \end{pmatrix}/\sqrt{10}$ là một phép quay $k$, và $P = k^{\mathsf{T}}A = \begin{pmatrix} 6 & 2 \\ 2 & 4 \end{pmatrix}/\sqrt{10}$ xác định dương. Vậy đó là hai nhân tử, và
$$ k \approx \begin{pmatrix} 0.9487 & 0.3162 \\ -0.3162 & 0.9487 \end{pmatrix} . $$
Các giá trị kỳ dị là $(\sqrt{10} \pm \sqrt 2)/2$, tức là $2.2882$ và $0.8740$. Vậy $\tau = 0.39177$, và @eq:gsub-newton-error cho các sai số

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| $\lVert X_k - U \rVert$ | $0.3626$ | $0.0483$ | $1.11 \cdot 10^{-3}$ | $6.16 \cdot 10^{-7}$ | $1.90 \cdot 10^{-13}$ |

Năm bước cho nhân tử với sai số dưới $10^{-12}$.
:::

Các phép kiểm thử so sánh chương trình với phân tích giá trị kỳ dị cho 1000 ma trận thực và phức ngẫu nhiên có các cỡ từ $1$ đến $6$, với $s_{\max} \le 100 \, s_{\min}$. Hai nhân tử unita khớp nhau đến $10^{-12}$.

::: check chk:gsub-computing
1. Tìm $\dim Gv$ với $G = SO(3)$ tác động lên $\mathbb{R}^3$ và $v \ne 0$ từ các vectơ $X_iv$.
2. Phép lặp làm gì nếu $A$ unita?
3. Cho $A = aI$ với $a > 0$. Tìm $X_1$, và kiểm tra công thức thứ nhất của @eq:gsub-newton-error với $k = 1$.
:::
