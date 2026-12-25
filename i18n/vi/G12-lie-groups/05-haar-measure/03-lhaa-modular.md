---
title: "Hàm modula"
source: content/G12-lie-groups/05-haar-measure/03-lhaa-modular.md
source_hash: "591f891b"
translator: agent
reviewed_by: ""
---

Cho $g \in G$. Độ đo $A \mapsto \mu_G(Ag)$ bất biến trái, vì $(hA)g = h(Ag)$. Nó là một độ đo Haar trái. Theo @thm:lhaa-haar, nó là một bội dương của $\mu_G$, và nhân tử không phụ thuộc vào cách chọn $\mu_G$.

::: definition def:lhaa-modular (Hàm modula)
**Hàm modula** của một nhóm Lie $G$ là hàm $\Delta_G \colon G \to (0, \infty)$ với
$$ \mu_G(Ag) = \Delta_G(g) \, \mu_G(A) $$ {#eq:lhaa-modular}
với mọi tập Borel $A$. Nhóm $G$ là một **nhóm đơn modula** nếu $\Delta_G = 1$, tức là nếu $\mu_G$ cũng là một độ đo Haar phải.
:::

::: lean def:lhaa-modular
:::

Với hàm chỉ thị của $A$, ta có $1_A(xg^{-1}) = 1_{Ag}(x)$. Vậy với mỗi hàm Borel $f \ge 0$
$$ \int_G f(xg) \, d\mu_G(x) = \Delta_G(g)^{-1} \int_G f(x) \, d\mu_G(x) . $$ {#eq:lhaa-right-translate}

::: proposition prop:lhaa-modular (Hàm modula và biểu diễn phụ hợp) {lean="none: phát biểu dùng biểu diễn phụ hợp của một nhóm Lie, mà Mathlib không có"}
Cho $G$ là một nhóm Lie.

1. $\Delta_G$ là một đồng cấu trơn, và $\Delta_G(g) = |\det\operatorname{Ad}(g^{-1})|$.
2. Với mỗi hàm Borel $f \ge 0$,
$$ \int_G f(x^{-1}) \, d\mu_G(x) = \int_G f(x)\Delta_G(x)^{-1} \, d\mu_G(x) . $$ {#eq:lhaa-inversion}
Tích phân này là một độ đo Haar phải trên $G$, và mỗi độ đo Haar phải là một bội của nó.
3. Nếu $K$ là một nhóm con compact của $G$ thì $\Delta_G = 1$ trên $K$.
:::

::: proof
1\. Cho $\omega$ là một $n$-dạng bất biến trái, $\omega \ne 0$, và $\mu_G = |\omega|$. Dạng $R_g^*\omega$ cũng bất biến trái, vì $R_g$ giao hoán với các phép tịnh tiến trái. Vậy nó là một bội của $\omega$, và ta tính nhân tử tại $e$. Với $X_1, \dots, X_n \in \mathfrak{g}$
$$ (R_g^*\omega)_e(X_1, \dots, X_n) = \omega_g(dR_gX_1, \dots, dR_gX_n) = \omega_e(\operatorname{Ad}(g^{-1})X_1, \dots, \operatorname{Ad}(g^{-1})X_n) , $$
vì $\omega_g = (L_{g^{-1}})^*\omega_e$ và $dL_{g^{-1}}dR_g = \operatorname{Ad}(g^{-1})$ trên $\mathfrak{g}$. Vậy $R_g^*\omega = \det\operatorname{Ad}(g^{-1}) \, \omega$. Phần 2 của @lem:lhaa-density cho công thức. $\operatorname{Ad}$ là một đồng cấu trơn theo @thm:gliea-ad, và định thức khác $0$. Vậy $\Delta_G$ trơn, và nó là một đồng cấu đến nhóm giao hoán $(0, \infty)$.

2\. Cho $\lambda(A) = \int_A \Delta_G^{-1} \, d\mu_G$. Nó bất biến phải:
$$ \lambda(Ag) = \int_G 1_A(xg^{-1})\Delta_G(x)^{-1} \, d\mu_G(x) = \Delta_G(g)^{-1} \int_G (1_A\Delta_G^{-1})(xg^{-1}) \, d\mu_G(x) = \lambda(A) . $$
Bước cuối là @eq:lhaa-right-translate với $g^{-1}$. Độ đo $\mu'(A) = \mu_G(A^{-1})$ cũng bất biến phải, vì $(Ag)^{-1} = g^{-1}A^{-1}$. Phép lấy nghịch đảo đổi chỗ các độ đo Haar trái và phải. Vậy các độ đo Haar phải là duy nhất sai khác một hằng số nhân theo @thm:lhaa-haar, và $\mu' = c\lambda$. Để tìm $c$, cho $\varepsilon > 0$ và chọn một lân cận compact $A = A^{-1}$ của $e$ với $|\Delta_G^{-1} - 1| \le \varepsilon$ trên $A$. Khi đó $\mu'(A) = \mu_G(A) > 0$ và $|\lambda(A) - \mu_G(A)| \le \varepsilon\mu_G(A)$, nên $|1/c - 1| \le \varepsilon$. Vì $\varepsilon$ tùy ý, $c = 1$.

3\. $\Delta_G(K)$ là một nhóm con compact của $(0, \infty)$. Nếu nó chứa $t \ne 1$ thì nó chứa mọi lũy thừa của $t$, và các lũy thừa này không bị chặn hoặc không cách xa $0$ một khoảng dương. Vậy nó là $\{1\}$.
:::

Vậy phép lấy nghịch đảo đưa $\mu_G$ đến độ đo $\Delta_G^{-1}\mu_G$. Trong một nhóm đơn modula, các phép đổi biến $x \to gx$, $xg$ và $x^{-1}$ đều bảo toàn tích phân.

::: example ex:lhaa-axb-modular (Một hình hộp và các ảnh tịnh tiến của nó)
Trong nhóm các ánh xạ $ax + b$, ma trận của $\operatorname{Ad}(a, b)$ có định thức $a$ (@ex:gliea-ad-affine). Vậy $\Delta_G(a, b) = 1/a$, và $\Delta_G^{-1} \cdot \frac{da \, db}{a^2} = \frac{da \, db}{a}$, khớp với @ex:lhaa-axb. Cho $Q$ là hình hộp $1 \le a \le 2$, $0 \le b \le 1$ và $g = (2, 1)$. Ảnh tịnh tiến trái $gQ$ là hình hộp $2 \le a \le 4$, $1 \le b \le 3$, cũng có độ đo trái $\frac12$. Ảnh tịnh tiến phải $Qg$ gồm các điểm $(2a, a + b)$, một hình bình hành có các đỉnh $(2, 1)$, $(4, 2)$, $(4, 3)$, $(2, 2)$. Độ đo trái của nó là $\int_2^4 a^{-2} \, da = \frac14$, tức là $\Delta_G(2, 1) \cdot \frac12$ (@fig:lhaa-modular).
:::

::: figure fig:lhaa-modular {fig=g12-lhaa-modular width=0.9}
Hình hộp $Q$ trong nửa mặt phẳng của các ánh xạ $ax + b$, ảnh tịnh tiến trái $gQ$ và ảnh tịnh tiến phải $Qg$ của nó với $g = (2, 1)$. Các độ đo Haar trái là $\frac12$, $\frac12$ và $\frac14$.
:::

## Các nhóm đơn modula

Các nhóm giao hoán là đơn modula, vì phép tịnh tiến trái và phép tịnh tiến phải trùng nhau.

::: proposition prop:lhaa-unimodular (Bốn lớp nhóm đơn modula)
Một nhóm Lie $G$ là đơn modula trong mỗi trường hợp sau:

1. $G$ compact.
2. Đại số Lie $\mathfrak{g}$ [[semisimple-lie-algebra|nửa đơn]]. $G$ có thể có số thành phần bất kỳ.
3. $G$ liên thông, và $\mathfrak{g}$ [[nilpotent-lie-algebra|lũy linh]].
4. $G$ rời rạc.
:::

::: proof
1\. Đây là phần 3 của @prop:lhaa-modular với $K = G$.

2\. Cho $g \in G$. Ánh xạ $\operatorname{Ad}(g)$ là một tự đẳng cấu của $\mathfrak{g}$ theo @thm:gliea-ad, nên nó bảo toàn [[killing-form|dạng Killing]] $\kappa$ theo @prop:kill-iso. Cho $B$ là ma trận của $\kappa$ và $M$ là ma trận của $\operatorname{Ad}(g)$ trong một cơ sở. Khi đó $M^{\mathsf{T}}BM = B$, và $\det B \ne 0$ theo @thm:kill-cartan-semisimple. Vậy $(\det M)^2 = 1$.

3\. Mỗi $\operatorname{ad} X$ là một ánh xạ lũy linh, nên vết của nó là $0$. Theo @eq:gliea-ad-exp, $\det\operatorname{Ad}(\exp X) = \det e^{\operatorname{ad} X} = e^{\operatorname{tr}\operatorname{ad} X} = 1$. Các phần tử $\exp X$ sinh ra nhóm liên thông $G$ (@lem:lgp-generated), và $\Delta_G$ là một đồng cấu.

4\. Số phần tử của một tập bất biến từ cả hai phía.
:::

::: lean prop:lhaa-unimodular
:::

Trong phần 2, định thức của $\operatorname{Ad}(g)$ có thể là $-1$, như với một phép phản xạ $g$ trong $O(4)$. Trường hợp 3 sai nếu bỏ từ “liên thông”. Cho $G$ là nhóm các ánh xạ $x \mapsto 2^kx + b$ với $k \in \mathbb{Z}$ và $b \in \mathbb{R}$. Đại số Lie của nó là $\mathbb{R}$, và đại số này giao hoán. Ánh xạ $\operatorname{Ad}(2^k, b)$ là phép nhân với $2^k$, nên $\Delta_G(2^k, b) = 2^{-k}$.

::: pitfall pit:lhaa-subgroup
Một nhóm con đóng của một nhóm đơn modula không nhất thiết đơn modula. Các ma trận $\begin{pmatrix} a & b \\ 0 & 1/a \end{pmatrix}$ với $a > 0$ tạo thành một nhóm con đóng của nhóm đơn modula $SL(2, \mathbb{R})$. Chúng tác động bởi $x \mapsto a^2x + ab$, nên nhóm con này đẳng cấu với nhóm các ánh xạ $ax + b$. Tiếng Anh cũng dùng từ “unimodular” cho một ma trận có định thức $\pm 1$, với một nghĩa khác.
:::

::: check chk:lhaa-modular
1. Cho $\mu_G(A) = 3$ và $\Delta_G(g) = 2$. Tìm $\mu_G(gA)$, $\mu_G(Ag)$ và $\mu_G(Ag^{-1})$.
2. Cho $G$ liên thông. Chứng minh rằng $G$ đơn modula đúng khi $\operatorname{tr}\operatorname{ad} X = 0$ với mọi $X \in \mathfrak{g}$.
3. Vì sao $SL(n, \mathbb{R})$ đơn modula? Vì sao $GL(n, \mathbb{R})$ đơn modula?
:::
