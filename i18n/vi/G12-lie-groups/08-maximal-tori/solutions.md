---
title: "Lời giải"
source: content/G12-lie-groups/08-maximal-tori/solutions.md
source_hash: "2d4f2d34"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mtor-opening
1. Có. Phép xoay góc $180^\circ$ quanh một trục vuông góc với $u$ đưa $u$ đến $-u$. Phép xoay góc $\theta$ quanh $-u$ là phép xoay góc $-\theta$ quanh $u$.
2. Cả hai góc là $180^\circ$.
3. Có thể đổi chỗ hai góc, và có thể đổi cả hai dấu cùng một lúc. Cùng với tích của chúng và phép đồng nhất, có $4$ phép đổi. @pit:mtor-even chứng minh với một cặp góc rằng không thể đổi chỉ một dấu.
:::

::: answer chk:mtor-tori
1. Với $(e^i, e^{2i})$ ta có $x_1 = \frac{1}{2\pi}$ và $x_2 = \frac{2}{2\pi}$. Vậy $2x_1 - x_2 = 0$, và đây không phải là một phần tử sinh. Với $e^i$, số $x_1 = \frac{1}{2\pi}$ vô tỉ, nên đây là một phần tử sinh.
2. $i\mathfrak{t}$ gồm các $\operatorname{diag}(a, -a)$ với $a$ thực. $X_*(T)$ gồm các ma trận như vậy với $a \in \mathbb{Z}$. $X^*(T)$ gồm các $m\theta_1$ với $m \in \mathbb{Z}$, trong đó $\theta_1$ là hàm $a$.
3. Trong một nhóm hữu hạn, xuyến duy nhất là $\{e\}$. Trong một xuyến $T$, xuyến tối đại duy nhất là $T$.
:::

::: answer chk:mtor-weyl-group
1. Khi đó $T = G = N(T)$, nên $W$ tầm thường.
2. Xuyến tối đại là $T = SO(2)$. Nó là nhóm con chuẩn tắc, nên $N(T) = O(2)$ và $W$ có hai phần tử. Một phép phản xạ tác động trên $T$ bởi $t \mapsto t^{-1}$.
3. Chẳng hạn $\begin{pmatrix} 0 & 1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}$, với định thức $1$.
:::

::: answer chk:mtor-conjugacy
1. $2 + 2 = 4$.
2. Cho $s$ là phép xoay này. Nếu $q(gT, t) = s$ thì $t = g^{-1}sg \in T$ có cấp $2$. Vậy $t = s$, và $g$ giao hoán với $s$. Theo @ex:mtor-weyl-su2 và @ex:mtor-centralizer-so3, $g \in N(T)$. Vậy có hai nghịch ảnh, $(T, s)$ và $(nT, s)$. Ánh xạ $\operatorname{Ad}(s^{-1})$ là $-1$ trên $\mathfrak{m}$, không gian có số chiều $2$. Vậy định thức là $(-2)^2 = 4$.
3. Các ma trận vô hướng thuộc tâm. Đảo lại, một ma trận thuộc tâm nằm trong xuyến đường chéo, nên nó là $\operatorname{diag}(a, b)$. Nó cũng nằm trong xuyến của các ma trận unita với các vectơ riêng $(1, 1)$ và $(1, -1)$. Khi đó $(a, b)$ tỉ lệ với $(1, 1)$, nên $a = b$.
:::

::: answer chk:mtor-centralizers
1. Một ma trận giao hoán với $S$ giữ bất biến mặt phẳng của hai tọa độ đầu tiên và trục thứ ba. Vậy $Z_G(S) = U(2) \times U(1)$, dưới dạng các ma trận khối.
2. Ba số có giá trị tuyệt đối $1$ với tổng $0$ là $z, z\omega, z\omega^2$. Tích của chúng là $z^3 = 1$, nên chúng là $1, \omega, \omega^2$. Các góc là $\frac{2\pi}3, 0, -\frac{2\pi}3$. Đây là điểm ở giữa tam giác.
3. Có, ma trận hoán vị đổi chỗ hai vectơ cơ sở liên hợp phần tử này thành phần tử kia. Trong một xuyến, phép liên hợp không làm thay đổi gì, nên hai phần tử chỉ liên hợp với nhau nếu chúng bằng nhau.
:::

