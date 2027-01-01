---
title: Điều khiển với một bộ quan sát
source: content/C24-control-theory/04-stabilization/05-stbz-observer.md
source_hash: "d3d029ba"
translator: agent
reviewed_by: ""
---

Luật điều khiển $u = -x_1 - 2 x_2$ của @ex:stbz-double-integrator cần tốc độ $x_2$. Giả sử ta chỉ đo được vị trí, $y = x_1$. Chương 3 đã chỉ ra rằng vị trí xác định tốc độ, nhưng đạo hàm của một tín hiệu đo được khuếch đại nhiễu đo của nó. Một cách tốt hơn là chạy một bản sao của mô hình bên cạnh hệ và hiệu chỉnh bản sao này bằng đầu ra. Trong mục này đầu ra không có số hạng trực tiếp: $D = 0$ trong @eq:obsv-system, nên hệ là
$$ x' = Ax + Bu , \qquad y = Cx , $$ {#eq:stbz-plant}
với $C \in \mathbb{R}^{p \times n}$.

## Bộ quan sát

Cho $L \in \mathbb{R}^{n \times p}$. **Bộ quan sát Luenberger** của @eq:stbz-plant với độ lợi $L$ là hệ
$$ \hat x' = A \hat x + Bu + L (y - C \hat x) , $$ {#eq:stbz-observer}
nhận đầu vào là điều khiển đã biết $u$ và đầu ra đo được $y$. Trạng thái $\hat x$ của nó là ước lượng. Sai số ước lượng $e = x - \hat x$ thỏa
$$ e' = Ax + Bu - A \hat x - Bu - L (Cx - C \hat x) = (A - LC) e , $$
với mọi điều khiển. Điều khiển bị triệt tiêu, nên sai số ước lượng tuân theo một phương trình tuyến tính riêng của nó.

::: proposition prop:stbz-observer (Bộ quan sát tồn tại với các cặp phát hiện được) {lean="none: chưa có kế hoạch gắn với Lean"}
Có một $L \in \mathbb{R}^{n \times p}$ sao cho $A - LC$ là một ma trận Hurwitz khi và chỉ khi cặp $(C, A)$ phát hiện được. Với một $L$ như vậy, với mỗi điều khiển chấp nhận được $u$ và mọi điểm xuất phát $x(0)$ và $\hat x(0)$, sai số ước lượng $x(t) - \hat x(t)$ tiến tới $0$.
:::

::: proof
Một ma trận và chuyển vị của nó có cùng các trị riêng, nên $A - LC$ là Hurwitz khi và chỉ khi $A^{\mathsf T} + C^{\mathsf T} (-L^{\mathsf T})$ là Hurwitz. Vậy một $L$ như thế tồn tại khi và chỉ khi cặp $(A^{\mathsf T}, C^{\mathsf T})$ ổn định hóa được, với độ lợi $-L^{\mathsf T}$. Theo @thm:stbz-stabilizable điều này đúng khi và chỉ khi $[\lambda I - A^{\mathsf T}, C^{\mathsf T}]$ có hạng $n$ với mỗi $\lambda$ có $\operatorname{Re} \lambda \ge 0$. Ma trận này là chuyển vị của ma trận có khối $\lambda I - A$ nằm trên khối $C$, nên hai hạng bằng nhau. Theo @thm:obsv-detectable điều kiện hạng đúng khi và chỉ khi $(C, A)$ phát hiện được.

Với khẳng định thứ hai, sai số ước lượng liên tục tuyệt đối và thỏa $e' = (A - LC) e$ hầu khắp nơi, nên $e(t) = e^{(A - LC) t} e(0)$, và @cor:jor-stability cho $e(t) \to 0$.
:::

## Nguyên lý tách

