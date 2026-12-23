---
title: "Lời giải"
source: content/G12-lie-groups/03-closed-subgroups/solutions.md
source_hash: "1c775054"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gsub-opening
1. Điểm $(t, 3t/5)$ nằm trong $\mathbb{Z}^2$ lần đầu tiên với $t = 5$. Vậy đường thẳng đi $5$ vòng theo hướng thứ nhất và $3$ vòng theo hướng thứ hai.
2. $n = 12$, với độ cao $-0.0294$.
3. Nó không đóng. Bao đóng của nó là đường tròn gồm mọi $(t, 0)$.
:::

::: answer chk:gsub-closed
1. Ở bước cuối cùng. Các phần tử $\exp(m_kX_k)$ nằm trong $H$, và giới hạn $\exp(tX)$ của chúng nằm trong $H$ vì $H$ đóng.
2. $\operatorname{Ad}(s)X = sXs^{-1} = X$ nói rằng $X$ giao hoán với $\operatorname{diag}(1, 1, 2)$. Vậy $X$ có một khối $2 \times 2$ và một khối $1 \times 1$, và số chiều là $5$.
3. Theo @eq:gsub-slice, $H \cap W = \{e\}$, nên theo phép tịnh tiến, mỗi điểm của $H$ có một lân cận không chứa điểm nào khác của $H$. Với một tập compact $C$, tập $C \cap H$ compact, vì $H$ đóng. Mỗi điểm của nó là mở trong nó, nên nó hữu hạn.
:::

::: answer chk:gsub-lie-subgroups
1. Chẳng hạn $\{ (t, \sqrt 2 \, t) : |t| < 1/2 \}$. Nó chứa $(0, 0)$, và mỗi tập mở của $T^2$ quanh $(0, 0)$ chứa các lần trở lại của đường thẳng với $|t| \ge 1$.
2. Có. Nó đếm được, nên xem như một không gian rời rạc, nó là một đa tạp có số chiều $0$ với một cơ sở đếm được. Phép bao hàm là một phép dìm, và đại số Lie là $0$.
3. $F(K)$ là một nhóm con Lie, và $K$ có một cơ sở đếm được vì hữu hạn bản đồ phủ nó. $F(K)$ compact, nên nó đóng. Theo @prop:gsub-embedded-closed, nó là nhúng.
:::

::: answer chk:gsub-quotients
1. Một lớp kề gồm mọi ma trận có cùng một định thức. Số chiều là $1$, và nhóm là $\mathbb{R}^\times$, theo $\det$ và phần 2 của @cor:gsub-quotient-group.
2. $\mathfrak{h} = \mathfrak{g}$, nên $G/H$ có số chiều $0$. Nó là một tập điểm rời rạc.
3. Đồng cấu $z \mapsto |z|$ từ $\mathbb{C}^*$ lên $\mathbb{R}_{>0}$.
:::

::: answer chk:gsub-orbits
1. Nhóm con ổn định của $e_1$ gồm các ma trận có cột thứ nhất là $e_1$. Số chiều của nó là $2$, và quỹ đạo $\mathbb{R}^2 \setminus \{0\}$ có số chiều $4 - 2 = 2$. Nhóm con ổn định của đường thẳng gồm các ma trận tam giác trên. Số chiều của nó là $3$, và quỹ đạo, tức là đường thẳng xạ ảnh, có số chiều $1$.
2. Nó là $O(n)$, với hai thành phần.
3. $16 - 4 - 1 - 1 = 10$.
:::

::: answer chk:gsub-bundles
1. Phần $\pi_1(SU(2)) \to \pi_1(SO(3)) \to \pi_0(H) \to \pi_0(SU(2))$ là $1 \to \pi_1(SO(3)) \to \{\pm I\} \to 1$. Vậy $\pi_1(SO(3))$ có hai phần tử.
2. Phần $\pi_1(G/H) \to \pi_0(H) \to \pi_0(G)$ có các nhóm tầm thường ở cả hai đầu. Vậy $\pi_0(H)$ tầm thường.
3. Ánh xạ $(m, h) \mapsto s(m)h$ trơn. Nghịch đảo $g \mapsto \big( \pi(g), s(\pi(g))^{-1}g \big)$ của nó cũng trơn.
:::

