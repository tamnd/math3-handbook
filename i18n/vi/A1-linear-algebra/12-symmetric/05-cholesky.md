---
title: Phân tích Cholesky
source: content/A1-linear-algebra/12-symmetric/05-cholesky.md
source_hash: "18f8d51e"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:positive-definite-tests đã tìm được $A = LDL^{\mathsf T}$ với các phần tử trụ dương trên đường chéo của $D$. Tách $D$ thành hai căn bậc hai, $D = \sqrt D\sqrt D$, và chia cho mỗi bên một căn: $A = (L\sqrt D)(L\sqrt D)^{\mathsf T}$. Ma trận $L\sqrt D$ là ma trận tam giác dưới, và đường chéo của nó chứa căn bậc hai của các phần tử trụ.

::: definition def:cholesky-factorization (Phân tích Cholesky)
Một **phân tích Cholesky** của ma trận vuông $A$ là một phân tích $A = LL^{\mathsf T}$ trong đó $L$ là ma trận tam giác dưới có các phần tử dương trên đường chéo.
:::

::: lean def:cholesky-factorization
:::

::: theorem thm:cholesky (Phân tích Cholesky)
Một ma trận đối xứng thực có phân tích Cholesky khi và chỉ khi nó xác định dương, và khi đó phân tích này là duy nhất.
:::

::: proof
Nếu $A = LL^{\mathsf T}$ với đường chéo dương thì $L$ khả nghịch, nên ma trận chuyển vị $R = L^{\mathsf T}$ của nó có các cột độc lập tuyến tính, và theo tiêu chuẩn 3 của @thm:positive-definite-tests, $A = R^{\mathsf T}R$ xác định dương. Ngược lại, theo @eq:ldlt, một ma trận xác định dương $A$ có $A = LDL^{\mathsf T}$ với các phần tử trụ dương, và $L\sqrt D$ là một thừa số Cholesky.

Về tính duy nhất, giả sử $LL^{\mathsf T} = MM^{\mathsf T}$ với cả hai thừa số đều là ma trận tam giác dưới có đường chéo dương. Khi đó $M^{-1}L = M^{\mathsf T}(L^{\mathsf T})^{-1}$. Vế trái là ma trận tam giác dưới và vế phải là ma trận tam giác trên, nên cả hai bằng cùng một ma trận đường chéo $E$, và $L = ME$. Khi đó $MM^{\mathsf T} = LL^{\mathsf T} = ME^2M^{\mathsf T}$, nên $E^2 = I$. Các phần tử trên đường chéo của $E$ là $l_{kk}/m_{kk} > 0$, nên $E = I$ và $L = M$.
:::

::: lean thm:cholesky
:::

## Tính thừa số

Để tính $L$, ta không cần tìm $LDL^{\mathsf T}$ trước. Hãy so sánh các phần tử của $A$ và $LL^{\mathsf T}$ ở tam giác dưới. Với $i \ge j$, phần tử $(i, j)$ của $LL^{\mathsf T}$ là tích vô hướng của hàng $i$ và hàng $j$ của $L$, và hàng $j$ kết thúc ở cột $j$:
$$ a_{jj} = l_{j1}^2 + \dots + l_{jj}^2 , \qquad a_{ij} = l_{i1}l_{j1} + \dots + l_{ij}l_{jj} \quad (i > j) . $$
Đi qua các cột của $L$ từ trái sang phải. Ở cột $j$, phương trình thứ nhất cho $l_{jj}$ từ các phần tử của hàng $j$ đã tìm trước đó, và phương trình thứ hai cho từng $l_{ij}$ nằm bên dưới nó.

::: algorithm alg:cholesky (Phân tích Cholesky)
1. với $j = 1, 2, \dots, n$
2. | đặt $d = a_{jj} - (l_{j1}^2 + \dots + l_{j,j-1}^2)$
3. | nếu $d \le 0$, dừng: $A$ không xác định dương
4. | đặt $l_{jj} = \sqrt d$
5. | với $i = j + 1, \dots, n$, đặt $l_{ij} = \bigl(a_{ij} - (l_{i1}l_{j1} + \dots + l_{i,j-1}l_{j,j-1})\bigr) / l_{jj}$
6. trả về $L$
:::

Số $d$ ở bước 2 là phần tử trụ $d_j$ của phép khử, và bước 3 là tiêu chuẩn 5 của @thm:positive-definite-tests. Vậy thuật toán xác định được $A$ có xác định dương hay không, và đó là cách rẻ nhất để xác định điều này.

::: example ex:sym-cholesky (Một phân tích Cholesky)
Cho $A = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix}$. Cột 1: $l_{11} = \sqrt4 = 2$, $l_{21} = 2/2 = 1$, $l_{31} = 2/2 = 1$. Cột 2: $l_{22} = \sqrt{5 - 1^2} = 2$ và $l_{32} = (3 - 1 \cdot 1)/2 = 1$. Cột 3: $l_{33} = \sqrt{6 - 1^2 - 1^2} = 2$. Vậy
$$ \begin{bmatrix} 4 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 6 \end{bmatrix} = \begin{bmatrix} 2 & 0 & 0 \\ 1 & 2 & 0 \\ 1 & 1 & 2 \end{bmatrix} \begin{bmatrix} 2 & 1 & 1 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix} . $$
Các phần tử trụ của $A$ là các bình phương $4, 4, 4$ của đường chéo của $L$. Để giải $A\mathbf{x} = (8, 10, 11)$, ta giải $L\mathbf{y} = (8, 10, 11)$ từ trên xuống: $\mathbf{y} = (4, 3, 2)$. Rồi giải $L^{\mathsf T}\mathbf{x} = \mathbf{y}$ từ dưới lên: $\mathbf{x} = (1, 1, 1)$.
:::

