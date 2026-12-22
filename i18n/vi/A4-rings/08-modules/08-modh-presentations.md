---
title: Phần tử sinh và quan hệ
source: content/A4-rings/08-modules/08-modh-presentations.md
source_hash: "427d2232"
translator: agent
reviewed_by: ""
---

## Trình bày

Cho $M$ là một $R$-môđun hữu hạn sinh, sinh ra bởi $m_1, \dots, m_n$. Theo @prop:modh-quotient-of-free, ánh xạ $\pi: R^n \to M$ với $\pi(e_i) = m_i$ là toàn ánh, và $M \cong R^n / K$ với $K = \ker\pi$. Một phần tử $(r_1, \dots, r_n)$ của $K$ là một *quan hệ* giữa các phần tử sinh: $r_1 m_1 + \dots + r_n m_n = 0$. Nếu $K$ được sinh ra bởi hữu hạn quan hệ, ta đặt chúng làm các cột của một ma trận.

::: definition def:modh-presentation (Ma trận trình bày)
Cho $A$ là một ma trận cỡ $n \times k$ trên $R$, và cho $AR^k$ là môđun con của $R^n$ sinh ra bởi các cột của nó. Ma trận $A$ là một **ma trận trình bày** của môđun $R^n / AR^k$, và của mọi môđun đẳng cấu với nó.
:::

::: lean def:modh-presentation
:::

Môđun $R^n/AR^k$ có $n$ phần tử sinh, là các lớp của $e_1, \dots, e_n$, và $k$ quan hệ, là các cột của $A$. Nó là đối hạt nhân của ánh xạ $R^k \to R^n$, $v \mapsto Av$. Dưới dạng một dãy khớp,
$$ R^k \xrightarrow{\ A\ } R^n \to M \to 0 . $$

::: example ex:modh-presentations (Trình bày trên các số nguyên)
1. Ma trận cỡ $1 \times 1$ là $(n)$ trình bày $\mathbb{Z}/n$: một phần tử sinh $e$ và một quan hệ $ne = 0$.
2. Ma trận cỡ $2 \times 1$ là $\binom{2}{0}$ trình bày $\mathbb{Z}/2 \oplus \mathbb{Z}$: hai phần tử sinh, và một quan hệ $2e_1 = 0$. Phần tử sinh thứ hai không có quan hệ nào, nên nó sinh ra một bản sao của $\mathbb{Z}$.
3. Ma trận đường chéo $\operatorname{diag}(d_1, \dots, d_n)$ trình bày $\mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_n$.
4. Ma trận $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$ trình bày $\mathbb{Z}^2/N \cong \mathbb{Z}/6$, theo @ex:modh-quotient. Một ma trận không phải đường chéo vẫn có thể trình bày một môđun cyclic.
:::

Trên $\mathbb{Z}$ mọi môđun hữu hạn sinh đều có một ma trận trình bày: hạt nhân $K$ là một nhóm con của $\mathbb{Z}^n$, và nó hữu hạn sinh theo A3 (@cor:fab-subgroup-fg). Trên một vành tổng quát, $K$ không nhất thiết hữu hạn sinh (@exr:modh-not-finitely-generated). Chương 11 chỉ ra rằng nó hữu hạn sinh mỗi khi $R$ là một vành Noether.

## Thay đổi trình bày của một môđun

Các ma trận khác nhau có thể trình bày cùng một môđun. Các phép biến đổi hàng và cột của A1 thay đổi ma trận nhưng giữ nguyên môđun.

::: proposition prop:modh-change-presentation (Các ma trận tương đương trình bày cùng một môđun)
Cho $A$ là một ma trận cỡ $n \times k$ trên $R$, và cho $P$ và $Q$ là các ma trận khả nghịch trên $R$ có cỡ $n \times n$ và $k \times k$. Khi đó $R^n / AR^k \cong R^n / (PAQ)R^k$.
:::

::: proof
Vì $Q$ khả nghịch, $v \mapsto Qv$ ánh xạ $R^k$ lên $R^k$, nên $(AQ)R^k = A(QR^k) = AR^k$. Ánh xạ $v \mapsto Pv$ là một tự đẳng cấu của $R^n$, và nó ánh xạ $AR^k$ lên $PAR^k$. Vậy nó cảm sinh một đẳng cấu $R^n/AR^k \to R^n/PAR^k$, theo định lý đẳng cấu thứ nhất áp dụng cho $R^n \to R^n/PAR^k$, $v \mapsto Pv + PAR^k$. Áp dụng điều này cho $AQ$ thay cho $A$.
:::

