---
title: "Lời giải"
source: content/G12-lie-groups/11-noncompact-groups/solutions.md
source_hash: "6b766cf0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ncss-opening
1. Cột thứ nhất $(0, 1)$ có độ dài $1$. Vậy $k = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, $a = 1$ và $n = k^{-1}g = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
2. $g = \operatorname{diag}(2, \frac12)\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, nên $k_1 = 1$, $D = \operatorname{diag}(2, \frac12)$, và $k_2$ là phép xoay góc $90^\circ$.
3. Nó đưa $i$ đến $e^{2t}i$. Khoảng cách là $\int dy/y = 2|t|$.
:::

::: answer chk:ncss-involution
1. Theo @lem:ncss-brackets, $\theta$ là $1$ trên $\mathfrak{su}(2)$. Vậy $\mathfrak{k} = \mathfrak{su}(2) \oplus \mathfrak{so}(2)$, và $\mathfrak{p}$ là không gian các ma trận đối xứng có vết $0$ trong nhân tử thứ hai.
2. Vì $D^2 = 1$, nó là một tự đẳng cấu có bình phương $1$. Nó là $1$ trên các ma trận $X = \operatorname{diag}(x, -x)$, và ở đó $-\kappa(X, X) = -8x^2 < 0$. Vậy $\kappa_\theta$ không xác định dương.
:::

::: answer chk:ncss-cartan
1. $g^Tg = \operatorname{diag}(\frac14, 4)$. Vậy $\exp X = \operatorname{diag}(\frac12, 2)$, $X = \operatorname{diag}(-\log2, \log2)$, và $k = g\exp(-X) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
2. $K = G$ có nghĩa là $\mathfrak{p} = 0$, nên $\theta = 1$. Đó là các nhóm có đại số Lie $\mathfrak{g}$ compact.
3. Nó compact, nên nó liên hợp với một nhóm con hữu hạn của $SO(2)$ (@thm:ncss-maximal-compact). Một nhóm hữu hạn gồm các phép quay của mặt phẳng được sinh bởi phép quay của nó có góc dương nhỏ nhất.
:::

::: answer chk:ncss-restricted
1. $SL(2, \mathbb{R})$: $\mathfrak{a} = \{\operatorname{diag}(t, -t)\}$, $W = \{\pm1\}$, và $\rho = t$, một nửa của nghiệm $2t$. $SL(3, \mathbb{R})$: $\mathfrak{a}$ là không gian các ma trận đường chéo có vết $0$, $W$ là nhóm các hoán vị của ba phần tử trên đường chéo, và $\rho = \frac12((t_1 - t_2) + (t_2 - t_3) + (t_1 - t_3)) = t_1 - t_3$.
2. Có: $\mathfrak{so}(1, 6)$ có một nghiệm dương, với bội $6 - 1 = 5$ (@ex:ncss-lorentz).
:::

::: answer chk:ncss-iwasawa
1. Với $SL(n, \mathbb{C})$: $K = SU(n)$, $A$ gồm các ma trận đường chéo dương có định thức $1$, và $N$ gồm các ma trận phức tam giác trên có các số một trên đường chéo. Với một nhóm compact thì $K = G$, còn $A$ và $N$ tầm thường.
2. Cột thứ nhất là $(1, 1)$. Vậy $k = \frac{1}{\sqrt2}\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$, $a = \operatorname{diag}(\sqrt2, \frac{1}{\sqrt2})$ và $n = \begin{pmatrix} 1 & \frac12 \\ 0 & 1 \end{pmatrix}$.
:::

::: answer chk:ncss-haar
1. Nghiệm $2t$ có bội $2$, nên $2\rho(H) = 4t$ với $H = \operatorname{diag}(t, -t)$. Các mật độ là $e^{4t}$ và $\sinh^2(2t)$.
2. Khi đó $\mathfrak{a}^+ = \{0\}$, và tích là tích rỗng. Công thức nói rằng $\int_G f$ là một hằng số nhân với $\int_K\int_K f(k_1k_2)\,dk_1\,dk_2$. Điều này đúng vì tích phân bên trong không phụ thuộc vào $k_2$.
3. Nếu $Z(G)$ vô hạn thì $K$ không compact và có độ đo vô hạn. Ánh xạ $(k_1, H, k_2) \mapsto k_1\exp(H)k_2$ lấy cùng một giá trị dọc theo các quỹ đạo của $M \supseteq Z(G)$. Vậy vế phải đếm mỗi điểm vô hạn lần, và nó là $\infty$ với mỗi $f \ge 0$ không bằng $0$ hầu khắp nơi.
:::