Hàm Go đi theo @alg:cholesky từng dòng một. Nó chỉ đọc tam giác dưới của $A$.

```go file=examples/A1/chol/chol.go region=cholesky
n := len(a)
l := make(Matrix, n)
for i := range l {
    l[i] = make([]float64, n)
}
for j := 0; j < n; j++ {
    d := a[j][j] // the pivot: a_jj less the squares in row j of L
    for k := 0; k < j; k++ {
        d -= l[j][k] * l[j][k]
    }
    if d <= 0 {
        return nil, ErrNotPositive
    }
    l[j][j] = math.Sqrt(d)
    for i := j + 1; i < n; i++ { // column j of L below the diagonal
        s := a[i][j]
        for k := 0; k < j; k++ {
            s -= l[i][k] * l[j][k]
        }
        l[i][j] = s / l[j][j]
    }
}
return l, nil
```

Sau đó, việc giải $A\mathbf{x} = \mathbf{b}$ chỉ cần giải hai hệ tam giác, thế xuôi với $L$ và thế ngược với $L^{\mathsf T}$, như trong @ex:sym-cholesky:

```go file=examples/A1/chol/chol.go region=solve
n := len(l)
y := make([]float64, n)
for i := 0; i < n; i++ { // L y = b
    s := b[i]
    for k := 0; k < i; k++ {
        s -= l[i][k] * y[k]
    }
    y[i] = s / l[i][i]
}
x := make([]float64, n)
for i := n - 1; i >= 0; i-- { // L^T x = y: column i of L is row i of L^T
    s := y[i]
    for k := i + 1; k < n; k++ {
        s -= l[k][i] * x[k]
    }
    x[i] = s / l[i][i]
}
return x
```

## Chi phí và độ chính xác

Các vòng lặp trong ở bước 5 thực hiện khoảng $j$ phép nhân cho mỗi phần tử trong $n - j$ phần tử nằm dưới đường chéo ở cột $j$. Tổng theo $j$ là khoảng $\sum_j j(n - j) \approx n^3/6$ phép nhân và chừng ấy phép cộng, tức là tổng cộng khoảng $n^3/3$ phép toán. Phép khử để có $LU$ tốn khoảng $\tfrac23 n^3$. Phân tích Cholesky tiết kiệm một nửa, vì tính đối xứng cho phép nó chỉ tính một tam giác.

Nó cũng không cần đổi chỗ hàng. Trong @sec:lu, chọn trụ một phần giữ cho các hệ số nhân có độ lớn không quá 1 để sai số làm tròn không tăng lên. Với một ma trận xác định dương, phương trình thứ nhất ở trên cho $l_{j1}^2 + \dots + l_{jj}^2 = a_{jj}$, nên không phần tử nào của hàng $j$ của $L$ lớn hơn $\sqrt{a_{jj}}$, bất kể thứ tự các phép toán. Các phần tử không thể tăng lên, và thừa số tính được là chính xác mà không cần chọn trụ [@higham2002, Chapter 10].

Các ma trận xác định dương cỡ lớn, chẳng hạn các ma trận của phương pháp phần tử hữu hạn trong kỹ thuật, phần lớn là số 0. Thừa số $L$ chỉ giữ lại số 0 của $A$ ở một số vị trí. @fig:cholesky-pattern cho thấy điều này phụ thuộc nhiều vào thứ tự các ẩn đến mức nào. Một ma trận có một hàng và một cột đầy đặt ở đầu cho một $L$ đầy. Cũng ma trận đó, khi chuyển hàng và cột ấy xuống cuối, cho một $L$ không có phần tử khác không mới nào. Các chương trình cho ma trận thưa cỡ lớn trước hết chọn một thứ tự các ẩn giữ cho $L$ thưa [@golubvanloan2013, Section 11.1].

::: figure fig:cholesky-pattern {fig=a1-cholesky-pattern width=0.95}
Các phần tử khác không của một ma trận xác định dương cỡ $8 \times 8$ và của thừa số Cholesky của nó. (a) Một ma trận mũi tên có hàng đầu và cột đầu đầy. (b) Thừa số $L$ của nó đầy: các ô màu nhạt là 21 phần tử bằng không trong $A$ nhưng khác không trong $L$. (c) Cũng ma trận đó với các ẩn theo thứ tự ngược lại. (d) Thừa số của nó giữ các số 0 của $A$.
:::

::: pitfall pit:sym-cholesky-not-symmetric
Hàm này chỉ đọc tam giác dưới. Nếu nhận một ma trận không đối xứng, nó trả về thừa số của ma trận đối xứng có cùng tam giác dưới đó mà không báo lỗi. Hãy kiểm tra tính đối xứng trước khi gọi hàm, hoặc lập ma trận theo cách bảo đảm nó đối xứng, chẳng hạn $R^{\mathsf T}R$.
:::

::: check chk:sym-cholesky
1. Tìm thừa số Cholesky của $\begin{bmatrix} 9 & 3 \\ 3 & 5 \end{bmatrix}$.
2. Chạy @alg:cholesky với $\begin{bmatrix} 1 & 2 \\ 2 & 3 \end{bmatrix}$. Thuật toán dừng ở đâu, và điều đó cho biết gì về ma trận?
3. Với $n = 3$, @alg:cholesky cần bao nhiêu phép nhân? Hãy đếm chúng trong @ex:sym-cholesky.
:::