::: answer chk:mtor-roots
1. $\Phi$ sinh ra $i\mathfrak{t}^*$ khi và chỉ khi không $H \ne 0$ nào trong $i\mathfrak{t}$ thỏa mãn $\alpha(H) = 0$ với mọi $\alpha$. Theo @eq:mtor-root-spaces, các $H$ này tạo thành $i\mathfrak{z}$. Theo @cor:gliea-center, $\mathfrak{z}$ là đại số Lie của $Z(G)$. Nó là $0$ khi và chỉ khi nhóm compact $Z(G)$ rời rạc, có nghĩa là hữu hạn.
2. Với $SU(2)$, hàm $\theta_1$ là một cơ sở của $X^*(T)$, và $\alpha = 2\theta_1$. Với $SO(3)$, cơ sở $H_1$ của $X_*(T)$ có $\alpha(H_1) = 1$ theo @ex:mtor-coroots. Vậy $\alpha$ là một cơ sở của $X^*(T)$.
3. $n_\alpha^2 = \varphi_\alpha(J^2) = \varphi_\alpha(-I)$. Đây là $-I$ với $U(2)$ và $I$ với $SO(3)$.
:::

::: answer chk:mtor-weyl-roots
1. Các gương là $\theta_1 = \theta_2$ và $\theta_1 = -\theta_2$. Chúng cắt mặt phẳng thành $4$ buồng. $W$ gồm $e$, phép đổi chỗ các góc, phép đổi chỗ cùng với việc đổi cả hai dấu, và phép đổi cả hai dấu.
2. Ba điểm. Nhóm con ổn định gồm $e$ và phép đổi chỗ hai phần tử đầu tiên.
3. Các nghiệm là $\pm2\theta_1$ và $\pm2\theta_2$, với hai đường tròn của $SU(2) \times SU(2)$. Vậy $W$ gồm $4$ phép đổi dấu của $\theta_1$ và $\theta_2$. Không gian $i\mathfrak{t}$ là $\mathbb{R}^3$, và một buồng là tích của một góc phần tư mở và một đường thẳng.
:::

::: answer chk:mtor-classical
1. Các nghiệm nhận các giá trị $e^{i\theta_1}$, $e^{i\theta_2}$, $e^{i(\theta_1 \pm \theta_2)}$ và các nghịch đảo của chúng. Với $R(\pi, 0)$, giá trị thứ hai là $1$, nên phần tử này kỳ dị. Với $R(\pi, \frac\pi2)$, các giá trị là $-1$, $i$, $-i$, $i$, nên nó chính quy.
2. Ở đây $e^\alpha$ là đơn ánh trên $T$ theo câu 2 của phần Tự kiểm tra của Mục 8.6. Vậy $U_\alpha = S_\alpha = \{I\}$ và $K_\alpha = G$. Tập kỳ dị là $\{I\}$.
3. Cả hai có số chiều $10$ và $|W| = 8$. Tâm là $\{I\}$ với $SO(5)$ và $\{\pm I\}$ với $Sp(2)$.
:::

::: answer chk:mtor-computing
1. $Q(v_1, v_2, v_3) = (v_3, v_1, v_2)$, nên $Qx = x$, và $x$ sinh ra một đường thẳng. Một vectơ riêng vuông góc với nó là $x' = \frac{1}{\sqrt2}(1, -1, 0)$. Khi đó $Qx' = \frac{1}{\sqrt2}(0, 1, -1)$ và $c = -\frac12$. Vậy $Qx' + \frac12x' = \frac{1}{2\sqrt2}(1, 1, -2)$. Độ dài của nó là $\frac{\sqrt3}2$, và $y = \frac{1}{\sqrt6}(1, 1, -2)$. Góc là $120^\circ$. Các cột $x', y, x$ của $P$ có định thức $1$.
2. Các góc trong $[0, 2\pi)$ là $\pi, \pi, 0$ với tổng $2\pi$. Vậy $k = 1$, và điểm này là $(\pi, 0, -\pi)$. Nó là trung điểm của một cạnh, nơi $\theta_3 = \theta_1 - 2\pi$.
3. Không gian null của $\operatorname{ad} X$ gồm các ma trận trong $\mathfrak{su}(3)$ với một khối cỡ $2$ và một khối cỡ $1$. Nó có số chiều $4$ và không abel. Phép kiểm tra trong bước 6 phát hiện điều này. Nghiệm $\theta_1 - \theta_2$ bằng $0$ tại $X$.
:::

