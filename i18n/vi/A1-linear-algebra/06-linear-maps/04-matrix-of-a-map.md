---
title: Ma trận của ánh xạ tuyến tính
source: content/A1-linear-algebra/06-linear-maps/04-matrix-of-a-map.md
source_hash: "00d75b77"
translator: agent
reviewed_by: ""
---

Mỗi ma trận cho một ánh xạ tuyến tính. Mục này đi theo chiều ngược lại: mỗi ánh xạ tuyến tính giữa các không gian hữu hạn chiều được cho bởi một ma trận, khi ta đã chọn một cơ sở trong mỗi không gian. Nhờ ma trận, một câu hỏi về ánh xạ trở thành một phép tính, và phép khử có thể trả lời nó.

## Ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$

@rem:every-linear-map đã tìm ma trận của một ánh xạ tuyến tính từ $\mathbb{R}^n$ vào $\mathbb{R}^m$. Ta phát biểu lại sự kiện này thành một định lý, kèm theo tính duy nhất.

::: theorem thm:matrix-of-map (Mỗi ánh xạ tuyến tính từ $\mathbb{R}^n$ là một ma trận)
Cho $T \colon \mathbb{R}^n \to \mathbb{R}^m$ là ánh xạ tuyến tính, và $A$ là ma trận cỡ $m \times n$ có các cột $T\mathbf{e}_1, \dots, T\mathbf{e}_n$. Khi đó $T\mathbf{x} = A\mathbf{x}$ với mọi $\mathbf{x}$ thuộc $\mathbb{R}^n$, và $A$ là ma trận duy nhất có tính chất này.
:::

::: proof
Mỗi $\mathbf{x}$ bằng $x_1\mathbf{e}_1 + \dots + x_n\mathbf{e}_n$, nên theo @eq:linear-combination-map, $T\mathbf{x} = x_1\,T\mathbf{e}_1 + \dots + x_n\,T\mathbf{e}_n$. Đây là tổ hợp các cột của $A$ với các hệ số $x_j$, tức là $A\mathbf{x}$. Nếu cũng có $T\mathbf{x} = B\mathbf{x}$ với mọi $\mathbf{x}$ thì cột $j$ của $B$ là $B\mathbf{e}_j = T\mathbf{e}_j$, cũng là cột $j$ của $A$. Vậy $B = A$.
:::

Ta gọi $A$ là [ma trận chính tắc]{.idx} của $T$. Các cột của nó là ảnh của các vectơ cơ sở chính tắc, như @fig:matrix-columns cho thấy. Để tìm nó, hãy tác động $T$ lên $\mathbf{e}_1, \dots, \mathbf{e}_n$ rồi viết các kết quả thành cột.

::: figure fig:matrix-columns {fig=a1-matrix-columns width=0.95}
Ma trận của ánh xạ $T(x, y, z) = (x + 2y,\ -x + 3z)$ từ $\mathbb{R}^3$ vào $\mathbb{R}^2$. (a) Cơ sở chính tắc $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ của tập nguồn. (b) Ảnh của chúng $T\mathbf{e}_1 = (1, -1)$, $T\mathbf{e}_2 = (2, 0)$ và $T\mathbf{e}_3 = (0, 3)$ trong mặt phẳng. (c) Các ảnh này là các cột của ma trận.
:::

::: example ex:standard-matrix (Ma trận chính tắc)
1. Phép chiếu $(x, y, z) \mapsto (x, y, 0)$ của $\mathbb{R}^3$ lên mặt phẳng $z = 0$ biến $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ thành $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{0}$, nên ma trận của nó có các cột $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 0)$.
2. Ánh xạ $\mathbf{x} \mapsto \mathbf{a} \cdot \mathbf{x}$ từ $\mathbb{R}^n$ vào $\mathbb{R}$ biến $\mathbf{e}_j$ thành $a_j$. Ma trận của nó là ma trận cỡ $1 \times n$ $\begin{bmatrix} a_1 & \cdots & a_n \end{bmatrix}$, tức hàng $\mathbf{a}^{\mathsf T}$.
3. Ánh xạ $\mathbf{x} \mapsto \mathbf{a} \times \mathbf{x}$ từ $\mathbb{R}^3$ vào chính nó là tuyến tính, theo các quy tắc của tích có hướng. Nó biến $\mathbf{e}_1$ thành $(0, a_3, -a_2)$, $\mathbf{e}_2$ thành $(-a_3, 0, a_1)$ và $\mathbf{e}_3$ thành $(a_2, -a_1, 0)$. Vậy ma trận của nó là
$$ \begin{bmatrix} 0 & -a_3 & a_2 \\ a_3 & 0 & -a_1 \\ -a_2 & a_1 & 0 \end{bmatrix} . $$
:::

