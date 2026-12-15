---
title: Bình phương tối thiểu bằng QR
source: content/A1-linear-algebra/11-least-squares/04-least-squares-qr.md
source_hash: "879bc48c"
translator: agent
reviewed_by: ""
---

Xét ma trận và vế phải
$$ A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 2 \\ \varepsilon \\ \varepsilon \end{bmatrix}, \qquad \varepsilon = 10^{-8} . $$
Các cột độc lập tuyến tính, và $A\mathbf{x} = \mathbf{b}$ có nghiệm đúng $\mathbf{x} = (1, 1)$. Hệ phương trình chuẩn có ma trận
$$ A^{\mathsf T}A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix} , $$
và $\varepsilon^2 = 10^{-16}$. Với độ chính xác kép, $1 + 10^{-16}$ được làm tròn thành $1$, vì các số đứng cạnh $1$ là $1 \pm 2^{-53}$ hoặc còn xa hơn, và $2^{-53} \approx 1.1 \cdot 10^{-16}$. Vậy máy tính lưu $A^{\mathsf T}A$ thành ma trận suy biến có bốn phần tử đều bằng $1$, và hệ phương trình chuẩn thất bại, dù bản thân $A$ không có vấn đề gì. Ma trận này do Peter Läuchli đưa ra. Mục này giải các bài toán bình phương tối thiểu mà không dùng $A^{\mathsf T}A$.

## Hệ tam giác