## Bài tập

::: solution exr:mtor-so4
$T$ gồm các $R(\theta_1, \theta_2)$. Theo @prop:mtor-classical, $W$ có $4$ phần tử. Các ma trận cho chúng là $I$; ma trận hoán vị đổi chỗ $\mathbf{e}_1$ với $\mathbf{e}_3$ và $\mathbf{e}_2$ với $\mathbf{e}_4$; ma trận $\operatorname{diag}(1, -1, 1, -1)$, đổi cả hai dấu; và tích của hai ma trận vừa nêu. Tất cả có định thức $1$.
:::

::: solution exr:mtor-seven-cycle
Đánh số các tọa độ dọc theo chu trình. Như trong @ex:mtor-shift, các vectơ với các tọa độ $\cos(2\pi jk/7)$ và $\sin(2\pi jk/7)$ sinh ra một mặt phẳng được xoay một góc $\frac{2\pi k}7$, với $k = 1, 2, 3$. Vectơ $(1, \dots, 1)$ được giữ cố định. Vậy các góc là $\frac{360^\circ}7k$ với $k = 1, 2, 3$, tức là khoảng $51.4^\circ$, $102.9^\circ$ và $154.3^\circ$.
:::

::: solution exr:mtor-diag-i
$A = d(\frac\pi2)$ và $A^{-1} = d(-\frac\pi2)$. Theo @eq:mtor-j, có thể lấy $g = J$. Tất cả các lời giải là các phần tử của $JT$, vì $T$ là tâm hóa tử của $A$ trong $SU(2)$.
:::

::: solution exr:mtor-product-rank
Các hạng là $3$, $2$ và $3$, nên hạng là $8$. Chuẩn hóa tử của $T_1 \times T_2 \times T_3$ là tích của các chuẩn hóa tử. Vậy $|W| = 3! \cdot 2^2 2! \cdot 2^3 3! = 6 \cdot 8 \cdot 48 = 2304$.
:::

::: solution exr:mtor-independent
Cho $\lambda \in X^*(T)$ và $c = e^\lambda(t)$, nên $e^\lambda(t^n) = c^n$. Với $\lambda = 0$, mọi trung bình là $1$, và $\int_T 1 = 1$. Với $\lambda \ne 0$ ta có $c \ne 1$, vì các số độc lập. Khi đó
$$ \Big| \frac1N\sum_{n=1}^N c^n \Big| = \frac1N\Big| \frac{c(c^N - 1)}{c - 1} \Big| \le \frac{2}{N|c - 1|} \to 0 . $$
Tích phân của $e^\lambda$ cũng là $0$: chọn $s \in T$ với $e^\lambda(s) \ne 1$. Vì độ đo bất biến, $\int e^\lambda = e^\lambda(s)\int e^\lambda$. Vậy khẳng định đúng cho các tổng hữu hạn của các $e^\lambda$, và cho phần thực và phần ảo của chúng.

Các hàm thực trong số các tổng hữu hạn của các $e^\lambda$ tạo thành một đại số, vì $e^\lambda e^\mu = e^{\lambda + \mu}$. Nó chứa các hằng số và tách các điểm: hai điểm khác nhau của $U(1)^r$ khác nhau ở một tọa độ, và phần thực hoặc phần ảo của tọa độ đó khác nhau. Theo @thm:sw-stone-weierstrass, đại số này trù mật trong các hàm thực liên tục. Cho $|f - g| \le \varepsilon$ với $g$ trong đại số này. Khi đó các trung bình của $f$ và $g$ khác nhau nhiều nhất là $\varepsilon$, và các tích phân cũng vậy. Vậy các trung bình của $f$ cách $\int_T f$ nhiều nhất là $3\varepsilon$ với $N$ lớn. Với $f$ phức, lấy hai phần.

Nếu các lũy thừa của $t$ không gặp một tập mở không rỗng $U$, lấy một $f \ge 0$ liên tục, bằng $0$ ở ngoài $U$ và không đồng nhất bằng $0$. Mọi trung bình là $0$, nhưng $\int_T f > 0$. Vậy các lũy thừa trù mật.
:::

