---
title: Phân tích
source: content/A1-linear-algebra/13-svd/02-decomposition.md
source_hash: "364c5da4"
translator: agent
reviewed_by: ""
---

Các vectơ của @prop:ellipse tồn tại với mọi ma trận, vuông hay không vuông, khả nghịch hay không khả nghịch. Chỉ có số lượng thay đổi: một ma trận hạng $r$ có $r$ giá trị kỳ dị dương, và các phương còn lại biến thành $\mathbf{0}$.

::: definition def:singular-vectors (Vectơ kỳ dị)
Cho $A$ là ma trận thực cỡ $m \times n$ và $\sigma > 0$ là một giá trị kỳ dị của nó. Các vectơ đơn vị $\mathbf{v}$ thuộc $\mathbb{R}^n$ và $\mathbf{u}$ thuộc $\mathbb{R}^m$ thỏa mãn
$$ A\mathbf{v} = \sigma\mathbf{u} \qquad\text{và}\qquad A^{\mathsf T}\mathbf{u} = \sigma\mathbf{v} $$
được gọi là một **vectơ kỳ dị** phải $\mathbf{v}$ và một **vectơ kỳ dị** trái $\mathbf{u}$ của $A$ ứng với $\sigma$.
:::

::: lean def:singular-vectors
:::

Kết hợp hai phương trình, ta được $A^{\mathsf T}A\mathbf{v} = \sigma A^{\mathsf T}\mathbf{u} = \sigma^2\mathbf{v}$ và $AA^{\mathsf T}\mathbf{u} = \sigma^2\mathbf{u}$. Vậy vectơ kỳ dị phải là vectơ riêng của $A^{\mathsf T}A$, còn vectơ kỳ dị trái là vectơ riêng của $AA^{\mathsf T}$, cả hai ứng với trị riêng $\sigma^2$. Trong ví dụ của @sec:circle-to-ellipse, $A^{\mathsf T}\mathbf{u}_1 = (3 + 12, 15)/\sqrt{10} = 15(1, 1)/\sqrt{10} = 3\sqrt5\,\mathbf{v}_1$, đúng như định nghĩa đòi hỏi.

