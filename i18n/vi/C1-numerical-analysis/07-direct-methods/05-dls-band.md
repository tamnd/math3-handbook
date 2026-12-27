---
title: Hệ xác định dương, hệ băng và hệ ba đường chéo
source: content/C1-numerical-analysis/07-direct-methods/05-dls-band.md
source_hash: "87add348"
translator: agent
reviewed_by: ""
---

Spline bậc ba tự nhiên của Chương 3 với 1,000 nút cần nghiệm của hệ @eq:itp-spline-system cấp 999. LU dày đặc sẽ tốn $\frac{2}{3} \cdot 999^{3} \approx 6.6 \cdot 10^{8}$ flop cho nó. Nhưng mỗi hàng có không quá ba phần tử khác không, nằm sát đường chéo, và phép khử không bao giờ cần động đến các số không ở xa đường chéo. Khi đó phép giải tốn khoảng $8 \cdot 999 \approx 8{,}000$ flop, và như ta chứng minh dưới đây, không cần đổi hàng. Mục này gom lại các cấu trúc làm cho phép khử rẻ hơn hoặc an toàn hơn: ma trận xác định dương, ma trận băng và ma trận chéo trội.

## Ma trận băng

::: definition def:dls-band (Ma trận băng)
Một ma trận $n \times n$ $A$ là một **ma trận băng** với độ rộng băng dưới $p$ và độ rộng băng trên $q$ nếu $a_{ij} = 0$ mỗi khi $i > j + p$ hoặc $j > i + q$. Một ma trận băng với $p = q = 1$ là một **ma trận ba đường chéo**.
:::

::: lean def:dls-band
:::

Ví dụ: ma trận của @eq:itp-spline-system là ma trận ba đường chéo. Ma trận của sai phân cấp hai $-u_{i - 1} + 2u_i - u_{i + 1}$ trên một đường thẳng là ma trận ba đường chéo; trên một lưới vuông gồm $m \times m$ điểm, được đánh số theo từng hàng, nó là một ma trận băng với $p = q = m$.

Phản ví dụ: một ma trận có hàng cuối và cột cuối đầy đủ và là ma trận đường chéo ở những chỗ khác (một mũi tên chỉ xuống dưới và sang phải) có độ rộng băng $n - 1$, mặc dù nó chỉ có $3n - 2$ phần tử khác không. Độ rộng băng phụ thuộc vào thứ tự của các ẩn.

::: proposition prop:dls-band-lu (LU của một ma trận băng) {lean="none: chứng minh dài: quy nạp trên các bước khử, theo dõi các phần tử bằng 0"}
Cho $A$ có độ rộng băng dưới $p$ và độ rộng băng trên $q$.

1. Nếu phép khử không chọn trụ chạy đến cùng, thì $L$ có độ rộng băng dưới $p$, $U$ có độ rộng băng trên $q$, và phép phân tích tốn không quá $n(2pq + p)$ flop.
2. Với chọn trụ một phần, $U$ có độ rộng băng trên không quá $p + q$, và mỗi cột của $L$ có không quá $p$ phần tử khác không dưới đường chéo.
:::

::: proof
(1) Quy nạp theo bước $k$. Giả sử khối còn lại có dạng băng. Cột $k$ chỉ có các phần tử khác không ở các hàng $k, \dots, k + p$ và hàng $k$ chỉ ở các cột $k, \dots, k + q$. Vậy bước $k$ tính không quá $p$ nhân tử, mỗi nhân tử bằng một phép chia, và chỉ thay đổi các phần tử $(i, j)$ với $k < i \le k + p$ và $k < j \le k + q$, mỗi phần tử bằng một phép nhân và một phép trừ. Với một phần tử như vậy, $i - j \le (k + p) - (k + 1) < p$ và $j - i \le (k + q) - (k + 1) < q$, nên mọi phần tử bị thay đổi đều nằm trong băng và các số không bên ngoài băng vẫn là số không. Vậy dạng băng được giữ nguyên, và bước $k$ tốn không quá $p + 2pq$ flop.

(2) Ở bước $k$, các ứng viên cho phần tử trụ nằm ở các hàng $k, \dots, k + p$. Hàng $k + p$ có các phần tử khác không đến cột $k + p + q$, nên sau phép đổi chỗ, hàng $k$ của $U$ có các phần tử khác không đến cột $k + p + q$. Các nhân tử của bước $k$ là các phần tử ở các hàng $k + 1, \dots, k + p$ của cột $k$, nên mỗi cột của $L$ có không quá $p$ nhân tử như vậy. Một phép quy nạp theo $k$ cho thấy hàng $i$ của mọi khối còn lại chỉ có các phần tử khác không đến cột $i + p + q$ (@exr:dls-band-pivot).
:::

