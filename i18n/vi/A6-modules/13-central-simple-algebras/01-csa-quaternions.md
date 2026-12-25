---
title: Đại số quaternion
source: content/A6-modules/13-central-simple-algebras/01-csa-quaternions.md
source_hash: "fa904c8e"
translator: agent
reviewed_by: ""
---

Trong chương này, $k$ là một trường, và một đại số là một đại số hữu hạn chiều trên $k$ (@def:tnsm-algebra), trừ khi văn bản nói khác. Mục này xây dựng một đại số giống các quaternion Hamilton $\mathbb{H}$ (@sec:rng-examples) cho mỗi cặp $a, b \in k$ khác không.

## Đại số (a, b)

Trong mục này, $1 + 1 \neq 0$ trong $k$. A4 viết $k$ cho tích $ij$ của Hamilton. Ở đây $k$ là trường, nên ta viết $ij$ cho tích đó.

::: definition def:csa-quaternion-algebra (Đại số quaternion)
Cho $a, b \in k$ khác không, và cho $q(x, y) = ax^2 + by^2$ trên $k^2$. **Đại số quaternion** $(a, b)_k$ là đại số Clifford $\operatorname{Cl}(k^2, q)$ (@def:talg-clifford-algebra). Ta viết $i$ và $j$ cho ảnh của các vectơ cơ sở $e_1$ và $e_2$ của $k^2$.
:::

::: lean def:csa-quaternion-algebra
:::

