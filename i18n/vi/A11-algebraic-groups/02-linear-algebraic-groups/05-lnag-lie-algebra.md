---
title: "Đại số Lie"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/05-lnag-lie-algebra.md
source_hash: "aed0bde8"
translator: agent
reviewed_by: ""
---

Không gian tiếp xúc $T_eG$ của G7 (@def:tspc-tangent) mang một móc, vì không gian này là đại số Lie của một lược đồ nhóm. Ta tính không gian này cho các nhóm cổ điển, và ta chỉ ra rằng số chiều của không gian này là $\dim G$.

## Số đối ngẫu và vectơ tiếp xúc

Cho $X \subseteq k^N$ đóng, $p \in X$ và $v \in k^N$. Với một đa thức $f$, khai triển Taylor và $\varepsilon^2 = 0$ cho
$$ f(p + \varepsilon v) = f(p) + \varepsilon \, d_pf(v) \quad \text{trong } k[\varepsilon] . $$ {#eq:lnag-taylor}
Điều này cũng đúng cho $f = g/h$ với $h(p) \neq 0$, vì $1/(a + \varepsilon b) = a^{-1} - \varepsilon ba^{-2}$. Vậy $v \in T_pX$ khi và chỉ khi $f(p + \varepsilon v) = 0$ với mọi $f$ trong iđêan của $X$. Với một cấu xạ $\varphi$ cho bởi các hàm như vậy, @eq:lnag-taylor chỉ ra rằng $\varphi(p + \varepsilon v) = \varphi(p) + \varepsilon \, d_p\varphi(v)$.

Một phép suy dẫn $D \colon k[G] \to k_e$ mở rộng lên vành địa phương tại $e$ bằng quy tắc đạo hàm thương, theo đúng một cách. Vậy các phép đạo hàm tại $e$ của @thm:tspc-cotangent là các phần tử của $\operatorname{Der}_k(k[G], k_e)$, và $T_eG \cong \operatorname{Der}_k(k[G], k_e)$. Theo @thm:agsc-lie-algebra, không gian này là đại số Lie của lược đồ nhóm trơn có đại số $k[G]$.

::: definition def:lnag-lie-algebra (Đại số Lie của nhóm đại số) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
**Đại số Lie của nhóm đại số** $G$ là $\mathfrak{g} = \operatorname{Lie}(G) = T_eG = \operatorname{Der}_k(k[G], k_e)$, với móc @eq:agsc-bracket của các phép suy dẫn bất biến trái.
:::

Theo @thm:agsc-points, $\operatorname{Lie}(G)$ là đại số Lie của lược đồ nhóm của $G$. Với một đồng cấu $\varphi$, vi phân $d\varphi = d_e\varphi$ của @def:tspc-differential là ánh xạ $D \mapsto D \circ \varphi^*$, tức là ánh xạ của @thm:agsc-lie-algebra.

## Định lý chính

::: theorem thm:lnag-lie-algebra (Đại số Lie của một nhóm đại số tuyến tính) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số.

1. Cho $G \subseteq \mathrm{GL}_n$ đóng, với iđêan $J_G \subseteq k[\mathrm{GL}_n]$. Khi đó $\operatorname{Lie}(G)$ là tập các $X \in \mathfrak{gl}_n$ sao cho $d_1f(X) = 0$ với mọi $f \in J_G$, nghĩa là $f(1 + \varepsilon X) = 0$ với mọi $f \in J_G$. Móc là $[X, Y] = XY - YX$.
2. $\dim \operatorname{Lie}(G) = \dim G$.
3. Một đồng cấu $\varphi \colon G \to H$ cho một đồng cấu đại số Lie $d\varphi \colon \operatorname{Lie}(G) \to \operatorname{Lie}(H)$, và $d(\varphi \circ \psi) = d\varphi \circ d\psi$.
4. Với một nhóm con đóng $H \subseteq G$, vi phân của phép nhúng đồng nhất $\operatorname{Lie}(H)$ với một đại số Lie con của $\operatorname{Lie}(G)$. Đại số Lie con này bằng $\operatorname{Lie}(G)$ khi và chỉ khi $H^\circ = G^\circ$.
:::

*Kế hoạch chứng minh.* Phần 1 và phần 3 phát biểu lại @thm:agsc-lie-algebra cho lược đồ nhóm của $G$. Với phần 2, các điểm trơn của $G$ tạo thành một tập mở khác rỗng, và các phép tịnh tiến đưa các điểm đó đến $e$. Phần 4 so sánh số chiều nhờ phần 2.

::: proof
1. Iđêan $J_G$ là hạt nhân của ánh xạ đại số Hopf $k[\mathrm{GL}_n] \to k[G]$ (@thm:agsc-points), nên iđêan này là một iđêan Hopf. Vậy lược đồ nhóm của $G$ là lược đồ nhóm con đóng của $\mathrm{GL}_n$ có iđêan $J_G$ (@prop:tnag-closed). Theo @thm:agsc-lie-algebra, phần 3, mỗi $X \in \mathfrak{gl}_n$ cho điểm $1 + \varepsilon X$, với phép suy dẫn $D_X(f) = d_1f(X)$ theo @eq:lnag-taylor, và móc $XY - YX$. Theo phần 4 của cùng định lý đó, $\operatorname{Lie}(G)$ là đại số Lie con gồm các $D_X$ với $D_X(J_G) = 0$.
2. Các điểm trơn của $G$ tạo thành một tập mở khác rỗng theo @thm:tspc-smooth-dense. Cho $g$ là một điểm trơn. Ánh xạ $\lambda \colon x \mapsto g^{-1}x$ là một đẳng cấu đa tạp với $\lambda(g) = e$. Ánh xạ này đưa các thành phần đi qua $g$ lên các thành phần đi qua $e$, nên $\dim_g G = \dim_e G$. Theo @prop:tspc-chain, áp dụng cho $\lambda$ và cho nghịch đảo của ánh xạ đó, $d_g\lambda \colon T_gG \to T_eG$ là song ánh. Vậy $e$ là một điểm trơn (@def:tspc-smooth): $\dim T_eG = \dim_e G$. Thành phần duy nhất đi qua $e$ là $G^\circ$, nên $\dim_e G = \dim G^\circ = \dim G$.
3. Theo @thm:agsc-points, $\varphi$ là một đồng cấu lược đồ nhóm. Theo @thm:agsc-lie-algebra, phần 4, $d\varphi(D) = D \circ \varphi^*$ là một đồng cấu đại số Lie. Vì $(\varphi \circ \psi)^* = \psi^* \circ \varphi^*$, ta được $d(\varphi \circ \psi)(D) = D \circ \psi^* \circ \varphi^* = d\varphi(d\psi(D))$.
4. Cho $\iota \colon H \to G$ là phép nhúng. Phép kéo lùi $\iota^*$ của phép nhúng là toàn ánh với hạt nhân $J_H$. Vậy $d\iota(D) = D \circ \iota^*$ là đơn ánh, với ảnh gồm các $D$ triệt tiêu trên $J_H$, một đại số Lie con theo phần 3. Nếu $H^\circ = G^\circ$, thì $\dim H = \dim G$, và hai đại số Lie có cùng số chiều theo phần 2, nên hai đại số đó bằng nhau. Ngược lại, nếu hai đại số đó bằng nhau, thì $\dim H = \dim G$ theo phần 2. Khi đó $H^\circ \subseteq G^\circ$ là các tập đóng bất khả quy có cùng số chiều, nên $H^\circ = G^\circ$.
:::

Chứng minh của phần 2 chỉ ra rằng $e$ là một điểm trơn, và khi đó các phép tịnh tiến chỉ ra rằng mỗi điểm của $G$ là trơn: một nhóm không có điểm kỳ dị. Với lược đồ nhóm của @thm:agsc-points, đây là @prop:agsc-smooth, với $\dim \mathcal{O}(G) = \dim G$.

## Các nhóm cổ điển

::: example ex:lnag-lie-classical (Đại số Lie của các nhóm cổ điển)
Theo @thm:lnag-lie-algebra, phần 1, ta tính $\operatorname{Lie}(G)$ từ iđêan của $G$.

- $\det(1 + \varepsilon X) = 1 + \varepsilon \operatorname{tr} X$ và $\det - 1 \in J_{\mathrm{SL}_n}$, nên $\operatorname{Lie}(\mathrm{SL}_n) \subseteq \mathfrak{sl}_n$, tức là tập các ma trận có vết $0$. Cả hai có số chiều $n^2 - 1$ (@exr:vdim-sl và phần 2), nên $\operatorname{Lie}(\mathrm{SL}_n) = \mathfrak{sl}_n$ trong mọi đặc số (@ex:tspc-sl).
- Iđêan của $B_n$ trong $k[\mathrm{GL}_n]$ sinh bởi các $x_{ij}$ với $i > j$, vì thương $k[x_{ij} : i \le j][1/x_{11} \cdots x_{nn}]$ là một miền nguyên. Vậy $\operatorname{Lie}(B_n) = \mathfrak{b}_n$, tập các ma trận tam giác trên. Cũng như vậy, $\operatorname{Lie}(U_n) = \mathfrak{n}_n$, tập các ma trận tam giác trên ngặt, và $\operatorname{Lie}(D_n)$ là không gian các ma trận đường chéo (@exr:lnag-lie-diagonal).
- Với chính $\mathrm{GL}_n$, iđêan là $0$, và $\operatorname{Lie}(\mathrm{GL}_n) = \mathfrak{gl}_n$.
:::

::: example ex:lnag-lie-b2 (Móc trên $\operatorname{Lie}(B_2)$)
Cho $X, Y \in \mathfrak{b}_2$ có các hàng $(a, b), (0, d)$ và $(a', b'), (0, d')$. Khi đó
$$ XY - YX = \begin{pmatrix} 0 & (a - d)b' - (a' - d')b \\ 0 & 0 \end{pmatrix} . $$
Vậy $[\mathfrak{b}_2, \mathfrak{b}_2] \subseteq \mathfrak{n}_2$, và với $a \neq d$ ánh xạ $\operatorname{ad} X$ đưa $\mathfrak{n}_2$ lên chính nó. Đây là dạng đại số Lie của sự kiện $(B_2, B_2) = U_2$ (@exr:lnag-borel-derived).
:::

Với các nhóm trực giao và các nhóm symplectic, ở đây ta không chứng minh rằng các phương trình định nghĩa sinh ra iđêan của nhóm. Ta cũng ký hiệu $\mathrm{O}(q_n)$ là lược đồ nhóm có iđêan sinh bởi các hệ số của $q_n(gx) - q_n(x)$. Với $g = 1 + \varepsilon X$, ta được $q_n(x + \varepsilon Xx) = q_n(x) + \varepsilon \, b(x, Xx)$. Vậy đại số Lie của lược đồ nhóm này là
$$ \{ X \in \mathfrak{gl}_n : b(x, Xx) = 0 \text{ với mọi } x \} . $$ {#eq:lnag-lie-orthogonal}
Khi $\operatorname{char} k \neq 2$, với ma trận $B$ của $b$, tập này là $\{ X : X^{\mathsf T}B + BX = 0 \}$, có số chiều $n(n - 1)/2$. Cũng như vậy, đại số Lie của lược đồ nhóm $\mathrm{Sp}_{2m}$ là $\mathfrak{sp}_{2m} = \{ X : X^{\mathsf T}J_m + J_mX = 0 \}$, có số chiều $m(2m + 1)$. Đây là các đại số Lie trực giao và các đại số Lie symplectic của A9 (@sec:lalg-classical).

Gói `examples/A11/lie` tính các số chiều này bằng $n^2$ trừ hạng của ma trận gồm các vi phân tại $1$ của các phương trình. Các phép kiểm thử của gói kiểm tra các giá trị sau trên $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$.

| $n$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{SL}_n$ | $3$ | $8$ | $15$ | $24$ | $35$ |
| $\mathrm{O}(q_n)$, $p \neq 2$ | $1$ | $3$ | $6$ | $10$ | $15$ |
| $\mathrm{O}(q_n)$, $p = 2$ | $1$ | $4$ | $6$ | $11$ | $15$ |
| $\mathrm{Sp}_n$, $n$ chẵn | $3$ | | $10$ | | $21$ |

Trong đặc số $0$, lược đồ nhóm $\mathrm{O}(q_n)$ là trơn theo @thm:agsc-cartier. Vậy iđêan của lược đồ nhóm này là iđêan của đa tạp $\mathrm{O}(q_n)$, và $\dim \mathrm{SO}_n = n(n-1)/2$ theo @thm:lnag-lie-algebra. Cùng lập luận đó cho $\dim \mathrm{Sp}_{2m} = m(2m + 1)$. Với $p = 2$ và $n$ lẻ, giá trị là $n(n - 1)/2 + 1$, lớn hơn giá trị trong đặc số $0$ một đơn vị. Trong đặc số $p$, đại số Lie của đa tạp nằm trong @eq:lnag-lie-orthogonal, vì iđêan của đa tạp chứa các phương trình. Việc $\dim \mathrm{SO}_n = n(n-1)/2$ cũng đúng với $p > 1$ không được chứng minh trong chương này.

@fig:lnag-tangent minh họa phần 1 của @thm:lnag-lie-algebra cho một lát cắt của $\mathrm{SL}_2$: các hướng tiếp xúc tại $1$ là các ma trận có vết $0$.

::: figure fig:lnag-tangent {fig=a11-lnag-tangent width=0.6}
Các ma trận đối xứng có các hàng $(w + z, b)$ và $(b, w - z)$ trong $\mathrm{SL}_2(\mathbb{R})$ tạo thành mặt $S$: $w^2 = 1 + z^2 + b^2$. Mặt phẳng tiếp xúc của mặt này tại $1$ là $w = 1$, ảnh tịnh tiến theo $1$ của tập các ma trận đối xứng có vết $0$.
:::

## Đại số Lie của một giao

Với các nhóm con đóng $H, K \subseteq G$, ta có $\operatorname{Lie}(H \cap K) \subseteq \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$ theo phần 4. Đẳng thức có thể không xảy ra.

::: example ex:lnag-strict (Hai đường cong có cùng tiếp tuyến)
Cho $p > 1$, $G = \mathbb{G}_a^2$ với các tọa độ $x, y$, $H = \{(x, x^p)\}$ và $K = \{(x, 0)\}$. Cả hai là các nhóm con đóng, với các iđêan $J_H = (y - x^p)$ và $J_K = (y)$. Một vectơ tiếp xúc tại $0$ là $D = a\,\partial_x + b\,\partial_y$, và $D(y - x^p) = b - px^{p-1}a$ tại $0$, giá trị này bằng $b$. Vậy $\operatorname{Lie}(H) = \operatorname{Lie}(K) = k \times 0$. Nhưng $H \cap K = \{(x, 0) : x^p = 0\} = \{0\}$, nên $\operatorname{Lie}(H \cap K) = 0$ (@fig:lnag-strict). Đại số $k[x, y]/(J_H + J_K) = k[x]/(x^p)$ có phần tử lũy linh khác không $x$; Mục 2.8 dùng phần tử này để giải thích vì sao đẳng thức không xảy ra.
:::

::: figure fig:lnag-strict {fig=a11-lnag-strict width=0.6}
Các nhóm con $H$: $y = x^p$ và $K$: $y = 0$ của $\mathbb{G}_a^2$, được vẽ với số mũ $3$. Hai nhóm con này chỉ gặp nhau tại $0$, và tại đó chúng có cùng đường tiếp tuyến, nên $\operatorname{Lie}(H) = \operatorname{Lie}(K)$.
:::

::: check chk:lnag-lie-algebra
1. Tìm $\operatorname{Lie}(\mathbb{G}_m)$ với $\mathbb{G}_m = \mathrm{GL}_1$.
2. Cho $n \ge 1$. Tìm $\operatorname{Lie}$ của nhóm hữu hạn các điểm $\mu_n = \{ t : t^n = 1 \}$, trong mọi đặc số.
3. Tìm đại số Lie của nhóm con đóng của $\mathrm{GL}_2$ gồm các ma trận $\operatorname{diag}(t, t^2)$.
:::
