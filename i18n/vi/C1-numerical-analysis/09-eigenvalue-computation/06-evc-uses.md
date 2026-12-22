---
title: Nghiệm và nút cầu phương như các trị riêng
source: content/C1-numerical-analysis/09-eigenvalue-computation/06-evc-uses.md
source_hash: "58e403da"
translator: agent
reviewed_by: ""
---

Hai chương trước để lại một bài toán cho chương này. Chương 2 tìm mọi nghiệm của một đa thức như các trị riêng của một ma trận, và Chương 6 tìm các nút của một quy tắc Gauss theo cùng cách. Khi đã có thuật toán QR, giờ ta có thể thấy vì sao cả hai cách đều hoạt động và chúng chính xác đến đâu.

## Ma trận đồng hành

Cho $p(x) = x^{n} + c_{n - 1} x^{n - 1} + \dots + c_1 x + c_0$. Ma trận đồng hành $C$ của nó (@def:rcf-companion) có các số một phía dưới đường chéo, các phần tử $-c_0, \dots, -c_{n - 1}$ ở cột cuối, và các số không ở những chỗ còn lại. Trong Go:

```go file=examples/C1/eigen/eigen.go region=companion
for i := range a {
    a[i] = make([]float64, n)
    if i > 0 {
        a[i][i-1] = 1 // ones below the diagonal
    }
    a[i][n-1] = -c[i] // -c_0, ..., -c_{n-1} in the last column
}
```

::: proposition prop:evc-companion (Nghiệm như các trị riêng)
Đa thức đặc trưng của $C$ là $p$. Với mỗi nghiệm $r$ của $p$, vectơ hàng $w_r = (1, r, r^{2}, \dots, r^{n - 1})$ là một vectơ riêng trái: $w_r C = r \, w_r$.
:::

::: proof
Khẳng định thứ nhất là @thm:rcf-cyclic-companion. Với khẳng định thứ hai, cột $j < n$ của $C$ là $e_{j + 1}$, nên phần tử $j$ của $w_r C$ là $r^{j} = r \cdot r^{j - 1}$. Cột $n$ là $(-c_0, \dots, -c_{n - 1})^{\mathsf T}$, nên phần tử $n$ của $w_r C$ là $-(c_0 + c_1 r + \dots + c_{n - 1} r^{n - 1}) = r^{n} - p(r) = r \cdot r^{n - 1}$.
:::

::: lean prop:evc-companion
:::

Vậy `Roots` gọi `Eig` trên $C$. Phương pháp không cần giá trị khởi đầu và tìm được các nghiệm phức, với chi phí $O(n^{3})$ flop và $O(n^{2})$ bộ nhớ cho một bài toán có $n$ số. Cân bằng trước (một phép đồng dạng đường chéo làm chuẩn các hàng và chuẩn các cột gần nhau) cải thiện độ chính xác khi các hệ số có độ lớn rất khác nhau.

Thuật toán QR ổn định ngược với $C$: các nghiệm tính được là các trị riêng chính xác của $C + E$ với $\lVert E \rVert$ cỡ $u \lVert C \rVert$. Một $E$ tổng quát phá hủy dạng đồng hành, nên đây chưa phải là một phát biểu về $p$. Edelman và Murakami chỉ ra rằng, ở bậc một, các nghiệm tính được là các nghiệm chính xác của một đa thức gần đó [@edelmanmurakami1995]. Các hệ số của nó có sai số cỡ $u$ nhân với độ lớn của các hệ số, khi $C$ đã được cân bằng. Vậy phương pháp chính xác đến mức mà điều kiện của các nghiệm cho phép. Với đa thức Wilkinson @eq:flp-wilkinson, mức này kém, như trong Chương 1 (@exr:evc-roots-compute).