::: answer chk:ncss-bruhat
1. Với $w = 1$, đó là $B$, tức là các ma trận có $g_{21} = 0$. Tập kia gồm các ma trận có $g_{21} \ne 0$.
2. Điểm $p_0$ là đường thẳng của $e_1$. Nhóm con ổn định của nó có các khối $1, 2$, nên $I = \{t_2 - t_3\}$. Đường thẳng $L_0$ là mặt phẳng của $e_1, e_2$. Nhóm con ổn định của nó có các khối $2, 1$, nên $I = \{t_1 - t_2\}$.
3. Các hạng $r_{ij}$ là $1, 2, 3$ với $i = 1$, rồi $1, 2, 2$ với $i = 2$, và $0, 1, 1$ với $i = 3$. Vậy $w(1) = 2$, $w(2) = 3$ và $w(3) = 1$.
:::

::: answer chk:ncss-real-forms
1. $K = Sp(1) \times Sp(1)$, hạng thực là $1$, và các nghiệm là $\pm2t_1$ với bội $3$. Đại số $\mathfrak{so}(1, 4)$ cũng có một cặp nghiệm với bội $3$, và $\dim\mathfrak{k} = 6$ trong cả hai trường hợp.
2. Có. Với $J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ ta được $J\operatorname{diag}(2, \frac12)J^{-1} = \operatorname{diag}(\frac12, 2)$.
3. Đại số Lie này không đơn. Phép chiếu lên $SU(2)$ là một biểu diễn unita không tầm thường.
:::

::: answer chk:ncss-computing
1. Các trị riêng dương là $1$ với bội $4$ (từ $t_1$ và $t_2 - t_1$), $2$ với bội $3$ (từ $t_2$ và $2t_1$), $3$ với bội $2$ và $4$ với bội $1$. Các trị riêng âm cũng như vậy, và $0$ có bội $4$. Các nghiệm khác nhau có cùng một giá trị, nên các không gian riêng là các tổng của các không gian nghiệm.
2. Với $\varepsilon \ne 0$, phần tử $g_{21}$ khác $0$, nên $w$ là phép đổi chỗ $1$ và $2$, nhưng với $\varepsilon = 0$ thì nó là $1$. Các thừa số $k, a, n$ là các hàm liên tục của $g$, nên chúng hội tụ đến $1$.
:::

::: answer chk:ncss-link-g8
1. Khi và chỉ khi $[X, Y] = 0$, vì $\kappa$ xác định âm trên $\mathfrak{k}$.
2. Đó là hạng thực $n - 1$.
3. Không. Hạng thực là $2$, nên có một không gian con phẳng có số chiều $2$ mà trong đó độ cong là $0$.
:::

## Bài tập

::: solution exr:ncss-shear
Cột thứ nhất là $e_1$ và có độ dài $1$, nên $k = a = 1$ và $n = g$.

Ta có $g^Tg = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ với vết $3$ và định thức $1$. Căn bậc hai dương của nó là $p = \frac{1}{\sqrt5}(g^Tg + 1) = \frac{1}{\sqrt5}\begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$, vì $(g^Tg)^2 = 3g^Tg - 1$ cho $(g^Tg + 1)^2 = 5g^Tg$. Khi đó
$$ k = gp^{-1} = \frac{1}{\sqrt5}\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix} , $$
tức là phép xoay góc $-26.57^\circ$.

Các trị riêng của $g^Tg$ là $\frac{3 \pm \sqrt5}{2}$, nên $D = \operatorname{diag}(\varphi, 1/\varphi)$ với $\varphi = 1.6180$. Một vectơ riêng đơn vị của $g^Tg$ ứng với $\varphi^2$ là $(1, \varphi)/\sqrt{1 + \varphi^2} = (0.5257, 0.8507)$. Đó là hàng thứ nhất của $k_2$. Vậy
$$ k_2 = \begin{pmatrix} 0.5257 & 0.8507 \\ -0.8507 & 0.5257 \end{pmatrix} , \qquad k_1 = kk_2^{-1} = \begin{pmatrix} 0.8507 & -0.5257 \\ 0.5257 & 0.8507 \end{pmatrix} . $$
:::

::: solution exr:ncss-sopq
Phương trình $X^TS + SX = 0$ cho $X^T = -SXS$, nên $\theta X = SXS = -X^T$. Đại số này nửa đơn với tâm $0$ khi $p + q \ge 3$, và nó chứa $X^T = -\theta X$ cùng với $X$. Theo @prop:ncss-star, $\theta$ là một phép đối hợp Cartan.

