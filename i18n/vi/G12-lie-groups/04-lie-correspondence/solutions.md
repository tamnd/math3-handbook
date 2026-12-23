---
title: "Lời giải"
source: content/G12-lie-groups/04-lie-correspondence/solutions.md
source_hash: "0ff5e29d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcor-opening
1. Quaternion là $\cos(\theta/2) + \sin(\theta/2)\mathbf{n}$. Với $\theta = 6\pi$, nó là $\cos 3\pi = -1$. Một số lẻ các vòng xoay đầy đủ kết thúc tại $-1$.
2. Chỉ có đồng cấu $q \mapsto I$. Nó có vi phân $0$, và $SU(2)$ liên thông, nên không có đồng cấu nào khác.
3. Với các số nguyên $c$. Một đồng cấu có vi phân này đưa $e^{ix}$ đến $e^{icx}$. Với $x = 2\pi$, điều này cho $e^{2\pi ic} = 1$, nên $c \in \mathbb{Z}$. Đảo lại, $z \mapsto z^c$ là một đồng cấu với mỗi số nguyên $c$.
:::

::: answer chk:lcor-subgroups
1. Nhóm $SL(n, \mathbb{R})$. Nó là một nhóm con Lie liên thông (@prop:gliea-connected) có đại số $\mathfrak{sl}(n, \mathbb{R})$, và theo phần 2 của @thm:lcor-subgroup chỉ có một nhóm như vậy.
2. $H_1 \subseteq H_2$, vì $\exp \mathfrak{h}_1 \subseteq \exp \mathfrak{h}_2$. Ánh xạ mũ của $H_2$ là thu hẹp của $\exp$. Vậy $H_1$ cũng là nhóm con Lie liên thông của $H_2$ có đại số $\mathfrak{h}_1$.
3. Trong bước 1, ở đó $X * Y$ là một chuỗi các móc của $X$ và $Y$ nên nằm trong $\mathfrak{h}$. Các ánh xạ chuyển và tích dùng điều này. Bước 4 dùng nó lần nữa cho $\operatorname{Ad}(\exp Z)\mathfrak{h} = \mathfrak{h}$.
:::

::: answer chk:lcor-universal-cover
1. Nhóm ấy là $\mathbb{R}^n$ với phép chiếu $\mathbb{R}^n \to \mathbb{R}^n/\mathbb{Z}^n$, và hạt nhân là $\mathbb{Z}^n$.
2. Nhóm phải liên thông. Phủ phổ dụng của G5 tồn tại cho các không gian liên thông đường. Chứng minh cũng dùng việc phủ liên thông mỗi khi nó so sánh hai phép nâng.
3. Không. Không gian ấy có kiểu đồng luân của hình số tám, và nhóm cơ bản của hình số tám không giao hoán (@ex:svk-figure-eight). Theo @prop:lcor-pi1-abelian, điều này không thể xảy ra với một nhóm Lie.
:::

::: answer chk:lcor-integrate
1. Chỉ có đồng cấu tầm thường. Vi phân $\varphi$ thỏa mãn $\varphi([X, Y]) = [\varphi(X), \varphi(Y)] = 0$, vì $\mathfrak{h}$ giao hoán. Vì $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$, ta có $\varphi = 0$.
2. Cho $G = H = \mathbb{R}/\mathbb{Z}$ và $\varphi(x) = \sqrt2 \, x$. Khi đó $K$ là đường thẳng có hệ số góc $\sqrt2$ qua $(0, 0)$ trên xuyến $G \times H$. Nó trù mật và không đóng.
3. Vận tốc trái của $\gamma$ là $2\pi i$. Vậy $h^{-1}h' = 2\pi ic$ và $h(t) = e^{2\pi ict}$. Vòng $\gamma$ sinh ra $\pi_1(U(1))$. Do đó $\varphi$ tích phân được đúng khi $h(1) = e^{2\pi ic} = 1$, tức là $c \in \mathbb{Z}$.
:::