Ở đây $B_q(e_1, e_2) = q(1, 1) - q(1, 0) - q(0, 1) = 0$, nên $e_1, e_2$ là một cơ sở trực giao. Theo @thm:talg-clifford-dimension, bốn phần tử $1, i, j, ij$ là một cơ sở của $(a, b)_k$, và @eq:talg-clifford-rule cho
$$ i^2 = a, \qquad j^2 = b, \qquad ji = -ij . $$ {#eq:csa-quaternion-rules}
Chẳng hạn, $(ij)^2 = ijij = -i^2j^2 = -ab$ và $(ij)i = -i^2 j = -aj$. @fig:csa-quaternion-table liệt kê tất cả các tích này.

::: figure fig:csa-quaternion-table {fig=a6-csa-quaternion-table width=0.72}
Bảng nhân của $(a, b)_k$ trong cơ sở $1, i, j, ij$. Phần tử ở hàng $x$ và cột $y$ là tích $xy$. Ngoài đường chéo, hai phần tử bất kỳ trong $i$, $j$, $ij$ phản giao hoán với nhau. Đường chéo chứa các bình phương $a$, $b$ và $-ab$.
:::

Với $k = \mathbb{R}$ và $a = b = -1$, các quy tắc này là các quy tắc Hamilton @eq:rng-hamilton-rules, và $(-1, -1)_{\mathbb{R}} \cong \mathbb{H}$ theo @prop:talg-clifford-quaternions. Tính chất của đại số Clifford nêu sau @def:talg-clifford-algebra cho các ánh xạ đi ra từ $(a, b)_k$.

::: lemma lem:csa-quaternion-maps (Các ánh xạ đi ra từ một đại số quaternion)
Cho $B$ là một đại số, và cho $u, w \in B$ với $u^2 = a$, $w^2 = b$ và $wu = -uw$. Có đúng một đồng cấu đại số $\varphi : (a, b)_k \to B$ với $\varphi(i) = u$ và $\varphi(j) = w$.
:::

::: proof
Cho $f : k^2 \to B$ là ánh xạ tuyến tính với $f(e_1) = u$ và $f(e_2) = w$. Khi đó $f(x, y)^2 = x^2u^2 + xy(uw + wu) + y^2w^2 = ax^2 + by^2 = q(x, y)$. Vậy $f$ mở rộng thành đúng một đồng cấu $\operatorname{Cl}(k^2, q) \to B$.
:::

::: lean lem:csa-quaternion-maps
:::

## Chuẩn

Với $x = x_0 + x_1 i + x_2 j + x_3 ij$, liên hợp là $\bar x = x_0 - x_1 i - x_2 j - x_3 ij$, và **chuẩn của quaternion** $x$ là $N(x) = x \bar x$. Viết $x = x_0 + v$ với $v = x_1 i + x_2 j + x_3 ij$. Khi đó $\bar x = x_0 - v$ và $x \bar x = x_0^2 - v^2 = \bar x x$. Trong $v^2$, các số hạng chéo triệt tiêu nhau, vì hai vectơ cơ sở khác nhau trong $i$, $j$, $ij$ phản giao hoán với nhau. Vậy
$$ N(x) = x\bar x = \bar x x = x_0^2 - a x_1^2 - b x_2^2 + ab x_3^2 . $$ {#eq:csa-norm}
Xem như một hàm của các tọa độ, $N$ là một dạng toàn phương trên $k^4$, gọi là dạng chuẩn của $(a, b)_k$.

::: proposition prop:csa-quaternion-norm (Chuẩn của một quaternion) {lean="none: thư viện này mới chỉ phát biểu phần 1, về các tích, chưa phát biểu về các phần tử khả nghịch và vành chia"}
Cho $x, y \in (a, b)_k$.

1. $\overline{xy} = \bar y \bar x$ và $N(xy) = N(x)N(y)$.
2. Phần tử $x$ khả nghịch đúng khi $N(x) \neq 0$, và khi đó $x^{-1} = N(x)^{-1} \bar x$.
3. Đại số $(a, b)_k$ là một vành chia đúng khi $N(x) = 0$ chỉ với $x = 0$.
:::

::: proof
1. Cả hai vế của $\overline{xy} = \bar y \bar x$ đều song tuyến tính theo $x$ và $y$, nên chỉ cần xét các vectơ cơ sở. Nếu $x$ hoặc $y$ bằng $1$, hai vế bằng nhau. Cho $x, y \in \{i, j, ij\}$, để $\bar x = -x$ và $\bar y = -y$. Nếu $x = y$, thì $x^2 \in k$ và $\overline{x^2} = x^2 = \bar x \bar x$. Nếu $x \neq y$, thì $xy = -yx$ là một bội của vectơ cơ sở thứ ba, nên $\overline{xy} = -xy = yx = \bar y \bar x$. Bây giờ $N(xy) = xy\bar y \bar x = x N(y) \bar x = N(x)N(y)$, vì $N(y) \in k$ giao hoán với $x$.
2. Nếu $N(x) \neq 0$, thì $x \cdot N(x)^{-1}\bar x = 1 = N(x)^{-1}\bar x \cdot x$ theo @eq:csa-norm. Nếu $xy = 1$, thì $N(x)N(y) = N(1) = 1$ theo phần 1, nên $N(x) \neq 0$.
3. Điều này suy ra từ phần 2.
:::

::: example ex:csa-hamilton (Nghịch đảo trong các quaternion)
Trong $\mathbb{H} = (-1, -1)_{\mathbb{R}}$, chuẩn là $x_0^2 + x_1^2 + x_2^2 + x_3^2$, như trong @eq:rng-quaternion-norm. Nó bằng $0$ chỉ khi $x = 0$, nên $\mathbb{H}$ là một vành chia. Với $x = 1 + i + j$, ta được $N(x) = 3$ và
$$ (1 + i + j)^{-1} = \tfrac{1}{3}(1 - i - j) . $$
Cũng chuẩn đó cho thấy $(-1, -1)_{\mathbb{Q}}$ là một vành chia.
:::

Với $(1, 1)_{\mathbb{R}}$, chuẩn là $x_0^2 - x_1^2 - x_2^2 + x_3^2$, và $N(1 + i) = 0$. Vậy $1 + i$ không khả nghịch, và $(1 + i)(1 - i) = 1 - i^2 = 0$. @fig:csa-norm so sánh hai dạng chuẩn trên các quaternion thuần ảo $x_1 i + x_2 j + x_3 ij$.

::: figure fig:csa-norm {fig=a6-csa-norm width=0.9}
Chuẩn trên các quaternion thuần ảo $v = x_1 i + x_2 j + x_3 ij$. Bên trái: trong $(-1, -1)_{\mathbb{R}}$, $N(v) = x_1^2 + x_2^2 + x_3^2$, và các phần tử với $N(v) = 1$ lập thành mặt cầu đơn vị. Bên phải: trong $(1, 1)_{\mathbb{R}}$, $N(v) = x_3^2 - x_1^2 - x_2^2$, và các phần tử với $N(v) = 0$ lập thành một nón. Mỗi điểm khác không của nón là một ước của không.
:::

## Vành chia hoặc vành ma trận

::: proposition prop:csa-quaternion-simple (Hai loại đại số quaternion) {lean="none: tâm, tính đơn và phép thử phân rã cần một phép xét trường hợp trên cơ sở chuẩn, một phép tính dài mà Lean chưa có"}
Tâm của $(a, b)_k$ là $k$, và $(a, b)_k$ là một vành đơn. Nó là một vành chia hoặc đẳng cấu với $M_2(k)$. Nó đẳng cấu với $M_2(k)$ đúng khi $N(x) = 0$ với một $x \neq 0$ nào đó.
:::

::: proof
Cho $x = x_0 + x_1 i + x_2 j + x_3 ij$. Từ bảng nhân, $ix - xi = 2x_2\, ij + 2ax_3\, j$ và $jx - xj = -2x_1\, ij - 2bx_3\, i$. Vì $2 \neq 0$, $a \neq 0$ và $b \neq 0$, một phần tử của tâm có $x_1 = x_2 = x_3 = 0$. Vậy tâm là $k$.

Để chứng minh tính đơn, ta làm theo chứng minh cho $\mathbb{H}_p$ trong @sec:artw-wedderburn, với $a, b$ tổng quát. Cho $J$ là một iđêan và $0 \neq x \in J$. Phép liên hợp bởi $i$ rồi bởi $j$ cho $4x_0 \in J$. Các phần tử $xi$, $xj$ và $x\,ij$ có hệ số tại $1$ lần lượt là $ax_1$, $bx_2$ và $-abx_3$, nên cũng có $4ax_1, 4bx_2, 4abx_3 \in J$. Một trong các phần tử này khác không, nên $J$ chứa một phần tử khả nghịch và $J = (a, b)_k$.

Vậy $(a, b)_k$ là đơn, có số chiều $4$, và $k$ nằm trong tâm của nó. Phép đếm trong @sec:artw-wedderburn cho thấy nó là một vành chia hoặc là $M_2(k)$. Một vành chia có $N(x) \neq 0$ với mỗi $x \neq 0$, theo @prop:csa-quaternion-norm. Trong $M_2(k)$, ma trận $E_{11} \neq 0$ không khả nghịch. Vậy trong trường hợp $(a, b)_k \cong M_2(k)$, phần tử $x$ được gửi tới $E_{11}$ không khả nghịch, và $N(x) = 0$.
:::

::: example ex:csa-one-b (Đại số $(1, b)_k$ là một vành ma trận)
Trong $M_2(k)$, cho
$$ I = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \qquad J = \begin{bmatrix} 0 & b \\ 1 & 0 \end{bmatrix}, \qquad IJ = \begin{bmatrix} 0 & b \\ -1 & 0 \end{bmatrix} = -JI . $$
Khi đó $I^2 = 1$ và $J^2 = b$, nên @lem:csa-quaternion-maps cho $\varphi : (1, b)_k \to M_2(k)$ với $\varphi(i) = I$ và $\varphi(j) = J$. Ảnh chứa $E_{11} = \frac{1}{2}(1 + I)$, $E_{22} = \frac{1}{2}(1 - I)$, $E_{12} = \frac{1}{2b}(J + IJ)$ và $E_{21} = \frac{1}{2}(J - IJ)$. Vậy $\varphi$ là toàn ánh, và nó là một đẳng cấu vì cả hai vế đều có số chiều $4$. Phần tử $1 + i$ có chuẩn $1 - 1 = 0$, và $\varphi(1 + i) = 2E_{11}$.
:::

## Các quaternion modulo một số nguyên tố

Cho $p$ là một số nguyên tố lẻ. @sec:artw-wedderburn đã chỉ ra rằng $\mathbb{H}_p = (-1, -1)_{\mathbb{F}_p}$ là $M_2(\mathbb{F}_p)$, nhờ một ước của không. Một nghiệm của $x^2 + y^2 + 1$ trong $\mathbb{F}_p$ cho các ma trận tường minh, và @sec:csa-little-wedderburn chỉ ra bằng phép đếm rằng một nghiệm như vậy tồn tại với mỗi $p$. Với $x, y$ như vậy, phần tử $x + yi + j$ có chuẩn $0$ theo @eq:csa-norm. Đặt
$$ I = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad J = \begin{bmatrix} x & y \\ y & -x \end{bmatrix}, \qquad IJ = \begin{bmatrix} -y & x \\ x & y \end{bmatrix} = -JI . $$ {#eq:csa-fp-matrices}
Khi đó $I^2 = -1$ và $J^2 = (x^2 + y^2) \cdot 1 = -1$. Vậy @lem:csa-quaternion-maps cho $\varphi : (-1, -1)_{\mathbb{F}_p} \to M_2(\mathbb{F}_p)$, đơn ánh theo @prop:csa-quaternion-simple, và là một đẳng cấu vì cả hai vế đều có số chiều $4$.

Với $p = 3$, lấy $x = y = 1$; với $p = 5$, lấy $x = 0$, $y = 2$; với $p = 7$, lấy $x = 2$, $y = 3$. Ta được
$$ J_3 = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}, \qquad J_5 = \begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix}, \qquad J_7 = \begin{bmatrix} 2 & 3 \\ 3 & 5 \end{bmatrix} . $$
@fig:csa-norm-mod-p đánh dấu mọi nghiệm của $x^2 + y^2 + 1$ với ba số nguyên tố này. Có $p - 1$ nghiệm khi $p \equiv 1 \pmod 4$ và $p + 1$ nghiệm khi $p \equiv 3 \pmod 4$; @exr:csa-count-zeros yêu cầu chứng minh điều này.

::: figure fig:csa-norm-mod-p {fig=a6-csa-norm-mod-p width=0.95}
Các điểm $(x, y)$ của $\mathbb{F}_p^2$ với $x^2 + y^2 + 1 = 0$, cho $p = 3$, $5$ và $7$. Có lần lượt $4$, $4$ và $8$ điểm như vậy. Mỗi điểm cho nghiệm $x + yi + j$ của dạng chuẩn của $(-1, -1)_{\mathbb{F}_p}$, và các ma trận @eq:csa-fp-matrices. Điểm được khoanh tròn là điểm được dùng trong bài.
:::

## Tính toán trong một đại số quaternion

::: algorithm alg:csa-quaternion (Số học trong một đại số quaternion)
Đầu vào: $a, b \in k$ khác không với $1 + 1 \neq 0$, và $x, y \in (a, b)_k$ cho bởi các tọa độ của chúng trong cơ sở $1, i, j, ij$. Đầu ra: $xy$, $N(x)$, và $x^{-1}$ khi $N(x) \neq 0$.

1. đặt $xy = \sum_{s, t} x_s y_t\, e_s e_t$, trong đó $e_0, \dots, e_3$ là cơ sở $1, i, j, ij$ và mỗi $e_s e_t$ được đọc từ @fig:csa-quaternion-table
2. đặt $N(x) = x_0^2 - ax_1^2 - bx_2^2 + abx_3^2$, và kiểm tra $x\bar x = N(x)$ bằng bước 1
3. nếu $N(x) = 0$, dừng: $x$ không khả nghịch; nếu không, đặt $x^{-1} = N(x)^{-1}\bar x$, kiểm tra $xx^{-1} = x^{-1}x = 1$, và trả về
:::

::: lean alg:csa-quaternion
:::

Bước 2 và bước 3 là @prop:csa-quaternion-norm. Các hàm `Mul`, `Norm` và `Inv` của `examples/A6/quaternion` làm theo thuật toán này trên $\mathbb{Q}$ và trên $\mathbb{F}_p$. Tích, sau khi gom theo các tọa độ, là

```go file=examples/A6/quaternion/quaternion.go region=mul
ab := m(a, b)
c0 := f.Add(f.Add(m(x[0], y[0]), m(a, m(x[1], y[1]))),
    f.Sub(m(b, m(x[2], y[2])), m(ab, m(x[3], y[3]))))
c1 := f.Add(f.Add(m(x[0], y[1]), m(x[1], y[0])),
    m(b, f.Sub(m(x[3], y[2]), m(x[2], y[3]))))
c2 := f.Add(f.Add(m(x[0], y[2]), m(x[2], y[0])),
    m(a, f.Sub(m(x[1], y[3]), m(x[3], y[1]))))
c3 := f.Add(f.Add(m(x[0], y[3]), m(x[3], y[0])),
    f.Sub(m(x[1], y[2]), m(x[2], y[1])))
return Q[E]{c0, c1, c2, c3}
```

và nghịch đảo, sau khi $N(x)$ được tính và nghịch đảo, là

```go file=examples/A6/quaternion/quaternion.go region=inv
c := h.Conj(x)
var y Q[E]
for t := range 4 {
    y[t] = h.F.Mul(c[t], ninv)
}
one := h.Elem(1, 0, 0, 0)
if !h.Equal(h.Mul(x, y), one) || !h.Equal(h.Mul(y, x), one) {
    return Q[E]{}, errors.New("quaternion: the inverse does not check")
}
```

::: check chk:csa-quaternions
1. Trong $(2, 3)_{\mathbb{Q}}$, tìm $(i + j)^2$ và $N(1 + i + j)$.
2. Tìm nghịch đảo của $2 + ij$ trong $\mathbb{H}$.
3. $(-1, 1)_{\mathbb{Q}}$ có phải là một vành chia không?
:::
