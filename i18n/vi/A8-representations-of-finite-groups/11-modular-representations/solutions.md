---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/11-modular-representations/solutions.md
source_hash: "6923fce1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:modr-opening
1. Có. Trên $\mathbb{F}_5$, tổng $3$ của $u$ khác $0$, nên $u \notin V_0$, và $k^3 = L \oplus V_0$ như với $p = 2$. Điều này cũng suy ra từ @thm:msk-maschke, vì $5 \nmid 6$.
2. Theo phần 3 của @prop:modr-cyclic-p, một vectơ sinh ra $J_3$ đúng khi nó không nằm trong $\ker N^2$. Vậy có $3^3 - 3^2 = 18$ vectơ sinh ra $J_3$.
3. Theo chứng minh phần 3 của @prop:modr-cyclic-p, một môđun con có số chiều $1$ là $\ker N$, đường thẳng sinh bởi $x - 1$. Trên $\mathbb{F}_2$, hai vectơ khác không còn lại, $1$ và $x$, bị $g$ dời đi.
:::

::: answer chk:modr-indecomposable
1. Theo phần 2 của @prop:modr-p-group, $J = I$ có số chiều $4 - 1 = 3$. Một cơ sở là $a - 1$, $b - 1$ và $ab - 1$, tức các phần tử $g - 1$ với $g \ne 1$.
2. Iđêan $P_1 = k[G]e$ có cơ sở $e, se$, nên nó có số chiều $2$. Iđêan $k[G](1 - e) \cong M_2(\mathbb{F}_2)$ có số chiều $4$, và nó là tổng của hai bản sao của mặt phẳng $V_0$. Vậy $6 = 2 + 2 \cdot 2$.
3. Nhóm con $P = \langle g^2 \rangle$ có cấp $3$ và chuẩn tắc. Vậy nó tác động như ánh xạ đồng nhất trên mỗi môđun đơn, và các môđun đơn là các môđun đơn của $G/P \cong C_2$. Vì $2$ khả nghịch trong $\mathbb{F}_3$, ta có $k[C_2] = k\frac{1 + h}{2} \times k\frac{1 - h}{2}$ với phần tử sinh $h$ của $C_2$. Vậy có hai môđun đơn, cả hai đều có số chiều $1$: trên một môđun, $g$ tác động như $1$, và trên môđun kia như $-1$.
:::

::: answer chk:modr-count
1. Các lớp của $A_4$ là các lớp của $1$, $(1\,2)(3\,4)$, $(1\,2\,3)$ và $(1\,3\,2)$, có các cấp $1, 2, 3, 3$. Các lớp $3$-chính quy là các lớp của $1$ và $(1\,2)(3\,4)$.
2. Phần tử $g$ có cấp $6$, và $g^2 = (1\,3\,2)$, $g^3 = (4\,5)$, $g^4 = (1\,2\,3)$. Với $p = 2$, $g_p = (4\,5)$ và $g_{p'} = (1\,2\,3)$. Với $p = 3$, $g_p = (1\,2\,3)$ và $g_{p'} = (4\,5)$. Trong cả hai trường hợp, hai nhân tử đều là lũy thừa của $g$, nên chúng giao hoán.
3. Các lớp của $S_5$ có các kiểu chu trình $1^5$, $2\,1^3$, $3\,1^2$, $2^2\,1$, $4\,1$, $3\,2$ và $5$, với các cấp $1, 2, 3, 2, 4, 6, 5$. Mọi lớp trừ các $5$-chu trình đều $5$-chính quy. Vậy có $6$ môđun đơn theo @thm:modr-number-simples.
:::

::: answer chk:modr-brauer
1. Ở đây $\varphi_V(1) = \dim V = 2$, và mỗi $g$ có trị riêng $1$ hai lần, nên $\varphi_V(g) = 2$. Vết của $1$ là $1 + 1 = 0$ trong $\mathbb{F}_2$, nên vết không nhận ra số chiều.
2. Ở đây $a = 0$, $m = 8$ và $P = \Phi_8 = x^4 + 1$. Modulo $3$, $x^4 + 1 = (x^2 + x + 2)(x^2 + 2x + 2)$, vì tích này bằng $x^4 + 3x^3 + 6x^2 + 6x + 4$. Cả hai nhân tử đều bất khả quy, vì chúng không có nghiệm trong $\mathbb{F}_3$. Vậy $F = \mathbb{F}_9$.
3. Khi đó mọi phần tử đều $p$-chính quy, nên một đặc trưng Brauer được xác định trên toàn bộ $G$. Theo @prop:modr-reduction-character, $\varphi_{\bar\rho} = \chi_\rho$ trên toàn bộ $G$: đặc trưng Brauer của một rút gọn là đặc trưng thường.
:::

