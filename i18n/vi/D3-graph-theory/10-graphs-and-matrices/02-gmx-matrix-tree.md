---
title: Định lý ma trận-cây
source: content/D3-graph-theory/10-graphs-and-matrices/02-gmx-matrix-tree.md
source_hash: "1619538f"
translator: agent
reviewed_by: ""
---

D1 đã phát biểu không chứng minh rằng số cây khung của một đồ thị là một định thức con của ma trận Laplace của nó (@thm:tree-matrix-tree). Chứng minh cần một công thức cho định thức của tích hai ma trận chữ nhật.

## Công thức Cauchy-Binet

Cho $M$ là một ma trận $k \times m$ và $N$ là một ma trận $m \times k$. Khi đó $MN$ là ma trận vuông cỡ $k$. Với một tập $S \subseteq \{1, \dots, m\}$ có $|S| = k$, đặt $M_S$ là ma trận vuông gồm các cột của $M$ thuộc $S$, và $N^S$ là ma trận vuông gồm các hàng của $N$ thuộc $S$, mỗi ma trận theo thứ tự tăng dần. **Công thức Cauchy-Binet** viết $\det(MN)$ qua các định thức con này.

::: theorem thm:gmx-cauchy-binet (Công thức Cauchy-Binet) {lean="none: the Cauchy-Binet formula is not in Mathlib; the proof is long"}
Cho $M$ là một ma trận $k \times m$ và $N$ là một ma trận $m \times k$. Khi đó
$$ \det(MN) = \sum_{S} \det(M_S) \det(N^S) , $$ {#eq:gmx-cauchy-binet}
trong đó tổng lấy trên các tập $S \subseteq \{1, \dots, m\}$ có cỡ $k$. Nếu $k > m$, tổng là rỗng và $\det(MN) = 0$.
:::

::: proof
Theo công thức theo các hoán vị (@thm:det-formula),
$$ \det(MN) = \sum_{\sigma} \operatorname{sgn}\sigma \prod_{i=1}^{k} \sum_{j=1}^{m} M_{ij} N_{j\sigma(i)} = \sum_{f} \Big( \prod_{i=1}^{k} M_{i f(i)} \Big) \sum_{\sigma} \operatorname{sgn}\sigma \prod_{i=1}^{k} N_{f(i)\sigma(i)} , $$
trong đó $f$ chạy qua mọi ánh xạ từ $\{1, \dots, k\}$ tới $\{1, \dots, m\}$. Tổng bên trong là định thức của ma trận gồm các hàng $f(1), \dots, f(k)$ của $N$. Nếu $f$ không đơn ánh, ma trận này có hai hàng bằng nhau và định thức của nó bằng 0. Một $f$ đơn ánh với ảnh $S = \{s_1 < \dots < s_k\}$ có dạng $f(i) = s_{\pi(i)}$ với một hoán vị $\pi$ duy nhất, và tổng bên trong bằng $\operatorname{sgn}\pi \det(N^S)$. Với $S$ cố định, tổng của $\operatorname{sgn}\pi \prod_i M_{i s_{\pi(i)}}$ trên mọi $\pi$ là $\det(M_S)$. Điều này cho @eq:gmx-cauchy-binet. Nếu $k > m$, không ánh xạ nào là đơn ánh, và cả hai vế đều bằng 0.
:::

Với $k = m$ công thức chính là quy tắc tích $\det(MN) = \det M \det N$ (@thm:det-product).

## Các định thức con của ma trận liên thuộc

Trong mục này và mục sau, một đồ thị có thể có cạnh bội, nhưng không có khuyên. Khi đó $a_{ij}$ là số cạnh nối $i$ và $j$, và chứng minh $L = B^{\mathsf T}B$ trong A1 vẫn đúng không cần sửa. Cố định một hướng trên mỗi cạnh, và đặt $B$ là ma trận liên thuộc. Với một đỉnh $v$, đặt $B_v$ là $B$ sau khi xóa cột của $v$. Với một tập $F$ gồm $n - 1$ cạnh, đặt $B_v[F]$ là ma trận vuông gồm các hàng của $B_v$ thuộc $F$.

::: proposition prop:gmx-incidence-minors (Các định thức con của ma trận liên thuộc) {lean="none: needs the minors of the incidence matrix and spanning trees; the proof is long"}
Cho $F$ là một tập gồm $n - 1$ cạnh của $G$. Nếu $F$ là tập cạnh của một cây khung, thì $\det B_v[F] = \pm 1$. Nếu không, $\det B_v[F] = 0$.
:::

::: proof
Giả sử $F$ không phải là một cây khung. Khi đó đồ thị $(V, F)$ không liên thông, vì $n - 1$ cạnh nối liền $n$ đỉnh thì tạo thành một cây (@thm:tree-characterizations). Đặt $C$ là một thành phần liên thông của $(V, F)$ không chứa $v$. Mỗi cạnh của $F$ có cả hai đầu trong $C$ hoặc không có đầu nào trong $C$. Vậy trong mỗi hàng của $B_v[F]$, các phần tử ở các cột của $C$ có tổng bằng $1 - 1 = 0$ hoặc bằng $0$. Tổng các cột của $C$ là vectơ không, và $\det B_v[F] = 0$.

Giả sử $F$ là một cây khung $T$. Ta quy nạp theo $n$; với $n = 1$ ma trận là rỗng và định thức của nó bằng 1. Với $n \ge 2$ cây có hai lá, nên nó có một lá $u \ne v$. Cột của $u$ trong $B_v[F]$ có đúng một phần tử khác không, $\pm 1$, ở hàng của cạnh $e$ tại $u$. Khai triển theo cột này (@prop:cofactor-expansion). Phần còn lại là ma trận $B_v[F \setminus e]$ của cây $T - u$, với cột của $u$ đã bị xóa. Theo giả thiết quy nạp, định thức của nó bằng $\pm 1$.
:::

## Định lý

Ta viết $\tau(G)$ cho **số cây khung** của $G$, như D1 đã làm. Đặt $L_v$ là ma trận Laplace $L$ sau khi xóa hàng và cột của $v$. **Định lý ma trận-cây** của Kirchhoff [@kirchhoff1847] nói rằng $\det L_v = \tau(G)$.

::: theorem thm:gmx-matrix-tree (Định lý ma trận-cây) {lean="none: the matrix-tree theorem is not in Mathlib, and it rests on the Cauchy-Binet formula"}
Cho $G$ là một đồ thị, có thể có cạnh bội, và cho $L$ là ma trận Laplace của nó.

1. $\tau(G) = \det L_v$ với mỗi đỉnh $v$.
2. Mỗi phần bù đại số của $L$ đều bằng $\tau(G)$.
:::

::: proof
1. Phần tử $(i, j)$ của $B^{\mathsf T}B$ là tích của các cột $i$ và $j$ của $B$. Vậy xóa cột $v$ khỏi $B$ là xóa hàng và cột $v$ khỏi $L$, và $L_v = B_v^{\mathsf T}B_v$. Áp dụng @thm:gmx-cauchy-binet với $M = B_v^{\mathsf T}$ và $N = B_v$, với $k = n - 1$ và $m$ là số cạnh. Ở đây $M_F = B_v[F]^{\mathsf T}$ và $N^F = B_v[F]$, nên
$$ \det L_v = \sum_{F} \det\big(B_v[F]\big)^2 . $$
Theo @prop:gmx-incidence-minors mỗi số hạng bằng 1 với một cây khung và bằng 0 trong trường hợp còn lại. Điều này chứng minh @thm:tree-matrix-tree của D1.
2. Nếu $G$ không liên thông, thì $L$ có hạng nhiều nhất $n - 2$ theo @thm:laplacian-components. Vậy mọi định thức con cỡ $n - 1$ đều bằng 0, và $\tau(G)$ cũng vậy. Nếu $G$ liên thông, không gian không của $L$ được sinh bởi $\mathbf{1}$. Theo @prop:adjugate, $L \operatorname{adj}L = (\operatorname{adj}L) L = (\det L)I = 0$. Vậy mọi cột của $\operatorname{adj}L$ nằm trong không gian không của $L$, và mọi hàng cũng vậy, vì $L$ đối xứng. Một ma trận mà mọi hàng và mọi cột đều là vectơ hằng thì có mọi phần tử bằng nhau. Các phần tử đường chéo là các số $\det L_v = \tau(G)$.
:::

@fig:gmx-cauchy-binet cho thấy tổng trong chứng minh với đồ thị $K_4$ bớt một cạnh.

::: figure fig:gmx-cauchy-binet {fig=d3-gmx-cauchy-binet width=0.8}
Mười tập ba cạnh của $K_4$ bớt cạnh $34$, các số hạng của tổng trong chứng minh của @thm:gmx-matrix-tree. Tám cây khung, có màu, mỗi cây cộng thêm 1. Hai tập màu xám chứa một tam giác và thiếu một đỉnh; chúng cộng thêm 0. Vậy $\tau = 8$.
:::

Các trị riêng của $L$ cho cùng số đó.

::: theorem thm:gmx-laplacian-eigenvalues-trees (Số cây từ phổ Laplace) {lean="none: rests on the matrix-tree theorem"}
Cho $G$ có các trị riêng Laplace $0 = \mu_1 \le \mu_2 \le \dots \le \mu_n$. Khi đó
$$ \tau(G) = \frac{1}{n}\, \mu_2 \mu_3 \cdots \mu_n . $$
:::

::: proof
Theo @prop:eig-charpoly-coefficients hệ số của $x$ trong $\det(xI - L)$ là $(-1)^{n-1} s_{n-1}$, trong đó $s_{n-1}$ là tổng các định thức con chính cỡ $n - 1$. Đây là $n$ số $\det L_v$, nên $s_{n-1} = n\,\tau(G)$. Mặt khác $\det(xI - L) = x(x - \mu_2) \cdots (x - \mu_n)$, và hệ số của $x$ là $(-1)^{n-1} \mu_2 \cdots \mu_n$.
:::

::: corollary cor:gmx-cayley-third (Lại là công thức Cayley) {lean="none: rests on the matrix-tree theorem"}
$\tau(K_n) = n^{n-2}$.
:::

::: proof
$K_n$ là $(n-1)$-chính quy, nên $\mu_i = n - 1 - \lambda_i$. Theo @prop:gmx-spectra-examples số này bằng $0$ một lần và bằng $n$ với bội $n - 1$. Vậy $\tau(K_n) = n^{n-1}/n$.
:::

D1 đã chứng minh công thức Cayley bằng cách đếm (@thm:cayley-formula). Ở đây nó đến từ đại số tuyến tính. Khối lập phương $Q_d$ là $d$-chính quy, nên các trị riêng Laplace của nó là $2i$ với bội $\binom{d}{i}$. Vì $\sum_{i \ge 1} \binom{d}{i} = 2^d - 1$,
$$ \tau(Q_d) = \frac{1}{2^d} \prod_{i=1}^{d} (2i)^{\binom{d}{i}} = 2^{2^d - d - 1} \prod_{i=1}^{d} i^{\binom{d}{i}} . $$
Với $d = 3$ số này là $2^4 \cdot 2^3 \cdot 3 = 384$, đúng số trong D1.

## Tính số cây

Phép khử Gauss tính $\det L_v$ trong khoảng $n^3$ bước, nhưng trên các số hữu tỉ các phân số của nó lớn dần. Phương pháp của E. H. Bareiss ở lại trong các số nguyên. Bước $k$ thay mỗi phần tử $m_{ij}$ với $i, j > k$ bởi $(m_{kk} m_{ij} - m_{ik} m_{kj})/p$, trong đó $p$ là phần tử trụ của bước $k - 1$. Phép chia là chia hết: sau bước $k$, phần tử $m_{ij}$ là định thức con của ma trận ban đầu với các hàng $1, \dots, k, i$ và các cột $1, \dots, k, j$. Đây là một đồng nhất thức của Sylvester, mà ta dùng không chứng minh. Vậy không số nào lớn hơn một định thức con.

::: algorithm alg:gmx-tree-count (Số cây khung bằng phép khử không phân số)
Đầu vào: một đồ thị $G$ có $n \ge 2$ đỉnh.

1. đặt $M$ là ma trận Laplace sau khi xóa hàng và cột cuối, cỡ $n - 1$, và đặt $p = 1$
2. với $k = 1, \dots, n - 2$: nếu $m_{kk} = 0$, đổi hàng $k$ với một hàng sau nó có phần tử khác không ở cột $k$, hoặc trả về 0 nếu không có hàng nào như vậy; với mọi $i, j > k$ thay $m_{ij}$ bởi $(m_{kk} m_{ij} - m_{ik} m_{kj})/p$; đặt $p = m_{kk}$
3. trả về $m_{n-1, n-1}$, đổi dấu một lần cho mỗi lần đổi hàng
:::

Hàm `TreeCount` trong `examples/D3/spectral` dựng ma trận và gọi `Det`, có vòng lặp như sau:

```go file=examples/D3/spectral/spectral.go region=bareiss
for k := 0; k < n-1; k++ {
    if m[k][k].Sign() == 0 { // swap in a row below with a nonzero entry in column k
        p := k + 1
        for p < n && m[p][k].Sign() == 0 {
            p++
        }
        if p == n {
            return new(big.Int)
        }
        m[k], m[p] = m[p], m[k]
        sign = -sign
    }
    for i := k + 1; i < n; i++ {
        for j := k + 1; j < n; j++ {
            // m[i][j] = (m[k][k] m[i][j] - m[i][k] m[k][j]) / prev, and prev divides exactly
            m[i][j].Mul(m[i][j], m[k][k])
            m[i][j].Sub(m[i][j], t.Mul(m[i][k], m[k][j]))
            m[i][j].Quo(m[i][j], prev)
        }
    }
    prev = m[k][k]
}
```

Nó làm việc với `big.Int`, vì $\tau(G)$ sớm có nhiều chữ số hơn một từ máy chứa được. Các phép thử so sánh nó với công thức Cayley, với các công thức cho $K_{p,q}$ và $Q_d$, và với một phép đếm các tập $n - 1$ cạnh không chứa chu trình trong các đồ thị ngẫu nhiên.

::: check chk:gmx-matrix-tree
1. Hình sao $K_{1,3}$ có phổ Laplace $0, 1, 1, 4$. @thm:gmx-laplacian-eigenvalues-trees cho kết quả gì?
2. Dùng @thm:gmx-laplacian-eigenvalues-trees để chứng tỏ $\tau(G) = 0$ khi $G$ không liên thông.
3. Tìm $\tau(C_5)$ dưới dạng $\det L_5$.
:::
