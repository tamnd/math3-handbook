---
title: Phép khử như một phép phân tích
source: content/C1-numerical-analysis/07-direct-methods/01-dls-lu.md
source_hash: "0d9c3498"
translator: agent
reviewed_by: ""
---

Một chương trình mô phỏng một cây cầu giải $Ax = b$ với cùng ma trận $A$ cho mỗi tải trọng $b$: gió, xe cộ, trọng lượng của tuyết. Phép khử tốn khoảng $\frac{2}{3} n^{3}$ phép toán, còn một lần giải với các nhân tử đã biết tốn $2n^{2}$. Với $n = 1000$, đó là $6.7 \cdot 10^{8}$ so với $2 \cdot 10^{6}$. Vậy ta giữ công sức của phép khử dưới dạng các nhân tử $L$ và $U$, và dùng lại chúng cho mỗi $b$ mới.

## Các nhân tử

Bước $k$ của [[gaussian-elimination|phép khử Gauss]] trừ $l_{ik} = a_{ik}^{(k)} / a_{kk}^{(k)}$ lần hàng $k$ khỏi hàng $i$, với $i > k$. Ở đây $A^{(k)}$ là ma trận trước bước $k$, với $A^{(1)} = A$, và $a_{kk}^{(k)}$ là phần tử trụ. @fig:dls-elimination-steps cho thấy các số không mà các bước tạo ra. A1 đã chứng minh (@thm:lu) rằng nếu không có phần tử trụ nào bằng không thì $A = LU$, trong đó $L$ là ma trận tam giác dưới đơn vị với các nhân tử $l_{ik}$ dưới đường chéo và $U = A^{(n)}$ là ma trận tam giác trên.

::: figure fig:dls-elimination-steps {fig=c1-dls-elimination-steps width=0.95}
Phép khử trên một ma trận $5 \times 5$. Các ô (a) đến (d) cho thấy ma trận sau các bước 1 đến 4. Các ô vuông tô đặc là các phần tử khác không, các ô vuông rỗng là các số không mà phép khử tạo ra, và màu nhấn đánh dấu các phần tử mà bước đó thay đổi. Mỗi bước chỉ thay đổi khối nằm bên dưới và bên phải phần tử trụ, và ô (d) là $U$.
:::

Ở dạng ma trận, bước $k$ là một phép cập nhật hạng một của khối dưới bên phải: với $l_k = (l_{k+1,k}, \dots, l_{nk})^{\mathsf T}$ và $u_k^{\mathsf T}$ là phần của hàng $k$ bên phải phần tử trụ, khối đó trở thành $B - l_k u_k^{\mathsf T}$. Đây là dạng tích ngoài của phép khử. Cùng các số đó đến từ dạng tích trong, dạng này tính hàng $i$ của $U$ theo $u_{ij} = a_{ij} - \sum_{k < i} l_{ik} u_{kj}$ và cột $j$ của $L$ theo cùng cách. Cả hai dạng làm cùng các phép toán theo cùng thứ tự cho mỗi phần tử; chúng chỉ khác nhau ở thứ tự các vòng lặp, điều này quan trọng đối với bộ nhớ của máy tính.

Với $A = LU$, hệ $Ax = b$ trở thành hai hệ tam giác: $Ly = b$, rồi $Ux = y$.

::: definition def:dls-forward-substitution (Thế xuôi và thế ngược)
Cho $L$ là ma trận tam giác dưới có đường chéo khác không. Phương pháp **thế xuôi** giải $Ly = b$ từ trên xuống:
$$ y_i = \Bigl( b_i - \sum_{j < i} l_{ij} y_j \Bigr) \Big/ l_{ii} , \qquad i = 1, \dots, n . $$
[[back-substitution|Phép thế ngược]] giải $Ux = y$ với một ma trận tam giác trên $U$ theo cùng cách, từ dưới lên.
:::

::: lean def:dls-forward-substitution
:::