::: answer chk:modr-decomposition
1. Các bậc là $1, 1, 2, 3, 3$. Hàng của $1$ là $(1, 0)$, nên $\dim S_1 = 1$. Hàng của $\chi_2$ là $(0, 1)$, nên $\dim V_0 = 2$. Các hàng của $\chi_3$ và $\chi_3'$ xác nhận điều này: $3 = 1 + 2$.
2. Tính giá trị $\chi(g) = \sum_j d_{\chi j}\varphi_j(g)$ tại $g = 1$, và dùng $\varphi_j(1) = \dim S_j$.
3. Nhóm $C_3$ có một môđun đơn trong đặc số $3$, là môđun tầm thường, theo @prop:modr-p-group. Mỗi đặc trưng trong ba đặc trưng đều có bậc $1$ và rút gọn thành môđun đó. Vậy $D$ là một cột gồm ba phần tử $1$.
:::

::: answer chk:modr-cartan
1. Có một môđun đơn, là môđun tầm thường, và $P_1 = k[G]$ có $4$ nhân tử hợp thành tầm thường. Vậy $C = (4)$. Ngoài ra $D$ là một cột gồm bốn phần tử $1$, và $D^{\mathsf T}D = (4)$.
2. Với $C = \operatorname{diag}(2, 1)$, $\dim P_1 = 2 \cdot 1 = 2$ và $\dim P_{V_0} = 1 \cdot 2 = 2$. Khi đó $n_1\dim P_1 + n_{V_0}\dim P_{V_0} = 1 \cdot 2 + 2 \cdot 2 = 6 = |S_3|$.
3. Các cột của $D_{S_4, 3}$ là $(1, 0, 1, 0, 0)$, $(0, 1, 1, 0, 0)$, $(0, 0, 0, 1, 0)$ và $(0, 0, 0, 0, 1)$. Các tích vô hướng của chúng cho
$$ C_{S_4, 3} = \begin{pmatrix} 2 & 1 & 0 & 0 \\ 1 & 2 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, $$
với $\det C = 3$. Số chiều của các $P_j$ là $3, 3, 3, 3$, và $1 \cdot 3 + 1 \cdot 3 + 3 \cdot 3 + 3 \cdot 3 = 24$.
:::

::: answer chk:modr-blocks
1. Một khối. Theo phần 1 của @prop:modr-cyclic-p, $k[C_p] \cong k[x]/((x - 1)^p)$. Một lũy đẳng $f$ của vành này có dạng $f(1) + (x - 1)q$, với $f(1)$ bằng $0$ hoặc $1$. Khi đó $f$ hoặc $1 - f$ vừa lũy linh vừa lũy đẳng, nên nó bằng $0$. Vậy $1$ là lũy đẳng trung tâm nguyên thủy duy nhất.
2. Ở đây $|A_4| = 4 \cdot 3$, và các bậc là $1, 1, 1, 3$. Chỉ đặc trưng bậc $3$ có $3 \mid \chi(1)$, nên nó là đặc trưng duy nhất có khuyết không.
3. Bậc của nó là $1$, và $p^a \ge p$ không chia hết $1$. Vậy điều kiện của @thm:modr-defect-zero không thỏa với nó.
:::

## Bài tập

::: solution exr:modr-s3-simples
Theo @sec:modr-indecomposable, $J = kN$, nên $B = k[G]/J$ nửa đơn với số chiều $5$. Mỗi môđun đơn $S$ cho một nhân tử $M_n(E)$ của $B$, trong đó $E = \operatorname{End}_{k[G]}(S)^{\mathrm{op}}$ và $n = \dim_E S$, theo @thm:artw-artin-wedderburn. Nhân tử này có số chiều $n^2\dim_k E \ge 1$. Môđun tầm thường cho một nhân tử có số chiều $1$. Các ma trận của $S_3$ trên $V_0$ sinh ra $M_2(\mathbb{F}_2)$, nên mọi tự đồng cấu của $V_0$ giao hoán với toàn bộ $M_2(\mathbb{F}_2)$ và là một vô hướng. Vậy $V_0$ cho nhân tử $M_2(\mathbb{F}_2)$, có số chiều $4$. Vì $1 + 4 = 5$, không còn chỗ cho nhân tử thứ ba, và do đó không có môđun đơn thứ ba.
:::

::: solution exr:modr-a4-regular
Các lớp của $A_4$ là các lớp của $1$, $(1\,2)(3\,4)$, $(1\,2\,3)$ và $(1\,3\,2)$, có các cỡ $1, 3, 4, 4$ và các cấp $1, 2, 3, 3$. Các lớp $2$-chính quy là các lớp có cấp $1, 3, 3$, gồm ba lớp. Các lớp $3$-chính quy là các lớp có cấp $1, 2$, gồm hai lớp. Vậy có $2$ $\overline{\mathbb{F}}_3[A_4]$-môđun đơn theo @thm:modr-number-simples. Đó là môđun tầm thường và rút gọn của đặc trưng bậc $3$, rút gọn này đơn theo @thm:modr-defect-zero, vì $3 \mid 3$.
:::