::: solution exr:mtor-powers
Theo @cor:mtor-exp-onto, $x = \exp X$ với $X \in \mathfrak{g}$. Đặt $y = \exp(\frac1kX)$. Khi đó $y^k = \exp X = x$.

Cho $y \in SL(2, \mathbb{R})$ với $y^2 = \operatorname{diag}(-2, -\frac12)$. Khi đó $y$ giao hoán với $y^2$, là ma trận có hai trị riêng khác nhau. Vậy $y$ là ma trận đường chéo với các phần tử thực, và các phần tử của $y^2$ không âm. Đây là một mâu thuẫn.
:::

::: solution exr:mtor-abelian-so3
Câu trả lời là: các nhóm $T_u$ gồm mọi phép xoay quanh một trục $u$, và các nhóm gồm $I$ và các phép xoay góc $180^\circ$ quanh ba trục vuông góc với nhau.

Cho $A$ là một nhóm con abel tối đại. *Trường hợp 1: một $a \in A$ nào đó có góc khác $0$ và $180^\circ$.* Cho $u$ là trục và $\theta$ là góc của nó, và cho $g \in A$. Vì $g$ giao hoán với $a$, nó giữ bất biến đường thẳng gồm các vectơ mà $a$ giữ cố định, nên $gu = \pm u$. Nếu $gu = -u$ thì $a = gag^{-1}$ là phép xoay góc $\theta$ quanh $-u$. Đây là $a^{-1}$, và $a \ne a^{-1}$. Vậy $gu = u$ và $g \in T_u$. Do đó $A \subseteq T_u$, và $A = T_u$ vì $A$ tối đại.

*Trường hợp 2: mọi phần tử của $A$ trừ $I$ là các phép xoay góc $180^\circ$.* Nhóm $\{I\}$ không tối đại. Cho $a \in A$ là phép xoay góc $180^\circ$ quanh $u$. Nhóm $\{I, a\}$ nằm trong $T_u$, nên nó không tối đại. Vậy $A$ chứa một phép xoay $b \ne a$ góc $180^\circ$ quanh một trục $v$. Vì $b$ giữ bất biến đường thẳng $\mathbb{R}u$ và $v \ne \pm u$, ta có $bu = -u$, nên $v$ vuông góc với $u$. Trong cơ sở $u, v, u \times v$ ta có $a = \operatorname{diag}(1, -1, -1)$ và $b = \operatorname{diag}(-1, 1, -1)$. Một phép quay giao hoán với $a$ và $b$ giữ bất biến mọi không gian riêng chung, tức là ba trục. Vậy nó là ma trận đường chéo với các phần tử $\pm1$, và $A$ nằm trong nhóm gồm bốn ma trận như vậy với định thức $1$. Nhóm này là abel, nên $A$ bằng nó.

Cả hai loại nhóm đều tối đại: với $T_u$ theo lập luận của trường hợp 1, và với nhóm bốn phần tử theo lập luận cuối cùng của trường hợp 2.
:::

::: solution exr:mtor-weyl-even
Cho $G = SO(2n + 1)$, cho $H = SO(2n)$, và cho $T$ là xuyến tối đại chung. Một phần tử của chuẩn hóa tử của $T$ trong $G$ giữ bất biến đường thẳng gồm các vectơ mà $T$ giữ cố định, tức là trục cuối cùng. Vậy nó là một ma trận khối với $h \in O(2n)$ và một phần tử $\varepsilon = \det h = \pm1$. Nó nằm trong $H$ khi và chỉ khi $\varepsilon = 1$. Với các phần tử của $T$, điều này đúng, nên $\varepsilon$ là một đồng cấu từ nhóm Weyl của $G$ vào $\{\pm1\}$. Nhóm Weyl của $H$ là hạt nhân của nó.

Một phép đổi chỗ hai mặt phẳng tọa độ là tích của hai phép đổi chỗ các vectơ cơ sở, nên $\varepsilon = 1$. Phép đổi dấu một góc được thực hiện bởi một phép phản xạ của mặt phẳng của nó, nên $\varepsilon = -1$. Vậy hạt nhân gồm các hoán vị cùng với một số chẵn phép đổi dấu. Cấp của nó là $2^{n-1}n!$.
:::