Với $p, q \ll n$, chi phí $2npq$ tuyến tính theo $n$, và bộ nhớ là $n(p + q + 1)$ số thay vì $n^{2}$. @fig:dls-band cho thấy các mẫu cho một ma trận với $p = 2$ và $q = 1$.

::: figure fig:dls-band {fig=c1-dls-band width=0.95}
Mẫu các phần tử khác không của một ma trận băng ngẫu nhiên $10 \times 10$ với $p = 2$ và $q = 1$ (a), của các nhân tử $L$ (b) và $U$ (c) của phép khử không chọn trụ, và của $U$ với chọn trụ một phần (d). Không chọn trụ thì các nhân tử nằm trong băng. Khi chọn trụ, một hàng ở cách tối đa $p$ vị trí bên dưới có thể trở thành hàng trụ, và $U$ có độ rộng băng trên $p + q = 3$; các phần tử của (d) nằm ngoài băng của $U$ ở (c) có màu nhấn.
:::

## Ma trận xác định dương

Với một ma trận đối xứng [[positive-definite|xác định dương]], [[cholesky-factorization|phân tích Cholesky]] $A = LL^{\mathsf T}$ của A1 (@thm:cholesky) không cần chọn trụ, tốn $\frac{1}{3} n^{3}$ flop, bằng một nửa LU, và giữ nguyên mọi cấu trúc băng của $A$. Hàm Go `Cholesky` tính $L$ theo từng cột, và trả về một lỗi nếu một phần tử trụ không dương:

```go file=examples/C1/linsys/linsys.go region=cholesky
for j := 0; j < n; j++ {
    s := A[j][j]
    for k := 0; k < j; k++ {
        s -= L[j][k] * L[j][k]
    }
    if s <= 0 {
        return nil, ErrNotPositive
    }
    L[j][j] = math.Sqrt(s)
    for i := j + 1; i < n; i++ {
        t := A[i][j]
        for k := 0; k < j; k++ {
            t -= L[i][k] * L[j][k]
        }
        L[i][j] = t / L[j][j]
    }
}
```

Không cần chọn trụ vì các phần tử không thể tăng lên. Hàng $i$ của $L L^{\mathsf T} = A$ cho $\sum_{k \le i} l_{ik}^{2} = a_{ii}$, nên $\lvert l_{ik} \rvert \le \sqrt{a_{ii}}$ với mọi $k$. Các sai số làm tròn bị chặn theo cùng cách.

::: theorem thm:dls-cholesky-stable (Sai số ngược của Cholesky) {lean="none: chứng minh dài: quy nạp trên các cột trong mô hình chuẩn của thư viện này"}
Cho $A$ là ma trận đối xứng xác định dương cấp $n$ với $(n + 1) u < 1$, và giả sử phép phân tích Cholesky trong dấu phẩy động chạy đến cùng với nhân tử được tính $\hat{L}$. Khi đó $\hat{L} \hat{L}^{\mathsf T} = A + \Delta A$ với
$$ \lvert \Delta a_{ij} \rvert \le \frac{\gamma_{n + 1}}{1 - \gamma_{n + 1}} \sqrt{a_{ii} a_{jj}} \quad \text{với mọi } i, j . $$
:::

::: proof
Chứng minh của @thm:dls-wilkinson áp dụng được cho các vòng lặp của `Cholesky` với một thay đổi: phần tử đường chéo là $\hat{l}_{jj} = \operatorname{fl}(\sqrt{s})$, và phép khai căn thêm một thừa số làm tròn nữa. Vậy $\lvert \Delta A \rvert \le \gamma_{n + 1} \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T}$. Viết $\ell_i$ cho hàng $i$ của $\hat{L}$. Theo bất đẳng thức Cauchy-Schwarz, $(\lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T})_{ij} = \sum_k \lvert \hat{l}_{ik} \rvert \lvert \hat{l}_{jk} \rvert \le \lVert \ell_i \rVert_2 \lVert \ell_j \rVert_2$. Phần tử đường chéo của khẳng định thứ nhất cho $\lVert \ell_i \rVert_2^{2} = a_{ii} + \Delta a_{ii} \le a_{ii} + \gamma_{n + 1} \lVert \ell_i \rVert_2^{2}$, nên $\lVert \ell_i \rVert_2^{2} \le a_{ii}/(1 - \gamma_{n + 1})$. Do đó $\lvert \Delta a_{ij} \rvert \le \gamma_{n + 1} \sqrt{a_{ii} a_{jj}}/(1 - \gamma_{n + 1})$.
:::

