---
title: Ánh xạ giữa các môđun của ma trận
source: content/A6-modules/06-hom-adjunction/06-hadj-commuting.md
source_hash: "ae195180"
translator: agent
reviewed_by: ""
---

## Các ma trận giao hoán

Cho $k$ là một trường, $A$ là một ma trận cỡ $n \times n$ và $B$ là một ma trận cỡ $m \times m$ trên $k$. Chúng biến $k^n$ và $k^m$ thành các $k[x]$-môđun $V_A$ và $V_B$ (@def:canf-module-of-operator). Một ánh xạ $k$-tuyến tính $X: k^n \to k^m$ là một ma trận cỡ $m \times n$. Nó là $k[x]$-tuyến tính khi và chỉ khi $X(Av) = B(Xv)$ với mọi $v$, vì khi đó $X(f(A)v) = f(B)Xv$ với mỗi đa thức $f$. Vậy
$$ \operatorname{Hom}_{k[x]}(V_A, V_B) = \{ X \in k^{m \times n} : XA = BX \} . $$
Với $B = A$, đây là vành các ma trận giao hoán với $A$, tức vành tự đồng cấu của $V_A$ (@def:lmod-endomorphism-ring). Chương 1 tìm nó bằng cách giải các phương trình tuyến tính (@alg:lmod-commutant). Định lý cấu trúc cho số chiều của nó mà không cần giải.

::: theorem thm:hadj-commuting-dimension (Các ma trận với $XA = BX$) {lean="none: chứng minh cần dạng chính tắc hữu tỉ và số chiều của Hom giữa các môđun cyclic trên một vành đa thức, mà Mathlib không có"}
Giả sử $A$ có các nhân tử bất biến $d_1 \mid \dots \mid d_s$ và $B$ có các nhân tử bất biến $e_1 \mid \dots \mid e_t$. Khi đó
$$ \dim_k \{ X \in k^{m \times n} : XA = BX \} = \sum_{i=1}^{s} \sum_{j=1}^{t} \deg \gcd(d_i, e_j) . $$
:::

::: proof
Theo @thm:canf-rational, $V_A \cong \bigoplus_i k[x]/(d_i)$ và $V_B \cong \bigoplus_j k[x]/(e_j)$. Theo phần 3 của @prop:hadj-sums-products,
$$ \operatorname{Hom}_{k[x]}(V_A, V_B) \cong \bigoplus_{i, j} \operatorname{Hom}_{k[x]}\bigl(k[x]/(d_i), k[x]/(e_j)\bigr) $$
như các nhóm. Vì $k[x]$ giao hoán, ánh xạ này là $k[x]$-tuyến tính, nên nó cũng là một đẳng cấu của các không gian vectơ trên $k$. Theo phần 2 của @prop:hadj-cyclic-hom cho miền iđêan chính $k[x]$, mỗi hạng tử đẳng cấu với $k[x]/(g_{ij})$ với $g_{ij} = \gcd(d_i, e_j)$. Không gian này có cơ sở $1, x, \dots, x^{\deg g_{ij} - 1}$.
:::

::: example ex:hadj-gcd-table (Một bảng các ước chung lớn nhất)
Giả sử $A$ có các nhân tử bất biến $d_1 = x - 1$ và $d_2 = (x - 1)^2(x - 2)$, và $B$ có các nhân tử bất biến $e_1 = x - 2$ và $e_2 = (x - 1)(x - 2)^2$. Cả hai đều có cỡ $4 \times 4$. Các ước chung lớn nhất là $1$, $x - 1$, $x - 2$ và $(x - 1)(x - 2)$, với bậc $0, 1, 1, 2$. Vậy không gian các $X$ với $XA = BX$ có số chiều $4$, trên tổng số $16$. @fig:hadj-gcd-table cho thấy bảng này.
:::

::: figure fig:hadj-gcd-table {fig=a6-hadj-gcd-table width=0.8}
Bảng các $\deg \gcd(d_i, e_j)$ cho các nhân tử bất biến của @ex:hadj-gcd-table. Các hàng là $d_1 = x - 1$ và $d_2 = (x - 1)^2(x - 2)$, và các cột là $e_1 = x - 2$ và $e_2 = (x - 1)(x - 2)^2$. Mỗi ô ghi ước chung lớn nhất và bậc của nó. Tổng các bậc bằng $4$, số chiều của không gian các $X$ với $XA = BX$.
:::

## Tâm hóa tử của một ma trận