```go file=examples/C1/linsys/linsys.go region=forward-sub
for i := 0; i < n; i++ {
    s := b[i]
    for j := 0; j < i; j++ {
        s -= L[i][j] * b[j]
    }
    if unit {
        b[i] = s
    } else {
        b[i] = s / L[i][i]
    }
}
```

Khi $L$ có đường chéo đơn vị, như nhân tử của phép khử, phép chia được bỏ đi. Khi đó phép giải với các nhân tử chỉ gồm ba dòng.

```go file=examples/C1/linsys/linsys.go region=solve
x := make([]float64, len(b))
for i := range x {
    x[i] = b[f.P[i]] // x = Pb
}
ForwardSub(f.A, x, true) // Ly = Pb
BackSub(f.A, x)          // Ux = y
return x
```

Ví dụ: với $L = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$ và $b = (4, 5)^{\mathsf T}$, phép thế xuôi cho $y_1 = 2$ và $y_2 = (5 - 2)/3 = 1$.

Phản ví dụ: ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ khả nghịch nhưng không có phân tích LU, vì phần tử trụ đầu tiên của nó bằng không. Cần đổi hàng, và @sec:dls-pivoting thêm phép đổi hàng vào.

## Chi phí

Ta đếm số flop, tức là các phép cộng, trừ, nhân và chia các số dấu phẩy động.

::: proposition prop:dls-flops (Chi phí của phép khử và của một lần giải)
Phân tích LU của một ma trận $n \times n$ tốn $\frac{2}{3} n^{3} - \frac{1}{2} n^{2} - \frac{1}{6} n$ flop. Phép thế ngược tốn $n^{2}$ flop, và phép thế xuôi với đường chéo đơn vị tốn $n^{2} - n$.
:::

::: proof
Ở bước $k$, có $m = n - k$ hàng bên dưới phần tử trụ. Mỗi hàng cần một phép chia cho nhân tử của nó, và một phép nhân và một phép trừ cho mỗi phần tử trong $m$ phần tử bên phải. Vậy bước $k$ tốn $2m^{2} + m$, và
$$ \sum_{m = 1}^{n - 1} (2m^{2} + m) = \frac{(n - 1) n (2n - 1)}{3} + \frac{n(n - 1)}{2} = \frac{2}{3} n^{3} - \frac{1}{2} n^{2} - \frac{1}{6} n . $$
Hàng $i$ của phép thế ngược tốn $n - i$ phép nhân, $n - i$ phép trừ và một phép chia, và $\sum_{i = 1}^{n} (2(n - i) + 1) = n^{2}$. Với đường chéo đơn vị, các phép chia mất đi, còn lại $n^{2} - n$.
:::

::: lean prop:dls-flops
:::

@fig:dls-flops cho thấy thời gian chạy của chương trình Go theo $n$. Hệ số góc của đường thẳng qua các điểm gần bằng 3, như số đếm dự đoán. Tốc độ nằm giữa $5 \cdot 10^{8}$ và $10^{9}$ flop mỗi giây, và nó thấp hơn khi $n$ lớn, khi ma trận không còn vừa trong bộ nhớ nhanh của bộ xử lý. Các chương trình thư viện sắp xếp lại các vòng lặp thành các khối và đạt tốc độ cao hơn nhiều trên cùng máy đó, với cùng các sai số làm tròn.

::: figure fig:dls-flops {fig=c1-dls-flops width=0.85}
Thời gian chạy của hàm Go `Factor` với chọn trụ một phần theo $n$, trên thang lũy thừa của mười ở cả hai trục. Các ma trận là ngẫu nhiên, với $n$ từ 50 đến 1600, và mỗi thời gian là kết quả tốt nhất của ba lần chạy trên một máy. Đường nét đứt có hệ số góc 3, mức tăng của $\frac{2}{3} n^{3}$.
:::

## Làm tròn trong một phép giải tam giác

Mỗi dòng của phép thế xuôi là một tích trong theo sau bởi một phép chia, nên các sai số làm tròn của Chương 1 áp dụng được.