::: answer chk:gsub-pi1
1. Mặt cầu là $S^2$, và @lem:gsub-sphere-maps cần $m \ge 3$. Vậy $\pi_1(SO(2)) \to \pi_1(SO(3))$ là toàn ánh nhưng không phải là đơn ánh.
2. $\mathbb{Z} \times \mathbb{Z}/2$, theo @prop:fgrp-product.
3. $V_2(\mathbb{C}^3) = SU(3)/SU(1) = SU(3)$.
:::

::: answer chk:gsub-polar
1. $A^*A = 4I$, nên $P = 2I$ và $k = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Ở dạng $ke^X$, ta có $X = (\ln 2)I$.
2. Các điều kiện là phần thực và phần ảo của $\det A - 1$, và $\det A^* = \overline{\det A}$. Vậy @thm:gsub-polar áp dụng được với $K = SU(n)$, và nhóm này đơn liên theo @thm:gsub-pi1-classical.
3. $K = U(1) \times U(1)$, các ma trận unita đường chéo. Vậy $\pi_1(U(1, 1)) \cong \mathbb{Z}^2$.
:::

::: answer chk:gsub-computing
1. $X_iv = e_i \times v$. Các vectơ này sinh ra mặt phẳng $v^\perp$, nên số chiều là $2$.
2. $(A^*)^{-1} = A$, nên $X_1 = A$, và chương trình dừng sau một bước.
3. $X_1 = \frac12(a + 1/a)I$, với sai số $\frac12(a + 1/a) - 1 = (a - 1)^2/(2a)$. Ở đây $\tau = |a - 1|/(a + 1)$, và $2\tau^2/(1 - \tau^2) = 2(a - 1)^2/(4a)$, cùng một số.
:::

## Bài tập

::: solution exr:gsub-slopes
Điểm $(t, t/2)$ nằm trong $\mathbb{Z}^2$ đúng khi $t$ là một bội của $2$. Vậy đường thẳng có hệ số góc $1/2$ là một đường tròn có độ dài $\sqrt{4 + 1} = \sqrt 5$, và nó là bao đóng của chính nó. Số $\pi$ không hữu tỉ, nên các độ cao $n\pi$ modulo $1$ đều khác nhau. Lập luận của @ex:gsub-closures chỉ dùng điều này, nên bao đóng của đường thẳng có hệ số góc $\pi$ là $T^2$.
:::

::: solution exr:gsub-stiefel-dimensions
$\dim O(4) - \dim O(2) = 6 - 1 = 5$ và $\dim U(3) - \dim U(1) = 9 - 1 = 8$. Bằng cách đếm: một ma trận thực $4 \times 2$ có $8$ phần tử, và $A^{\mathsf{T}}A = I$ cho $3$ phương trình với ma trận đối xứng $A^{\mathsf{T}}A$. Một ma trận phức $3 \times 2$ có $12$ phần tử thực. Ma trận Hermite $A^*A$ cho $1 + 1 + 2 = 4$ phương trình thực.
:::

::: solution exr:gsub-su3-so3
$SO(3)$ đóng trong $SU(3)$, nên $SU(3)/SO(3)$ là một đa tạp có số chiều $8 - 3 = 5$. Nó là ảnh của một không gian compact, nên nó compact. Không gian tiếp xúc là $\mathfrak{su}(3)/\mathfrak{so}(3)$. Một ma trận $X = A + iB$ với $A, B$ thực nằm trong $\mathfrak{su}(3)$ đúng khi $A$ phản đối xứng, và $B$ đối xứng có vết $0$. Vậy không gian tiếp xúc đẳng cấu với không gian các ma trận đối xứng thực $B$ có vết $0$.
:::

::: solution exr:gsub-stabilizers-so3
Nếu $Ae_3 = e_3$ thì $A$ ánh xạ mặt phẳng $e_3^\perp$ vào chính nó, và $A = \operatorname{diag}(B, 1)$ với $B \in SO(2)$. Thương $SO(3)/SO(2)$ là quỹ đạo $S^2$. Nếu $A$ ánh xạ đường thẳng vào chính nó thì $A = \operatorname{diag}(B, \varepsilon)$ với $\varepsilon = \pm 1$, $B \in O(2)$ và $\det B = \varepsilon$. Vậy nhóm con ổn định đẳng cấu với $O(2)$. Thương là tập các đường thẳng qua $0$, tức là mặt phẳng xạ ảnh $\mathbb{R}P^2$.
:::