Với một đa thức cho trong cơ sở Chebyshev, $p = \sum_k a_k T_k$, việc chuyển sang cơ sở đơn thức có điều kiện xấu. Ma trận đồng hành Chebyshev (colleague matrix) của Good làm cùng việc đó trong cơ sở Chebyshev: nó là ma trận Jacobi của các đa thức Chebyshev, với một thay đổi hạng một ở một hàng [@good1961]. Các trị riêng của nó là các nghiệm của $p$, và đây là cách tìm các nghiệm thực của một hàm trên $[-1, 1]$ từ đa thức nội suy Chebyshev của nó (Chương 4) [@trefethen2019, Chapter 18].

## Các nút Gauss

Phương pháp Golub-Welsch (@prop:qdr-golub-welsch) lấy các đa thức trực giao monic với hệ thức truy hồi @eq:bap-three-term và dựng ma trận ba đường chéo đối xứng $J_n$ với đường chéo $\alpha_0, \dots, \alpha_{n - 1}$ và đường chéo phụ $\sqrt{\beta_1}, \dots, \sqrt{\beta_{n - 1}}$. Các nút Gauss là các trị riêng của nó, và mỗi trọng số là $\mu_0 \, v_1^{2}$ với $v_1$ là thành phần đầu tiên của vectơ riêng đơn vị, trong đó $\mu_0$ là tích phân của hàm trọng. Với các đa thức Legendre, $\alpha_k = 0$ và $\beta_k = k^{2}/(4k^{2} - 1)$:

```go file=examples/C1/eigen/eigen.go region=golub-welsch
for k := 1; k < n; k++ {
    b := float64(k) / math.Sqrt(4*float64(k*k)-1) // sqrt(beta_k) for the Legendre polynomials
    J[k-1][k], J[k][k-1] = b, b
}
lam, V, _ := JacobiEig(J, 1e-15)
for j := range lam {
    x[j] = lam[j]                // the nodes are the eigenvalues
    w[j] = 2 * V[0][j] * V[0][j] // the integral of the weight 1 over [-1, 1] is 2
}
```

Dãy Sturm của $J_n$ giải thích mối liên hệ. Theo @eq:evc-sturm với $a_i = \alpha_{i - 1}$ và $b_i^{2} = \beta_i$, các định thức là $q_i(x) = (-1)^{i} p_i(x)$, đó lại chính là hệ thức truy hồi @eq:bap-three-term. Vậy các khối đầu của $J_n$ có các đa thức trực giao làm đa thức đặc trưng, và các không điểm của $p_{n - 1}$ và $p_n$ đan xen nhau theo @cor:man-interlacing. Số đếm Sturm $\nu(x)$ là số không điểm của $p_n$ nhỏ hơn $x$. @fig:evc-gauss-nodes cho thấy các nút tính theo cách này.

::: figure fig:evc-gauss-nodes {fig=c1-evc-gauss-nodes width=0.8}
Các nút Gauss-Legendre với $n = 2, \dots, 12$, mỗi hàng ứng với một $n$, được tính như các trị riêng của $J_n$ bằng phương pháp Jacobi. Kích thước của một điểm tăng theo trọng số của nó. Các nút của các hàng liên tiếp đan xen nhau, và chúng dồn về phía $\pm 1$.
:::

Các trị riêng có điều kiện tốt, vì $J_n$ đối xứng. Golub và Welsch dùng thuật toán QR trên ma trận ba đường chéo $J_n$, thuật toán này tìm mọi nút với $O(n^{2})$ flop. Họ chỉ cập nhật hàng đầu tiên của ma trận vectơ riêng, điều này cho các trọng số với thêm $O(n^{2})$ flop [@golub1969].

::: check chk:evc-uses
1. Viết ma trận đồng hành của $x^{2} - 3x + 2$ và kiểm tra rằng $(1, 2)$ là một vectơ riêng trái.
2. Vì sao một $\lVert E \rVert$ nhỏ với $C + E$ không lập tức cho một thay đổi nhỏ trong các hệ số của $p$?
3. Ma trận Jacobi cho quy tắc Legendre với $n = 2$ là $\begin{pmatrix} 0 & b \\ b & 0 \end{pmatrix}$ với $b = 1/\sqrt{3}$. Tìm các nút và các trọng số.
:::