Bây giờ hãy đưa ước lượng vào phản hồi: $u = K \hat x$. Vòng kín có trạng thái $(x, \hat x)$ trong $\mathbb{R}^{2n}$, và nó là hệ tuyến tính $(x, \hat x)' = M (x, \hat x)$ với
$$ M = \begin{bmatrix} A & BK \\ LC & A + BK - LC \end{bmatrix} . $$ {#eq:stbz-observer-loop}

::: theorem thm:stbz-separation (Nguyên lý tách) {lean="none: chưa có kế hoạch gắn với Lean"}
Với mọi $K \in \mathbb{R}^{m \times n}$ và $L \in \mathbb{R}^{n \times p}$, ma trận $M$ của @eq:stbz-observer-loop thỏa
$$ \det(sI - M) = \det(sI - A - BK) \cdot \det(sI - A + LC) . $$
Vậy $2n$ trị riêng của $M$ là các trị riêng của $A + BK$ cùng với các trị riêng của $A - LC$, mỗi trị riêng với bội của nó. Đặc biệt, $M$ là Hurwitz khi và chỉ khi cả $A + BK$ và $A - LC$ đều là Hurwitz.
:::

Phát biểu này là **nguyên lý tách**. Ta có thể chọn độ lợi $K$ như thể toàn bộ trạng thái được đo, và chọn độ lợi $L$ như thể không có điều khiển. Hai lựa chọn không ảnh hưởng tới nhau.

::: proof
Đổi tọa độ sang $(x, e)$ với $e = x - \hat x$. Ma trận
$$ S = \begin{bmatrix} I & 0 \\ I & -I \end{bmatrix} $$
thỏa $S^2 = I$, và $(x, e) = S (x, \hat x)$. Từ $u = K \hat x = Kx - Ke$ ta được $x' = (A + BK) x - BKe$, và ở trên ta đã tìm được $e' = (A - LC) e$. Vậy
$$ S M S^{-1} = \begin{bmatrix} A + BK & -BK \\ 0 & A - LC \end{bmatrix} . $$
Các ma trận đồng dạng có cùng đa thức đặc trưng, và định thức của một ma trận tam giác khối là tích các định thức của các khối trên đường chéo của nó. Điều này cho công thức của $\det(sI - M)$, và các khẳng định về trị riêng suy ra từ công thức đó.
:::

::: example ex:stbz-separation-double (Bộ tích phân kép với vị trí được đo)
Cho $A$ và $b$ như trong @ex:stbz-double-integrator, với $y = x_1$, nên $C = (1, 0)$. Giữ $K = (-1, -2)$. Với $L = (l_1, l_2)$, ma trận $A - LC$ có các hàng $(-l_1, 1)$ và $(-l_2, 0)$, và $\det(sI - A + LC) = s^2 + l_1 s + l_2$. Nghiệm kép $-2$ cần $L = (4, 4)$. Theo @thm:stbz-separation, vòng kín có
$$ \det(sI - M) = (s + 1)^2 (s + 2)^2 = s^4 + 6 s^3 + 13 s^2 + 12 s + 4 . $$
Chương trình của chương này khai triển định thức $4 \times 4$ bằng số hữu tỉ và tìm được cùng đa thức đó. @fig:stbz-observer cho thấy ước lượng của tốc độ và điều khiển.
:::

::: figure fig:stbz-observer {fig=c24-stbz-observer width=0.95}
Bộ tích phân kép từ $x(0) = (1, 0)$, với bộ quan sát khởi động tại $\hat x(0) = (0, 0)$, $K = (-1, -2)$ và $L = (4, 4)$. (a) Tốc độ $x_2$ và ước lượng $\hat x_2$ của nó. (b) Điều khiển $u = K \hat x$ của bộ quan sát, và điều khiển $u = Kx$ mà toàn bộ trạng thái sẽ cho.
:::

```go file=examples/C24/stabilize/stabilize.go region=observer
// ObserverLoop returns the matrix of the plant x' = Ax + Bu, y = Cx with the
// observer x^' = A x^ + Bu + L(y - C x^) and the law u = K x^, in the
// state (x, x^): [[A, BK], [LC, A + BK - LC]].
func ObserverLoop(a, b, c, k, l linsys.Rat) linsys.Rat {
    n := len(a)
    bk, lc := linsys.MulRat(b, k), linsys.MulRat(l, c)
    low := Add(Add(a, bk), Neg(lc))
    m := linsys.NewRat(2*n, 2*n)
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            m[i][j].Set(a[i][j])
            m[i][n+j].Set(bk[i][j])
            m[n+i][j].Set(lc[i][j])
            m[n+i][n+j].Set(low[i][j])
        }
    }
    return m
}
```

## Các bộ điều khiển có bộ nhớ

Bộ quan sát là một trường hợp riêng của một bộ điều khiển tuyến tính có trạng thái riêng của nó. Một **phản hồi đầu ra động** là một bộ điều khiển
$$ z' = Fz + Gy , \qquad u = Hz + Jy , $$ {#eq:stbz-controller}
với một trạng thái $z \in \mathbb{R}^q$ và các ma trận thực $F$, $G$, $H$ và $J$ có cỡ phù hợp. Số chiều $q = 0$ được cho phép, và khi đó bộ điều khiển là $u = Jy$. Với @eq:stbz-plant, vòng kín có trạng thái $(x, z)$ và ma trận
$$ N = \begin{bmatrix} A + BJC & BH \\ GC & F \end{bmatrix} . $$ {#eq:stbz-closed-controller}

::: theorem thm:stbz-output-feedback (Ổn định hóa bằng phản hồi đầu ra) {lean="none: chưa có kế hoạch gắn với Lean"}
Có một bộ điều khiển @eq:stbz-controller với một số chiều $q \ge 0$ nào đó làm $N$ thành một ma trận Hurwitz khi và chỉ khi $(A, B)$ ổn định hóa được và $(C, A)$ phát hiện được.
:::

::: proof
Điều kiện đủ. Chọn $K$ với $A + BK$ là Hurwitz và, theo @prop:stbz-observer, chọn $L$ với $A - LC$ là Hurwitz. Lấy $q = n$, $F = A + BK - LC$, $G = L$, $H = K$ và $J = 0$. Khi đó $N$ là ma trận $M$ của @eq:stbz-observer-loop, và nó là Hurwitz theo @thm:stbz-separation.

Cặp $(A, B)$ ổn định hóa được. Cho $N$ là Hurwitz và $x^0 \in \mathbb{R}^n$. Cho $(x(t), z(t))$ là nghiệm của vòng kín xuất phát từ $(x^0, 0)$, và đặt $u(t) = H z(t) + J C x(t)$. Điều khiển này liên tục, nên nó chấp nhận được, và $x' = Ax + Bu$ với $x(0) = x^0$. Vì $N$ là Hurwitz, $(x(t), z(t)) \to 0$ theo @cor:jor-stability. Vậy điều kiện (d) của @thm:stbz-stabilizable đúng, và $(A, B)$ ổn định hóa được.

Cặp $(C, A)$ phát hiện được. Cho $x$ là nghiệm của $x' = Ax$ sao cho $C x(t) = 0$ với mọi $t \ge 0$, và đặt $z(t) = 0$. Khi đó $x' = Ax = (A + BJC) x + BH z$, vì $Cx = 0$, và $z' = 0 = GCx + Fz$. Vậy $(x, z)$ là nghiệm của vòng kín, và nó tiến tới $0$ vì $N$ là Hurwitz. Vậy $x(t) \to 0$, và $(C, A)$ phát hiện được theo @def:obsv-detectable.
:::

Với bộ tích phân kép và $y = x_1$, bộ điều khiển của chứng minh có $F = A + bK - LC$ với các hàng $(-4, 1)$ và $(-5, -2)$, $G = (4, 4)$, $H = (-1, -2)$ và $J = 0$.

## Khi thiếu một giả thiết

Cho máy quay chỉ nhìn thấy tốc độ, $y = x_2$, như trong @ex:obsv-speed-only. Cặp $(A, b)$ của bộ tích phân kép điều khiển được, nhưng $(C, A)$ với $C = (0, 1)$ không phát hiện được: nghiệm $x(t) = (1, 0)$ của $x' = Ax$ có $y = 0$ và không tiến tới $0$. Vậy không bộ điều khiển nào dùng được. Ta có thể thấy điều này trực tiếp. Với bất kỳ bộ điều khiển @eq:stbz-controller nào và bất kỳ số $c$ nào, hàm hằng $(x, z) = ((c, 0), 0)$ là nghiệm của vòng kín, vì $y = 0$, $u = 0$ và $z' = 0$. Vậy $N$ có trị riêng $0$. Không phép đo tốc độ nào cho biết chiếc xe đang đứng ở đâu.

::: check chk:stbz-observer
1. Với bộ tích phân kép và $y = x_1$, tìm $L$ sao cho $A - LC$ có nghiệm kép $-3$.
2. Trong @ex:stbz-separation-double, lấy $\hat x(0) = x(0)$. Chỉ ra rằng $\hat x(t) = x(t)$ với mọi $t$, và khi đó $u = Kx$.
3. Vì sao chứng minh rằng tính phát hiện được là cần thiết dùng điểm xuất phát $z(0) = 0$ của bộ điều khiển?
:::