::: solution exr:gsub-hausdorff
Nếu $H$ đóng, dùng @thm:gsub-quotient. Nếu $G/H$ là một không gian Hausdorff thì điểm $eH$ của nó là một tập đóng. Ánh xạ $\pi$ liên tục, nên $H = \pi^{-1}(eH)$ đóng.
:::

::: solution exr:gsub-connected-quotient
Cho $H$ và $G/H$ liên thông. Trong dãy $\pi_0(H) \to \pi_0(G) \to \pi_0(G/H)$ của @thm:gsub-exact-sequence, tập đầu và tập cuối có một phần tử. Vậy mỗi phần tử của $\pi_0(G)$ đi đến điểm gốc, và nó đến từ $\pi_0(H)$. Do đó $\pi_0(G)$ có một phần tử. Điều ngược lại sai với $H$: $\mathbb{Z} \subset \mathbb{R}$ không liên thông. Với $G/H$ nó đúng, vì $G/H$ là ảnh liên tục của $G$.
:::

::: solution exr:gsub-complex-structures
Cho $J$ trực giao với $J^2 = -I$. Khi đó $J^{\mathsf{T}} = J^{-1} = -J$. Vậy $u = Je_1$ là một vectơ đơn vị với $u \cdot e_1 = 0$, một điểm của mặt cầu $S^2$ trong $e_1^\perp = \mathbb{R}^3$. $J$ ánh xạ mặt phẳng $E$ của $e_1$ và $u$ vào chính nó, và do đó ánh xạ $E^\perp$ vào chính nó. Trên $E^\perp$, nó là phép quay góc $90^\circ$ theo một trong hai chiều. Cơ sở $e_1, u, w, Jw$ với $w \in E^\perp$ có hướng của $\mathbb{R}^4$ với đúng một chiều. Vậy với mỗi $u \in S^2$ có đúng một $J$ với hướng đúng.

Cho $\mathcal{J}$ là tập các $J$ này. Nhóm $SO(3)$ các phép quay của $\mathbb{R}^4$ cố định $e_1$ tác động lên $\mathcal{J}$ bởi $AJA^{-1}$, và $J \mapsto Je_1$ thỏa mãn $AJA^{-1}e_1 = A(Je_1)$. Vì $SO(3)$ tác động bắc cầu lên $S^2$ và ánh xạ là song ánh, nó tác động bắc cầu lên $\mathcal{J}$. Các nhóm con ổn định của $J$ và của $Je_1$ bằng nhau. Vậy theo @prop:gsub-orbit, $\mathcal{J}$ là một đa tạp con nhúng của không gian các ma trận, vì là một quỹ đạo compact, và $\mathcal{J} \cong SO(3)/SO(2) \cong S^2$. Một phép phản xạ của $\mathbb{R}^4$ đưa $\mathcal{J}$ đến tập ứng với hướng kia. Không gian mọi $J$ trực giao là hợp của hai mặt cầu rời nhau.
:::

::: solution exr:gsub-opq-compact
Nhóm $K = O(p) \times O(q)$ các ma trận $\operatorname{diag}(B, C)$ là một nhóm con compact. Cho $L \supseteq K$ là một nhóm con compact và $A \in L$. $R = \operatorname{diag}(-I_p, I_q) = -I_{p,q}$ nằm trong $K$. Từ $A^{\mathsf{T}}I_{p,q}A = I_{p,q}$, ta được $A^{-1} = I_{p,q}A^{\mathsf{T}}I_{p,q}$. Vậy $B = RA^{-1}RA = A^{\mathsf{T}}A$ nằm trong $L$. Nó xác định dương. Nếu nó có một trị riêng $\lambda \ne 1$ thì các lũy thừa $B^m \in L$ với $m \in \mathbb{Z}$ sẽ không bị chặn. Vậy $A^{\mathsf{T}}A = I$. Khi đó $A$ giao hoán với $I_{p,q}$, và $A \in K$ như trong chứng minh của @cor:gsub-components.
:::

