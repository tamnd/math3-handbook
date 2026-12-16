---
title: Lời giải
source: content/A4-rings/10-canonical-forms/solutions.md
source_hash: "ce7bea7e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:canf-module
1. Có. Với $v = e_1 + e_2$, $Av = (1, 2)$, và $v, Av$ độc lập, nên $v$ sinh ra $V_A$. $\operatorname{Ann}(V_A) = (m_A) = ((x - 1)(x - 2))$, và $\operatorname{Ann}(e_1) = (x - 1)$, vì $Ae_1 = e_1$.
2. Ở đây $x$ tác động như $1$, nên mỗi không gian con là một môđun con, và $V_A = Fe_1 \oplus Fe_2$. Mỗi đường thẳng $Fe_i$ cyclic với linh hóa tử $(x - 1)$, nên nó đẳng cấu với $F[x]/(x - 1)$. Với mọi $v$, $F[x]\,v = Fv$ có số chiều không quá $1$, nên không $v$ nào sinh ra $V_A$.
3. Các không gian con $A$-bất biến: $0$, đường thẳng $\mathbb{R}e_1$ và $\mathbb{R}^2$. Một đường thẳng $\mathbb{R}v$ với $v = (a, b)$ và $b \neq 0$ không bất biến, vì $Av = (b, 0)$ không phải là bội của $v$.
:::

::: answer chk:canf-presentation
1. $xI - A = \begin{pmatrix} x - 1 & -1 \\ 0 & x - 1 \end{pmatrix}$. Phần tử $-1$ khả nghịch và định thức là $(x - 1)^2$, nên dạng chuẩn Smith là $\operatorname{diag}(1, (x - 1)^2)$.
2. Modulo $K$, $x e_1 \equiv Ae_1 = 2e_1$, nên $x^2 e_1 \equiv 4 e_1$, và $x e_2 \equiv 3 e_2$. Vậy $x^2 e_1 + x e_2 \equiv (4, 3)$.
3. Tích các phần tử trên đường chéo là $\det(xI - A) = \chi_A$ nhân một phần tử khả nghịch, và $\chi_A$ đơn khởi bậc $n$, nên nó khác $0$.
:::

::: answer chk:canf-rational
1. $(x - 2)(x^2 + 3) = x^3 - 2x^2 + 3x - 6$, nên
$$ R(A) = (2) \oplus (2) \oplus \begin{pmatrix} 0 & 0 & 6 \\ 1 & 0 & -3 \\ 0 & 1 & 2 \end{pmatrix} . $$
2. $A$ đã ở dạng chính tắc hữu tỉ: nó là một ma trận khối đường chéo gồm các ma trận đồng hành $C(d_1), \dots, C(d_s)$ với $d_1 \mid \dots \mid d_s$.
3. Tổng các bậc là $2$, nên $d_1 = x - a$ và $d_2 = x - a$. Đó là các ma trận vô hướng $aI$.
:::

::: answer chk:canf-similarity
1. Có. Cả hai có $\chi = (x - 2)^2$, và không ma trận nào vô hướng, nên mỗi ma trận có một nhân tử bất biến duy nhất $(x - 2)^2$.
2. Dạng chuẩn Smith của $\operatorname{diag}(x - 1, x - 2, x - 2)$ là $\operatorname{diag}(1, x - 2, (x - 1)(x - 2))$. Vậy các bất biến đồng dạng là $x - 2$ và $(x - 1)(x - 2)$.
3. Có. Nhân tử bất biến cuối là $m$ và tích là $\chi$. Nếu $\deg m = 3$, danh sách là $(m)$. Nếu $\deg m = 2$, danh sách là $(\chi/m, m)$. Nếu $\deg m = 1$, danh sách là $(m, m, m)$. Vậy $\chi$ và $m$ xác định danh sách, và áp dụng @thm:canf-similarity.
:::