Cận này không có hệ số tăng trưởng, nên Cholesky ổn định ngược với mọi ma trận xác định dương. Phép phân tích chạy đến cùng khi $\kappa_2(A) u$ đủ nhỏ so với một lũy thừa của $n$ [@higham2002, Chapter 10]. Nếu không, phép làm tròn có thể làm một phần tử trụ trở thành âm, và ma trận có điều kiện quá xấu so với độ chính xác. Phép giải với $\hat{L}$ và $\hat{L}^{\mathsf T}$ có sai số ngược cùng loại (@exr:dls-cholesky-solve).

## Tính chéo trội

::: definition def:dls-diagonally-dominant (Chéo trội ngặt)
Một ma trận vuông $A$ là **chéo trội ngặt** theo hàng nếu $\lvert a_{ii} \rvert > \sum_{j \ne i} \lvert a_{ij} \rvert$ với mọi $i$, và theo cột nếu $A^{\mathsf T}$ chéo trội ngặt theo hàng.
:::

::: lean def:dls-diagonally-dominant
:::

Ví dụ: ma trận spline có phần tử đường chéo $2(h_{i - 1} + h_i)$ và tổng ngoài đường chéo $h_{i - 1} + h_i$, nên nó chéo trội ngặt theo hàng. Ma trận của sai phân cấp hai, với các hàng $(-1, 2, -1)$, thì không: đẳng thức xảy ra ở các hàng bên trong. Thay vào đó, nó xác định dương.

::: theorem thm:dls-diagonal-dominance (Phép khử trên các ma trận chéo trội)
Cho $A$ chéo trội ngặt theo hàng. Khi đó phép khử không chọn trụ chạy đến cùng, mọi khối còn lại đều chéo trội ngặt theo hàng, và hệ số tăng trưởng thỏa mãn $\rho_n \le 2$.
:::

::: proof
Xét bước đầu tiên; các bước khác là cùng bước đó trên khối còn lại. Vì $\lvert a_{11} \rvert > \sum_{j \ge 2} \lvert a_{1j} \rvert \ge 0$, phần tử trụ khác không. Các phần tử mới là $a'_{ij} = a_{ij} - a_{i1} a_{1j} / a_{11}$ với $i, j \ge 2$. Với một hàng $i \ge 2$,
$$ \sum_{j \ge 2, \, j \ne i} \lvert a'_{ij} \rvert \le \sum_{j \ge 2, \, j \ne i} \lvert a_{ij} \rvert + \frac{\lvert a_{i1} \rvert}{\lvert a_{11} \rvert} \sum_{j \ge 2, \, j \ne i} \lvert a_{1j} \rvert , \qquad \lvert a'_{ii} \rvert \ge \lvert a_{ii} \rvert - \frac{\lvert a_{i1} \rvert}{\lvert a_{11} \rvert} \lvert a_{1i} \rvert . $$
Trừ vế với vế: $\lvert a'_{ii} \rvert - \sum_{j \ge 2, j \ne i} \lvert a'_{ij} \rvert \ge \lvert a_{ii} \rvert - \sum_{j \ge 2, j \ne i} \lvert a_{ij} \rvert - \frac{\lvert a_{i1} \rvert}{\lvert a_{11} \rvert} \sum_{j \ge 2} \lvert a_{1j} \rvert \ge \lvert a_{ii} \rvert - \sum_{j \ne i} \lvert a_{ij} \rvert > 0$, trong đó ta dùng $\sum_{j \ge 2} \lvert a_{1j} \rvert \le \lvert a_{11} \rvert$. Vậy khối còn lại chéo trội ngặt theo hàng, và bằng quy nạp mọi phần tử trụ đều khác không.

Về sự tăng trưởng, cùng ước lượng đó mà không bỏ số hạng $j = i$ cho $\sum_{j \ge 2} \lvert a'_{ij} \rvert \le \sum_{j \ge 2} \lvert a_{ij} \rvert + \lvert a_{i1} \rvert = \sum_{j} \lvert a_{ij} \rvert$. Vậy tổng các giá trị tuyệt đối trong một hàng không bao giờ tăng trong quá trình khử, và mọi phần tử của mọi ma trận trung gian ở hàng $i$ đều không quá $\sum_j \lvert a_{ij} \rvert < 2 \lvert a_{ii} \rvert \le 2 \max \lvert a_{ij} \rvert$. Do đó $\rho_n \le 2$.
:::

::: lean thm:dls-diagonal-dominance
:::