::: solution exr:gsub-gl-pi1
Theo @thm:gsub-polar, $GL(n, \mathbb{R}) \cong O(n) \times \mathfrak{p}$, ở đó $\mathfrak{p}$ là không gian các ma trận đối xứng. Thành phần đơn vị là $SO(n) \times \mathfrak{p}$. Theo @thm:gsub-pi1-classical, nhóm cơ bản của nó tầm thường với $n = 1$, là $\mathbb{Z}$ với $n = 2$, và là $\mathbb{Z}/2$ với $n \ge 3$.
:::

::: solution exr:gsub-frames
$T^1S^2$ là đa tạp Stiefel $V_2(\mathbb{R}^3)$, tập các cặp $(p, v)$ gồm các vectơ trực chuẩn. Nhóm $SO(3)$ tác động bắc cầu. Nếu $A$ cố định $p$ và $v$ thì nó cố định $p \times v$, và $A = I$. Vậy $A \mapsto (Ae_1, Ae_2)$ là một vi phôi $SO(3) \to T^1S^2$ theo @prop:gsub-orbit.

Ánh xạ $(p, v) \mapsto p$ là $A \mapsto Ae_1$, một phân thớ chính với nhóm $SO(2)$. Cho $s$ là một nghịch đảo phải liên tục. Khi đó $(p, h) \mapsto s(p)h$ là một phép đồng phôi $S^2 \times SO(2) \to SO(3)$, với nghịch đảo $A \mapsto (Ae_1, s(Ae_1)^{-1}A)$. Nhưng $\pi_1(S^2 \times SO(2)) \cong \mathbb{Z}$ và $\pi_1(SO(3)) \cong \mathbb{Z}/2$, mâu thuẫn. Nếu một trường vectơ liên tục $X$ trên $S^2$ không có không điểm nào thì $p \mapsto (p, X(p)/|X(p)|)$ sẽ là một ánh xạ như vậy. Vậy mỗi trường vectơ liên tục trên $S^2$ có một không điểm.
:::

::: solution exr:gsub-so12
Nhóm bảo toàn $c = x_0^2 - x_1^2 - x_2^2$. Theo @thm:gsub-polar, nó được sinh bởi $K = S(O(1) \times O(2))$ và các phép tăng tốc $e^X$. Ma trận $D = \operatorname{diag}(-1, 1, -1)$ nằm trong $SO(1, 2)$. Các phép xoay của $(x_1, x_2)$ và các phép tăng tốc đưa mỗi điểm đến một điểm với $x_2 = 0$ rồi dọc theo một hypebol hoặc một tia của mặt phẳng $x_0, x_1$. Vậy ta tìm được các quỹ đạo này:

| quỹ đạo | điểm | nhóm con ổn định |
| --- | --- | --- |
| $\{0\}$ | $0$ | $SO(1, 2)$ |
| $c > 0$, cả hai tầng | $(\sqrt c, 0, 0)$ | $SO(2)$ |
| $c = 0$, mặt nón bỏ đi $0$ | $(1, 1, 0)$ | $\mathbb{R}$ |
| $c < 0$, một tầng | $(0, 0, \sqrt{-c})$ | $SO(1, 1)$ |

Ma trận $D$ đổi chỗ hai tầng, và đổi chỗ hai nửa nón. Một ma trận cố định $(\sqrt c, 0, 0)$ ánh xạ mặt phẳng $x_0 = 0$ vào chính nó, nên nó là $\operatorname{diag}(1, B)$ với $B \in SO(2)$. Một ma trận cố định $(0, 0, \sqrt{-c})$ là $\operatorname{diag}(B, 1)$ với $B \in SO(1, 1)$. Cho $A$ cố định $v = (1, 1, 0)$. Khi đó $A$ ánh xạ mặt phẳng $v^\perp$, sinh bởi $v$ và $e_2$, vào chính nó, và $Ae_2 = \varepsilon e_2 + sv$ với $\varepsilon = \pm 1$. Cho $w = (1, -1, 0)$. Các tích của $Aw$ với chính nó, với $v$ và với $Ae_2$ là $0$, $2$ và $0$. Với $Aw = \alpha v + \beta w + \gamma e_2$, tích thứ hai cho $\beta = 1$, tích thứ ba cho $\gamma = 2\varepsilon s$, và tích thứ nhất cho $4\alpha = \gamma^2$. Vậy $\alpha = s^2$, và $\det A = \varepsilon$ cho $\varepsilon = 1$. Các ma trận này tạo thành một nhóm đẳng cấu với $\mathbb{R}$, với tham số $s$.