::: solution exr:mtor-trivial-weyl
Cho $G_0$ là thành phần đơn vị của $G$. Nó là một nhóm Lie compact liên thông, và $T \subseteq G_0$ là một xuyến tối đại của nó. Nhóm Weyl của nó nằm trong $N(T)/T$, nên nó tầm thường. Theo phần 3 của @thm:mtor-weyl-roots, $G_0 = T$. Thành phần đơn vị là một nhóm con chuẩn tắc của $G$. Vậy $G = N(G_0) = N(T) = T$.
:::

::: solution exr:mtor-fixed-points
Điểm $gT$ được giữ cố định khi và chỉ khi $sgT = gT$ với mọi $s \in T$. Điều này có nghĩa là $g^{-1}sg \in T$ với mọi $s$, nên $g^{-1}Tg \subseteq T$. Cả hai là các xuyến có cùng số chiều, nên chúng bằng nhau, và $g \in N(T)$. Vậy các điểm bất động là $|W|$ điểm $nT$. Với $SU(2)$ và $S^2$ như trong @ex:mtor-degree-two, $T$ xoay mặt cầu quanh trục $\mathbf{i}$. Các điểm bất động là $\mathbf{i}$ và $-\mathbf{i}$.
:::

::: solution exr:mtor-order-two
Theo @cor:mtor-classes, ta tìm các phần tử cấp $2$ trong $T$, sai khác tác động của $W$. Trong $SU(4)$, chúng là các ma trận đường chéo với các phần tử $\pm1$ khác $I$. Định thức là $1$, nên số các phần tử $-1$ là $2$ hoặc $4$. $W$ hoán vị các phần tử đường chéo. Vậy có hai lớp, lớp của $\operatorname{diag}(-1, -1, 1, 1)$ và lớp của $-I$.

Trong $SO(5)$, chúng là các $R(\theta_1, \theta_2)$ với $\theta_j \in \{0, \pi\}$, không cùng là $0$. Phép đổi chỗ các góc nằm trong $W$. Vậy có hai lớp, các lớp của $R(\pi, 0)$ và $R(\pi, \pi)$. Các phần tử của chúng lần lượt có hai và bốn trị riêng $-1$.
:::

::: solution exr:mtor-full-rank
Cho $T'$ là một xuyến tối đại của $H$. Nó là một xuyến trong $G$ có số chiều $\operatorname{rank} G$. Nó nằm trong một xuyến tối đại của $G$ có cùng số chiều, nên nó là một xuyến tối đại của $G$. Theo @cor:mtor-center, $Z(G) \subseteq T' \subseteq H$. Với $G = SU(2)$ và $H = \{I\}$, tâm $\{\pm I\}$ không nằm trong $H$.
:::

::: solution exr:mtor-hunt
*Phần 1.* Cho $T = \exp\mathfrak{t}$ (@prop:mtor-maximal), và cho $H_0 \in \mathfrak{t}$ sao cho $\exp H_0$ là một phần tử sinh tôpô của $T$. Nếu $[H_0, Y] = 0$ thì $\operatorname{Ad}(\exp H_0)Y = Y$. Vậy $\operatorname{Ad}(s)Y = Y$ với mọi $s \in T$, và $Y$ giao hoán với $\mathfrak{t}$. Vì $\mathfrak{t}$ tối đại, $Y \in \mathfrak{t}$.