::: theorem thm:least-squares-qr (Bình phương tối thiểu bằng QR)
Cho $A$ là ma trận cỡ $m \times n$ có các cột độc lập tuyến tính, và cho $A = QR$, trong đó $Q$ cỡ $m \times n$ có các cột trực chuẩn và $R$ là ma trận tam giác trên khả nghịch. Nghiệm bình phương tối thiểu của $A\mathbf{x} = \mathbf{b}$ là nghiệm của hệ tam giác
$$ R\,\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b} . $$ {#eq:lsq-qr}
:::

::: proof
Vì $Q^{\mathsf T}Q = I$, hệ phương trình chuẩn @eq:lsq-normal-equations có dạng $R^{\mathsf T}Q^{\mathsf T}QR\hat{\mathbf{x}} = R^{\mathsf T}Q^{\mathsf T}\mathbf{b}$, tức là $R^{\mathsf T}R\hat{\mathbf{x}} = R^{\mathsf T}Q^{\mathsf T}\mathbf{b}$. Ma trận $R^{\mathsf T}$ khả nghịch, nên đẳng thức này đúng khi và chỉ khi $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$.
:::

::: lean thm:least-squares-qr
:::

Phương pháp Householder của @sec:householder cho nhiều hơn: một ma trận trực giao $Q$ cỡ $m \times m$ và một ma trận cỡ $m \times n$ có khối $R_1$ cỡ $n \times n$ ở trên cùng là ma trận tam giác trên và các hàng còn lại bằng 0. Điều này cho một chứng minh thứ hai, và nó cho thấy độ lớn của phần dư. Một ma trận trực giao giữ nguyên độ dài (@prop:orthogonal-matrix), nên với mọi $\mathbf{x}$,
$$ \lVert \mathbf{b} - A\mathbf{x} \rVert^2 = \lVert Q^{\mathsf T}\mathbf{b} - Q^{\mathsf T}A\mathbf{x} \rVert^2 = \left\lVert \begin{bmatrix} \mathbf{c}_1 \\ \mathbf{c}_2 \end{bmatrix} - \begin{bmatrix} R_1\mathbf{x} \\ \mathbf{0} \end{bmatrix} \right\rVert^2 = \lVert \mathbf{c}_1 - R_1\mathbf{x} \rVert^2 + \lVert \mathbf{c}_2 \rVert^2 , $$ {#eq:lsq-qr-split}
trong đó $\mathbf{c}_1$ gồm $n$ thành phần đầu của $Q^{\mathsf T}\mathbf{b}$ và $\mathbf{c}_2$ gồm $m - n$ thành phần còn lại. Số hạng thứ hai không phụ thuộc vào $\mathbf{x}$. Số hạng thứ nhất bằng 0 tại nghiệm của $R_1\mathbf{x} = \mathbf{c}_1$ và dương tại mọi $\mathbf{x}$ khác. Vậy nghiệm bình phương tối thiểu là nghiệm của $R_1\hat{\mathbf{x}} = \mathbf{c}_1$, và bình phương sai số nhỏ nhất là $\lVert \mathbf{c}_2 \rVert^2$, không cần tính phần dư.

::: example ex:lsq-qr-line (Lò xo, giải bằng QR)
Với bốn điểm của @eq:lsq-four-points, quá trình Gram-Schmidt trên các cột $\mathbf{1} = (1, 1, 1, 1)$ và $\mathbf{t} = (0, 1, 2, 3)$ cho kết quả sau.

1. $r_{11} = \lVert \mathbf{1} \rVert = 2$ và $\mathbf{q}_1 = \tfrac12(1, 1, 1, 1)$.
2. $r_{12} = \mathbf{q}_1 \cdot \mathbf{t} = 3$ và $\mathbf{v}_2 = \mathbf{t} - 3\mathbf{q}_1 = (-1.5, -0.5, 0.5, 1.5)$.
3. $r_{22} = \lVert \mathbf{v}_2 \rVert = \sqrt5$ và $\mathbf{q}_2 = \mathbf{v}_2/\sqrt5$.
4. $Q^{\mathsf T}\mathbf{b} = (\mathbf{q}_1 \cdot \mathbf{b}, \mathbf{q}_2 \cdot \mathbf{b}) = (4.5, 4.5/\sqrt5)$ với $\mathbf{b} = (1, 2, 2, 4)$.
5. Hệ $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$ là $2c + 3d = 4.5$ và $\sqrt5\,d = 4.5/\sqrt5$. Thế ngược cho $d = 0.9$ và $c = (4.5 - 2.7)/2 = 0.9$.

Đây là đường thẳng của @ex:lsq-regression. Vectơ $\mathbf{q}_2$ là $\mathbf{t} - \bar t\,\mathbf{1}$ chia cho độ dài của nó, nên công thức @eq:lsq-regression-line chính là QR được viết theo cách khác.
:::

## Hai thuật toán

::: algorithm alg:lsq-normal (Bình phương tối thiểu bằng hệ phương trình chuẩn)
1. $G \leftarrow A^{\mathsf T}A$ và $\mathbf{c} \leftarrow A^{\mathsf T}\mathbf{b}$
2. giải $G\hat{\mathbf{x}} = \mathbf{c}$ bằng phép khử (hoặc bằng phân tích Cholesky của Chương 12)
3. trả về $\hat{\mathbf{x}}$
:::

::: algorithm alg:lsq-qr (Bình phương tối thiểu bằng QR)
1. phân tích $A = QR$ bằng các phép phản xạ Householder (@alg:householder-qr)
2. với $i = 1, \dots, n$:
3. | $c_i \leftarrow \mathbf{q}_i \cdot \mathbf{b}$
4. giải $R\hat{\mathbf{x}} = \mathbf{c}$ bằng thế ngược
5. trả về $\hat{\mathbf{x}}$
:::

Các hàm Go `Normal` và `QR` của gói `lsq` làm theo hai thuật toán này. Chúng dùng các ma trận và hàm `Householder` của gói `qr` ở Chương 10. Hàm `Solve` thực hiện phép khử có đổi hàng và báo lỗi `ErrSingular` khi một cột không có phần tử trụ khác không.

```go file=examples/A1/lsq/lsq.go region=normal
at := qr.Transpose(a)
g := qr.Mul(at, a) // the n by n matrix A^T A
c := make([]float64, len(at))
for i := range at {
    c[i] = qr.Dot(at[i], b) // entry i of A^T b
}
return Solve(g, c)
```

```go file=examples/A1/lsq/lsq.go region=qr
c := make([]float64, n)
for i := 0; i < n; i++ {
    c[i] = qr.Dot(qr.Column(q, i), b) // entry i of Q^T b
}
return BackSubstitute(r, c) // R x = c, with the top n rows of R
```

Trong số học chính xác, hai cách cho cùng một $\hat{\mathbf{x}}$. Chi phí của chúng gần nhau. Lập $A^{\mathsf T}A$ tốn khoảng $mn^2$ phép toán, vì nó đối xứng, và giải hệ $n \times n$ tốn thêm khoảng $\tfrac13 n^3$. Phân tích QR bằng Householder tốn khoảng $2mn^2 - \tfrac23 n^3$. Với một ma trận cao, hệ phương trình chuẩn tốn khoảng một nửa khối lượng tính toán.

Độ chính xác của chúng thì không gần nhau. Phần kiểm thử chạy cả hai trên ma trận của Läuchli. Hàm `Normal` trả về `ErrSingular`, vì lý do đã nêu ở đầu mục này. Hàm `QR` trả về $(1, 1)$ với sai số dưới $10^{-7}$. Phép phản xạ đầu tiên của nó biến cột thứ nhất $(1, 10^{-8}, 0)$ thành $(-1, 0, 0)$, sai khác một sai số làm tròn, và các phần tử nhỏ $\varepsilon$ được giữ lại trong $R$ và trong $Q^{\mathsf T}\mathbf{b}$, nơi chúng quyết định kết quả. Một phép kiểm thử thứ hai khớp một đa thức bậc 10 với 21 điểm trên $[0, 1]$, với dữ liệu lấy từ một đa thức đã biết. QR tìm ra các hệ số với sai số tương đối khoảng $10^{-11}$, còn hệ phương trình chuẩn với sai số khoảng $10^{-3}$.

Nguyên nhân là phép bình phương trong $A^{\mathsf T}A$. Các phần tử của $A$ mang thông tin ở cỡ $\varepsilon$, và trong $A^{\mathsf T}A$ thông tin đó có cỡ $\varepsilon^2$. Các số dấu phẩy động giữ một số cố định chữ số so với các phần tử lớn nhất, nên máy tính mất thông tin đó sớm gấp đôi. @sec:conditioning đo hiện tượng này bằng số điều kiện. Phép phân tích làm việc trực tiếp trên $A$, với các ma trận trực giao không làm sai số tăng lên.

::: pitfall pit:lsq-qqt
Với ma trận $Q$ cỡ $m \times n$ có các cột trực chuẩn và $m > n$, ta có $Q^{\mathsf T}Q = I_n$, nhưng $QQ^{\mathsf T} \neq I_m$. Vì vậy bạn không thể nhân bên trái $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$ với $Q$ rồi kết luận $A\hat{\mathbf{x}} = \mathbf{b}$. Điều bạn nhận được là $A\hat{\mathbf{x}} = QQ^{\mathsf T}\mathbf{b}$, và $QQ^{\mathsf T}$ là ma trận chiếu lên $C(A)$. Đó là câu trả lời đúng: giá trị khớp là hình chiếu của $\mathbf{b}$, không phải $\mathbf{b}$.
:::

::: pitfall pit:lsq-form-q
Phần mềm không cần $Q$ dưới dạng một ma trận. Nó có thể áp dụng các phép phản xạ cho $\mathbf{b}$ trong khi phân tích $A$, như thể $\mathbf{b}$ là thêm một cột nữa, và khi đó $Q^{\mathsf T}\mathbf{b}$ xuất hiện ở cuối. Mã Go của chúng ta lập $Q$ vì như vậy mã ngắn. Với một bài toán lớn, việc lập $Q$ tốn thời gian và bộ nhớ một cách vô ích.
:::

::: check chk:least-squares-qr
1. Nếu $A = QR$ với $Q = \tfrac12\begin{bmatrix} 1 & 1 \\ 1 & -1 \\ 1 & 1 \\ 1 & -1 \end{bmatrix}$ và $R = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$, hãy tìm nghiệm bình phương tối thiểu với $\mathbf{b} = (1, 0, 1, 2)$.
2. Trong @eq:lsq-qr-split, $\lVert \mathbf{c}_2 \rVert$ bằng bao nhiêu khi $\mathbf{b}$ nằm trong $C(A)$?
3. Vì sao máy tính lưu $1 + 10^{-16}$ thành $1$, nhưng lưu $1 + 10^{-8}$ thành một số khác $1$?
:::