Thành phần đơn vị không đổi chỗ các tầng. Các quỹ đạo của nó là $\{0\}$, từng tầng riêng với $c > 0$, hai nửa nón, và các hyperboloid với $c < 0$. Với các hyperboloid cuối này, nhóm con ổn định là thành phần đơn vị của $SO(1, 1)$, đẳng cấu với $\mathbb{R}$. Các nhóm con ổn định khác trong bảng nằm trong thành phần đơn vị, trừ trường hợp $c = 0$ tại điểm $0$.
:::

::: solution exr:gsub-sp-u
Cho $A \in Sp(2n, \mathbb{R}) \cap O(2n)$. Từ $A^{\mathsf{T}}J_nA = J_n$ và $A^{\mathsf{T}} = A^{-1}$, ta được $J_nA = AJ_n$. Viết một vectơ của $\mathbb{R}^{2n}$ thành $(x, y)$, và đồng nhất nó với $x + iy \in \mathbb{C}^n$. Khi đó $J_n(x, y) = (y, -x)$ là phép nhân với $-i$. Vậy các ma trận trực giao giao hoán với $J_n$ là các ánh xạ tuyến tính phức bảo toàn $|x|^2 + |y|^2$, tức là $U(n)$. Đảo lại, mỗi ánh xạ như vậy thỏa mãn $A^{\mathsf{T}}J_nA = J_n$. Nhóm $Sp(2n, \mathbb{R})$ được cho bởi các phương trình đa thức và ổn định dưới $A \mapsto A^{\mathsf{T}}$. Vậy theo @thm:gsub-polar, $K = U(n)$ là một nhóm con compact tối đại, và $Sp(2n, \mathbb{R}) \cong U(n) \times \mathfrak{p}$. Do đó nó liên thông với nhóm cơ bản $\pi_1(U(n)) \cong \mathbb{Z}$. Cuối cùng, $\dim \mathfrak{p} = n(2n + 1) - n^2 = n^2 + n$.
:::

::: solution exr:gsub-lagrangian
Trên một không gian con Lagrange $L$, dạng $v^*w$ là thực. Vậy một cơ sở trực chuẩn của không gian thực $L$ là một cơ sở trực chuẩn của $\mathbb{C}^n$ trên $\mathbb{C}$, và có một $g \in U(n)$ với $L = g\mathbb{R}^n$. Đảo lại, mỗi $g\mathbb{R}^n$ là Lagrange. Vậy $U(n)$ tác động bắc cầu. Một ma trận unita ánh xạ $\mathbb{R}^n$ vào chính nó là thực, nên nhóm con ổn định của $\mathbb{R}^n$ là $O(n)$, và $\Lambda(n) = U(n)/O(n)$.

$SU(n)$ đơn liên và $SO(n)$ liên thông. Theo dãy khớp $\pi_1(SU(n)) \to \pi_1(SU(n)/SO(n)) \to \pi_0(SO(n))$, không gian $SU(n)/SO(n)$ đơn liên.

Với $h \in O(n)$, ta có $(\det h)^2 = 1$. Vậy $d(gO(n)) = (\det g)^2$ là một ánh xạ trơn được định nghĩa tốt $d \colon \Lambda(n) \to U(1)$. Đường đi $\operatorname{diag}(e^{i\pi t}, 1, \dots, 1)$ với $0 \le t \le 1$ kết thúc trong $O(n)$. Nó cho một vòng trong $\Lambda(n)$ với $d = e^{2\pi it}$. Vậy $d_* \colon \pi_1(\Lambda(n)) \to \mathbb{Z}$ là toàn ánh.