::: lean prop:modh-change-presentation
:::

Trên $\mathbb{Z}$ các ma trận khả nghịch là các ma trận có định thức $\pm 1$ (@prop:modh-free-matrices). Vậy các phép biến đổi sơ cấp của A3, Chương 8 được phép dùng. Chúng đổi chỗ hai hàng hoặc hai cột, cộng một bội nguyên của một hàng hoặc cột vào một hàng hoặc cột khác, và đổi dấu một hàng hoặc một cột. Dạng Smith của A3 (@thm:fab-smith) dùng chúng để làm $A$ thành ma trận đường chéo, và khi đó ta đọc ra môđun như trong Ví dụ 3. Chương 9 làm điều tương tự trên mọi miền iđêan chính.

Một trình bày của môđun của một toán tử đã có trong A2.

::: proposition prop:modh-operator-presentation (Môđun của một toán tử)
Cho $A$ là một ma trận cỡ $n \times n$ trên một trường $F$, và $V_A$ là $F[x]$-môđun $F^n$ với $x$ tác động như $A$. Khi đó $xI - A$ là một ma trận trình bày của $V_A$: $V_A \cong F[x]^n / (xI - A)F[x]^n$.
:::

::: proof
Đây là @lem:rcf-presentation của A2. Ánh xạ $F[x]^n \to V_A$ với $e_i \mapsto e_i$ là toàn ánh, và hạt nhân của nó được sinh ra bởi các cột của $xI - A$.
:::

Vậy dạng hữu tỉ của A2 là dạng Smith của ma trận trình bày $xI - A$ trên $F[x]$, được đọc như một môđun. Chương 10 kể lại câu chuyện này bằng lý thuyết của Chương 9.

## Cấp của một môđun trên các số nguyên

Cho $A$ là một ma trận nguyên cỡ $n \times k$, và $M = \mathbb{Z}^n / A\mathbb{Z}^k$. $M$ có hữu hạn không, và nó có bao nhiêu phần tử? Các phép biến đổi cột là đủ để trả lời câu hỏi này. Chúng giữ nguyên môđun con $A\mathbb{Z}^k$ sinh ra bởi các cột, theo chứng minh của @prop:modh-change-presentation với $P = I$. Thuật toán Euclid trên hai cột làm cho một phần tử của một hàng bằng không, như trong A3. Vậy các cột có thể được đưa về dạng bậc thang: mỗi cột khác không có phần tử khác không đầu tiên dương, là *phần tử trụ* của nó, và các phần tử trụ đi xuống theo các hàng từ trái sang phải.

::: algorithm alg:modh-quotient-order (Cấp của một môđun trên các số nguyên)
1. $c \gets 1$, cột tiếp theo cần đặt
2. với mỗi hàng $i$ từ $1$ đến $n$, khi $c \leq k$
3. | với mỗi cột $j > c$
4. | | khi $a_{ij} \neq 0$: cho $q$ là thương của $a_{ic}$ cho $a_{ij}$, trừ $q$ lần cột $j$ khỏi cột $c$, và đổi chỗ cột $c$ và cột $j$
5. | nếu $a_{ic} \neq 0$
6. | | nếu $a_{ic} < 0$, đổi dấu cột $c$
7. | | ghi lại phần tử trụ $h_i = a_{ic}$, và $c \gets c + 1$
8. nếu có hàng không có phần tử trụ, trả về “vô hạn”
9. trả về $h_1 h_2 \cdots h_n$
:::

Ở bước 4, thương $q$ là $a_{ic}/a_{ij}$ làm tròn về phía $0$, giống phép chia nguyên của Go. Mỗi lượt của bước 4 thay $a_{ij}$ bằng một số dư có giá trị tuyệt đối nhỏ hơn, nên vòng lặp dừng, với $a_{ic}$ là một ước chung lớn nhất của các phần tử cũ.

::: proposition prop:modh-quotient-order (Cấp từ các phần tử trụ)
Cho $H$ là dạng bậc thang của $A$ thu được từ @alg:modh-quotient-order. Nếu mọi hàng đều có phần tử trụ, thì mỗi phần tử của $\mathbb{Z}^n/A\mathbb{Z}^k$ có đúng một đại diện $(v_1, \dots, v_n)$ với $0 \leq v_i < h_i$ với mọi $i$, và môđun có $h_1 \cdots h_n$ phần tử. Nếu có hàng không có phần tử trụ, môđun là vô hạn. Với một ma trận vuông $A$, môđun hữu hạn khi và chỉ khi $\det A \neq 0$, và khi đó cấp của nó là $|\det A|$.
:::