Viết theo khối, $X = \begin{pmatrix} A & C \\ C^T & D \end{pmatrix}$ với $A$ và $D$ phản đối xứng và một ma trận $C$ bất kỳ cỡ $p \times q$. Ánh xạ $\theta$ đổi dấu của $C$. Vậy $\mathfrak{k} = \mathfrak{so}(p) \oplus \mathfrak{so}(q)$ có số chiều $\frac{p(p - 1)}{2} + \frac{q(q - 1)}{2}$, và $\mathfrak{p}$ là không gian các ma trận có $A = D = 0$, với số chiều $pq$.
:::

::: solution exr:ncss-ranks
*$SL(n, \mathbb{C})$.* $\mathfrak{p}$ là không gian các ma trận Hermite có vết $0$. Các ma trận Hermite giao hoán với nhau có một cơ sở trực chuẩn chung gồm các vectơ riêng. Vậy các ma trận đường chéo thực có vết $0$ là một không gian con abel tối đại, và hạng là $n - 1$.

*$SO(1, n)_0$.* $\mathfrak{p}$ gồm các $X_v = \begin{pmatrix} 0 & v^T \\ v & 0 \end{pmatrix}$, và khối dưới bên phải của $[X_v, X_w]$ là $vw^T - wv^T$. Khối này chỉ bằng $0$ với các vectơ song song. Vậy hạng là $1$.

*$SU(p, q)$ với $p \le q$.* $\mathfrak{p}$ gồm các $X_C = \begin{pmatrix} 0 & C \\ C^* & 0 \end{pmatrix}$ với các ma trận phức $C$ cỡ $p \times q$. Cho $\mathfrak{a}$ là không gian các phần tử có $C = (T, 0)$ với $T$ thực và đường chéo. Chúng giao hoán với nhau. Cho $T$ có các phần tử dương $t_i$ khác nhau, và cho $X_{C'}$ giao hoán với $X_C$. Khi đó $CC'^* = C'C^*$ và $C^*C' = C'^*C$. Viết $C' = (Y, Z)$. Phương trình thứ hai cho $TZ = 0$ và $TY = Y^*T$, và phương trình thứ nhất cho $TY^* = YT$. Vậy $T^2Y = TY^*T = YT^2$, và $Y$ là đường chéo. Khi đó $TY = Y^*T$ chứng tỏ rằng $Y$ thực. Vậy $\mathfrak{a}$ là tối đại, và hạng là $p = \min(p, q)$.
:::

::: solution exr:ncss-permutation
Các hạng là $r_{11}, r_{12}, r_{13} = 1, 2, 3$. Với hai hàng cuối, chúng là $1, 1, 2$, vì các hàng $(2, 2)$ và $(1, 1)$ song song. Với hàng cuối, chúng là $1, 1, 1$. Trong cột thứ nhất cả ba hạng là $1$, nên $w(1) = 3$. Với $j = 2$, các hạng chỉ tăng khi $i = 1$, nên $w(2) = 1$. Phần còn lại là $w(3) = 2$.

Bằng các phép biến đổi cột: phần tử khác $0$ thấp nhất của cột thứ nhất nằm trong hàng $3$. Trừ cột thứ nhất khỏi các cột khác. Điều này cho $\begin{pmatrix} 1 & -1 & 0 \\ 2 & 0 & -1 \\ 1 & 0 & 0 \end{pmatrix}$. Các phần tử khác $0$ thấp nhất của các cột bây giờ nằm trong các hàng $3, 1, 2$. Vậy $w = 312$. Nó có các nghịch thế $(1, 2)$ và $(1, 3)$, và ô có số chiều $2$.
:::

::: solution exr:ncss-so12
*Phần 1.* Cho $X$ là ma trận có $Xe_0 = e_2$, $Xe_1 = -e_2$ và $Xe_2 = v$. Nó nằm trong $\mathfrak{so}(1, 2)$: hàng thứ nhất và cột thứ nhất của nó trùng nhau, và khối của nó trong hai tọa độ cuối là phản đối xứng. Ở đây $X^2e_0 = v$, $X^2e_1 = -v$, $X^2e_2 = Xv = 0$, nên $X^3 = 0$ và $e^{xX} = 1 + xX + \frac{x^2}{2}X^2 = n_x$. Vậy các $n_x$ tạo thành một nhóm con của $G$, và $n_xv = v$.

Phép tăng tốc $a_s$ giữ mặt phẳng của $e_0, e_1$, nên $a_s(e_0 - e_1) = e^{-s}(e_0 - e_1)$. Ma trận $a_sXa_s^{-1}$ đưa $e_2$ đến $e^sv$, $v$ đến $0$ và $e_0 - e_1$ đến $e^s \cdot 2e_2$. Vậy nó là $e^sX$, và $a_sn_xa_s^{-1} = n_{e^sx}$. Đạo hàm $H$ của $a_s$ tại $0$ và ma trận $X$ thỏa mãn $[H, X] = X$. Vì hạng thực là $1$ và bội là $1$ (@ex:ncss-lorentz), $\mathbb{R}H$ là một không gian $\mathfrak{a}$, và $\mathfrak{n} = \mathbb{R}X$ với buồng $s > 0$. Vậy $G = KAN$ theo @thm:ncss-iwasawa.

*Phần 2.* Ta có $gv = ka_sv = e^skv$. Phép quay $k$ giữ nguyên tọa độ thứ nhất, và tọa độ này là $1$ đối với $v$. Phép tăng tốc đưa $e_0$ đến $\cosh u\,e_0 + \sinh u\,e_2$ và $e_2$ đến $\sinh u\,e_0 + \cosh u\,e_2$, và nó cố định $e_1$. Vậy $gv = (\cosh u, 1, \sinh u)$. Do đó $e^s = \cosh u$, và $k$ xoay $e_1$ đến $(1, \sinh u)/\cosh u$. Đó là phép xoay góc $\vartheta$ với $\cos\vartheta = 1/\cosh u$ và $\sin\vartheta = \tanh u$. Hàng cuối của $a_sn_x$ là $(x, -x, 1)$. Hàng cuối của $k^{-1}g$ là $-\sin\vartheta$ nhân với hàng thứ hai của $g$ cộng với $\cos\vartheta$ nhân với hàng thứ ba, tức là $(\tanh u, -\tanh u, 1)$. Vậy $x = \tanh u$.
:::

::: solution exr:ncss-half-plane
*Phần 1.* Ảnh của $\infty$ là $a/c$. Nó là $\infty$ đúng khi $c = 0$, tức là đúng khi ma trận nằm trong $B$. Phép quay có cột thứ nhất $(\cos\varphi, \sin\varphi)$ đưa $\infty$ đến $\cot\varphi$, và số này lấy mọi giá trị trong $\mathbb{R} \cup \{\infty\}$. Vậy $G/B$ là ảnh của đường tròn $K$, và $K \cap B = \{\pm1\}$. Do đó $G/B = K/\{\pm1\}$ là một đường tròn.

*Phần 2.* Một phần tử của $AN = NA$ là $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}\operatorname{diag}(\alpha, 1/\alpha)$ với $\alpha > 0$, và nó đưa $i$ đến $x + \alpha^2i$. Vậy $x$ là phần thực của $\tau$, và $\alpha$ là căn bậc hai của phần ảo. Với $\tau = 3 + 4i$ ta được
$$ \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 2 & 0 \\ 0 & \frac12 \end{pmatrix} = \begin{pmatrix} 2 & \frac32 \\ 0 & \frac12 \end{pmatrix} . $$
:::