Nó là đơn ánh. Cho $\gamma$ là một vòng tại điểm gốc với $d_*[\gamma] = 0$, và cho $g$ là một phép nâng của $\gamma$ lên $U(n)$ với $g(0) = I$. Khi đó $(\det g(t))^2 = e^{i\varphi(t)}$ với một hàm liên tục $\varphi$ và $\varphi(0) = \varphi(1) = 0$. Vì $\det g(0) = 1$, ta có $\det g(t) = e^{i\varphi(t)/2}$. Đặt $g_s(t) = g(t)\operatorname{diag}(e^{-is\varphi(t)/2}, 1, \dots, 1)$. Các lớp kề của $g_s(t)$ tạo thành một đồng luân của các vòng từ $\gamma$ đến vòng của $g_1$, và $g_1(t) \in SU(n)$ với $g_1(1) = g(1) \in SO(n)$. Vậy $\gamma$ đồng luân với ảnh của một vòng của $SU(n)/SO(n)$, và vòng này co được về một điểm. Do đó $\pi_1(\Lambda(n)) \cong \mathbb{Z}$.
:::

::: solution exr:gsub-transitive-subgroup
$L$ là một nhóm con đóng, nên nó là một nhóm Lie, và nó tác động trơn lên $G/H$. Với $g \in G$ có một $l \in L \cap gH$, và khi đó $l \cdot eH = gH$. Vậy tác động bắc cầu. Nhóm con ổn định của $eH$ trong $L$ là $L \cap H$. Theo phần 3 của @prop:gsub-orbit, $L/(L \cap H) \to G/H$ là một vi phôi. Chứng minh này không dùng giả thiết $G$ compact.

Lấy các mặt cầu của @eq:gsub-stiefel, với $H$ là nhóm con ổn định của một vectơ đơn vị $e$. Một nhóm con $L$ gặp mỗi lớp kề của $H$ đúng khi nó tác động bắc cầu lên mặt cầu.

1. $G = SO(2n)$ và $L = SU(n)$ với $n \ge 2$: $S^{2n-1} = SO(2n)/SO(2n - 1) = SU(n)/SU(n - 1)$.
2. $G = SO(4n)$ và $L = Sp(n)$ với $n \ge 1$: $S^{4n-1} = SO(4n)/SO(4n - 1) = Sp(n)/Sp(n - 1)$.
3. $G = SU(2n)$ và $L = Sp(n)$ với $n \ge 2$: $S^{4n-1} = SU(2n)/SU(2n - 1) = Sp(n)/Sp(n - 1)$.
:::

::: solution exr:gsub-sphere-groups
1\. $SO(n)$ tác động bắc cầu lên $S^{n-1}$ với $n \ge 2$, với nhóm con ổn định $SO(n - 1)$. $SO(1)$ tầm thường và $S^0$ có hai điểm. $SU(n)$ tác động bắc cầu lên $S^{2n-1}$ với $n \ge 2$, với nhóm con ổn định $SU(n - 1)$. $SU(1)$ tầm thường, và $S^1$ không phải là một điểm. $Sp(n)$ tác động bắc cầu lên $S^{4n-1}$ với mọi $n \ge 1$, với nhóm con ổn định $Sp(n - 1)$. Chứng minh rằng các tác động bắc cầu nằm trong @sec:gsub-orbits: bổ sung $v$ thành một cơ sở trực chuẩn, và đổi vectơ cuối cùng nếu định thức phải là $1$.

2\. Cho $E$ là không gian thực gồm các ma trận $M = \begin{pmatrix} x & y \\ \bar y & -x \end{pmatrix}$ với $x \in \mathbb{R}$ và $y \in \mathbb{H}$, có số chiều $5$. Khi đó $M^2 = (x^2 + |y|^2)I$. Với một vectơ đơn vị $v = (a, b) \in \mathbb{H}^2$, ma trận
$$ 2vv^* - I = \begin{pmatrix} |a|^2 - |b|^2 & 2a\bar b \\ 2b\bar a & |b|^2 - |a|^2 \end{pmatrix} $$
nằm trong $E$ với $x^2 + |y|^2 = (|a|^2 + |b|^2)^2 = 1$. Mỗi vectơ đơn vị $(x, y)$ của $E$ xuất hiện theo cách này. Với $x \ne -1$, lấy $a = \sqrt{(1 + x)/2}$ và $b = \bar y/(2a)$, và với $x = -1$, lấy $a = 0$ và $b = 1$. Với $g \in Sp(2)$, ta có $g(2vv^* - I)g^* = 2(gv)(gv)^* - I$. Vậy $Sp(2)$ tác động lên mặt cầu đơn vị $S^4$ của $E$, và tác động bắc cầu vì nó tác động bắc cầu lên các vectơ đơn vị $v$. Nhóm con ổn định của $2e_1e_1^* - I = \operatorname{diag}(1, -1)$ gồm các $g$ giao hoán với ma trận này, tức là các ma trận đường chéo. Nó là $Sp(1) \times Sp(1)$, và $10 - 6 = 4$.