::: answer chk:canf-jordan
1. $J_2(3) \oplus J_1(3) \oplus J_3(-1)$. Các nhân tử bất biến là $x - 3$ và $(x - 3)^2 (x + 1)^3$.
2. Các mức giảm là $3$ và $2$: ba khối, hai khối có cỡ ít nhất $2$, không khối nào có cỡ ít nhất $3$. Vậy các cỡ là $2, 2, 1$.
3. $r_{k-1} - r_k$ là số các ước sơ cấp $(x - \lambda)^e$ với $e \geq k$, theo @prop:canf-block-count. Số này không thể tăng khi $k$ tăng.
:::

::: answer chk:canf-cayley-hamilton
1. Mỗi $d_i$ chia hết $(x - 1)^2$ và có bậc ít nhất $1$, và tổng các bậc là $6$, với $d_s = (x - 1)^2$. Các danh sách là $(x - 1)^2, (x - 1)^2, (x - 1)^2$; rồi $x - 1, x - 1, (x - 1)^2, (x - 1)^2$; và $x - 1, x - 1, x - 1, x - 1, (x - 1)^2$.
2. Không. Theo @cor:canf-char-min, $m_A$ chia hết $\chi_A$, nhưng $x^3 - x$ không chia hết $x^3$.
3. $A^2 = A$ nói rằng $x^2 - x = x(x - 1)$ triệt tiêu $A$, nên $m_A$ chia hết $x(x - 1)$. Các nhân tử của nó phân biệt và tuyến tính, nên $A$ chéo hóa được.
:::

::: answer chk:canf-dictionary
1. Với $\mathbb{Z}/2 \leftrightarrow F[x]/(x)$ và $\mathbb{Z}/4 \leftrightarrow F[x]/(x^2)$, toán tử là ma trận lũy linh $J_1(0) \oplus J_2(0)$ cỡ $3$.
2. Mọi toán tử $T$ có một vectơ $v$ với $m_{T,v} = m_T$.
3. Các phân hoạch của $3$ là $3$, $2 + 1$ và $1 + 1 + 1$. Vậy có $3$ nhóm và $3$ lớp ma trận lũy linh.
:::

::: answer chk:canf-finite-fields
1. $5^2 + 5 = 30$ lớp đồng dạng, và $5^2 - 1 = 24$ lớp liên hợp của $\mathrm{GL}_2$.
2. $A^2 = I$ nghĩa là $m_A$ chia hết $x^2 - 1 = (x - 1)^2$ trên trường này. Vậy $m_A = x - 1$ hoặc $(x - 1)^2$: lớp của $I$, và lớp của $J_2(1)$ với $3$ phần tử.
3. $1 + 1 + 8 + 8 + 12 + 6 + 6 + 6 = 48$. Có.
:::

## Lời giải

::: solution exr:canf-rational-from-factors
Cỡ là $1 + 2 + 3 = 6$. $\chi_A = (x + 1)^3 (x - 2)^3$ và $m_A = (x + 1)(x - 2)^2$. Vì $(x + 1)(x - 2) = x^2 - x - 2$ và $(x + 1)(x - 2)^2 = x^3 - 3x^2 + 4$, nên
$$ R(A) = (-1) \oplus \begin{pmatrix} 0 & 2 \\ 1 & 1 \end{pmatrix} \oplus \begin{pmatrix} 0 & 0 & -4 \\ 1 & 0 & 0 \\ 0 & 1 & 3 \end{pmatrix} . $$
:::

::: solution exr:canf-jordan-from-divisors
Dạng Jordan là $J_3(1) \oplus J_1(1) \oplus J_2(-2) \oplus J_1(-2) \oplus J_1(i)$, cỡ $8$. Theo quy tắc của @thm:snf-elementary, các lũy thừa lớn nhất của mỗi nhân tử đi vào nhân tử bất biến cuối, và các lũy thừa còn lại đi vào nhân tử đứng trước. Vậy $d_1 = (x - 1)(x + 2)$ và $d_2 = (x - 1)^3 (x + 2)^2 (x - i)$. Khi đó $\chi_A = (x - 1)^4 (x + 2)^3 (x - i)$ và $m_A = d_2$.
:::