::: answer chk:lcor-third
1. Nhóm đơn liên là $\mathbb{R}$. Các nhóm con rời rạc của nó là $a\mathbb{Z}$ với $a \ge 0$, và $x \mapsto x/a$ đưa $a\mathbb{Z}$ đến $\mathbb{Z}$ với $a > 0$. Vậy các nhóm là $\mathbb{R}$ và $\mathbb{R}/\mathbb{Z} \cong U(1)$.
2. Ở $[\mathfrak{g}, \mathfrak{g}] \ne \mathfrak{g}$, điều này cho iđêan $\mathfrak{n}$ có đối chiều $1$. Iđêan này lại giải được, nên phép quy nạp có thể tiếp tục.
3. Có. Hạt nhân của $\operatorname{Ad} \colon G \to GL(\mathfrak{g})$ là tâm của nhóm liên thông $G$ (@cor:gliea-center). Vậy $\operatorname{Ad}$ là đơn ánh, và $G$ đẳng cấu với một nhóm con Lie của $GL(\mathfrak{g})$.
:::

::: answer chk:lcor-spin
1. Các phần tử là $(i, i)$ và $(-i, -i)$. Ánh xạ giữ $1$ và $i$ cố định. Nó đưa $j$ đến $ij\bar i = -iji = -j$, và $k$ đến $-k$.
2. Không. Cả hai có đại số $\mathfrak{so}(4)$, và @ex:lcor-so4-groups cho thấy chúng không đẳng cấu với nhau.
3. Hai ma trận $\operatorname{diag}(e, e^{-1})$ và $-\operatorname{diag}(e, e^{-1})$.
:::

::: answer chk:lcor-not-matrix
1. Tính đơn liên của nó. Chỉ vì lý do này mà $\varphi_{\mathbb{C}}$ tích phân được.
2. Có. Nó là $SU(n) \times \mathbb{R}$ theo @ex:lcor-un-cover. Cặp $(A, t)$ được đưa đến ma trận khối với các khối $A$ và $\begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$.
3. Có. Đại số ấy là $\mathfrak{sl}(2, \mathbb{R})$, vốn gồm các ma trận.
:::

::: answer chk:lcor-unitary-trick
1. Hai bước đi từ đại số đến nhóm: từ $\mathfrak{su}(n)$ đến $SU(n)$, và từ $\mathfrak{sl}(n, \mathbb{C})$ đến $SL(n, \mathbb{C})$. Các bước khác chỉ cần các nhóm liên thông.
2. Có. Cho $F$ là một biểu diễn liên tục của $U(1)$ với $dF(i) = iB$. Khi đó $e^{2\pi iB} = I$, nên $B$ chéo hóa được với các trị riêng nguyên. Vậy $F$ là một tổng của các ánh xạ $z \mapsto z^k$ với $k \in \mathbb{Z}$, và chúng mở rộng được lên $\mathbb{C}^\times$. Mở rộng là duy nhất, vì vi phân của nó tuyến tính phức. Với các đại số, khẳng định sai: $ix \mapsto icx$ tích phân được chỉ khi $c \in \mathbb{Z}$.
3. $V_0$, $V_2$ và $V_4$, có các số chiều $1$, $3$ và $5$.
:::

::: answer chk:lcor-computing
1. Tại $\cos 540° + \sin 540° \, \mathbf{n} = -1$, vì đây là ba vòng xoay đầy đủ.
2. Vectơ $(a + d, c - b)$ là $(2, -2)$. Vậy $\theta = -45°$.
3. Nó là $0$. Với một $g$ đối xứng xác định dương, ta có $g = R(0)g$, nên $\theta = 0$ mọi lúc.
:::

## Bài tập

::: solution exr:lcor-so3-groups
Nhóm đơn liên là $SU(2)$, và tâm của nó là $\{1, -1\}$ (@ex:gliea-center-sun). Nhóm này có hai nhóm con $\{1\}$ và $\{1, -1\}$. Theo @cor:lcor-equivalence, các nhóm là $SU(2)$ và $SU(2)/\{1, -1\} \cong SO(3)$. Chúng không đẳng cấu với nhau, vì các nhóm cơ bản của chúng có một và hai phần tử.
:::

::: solution exr:lcor-spin4-kernel
Hai cặp cho cùng một ánh xạ đúng khi chúng sai khác nhân tử $(1, 1)$ hoặc $(-1, -1)$. Vậy chỉ cần tìm một cặp cho mỗi ánh xạ.

