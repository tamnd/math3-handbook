---
title: Bài toán bình phương tối thiểu
source: content/C1-numerical-analysis/07-direct-methods/07-dls-least-squares.md
source_hash: "8d99ff4b"
translator: agent
reviewed_by: ""
---

Khớp một đa thức bậc 9 với 50 giá trị cách đều trên $[0, 1]$, lấy từ $p(t) = 1 + t + \dots + t^{9}$, sao cho các hệ số chính xác đều bằng 1 và phép khớp là chính xác. Giải bằng hệ phương trình chuẩn với Cholesky, các hệ số được tính có sai số $1.5 \cdot 10^{-4}$. Giải bằng QR Householder, sai số là $1.8 \cdot 10^{-10}$. Cả hai phương pháp đều ổn định ngược đối với hệ mà chúng giải, nên sáu chữ số chênh lệch phải đến từ chính các hệ đó. Mục này giải thích sự khác biệt và chỉ ra khi nào nó quan trọng.

## Hai cách giải bài toán

Cho $A$ là ma trận $m \times n$ với $m \ge n$ và hạng $n$. [[least-squares-solution|Nghiệm bình phương tối thiểu]] cực tiểu hóa $\lVert Ax - b \rVert_2$. Theo @thm:normal-equations, nó là nghiệm của [[normal-equations|hệ phương trình chuẩn]] $A^{\mathsf T} A x = A^{\mathsf T} b$. Ma trận $A^{\mathsf T} A$ đối xứng xác định dương, nên Cholesky áp dụng được: lập $A^{\mathsf T} A$ với $mn^{2}$ flop, nhờ dùng tính đối xứng của nó, và phân tích nó với $\frac{1}{3} n^{3}$ flop.

Cách còn lại dùng [[qr-factorization|phân tích QR]] $A = QR$ bằng [[householder-reflection|phép phản xạ Householder]] (@alg:householder-qr). Vì $Q$ trực giao, $\lVert Ax - b \rVert_2 = \lVert Rx - Q^{\mathsf T} b \rVert_2$, và cực tiểu đạt được tại nghiệm của hệ tam giác $R_1 x = c_1$, trong đó $R_1$ là khối $n \times n$ phía trên của $R$ và $c_1$ là $n$ phần tử đầu tiên của $Q^{\mathsf T} b$. Hàm Go `LeastSquares` áp dụng các phép phản xạ cho ma trận mở rộng $[A \; b]$, nên nó không bao giờ lập $Q$:

```go file=examples/C1/linsys/linsys.go region=householder-ls
for k := 0; k < n; k++ {
    norm := 0.0
    for i := k; i < m; i++ {
        norm = math.Hypot(norm, a[i][k])
    }
    if a[k][k] > 0 { // map column k to -sign(a_kk)||x|| e_k: no cancellation in v_k
        norm = -norm
    }
    vv := 0.0
    for i := k; i < m; i++ {
        v[i] = a[i][k]
        vv += v[i] * v[i]
    }
    vv += -2*v[k]*norm + norm*norm
    v[k] -= norm
    for j := k; j <= n; j++ { // apply I - 2vv^T/(v^Tv) to column j of [A b]
        s := 0.0
        for i := k; i < m; i++ {
            s += v[i] * a[i][j]
        }
        s *= 2 / vv
        for i := k; i < m; i++ {
            a[i][j] -= s * v[i]
        }
    }
}
x := make([]float64, n)
for i := range x {
    x[i] = a[i][n] // the first n entries of Q^T b
}
BackSub(a[:n], x) // Rx = (Q^T b)_{1..n}
```

Chi phí là $2mn^{2} - \frac{2}{3} n^{3}$ flop, khoảng gấp đôi chi phí của hệ phương trình chuẩn khi $m \gg n$. Theo @prop:nla-householder-stable, $\hat{x}$ được tính là nghiệm bình phương tối thiểu chính xác cho một ma trận $A + \Delta A$ với $\lVert \Delta a_j \rVert_2 \le c_{mn} u \lVert a_j \rVert_2$ cho mỗi cột, và cho một $b$ thay đổi chút ít [@higham2002, Chapter 20].

## Số điều kiện bị bình phương

Với một ma trận hạng đầy đủ, ta dùng $\kappa_2(A) = \sigma_1 / \sigma_n$, tỉ số giữa [[singular-value|giá trị kỳ dị]] lớn nhất và nhỏ nhất. Với một ma trận vuông, đây là [[condition-number|số điều kiện]] theo chuẩn 2.

::: proposition prop:dls-normal-equations-condition (Điều kiện của hệ phương trình chuẩn) {lean="none: Mathlib không có giá trị kỳ dị của một ma trận chữ nhật, nên không có số điều kiện kappa_2"}
Nếu $A$ là ma trận $m \times n$ với hạng $n$, thì $\kappa_2(A^{\mathsf T} A) = \kappa_2(A)^{2}$.
:::

::: proof
Viết [[svd|phân tích giá trị kỳ dị]] $A = U \Sigma V^{\mathsf T}$, với $\Sigma$ là ma trận $m \times n$ có $\sigma_1 \ge \dots \ge \sigma_n > 0$ trên đường chéo. Khi đó $A^{\mathsf T} A = V (\Sigma^{\mathsf T} \Sigma) V^{\mathsf T}$, và $\Sigma^{\mathsf T} \Sigma = \operatorname{diag}(\sigma_1^{2}, \dots, \sigma_n^{2})$. Đây là một phép chéo hóa trực giao của ma trận đối xứng $A^{\mathsf T} A$, nên các giá trị kỳ dị của nó là $\sigma_i^{2}$, và $\kappa_2(A^{\mathsf T} A) = \sigma_1^{2} / \sigma_n^{2}$.
:::