::: solution exr:canf-similar-three
$A - 2I$ và $B - 2I$ có hạng $1$ và bình phương bằng $0$. Vậy $A$ và $B$ có các khối $J_2(2)$ và $J_1(2)$, và các nhân tử bất biến $x - 2$ và $(x - 2)^2$. $C = J_3(2)$ có một nhân tử bất biến duy nhất $(x - 2)^3$. Vậy $A$ và $B$ đồng dạng, và $C$ không đồng dạng với ma trận nào trong hai ma trận đó.
:::

::: solution exr:canf-cayley-check
$\chi_A = x^2 - 5x - 2$. $A^2 = \begin{pmatrix} 7 & 10 \\ 15 & 22 \end{pmatrix}$, và $A^2 - 5A - 2I = \begin{pmatrix} 7 - 5 - 2 & 10 - 10 \\ 15 - 15 & 22 - 20 - 2 \end{pmatrix} = 0$. $A$ không vô hướng, nên $s = 1$ và nhân tử bất biến duy nhất là $x^2 - 5x - 2$.
:::

::: solution exr:canf-smith-three
$$ xI - A = \begin{pmatrix} x - 3 & -1 & 0 \\ 1 & x - 1 & 0 \\ 0 & 0 & x - 2 \end{pmatrix} . $$
Đổi chỗ hai hàng đầu. Trừ hàng thứ hai cho $x - 3$ lần hàng đầu mới, và trừ cột thứ hai cho $x - 1$ lần cột đầu. Phần tử ở vị trí $(2, 2)$ trở thành $-1 - (x - 3)(x - 1) = -(x - 2)^2$. Vậy $xI - A \approx \operatorname{diag}(1, -(x - 2)^2, x - 2)$. Đổi chỗ hai hàng cuối và hai cột cuối, và làm cho các phần tử đơn khởi: dạng chuẩn Smith là $\operatorname{diag}(1, x - 2, (x - 2)^2)$. Khi đó
$$ R(A) = (2) \oplus \begin{pmatrix} 0 & -4 \\ 1 & 4 \end{pmatrix}, \qquad J = J_1(2) \oplus J_2(2) . $$
:::

::: solution exr:canf-minpoly-from-smith
Các nhân tử bất biến là $x$, $x(x - 1)$ và $x(x - 1)^2$. Vậy $\chi_A = x^3 (x - 1)^3$ và $m_A = x(x - 1)^2$. Các ước sơ cấp là $x, x, x, x - 1, (x - 1)^2$, và dạng Jordan là $J_1(0) \oplus J_1(0) \oplus J_1(0) \oplus J_1(1) \oplus J_2(1)$. Hạt nhân của $A$ có số chiều $3$, mỗi khối tại $0$ góp một chiều, nên hạng là $3$. $A$ không chéo hóa được, vì $(x - 1)^2$ chia hết $m_A$.
:::

::: solution exr:canf-nilpotent-classes
Các phân hoạch của $3$ cho ba lớp.

| Các khối | Nhân tử bất biến | $\operatorname{rank} N$ | $\operatorname{rank} N^2$ |
| --- | --- | --- | --- |
| $J_3(0)$ | $x^3$ | $2$ | $1$ |
| $J_2(0) \oplus J_1(0)$ | $x, x^2$ | $1$ | $0$ |
| $0$ | $x, x, x$ | $0$ | $0$ |

Với cỡ $5$ có $7$ lớp, mỗi lớp ứng với một trong các phân hoạch $5$, $4 + 1$, $3 + 2$, $3 + 1 + 1$, $2 + 2 + 1$, $2 + 1 + 1 + 1$ và $1 + 1 + 1 + 1 + 1$.
:::