::: theorem thm:dls-triangular-backward (Sai số ngược của một phép giải tam giác) {lean="none: chứng minh dài: quy nạp trên các hàng trong mô hình chuẩn của thư viện này"}
Cho $L$ là ma trận tam giác dưới cấp $n$ với $nu < 1$, và cho $\hat{y}$ được tính bằng phép thế xuôi trong dấu phẩy động. Khi đó
$$ (L + \Delta L) \hat{y} = b , \qquad \lvert \Delta l_{ij} \rvert \le \gamma_n \lvert l_{ij} \rvert \ \text{với mọi } i, j . $$ {#eq:dls-triangular-backward}
Điều tương tự đúng với phép thế ngược cho một ma trận tam giác trên.
:::

::: proof
Cố định hàng $i$. Chương trình đặt $s_0 = b_i$ và $s_j = \operatorname{fl}(s_{j - 1} - \hat{p}_j)$ với $j < i$, trong đó $\hat{p}_j = \operatorname{fl}(l_{ij} \hat{y}_j) = l_{ij} \hat{y}_j (1 + \epsilon_j)$. Theo dạng thứ hai của mô hình chuẩn, $s_j (1 + \eta_j) = s_{j - 1} - \hat{p}_j$ với $\lvert \eta_j \rvert \le u$. Nhân ra,
$$ s_{i - 1} \prod_{k = 1}^{i - 1} (1 + \eta_k) = b_i - \sum_{j < i} l_{ij} \hat{y}_j (1 + \epsilon_j) \prod_{k < j} (1 + \eta_k) . $$
Bước cuối cho $\hat{y}_i = (s_{i - 1} / l_{ii}) / (1 + \eta_i')$, nên $s_{i - 1} = l_{ii} \hat{y}_i (1 + \eta_i')$. Do đó
$$ b_i = \sum_{j < i} l_{ij} \hat{y}_j (1 + \epsilon_j) \prod_{k < j} (1 + \eta_k) + l_{ii} \hat{y}_i (1 + \eta_i') \prod_{k = 1}^{i - 1} (1 + \eta_k) . $$
Mỗi hệ số của $l_{ij} \hat{y}_j$ là một tích của không quá $i \le n$ thừa số $1 + \delta$ với $\lvert \delta \rvert \le u$, nên theo @lem:nla-gamma, nó bằng $1 + \theta_{ij}$ với $\lvert \theta_{ij} \rvert \le \gamma_n$. Đặt $\Delta l_{ij} = \theta_{ij} l_{ij}$. Phép thế ngược là cùng phép tính đó với các hàng theo thứ tự ngược lại.
:::

Vậy một phép giải tam giác là ổn định ngược, và nhiễu là theo nghĩa tương đối của từng phần tử: các số không của $L$ vẫn là số không. Sai số thuận vẫn có thể lớn, cỡ $\kappa(L) \gamma_n$, nếu $L$ có điều kiện xấu.

::: pitfall pit:dls-inverse
Đừng tính $A^{-1}$ để giải $Ax = b$. Ma trận nghịch đảo tốn $2n^{3}$ flop, gấp ba lần phép phân tích (@exr:dls-inverse-cost), và nói chung $x = A^{-1} b$ kém chính xác hơn: phần dư $b - A\hat{x}$ của nó có thể lớn hơn $\kappa(A)$ lần phần dư của một phép giải bằng các nhân tử [@higham2002, Chapter 14]. Để áp dụng $A^{-1}$ cho nhiều vectơ, hãy giữ các nhân tử.
:::

::: check chk:dls-lu
1. Giải $\begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix} y = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ bằng phép thế xuôi.
2. Phép phân tích một ma trận $100 \times 100$ tốn bao nhiêu flop, với hai chữ số?
3. Một chương trình phân tích $A$ một lần và giải với 50 vế phải, với $n = 300$. Phần việc nào lớn hơn?
:::