## Ánh xạ giữa hai không gian bất kỳ

Một ánh xạ tuyến tính từ $\mathcal{P}_3$ vào $\mathcal{P}_2$ không tác động lên các cột số. Nhưng tọa độ của @def:coordinates biến mỗi vectơ thành một cột số, và nhờ đó biến mỗi ánh xạ tuyến tính thành một ma trận. Cho $\mathcal{B} = (\mathbf{v}_1, \dots, \mathbf{v}_n)$ là một cơ sở của $V$ và $\mathcal{C} = (\mathbf{w}_1, \dots, \mathbf{w}_m)$ là một cơ sở của $W$.

::: definition def:matrix-of-map (Ma trận của ánh xạ tuyến tính)
Cho $T \colon V \to W$ là ánh xạ tuyến tính. **Ma trận của ánh xạ tuyến tính** $T$ theo các cơ sở $\mathcal{B}$ và $\mathcal{C}$ là ma trận $[T]_{\mathcal{C}\mathcal{B}}$ cỡ $m \times n$ có cột $j$ là vectơ tọa độ $[T\mathbf{v}_j]_{\mathcal{C}}$ của ảnh của $\mathbf{v}_j$.
:::

::: lean def:matrix-of-map
:::

Như vậy phần tử $(i, j)$ của $[T]_{\mathcal{C}\mathcal{B}}$ là hệ số $a_{ij}$ trong $T\mathbf{v}_j = a_{1j}\mathbf{w}_1 + \dots + a_{mj}\mathbf{w}_m$. Cơ sở của tập đích được viết trước, cơ sở của tập nguồn viết sau, để hai chữ $\mathcal{B}$ đứng cạnh nhau trong công thức tiếp theo. Với một toán tử trên $V$, ta dùng cùng một cơ sở hai lần và viết $[T]_{\mathcal{B}}$ thay cho $[T]_{\mathcal{B}\mathcal{B}}$. Với một ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$ theo các cơ sở chính tắc, tọa độ của một vectơ chính là các thành phần của nó, và $[T]_{\mathcal{C}\mathcal{B}}$ là ma trận chính tắc của @thm:matrix-of-map.

