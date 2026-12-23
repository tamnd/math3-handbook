---
title: Cơ sở đối ngẫu
source: content/A2-advanced-linear-algebra/03-duality/02-dual-basis.md
source_hash: "969d7873"
translator: agent
reviewed_by: ""
---

Một cơ sở của $V$ cho ta các tọa độ, và mỗi tọa độ là một phiếm hàm. Các phiếm hàm tọa độ này tạo thành một cơ sở của $V^{*}$ khi $V$ hữu hạn chiều. Mục này chứng minh điều đó, và tính cơ sở đối ngẫu của một cơ sở của $F^n$.

## Tọa độ là phiếm hàm

Cho $b_1, \dots, b_n$ là một cơ sở của $V$. Mỗi $v$ trong $V$ viết được thành $v = c_1 b_1 + \dots + c_n b_n$ với đúng một danh sách vô hướng, là các [[coordinate-vector|tọa độ]] của nó. Ánh xạ $v \mapsto c_i$ là tuyến tính, vì tọa độ của $u + v$ là tổng các tọa độ. Nó gửi $b_i$ tới 1 và các $b_j$ khác tới 0.

::: definition def:dual-basis (Cơ sở đối ngẫu)
Cho $b_1, \dots, b_n$ là một cơ sở của $V$. **Cơ sở đối ngẫu** là danh sách các phiếm hàm $\varphi_1, \dots, \varphi_n$ với
$$ \varphi_i(b_j) = \delta_{ij} = \begin{cases} 1 & \text{nếu } i = j , \\ 0 & \text{nếu } i \neq j . \end{cases} $$ {#eq:dual-delta}
:::

::: lean def:dual-basis
:::

Theo @thm:fld-free-on-basis, có đúng một ánh xạ tuyến tính $\varphi_i \colon V \to F$ nhận các giá trị này trên cơ sở, nên định nghĩa có nghĩa. Phiếm hàm $\varphi_i$ là tọa độ thứ $i$: $\varphi_i(v) = c_i$. Ký hiệu $\delta_{ij}$ là ký hiệu delta Kronecker.

::: theorem thm:dual-basis (Cơ sở đối ngẫu là một cơ sở)
Cho $b_1, \dots, b_n$ là một cơ sở của $V$, với cơ sở đối ngẫu $\varphi_1, \dots, \varphi_n$. Khi đó $\varphi_1, \dots, \varphi_n$ là một cơ sở của $V^{*}$, và với mỗi $\varphi$ trong $V^{*}$ và mỗi $v$ trong $V$
$$ \varphi = \sum_{i=1}^{n} \varphi(b_i) \, \varphi_i , \qquad v = \sum_{i=1}^{n} \varphi_i(v) \, b_i . $$ {#eq:dual-expansions}
Nói riêng, $\dim V^{*} = \dim V$.
:::

::: proof
Công thức thứ hai nói rằng $\varphi_i(v)$ là tọa độ thứ $i$ của $v$, điều ta đã thấy ở trên. Với công thức thứ nhất, cả hai vế là các ánh xạ tuyến tính $V \to F$, và trên $b_j$ vế phải cho $\sum_i \varphi(b_i) \delta_{ij} = \varphi(b_j)$. Hai ánh xạ tuyến tính trùng nhau trên một cơ sở thì bằng nhau (@thm:fld-free-on-basis). Vậy các $\varphi_i$ sinh ra $V^{*}$. Chúng độc lập: nếu $\sum_i a_i \varphi_i = 0$, áp dụng hai vế vào $b_j$ để được $a_j = 0$.
:::

::: lean thm:dual-basis
:::

Công thức thứ nhất của @eq:dual-expansions nói rằng tọa độ của một phiếm hàm trong cơ sở đối ngẫu là các giá trị của nó trên cơ sở. Hai công thức là ảnh gương của nhau.

## Cơ sở đối ngẫu của F^n

Cho $b_1, \dots, b_n$ là một cơ sở của $F^n$, và cho $B$ là ma trận có các cột $b_1, \dots, b_n$. Nó khả nghịch. Theo @ex:dual-rows, mỗi phiếm hàm $\varphi_i$ là một hàng. Các điều kiện @eq:dual-delta nói rằng hàng $i$ nhân với cột $j$ của $B$ bằng $\delta_{ij}$. Đặt các hàng $\varphi_1, \dots, \varphi_n$ vào một ma trận $\Phi$. Khi đó các điều kiện nói rằng $\Phi B = I$, tức là $\Phi = B^{-1}$.

::: algorithm alg:dual-basis (Cơ sở đối ngẫu của một cơ sở của F^n)
1. lập ma trận cỡ $n \times 2n$ là $[B \mid I]$, trong đó các cột của $B$ là $b_1, \dots, b_n$
2. đưa nó về dạng bậc thang rút gọn bằng @alg:fld-rref
3. nếu khối bên trái không phải là $I$, dừng: các $b_j$ không phải là một cơ sở
4. khối bên phải là $B^{-1}$; trả về các hàng $\varphi_1, \dots, \varphi_n$ của nó
:::

```go file=examples/A2/dual/dual.go region=dualbasis
m := make([][]E, n) // the n by 2n matrix [B | I]
for i := 0; i < n; i++ {
    m[i] = make([]E, 2*n)
    for j := 0; j < n; j++ {
        m[i][j] = b[j][i] // column j of B is the vector b_j
        m[i][n+j] = f.Zero()
    }
    m[i][n+i] = f.One()
}
r, piv := field.RREF(f, m)
if len(piv) < n || piv[n-1] != n-1 {
    return nil, ErrNotBasis // B is singular
}
phi := make([][]E, n) // r is [I | B^-1]; row i of B^-1 is phi_i
for i := 0; i < n; i++ {
    phi[i] = r[i][n:]
}
```

Chương trình chạy trên mọi trường của Chương 1. Các phép thử của nó kiểm tra $\varphi_i(b_j) = \delta_{ij}$ với các cơ sở ngẫu nhiên của $\mathbb{F}_7^4$ và của $\mathbb{Q}^3$. Chi phí là chi phí của một lần rút gọn hàng, khoảng $n^3$ phép toán.

::: example ex:dual-skew (Một cơ sở xiên của mặt phẳng)
Lấy $b_1 = (2, 1)$ và $b_2 = (1, 1)$ trong $\mathbb{R}^2$. Khi đó
$$ B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \qquad B^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}, $$
nên $\varphi_1(x, y) = x - y$ và $\varphi_2(x, y) = -x + 2y$. Kiểm tra: $\varphi_1(b_1) = 1$, $\varphi_1(b_2) = 0$, $\varphi_2(b_1) = 0$, $\varphi_2(b_2) = 1$. Vectơ $v = (3, 1)$ có các tọa độ $\varphi_1(v) = 2$ và $\varphi_2(v) = -1$, và đúng là $2 b_1 - b_2 = (3, 1)$.
:::

@fig:dual-basis-skew vẽ ví dụ này. Đường mức $\varphi_1 = 0$ là đường thẳng qua $b_2$, và đường $\varphi_1 = 1$ đi qua đầu mút của $b_1$. Vậy $\varphi_1$ đo một vectơ đi được bao xa theo hướng của $b_1$, khi đếm dọc theo hướng của $b_2$.

::: figure fig:dual-basis-skew {fig=a2-dual-basis-skew width=1}
Cơ sở đối ngẫu của $b_1 = (2, 1)$, $b_2 = (1, 1)$. (a) Các đường mức của $\varphi_1 = x - y$ song song với $b_2$; đường $\varphi_1 = 0$ chứa $b_2$ và đường $\varphi_1 = 1$ chứa đầu mút của $b_1$. (b) Các đường mức của $\varphi_2 = -x + 2y$ song song với $b_1$, với vai trò được đổi cho nhau.
:::

::: pitfall pit:dual-depends-on-all (Phiếm hàm $\varphi_1$ phụ thuộc vào toàn bộ cơ sở)
Dễ nghĩ rằng $\varphi_1$ được xác định bởi $b_1$. Không phải vậy. Giữ $b_1 = (2, 1)$ từ @ex:dual-skew và thay $b_2$ bằng $(0, 1)$. Ma trận nghịch đảo mới cho $\varphi_1(x, y) = x/2$, không phải $x - y$. Các đường mức của $\varphi_1$ song song với $b_2$, nên chúng xoay khi $b_2$ xoay. Không có cái gọi là “phiếm hàm đối ngẫu với vectơ $b_1$” nếu không có phần còn lại của cơ sở.
:::

## Ma trận và vết

Không gian $F^{n \times n}$ có cơ sở gồm các ma trận đơn vị $E_{ij}$, với phần tử 1 ở vị trí $(i, j)$ và 0 ở các chỗ khác. Theo @thm:dual-basis, cơ sở đối ngẫu gồm các phiếm hàm lấy phần tử $X \mapsto x_{ij}$. Vậy mỗi phiếm hàm trên $F^{n \times n}$ là $f(X) = \sum_{i, j} f(E_{ij}) \, x_{ij}$. Quy tắc nhân $E_{ij} E_{kl} = \delta_{jk} E_{il}$ khi đó xác định hẳn vết.

::: proposition prop:dual-trace-unique (Vết là phiếm hàm duy nhất có f(XY) = f(YX)) {lean="none: Mathlib có vết, nhưng không có tính chất này, tính chất xác định vết sai khác một vô hướng; chứng minh là một phép tính với các ma trận đơn vị"}
Cho $f$ là một phiếm hàm trên $F^{n \times n}$ với $f(XY) = f(YX)$ với mọi ma trận $X$ và $Y$. Khi đó $f = c \operatorname{tr}$ với một vô hướng $c$.
:::

::: proof
Cho $i \neq j$. Khi đó $E_{ij} = E_{ii} E_{ij}$, trong khi $E_{ij} E_{ii} = 0$, nên $f(E_{ij}) = f(E_{ij} E_{ii}) = f(0) = 0$. Tiếp theo, $E_{ij} E_{ji} = E_{ii}$ và $E_{ji} E_{ij} = E_{jj}$, nên $f(E_{ii}) = f(E_{jj})$. Gọi giá trị chung này là $c$. Khi đó $f(X) = \sum_{i, j} f(E_{ij}) x_{ij} = c \sum_i x_{ii} = c \operatorname{tr} X$.
:::

Vết có $\operatorname{tr}(XY) = \operatorname{tr}(YX)$, nên mệnh đề nói rằng, sai khác một hệ số, nó là phiếm hàm duy nhất có quy tắc này. Đây là một lý do vì sao vết xuất hiện thường xuyên đến vậy: ta buộc phải gặp nó.

## Vô hạn chiều

Trong @thm:dual-basis cơ sở là hữu hạn, và chứng minh dùng điều này ở công thức thứ nhất của @eq:dual-expansions, một tổng hữu hạn. Không có nó thì định lý sai.

::: example ex:dual-polys-not-basis (Các phiếm hàm hệ số không sinh ra không gian đối ngẫu)
Cho $V = F[x]$ với cơ sở $1, x, x^2, \dots$, và cho $\varphi_k$ là phiếm hàm đọc hệ số của $x^k$. Các $\varphi_k$ này thỏa mãn @eq:dual-delta và độc lập. Chúng không sinh ra $V^{*}$. Phiếm hàm $\operatorname{ev}_1(p) = p(1)$, tổng của mọi hệ số, không phải là một tổ hợp hữu hạn $\sum_{k \leq N} a_k \varphi_k$: một tổ hợp như vậy bằng 0 trên $x^{N+1}$, trong khi $\operatorname{ev}_1(x^{N+1}) = 1$.
:::

Vậy trong trường hợp vô hạn chiều, các phiếm hàm tọa độ độc lập, nhưng $V^{*}$ lớn hơn bao tuyến tính của chúng. Một phiếm hàm trên $F[x]$ được chọn tự do trên cơ sở $x^k$, nên nó có thể nhận bất kỳ giá trị $\varphi(x^k)$ nào, với vô hạn giá trị khác không. Một bài tập mức 4 chỉ ra rằng $V^{*}$ thậm chí có số chiều lớn hơn $V$.

::: check chk:dual-basis
1. Tìm cơ sở đối ngẫu của $b_1 = (1, 0)$, $b_2 = (1, 1)$ trong $\mathbb{R}^2$.
2. Với cơ sở đối ngẫu này, tìm tọa độ của $v = (5, 3)$.
3. Cho $\varphi_1, \varphi_2, \varphi_3$ là cơ sở đối ngẫu của một cơ sở của $V$. Viết phiếm hàm $\varphi$ với $\varphi(b_1) = 2$, $\varphi(b_2) = 0$, $\varphi(b_3) = -1$ trong cơ sở đối ngẫu.
:::