*Phần 2.* Dùng một tích vô hướng mà $\operatorname{Ad}(G)$ giữ nguyên. Quỹ đạo compact, nên có một điểm gần nhất $X'$. Mọi điểm của quỹ đạo có cùng độ dài, nên $\langle X', H_0 \rangle$ là giá trị lớn nhất của $\langle \cdot, H_0 \rangle$ trên quỹ đạo. Với $Y \in \mathfrak{g}$, hàm $s \mapsto \langle \operatorname{Ad}(\exp sY)X', H_0 \rangle$ có một cực đại tại $s = 0$. Vậy đạo hàm của nó tại đó là $0$:
$$ 0 = \langle [Y, X'], H_0 \rangle = -\langle [X', Y], H_0 \rangle = \langle Y, [X', H_0] \rangle . $$
Điều này đúng với mọi $Y$, nên $[X', H_0] = 0$. Theo phần 1, $X' \in \mathfrak{t}$.

*Phần 3.* Cho $H'_0 \in \mathfrak{t}'$ như trong phần 1 với $\mathfrak{t}'$. Theo phần 2, một $g \in G$ nào đó có $\operatorname{Ad}(g)H'_0 \in \mathfrak{t}$. Vậy mỗi phần tử của $\mathfrak{t}$ giao hoán với $\operatorname{Ad}(g)H'_0$. Các phần tử giao hoán với nó tạo thành $\operatorname{Ad}(g)\mathfrak{t}'$. Do đó $\mathfrak{t} \subseteq \operatorname{Ad}(g)\mathfrak{t}'$. Không gian ở bên phải là abel và $\mathfrak{t}$ tối đại, nên chúng bằng nhau. Với $\exp$, ta được điều tương tự cho các xuyến tối đại.

Chứng minh này không dùng bậc nào. Nó không chứng minh rằng mỗi phần tử của $G$ nằm trong một xuyến. Để có điều đó, ta còn cần biết rằng $\exp$ là toàn ánh.
:::

::: solution exr:mtor-generator-fixed
*Phần 1.* Điểm $gT$ được giữ cố định khi và chỉ khi $g^{-1}tg \in T$. Khi đó mọi lũy thừa của $t$, và do đó nhóm $T$, nằm trong $gTg^{-1}$. Vậy $g \in N(T)$, và các điểm bất động là $|W|$ điểm $nT$. Đường cong $n\exp(sX)T$ với $X \in \mathfrak{m}$ được đưa đến
$$ tn\exp(sX)T = nt'\exp(sX)T = n\exp\big( s\operatorname{Ad}(t')X \big)T , \qquad t' = n^{-1}tn . $$
Vậy $df_t = \operatorname{Ad}(t')|_{\mathfrak{m}}$ trong phép đồng nhất này. Vì $t'$ là một phần tử sinh tôpô của $T$, các trị riêng không thực và đi thành từng cặp $\mu, \bar\mu$, như trong chứng minh của @thm:mtor-conjugacy. Vậy $\det(1 - df_t) = \prod|1 - \mu|^2 > 0$.

*Phần 2.* Nếu $x = hyh^{-1}$ thì $gT \mapsto hgT$ ánh xạ các điểm bất động của $f_y$ đến các điểm bất động của $f_x$. Vậy ta có thể giả sử $x \in T$. Điểm $gT$ được giữ cố định khi và chỉ khi $x \in gTg^{-1}$. Nếu $x$ chính quy, điều này có nghĩa là $gTg^{-1} = T$, và có $|W|$ điểm bất động. Nếu $x$ kỳ dị, thành phần đơn vị $K$ của $Z_G(x)$ lớn hơn $T$ (@lem:mtor-regular). Với $k \in K$ ta có $xkT = kxT = kT$. Vậy mọi điểm của $K/T$ được giữ cố định. Đây là một đa tạp có số chiều dương, nên có vô hạn điểm bất động.
:::

::: solution exr:mtor-commutator
*Không có vectơ cố định.* Tâm hữu hạn, nên $\mathfrak{z} = 0$ và các nghiệm sinh ra $i\mathfrak{t}^*$. Do đó $\alpha_1, \dots, \alpha_\ell$ là một cơ sở của $i\mathfrak{t}^*$, và các đối nghiệm $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ là một cơ sở của $i\mathfrak{t}$, vì $\alpha_j^\vee$ tỉ lệ với $H_{\alpha_j}$. Cho $wH = H$. Vì $s_{\alpha_1}$ là nghịch đảo của chính nó, $s_{\alpha_2} \cdots s_{\alpha_\ell}H = s_{\alpha_1}H$. Trừ cả hai vế cho $H$. Theo @eq:mtor-coroot, vế trái trở thành một tổ hợp của $\alpha_2^\vee, \dots, \alpha_\ell^\vee$, và vế phải trở thành $-\alpha_1(H)\alpha_1^\vee$. Các đối nghiệm độc lập, nên $\alpha_1(H) = 0$ và $s_{\alpha_2} \cdots s_{\alpha_\ell}H = H$. Ta lặp lại điều này và được $\alpha_j(H) = 0$ với mọi $j$. Vậy $H = 0$.

*Các hoán tử.* Vậy ánh xạ tuyến tính $w - 1$ khả nghịch trên $i\mathfrak{t}$, và cũng trên $\mathfrak{t}$. Cho $t = \exp Z$ với $Z \in \mathfrak{t}$. Có một $Y \in \mathfrak{t}$ với $wY - Y = Z$. Cho $w = nT$. Khi đó
$$ t = \exp(wY)\exp(-Y) = n\exp(Y)n^{-1}\exp(Y)^{-1} . $$
Vậy mỗi phần tử của $T$ là một hoán tử. Một liên hợp của một hoán tử là một hoán tử, và theo @thm:mtor-conjugacy, các liên hợp của $T$ lấp đầy $G$.
:::

::: solution exr:mtor-maximal-rank
Cho $H$ là một nhóm con như vậy. Một xuyến tối đại của $H$ là một xuyến tối đại của $G$, như trong @exr:mtor-full-rank. Sau một phép liên hợp, nó là xuyến $T$ của @ex:mtor-classical-tori. Đại số Lie phức hóa của $H$ chứa $\mathfrak{t}_{\mathbb{C}}$, và $\operatorname{Ad}(T)$ giữ nó bất biến. Vậy nó là tổng của $\mathfrak{t}_{\mathbb{C}}$ và của các $\mathfrak{g}_\alpha$ với $\alpha$ trong một tập $\Psi \subseteq \Phi$. Nó bất biến dưới $\sigma$, nên $\Psi = -\Psi$. Nếu $\alpha, \beta \in \Psi$ và $\alpha + \beta \in \Phi$ thì $\alpha + \beta \in \Psi$, vì $[\mathfrak{g}_\alpha, \mathfrak{g}_\beta] = \mathfrak{g}_{\alpha + \beta}$ (@prop:rtsp-string, @prop:mtor-roots-a9). Nhóm liên thông $H$ được xác định bởi đại số Lie của nó, và do đó bởi $\Psi$.

*$SU(n)$.* Viết $j \sim k$ nếu $j = k$ hoặc $\theta_j - \theta_k \in \Psi$. Theo hai tính chất của $\Psi$, đây là một quan hệ tương đương. Sau một hoán vị các tọa độ, các lớp là các khoảng có độ dài $n_1, \dots, n_m$. Vậy đại số Lie của $H$ gồm các ma trận trong $\mathfrak{su}(n)$ với các khối có các cỡ này. Nhóm $S(U(n_1) \times \dots \times U(n_m))$ các ma trận khối với định thức $1$ có đại số Lie này. Nó liên thông, vì mỗi phần tử của nó liên hợp trong nó với một phần tử của $T$. Vậy $H$ là nhóm này. Với $m = 1$, nó là $SU(n)$, và với $m = n$, nó là $T$.

*$Sp(2)$.* Các nghiệm là các nghiệm ngắn $\pm\theta_1 \pm \theta_2$ và các nghiệm dài $\pm2\theta_1$, $\pm2\theta_2$. Trước hết cho $\Psi$ không có nghiệm ngắn nào. Khi đó $\Psi$ rỗng, hoặc nó có một cặp nghiệm dài, hoặc cả hai cặp. Ta có thể đổi chỗ các góc, nên trong trường hợp thứ hai, nó là $\pm2\theta_1$. Bây giờ cho $\Psi$ có một nghiệm ngắn. Sau khi đổi dấu $\theta_2$, nếu cần, đó là $\pm(\theta_1 - \theta_2)$. Nếu $\Psi$ cũng chứa $\theta_1 + \theta_2$ thì các tổng và hiệu $2\theta_1$ và $2\theta_2$ nằm trong $\Psi$, nên $\Psi = \Phi$. Nếu nó chứa $2\theta_2$ hoặc $2\theta_1$ thì nó chứa $(\theta_1 - \theta_2) + 2\theta_2 = 2\theta_1 - (\theta_1 - \theta_2) = \theta_1 + \theta_2$, và lại có $\Psi = \Phi$. Vậy sai khác phép liên hợp có nhiều nhất năm nhóm, và tất cả đều tồn tại:

| $\Psi$ | $H$ | $\dim H$ |
| --- | --- | --- |
| rỗng | $T = U(1) \times U(1)$ | $2$ |
| $\pm2\theta_1$ | $Sp(1) \times U(1)$ | $4$ |
| $\pm2\theta_1, \pm2\theta_2$ | $Sp(1) \times Sp(1)$ | $6$ |
| $\pm(\theta_1 - \theta_2)$ | $U(2)$, các ma trận với các phần tử phức | $4$ |
| $\Phi$ | $Sp(2)$ | $10$ |

Hai nhóm có số chiều $4$ không đẳng cấu. Tâm của $Sp(1) \times U(1)$ là $\{\pm1\} \times U(1)$, không liên thông, và tâm của $U(2)$ là một đường tròn.
:::

::: solution exr:mtor-random-angles
Phép kiểm thử `TestRandomAngles` của `examples/G12/tori` làm việc này với `haar.RandomOrthogonal` và `TorusForm`. Với một hạt giống cố định, các góc trung bình là $151.76^\circ$ và $68.89^\circ$. Để kiểm tra chương trình, ta dùng vết $1 + 2\cos\theta_1 + 2\cos\theta_2$. Trung bình của nó là $-0.0013$, và trung bình của bình phương của nó là $0.9982$. Theo lý thuyết của Chương 7, các giá trị chính xác là $0$ và $1$, vì $\mathbb{C}^5$ là một biểu diễn bất khả quy.

Có ít điểm gần các cạnh $\theta_2 = 0$ và $\theta_1 = \theta_2$. Chỉ $33$ trong $10{,}000$ điểm có $\theta_2 < 10^\circ$ hoặc $\theta_1 - \theta_2 < 10^\circ$. Dải này chiếm $1 - (\frac89)^2 \approx 21.0\,\%$ diện tích của tam giác. Trên hai cạnh này, $e^{\theta_2}$ hoặc $e^{\theta_1 - \theta_2}$ là $1$, nên các điểm của chúng là các lớp kỳ dị. Theo @prop:mtor-singular-codimension, tập kỳ dị có đối chiều $3$ trong $G$. Vậy ta dự đoán rằng các phần tử cách nó một khoảng dưới $\varepsilon$ có độ đo cỡ $\varepsilon^3$, chứ không phải cỡ $\varepsilon$.

Cạnh thứ ba $\theta_1 = \pi$ không thuộc loại này. Ở đó $e^{\theta_1} = -1$, và các điểm trong của cạnh là chính quy. Có những điểm nằm rất gần cạnh này. Chương 9 tìm mật độ chính xác. Nó là một hằng số nhân với $(\cos\theta_1 - \cos\theta_2)^2(1 - \cos\theta_1)(1 - \cos\theta_2)$.
:::

::: solution exr:mtor-lean
Cho $t = gsg^{-1}$, và cho $C$ là tâm hóa tử của $s$ trong $G$. Vì $P$ là abel và chứa $s$ và $t$, cả $P$ và $g^{-1}Pg$ nằm trong $C$. Chúng là các nhóm con Sylow của $G$, nên chúng là các nhóm con Sylow của $C$. Theo định lý Sylow trong $C$, có một $h \in C$ với $h(g^{-1}Pg)h^{-1} = P$. Đặt $n = gh^{-1}$. Khi đó $nPn^{-1} = P$ và $nsn^{-1} = gsg^{-1} = t$. Trong @prop:mtor-conjugate-in-t, các xuyến tối đại đóng vai trò của các nhóm con Sylow, và @thm:mtor-conjugacy đóng vai trò của định lý Sylow.

Mathlib có kết quả này dưới dạng một bổ đề, với $g^{-1}sg$ thay cho $gsg^{-1}$.

```lean
import Mathlib.GroupTheory.Transfer

example {G : Type*} [Group G] [Finite G] {p : ℕ} [Fact p.Prime] (P : Sylow p G)
    (hP : ∀ a ∈ P, ∀ b ∈ P, a * b = b * a) (s t g : G) (hs : s ∈ P) (ht : t ∈ P)
    (h : t = g * s * g⁻¹) :
    ∃ n ∈ Subgroup.normalizer (P : Set G), t = n * s * n⁻¹ := by
  have hC : IsMulCommutative (P : Subgroup G) :=
    ⟨⟨fun a b => Subtype.ext (hP a a.2 b b.2)⟩⟩
  obtain ⟨n, hn, e⟩ := P.conj_eq_normalizer_conj_of_mem s g⁻¹ hs (by simpa [← h] using ht)
  exact ⟨n⁻¹, inv_mem hn, by simpa [h] using e⟩
```
:::