Các sai số làm tròn khi lập $A^{\mathsf T} A$ và $A^{\mathsf T} b$, và trong Cholesky, có độ lớn tương đối $u$ đối với hệ phương trình chuẩn. Vậy theo @thm:man-perturbation, nghiệm được tính có sai số tương đối cỡ $\kappa_2(A)^{2} u$, ngay cả khi dữ liệu khớp chính xác. QR Householder cho sai số cỡ $\kappa_2(A) u$ trong trường hợp đó. Trong ví dụ trên, $\kappa_2(A) \approx 3.6 \cdot 10^{6}$ với bậc 9, nên $\kappa_2(A) u \approx 4 \cdot 10^{-10}$ và $\kappa_2(A)^{2} u \approx 1.4 \cdot 10^{-3}$. Cả hai sai số đều bằng hoặc nhỏ hơn các độ lớn này.

@fig:dls-least-squares cho thấy hai sai số với mọi bậc đến 14. Trên thang lũy thừa của mười, đường màu nhấn đi lên nhanh khoảng gấp đôi đường màu đen, như số điều kiện bình phương dự đoán. Tại $d = 12$, $\kappa_2(A) \approx 6.8 \cdot 10^{8}$ và $\kappa_2(A)^{2} \approx 4.6 \cdot 10^{17}$ bằng khoảng 50 lần $1/u$, nên $A^{\mathsf T} A$ được tính không xác định dương và Cholesky thất bại, trong khi QR vẫn cho 7 chữ số đúng.

::: figure fig:dls-least-squares {fig=c1-dls-least-squares width=0.9}
Sai số lớn nhất của một hệ số trong phép khớp bình phương tối thiểu của $1 + t + \dots + t^{d}$ tại 50 điểm cách đều của $[0, 1]$, trong cơ sở đơn thức, theo bậc $d$, trên thang lũy thừa của mười. Màu đen: QR Householder. Màu nhấn: hệ phương trình chuẩn với Cholesky; từ $d = 12$ trở đi, khi $\kappa_2(A)^{2} u$ từ 50 trở lên, Cholesky gặp một phần tử trụ không dương, và các chấm rỗng ở trên cùng đánh dấu các lần thất bại này.
:::

Phản ví dụ: hệ phương trình chuẩn có thể thất bại mặc dù $A$ có điều kiện tốt so với độ chính xác. Lấy ma trận Läuchli [@lauchli1961]
$$ A = \begin{pmatrix} 1 & 1 \\ \epsilon & 0 \\ 0 & \epsilon \end{pmatrix} , \qquad A^{\mathsf T} A = \begin{pmatrix} 1 + \epsilon^{2} & 1 \\ 1 & 1 + \epsilon^{2} \end{pmatrix} . $$
Với $\epsilon = 10^{-9}$, ma trận $A$ có hạng 2 và $\kappa_2(A) \approx 1.4 \cdot 10^{9}$, nên QR giải bài toán với khoảng 7 chữ số đúng. Nhưng $\epsilon^{2} = 10^{-18}$ nhỏ hơn $u$, nên $\operatorname{fl}(1 + \epsilon^{2}) = 1$, và $A^{\mathsf T} A$ được tính là ma trận suy biến có mọi phần tử bằng 1. Thông tin trong $A$ đã bị mất khi lập các tích, trước khi giải bất kỳ phương trình nào.

## Khi phần dư lớn

Số điều kiện bình phương không chỉ là một khiếm khuyết của hệ phương trình chuẩn. Bản thân bài toán bình phương tối thiểu nhạy hơn khi phép khớp kém. Một nhiễu của $A$ có độ lớn tương đối $\epsilon$ làm thay đổi nghiệm một lượng tương đối cỡ
$$ \epsilon \left( \kappa_2(A) + \kappa_2(A)^{2} \frac{\lVert r \rVert_2}{\lVert A \rVert_2 \lVert x \rVert_2} \right) , $$
trong đó $r = b - Ax$ là phần dư tại nghiệm [@bjorck1996, Chapter 1]. Khi phần dư nhỏ, số hạng thứ nhất trội hơn, và QR tốt hơn hệ phương trình chuẩn một thừa số $\kappa_2(A)$. Khi phần dư lớn, mọi phương pháp đều có số hạng $\kappa^{2}$, và hệ phương trình chuẩn mất rất ít. Chúng cũng nhanh hơn, và chúng là phương pháp nên chọn khi $\kappa_2(A)$ nhỏ, chẳng hạn dưới $10^{3}$, vì khi đó $\kappa_2(A)^{2} u$ vẫn nhỏ.

::: pitfall pit:dls-monomials
Các đơn thức $1, t, \dots, t^{d}$ trên $[0, 1]$ tạo thành một cơ sở có điều kiện xấu: $\kappa_2(A)$ tăng khoảng 6 lần mỗi bậc trong @fig:dls-least-squares. Không bộ giải nào sửa được điều này. Hãy dùng một cơ sở gồm các [[orthogonal-polynomial|đa thức trực giao]] hoặc các đa thức Chebyshev cho các phép khớp bậc cao (@sec:bap-least-squares).
:::

::: check chk:dls-least-squares
1. Nếu $\kappa_2(A) = 10^{5}$, hệ phương trình chuẩn và QR Householder cho khoảng bao nhiêu chữ số đúng trong độ chính xác kép, với dữ liệu có phần dư nhỏ?
2. Vì sao `LeastSquares` áp dụng các phép phản xạ cho $[A \; b]$ thay vì lập $Q$?
3. Với $\epsilon$ nào thì $A^{\mathsf T} A$ được tính của ma trận Läuchli trở thành suy biến chính xác?
:::