::: solution exr:ncss-roots-su21
Đại số $\mathfrak{su}(2, 1)$ gồm các $X = \begin{pmatrix} A & c \\ c^* & d \end{pmatrix}$ với một khối phản Hermite $A$ cỡ $2 \times 2$, $c \in \mathbb{C}^2$ và $d = -\operatorname{tr} A$. Cho
$$ X_z = \begin{pmatrix} 0 & z & 0 \\ -\bar z & 0 & \bar z \\ 0 & z & 0 \end{pmatrix} , \qquad Y = i\begin{pmatrix} 1 & 0 & -1 \\ 0 & 0 & 0 \\ 1 & 0 & -1 \end{pmatrix} , \qquad U = i\operatorname{diag}(1, -2, 1) , $$
với $z \in \mathbb{C}$. Tất cả đều nằm trong đại số. Tích $HX$ đổi chỗ hàng thứ nhất và hàng thứ ba của $X$ và đặt $0$ vào hàng thứ hai, còn $XH$ làm như vậy với các cột. Vậy
$$ HX_z = \begin{pmatrix} 0 & z & 0 \\ 0 & 0 & 0 \\ 0 & z & 0 \end{pmatrix} , \quad X_zH = \begin{pmatrix} 0 & 0 & 0 \\ \bar z & 0 & -\bar z \\ 0 & 0 & 0 \end{pmatrix} , \quad HY = Y , \quad YH = -Y . $$
Do đó $[H, X_z] = X_z$, $[H, Y] = 2Y$ và $[H, U] = 0$. Ánh xạ $\theta X = -X^*$ cho $\theta X_z$ và $\theta Y$ với các trị riêng $-1$ và $-2$. Các không gian riêng ứng với $1$, $2$, $-1$, $-2$ và $0$ có số chiều ít nhất là $2$, $1$, $2$, $1$ và $2$ (từ $H$ và $U$). Tổng là $8 = \dim\mathfrak{su}(2, 1)$, nên đây chính là các số chiều.

