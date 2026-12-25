---
title: Các iđêan Fitting
source: content/A6-modules/08-tensor-algebras/05-talg-fitting.md
source_hash: "d540cea8"
translator: agent
reviewed_by: ""
---

## Iđêan các định thức con

Trên một miền iđêan chính, @prop:snf-minors đọc ra các nhân tử bất biến từ các định thức con của một ma trận trình bày. Trên các vành khác có thể không có dạng Smith, nhưng Fitting đã chứng minh rằng các iđêan các định thức con chỉ phụ thuộc vào môđun [@fitting1936].

Với một ma trận $B$ trên $R$, gọi $I_r(B)$ là iđêan sinh bởi các định thức con cỡ $r \times r$ của nó, với $I_0(B) = R$, và $I_r(B) = 0$ nếu $B$ không có ma trận con cỡ $r \times r$. Khai triển theo một cột cho $I_r(B) \subseteq I_{r-1}(B)$. Cho $M$ được sinh bởi $m_1, \dots, m_n$. Các quan hệ, tức các $v \in R^n$ với $\sum_i v_i m_i = 0$, tạo thành một môđun con $K$, và $M \cong R^n / K$.

::: definition def:talg-fitting-ideal (Iđêan Fitting)
Cho $M$ được sinh bởi $m_1, \dots, m_n$, với môđun các quan hệ $K$. Với $0 \leq j < n$, **iđêan Fitting** $\operatorname{Fitt}_j(M)$ là iđêan sinh bởi các định thức con cỡ $(n - j) \times (n - j)$ của mọi ma trận cỡ $n \times p$ có các cột nằm trong $K$, với mọi $p$. Với $j \geq n$, đặt $\operatorname{Fitt}_j(M) = R$. Vậy
$$ \operatorname{Fitt}_0(M) \subseteq \operatorname{Fitt}_1(M) \subseteq \operatorname{Fitt}_2(M) \subseteq \dots \subseteq R . $$
:::

::: lean def:talg-fitting-ideal
:::

Trong thực tế, ta dùng một ma trận trình bày, ký hiệu là $A$ (@def:modh-presentation), các cột của nó sinh ra $K$.

::: lemma lem:talg-fitting-matrix (Định thức con của một ma trận trình bày) {lean="none: Mathlib không có iđêan Fitting, và một phép đổi ma trận trình bày cần một lập luận dài về các định thức con"}
Giả sử các cột của một ma trận $A$ cỡ $n \times k$ sinh ra các quan hệ $K$ của $m_1, \dots, m_n$. Khi đó $\operatorname{Fitt}_j(M) = I_{n-j}(A)$ với $0 \leq j < n$. Với các ma trận $B$ và $C$, $I_r(BC) \subseteq I_r(B)$, và $I_r(PB) = I_r(B)$ với mỗi ma trận khả nghịch $P$.
:::

::: proof
Mỗi cột của một ma trận con cỡ $r \times r$ của $BC$ là một tổ hợp của các cột của $B$ trên cùng các hàng đó. Khai triển định thức nhờ tính tuyến tính theo từng cột: mỗi số hạng là một bội của một định thức con cỡ $r \times r$ của $B$. Vậy $I_r(BC) \subseteq I_r(B)$. Cùng lập luận đó với các hàng cho $I_r(PB) \subseteq I_r(B)$; áp dụng nó cho $P^{-1}$ để có bao hàm thức ngược lại. Các cột của $A$ nằm trong $K$, nên $I_{n-j}(A) \subseteq \operatorname{Fitt}_j(M)$. Nếu các cột của $B$ nằm trong $K$, thì $B = AC$, nên $I_{n-j}(B) \subseteq I_{n-j}(A)$.
:::

## Các iđêan không phụ thuộc vào các phần tử sinh

::: theorem thm:talg-fitting-invariant (Iđêan Fitting là bất biến) {lean="none: chứng minh dựa vào bổ đề về các định thức con của một ma trận trình bày, mà Lean chưa có"}
Cho $M$ là một môđun hữu hạn sinh. Các iđêan $\operatorname{Fitt}_j(M)$ không phụ thuộc vào việc chọn các phần tử sinh. Các môđun đẳng cấu có cùng các iđêan Fitting.
:::