::: theorem thm:svd (Phân tích giá trị kỳ dị)
Cho $A$ là ma trận thực cỡ $m \times n$ có hạng $r$. Khi đó có các ma trận trực giao $U$ cấp $m$ và $V$ cấp $n$ cùng các số $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ sao cho
$$ A = U\Sigma V^{\mathsf T} , \qquad \Sigma = \begin{bmatrix} \operatorname{diag}(\sigma_1, \dots, \sigma_r) & 0 \\ 0 & 0 \end{bmatrix} \quad (m \times n) . $$ {#eq:svd}
Các số $\sigma_i$ là các giá trị kỳ dị dương của $A$, các cột $\mathbf{v}_1, \dots, \mathbf{v}_r$ của $V$ và $\mathbf{u}_1, \dots, \mathbf{u}_r$ của $U$ là các vectơ kỳ dị phải và trái ứng với chúng, và $A\mathbf{v}_i = \mathbf{0}$ với $i > r$.
:::

::: proof
Ma trận $A^{\mathsf T}A$ cấp $n$ là ma trận đối xứng. Theo @thm:spectral-real, nó có một cơ sở trực chuẩn gồm các vectơ riêng $\mathbf{v}_1, \dots, \mathbf{v}_n$, và ta sắp xếp chúng sao cho các trị riêng giảm dần: $\lambda_1 \ge \dots \ge \lambda_n$. Theo @eq:svd-length-squared, mỗi $\lambda_i = \lVert A\mathbf{v}_i \rVert^2 \ge 0$. Gọi $s$ là số trị riêng dương, và đặt $\sigma_i = \sqrt{\lambda_i}$ và $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$ với $i \le s$. Theo @eq:svd-images-orthogonal, các vectơ $\mathbf{u}_1, \dots, \mathbf{u}_s$ trực chuẩn, và $A\mathbf{v}_i = \mathbf{0}$ với $i > s$.

Theo @cor:orth-basis-exists, danh sách $\mathbf{u}_1, \dots, \mathbf{u}_s$ bổ sung được thành một cơ sở trực chuẩn $\mathbf{u}_1, \dots, \mathbf{u}_m$ của $\mathbb{R}^m$. Gọi $U$ và $V$ là các ma trận có các cột là hai cơ sở này. Khi đó $AV$ có các cột $\sigma_1\mathbf{u}_1, \dots, \sigma_s\mathbf{u}_s, \mathbf{0}, \dots, \mathbf{0}$, và $U\Sigma$ cũng vậy, từng cột một. Vậy $AV = U\Sigma$, và $A = U\Sigma V^{\mathsf T}$ vì $VV^{\mathsf T} = I$.

Còn phải chứng minh $s = r$. Các vectơ $A\mathbf{v}_1, \dots, A\mathbf{v}_n$ sinh ra không gian cột $C(A)$, vì các $\mathbf{v}_i$ là một cơ sở của $\mathbb{R}^n$. Trong số đó, $\sigma_1\mathbf{u}_1, \dots, \sigma_s\mathbf{u}_s$ độc lập tuyến tính và các vectơ còn lại bằng không. Vậy $s = \dim C(A) = r$. Cuối cùng, $A^{\mathsf T}\mathbf{u}_i = A^{\mathsf T}A\mathbf{v}_i/\sigma_i = \sigma_i\mathbf{v}_i$, nên các $\mathbf{u}_i$ và $\mathbf{v}_i$ là các vectơ kỳ dị.
:::

::: lean thm:svd
:::

::: definition def:svd (Phân tích giá trị kỳ dị)
Một phân tích @eq:svd của $A$ được gọi là một **phân tích giá trị kỳ dị** của $A$, và các cột của $U$ và $V$ là các vectơ kỳ dị trái và phải của nó. Chỉ giữ lại $r$ cột đầu của $U$ và của $V$, ta được **phân tích giá trị kỳ dị rút gọn**
$$ A = U_r\Sigma_rV_r^{\mathsf T} = \sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \sigma_2\mathbf{u}_2\mathbf{v}_2^{\mathsf T} + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^{\mathsf T} , $$ {#eq:svd-reduced}
với $U_r$ cỡ $m \times r$, $\Sigma_r = \operatorname{diag}(\sigma_1, \dots, \sigma_r)$ và $V_r$ cỡ $n \times r$.
:::

::: lean def:svd
:::

Phân tích này thường được gọi tắt là SVD. Dạng rút gọn bỏ đi các cột của $U$ và $V$ nhân với các số không của $\Sigma$. Các cột này không làm thay đổi tích, nhưng chúng bổ sung cho đủ các cơ sở, và @sec:reading-the-svd sẽ dùng đến chúng. @fig:svd-factors cho thấy hình dạng của các nhân tử. Các chương trình còn dùng dạng mỏng, với $p = \min(m, n)$ cột trong $U$ và $V$ và $\Sigma$ cấp $p$; dạng này nằm giữa dạng đầy đủ và dạng rút gọn.

::: figure fig:svd-factors {fig=a1-svd-factors width=0.8}
Hình dạng của $A = U\Sigma V^{\mathsf T}$ với một ma trận cao hạng 3 ($6 \times 4$), một ma trận vuông khả nghịch ($4 \times 4$) và một ma trận rộng hạng 3 ($3 \times 5$). Các cột đậm của $U$ và các hàng đậm của $V^{\mathsf T}$ tạo thành phân tích rút gọn. Các cột và hàng nhạt nhân với các hàng và cột bằng không của $\Sigma$, ma trận chỉ có các phần tử khác không là các số đậm $\sigma_1, \dots, \sigma_r$.
:::

::: example ex:svd-square
Với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, các vectơ của @sec:circle-to-ellipse cho
$$ A = U\Sigma V^{\mathsf T} = \frac{1}{\sqrt{10}}\begin{bmatrix} 1 & -3 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 3\sqrt5 & 0 \\ 0 & \sqrt5 \end{bmatrix}\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} . $$
Nhân ra để kiểm tra: tích của hai hệ số vô hướng là $1/\sqrt{20}$, và $\begin{bmatrix} 1 & -3 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 3\sqrt5 & 3\sqrt5 \\ -\sqrt5 & \sqrt5 \end{bmatrix} = \sqrt5\begin{bmatrix} 6 & 0 \\ 8 & 10 \end{bmatrix}$, còn $\sqrt5/\sqrt{20} = \tfrac12$. Cả $U$ và $V$ đều là phép quay, đúng như hình ảnh của @fig:svd-opening. Định thức là $\det A = 15 = \sigma_1\sigma_2$, vì $\det U = \det V = 1$.
:::

::: example ex:svd-tall
Lấy ma trận cao $B = \begin{bmatrix} 1 & 1 \\ 0 & 1 \\ 1 & 0 \end{bmatrix}$ có hạng 2. Khi đó $B^{\mathsf T}B = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ có các trị riêng 3 và 1, với $\mathbf{v}_1 = (1, 1)/\sqrt2$ và $\mathbf{v}_2 = (-1, 1)/\sqrt2$. Vậy $\sigma_1 = \sqrt3$ và $\sigma_2 = 1$, và
$$ \mathbf{u}_1 = \frac{B\mathbf{v}_1}{\sqrt3} = \frac{1}{\sqrt6}\begin{bmatrix} 2 \\ 1 \\ 1 \end{bmatrix} , \qquad \mathbf{u}_2 = \frac{B\mathbf{v}_2}{1} = \frac{1}{\sqrt2}\begin{bmatrix} 0 \\ 1 \\ -1 \end{bmatrix} . $$
Phân tích rút gọn là $B = \sqrt3\,\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \mathbf{u}_2\mathbf{v}_2^{\mathsf T}$. Với phân tích đầy đủ, $\mathbf{u}_3$ là một vectơ đơn vị trực giao với $\mathbf{u}_1$ và $\mathbf{u}_2$, chẳng hạn $\mathbf{u}_3 = (1, -1, -1)/\sqrt3$. Nó sinh ra không gian null trái: $B^{\mathsf T}\mathbf{u}_3 = \mathbf{0}$.
:::

Phân tích không duy nhất. Mỗi cặp $\mathbf{u}_i$, $\mathbf{v}_i$ có thể cùng đổi dấu. Khi một giá trị kỳ dị lặp lại, mọi cơ sở trực chuẩn của không gian riêng tương ứng của $A^{\mathsf T}A$ đều dùng được, như với ma trận đơn vị, khi đó $U = V$ có thể là một ma trận trực giao bất kỳ. Bản thân các giá trị kỳ dị thì duy nhất, vì chúng đến từ các trị riêng của $A^{\mathsf T}A$.

::: pitfall pit:svd-independent-u
Đừng tính $U$ từ các vectơ riêng của $AA^{\mathsf T}$ và $V$ từ các vectơ riêng của $A^{\mathsf T}A$ một cách riêng rẽ. Các vectơ riêng chỉ được xác định sai khác một dấu, và một cặp dấu sai cho $U\Sigma V^{\mathsf T} \neq A$. Với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, cách chọn $\mathbf{u}_1 = -(1, 3)/\sqrt{10}$ cùng $\mathbf{v}_1 = (1, 1)/\sqrt2$ là một cặp vectơ riêng của hai ma trận, nhưng nó cho $-A$ ở số hạng đầu tiên. Hãy lấy $\mathbf{v}_i$ trước, rồi đặt $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$.
:::

## Tính phân tích

Chứng minh gợi ý một phương pháp: lập $A^{\mathsf T}A$, tìm các trị riêng và vectơ riêng của nó, rồi lấy căn bậc hai. Trong số học chính xác, cách này đúng. Trong số học dấu phẩy động, nó có thể làm mất mọi chữ số của các giá trị kỳ dị nhỏ. Lý do là việc lập $A^{\mathsf T}A$ bình phương các giá trị kỳ dị. Một giá trị kỳ dị $10^{-9}$ trở thành trị riêng $10^{-18}$, và trị riêng này biến mất khi cộng với 1, vì một số `float64` chỉ giữ khoảng 16 chữ số.

::: example ex:svd-lauchli
Ma trận Läuchli
$$ A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix} , \qquad A^{\mathsf T}A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix} , $$
có các giá trị kỳ dị $\sqrt{2 + \varepsilon^2}$ và $\varepsilon$, vì $A^{\mathsf T}A$ có các trị riêng $2 + \varepsilon^2$ và $\varepsilon^2$. Với $\varepsilon = 10^{-9}$, phần tử $1 + \varepsilon^2$ khi tính ra bằng đúng 1. Ma trận $A^{\mathsf T}A$ tính được là ma trận suy biến $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, và phương pháp trả về $\sigma_2 = 0$, không có chữ số nào đúng. Theo nghĩa này, bản thân ma trận $A$ ở xa các ma trận suy biến: hai cột của nó độc lập tuyến tính, tạo với nhau một góc khoảng $10^{-9}$ radian.
:::