::: solution exr:modr-c3-radical
Theo phần 2 của @prop:modr-p-group, $J = I$ có cơ sở $g - 1$, $g^2 - 1$. Vì $3 = 0$ trong $\mathbb{F}_3$,
$$ (g - 1)^2 = g^2 - 2g + 1 = g^2 + g + 1 = (g^2 - 1) + (g - 1) . $$
Vậy $g - 1$ và $(g - 1)^2$ nằm trong $J$, và chúng là ảnh của cơ sở $g - 1$, $g^2 - 1$ qua ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, một ma trận khả nghịch. Vậy chúng là một cơ sở của $J$.
:::

::: solution exr:modr-c7
Modulo $2$, $x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$, một tích các nhân tử bất khả quy phân biệt. Vậy theo định lý số dư Trung Hoa, $\mathbb{F}_2[C_7] \cong \mathbb{F}_2[x]/(x^7 - 1)$ là tích của ba trường $\mathbb{F}_2$, $\mathbb{F}_2[x]/(x^3 + x + 1)$ và $\mathbb{F}_2[x]/(x^3 + x^2 + 1)$. Ba trường này, với $g$ tác động như $x$, là ba môđun đơn.

Trên môđun tầm thường, $\varphi(g) = 1$. Trên môđun thứ hai, mở rộng lên $F = \mathbb{F}_2[x]/(x^3 + x + 1)$, các trị riêng của $g$ là các nghiệm $\bar x, \bar x^2, \bar x^4$ của $x^3 + x + 1$. Vậy $\varphi(g) = \zeta + \zeta^2 + \zeta^4 = (-1 + i\sqrt 7)/2$. Đa thức thứ ba là đa thức đảo ngược của đa thức thứ hai, nên các nghiệm của nó là các nghịch đảo $\bar x^6, \bar x^5, \bar x^3$. Vậy $\varphi(g) = \zeta^3 + \zeta^5 + \zeta^6 = (-1 - i\sqrt 7)/2$.

Để kiểm tra các giá trị, đặt $\eta = \zeta + \zeta^2 + \zeta^4$ và $\eta' = \zeta^3 + \zeta^5 + \zeta^6$. Khi đó $\eta + \eta' = -1$, và $\eta\eta' = 3 + (\zeta + \dots + \zeta^6) = 2$. Vậy $\eta$ và $\eta'$ là các nghiệm của $x^2 + x + 2$, và $\operatorname{Im}\eta = \sin\frac{2\pi}{7} + \sin\frac{4\pi}{7} - \sin\frac{6\pi}{7} > 0$.
:::

::: solution exr:modr-cyclic-snf
Cho $V$ là một $k[G]$-môđun hữu hạn chiều. Cho $x$ tác động trên $V$ như $g$. Điều này biến $V$ thành một $k[x]$-môđun hữu hạn sinh, và các $k[x]$-môđun con của nó là các $k[G]$-môđun con của nó. Theo A4, @thm:snf-elementary, $V \cong \bigoplus_i k[x]/(q_i^{e_i})$ với các $q_i$ monic bất khả quy, và danh sách các $q_i^{e_i}$ là duy nhất nếu không kể thứ tự. Theo phần 1 của @prop:modr-cyclic-p, $(x - 1)^p$ triệt tiêu $V$, nên nó triệt tiêu mỗi hạng tử, và $q_i^{e_i}$ chia hết $(x - 1)^p$. Vậy $q_i = x - 1$ và $e_i \le p$, và hạng tử đó là $J_{e_i}$. Hai $k[G]$-môđun đẳng cấu đúng khi chúng đẳng cấu như các $k[x]$-môđun. Vậy số các hạng tử $J_j$ là duy nhất.
:::

::: solution exr:modr-p-group-count
Các quỹ đạo của $G$ trên $V$ có cỡ chia hết $|G|$, nên mỗi cỡ bằng $1$ hoặc là một bội của $p$. Các vectơ bất động là các quỹ đạo cỡ $1$. Vậy số vectơ bất động đồng dư với $|V| = p^d$ modulo $p$, tức bằng $0$ vì $d \ge 1$. Vì $0$ bất động, có ít nhất $p - 1 \ge 1$ vectơ bất động khác không.