Với $B = A$, $\gcd(d_i, d_j) = d_{\min(i, j)}$. Chỉ số $i$ là chỉ số nhỏ hơn với cặp $(i, i)$ và với $2(s - i)$ cặp khác. Vậy các ma trận giao hoán với $A$ tạo thành một không gian có số chiều
$$ \sum_{i=1}^{s} \bigl(2(s - i) + 1\bigr) \deg d_i . $$ {#eq:hadj-commutant}
Số này ít nhất là $\sum_i \deg d_i = n$. Các đa thức theo $A$ giao hoán với $A$. Chúng tạo thành một không gian có số chiều $\deg d_s$, bậc của đa thức tối tiểu (@cor:canf-char-min). Khi $s = 1$, cả hai số đều bằng $n$, nên mỗi ma trận giao hoán với $A$ là một đa thức theo $A$.

Một khối Jordan $J = \lambda I + N$ cỡ $n$ có đúng một nhân tử bất biến $(x - \lambda)^n$. Vậy các ma trận giao hoán với $J$ là các đa thức $c_0 I + c_1 N + \dots + c_{n-1} N^{n-1}$: các ma trận tam giác trên không đổi dọc theo mỗi đường chéo. @fig:hadj-commuting cho thấy chúng.

::: figure fig:hadj-commuting {fig=a6-hadj-commuting width=0.95}
Các ma trận giao hoán với các ma trận Jordan lũy linh. (a) Với một khối cỡ $4$: một ma trận $X$ với $XJ = JX$ không đổi dọc theo mỗi đường chéo và bằng $0$ bên dưới đường chéo chính, với $4$ phần tử tự do. (b) Với các khối cỡ $2$ và $1$: các ma trận giao hoán $\begin{bmatrix} a & b & c \\ 0 & a & 0 \\ 0 & d & e \end{bmatrix}$ có $5$ phần tử tự do, chính là số $\sum_{i, j} \min(p_i, p_j)$ với $p = (2, 1)$.
:::

Với một ma trận lũy linh có các khối Jordan cỡ $p_1 \geq \dots \geq p_s$, các nhân tử bất biến là $x^{p_s} \mid \dots \mid x^{p_1}$. Số chiều là $\sum_{i, j} \min(p_i, p_j)$. Với các khối $(2, 1)$, số này là $2 + 1 + 1 + 1 = 5$, như trong @fig:hadj-commuting.

## Phương trình Sylvester

Ánh xạ $L(X) = XA - BX$ là tuyến tính trên $k^{m \times n}$. Hạt nhân của nó là $\operatorname{Hom}_{k[x]}(V_A, V_B)$. Vậy $XA - BX = C$ có đúng một nghiệm với mỗi $C$ khi mọi $\gcd(d_i, e_j)$ đều bằng $1$. Vì $d_i \mid d_s$ và $e_j \mid e_t$, điều này xảy ra khi và chỉ khi các đa thức tối tiểu $d_s$ và $e_t$ nguyên tố cùng nhau. Ước chung lớn nhất không đổi khi $k$ lớn lên, vì thuật toán Euclid cho ra nó. Vậy điều kiện là $A$ và $B$ không có trị riêng chung nào trong một trường đóng đại số chứa $k$. Trên $\mathbb{C}$, đây là @cor:tp-sylvester cho các ma trận $-B$ và $A$. Chứng minh ở đây đúng trên mọi trường.

Ví dụ, cho $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $B = \operatorname{diag}(1, 2)$. Khi đó $d_1 = (x - 1)^2$, $e_1 = (x - 1)(x - 2)$ và ước chung lớn nhất là $x - 1$. Vậy các nghiệm của $XA = BX$ tạo thành một đường thẳng, sinh bởi $X = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, và $XA - BX = C$ vô nghiệm với một số $C$.

::: algorithm alg:hadj-commutant-dimension (Số chiều của không gian các $X$ với $XA = BX$) {lean="none: chứng minh rằng phương pháp đúng dựa vào công thức số chiều cho các ma trận X với XA = BX, mà Lean chưa có"}
Đầu vào: một ma trận $A$ cỡ $n \times n$ và một ma trận $B$ cỡ $m \times m$ trên $\mathbb{Q}$. Đầu ra: $\dim \{X : XA = BX\}$, tính theo hai cách.

1. dựng hệ $mn \times mn$ theo các phần tử của $X$: $(XA - BX)_{ij} = \sum_l X_{il} A_{lj} - \sum_l B_{il} X_{lj}$
2. $D_1 \gets mn - \operatorname{rank}$ của hệ, bằng rút gọn hàng
3. $d_1, \dots, d_s \gets$ các nhân tử bất biến của $A$, và $e_1, \dots, e_t$ các nhân tử bất biến của $B$ (@alg:canf-rational)
4. $D_2 \gets \sum_{i, j} \deg \gcd(d_i, e_j)$
5. trả về $D_1$ và $D_2$
:::

Theo @thm:hadj-commuting-dimension, $D_1 = D_2$. Hàm `EliminationDim` trong `examples/A6/hom` dựng hệ của bước 1, và `GcdDim` làm theo các bước 3 và 4. Phép thử `TestRandom` so sánh chúng trên các ma trận ngẫu nhiên có trị riêng lặp.

```go file=examples/A6/hom/hom.go region=system
n, m := len(a), len(b)
sys := make([][]*big.Rat, 0, m*n)
for i := 0; i < m; i++ {
    for j := 0; j < n; j++ {
        row := make([]*big.Rat, m*n)
        for t := range row {
            row[t] = new(big.Rat)
        }
        for l := 0; l < n; l++ { // (XA)_ij = sum_l X_il A_lj
            row[i*n+l].Add(row[i*n+l], a[l][j])
        }
        for l := 0; l < m; l++ { // (BX)_ij = sum_l B_il X_lj
            row[l*n+j].Sub(row[l*n+j], b[i][l])
        }
        sys = append(sys, row)
    }
}
return len(modules.NullSpace[*big.Rat](field.Q{}, sys, m*n))
```

::: check chk:hadj-commuting
1. Tìm số chiều của không gian các ma trận giao hoán với $\operatorname{diag}(2, 2, 3, 3, 3)$, bằng @eq:hadj-commutant và trực tiếp.
2. Tìm mọi ma trận cỡ $2 \times 2$ giao hoán với $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$.
3. Với những $\lambda$ nào thì $X \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} - \lambda X = C$ có đúng một nghiệm $X \in k^{1 \times 2}$ với mỗi $C$?
:::