Một phương pháp tốt làm việc trực tiếp trên $A$ và chỉ biến đổi nó bằng các ma trận trực giao, vốn giữ nguyên độ dài nên không khuếch đại sai số làm tròn. Phương pháp của gói Go là phương pháp Jacobi một phía của Hestenes [@hestenes1958]. Nó áp dụng các phép quay phẳng lên các cột của $A$ cho đến khi các cột trực giao với nhau. Nếu $AV = W$ có các cột trực giao $\mathbf{w}_1, \dots, \mathbf{w}_n$ và $V$ là ma trận trực giao thì $\sigma_i = \lVert \mathbf{w}_i \rVert$, các cột $\mathbf{u}_i = \mathbf{w}_i/\sigma_i$ trực chuẩn, và $A = W V^{\mathsf T} = U\Sigma V^{\mathsf T}$.

Mỗi phép quay tác động lên hai cột $\mathbf{w}_p$ và $\mathbf{w}_q$. Đó là phép quay của phương pháp Jacobi ở @sec:rayleigh, áp dụng cho phần cỡ $2 \times 2$ của ma trận $W^{\mathsf T}W$ ứng với $p$ và $q$:
$$ \begin{bmatrix} \alpha & \gamma \\ \gamma & \beta \end{bmatrix} = \begin{bmatrix} \mathbf{w}_p \cdot \mathbf{w}_p & \mathbf{w}_p \cdot \mathbf{w}_q \\ \mathbf{w}_p \cdot \mathbf{w}_q & \mathbf{w}_q \cdot \mathbf{w}_q \end{bmatrix} . $$
Các cột mới là $c\,\mathbf{w}_p - s\,\mathbf{w}_q$ và $s\,\mathbf{w}_p + c\,\mathbf{w}_q$, và tích vô hướng của chúng là $cs(\alpha - \beta) + (c^2 - s^2)\gamma$. Như trong @eq:jacobi-angle, tích này bằng không với $t = s/c$, trong đó $\zeta = (\beta - \alpha)/(2\gamma)$ và
$$ t = \frac{\operatorname{sign}\zeta}{|\zeta| + \sqrt{\zeta^2 + 1}} , \qquad c = \frac{1}{\sqrt{t^2 + 1}} , \qquad s = tc . $$ {#eq:svd-jacobi-angle}
Cùng phép quay đó tác động lên các cột $p$ và $q$ của $V$, ma trận ban đầu là ma trận đơn vị.

::: algorithm alg:svd-jacobi (Phương pháp Jacobi một phía)
1. đặt $W = A$ và $V = I$
2. lặp các vòng quét cho đến khi không còn cặp cột nào của $W$ cần quay
3. | với mỗi cặp $p < q$
4. | | nếu $\mathbf{w}_p$ và $\mathbf{w}_q$ không trực giao, tìm $c$, $s$ theo @eq:svd-jacobi-angle
5. | | quay các cột $p$, $q$ của $W$ và của $V$
6. đặt $\sigma_j = \lVert \mathbf{w}_j \rVert$ và $\mathbf{u}_j = \mathbf{w}_j/\sigma_j$ với $\sigma_j > 0$
7. sắp xếp các $\sigma_j$ theo thứ tự giảm dần, cùng với các cột của $U$ và $V$
:::

Trong Go, phép quay tính ba tích vô hướng rồi quay hai cột. Một cặp được coi là trực giao khi $|\gamma| \le \text{tol}\sqrt{\alpha\beta}$, hoặc khi $\gamma$ ở mức sai số làm tròn của cả ma trận: các cột đã bằng không sai khác sai số làm tròn thì không cần xử lý thêm.

```go file=examples/A1/svd/svd.go region=rotate
alpha, beta, gamma := 0.0, 0.0, 0.0 // the entries pp, qq, pq of U^T U
for i := range u {
    alpha += u[i][p] * u[i][p]
    beta += u[i][q] * u[i][q]
    gamma += u[i][p] * u[i][q]
}
if math.Abs(gamma) <= tol*math.Sqrt(alpha*beta) || math.Abs(gamma) <= floor {
    return false
}
zeta := (beta - alpha) / (2 * gamma)
t := 1 / (math.Abs(zeta) + math.Sqrt(zeta*zeta+1))
if zeta < 0 {
    t = -t
}
c := 1 / math.Sqrt(t*t+1)
s := t * c
for i := range u {
    uip, uiq := u[i][p], u[i][q]
    u[i][p], u[i][q] = c*uip-s*uiq, s*uip+c*uiq
}
for i := range v {
    vip, viq := v[i][p], v[i][q]
    v[i][p], v[i][q] = c*vip-s*viq, s*vip+c*viq
}
return true
```

Hàm `SVD` làm việc với ma trận có số hàng không ít hơn số cột; với một ma trận rộng, nó phân tích $A^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}$ rồi đổi vai trò của $U$ và $V$. Hàm chạy các vòng quét cho đến khi cả một vòng quét không thực hiện phép quay nào, rồi đọc ra các giá trị kỳ dị là độ dài của các cột.