Bây giờ cho $k$ có đặc số $p$, và cho $S$ là một $k[G]$-môđun đơn. Lấy $s \ne 0$ trong $S$, và cho $V$ là không gian sinh trên $\mathbb{F}_p$ bởi tập hữu hạn $Gs$. Đó là một $\mathbb{F}_p$-không gian hữu hạn, khác $0$, và $G$ biến nó vào chính nó. Vậy nó có một vectơ bất động $v \ne 0$. Không gian $S^G$ các vectơ bất động của $S$ là một môđun con, và $v \in S^G$. Vậy $S^G = S$, và $G$ tác động trên $S$ như ánh xạ đồng nhất. Khi đó mỗi đường thẳng của $S$ là một môđun con, nên $\dim S = 1$, và $S$ là môđun tầm thường.
:::

::: solution exr:modr-s3-reduction
Mỗi $v \in \mathbb{Z}^3$ bằng $(v - (\sum_i v_i)e_3) + (\sum_i v_i)e_3$, nên $\mathbb{Z}^3 = L \oplus \mathbb{Z}e_3$. Do đó $L/pL$ ánh xạ đơn ánh vào $\mathbb{F}_p^3$, lên mặt phẳng $V_0$ các vectơ có tổng $0$. Đặc trưng của nó là $\chi_2$.

Với $p = 3$, $u = (1, 1, 1)$ nằm trong $V_0$, và $0 \subset ku \subset V_0$ là một dãy hợp thành, vì cả hai thương đều có số chiều $1$. Nhóm tác động trên $ku$ như ánh xạ đồng nhất. Trên $V_0/ku$, vectơ $(1, -1, 0)$ là một cơ sở. Phép chuyển vị $(1\,2)$ biến nó thành vectơ đối của nó. Một $3$-chu trình biến nó thành $(0, 1, -1)$ hoặc $(-1, 0, 1)$, các vectơ này sai khác với nó bởi $-u$ hoặc $u$, vì $3 = 0$. Vậy $V_0/ku$ là môđun dấu. Các thương $1$ và $\operatorname{sgn}$ cho hàng $(1, 1)$ của $\chi_2$ trong $D_{S_3, 3}$.

Với $p = 2$, $L/2L \cong V_0$ là môđun đơn theo @sec:modr-opening. Điều này cho hàng $(0, 1)$ của $\chi_2$ trong $D_{S_3, 2}$.
:::

::: solution exr:modr-coprime-brauer
Vì $p \nmid |G|$, mọi phần tử đều $p$-chính quy. Theo @cor:modr-coprime, mỗi môđun đơn $S_j$ bằng $\bar\chi$ với đúng một $\chi \in \operatorname{Irr}(G)$. Theo @prop:modr-reduction-character, $\varphi_j = \chi$ trên toàn bộ $G$. Vậy $\varphi_j$ là một đặc trưng bất khả quy, và $\varphi_1, \dots, \varphi_l$ là các đặc trưng bất khả quy phân biệt.

Cho $V$ là một $k[G]$-môđun. Theo @thm:msk-maschke, $V \cong S_1^{m_1} \oplus \dots \oplus S_l^{m_l}$, nên $\varphi_V = \sum_j m_j\varphi_j$. Theo các hệ thức trực giao của Chương 3, $m_j = \langle \varphi_V, \varphi_j \rangle$. Vậy $\varphi_V$ xác định các số $m_j$, và do đó xác định $V$ nếu không kể đẳng cấu.
:::

::: solution exr:modr-cyclic-cartan
Viết $G = P \times H$ với $P \cong C_p$ và $H \cong C_m$. Theo phần 3 của @prop:modr-p-group, $P$ tác động như ánh xạ đồng nhất trên mỗi môđun đơn, nên các môđun đơn là các môđun đơn của $H$. Vì $p \nmid m$, đa thức $x^m - 1$ có $m$ nghiệm phân biệt trong $k$, và $k[H] \cong k[x]/(x^m - 1) \cong k^m$. Vậy có $l = m$ môđun đơn $S_\lambda$, tất cả đều có số chiều $1$, với $P$ tác động như $1$ và một phần tử sinh $h$ của $H$ tác động như một căn bậc $m$ của đơn vị $\lambda$. Điều này khớp với @thm:modr-number-simples: các phần tử $p$-chính quy là các phần tử của $H$.

Các đặc trưng bất khả quy là $pm$ tích $\alpha \times \psi$ với $\alpha \in \operatorname{Irr}(P)$ và $\psi \in \operatorname{Irr}(H)$, tất cả đều có bậc $1$. Rút gọn của $\alpha \times \psi$ là $S_\lambda$ với $\lambda = \theta(\psi(h))$, vì $\theta(\alpha(a))$ là một căn bậc $p$ của đơn vị trong đặc số $p$, nên nó bằng $1$. Vậy $D$ có $pm$ hàng, mỗi hàng có một phần tử $1$, và cột của mỗi $S_\lambda$ có $p$ phần tử $1$. Khi đó $C = D^{\mathsf T}D = pI_m$.