Cặp $(1, -1)$ cho $x \mapsto -x$, và $(-1, 1)$ cũng vậy. Vì $\overline{(\bar p)} = p$, cặp $(\bar p, \bar p)$ cho $x \mapsto \bar pxp$, và $(-\bar p, -\bar p)$ cũng vậy. Cặp $(p, q)$ giữ $1$ cố định đúng khi $p\bar q = 1$, tức là $p = q$.
:::

::: solution exr:lcor-abelian-groups
Nhóm đơn liên là $\mathbb{R}^n$ với phép cộng. Nó là tâm của chính nó. Một nhóm con rời rạc là $\Gamma = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_k$ với các vectơ độc lập tuyến tính (@lem:gexp-discrete). Một tự đẳng cấu tuyến tính của $\mathbb{R}^n$ đưa $v_1, \dots, v_k$ đến $k$ vectơ đầu tiên của cơ sở chính tắc. Vậy theo @cor:lcor-equivalence, nhóm đẳng cấu với $\mathbb{R}^n/(\mathbb{Z}^k \times \{0\}) = (\mathbb{R}/\mathbb{Z})^k \times \mathbb{R}^{n - k}$, với $0 \le k \le n$. Một nhóm liên thông giao hoán có đại số giao hoán, nên đây là mọi nhóm cần tìm.

Chúng không đẳng cấu với nhau khi $k$ khác nhau, vì nhóm cơ bản là $\mathbb{Z}^k$. Đây lại là @thm:gexp-abelian.
:::

::: solution exr:lcor-not-product
Lấy $K = \{(q, q) : q \in SU(2)\}$. Nó đóng, vì nó là tập hợp mà ở đó hai tọa độ bằng nhau. Nó liên thông vì là ảnh của $SU(2)$. Nếu $K = H_1 \times H_2$ thì $H_1$ và $H_2$ là ảnh của $K$ dưới hai phép chiếu, nên cả hai là $SU(2)$. Nhưng $(1, -1) \notin K$. Đại số Lie là $\{(X, X) : X \in \mathfrak{su}(2)\}$.
:::

::: solution exr:lcor-so3-su2
Cho $F \colon SO(3) \to SU(2)$ là một đồng cấu. Hạt nhân của $dF_I$ là một iđêan của $\mathfrak{so}(3)$, và đại số này đơn. Nếu hạt nhân là cả $\mathfrak{so}(3)$ thì $dF_I = 0$ và $F$ tầm thường, vì $SO(3)$ liên thông.

Giả sử hạt nhân là $0$. Khi đó $dF_I$ là song ánh, vì cả hai số chiều là $3$. Nhóm $SU(2)$ đơn liên, nên $F$ là một đẳng cấu theo @lem:lcor-covering-hom. Điều này sai, vì $\pi_1(SO(3))$ có hai phần tử.
:::

::: solution exr:lcor-heisenberg-groups
Đa tạp của $\mathrm{Heis}$ là $\mathbb{R}^3$, nên $\mathrm{Heis}$ là nhóm đơn liên. Theo @eq:gliea-heisenberg, các phần tử $(x, y, z)$ và $(x', y', z')$ giao hoán đúng khi $xy' = x'y$. Vậy tâm là $\{(0, 0, z)\} \cong \mathbb{R}$. Các nhóm con rời rạc của nó là $\{0\}$ và $\Gamma_c = \{(0, 0, cm) : m \in \mathbb{Z}\}$ với $c > 0$ (@lem:gexp-discrete).

Với $s \ne 0$, ánh xạ $(x, y, z) \mapsto (x, sy, sz)$ là một tự đẳng cấu của $\mathrm{Heis}$, vì $s(z + z' + xy') = sz + sz' + x(sy')$. Với $s = 1/c$, nó đưa $\Gamma_c$ đến $\Gamma_1$. Vậy theo @cor:lcor-equivalence, có hai nhóm sai khác một đẳng cấu, $\mathrm{Heis}$ và $\mathrm{Heis}/\Gamma_1$. Các nhóm cơ bản của chúng là nhóm tầm thường và $\mathbb{Z}$.
:::