::: proof
Trước hết, thêm một phần tử sinh $y = \sum_i c_i m_i$. Một vectơ $(v, s) \in R^{n+1}$ là một quan hệ mới khi và chỉ khi $v + sc \in K$. Vậy các quan hệ mới được sinh bởi các $(v, 0)$ với $v \in K$ và bởi $(-c, 1)$, và mỗi ma trận các quan hệ mới có dạng $B'C$ với một $C$ nào đó và
$$ B' = \begin{bmatrix} B & -c \\ 0 & 1 \end{bmatrix} \qquad \text{với các cột của } B \text{ nằm trong } K . $$
Cộng $c_i$ lần hàng cuối vào hàng $i$, với mỗi $i \leq n$. Đây là $B' \mapsto PB'$ với $P$ khả nghịch, và nó cho $B'' = \begin{bmatrix} B & 0 \\ 0 & 1 \end{bmatrix}$. Một định thức con cỡ $(r + 1) \times (r + 1)$ của $B''$ là một định thức con cỡ $r \times r$ của $B$, hoặc bằng $0$, hoặc là một định thức con cỡ $(r + 1) \times (r + 1)$ của $B$. Vậy $I_{r+1}(B'C) \subseteq I_{r+1}(B') = I_{r+1}(B'') = I_r(B)$ theo @lem:talg-fitting-matrix, và bản thân $B'$ là một ma trận các quan hệ mới. Với $r = n - j$, $\operatorname{Fitt}_j$ mới trùng với cái cũ.

Với hai tập phần tử sinh, thêm tập thứ hai vào tập thứ nhất từng phần tử một, và thêm tập thứ nhất vào tập thứ hai. Cả hai cách đều cho hợp của hai tập, theo hai thứ tự khác nhau. Một ma trận hoán vị $P$ không làm thay đổi các iđêan, theo @lem:talg-fitting-matrix, nên các iđêan là như nhau. Một đẳng cấu bảo toàn các phần tử sinh và các quan hệ.
:::

Nếu $M$ có $j$ phần tử sinh, thì $\operatorname{Fitt}_j(M) = R$. Vậy $\operatorname{Fitt}_j(M) \neq R$ nghĩa là $M$ cần nhiều hơn $j$ phần tử sinh. Đặt $\operatorname{Ann}(M) = \{r \in R : rM = 0\}$.

::: proposition prop:talg-fitting-annihilator (Iđêan $\operatorname{Fitt}_0$ linh hóa môđun) {lean="none: chứng minh dựa vào bổ đề về các định thức con của một ma trận trình bày, mà Lean chưa có"}
Với mỗi môđun hữu hạn sinh $M$, $\operatorname{Fitt}_0(M) \subseteq \operatorname{Ann}(M)$.
:::

::: proof
Cho $B$ là một ma trận cỡ $n \times n$ có các cột nằm trong $K$, và $m$ là cột các phần tử sinh. Khi đó $B^{\mathsf{T}} m = 0$. Nhân với $\operatorname{adj}(B^{\mathsf{T}})$: $(\det B)\, m_i = 0$ theo @eq:talg-adjugate.
:::

## Ví dụ