```go file=examples/A1/svd/svd.go region=sweep
m, n := len(a), len(a[0])
u, v = clone(a), zeros(n, n)
for i := range v {
    v[i][i] = 1
}
tol := float64(m) * 1e-16
floor := 0.0 // (tol times the Frobenius norm of a), squared
for i := range a {
    for j := range a[i] {
        floor += a[i][j] * a[i][j]
    }
}
floor *= tol * tol
for sweeps = 1; sweeps <= 40; sweeps++ {
    rotated := false
    for p := 0; p < n-1; p++ { // one sweep: every pair p < q once
        for q := p + 1; q < n; q++ {
            if rotate(u, v, p, q, tol, floor) {
                rotated = true
            }
        }
    }
    if !rotated {
        break
    }
}
sigma = make([]float64, n)
for j := range sigma { // the lengths of the columns are the singular values
    for i := 0; i < m; i++ {
        sigma[j] += u[i][j] * u[i][j]
    }
    sigma[j] = math.Sqrt(sigma[j])
    for i := 0; i < m && sigma[j] > 0; i++ {
        u[i][j] /= sigma[j]
    }
}
sortColumns(u, sigma, v)
return u, sigma, v, sweeps
```

Với ma trận Läuchli, phép quay đầu tiên có $\alpha = \beta = 1$ và $\gamma = 1$, nên $\zeta = 0$, $t = 1$ và $c = s = 1/\sqrt2$. Cột thứ nhất mới là $(\mathbf{w}_1 - \mathbf{w}_2)/\sqrt2 = (0, \varepsilon, -\varepsilon)/\sqrt2$, có độ dài đúng bằng $\varepsilon$. Phép trừ $1 - 1$ là chính xác, và không chữ số nào của $\varepsilon$ bị mất. Phép kiểm thử của gói đo cả hai cách:

```go file=examples/A1/svd/svd_test.go region=lauchli
const eps = 1e-9
a := Matrix{{1, 1}, {eps, 0}, {0, eps}}
// The way through A^T A: its entries are 1 + eps², 1, 1, 1 + eps².
ata := mul(Transpose(a), a)
if ata[0][0] != 1 { // 1 + 1e-18 rounds to 1
    t.Fatalf("A^T A = %v", ata)
}
// The eigenvalues of [[p, 1], [1, p]] are p + 1 and p - 1.
lambda2 := ata[0][0] - ata[0][1]
if lambda2 != 0 {
    t.Fatalf("lambda2 = %g", lambda2)
}
// The way through one-sided Jacobi, on A itself.
_, sigma, _, _ := SVD(a)
if math.Abs(sigma[1]-eps) > 1e-15*eps {
    t.Fatalf("sigma2 = %g, want %g", sigma[1], eps)
}
```

Phép kiểm thử thành công: cách đi qua $A^{\mathsf T}A$ cho $\sigma_2 = 0$, còn phương pháp Jacobi một phía cho $\sigma_2 = 10^{-9}$ với sai số không quá một phần $10^{15}$. Các phép kiểm thử khác kiểm tra $A = U\Sigma V^{\mathsf T}$, $U^{\mathsf T}U = I$ và $V^{\mathsf T}V = I$ trên các ma trận ngẫu nhiên với nhiều cỡ khác nhau. Một vòng quét thực hiện $n(n - 1)/2$ phép quay, mỗi phép quay tốn khoảng $7m + 4n$ phép nhân. Với một ma trận ngẫu nhiên, vài vòng quét là đủ, vì sự hội tụ trở thành hội tụ bậc hai, như ở phương pháp Jacobi đối xứng. Bức ảnh cỡ $128 \times 128$ của @sec:image-compression cần 13 vòng quét.