3\. $G/H \cong S^m$ theo @prop:gsub-orbit. Với $m \ge 3$, nhóm $\pi_1(S^m)$ tầm thường, và mỗi ánh xạ $S^2 \to S^m$ đồng luân với một ánh xạ hằng (@lem:gsub-sphere-maps). Vậy @thm:gsub-exact-sequence cho các dãy khớp
$$ 1 \to \pi_1(H) \to \pi_1(G) \to 1 , \qquad 1 \to \pi_0(H) \to \pi_0(G) = 1 . $$
Do đó $H$ liên thông với $\pi_1(H) \cong \pi_1(G)$. Cho $G = T^n = \mathbb{R}^n/\mathbb{Z}^n$. Cho $\mathfrak{h} \subseteq \mathbb{R}^n$ là đại số Lie của $H$. Ánh xạ $\exp \colon \mathfrak{h} \to H$ là một đồng cấu và là toàn ánh theo @thm:gexp-abelian. Vậy $H \cong \mathfrak{h}/\Lambda$ với $\Lambda = \mathfrak{h} \cap \mathbb{Z}^n$. Không gian $\mathfrak{h}$ đơn liên. Vậy dãy khớp của $\mathfrak{h} \to \mathfrak{h}/\Lambda$ cho $\Lambda \cong \pi_1(H) \cong \pi_1(T^n) \cong \mathbb{Z}^n$. Khi đó $\Lambda \subseteq \mathbb{Z}^n$ có $n$ phần tử độc lập trên $\mathbb{Z}$. Chúng cũng độc lập trên $\mathbb{R}$, vì định thức của chúng khác $0$. Vậy $\mathfrak{h} = \mathbb{R}^n$ và $H = G$, nên $G/H$ là một điểm chứ không phải là $S^m$.
:::

::: solution exr:gsub-arcwise
Gọi một đường cong $c$ như trong bài tập là một $H$-đường cong, và cho $\mathfrak{h}$ là tập mọi $c'(0)$.

*$\mathfrak{h}$ là một đại số con.* Nếu $c, d$ là các $H$-đường cong thì $c(t)d(t)$ cũng vậy, với đạo hàm $c'(0) + d'(0)$ tại $0$. Đường cong $c(t)^{-1}$ cho $-c'(0)$. Với $\lambda > 0$, cho $\varphi \colon [0, 1] \to [0, 1]$ trơn với $\varphi(t) = \lambda t$ ở gần $0$. Khi đó $c(\varphi(t))$ cho $\lambda c'(0)$. Vậy $\mathfrak{h}$ là một không gian vectơ. Với $h \in H$, đường cong $hd(t)h^{-1}$ cho $\operatorname{Ad}(h)\mathfrak{h} \subseteq \mathfrak{h}$. Vậy $\operatorname{Ad}(c(s))d'(0)$ là một đường cong trong $\mathfrak{h}$. Đạo hàm của nó tại $s = 0$ là $[c'(0), d'(0)]$ theo @thm:gliea-ad, nên phần tử này nằm trong $\mathfrak{h}$.

Theo @prop:lgp-subalgebra, mà Chương 4 chứng minh đầy đủ, có một nhóm con Lie liên thông $H'$ của $G$ với đại số Lie $\mathfrak{h}$. Ta chứng minh rằng $H = H'$.