Tính trực tiếp, cho $e_\lambda \in k[H]$ là lũy đẳng tác động như $1$ trên $S_\lambda$ và như $0$ trên các môđun đơn khác. Khi đó $P_\lambda = k[G]e_\lambda \cong k[P] \otimes S_\lambda$ có số chiều $p$, và cả $p$ nhân tử hợp thành của nó đều là $S_\lambda$, đúng như @thm:modr-cdc dự đoán.
:::

::: solution exr:modr-klein
Đặt $X = a - 1$ và $Y = b - 1$. Khi đó $X(u, w) = (0, u)$ và $Y(u, w) = (0, Nu)$. Vậy $X^2 = Y^2 = XY = YX = 0$. Trong đặc số $2$, điều này cho $a^2 = 1 + 2X + X^2 = 1$, $b^2 = 1$ và $ab = 1 + X + Y = ba$. Vậy $V$ là một $k[G]$-môđun.

Cho $\phi(u, w) = (Au + Bw, S u + Tw)$ là một ánh xạ tuyến tính. Nó giao hoán với $a$ và $b$ đúng khi nó giao hoán với $X$ và $Y$. Ta có $X\phi(u, w) = (0, Au + Bw)$ và $\phi X(u, w) = (Bu, Tu)$. Hai vế này bằng nhau với mọi $u, w$ đúng khi $B = 0$ và $A = T$. Khi đó $Y\phi(u, w) = (0, NTu)$ và $\phi Y(u, w) = (0, TNu)$, nên $TN = NT$.

Cho $v = e_n$, sao cho $v, Nv, \dots, N^{n-1}v$ là một cơ sở. Viết $Tv = q(N)v$ với một đa thức $q$. Khi đó $TN^iv = N^iTv = q(N)N^iv$ với mỗi $i$, nên $T = q(N)$. Vậy mỗi tự đồng cấu có dạng $(u, w) \mapsto (Tu, Tw + Su)$ với $T$ là một đa thức theo $N$, và mỗi $S$ đều xuất hiện.

Cho $E$ là một tự đồng cấu như vậy với $E^2 = E$. Khi đó $E^2(u, w) = (T^2u, T^2w + (ST + TS)u)$, nên $T^2 = T$. Viết $T = c_0 + c_1N + \dots$ với $c_i \in k$. Khi đó $c_0^2 = c_0$. Nếu $c_0 = 0$, thì $T$ lũy linh, và $T = T^{2^r} = 0$ với $r$ đủ lớn. Nếu $c_0 = 1$, thì $T$ khả nghịch, và $T^2 = T$ cho $T = 1$. Nếu $T = 0$, thì $E^2 = 0$, nên $E = 0$. Nếu $T = 1$, thì $E^2(u, w) = (u, w + 2Su) = (u, w)$, nên $E = 1$. Một phân tích $V = V_1 \oplus V_2$ với $V_1, V_2 \ne 0$ sẽ cho một phép chiếu $E \ne 0, 1$. Vậy $V$ không phân tích được, với số chiều $2n$.
:::