::: solution exr:lcor-derivation
Cho $\alpha_t(x, y, z) = (e^tx, e^{-t}y, z)$. Đây là một đồng cấu, vì $(e^tx)(e^{-t}y') = xy'$, và $\alpha_{-t}$ là nghịch đảo của nó. Vi phân của nó tại $e$ có ma trận $\operatorname{diag}(e^t, e^{-t}, 1) = e^{tD}$. Vì $\mathrm{Heis}$ liên thông, không có tự đẳng cấu nào khác có vi phân này.

Trong $\mathrm{Heis} \rtimes \mathbb{R}$, cho $(h, s)$ nằm trong tâm. Nó giao hoán với $(e, s')$ đúng khi $\alpha_{s'}(h) = h$. Với mọi $s'$, điều này cho $h = (0, 0, z)$. Khi đó $h$ nằm trong tâm của $\mathrm{Heis}$, và $(h, s)$ giao hoán với $(h', 0)$ đúng khi $\alpha_s(h') = h'$. Với mọi $h'$, điều này cho $s = 0$. Vậy tâm là $\{((0, 0, z), 0) : z \in \mathbb{R}\} \cong \mathbb{R}$.
:::

::: solution exr:lcor-light-cone
1\. Một ma trận $X$ với $X^* = X$, $\det X = 0$ và $\operatorname{tr} X > 0$ có các trị riêng $0$ và $\lambda = \operatorname{tr} X > 0$. Cho $u$ là một vectơ riêng đơn vị ứng với $\lambda$. Khi đó $X = \lambda uu^* = vv^*$ với $v = \sqrt\lambda \, u$. Đảo lại, $vv^*$ có hạng $1$ và vết $|v|^2 > 0$. Nếu $vv^* = ww^*$ thì các ảnh bằng nhau, nên $w = cv$, và $|c|^2vv^* = vv^*$ cho $|c| = 1$. Đảo lại, $w = cv$ với $|c| = 1$ cho $ww^* = vv^*$.

2\. Một đường thẳng ánh sáng chứa đúng một trong hai ma trận $X$ và $-X$ có vết dương, vì vết của $X \ne 0$ là trị riêng khác không của nó. Vậy các đường thẳng ánh sáng tương ứng với các đường thẳng phức $\mathbb{C}v$ trong $\mathbb{C}^2$, và các đường này tương ứng với các số $\zeta = v_1/v_2$. Ta có $A(vv^*)A^* = (Av)(Av)^*$. Vậy với $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, tác động là
$$ \zeta \mapsto \frac{a\zeta + b}{c\zeta + d} , \qquad \infty \mapsto \frac{a}{c} , $$
ở đó một phân số có mẫu số $0$ là $\infty$.

3\. Một phần tử $A$ của hạt nhân giữ mỗi đường thẳng ánh sáng cố định, nên nó biến mỗi đường thẳng phức trong $\mathbb{C}^2$ thành chính nó. Do đó $A = cI$, và $c^2 = \det A = 1$. Cả $I$ và $-I$ đều nằm trong hạt nhân.
:::

::: solution exr:lcor-wedge
1\. Các phần tử bậc $2$ thỏa mãn $\omega \wedge \eta = \eta \wedge \omega$, nên $B$ đối xứng. Cho $e_{ij} = e_i \wedge e_j$. Khi đó
$$ B(e_{12}, e_{34}) = 1 , \quad B(e_{13}, e_{24}) = -1 , \quad B(e_{14}, e_{23}) = 1 , $$
và mọi tích khác của hai phần tử cơ sở khác nhau, cũng như mọi $B(e_{ij}, e_{ij})$, đều là $0$. Vậy $B$ không suy biến. Một ma trận $A$ tác động lên $\Lambda^4\mathbb{C}^4$ bởi $\det A$. Vậy $B(A\omega, A\eta) = \det A \cdot B(\omega, \eta)$, và $SL(4, \mathbb{C})$ giữ nguyên $B$.

2\. Trên không gian thực $\Lambda^2\mathbb{R}^4$, mỗi cặp trong ba cặp sinh ra một mặt phẳng mà trên đó $B$ có một dấu cộng và một dấu trừ: lấy $e_{12} \pm e_{34}$, và tương tự. Vậy $B$ có ký số $(3, 3)$. Nhóm $SL(4, \mathbb{R})$ liên thông, nên nó được ánh xạ vào $SO(3, 3)_0$. Nếu $A$ tác động như ánh xạ đồng nhất thì $(Au) \wedge (Av) = u \wedge v$ với mọi $u$ và $v$. Vậy $A$ biến mỗi mặt phẳng thành chính nó, và biến mỗi đường thẳng thành chính nó vì đường thẳng là giao của hai mặt phẳng. Do đó $A = cI$, và $c^2 = 1$. Vậy hạt nhân là $\{I, -I\}$, và vi phân là đơn ánh (@prop:gliea-constant-rank). Cả hai số chiều là $15$. Theo @lem:lcor-covering-hom, ánh xạ là toàn ánh.
:::

::: solution exr:lcor-un-characters
Đại số $\mathfrak{u}(1)$ giao hoán, nên $\varphi$ bằng $0$ trên mọi móc. Ta chứng minh rằng $\varphi$ bằng $0$ trên $\mathfrak{su}(n)$. Với $n = 1$, đại số này là $0$. Với $n \ge 2$, đại số $\mathfrak{sl}(n, \mathbb{C})$ nửa đơn (@ex:kill-semisimple), nên các móc của nó sinh ra nó như một không gian vectơ (@cor:kill-ideals). Nó là $\mathfrak{su}(n) + i \, \mathfrak{su}(n)$ (@eq:gliea-skew-hermitian), và các móc của nó nằm trong tổng của $[\mathfrak{su}(n), \mathfrak{su}(n)]$ và $i[\mathfrak{su}(n), \mathfrak{su}(n)]$. Vậy $\mathfrak{su}(n) = [\mathfrak{su}(n), \mathfrak{su}(n)]$, và $\varphi$ bằng $0$ ở đó. Vết ánh xạ $\mathfrak{u}(n)$ lên $i\mathbb{R}$ với hạt nhân $\mathfrak{su}(n)$. Do đó $\varphi = c \operatorname{tr}$ với $c \in \mathbb{R}$, và mỗi ánh xạ như vậy là một đồng cấu.

Vòng $\gamma(t) = \operatorname{diag}(e^{2\pi it}, 1, \dots, 1)$ là $\exp(tX)$ với $X = \operatorname{diag}(2\pi i, 0, \dots, 0)$. Nếu $F$ là một đồng cấu có vi phân $\varphi$ thì $F(\gamma(t)) = e^{t\varphi(X)} = e^{2\pi ict}$. Với $t = 1$ ta được $e^{2\pi ic} = 1$. Vậy $\varphi$ tích phân được trên vòng đúng khi $c \in \mathbb{Z}$, và đây là điều kiện cần. Nó cũng là điều kiện đủ: với $c \in \mathbb{Z}$, đồng cấu $F(A) = (\det A)^c$ có vi phân $c \operatorname{tr}$. Vậy các đồng cấu $U(n) \to U(1)$ là các lũy thừa $\det^c$ với $c \in \mathbb{Z}$.
:::

::: solution exr:lcor-su2-gl2r
Cho $F$ là một đồng cấu liên tục. Nó trơn (@thm:gexp-continuous-smooth). Cho $\varphi \colon \mathfrak{su}(2) \to \mathfrak{gl}(2, \mathbb{R})$ là vi phân của nó. Vì $\mathfrak{su}(2)$ đơn, các móc sinh ra nó như một không gian vectơ, và $\ker \varphi$ là $0$ hoặc là cả $\mathfrak{su}(2)$. Vết của một hoán tử là $0$, nên ảnh của $\varphi$ nằm trong $\mathfrak{sl}(2, \mathbb{R})$. Nếu $\ker \varphi = 0$ thì $\varphi$ là một đẳng cấu từ $\mathfrak{su}(2)$ đến $\mathfrak{sl}(2, \mathbb{R})$, vì cả hai số chiều là $3$. Điều này mâu thuẫn với @prop:gliea-two-real-forms. Vậy $\varphi = 0$, và $F$ tầm thường vì $SU(2)$ liên thông.
:::

::: solution exr:lcor-center-sl2
Đồng nhất đại số của $\widetilde G$ với $\mathfrak{sl}(2, \mathbb{R})$ qua $dp$. Khi đó $\operatorname{Ad}(x) = \operatorname{Ad}(p(x))$ với $x \in \widetilde G$, vì $p \circ C_x = C_{p(x)} \circ p$. Tâm của một nhóm liên thông là hạt nhân của $\operatorname{Ad}$ (@cor:gliea-center). Vậy $Z(\widetilde G) = p^{-1}(Z(SL(2, \mathbb{R})))$. Một ma trận giao hoán với cả $SL(2, \mathbb{R})$ thì giao hoán với $\operatorname{diag}(2, \frac12)$ và với $R(\pi/2)$. Vậy nó là $cI$, và $c^2 = 1$. Do đó $Z(\widetilde G) = p^{-1}(\{I, -I\})$.

Cho $r \colon \mathbb{R} \to \widetilde G$ là phép nâng của $\theta \mapsto R(\theta)$ với $r(0) = \tilde e$. Nó là một đồng cấu, là tích phân của cùng ánh xạ giữa các đại số. Theo Mục 4.7, hạt nhân của $p$ là một nhóm cyclic vô hạn với phần tử sinh $r(2\pi)$. Vì $p(r(\pi)) = -I$, tập $p^{-1}(-I)$ là $r(\pi)\ker p$. Vậy $Z(\widetilde G) = \ker p \cup r(\pi)\ker p$, và $r(\pi)^2 = r(2\pi)$. Do đó $r(\pi)$ sinh ra $Z(\widetilde G)$. Nó có cấp vô hạn, vì bình phương của nó có cấp vô hạn. Nhóm con $\ker p$ gồm các lũy thừa chẵn, nên chỉ số của nó là $2$.
:::

::: solution exr:lcor-automorphisms
*Nhóm $\operatorname{Aut}(\mathfrak{g})$.* Đây là tập các $a \in GL(\mathfrak{g})$ với $a[X, Y] = [aX, aY]$ với mọi $X$ và $Y$, nên nó là một nhóm con đóng. Theo @thm:gsub-closed-subgroup, nó là một nhóm Lie, và đại số của nó gồm các $D \in \mathfrak{gl}(\mathfrak{g})$ với $e^{tD} \in \operatorname{Aut}(\mathfrak{g})$ với mọi $t$. Nếu $D$ là một ánh xạ như vậy thì đạo hàm của $e^{tD}[X, Y] = [e^{tD}X, e^{tD}Y]$ tại $t = 0$ cho thấy $D$ là một phép suy dẫn. Đảo lại, với một phép suy dẫn $D$, mỗi $e^{tD}$ là một tự đẳng cấu, theo bước 1 của chứng minh của @lem:lcor-semidirect. Vậy đại số ấy là $\operatorname{Der}(\mathfrak{g})$.

*Nhóm $\operatorname{Aut}(G)$.* Theo phần 3 của @cor:lcor-equivalence, ánh xạ $f \mapsto df_e$ là một đẳng cấu nhóm từ $\operatorname{Aut}(G)$ đến $\operatorname{Aut}(\mathfrak{g})$. Ta cho $\operatorname{Aut}(G)$ cấu trúc trơn mà với nó ánh xạ này là một đẳng cấu giữa các nhóm Lie. Khi đó $df_e$ là một hàm trơn của $f$. Bước 3 của chứng minh của @lem:lcor-semidirect, với $\operatorname{Aut}(G)$ thay cho $H$ và $G$ thay cho $N$, cho thấy $(f, g) \mapsto f(g)$ trơn. Bước ấy chỉ dùng việc $a_h$ là một hàm trơn của $h$ và $N$ liên thông.
:::

::: solution exr:lcor-ideal-closed
Thương $\mathfrak{g}/\mathfrak{n}$ là một đại số Lie. Theo @thm:lcor-lie-third, có một nhóm đơn liên $Q$ có đại số này. Với một thương tổng quát, điều này dùng định lý Ado. Theo @thm:lcor-integrate, phép chiếu $\mathfrak{g} \to \mathfrak{g}/\mathfrak{n}$ tích phân được thành một đồng cấu $F \colon G \to Q$. Hạt nhân của $F$ là một nhóm con chuẩn tắc đóng có đại số $\mathfrak{n}$ (@prop:gliea-constant-rank). Cho $N$ là thành phần đơn vị của $\ker F$. Nó đóng trong $\ker F$ nên đóng trong $G$. Nó là một nhóm con Lie liên thông của $G$ có đại số $\mathfrak{n}$. Vậy nó là nhóm con của @thm:lcor-subgroup. Phép liên hợp với $g \in G$ là một phép đồng phôi của $\ker F$ giữ $e$ cố định, nên nó biến $N$ thành chính nó, và $N$ chuẩn tắc.

Trong xuyến $\mathbb{R}^2/\mathbb{Z}^2$, mỗi không gian con của đại số là một iđêan. Đường thẳng $\mathbb{R}(1, \sqrt2)$ cho một nhóm con trù mật, và nhóm con này không đóng.
:::

::: solution exr:lcor-heisenberg-not-matrix
Nhóm $\mathrm{Heis}$ là một nhóm các ma trận theo @eq:gliea-heisenberg. Như trong @exr:lcor-heisenberg-groups, cho $\Gamma = \{(0, 0, cm) : m \in \mathbb{Z}\}$ với $c > 0$. Cho $F \colon \mathrm{Heis}/\Gamma \to GL(n, \mathbb{C})$ là một đồng cấu. Ta chứng minh rằng $F$ không phải là đơn ánh. Chứng minh không cần $F$ liên tục.

Lấy một số nguyên tố $p > n$, và cho $u$ là lớp của $(0, 0, c/p)$. Nó nằm trong tâm, và $u^p$ là phần tử đơn vị. Nó cũng là hoán tử $xyx^{-1}y^{-1}$ của các lớp $x$ của $(1, 0, 0)$ và $y$ của $(0, c/p, 0)$.

Giả sử $F(u) \ne I$. Vì $F(u)^p = I$, ma trận $F(u)$ chéo hóa được, và nó có một trị riêng $\zeta \ne 1$ với $\zeta^p = 1$. Cho $W$ là không gian riêng của trị riêng này. Các ma trận $F(x)$ và $F(y)$ giao hoán với $F(u)$, nên chúng biến $W$ thành chính nó. Trên $W$, hoán tử của $F(x)$ và $F(y)$ có định thức $1$. Nó cũng là $\zeta I$, có định thức $\zeta^{\dim W}$. Vậy $\zeta^{\dim W} = 1$, và $p$ chia hết $\dim W$. Nhưng $1 \le \dim W \le n < p$, mâu thuẫn.

Vậy $F(u) = I$. Lớp $u$ không phải là phần tử đơn vị, vì $0 < c/p < c$. Do đó $F$ không phải là đơn ánh.
:::

::: solution exr:lcor-solvable-subgroups
Ta dùng quy nạp theo $\dim G$. Với số chiều $0$, không có gì phải chứng minh. Cho $\dim G \ge 1$, cho $\mathfrak{h}$ là một đại số con của $\mathfrak{g}$, và cho $H$ là nhóm con Lie liên thông của nó.

*Nhóm $G$.* Như trong trường hợp 2 của chứng minh của @thm:lcor-lie-third, cho $\mathfrak{n}$ là một iđêan có đối chiều $1$ chứa $[\mathfrak{g}, \mathfrak{g}]$. Cho $N$ là nhóm đơn liên có đại số $\mathfrak{n}$. Nhóm đơn liên là duy nhất, nên ta có thể lấy $G = N \rtimes \mathbb{R}$. Tập $N = \{(n, 0)\}$ đóng trong $G$, và đại số của nó giải được.

*Trường hợp 1: $\mathfrak{h} \subseteq \mathfrak{n}$.* Khi đó $H$ là một nhóm con Lie liên thông của $N$. Theo quy nạp, nó đóng trong $N$ và đơn liên.

*Trường hợp 2: $\mathfrak{h}$ không nằm trong $\mathfrak{n}$.* Chọn $y \in \mathfrak{h}$ có thành phần trong $\mathbb{R}$ là $1$, và cho $\mathfrak{h}' = \mathfrak{h} \cap \mathfrak{n}$. Khi đó $\mathfrak{h} = \mathfrak{h}' \oplus \mathbb{R}y$, và $\mathfrak{h}'$ là một iđêan của $\mathfrak{h}$. Cho $H'$ là nhóm con Lie liên thông của $N$ có đại số $\mathfrak{h}'$. Theo quy nạp, nó đóng trong $N$ và đơn liên. Nói riêng, nó là một đa tạp con nhúng (@prop:gsub-embedded-closed).

Phép chiếu $G \to \mathbb{R}$ là một đồng cấu, nên $\exp ty = (c(t), t)$ với một đường cong trơn $c$ trong $N$. Ánh xạ
$$ \Psi \colon N \times \mathbb{R} \to G , \qquad \Psi(n, t) = n \exp ty = (n \, c(t), \, t) $$
là một vi phôi, với nghịch đảo $(n, t) \mapsto (n \, c(t)^{-1}, t)$. Vậy $H'' = \Psi(H' \times \mathbb{R})$ đóng trong $G$ và vi phôi với $H' \times \mathbb{R}$. Nó liên thông và đơn liên.

Tập $H''$ là một nhóm con: $\operatorname{Ad}(\exp ty) = e^{t \operatorname{ad} y}$ biến iđêan $\mathfrak{h}'$ của $\mathfrak{h}$ thành chính nó, nên $\exp ty$ chuẩn hóa $H'$. Đại số Lie của nhóm con đóng $H''$ chứa $\mathfrak{h}'$ và $y$, và số chiều của nó là $\dim \mathfrak{h}' + 1 = \dim \mathfrak{h}$. Vậy nó là $\mathfrak{h}$, và $H'' = H$ theo @thm:lcor-subgroup.
:::

::: solution exr:lcor-ten-paths
Chương trình cho
$$ 0, \; -2, \; -6, \; -12, \; -20, \; -30, \; -42, \; -56, \; -72, \; -90 , $$
với $4000$ bước bằng nhau cho mỗi đường. Các số này là $j - j^2$. Thật vậy, nhân tử thứ nhất chạy $j$ lần quanh gốc theo chiều dương. Nhân tử thứ hai có thể biến dạng thành $R(-2\pi j^2t)$, và nó có số vòng quấn $-j^2$. Theo @eq:lcor-winding-sum, số vòng quấn của tích là $j - j^2$.

Với $100$ bước bằng nhau, thuật toán cho $10$ với $\gamma_{10}$. Trong một bước, nhân tử thứ hai xoay đúng một vòng đầy đủ, nên tại mọi điểm lấy mẫu nó là $I$. Thuật toán chỉ thấy đường $R(20\pi t)$. Góc thay đổi nhiều hơn $\pi$ trong một bước, nên đầu vào này không được phép. Bài kiểm thử `TestTenPaths` có cả hai kết quả.
:::

::: solution exr:lcor-lean-kernel
Cho $q = a + bi + cj + dk$ với $a^2 + b^2 + c^2 + d^2 = 1$. Hệ số của $i$ trong $qi\bar q$ là $a^2 + b^2 - c^2 - d^2$, và nó là $1$ theo giả thiết. Vậy $c = d = 0$. Hệ số của $j$ trong $qj\bar q$ là $a^2 - b^2 + c^2 - d^2 = 1$, nên $b = 0$. Khi đó $a^2 = 1$.

```lean
import Mathlib.Algebra.Quaternion
import Mathlib.Basic.Real.Basic

open Quaternion

theorem kernel_conj (q : ℍ[ℝ]) (hq : normSq q = 1)
    (h : ∀ x : ℍ[ℝ], q * x * star q = x) : q = 1 ∨ q = -1 := by
  have h1 := congrArg QuaternionAlgebra.imI (h ⟨0, 1, 0, 0⟩)
  have h2 := congrArg QuaternionAlgebra.imJ (h ⟨0, 0, 1, 0⟩)
  rw [normSq_def'] at hq
  simp at h1 h2
  have hb : q.imI ^ 2 = 0 := by nlinarith [sq_nonneg q.imI, sq_nonneg q.imK]
  have hc : q.imJ ^ 2 = 0 := by nlinarith [sq_nonneg q.imJ, sq_nonneg q.imK]
  have hd : q.imK ^ 2 = 0 := by nlinarith [sq_nonneg q.imJ, sq_nonneg q.imK]
  have ha : (q.re - 1) * (q.re + 1) = 0 := by nlinarith
  have hb' := pow_eq_zero_iff two_ne_zero |>.1 hb
  have hc' := pow_eq_zero_iff two_ne_zero |>.1 hc
  have hd' := pow_eq_zero_iff two_ne_zero |>.1 hd
  rcases mul_eq_zero.1 ha with h3 | h3
  · left
    have h4 : q.re = 1 := by linarith
    ext <;> simp [h4, hb', hc', hd']
  · right
    have h4 : q.re = -1 := by linarith
    ext <;> simp [h4, hb', hc', hd']
```
:::