Hạt nhân của $\operatorname{ad} H$ được sinh bởi $H \in \mathfrak{p}$ và $U \in \mathfrak{k}$. Vậy $\mathfrak{a} = \mathbb{R}H$ là không gian con abel tối đại trong $\mathfrak{p}$, $\mathfrak{m} = \mathbb{R}U$, và $\Phi = \{\pm\lambda, \pm2\lambda\}$. Nhóm Weyl của một hệ nghiệm trong một đường thẳng là $\{1, -1\}$.
:::

::: solution exr:ncss-order-three
Ta có $c^2 = \begin{pmatrix} -1 & 1 \\ -1 & 0 \end{pmatrix}$ và $c^3 = 1$. Vậy
$$ cc^T = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} , \quad c^2(c^2)^T = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \quad S = \frac13\begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix} . $$
Trong nhóm này, chính các ma trận có thể thay cho $\operatorname{Ad}(G)$. Định thức của $S$ là $\frac43$. Với một $p$ dương có $\det p = 1$, ma trận $p^{-1/2}Sp^{-1/2}$ có định thức $\frac43$, và vết của nó là $f(p)$. Vết của một ma trận dương cỡ $2 \times 2$ không nhỏ hơn $2$ lần căn bậc hai của định thức, và dấu bằng chỉ xảy ra với một bội của $1$. Vậy giá trị nhỏ nhất là $2\sqrt{4/3} = 4/\sqrt3 = 2.3094$, và nó chỉ đạt được tại $p_0 = S/\sqrt{4/3} = \frac{1}{\sqrt3}\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.

Cho $A = p_0^{1/2}$. Từ $cp_0c^T = p_0$ ta thấy rằng $A^{-1}cA$ trực giao, và định thức của nó là $1$. Vậy $A^{-1}CA \subseteq SO(2)$. Vết của $c$ là $-1$, nên $A^{-1}cA$ là phép xoay góc $120^\circ$ hoặc $-120^\circ$.
:::

::: solution exr:ncss-finite-field
Chứng minh của @thm:ncss-bruhat chỉ dùng các phép biến đổi cột và các hạng, nên định lý đúng với $SL(n, \mathbb{F})$ trên mỗi trường $\mathbb{F}$. Theo phần 3, ánh xạ $N_w \times B \to BwB$, $(u, b) \mapsto u\dot wb$, là song ánh, và $|N_w| = q^{\ell(w)}$. Vậy $|BwB| = q^{\ell(w)}|B|$.

Nhóm $SL(n, \mathbb{F})$ tác động bắc cầu trên các cờ: một cơ sở của $\mathbb{F}^n$ phù hợp với một cờ trở thành các cột của một ma trận có định thức $1$ nếu ta nhân một vectơ với một số. Nhóm con ổn định của cờ chuẩn là $B$. Vậy số các cờ là $|G|/|B| = \sum_w q^{\ell(w)}$.

Mặt khác, ta chọn $V_1$, một đường thẳng trong $\mathbb{F}^n$, theo $\frac{q^n - 1}{q - 1}$ cách. Phần còn lại của cờ là một cờ trong $\mathbb{F}^n/V_1 \cong \mathbb{F}^{n - 1}$. Bằng quy nạp, số các cờ là tích trong @eq:ncss-flag-count.
:::

::: solution exr:ncss-ball-growth
Theo @eq:ncss-ball, $\mu_G(B_r) = \pi(e^r - e^{-r})^2 = \pi e^{2r}(1 - e^{-2r})^2$. Thương là $(1 - e^{-2r})^2 \to 1$.

Với $g = k_1\operatorname{diag}(e^t, e^{-t})k_2$ ta có $|g|^2 = e^{2t} + e^{-2t} = 2\cosh 2t$, vì các phép quay bảo toàn tổng các bình phương. Vậy $\log|g| \le r$ có nghĩa là $\cosh 2t \le \frac12e^{2r}$. Nếu $2r < \log 2$ thì tập này rỗng. Với $2r \ge \log 2$, đó là tập các $g$ chuyển $i$ đi một khoảng cách không lớn hơn $d$ với $\cosh d = \frac12e^{2r}$, và thể tích của nó là $2\pi(\cosh d - 1) = \pi e^{2r} - 2\pi$. Tốc độ tăng vẫn như vậy.
:::

::: solution exr:ncss-big-cell
Số $r_{ij}(\dot w_0)$ đếm các $l \le j$ có $n + 1 - l \ge i$. Vậy nó là $\min(j, n + 1 - i)$, hạng lớn nhất mà một góc cỡ này có thể có. Theo chứng minh của @thm:ncss-bruhat, $g \in Bw_0B$ đúng khi mọi $r_{ij}(g)$ có các giá trị này.