::: solution exr:canf-transpose
$xI - A^{\mathsf T} = (xI - A)^{\mathsf T}$. Nếu $P(xI - A)Q = D$ là dạng chuẩn Smith, thì $Q^{\mathsf T}(xI - A^{\mathsf T})P^{\mathsf T} = D^{\mathsf T} = D$, và $P^{\mathsf T}$, $Q^{\mathsf T}$ khả nghịch. Vậy $xI - A$ và $xI - A^{\mathsf T}$ có cùng dạng chuẩn Smith, và $A \sim A^{\mathsf T}$ theo @thm:canf-similarity. Chứng minh cho thấy có một $S$ với $A^{\mathsf T} = S^{-1}AS$, nhưng không dựng ra nó.
:::

::: solution exr:canf-f2-classes
Theo @prop:canf-classes-gl2 với $q = 2$, có $6$ lớp:

| Nhân tử bất biến | Một ma trận | Kích thước |
| --- | --- | --- |
| $x, x$ | $0$ | $1$ |
| $x + 1, x + 1$ | $I$ | $1$ |
| $x^2$ | $J_2(0)$ | $3$ |
| $(x + 1)^2$ | $J_2(1)$ | $3$ |
| $x(x + 1)$ | $\operatorname{diag}(0, 1)$ | $6$ |
| $x^2 + x + 1$ | $\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ | $2$ |

Tổng các kích thước là $16 = 2^4$. Các lớp khả nghịch là các lớp của $I$, $J_2(1)$ và $C(x^2 + x + 1)$, với các kích thước $1$, $3$ và $2$. Nhóm $\mathrm{GL}_2$ hoán vị $3$ vectơ khác không của $F^2$, và chỉ $I$ giữ cố định tất cả chúng. Vậy $\mathrm{GL}_2 \cong S_3$, và các lớp khớp nhau: phần tử đơn vị, $3$ chuyển vị và $2$ vòng độ dài $3$.
:::

::: solution exr:canf-diagonalizable
1. $m = x^2 + 1$. Nó bất khả quy trên $\mathbb{Q}$ và $\mathbb{R}$, nên ma trận không chéo hóa được trên đó. Trên $\mathbb{C}$, $m = (x - i)(x + i)$, và ma trận chéo hóa được.
2. $m = (x - 1)^2$, nên nó không chéo hóa được trên trường nào.
3. $m_A$ chia hết $x^3 - x = x(x - 1)(x + 1)$. Trong $\mathbb{Q}$, ba nghiệm phân biệt, nên $A$ chéo hóa được trên cả ba trường. Trên trường có $2$ phần tử, $x^3 - x = x(x + 1)^2$, và $A = J_2(1)$ thỏa $A^2 = I$, nên $A^3 = A$, nhưng nó không chéo hóa được.
4. $e_1$ là một vectơ cyclic, nên $m = \chi = x^3 - 1 = (x - 1)(x^2 + x + 1)$. Nhân tử $x^2 + x + 1$ bất khả quy trên $\mathbb{Q}$ và $\mathbb{R}$, nên ma trận không chéo hóa được trên đó. Trên $\mathbb{C}$, ba căn bậc ba của $1$ phân biệt, và ma trận chéo hóa được.
:::

::: solution exr:canf-presentation-dimension
1. Chứng minh của @thm:canf-presentation cho thấy mỗi $f$ đồng dư modulo $K$ với một cột hằng. Vậy các lớp của $e_1, \dots, e_n$ sinh ra $F[x]^n / K$ trên $F$.
2. Vì $K \subseteq \ker \varepsilon$, ánh xạ $\varepsilon$ cảm sinh một ánh xạ tuyến tính $\bar\varepsilon: F[x]^n / K \to V_A$, là toàn ánh vì $\varepsilon$ là toàn ánh. Nguồn có số chiều không quá $n$, và đích có số chiều $n$. Vậy $\bar\varepsilon$ là một song ánh, và $\ker \varepsilon = K$.
3. Với dạng chuẩn Smith $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$, $F[x]^n / K \cong \bigoplus F[x]/(d_i)$, có số chiều $\sum \deg d_i = \deg \det(xI - A) = n$.
:::