Khi đó, theo @thm:dls-wilkinson và @cor:dls-normwise, phép khử không chọn trụ là ổn định ngược. Với một ma trận chéo trội ngặt theo cột, chọn trụ một phần hoàn toàn không đổi chỗ hàng nào (@exr:dls-dominance-columns), và một lần nữa $\rho_n \le 2$.

## Thuật toán Thomas

Với một ma trận ba đường chéo có đường chéo dưới $a_2, \dots, a_n$, đường chéo chính $b_1, \dots, b_n$ và đường chéo trên $c_1, \dots, c_{n - 1}$, các nhân tử của @prop:dls-band-lu là $L$ với đường chéo dưới $m_2, \dots, m_n$ và $U$ với đường chéo chính $u_1, \dots, u_n$ và đường chéo trên $c_i$ không đổi. Phép khử rút gọn thành ba hệ thức truy hồi ngắn.

::: proposition prop:dls-thomas (Thuật toán Thomas)
Nếu phép khử không chọn trụ trên ma trận ba đường chéo chạy đến cùng, thì nghiệm của $Ax = d$ được cho bởi
$$ u_1 = b_1 , \quad m_i = \frac{a_i}{u_{i - 1}} , \quad u_i = b_i - m_i c_{i - 1} , \quad y_1 = d_1 , \quad y_i = d_i - m_i y_{i - 1} \quad (i = 2, \dots, n) , $$
$$ x_n = \frac{y_n}{u_n} , \qquad x_i = \frac{y_i - c_i x_{i + 1}}{u_i} \quad (i = n - 1, \dots, 1) , $$
và tốn $8n - 7$ flop.
:::

::: proof
Các hệ thức truy hồi cho $m_i$ và $u_i$ là bước $i - 1$ của phép khử: chỉ một nhân tử khác không, và chỉ phần tử đường chéo của hàng kế tiếp thay đổi. Hệ thức truy hồi cho $y_i$ là phép thế xuôi với ma trận hai đường chéo đơn vị $L$, và dòng cuối là phép thế ngược với ma trận hai đường chéo $U$. Lượt xuôi tốn một phép chia, hai phép nhân và hai phép trừ cho mỗi $i \ge 2$, tức $5(n - 1)$ flop. Lượt ngược tốn $1 + 3(n - 1)$. Tổng cộng là $8(n - 1) + 1 = 8n - 7$.
:::

::: lean prop:dls-thomas
:::

Phép giải một hệ ba đường chéo bằng các hệ thức truy hồi này được gọi là **thuật toán Thomas**. Hàm Go `Thomas` ghi đè một bản sao của $d$ bởi $y$ rồi bởi $x$:

```go file=examples/C1/linsys/linsys.go region=thomas
u[0] = b[0]
for i := 1; i < n; i++ {
    m := a[i] / u[i-1] // the multiplier l_i
    u[i] = b[i] - m*c[i-1]
    x[i] -= m * x[i-1] // forward substitution, Ly = d
}
x[n-1] /= u[n-1]
for i := n - 2; i >= 0; i-- { // back substitution, Ux = y
    x[i] = (x[i] - c[i]*x[i+1]) / u[i]
}
```

Theo @thm:dls-diagonal-dominance, các hệ thức truy hồi là an toàn cho hệ spline của @prop:itp-spline-system và cho mọi ma trận ba đường chéo chéo trội ngặt. Chúng cũng an toàn cho các ma trận ba đường chéo xác định dương, vì phép khử không chọn trụ trên một ma trận xác định dương có $\rho_n \le 1$ (@exr:dls-cholesky-positive).

Phản ví dụ: với $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, thuật toán Thomas chia cho $u_1 = 0$, mặc dù ma trận là một phép hoán vị. Một hệ ba đường chéo tổng quát cần chọn trụ một phần, và khi đó $U$ có hai đường chéo trên.

::: pitfall pit:dls-band-inverse
Ma trận nghịch đảo của một ma trận băng nói chung là đầy. Ma trận nghịch đảo của ma trận ba đường chéo với các hàng $(-1, 2, -1)$ không có phần tử nào bằng không. Hãy lưu và dùng các nhân tử, vốn nằm trong băng.
:::

::: check chk:dls-band
1. Độ rộng băng dưới và trên của một ma trận hai đường chéo trên là bao nhiêu?
2. Thuật toán Thomas tốn bao nhiêu flop với $n = 1{,}000$?
3. Ma trận $\begin{pmatrix} 3 & 1 & 1 \\ 1 & 3 & 1 \\ 2 & 0 & 3 \end{pmatrix}$ có chéo trội ngặt theo hàng không? Theo cột thì sao?
:::