Các thư viện như LAPACK dùng một phương pháp khác, của Golub và Kahan [@golub1965]. Phương pháp này trước hết đưa $A$ về một ma trận hai đường chéo bằng các phép phản xạ Householder, như ở @sec:householder, rồi tìm các giá trị kỳ dị của ma trận hai đường chéo bằng một dạng của thuật toán QR. Nó nhanh hơn với các ma trận lớn, và nó cũng không bao giờ lập $A^{\mathsf T}A$ [@golubvanloan2013, Chapter 8]. Phương pháp Jacobi một phía chậm hơn nhưng ngắn gọn, và nó tìm các giá trị kỳ dị nhỏ với độ chính xác tương đối cao.

::: check chk:svd-decomposition
1. Tìm SVD của $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, ở dạng đầy đủ và dạng rút gọn.
2. Kiểm tra rằng $\mathbf{u}_2 = (-3, 1)/\sqrt{10}$ và $\mathbf{v}_2 = (-1, 1)/\sqrt2$ thỏa mãn cả hai phương trình của @def:singular-vectors với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ và $\sigma_2 = \sqrt5$.
3. Một ma trận có một giá trị kỳ dị $10^{-10}$ và một giá trị kỳ dị 1. Ma trận $A^{\mathsf T}A$ có những trị riêng nào, và điều gì xảy ra với trị riêng nhỏ trong `float64`?
:::