::: solution exr:canf-real-similar
Phần thực và phần ảo của $AS = SB$ cho $AU = UB$ và $AV = VB$. Vậy $A(U + tV) = (U + tV)B$ với mọi $t$ thực. Hàm $p(t) = \det(U + tV)$ là một đa thức theo $t$ có bậc không quá $n$, và $p(i) = \det S \neq 0$. Vậy $p$ không phải là đa thức không, và nó có không quá $n$ nghiệm. Chọn một $t$ thực không phải là nghiệm. Khi đó $R = U + tV$ thực và khả nghịch, và $B = R^{-1}AR$.
:::

::: solution exr:canf-classes-three
Theo @thm:canf-similarity, ta đếm các danh sách $d_1 \mid \dots \mid d_s$ các đa thức đơn khởi có tổng các bậc là $3$.

- $s = 1$: một đa thức bậc ba đơn khởi bất kỳ, $q^3$ danh sách.
- $s = 2$: $\deg d_1 = 1$ và $\deg d_2 = 2$, với $d_1 = x - a$ chia hết $d_2 = (x - a)(x - b)$, $q^2$ danh sách.
- $s = 3$: $d_1 = d_2 = d_3 = x - a$, $q$ danh sách.

Vậy có $q^3 + q^2 + q$ lớp. Với $\mathrm{GL}_3$, loại các danh sách có nghiệm $0$: còn lại $q^3 - q^2$ đa thức bậc ba có hệ số tự do khác không, $(q - 1)^2$ cặp $a, b \neq 0$ và $q - 1$ giá trị $a \neq 0$. Tổng là $q^3 - q$. Với $q = 2$, các số đếm là $14$, như trong @exr:rcf-f2-classes, và $6$.
:::

::: solution exr:canf-commuting
1. $v \mapsto Sv$ là $F$-tuyến tính. Nó tôn trọng phép nhân với $x$ khi và chỉ khi $S(Av) = A(Sv)$ với mọi $v$, tức là $SA = AS$. Khi đó nó tôn trọng phép nhân với mọi đa thức.
2. Một đồng cấu $\varphi$ được xác định bởi $\bar g = \varphi(\bar 1)$, vì $\varphi(\bar f) = f \cdot \varphi(\bar 1) = \bar f \bar g$. Mỗi $\bar g$ cho một đồng cấu. Trong $V_A$, điều này nói rằng $S = g(A)$. Hai đa thức cho cùng một ma trận khi và chỉ khi $d = m_A$ chia hết hiệu của chúng, nên không gian các ma trận này đẳng cấu với $F[x]/(d)$, có số chiều $\deg d = n$.
3. Theo phần 1, các ma trận giao hoán với $A$ là các tự đồng cấu của $V_A \cong \bigoplus_i F[x]/(d_i)$. Chúng là các ma trận của các đồng cấu $F[x]/(d_i) \to F[x]/(d_j)$. Một đồng cấu như vậy được xác định bởi $\bar g = \varphi(\bar 1)$ với $d_i \bar g = 0$ trong $F[x]/(d_j)$, tức là $d_j \mid d_i g$. Với $h = \gcd(d_i, d_j)$, điều này nói rằng $(d_j / h) \mid g$. Vậy các đồng cấu tạo thành không gian $(d_j/h)F[x] / (d_j)$, đẳng cấu với $F[x]/(h)$, có số chiều $\deg h$. Cộng lại theo $i$ và $j$ ta được $\sum_{i,j} \deg \gcd(d_i, d_j)$.
:::