::: proof
Các cột của $H$ sinh ra $A\mathbb{Z}^k$. Giả sử mọi hàng đều có phần tử trụ. Khi đó các cột chứa phần tử trụ tạo thành một ma trận tam giác dưới cỡ $n \times n$ với các $h_i$ trên đường chéo, và các cột còn lại bằng không. Cho $v$, trừ đi bội $\lfloor v_1 / h_1 \rfloor$ của cột thứ nhất để đưa $v_1$ vào khoảng $0 \leq v_1 < h_1$. Việc này chỉ thay đổi hàng $1$ và các hàng bên dưới. Sau đó làm tương tự với hàng $2$ và cột thứ hai, và cứ thế. Ta được một đại diện trong hộp. Hai đại diện trong hộp sai khác nhau một phần tử $\sum_i t_i H_i$ của bao tuyến tính thì có $t_1 h_1 = v_1 - v'_1$, với $|v_1 - v'_1| < h_1$, nên $t_1 = 0$. Khi đó $t_2 = 0$ theo cùng cách, và cứ thế. Vậy đại diện là duy nhất.

Giả sử hàng $i$ không có phần tử trụ. Ta chỉ ra rằng các vectơ $te_i$, với $t \in \mathbb{Z}$, nằm trong các lớp khác nhau. Cho $(t - t')e_i = \sum_j u_j H_j$, trong đó $H_j$ là các cột của $H$. Xét lần lượt các cột có phần tử trụ nằm trên hàng $i$. Cột đầu tiên có phần tử trụ ở một hàng mà ở đó các cột khác và $e_i$ đều bằng không, nên $u_j$ của nó bằng $0$. Sau đó điều tương tự đúng với cột thứ hai, và cứ thế. Các cột còn lại có phần tử trụ nằm dưới hàng $i$, nên chúng bằng không ở hàng $i$. Lúc này hàng $i$ cho $t - t' = 0$. Vậy môđun là vô hạn.

Với $A$ vuông, giữ lại các cột bằng không của $H$, để $H$ có cỡ $n \times n$. Các phép biến đổi cột chỉ thay đổi định thức một dấu, nên $|\det A| = |\det H|$. Nếu mọi hàng đều có phần tử trụ, $H$ là tam giác dưới với các $h_i$ trên đường chéo, và $|\det A| = h_1 \cdots h_n$. Nếu không, $H$ có ít hơn $n$ cột khác không, nên $\det A = \det H = 0$.
:::

Gói Go `examples/A4/zmodule` thực hiện thuật toán. Đoạn mã dưới đây đưa các cột về dạng bậc thang. Ma trận được lưu theo hàng, và hàng $i$ của sách là hàng $i - 1$ trong Go.

```go file=examples/A4/zmodule/zmodule.go region=hermite
// HermiteForm brings the columns of a to echelon form by the column
// operations of Z: swap two columns, subtract a multiple of one column from
// another, change the sign of a column. Each operation keeps the subgroup
// spanned by the columns. Row i is cleared to the right of the next pivot
// column by Euclid's algorithm on the columns.
func HermiteForm(a Matrix) Hermite {
    n := len(a)
    m := 0
    if n > 0 {
        m = len(a[0])
    }
    h := make(Matrix, n)
    for i := range a {
        h[i] = append([]int64(nil), a[i]...)
    }
    subCol := func(k, j int, q int64) { // column k -= q * column j
        for i := range h {
            h[i][k] = add(h[i][k], -mul(q, h[i][j]))
        }
    }
    swapCol := func(k, j int) {
        for i := range h {
            h[i][k], h[i][j] = h[i][j], h[i][k]
        }
    }
    var pivot []int
    k := 0
    for i := 0; i < n && k < m; i++ {
        for j := k + 1; j < m; j++ {
            for h[i][j] != 0 {
                subCol(k, j, h[i][k]/h[i][j])
                swapCol(k, j)
            }
        }
        if h[i][k] == 0 {
            continue // no pivot in row i
        }
        if h[i][k] < 0 {
            subCol(k, k, 2) // column k -= 2 * column k changes its sign
        }
        pivot = append(pivot, i)
        k++
    }
    for i := range h {
        h[i] = h[i][:k]
    }
    return Hermite{Rows: n, H: h, Pivot: pivot}
}
```

Đoạn mã tiếp theo rút gọn một vectơ về đại diện của nó trong hộp, như trong chứng minh của @prop:modh-quotient-order. Một vectơ nằm trong $A\mathbb{Z}^k$ khi và chỉ khi đại diện của nó là $0$. Chứng minh cho thấy phép rút gọn vẫn là cùng một dạng chuẩn ngay cả khi có hàng không có phần tử trụ: phép rút gọn không thay đổi các hàng đó.

```go file=examples/A4/zmodule/zmodule.go region=reduce
// Reduce returns the normal form of b modulo the span of the columns of H.
// Row by row, a pivot row is brought into the range from 0 to the pivot
// minus 1 by subtracting a multiple of its column, and the other rows are
// left alone. Two vectors have the same normal form exactly when their
// difference lies in the span.
func (h Hermite) Reduce(b []int64) []int64 {
    if len(b) != h.Rows {
        panic("zmodule: the vector has the wrong length")
    }
    r := append([]int64(nil), b...)
    for k, i := range h.Pivot {
        q := floorDiv(r[i], h.H[i][k])
        for row := i; row < h.Rows; row++ {
            r[row] = add(r[row], -mul(q, h.H[row][k]))
        }
    }
    return r
}

// Contains reports whether b lies in the span of the columns of H.
func (h Hermite) Contains(b []int64) bool {
    for _, v := range h.Reduce(b) {
        if v != 0 {
            return false
        }
    }
    return true
}
```

Cấp là tích của các phần tử trụ.

```go file=examples/A4/zmodule/zmodule.go region=order
// Order returns the number of elements of Z^n / A Z^m. The module is finite
// exactly when every row of the Hermite form has a pivot, and then its order
// is the product of the pivots. For a square matrix A this product is
// |det A|.
func Order(a Matrix) (order int64, finite bool) {
    h := HermiteForm(a)
    if len(h.Pivot) < h.Rows {
        return 0, false
    }
    order = 1
    for k, i := range h.Pivot {
        order = mul(order, h.H[i][k])
    }
    return order, true
}
```

::: example ex:modh-presentation-run (Một lần chạy thuật toán)
Lấy $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$. Ở hàng $1$, bước 4 trừ $2$ lần cột $2$ khỏi cột $1$ rồi đổi chỗ. Các cột trở thành $(1, 3)$ và $(0, -6)$. Ở hàng $2$, phần tử trụ $-6$ đổi dấu. Vậy $H = \begin{pmatrix} 1 & 0 \\ 3 & 6 \end{pmatrix}$, cấp là $1 \cdot 6 = 6 = \det A$, và các đại diện là $(0, 0), (0, 1), \dots, (0, 5)$. Môđun là cyclic, sinh bởi lớp của $e_2$, như @ex:modh-quotient đã tìm ra bằng tay. Vectơ $(5, 7)$ rút gọn về $(0, 4)$. @fig:modh-presentation cho thấy ba giai đoạn.
:::

::: figure fig:modh-presentation {fig=a4-modh-presentation width=0.9}
Từ một trình bày đến một môđun. Trái: ma trận $A$ với các cột $(2, 0)$ và $(1, 3)$, hai quan hệ trên hai phần tử sinh. Giữa: dạng bậc thang $H$ của nó với các phần tử trụ $1$ và $6$. Phải: sáu đại diện $(0, j)$, mỗi đại diện cho một phần tử của $\mathbb{Z}^2/A\mathbb{Z}^2 \cong \mathbb{Z}/6$.
:::

Các phép kiểm thử của gói so sánh thuật toán với một phép tìm kiếm trong hộp. Chúng lấy các ma trận nhỏ ngẫu nhiên, và kiểm tra rằng mọi vectơ $Av$ với $v$ có các phần tử nhỏ đều rút gọn về $0$. Với các ma trận vuông, chúng kiểm tra rằng cấp là $|\det A|$, và rằng các vectơ có các phần tử từ $0$ đến cấp trừ $1$ rơi vào đúng chừng ấy lớp. Các phần tử của ma trận có thể tăng lên trong các phép biến đổi cột. Gói dùng số nguyên 64 bit và dừng với một lỗi khi tràn số, nên nó hợp với các ví dụ nhỏ. Chương 9 thêm các phép biến đổi hàng và tính dạng Smith.

::: check chk:modh-presentations
1. Viết một ma trận trình bày của $\mathbb{Z}/4 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}$.
2. Dùng @prop:modh-quotient-order để tìm cấp của $\mathbb{Z}^2 / A\mathbb{Z}^2$ với $A = \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$.
3. Chạy @alg:modh-quotient-order trên ma trận cỡ $1 \times 2$ là $(4 \ \ 6)$. Nó trình bày môđun nào?
:::