Trên một miền iđêan chính, nếu $M$ có ma trận trình bày $\operatorname{diag}(d_1, \dots, d_n)$ với $d_1 \mid d_2 \mid \dots \mid d_n$, thì @prop:snf-minors cho
$$ \operatorname{Fitt}_j(M) = (d_1 d_2 \cdots d_{n-j}) \qquad (0 \leq j \leq n) . $$ {#eq:talg-fitting-pid}
Vậy các iđêan Fitting xác định $M$ sai khác một đẳng cấu (@exr:talg-fitting1936).

::: example ex:talg-fitting-zmzn (Các nhóm $\mathbb{Z}/m \oplus \mathbb{Z}/n$)
Ma trận trình bày $\operatorname{diag}(m, n)$ cho
$$ \operatorname{Fitt}_0 = (mn) , \qquad \operatorname{Fitt}_1 = (m, n) = (\gcd(m, n)) , \qquad \operatorname{Fitt}_2 = \mathbb{Z} . $$
Vậy $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ và $\mathbb{Z}/2 \oplus \mathbb{Z}/12$ đều cho $(24) \subseteq (2) \subseteq \mathbb{Z}$, và chúng đẳng cấu. Nhóm $\mathbb{Z}/24$ có $\operatorname{Fitt}_1 = \mathbb{Z}$, nên nó khác hai nhóm kia.
:::

::: example ex:talg-fitting-xy (Hai môđun trên $k[x, y]$)
Cho $R = k[x, y]$ trên một trường $k$. Môđun $k = R/(x, y)$ có ma trận trình bày $\begin{bmatrix} x & y \end{bmatrix}$, nên $\operatorname{Fitt}_0(k) = (x, y)$, tức linh hóa tử, và $\operatorname{Fitt}_1(k) = R$.

Bây giờ lấy $I = (x, y)$ với các phần tử sinh $x$ và $y$. Nếu $ax + by = 0$, thì phần tử nguyên tố $x$ chia hết $by$, nên $b = xg$ và $a = -yg$. Vậy ma trận trình bày là cột $(-y, x)$, không có định thức con cỡ $2 \times 2$ nào, và
$$ \operatorname{Fitt}_0(I) = 0 , \qquad \operatorname{Fitt}_1(I) = (x, y) , \qquad \operatorname{Fitt}_2(I) = R . $$
Vì $\operatorname{Fitt}_1(I) \neq R$, $I$ không là iđêan chính: điều này chứng minh lại @prop:pring-not-principal.
:::

## Tính toán trên các số nguyên

::: algorithm alg:talg-fitting (Iđêan Fitting trên các số nguyên) {lean="none: chứng minh rằng phương pháp đúng dựa vào bổ đề về các định thức con của một ma trận trình bày, mà Lean chưa có"}
Đầu vào: một ma trận nguyên $A$ cỡ $n \times k$. Đầu ra: các số nguyên $g_0, \dots, g_n \geq 0$ với $\operatorname{Fitt}_j(\mathbb{Z}^n / A\mathbb{Z}^k) = (g_j)$.

1. với $j = 0, 1, \dots, n$:
2. $\quad r \gets n - j$; nếu $r = 0$, thì $g_j \gets 1$ và chuyển sang $j$ tiếp theo
3. $\quad g_j \gets 0$
4. $\quad$ với mỗi tập $r$ hàng và mỗi tập $r$ cột: $g_j \gets \gcd(g_j, \text{định thức con})$
5. trả về $g_0, \dots, g_n$
:::

Trong $\mathbb{Z}$, một iđêan sinh bởi một số số nguyên được sinh bởi ước chung lớn nhất của chúng, nên thuật toán đúng theo @lem:talg-fitting-matrix. Nó tính $\binom{n}{r}\binom{k}{r}$ định thức con với mỗi $j$ (@fig:talg-fitting). Hàm `Fitting` trong `examples/A6/algebras` làm theo thuật toán này:

```go file=examples/A6/algebras/algebras.go region=fitting
r := n - j
if r == 0 {
    g[j] = 1 // the empty minor is 1
    continue
}
for _, rows := range subsets(n, r) {
    for _, cols := range subsets(k, r) {
        m := make([][]int64, r)
        for p, i := range rows {
            for _, l := range cols {
                m[p] = append(m[p], a[i][l])
            }
        }
        g[j] = gcd(g[j], Det(m))
    }
}
```

::: figure fig:talg-fitting {fig=a6-talg-fitting width=0.95}
Nhóm $M \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2$ với ma trận trình bày $A = \begin{bmatrix} 2 & 0 & 6 \\ 0 & 4 & 2 \end{bmatrix}$. Các định thức con $[ij]$ cỡ $2 \times 2$, trên các cột $i$ và $j$, cho $\operatorname{Fitt}_0(M) = (4)$, và các phần tử của ma trận cho $\operatorname{Fitt}_1(M) = (2)$. Theo @eq:talg-fitting-pid, $d_1 = 2$ và $d_1 d_2 = 4$.
:::

::: check chk:talg-fitting
1. Tìm các iđêan Fitting của $\mathbb{Z}/6 \oplus \mathbb{Z}/10$ trên $\mathbb{Z}$, và viết nhóm này dưới dạng Smith.
2. Tìm các iđêan Fitting của $\mathbb{Z}$-môđun $\mathbb{Z}^2$, và của $\mathbb{Z} \oplus \mathbb{Z}/5$.
3. Cho $R = k[x]$. Tìm các iđêan Fitting của $R/(x^2)$ và của $R/(x) \oplus R/(x)$.
:::