::: solution exr:canf-weierstrass
1. Lấy $P = B^{-1}$ và $Q = I$: $B^{-1}(xB - A) = xI - B^{-1}A$.
2. Nếu $P(xB - A)Q = xB' - A'$ với $P$ và $Q$ là các ma trận hằng khả nghịch, thì $P$ và $Q$ khả nghịch trên $F[x]$, và hai chùm có cùng dạng chuẩn Smith theo @prop:snf-minors. Ngược lại, theo phần 1, các chùm tương đương chặt với $xI - M$ và $xI - M'$ với $M = B^{-1}A$ và $M' = B'^{-1}A'$, có cùng dạng chuẩn Smith. Theo @thm:canf-similarity, $M' = S^{-1}MS$ với một ma trận hằng khả nghịch $S$. Khi đó $xI - M' = S^{-1}(xI - M)S$, và các chùm tương đương chặt.
3. Bài báo gọi các nhân tử $(x - \lambda)^e$ là *Elementartheiler*, nguồn gốc của tên gọi ước sơ cấp. Bài báo làm việc với chùm theo hai biến, $uB - vA$ theo ký hiệu của ta, và chỉ cần định thức của nó không đồng nhất bằng $0$.
:::

::: solution exr:canf-frobenius
1. Theo @prop:snf-minors, $\Delta_{n-1}$ là tích của $n - 1$ phần tử đầu trên đường chéo của dạng chuẩn Smith, $d_1 \cdots d_{s-1}$, và $\Delta_n = \chi_A$ là tích của tất cả các phần tử đó. Vậy $\chi_A / \Delta_{n-1} = d_s = m_A$ theo @thm:canf-cayley-hamilton.
2. $(xI - A)\operatorname{adj}(xI - A) = \chi_A I$, nên $\Delta_{n-1}(xI - A)C(x) = \Delta_{n-1} m_A I$. Vì $F[x]$ là một miền, ta có thể giản ước $\Delta_{n-1} \neq 0$.
3. Với ma trận của @ex:canf-ranks, mọi phần tử của $\operatorname{adj}(xI - A)$ là bội của $x - 2$. Phần tử ở vị trí $(4, 4)$ là $(x - 2)^3$ và phần tử ở vị trí $(1, 2)$ là $(x - 2)(x + 1)$, nên $\Delta_3 = x - 2$, và $m_A = (x - 2)^3(x + 1)/(x - 2) = (x - 2)^2(x + 1)$, như trong ví dụ.
:::

::: solution exr:canf-compute
1. Với $A$, gói cho $x - 2$ và $x^3 - 3x^2 + 4 = (x - 2)^2(x + 1)$, và
$$ R(A) = (2) \oplus \begin{pmatrix} 0 & 0 & -4 \\ 1 & 0 & 0 \\ 0 & 1 & 3 \end{pmatrix} . $$
Ma trận đối xứng $A + A^{\mathsf T}$ có một nhân tử bất biến duy nhất $x^4 - 10x^3 + 3x^2 + 92x - 32 = (x - 4)(x^3 - 6x^2 - 21x + 8)$, nên dạng hữu tỉ của nó là ma trận đồng hành của đa thức này, với cột cuối $(32, -92, -3, 10)$.
2. `Jordan` trả về các khối $J_3(1)$, $J_2(1)$, $J_1(-2)$ và báo rằng chúng lấp đầy $\mathbb{Q}^5$, với mọi $S$. Các bài kiểm thử của gói làm điều này cho $300$ trường hợp ngẫu nhiên.
3. Một lần chạy với $2 \times 10^4$ mẫu cho khoảng $99.5\%$ ma trận cyclic và khoảng $13\%$ có $\chi_A$ tách. Một ma trận không cyclic chỉ khi $\chi_A$ có nghiệm bội và ma trận còn đặc biệt thêm nữa, nên điều này hiếm. Một đa thức bậc ba ngẫu nhiên $\chi_A$ hiếm khi có ba nghiệm hữu tỉ.
:::