Nếu đúng như vậy, lấy $i = n + 1 - j$: góc cỡ $j \times j$ có hạng $j$, và định thức của nó khác $0$. Ngược lại, cho các định thức này khác $0$ với mọi $j < n$. Với $j = n$, góc là $g$, có định thức $1$. Xét góc có các hàng $i, \dots, n$ và $j$ cột, và cho $m = \min(j, n + 1 - i)$. Nó chứa góc dưới bên trái cỡ $m \times m$, góc này có hạng $m$. Vậy $r_{ij}(g) = m$.
:::

::: solution exr:ncss-p-generates
Cho $\mathfrak{h} = \mathfrak{p} + [\mathfrak{p}, \mathfrak{p}]$. Theo đồng nhất thức Jacobi, $[\mathfrak{k}, [\mathfrak{p}, \mathfrak{p}]] \subseteq [\mathfrak{p}, \mathfrak{p}]$, và $[\mathfrak{k}, \mathfrak{p}] \subseteq \mathfrak{p}$. Hơn nữa $[\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{h}$ và $[\mathfrak{p}, [\mathfrak{p}, \mathfrak{p}]] \subseteq [\mathfrak{p}, \mathfrak{k}] \subseteq \mathfrak{p}$. Vậy $\mathfrak{h}$ là một iđêan. Nó khác $0$, vì $\mathfrak{g}$ không compact. Vậy $\mathfrak{h} = \mathfrak{g}$, và phần của $\mathfrak{h}$ trong $\mathfrak{k}$ là $[\mathfrak{p}, \mathfrak{p}]$.

Với $\mathfrak{su}(2) \oplus \mathfrak{sl}(2, \mathbb{R})$, không gian $\mathfrak{p}$ nằm bên trong nhân tử thứ hai và chỉ sinh ra nhân tử này.
:::

::: solution exr:ncss-overgroups
Vì $BQB = Q$, nhóm $Q$ là một hợp của các tập $BwB$. Cho $V$ là tập các $w$ này. Nếu $w, w' \in V$ thì $\dot w\dot w'$ và $\dot w^{-1}$ nằm trong $Q$, nên $V$ là một nhóm con của nhóm $S_3$ các hoán vị.

Cho $w \in V$ và $i < j$ với $w(i) > w(j)$. Khi đó $\dot w(1 + xE_{ij})\dot w^{-1} = 1 \pm xE_{w(i)w(j)}$ nằm trong $Q$ với mọi $x$. Đây là một ma trận tam giác dưới.

Nếu $V$ chứa $w = 321$ thì ta được các vị trí $(3, 2)$, $(3, 1)$ và $(2, 1)$. Nếu $V$ chứa một chu trình độ dài $3$ thì nó chứa $231$ và $312$. Hoán vị đầu cho $(2, 1)$ và $(3, 1)$, và hoán vị sau cho $(3, 1)$ và $(3, 2)$. Trong cả hai trường hợp $Q$ chứa mọi ma trận $1 + xE_{ij}$ với $i \ne j$. Chúng sinh ra $SL(3, \mathbb{R})$, nên $Q = G$.

Các nhóm con khác của $S_3$ là $\{1\}$, $\{1, 213\}$ và $\{1, 132\}$. Với nhóm con đầu, $Q = B$. Với nhóm con thứ hai, $Q = B \cup B\dot wB$ với $w = 213$. Nhóm các ma trận tam giác trên theo khối với các khối $2, 1$ chứa $B$, và sai khác dấu, các ma trận hoán vị duy nhất trong nó là các ma trận của $1$ và $213$. Vậy nó cũng là $B \cup B\dot wB$, và $Q = P_I$ với $I = \{t_1 - t_2\}$. Cũng theo cách đó, nhóm con thứ ba cho các khối $1, 2$. Vậy ta không cần giả thiết $Q$ đóng.
:::

::: solution exr:ncss-normalizer
Cho $g = k\exp X$ chuẩn hóa $K$, với $X \in \mathfrak{p}$. Khi đó $\exp X$ chuẩn hóa $K$. Cho $l \in K$. Phần tử $\exp(X)l\exp(-X)$ nằm trong $K$, nên $\Theta$ của @thm:ncss-cartan cố định nó, và
$$ \exp(X)\,l\exp(-X) = \exp(-X)\,l\exp(X) . $$
Vậy $l$ giao hoán với $\exp(2X)$. Điều này nói rằng $\exp(2\operatorname{Ad}(l)X) = \exp(2X)$. Ánh xạ $\exp$ là đơn ánh trên $\mathfrak{p}$, nên $\operatorname{Ad}(l)X = X$ với mọi $l \in K$. Do đó $[U, X] = 0$ với $U \in \mathfrak{k}$.

Cho $Y \in \mathfrak{p}$. Khi đó $[X, Y] \in \mathfrak{k}$, và $\kappa([X, Y], U) = \kappa(Y, [U, X]) = 0$ với mọi $U \in \mathfrak{k}$. Vì $\kappa$ xác định âm trên $\mathfrak{k}$, ta có $[X, Y] = 0$. Vậy $X$ nằm trong tâm của $\mathfrak{g}$, mà tâm này là $0$, và $g = k$.
:::

::: solution exr:ncss-kostant
*Phần 1.* Cho $t = t_1 = -t_2$. Cho cột thứ nhất của $k$ là $(\cos\varphi, \sin\varphi)$. Phần tử thứ nhất của phần $A$ của $ak$ là độ dài của cột thứ nhất, nên $y(k) = \operatorname{diag}(s, -s)$ với
$$ e^{2s} = e^{2t}\cos^2\varphi + e^{-2t}\sin^2\varphi . $$
Đây là một hàm liên tục của $\varphi$ có giá trị nhỏ nhất $e^{-2t}$ và giá trị lớn nhất $e^{2t}$. Vậy $s$ lấy đúng các giá trị trong $[-t, t]$.

*Phần 2.* Cho $ak = k'a'n'$, và cho $a'_1, \dots, a'_n$ là các phần tử trên đường chéo của $a'$. Với một tập $J = \{j_1 < \dots < j_m\}$, cho $e_J = e_{j_1} \wedge \dots \wedge e_{j_m}$ trong $\bigwedge^m\mathbb{R}^n$. Vì $a'n'$ là tam giác trên, hệ số của $e_J$ trong $\bigwedge^m(a'n')e_J$ là tích của các $a'_j$ với $j \in J$. Các ánh xạ $\bigwedge^m k$ và $\bigwedge^m k'$ là trực giao. Vậy tích này không lớn hơn chuẩn của $\bigwedge^m(ak) = \bigwedge^m(k'a'n')$, mà chuẩn này là chuẩn của $\bigwedge^ma$, tức là $e^{t_1 + \dots + t_m}$. Do đó với $y = y(k)$
$$ \sum_{j \in J} y_j \le t_1 + \dots + t_m \quad \text{với } |J| = m , \qquad \sum_{j = 1}^n y_j = 0 = \sum_{j = 1}^n t_j . $$

Giả sử $y$ không nằm trong bao lồi $C$ của các $wH$. Khi đó có một vectơ $c$ có $\sum c_jy_j > \sum c_jz_j$ với mọi $z \in C$. Cho $\pi$ là một hoán vị có $c_{\pi(1)} \ge \dots \ge c_{\pi(n)}$. Bằng phép lấy tổng từng phần và các bất đẳng thức ở trên
$$ \sum_j c_{\pi(j)}y_{\pi(j)} = \sum_{m < n} (c_{\pi(m)} - c_{\pi(m + 1)})\sum_{j \le m} y_{\pi(j)} \le \sum_{m < n} (c_{\pi(m)} - c_{\pi(m + 1)})\sum_{j \le m} t_j = \sum_j c_{\pi(j)}t_j . $$
Vế phải là $\sum c_jz_j$ đối với điểm $z = wH$ có $z_{\pi(j)} = t_j$. Đây là một mâu thuẫn.
:::

::: solution exr:ncss-self-adjoint
*Một nhóm compact.* Cho $\theta$ là một phép đối hợp Cartan của $\mathfrak{g} \subseteq \mathfrak{gl}(n, \mathbb{R})$, với $\mathfrak{k}$ và $\mathfrak{p}$. Trong $\mathfrak{gl}(n, \mathbb{C})$, cho $\mathfrak{u} = \mathfrak{k} \oplus i\mathfrak{p}$. Đây là một đại số Lie thực. Nếu $X + iY = 0$ với các ma trận thực $X$ và $Y$ thì $X = Y = 0$. Vậy $\mathfrak{g} \oplus i\mathfrak{g}$ là phức hóa của $\mathfrak{g}$, và $\mathfrak{u}$ là một dạng thực của nó. Dạng Killing của $\mathfrak{u}$ xác định âm, vì $\kappa(iX, iX) = -\kappa(X, X)$. Cho $U$ là nhóm con Lie liên thông của $GL(n, \mathbb{C})$ có đại số Lie $\mathfrak{u}$. Đại số $\mathfrak{u}$ compact với tâm $0$, nên nó là đại số Lie của một nhóm Lie compact (@thm:lhaa-compact-algebra). Theo @thm:ccls-weyl-finite, nhóm phủ phổ dụng của thành phần đơn vị là compact. $U$ là một thương của nhóm đơn liên này, nên $U$ compact.

*Một tích vô hướng.* Bằng phép lấy trung bình trên $U$, có một tích vô hướng Hermite $\langle v, w \rangle$ trên $\mathbb{C}^n$ mà $U$ bảo toàn. Các phần tử của $\mathfrak{u}$ là phản Hermite đối với nó. Vậy $X \in \mathfrak{k}$ là phản Hermite, và $X \in \mathfrak{p}$ là Hermite, vì $iX$ là phản Hermite. Cho $b(v, w) = \operatorname{Re}\langle v, w \rangle$ với $v, w \in \mathbb{R}^n$. Đây là một tích vô hướng trên $\mathbb{R}^n$. Các ma trận trong $\mathfrak{g}$ là thực, nên đối với $b$, các ma trận trong $\mathfrak{k}$ là phản đối xứng và các ma trận trong $\mathfrak{p}$ là đối xứng.

*Phép liên hợp.* Chọn $h \in GL(n, \mathbb{R})$ có $b(v, w) = (hv)^Thw$. Chuyển vị của $X$ đối với $b$ là $h^{-1}(hXh^{-1})^Th$. Vậy $(hXh^{-1})^T = \mp hXh^{-1}$ lần lượt với $X \in \mathfrak{k}$ và với $X \in \mathfrak{p}$. Do đó $h\mathfrak{g}h^{-1}$ chứa chuyển vị của mỗi phần tử của nó. Nhóm $hGh^{-1}$ được sinh bởi các ma trận $e^{X}$ với $X \in h\mathfrak{g}h^{-1}$, và $(e^X)^T = e^{X^T}$. Vậy nó chứa $g^T$ cùng với mỗi $g$.
:::

::: solution exr:ncss-hexagon
Một phép quay ngẫu nhiên là thừa số $k$ của một ma trận có các phần tử độc lập và có phân phối chuẩn, vì phân phối của một ma trận như vậy không thay đổi dưới các phép quay từ bên trái. Nếu định thức của nó âm, trước hết hãy đổi chỗ hai hàng. Sau đó áp dụng bước 1 của @alg:ncss-factor cho $ak$ và lấy lôgarit của các phần tử trên đường chéo.

Tất cả $2000$ điểm nằm bên trong hình lục giác có các đỉnh là sáu hoán vị của $(1, \frac14, -\frac54)$. Trong lần chạy của chúng tôi, tọa độ thứ nhất đi từ $-1.2013$ đến $0.9996$, nên các điểm đến gần hai đầu $-\frac54$ và $1$. Phép thử `TestConvexity` của gói kiểm tra các bất đẳng thức trong lời giải của @exr:ncss-kostant với mỗi điểm.
:::

::: solution exr:ncss-lean
Nếu $c = g_{21} \ne 0$ thì ta có thể lấy $b = \begin{pmatrix} 1 & g_{11}/c \\ 0 & 1 \end{pmatrix}$ và $b' = \begin{pmatrix} c & g_{22} \\ 0 & 1/c \end{pmatrix}$. Tích $bwb'$ là $g$ vì $g_{11}g_{22} - 1 = g_{12}c$.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Matrix

example {F : Type*} [Field F] (g : Matrix (Fin 2) (Fin 2) F) (hg : g.det = 1) :
    g 1 0 = 0 ∨ ∃ b b' : Matrix (Fin 2) (Fin 2) F, b.det = 1 ∧ b'.det = 1 ∧
      b 1 0 = 0 ∧ b' 1 0 = 0 ∧ g = b * !![0, -1; 1, 0] * b' := by
  by_cases hc : g 1 0 = 0
  · exact Or.inl hc
  · right
    have h : g 0 0 * g 1 1 - g 0 1 * g 1 0 = 1 := by rw [← det_fin_two, hg]
    refine ⟨!![1, g 0 0 / g 1 0; 0, 1], !![g 1 0, g 1 1; 0, 1 / g 1 0], ?_, ?_, rfl, rfl, ?_⟩
    · simp [det_fin_two]
    · simp [det_fin_two, hc]
    · ext i j
      fin_cases i <;> fin_cases j
      · simp [Matrix.mul_apply, Fin.sum_univ_two, hc]
      · simp [Matrix.mul_apply, Fin.sum_univ_two]
        field_simp
        linear_combination -h
      · simp [Matrix.mul_apply, Fin.sum_univ_two]
      · simp [Matrix.mul_apply, Fin.sum_univ_two]
```
:::