::: solution exr:modr-abelian-count
Cho $P$ là tập các phần tử có cấp là lũy thừa của $p$ và $H$ là tập các phần tử $p$-chính quy. Vì $G$ abel, cả hai đều là nhóm con, và $g \mapsto (g_p, g_{p'})$ cho $G = P \times H$, với $p \nmid |H|$.

Theo phần 3 của @prop:modr-p-group, $P$ tác động như ánh xạ đồng nhất trên mỗi $k[G]$-môđun đơn. Vậy các $k[G]$-môđun đơn là các $k[H]$-môđun đơn, được biến thành $k[G]$-môđun qua $G \to G/P \cong H$. Theo @thm:msk-maschke, $k[H]$ nửa đơn. Nó giao hoán, và $k$ đóng đại số, nên theo @cor:artw-closed, nó là một tích các bản sao của $k$, mỗi bản sao ứng với một môđun đơn. Vậy có $\dim k[H] = |H|$ môđun đơn.

Trong một nhóm abel, mỗi lớp chỉ gồm một phần tử. Vậy số lớp $p$-chính quy là $|H|$, và hai số này bằng nhau.
:::

::: solution exr:modr-defect-column
Cho $\psi \in \operatorname{Irr}(G)$ với $\psi \ne \chi$. Theo @thm:modr-defect-zero, $\psi$ không nằm trong khối của $\chi$. Các nhân tử của $\bar\psi$ nằm trong khối của $\psi$, còn $S$ nằm trong khối của $\chi$. Vậy $d_{\psi S} = 0$. Vì $\bar\chi = S$, ta có $d_{\chi S} = 1$. Vậy cột của $S$ bằng $1$ ở hàng của $\chi$ và bằng $0$ ở những chỗ khác.

Trong chứng minh của @thm:modr-defect-zero, $k[G]\bar e \cong M_n(k)$. Như một môđun trái, đây là $S^n$, và $S \cong k[G]\varepsilon$ với lũy đẳng $\varepsilon$ có ảnh là $E_{11}$. Vậy $S$ là một môđun không phân tích được chính với đỉnh $S$, và $P_S = S$ theo tính duy nhất trong @prop:jrad-pim-simple. Khi đó $c_{SS} = 1$ và $c_{TS} = 0$ với $T \ne S$. Cột của $S$ trong $D$ có tích vô hướng $1$ với chính nó và $0$ với mỗi cột khác, nên $D^{\mathsf T}D$ cho cùng các phần tử đó.

Với $S_3$ tại $p = 2$, $|G|_2 = 2$ chia hết $\chi_2(1) = 2$. Các phần tử cấp chẵn là các phép chuyển vị, và $\chi_2((1\,2)) = 0$.
:::

::: solution exr:modr-a4-cartan
Ở đây $n = 12$, $\zeta = e^{2\pi i/12}$ và $P = \Phi_{12} = x^4 - x^2 + 1 \equiv (x^2 + x + 1)^2$ modulo $2$. Vậy $F = \mathbb{F}_4$. Đặt $r = (1\,2\,3)$. Theo @sec:modr-count, các môđun đơn là $S_0, S_1, S_2$, có số chiều $1$, với $V_4$ tác động như $1$ và $r$ tác động như $\omega^j$ trên $S_j$. Chọn $\omega$ sao cho $\iota(\omega) = \varepsilon = e^{2\pi i/3}$. Trên các lớp $2$-chính quy của $1$, $r$ và $r^2$, các đặc trưng Brauer là $\varphi_j = (1, \varepsilon^j, \varepsilon^{2j})$.

Các đặc trưng bất khả quy là $\lambda_0, \lambda_1, \lambda_2$ bậc $1$, qua $A_4/V_4 \cong C_3$, và $\psi$ bậc $3$. Trên các lớp này, $\lambda_j = \varphi_j$, và $\psi = (3, 0, 0) = \varphi_0 + \varphi_1 + \varphi_2$, vì $1 + \varepsilon + \varepsilon^2 = 0$. Vậy
$$ D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 1 & 1 \end{pmatrix}, \qquad C = D^{\mathsf T}D = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}, $$
với $\det C = 4$. Mỗi $P_j$ có số chiều $2 + 1 + 1 = 4$, và $3 \cdot 4 = 12$.

Để tìm chúng, đặt $e_j = 1 + \omega^{-j}r + \omega^{-2j}r^2$. Vì $3 = 1$ trong $k$, ta có $e_j^2 = 3e_j = e_j$, $e_0 + e_1 + e_2 = 1$, và $e_je_{j'} = 0$ với $j \ne j'$. Vậy $k[G] = k[G]e_0 \oplus k[G]e_1 \oplus k[G]e_2$. Vì $re_j = \omega^je_j$, iđêan $k[G]e_j$ có cơ sở gồm các $ve_j$ với $v \in V_4$, nên nó có số chiều $4$. Một ánh xạ $\phi: k[G]e_j \to S_i$ được xác định bởi $\phi(e_j) = e_j\phi(e_j)$, phần tử này nằm trong $e_jS_i$. Phần tử $e_j$ tác động trên $S_i$ như $1 + \omega^{i-j} + \omega^{2(i-j)}$, bằng $1$ khi $i = j$ và bằng $0$ trong các trường hợp khác. Vậy $S_j$ là thương đơn duy nhất của $k[G]e_j$. Theo A6, @thm:flen-krull-schmidt, $k[G]e_j$ là tổng của một số $P_i$, và do đó tất cả chúng đều là $P_j$. So sánh số chiều, $k[G]e_j \cong P_j$. Các nhân tử của nó là $S_j$ hai lần và hai môđun kia mỗi môđun một lần.
:::

::: solution exr:modr-cauchy-binet
Cho $D$ là một ma trận $r \times l$ với $r \ge l$. Công thức Cauchy-Binet cho $\det D^{\mathsf T}D = \sum_K (\det D_K)^2$, lấy trên các tập $K$ gồm $l$ hàng, trong đó $D_K$ là ma trận vuông gồm các hàng này.

Với $S_4$ tại $p = 2$, các hàng là $r_1 = r_2 = (1, 0)$, $r_3 = (0, 1)$ và $r_4 = r_5 = (1, 1)$. Các định thức con của các cặp $\{1, 2\}$ và $\{4, 5\}$ bằng $0$. Các cặp $\{i, 3\}$ và $\{i, j\}$ với $i \in \{1, 2\}$ và $j \in \{4, 5\}$ cho $1$, tổng cộng sáu cặp. Các cặp $\{3, 4\}$ và $\{3, 5\}$ cho $-1$. Vậy $\det C = 6 + 2 = 8$.

Với $S_3$ tại $p = 3$, các hàng là $(1, 0)$, $(0, 1)$, $(1, 1)$. Ba định thức con là $1$, $1$ và $-1$, nên $\det C = 3$.
:::

::: solution exr:modr-reciprocity
1. Môđun $P_j$ là một hạng tử trực tiếp của $k[G]$, và $\operatorname{Hom}_{k[G]}(k[G], M) \cong M$ khớp theo $M$. Vậy $M \mapsto \operatorname{Hom}_{k[G]}(P_j, M)$ khớp, và số chiều của nó cộng tính dọc theo một dãy hợp thành của $M$. Một ánh xạ $P_j \to S_i$ triệt tiêu $JP_j$, vì $J$ tác động như $0$ trên $S_i$. Vậy $\operatorname{Hom}(P_j, S_i) \cong \operatorname{Hom}(S_j, S_i)$, có số chiều $1$ khi $i = j$ và $0$ trong các trường hợp khác, theo bổ đề Schur trên trường đóng đại số $k$. Cộng lại ta được điều cần chứng minh.
2. Cho $\bar\chi$ là một rút gọn của $\chi$. Theo bước 1, $\dim_k \operatorname{Hom}_{k[G]}(P_j, \bar\chi) = d_{\chi j}$. Vậy $\langle \Phi_j, \chi \rangle = d_{\chi j}$. Các đặc trưng bất khả quy là một cơ sở trực chuẩn của các hàm lớp (@thm:chor-basis), nên $\Phi_j = \sum_\chi \langle \Phi_j, \chi \rangle\chi = \sum_\chi d_{\chi j}\chi$.
3. Phép nâng của $P_j$ là một biểu diễn trên $R$ có rút gọn là $P_j$. Theo @prop:modr-reduction-character, $\varphi_{P_j} = \Phi_j$ trên các phần tử $p$-chính quy. Các nhân tử của $P_j$ cho $\varphi_{P_j} = \sum_i c_{ij}\varphi_i$. Theo bước 2 và định nghĩa của $D$, trên các phần tử $p$-chính quy
$$ \Phi_j = \sum_\chi d_{\chi j}\chi = \sum_\chi d_{\chi j}\sum_i d_{\chi i}\varphi_i = \sum_i (D^{\mathsf T}D)_{ij}\varphi_i . $$
Các $\varphi_i$ độc lập tuyến tính theo @thm:modr-brauer-basis, nên $c_{ij} = (D^{\mathsf T}D)_{ij}$.
:::

::: solution exr:modr-brauer-nesbitt
1. Cho $g$ tác động trên $S$ bởi $\rho(g)$. Vì $g_{p'}$ là $p$-chính quy, $\rho(g_{p'})$ chéo hóa được, như trong @sec:modr-brauer. Vì $g_p$ giao hoán với $g_{p'}$, $\rho(g_p)$ biến mỗi không gian riêng $S_\lambda$ của $\rho(g_{p'})$ vào chính nó. Nếu $g_p$ có cấp $p^b$, thì $(\rho(g_p) - 1)^{p^b} = \rho(g_p)^{p^b} - 1 = 0$. Vậy mọi trị riêng của $\rho(g_p)$ trên $S_\lambda$ đều bằng $1$, và vết của nó ở đó là $\dim S_\lambda$. Trên $S_\lambda$, $\rho(g) = \lambda\rho(g_p)$, nên $\operatorname{tr}_S(g) = \sum_\lambda \lambda\dim S_\lambda = \operatorname{tr}_S(g_{p'})$.
2. Với phần tử $p$-chính quy $g$, $\varphi_j(g) = \sum_i \iota(\lambda_i)$, nên $\theta(\varphi_j(g)) = \sum_i \lambda_i = \operatorname{tr}_{S_j}(g)$. Áp dụng $\theta$ cho $\sum_j c_j\varphi_j(g) = 0$. Điều này cho $\sum_j \theta(c_j)\operatorname{tr}_{S_j}(g) = 0$ với mọi phần tử $p$-chính quy $g$, và do đó với mọi $g$ theo bước 1. Theo tính tuyến tính, $\sum_j \theta(c_j)\operatorname{tr}_{S_j}(a) = 0$ với mọi $a \in k[G]$. Theo @cor:artw-closed, $k[G]/J \cong \prod_i \operatorname{End}_k(S_i)$. Vậy có một $a$ tác động trên $S_j$ như một ma trận hạng $1$ và vết $1$, và như $0$ trên các $S_i$ khác. Điều này cho $\theta(c_j) = 0$.
3. Các giá trị của các $\varphi_j$ nằm trong $\mathbb{Z}[\zeta]$. Giả sử chúng phụ thuộc tuyến tính trên $\mathbb{C}$. Hạng của ma trận các giá trị của chúng trên $\mathbb{Q}(\zeta)$ cũng bằng hạng trên $\mathbb{C}$, vì phép khử Gauss không ra khỏi $\mathbb{Q}(\zeta)$. Vậy có một hệ thức với các hệ số trong $\mathbb{Q}(\zeta)$, không phải tất cả bằng $0$. Khử mẫu số cho một hệ thức với $c_j \in \mathbb{Z}[\zeta] \subseteq R$. Viết mỗi $c_j$ khác không dưới dạng $u_j\pi^{e_j}$, cho $e$ là số nhỏ nhất trong các $e_j$, và chia hệ thức cho $\pi^e$. Các hệ số mới nằm trong $R$, và một trong số chúng là một phần tử khả nghịch $u_j$, với $\theta(u_j) \ne 0$. Điều này mâu thuẫn với bước 2. Vậy các $\varphi_j$ độc lập tuyến tính. Nếu $V$ có $S_j$ là nhân tử $m_j$ lần, thì $\varphi_V = \sum_j m_j\varphi_j$, và tính độc lập cho phép khôi phục các $m_j$ từ $\varphi_V$.
:::

::: solution exr:modr-specht
Các phép kiểm thử `TestS4` và `TestS5` trong `examples/A8/modular/modular_test.go` làm việc này bằng `Specht` và `Decompose`. Với $S_4$, chúng cho các ma trận của @prop:modr-small và @sec:modr-cartan, với $\det C = 8$ tại $p = 2$ và $3$ tại $p = 3$.

Với $S_5$, lấy các môđun Specht của các phân hoạch $5$, $1^5$, $4\,1$, $2\,1^3$, $3\,2$, $2^2\,1$ và $3\,1^2$, có các bậc $1, 1, 4, 4, 5, 5, 6$. Tại $p = 2$ có $3$ môđun đơn, có số chiều $1, 4, 4$, và
$$ D_{S_5, 2} = \begin{pmatrix} 1 & 1 & 0 & 0 & 1 & 1 & 2 \\ 0 & 0 & 1 & 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 1 & 1 \end{pmatrix}^{\mathsf T}, \qquad C = \begin{pmatrix} 8 & 0 & 4 \\ 0 & 2 & 0 \\ 4 & 0 & 3 \end{pmatrix}, $$
với $\det C = 2(24 - 16) = 16$. Hai môđun bậc $5$ có các nhân tử $1$ và môđun thứ hai có số chiều $4$, và môđun bậc $6$ có các nhân tử $1, 1$ và môđun đó.

Tại $p = 3$ có $5$ môđun đơn, có số chiều $1, 1, 4, 4, 6$. Các môđun Specht bậc $1$, $4$ và $6$ vẫn đơn. Môđun của $3\,2$ có các nhân tử $\operatorname{sgn}$ và rút gọn của $4\,1$, và môđun của $2^2\,1$ có các nhân tử $1$ và rút gọn của $2\,1^3$. Vậy
$$ C_{S_5, 3} = \begin{pmatrix} 2 & 0 & 0 & 1 & 0 \\ 0 & 2 & 1 & 0 & 0 \\ 0 & 1 & 2 & 0 & 0 \\ 1 & 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \qquad \det C = 3 \cdot 3 \cdot 1 = 9 . $$
Đặc trưng bậc $6$ có khuyết không, đúng như @thm:modr-defect-zero dự đoán, vì $3 \mid 6$.
:::

::: solution exr:modr-frobenius-lean
```lean
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Data.ZMod.Basic

example {R : Type*} [CommRing R] (p : ℕ) [Fact p.Prime] [CharP R p] (x y : R) :
    (x + y) ^ p = x ^ p + y ^ p :=
  add_pow_char ..

example (p : ℕ) [Fact p.Prime] (x y : ZMod p) : (x + y) ^ p = x ^ p + y ^ p :=
  add_pow_char ..

example (p : ℕ) : (p : ZMod p) = 0 :=
  ZMod.natCast_self p
```
Hai chứng minh đầu dùng `add_pow_char`, bổ đề này cần `CharP R p` và một số nguyên tố $p$. Với `ZMod p`, Lean tự tìm được `CharP (ZMod p) p`. Chứng minh thứ ba là `ZMod.natCast_self`, đúng với mọi $p$, nguyên tố hay không.
:::