::: proposition prop:matrix-coordinates (Ma trận tác động lên tọa độ)
Với mọi $\mathbf{v}$ thuộc $V$,
$$ [T\mathbf{v}]_{\mathcal{C}} = [T]_{\mathcal{C}\mathcal{B}}\,[\mathbf{v}]_{\mathcal{B}} . $$ {#eq:matrix-coordinates}
:::

::: proof
Đặt $[\mathbf{v}]_{\mathcal{B}} = (c_1, \dots, c_n)$, tức là $\mathbf{v} = \sum c_j\mathbf{v}_j$. Theo @eq:linear-combination-map, $T\mathbf{v} = \sum c_j\,T\mathbf{v}_j$. Theo @prop:coordinates-linear, tọa độ bảo toàn tổng và bội, nên $[T\mathbf{v}]_{\mathcal{C}} = \sum c_j\,[T\mathbf{v}_j]_{\mathcal{C}}$. Đây là tổ hợp các cột của $[T]_{\mathcal{C}\mathcal{B}}$ với các hệ số $c_j$, tức là $[T]_{\mathcal{C}\mathcal{B}}\,[\mathbf{v}]_{\mathcal{B}}$.
:::

::: lean prop:matrix-coordinates
:::

Giờ đây, để tác động $T$, ta có thể lấy tọa độ, nhân với ma trận, rồi đọc kết quả theo cơ sở $\mathcal{C}$. Ma trận lưu toàn bộ ánh xạ trong $mn$ số.

::: example ex:derivative-matrix (Ma trận của phép lấy đạo hàm)
Xét $D \colon \mathcal{P}_3 \to \mathcal{P}_3$ theo cơ sở $\mathcal{B} = (1, x, x^2, x^3)$. Ảnh của các vectơ cơ sở là $D1 = 0$, $Dx = 1$, $Dx^2 = 2x$ và $Dx^3 = 3x^2$, với các tọa độ $(0, 0, 0, 0)$, $(1, 0, 0, 0)$, $(0, 2, 0, 0)$ và $(0, 0, 3, 0)$. Vậy
$$ [D]_{\mathcal{B}} = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \\ 0 & 0 & 0 & 0 \end{bmatrix} . $$
Với $p = 2 - x + 3x^2 + x^3$, tích $[D]_{\mathcal{B}}(2, -1, 3, 1) = (-1, 6, 3, 0)$ cho $p' = -1 + 6x + 3x^2$, như @fig:derivative-matrix cho thấy.
:::

::: figure fig:derivative-matrix {fig=a1-derivative-matrix width=0.95}
Phép lấy đạo hàm dưới dạng ma trận. (a) Đa thức $p = 2 - x + 3x^2 + x^3$ và đạo hàm $p' = -1 + 6x + 3x^2$ của nó. (b) Cùng bước ấy trong tọa độ: ma trận $[D]_{\mathcal{B}}$ đẩy mỗi hệ số lên một vị trí và nhân nó với số mũ tương ứng.
:::

Ma trận của $D$ có hạng 3 và một cột không, cột này cho thấy hạt nhân là các hằng số. Ma trận phụ thuộc vào các cơ sở. Trong @exr:shift-polynomial, bạn sẽ tìm ma trận của $D$ theo một cơ sở khác, và trong @sec:change-of-basis, ta sẽ thấy ma trận thay đổi ra sao.

## Phép hợp là tích

Chương 3 đã định nghĩa tích ma trận sao cho $AB$ là ma trận của ánh xạ hợp. Điều đó cũng đúng với ánh xạ tuyến tính theo các cơ sở bất kỳ.

::: theorem thm:composition-matrix (Ma trận của ánh xạ hợp)
Cho $T \colon V \to W$ và $S \colon W \to U$ là các ánh xạ tuyến tính, và $\mathcal{B}$, $\mathcal{C}$, $\mathcal{D}$ là các cơ sở của $V$, $W$, $U$. Khi đó
$$ [S \circ T]_{\mathcal{D}\mathcal{B}} = [S]_{\mathcal{D}\mathcal{C}}\,[T]_{\mathcal{C}\mathcal{B}} . $$ {#eq:composition-matrix}
:::

::: proof
Cột $j$ của vế trái là $[S(T\mathbf{v}_j)]_{\mathcal{D}}$. Theo @eq:matrix-coordinates, áp dụng cho $S$ rồi cho $T$, nó bằng $[S]_{\mathcal{D}\mathcal{C}}\,[T\mathbf{v}_j]_{\mathcal{C}} = [S]_{\mathcal{D}\mathcal{C}}\,[T]_{\mathcal{C}\mathcal{B}}\,[\mathbf{v}_j]_{\mathcal{B}}$. Vì $[\mathbf{v}_j]_{\mathcal{B}} = \mathbf{e}_j$, đây là cột $j$ của tích ở vế phải.
:::

::: lean thm:composition-matrix
:::

Các cơ sở ở giữa khớp nhau: $\mathcal{C}$ là cơ sở của tập đích của $T$ và là cơ sở của tập nguồn của $S$. Trong @eq:composition-matrix, hai chữ $\mathcal{C}$ gặp nhau ở giữa, giống như hai cỡ $n$ ở giữa gặp nhau trong tích của ma trận cỡ $m \times n$ với ma trận cỡ $n \times p$.

::: example ex:derivative-integral (Đạo hàm và tích phân)
Xét $J \colon \mathcal{P}_2 \to \mathcal{P}_3$ và $D \colon \mathcal{P}_3 \to \mathcal{P}_2$ theo các cơ sở đơn thức. Vì $J1 = x$, $Jx = x^2/2$ và $Jx^2 = x^3/3$, ta có
$$ [J] = \begin{bmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & \tfrac12 & 0 \\ 0 & 0 & \tfrac13 \end{bmatrix}, \qquad [D] = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \end{bmatrix} . $$
Tích $[D][J]$ là ma trận đơn vị cỡ $3 \times 3$, nên $DJ = I$ trên $\mathcal{P}_2$. Tích $[J][D]$ là ma trận cỡ $4 \times 4$ với đường chéo $0, 1, 1, 1$, nên $JD$ không phải ánh xạ đồng nhất: nó biến $p$ thành $p - p(0)$. Hai ma trận này là nghịch đảo một phía của nhau, điều mà @thm:one-sided-inverse chỉ cho phép với các ma trận không vuông.
:::

## Tính ma trận

Với các ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$ theo các cơ sở khác, tọa độ được tìm từ một hệ phương trình tuyến tính. Xếp cơ sở $\mathcal{C}$ thành các cột của một ma trận $C$ cỡ $m \times m$. Theo @eq:coordinates-inverse, vectơ tọa độ $\mathbf{y} = [T\mathbf{v}_j]_{\mathcal{C}}$ là nghiệm của $C\mathbf{y} = T\mathbf{v}_j$. Cả $n$ hệ đều có cùng ma trận $C$, nên một lần khử giải được tất cả.

::: algorithm alg:matrix-of-map (Ma trận của ánh xạ tuyến tính)
1. tính các ảnh $T\mathbf{v}_1, \dots, T\mathbf{v}_n$ của cơ sở $\mathcal{B}$
2. lập ma trận $[\,C \mid T\mathbf{v}_1 \cdots T\mathbf{v}_n\,]$ cỡ $m \times (m + n)$
3. rút gọn nó bằng phép khử Gauss-Jordan về $[\,I \mid M\,]$
4. nếu thiếu một phần tử trụ thì dừng: các cột của $C$ không lập thành cơ sở
5. trả về $M = [T]_{\mathcal{C}\mathcal{B}}$
:::

Bước 3 đúng vì các phép biến đổi hàng không làm thay đổi nghiệm của hệ. Gọi $\mathbf{m}_j$ là cột $j$ của $M$. Các hàng của $[\,I \mid M\,]$ nói rằng $\mathbf{m}_j$ là nghiệm của $I\mathbf{y} = \mathbf{m}_j$, nên nó cũng là nghiệm của $C\mathbf{y} = T\mathbf{v}_j$. Đây là phương pháp tìm $C^{-1}$ của @sec:inverses, với các ảnh thế chỗ cho $I$, và nó trả về $M = C^{-1}\,[\,T\mathbf{v}_1 \cdots T\mathbf{v}_n\,]$. Với các cơ sở chính tắc thì không cần giải gì cả. Trong Go, ma trận chính tắc là một vòng lặp qua các vectơ đơn vị:

```go file=examples/A1/mat/ofmap.go region=standard
// MatrixOf returns the m by n matrix of a linear map t of R^n to R^m.
// Its column j is the image t(e_j) of the standard basis vector e_j.
func MatrixOf(t func(Vec) Vec, n, m int) (Matrix, error) {
    a := Zero(m, n)
    for j := 0; j < n; j++ {
        e := make(Vec, n)
        e[j] = 1
        col := t(e)
        if len(col) != m {
            return nil, ErrSize
        }
        for i := 0; i < m; i++ {
            a[i][j] = col[i]
        }
    }
    return a, nil
}
```

Với các cơ sở khác, hàm `MatrixIn` nhận cơ sở $\mathcal{C}$ là các cột của `c` và các ảnh là các cột của `images`. Nó thực hiện phép rút gọn của bước 3 với chọn trụ một phần như ở @sec:lu:

```go file=examples/A1/mat/ofmap.go region=bases
// MatrixIn returns the matrix of a linear map in two bases. The columns of
// c are the basis C of the target R^m, and the columns of images are the
// images T b_1, ..., T b_n of the basis B. Column j of the result holds the
// coordinates of T b_j in C: it solves C y = T b_j. The function reduces
// [C | images] to [I | M] and returns M.
func MatrixIn(c, images Matrix) (Matrix, error) {
    m, n := len(c), cols(images)
    if cols(c) != m || len(images) != m {
        return nil, ErrShape
    }
    w := Zero(m, m+n) // the augmented matrix [C | images]
    for i := 0; i < m; i++ {
        copy(w[i], c[i])
        copy(w[i][m:], images[i])
    }
    for k := 0; k < m; k++ {
        p := k // the row with the largest entry in column k
        for i := k + 1; i < m; i++ {
            if math.Abs(w[i][k]) > math.Abs(w[p][k]) {
                p = i
            }
        }
        if math.Abs(w[p][k]) < 1e-12 {
            return nil, ErrBasis // no pivot: the columns of c are dependent
        }
        w[k], w[p] = w[p], w[k]
        pivot := w[k][k]
        for j := k; j < m+n; j++ {
            w[k][j] /= pivot
        }
        for i := 0; i < m; i++ {
            if i != k && w[i][k] != 0 {
                f := w[i][k]
                for j := k; j < m+n; j++ {
                    w[i][j] -= f * w[k][j]
                }
            }
        }
    }
    out := Zero(m, n)
    for i := 0; i < m; i++ {
        copy(out[i], w[i][m:])
    }
    return out, nil
}
```

::: example ex:matrix-in-bases (Ma trận theo các cơ sở khác)
Xét ánh xạ $T(x, y, z) = (x + 2y,\ -x + 3z)$ của @fig:matrix-columns, cơ sở chính tắc của $\mathbb{R}^3$ và cơ sở $\mathcal{C} = ((1, 1), (1, -1))$ của $\mathbb{R}^2$. Các ảnh là $(1, -1)$, $(2, 0)$ và $(0, 3)$, và một lần rút gọn cho
$$ \left[\begin{array}{cc|ccc} 1 & 1 & 1 & 2 & 0 \\ 1 & -1 & -1 & 0 & 3 \end{array}\right] \longrightarrow \left[\begin{array}{cc|ccc} 1 & 0 & 0 & 1 & \tfrac32 \\ 0 & 1 & 1 & 1 & -\tfrac32 \end{array}\right] . $$
Vậy $[T]_{\mathcal{C}\mathcal{E}} = \begin{bmatrix} 0 & 1 & \tfrac32 \\ 1 & 1 & -\tfrac32 \end{bmatrix}$. Để kiểm tra, $T\mathbf{e}_3 = (0, 3) = \tfrac32(1, 1) - \tfrac32(1, -1)$.
:::

Bước 3 tốn khoảng $m^2(m + n)$ phép toán, giống như khi tìm ma trận nghịch đảo. Phép thử với ngưỡng sai số $10^{-12}$ trong mã Go coi một phần tử trụ rất nhỏ là bằng không, đó là lựa chọn thông thường với số dấu phẩy động.

::: pitfall pit:columns-are-coordinates
Các cột của $[T]_{\mathcal{C}\mathcal{B}}$ là tọa độ của các ảnh $T\mathbf{v}_j$ theo $\mathcal{C}$, chứ không phải bản thân các ảnh. Chỉ với cơ sở chính tắc của $\mathbb{R}^m$ thì hai thứ này mới trùng nhau. Trong @ex:matrix-in-bases, ảnh $T\mathbf{e}_1 = (1, -1)$ xuất hiện dưới dạng cột $(0, 1)$.
:::

::: pitfall pit:basis-order
Cơ sở là một danh sách, và thứ tự của nó có ý nghĩa. Nếu ta đổi chỗ hai vectơ của $\mathcal{B}$ thì hai cột của ma trận đổi chỗ cho nhau. Nếu ta đổi chỗ hai vectơ của $\mathcal{C}$ thì hai hàng đổi chỗ cho nhau.
:::

Thư viện Lean của cuốn sách này định nghĩa ma trận chính tắc `matrixOf T` qua các cột $T\mathbf{e}_j$ của nó và chứng minh @thm:matrix-of-map. Thư viện cũng chứng minh rằng `matrixOf` trùng với `LinearMap.toMatrix'` của Mathlib. Ma trận theo hai cơ sở là `matrixIn`, và nó trùng với `LinearMap.toMatrix` của Mathlib. Nhờ các cầu nối này, @prop:matrix-coordinates và @thm:composition-matrix được suy ra từ các định lý của Mathlib về `toMatrix`.

::: lean thm:matrix-of-map
:::

::: check chk:matrix-of-a-map
1. Tìm ma trận chính tắc của phép đối xứng $(x, y) \mapsto (y, x)$ và của ánh xạ $(x, y, z) \mapsto (z, x)$.
2. Tìm ma trận của ánh xạ $T(a + bx + cx^2) = (a + b,\ b + 2c)$ ở @ex:map-from-basis theo cơ sở $1, x, x^2$ và cơ sở chính tắc của $\mathbb{R}^2$.
3. Tìm ma trận của $D \colon \mathcal{P}_2 \to \mathcal{P}_2$ theo cơ sở $1, x, x^2$, rồi dùng nó để tính $D(4 - 2x + 5x^2)$.
:::