*$H \subseteq H'$.* Cho $c$ là một $H$-đường cong. Với $t < 1$, đường cong $s \mapsto c(t)^{-1}c(t + s)$ có giá trị trong $H$ và bắt đầu tại $e$. Sau một phép đổi tham số như trên, nó là một $H$-đường cong. Vậy vectơ $X(t) = d(L_{c(t)^{-1}})c'(t)$ nằm trong $\mathfrak{h}$. Với $t = 1$, điều này đúng do tính liên tục. Xét phương trình $u'(t) = d(L_{u(t)})X(t)$ với $u(0) = e$ trong nhóm Lie $H'$. Các nghiệm của nó tồn tại trong những khoảng thời gian không phụ thuộc vào điểm xuất phát, vì các phép tịnh tiến trái đưa nghiệm đến nghiệm, và $[0, 1]$ compact. Vậy $u$ tồn tại trên $[0, 1]$. Trong $G$, các đường cong $u$ và $c$ là nghiệm của cùng một phương trình với cùng điểm xuất phát, nên $c = u$ theo phần 3 của @lem:gexp-left-velocity. Do đó $c(1) \in H'$, và $c$ trơn với tư cách một đường cong trong $H'$.

*$H' \subseteq H$.* Chọn các $H$-đường cong $c_1, \dots, c_k$ sao cho các $c_i'(0)$ tạo thành một cơ sở của $\mathfrak{h}$. Theo bước trước, chúng là các đường cong trơn trong $H'$. Ta mở rộng chúng thành các đường cong trơn trong $H'$ trên một khoảng $(-\varepsilon, 1]$ nào đó. Ánh xạ $(t_1, \dots, t_k) \mapsto c_1(t_1) \cdots c_k(t_k)$ vào $H'$ có vi phân khả nghịch tại $0$. Vậy ở gần $0$, nó là một vi phôi lên một tập mở của $H'$. Ảnh của các điểm với mọi $t_i > 0$ là một tập con mở khác rỗng của $H'$, và nó nằm trong $H$. Vậy $H$ là một nhóm con của $H'$ có một điểm trong. Theo phép tịnh tiến, $H$ mở trong $H'$. Vì $H'$ liên thông, $H = H'$ theo @prop:gliea-components.

Nếu các đường cong chỉ liên tục thì chứng minh khác đi. Phần ghi chú nêu tên nó.
:::

::: solution exr:gsub-cubic-orbits
Đại số Lie tác động bởi các toán tử $x_j\partial_i$ với $i \ne j$ và $x\partial_x - y\partial_y$, $y\partial_y - z\partial_z$, sai khác dấu. Hàm `FormOrbitDimension` của `examples/G12/subgroups` dựng tám ma trận $10 \times 10$ này và gọi `OrbitDimension`.

| dạng | đường cong | số chiều |
| --- | --- | --- |
| $0$ | toàn bộ mặt phẳng | $0$ |
| $x^3$ | một đường thẳng bội ba | $3$ |
| $x^2y$ | một đường thẳng kép và một đường thẳng | $5$ |
| $x^3 + y^3$ | các đường thẳng qua một điểm, hai đường trong đó là phức | $6$ |
| $xyz$ | một tam giác | $6$ |
| $x(x^2 + yz)$ | một đường conic và một đường thẳng cắt ngang | $7$ |
| $y(x^2 - yz)$ | một đường conic và một tiếp tuyến | $7$ |
| $y^2z - x^3 - x^2z$ | một đường bậc ba có một điểm kép | $8$ |
| $y^2z - x^3$ | một đường bậc ba có một điểm lùi | $8$ |
| $x^3 + y^3 + z^3$ | một đường bậc ba trơn | $8$ |

Số chiều của một quỹ đạo nhiều nhất là $\dim SL(3, \mathbb{R}) = 8$. Vậy không quỹ đạo nào mở trong không gian có số chiều $10$.
:::

::: solution exr:gsub-lean
Mỗi điểm $g$ nằm ngoài $H$ có lân cận $\{ x : g^{-1}x \in H \}$. Nếu một $x$ như vậy nằm trong $H$ thì $g = x(g^{-1}x)^{-1}$ sẽ nằm trong $H$.

```lean
import Mathlib.Topology.Algebra.Group.Basic

example {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    (H : Subgroup G) (h : IsOpen (H : Set G)) : IsClosed (H : Set G) := by
  rw [← isOpen_compl_iff, isOpen_iff_mem_nhds]
  intro g hg
  have h1 : (fun x => g⁻¹ * x) ⁻¹' (H : Set G) ∈ nhds g :=
    (h.preimage (by fun_prop)).mem_nhds (by simp [H.one_mem])
  filter_upwards [h1] with x hx hxH
  exact hg (by simpa using H.mul_mem hxH (H.inv_mem hx))
```
:::
