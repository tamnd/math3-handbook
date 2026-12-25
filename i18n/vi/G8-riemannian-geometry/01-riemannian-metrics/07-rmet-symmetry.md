---
title: "Tính đối xứng"
source: content/G8-riemannian-geometry/01-riemannian-metrics/07-rmet-symmetry.md
source_hash: "8f7bd6df"
translator: agent
reviewed_by: ""
---

Một mặt cầu trông giống nhau từ mỗi điểm của nó, và theo mỗi hướng. Một mặt trụ trông giống nhau từ mỗi điểm, nhưng hướng vòng quanh nó và hướng dọc theo nó là hai hướng khác nhau.

::: definition def:rmet-homogeneous (Đa tạp thuần nhất và đa tạp đẳng hướng)
Một đa tạp Riemann $M$ là một **đa tạp Riemann thuần nhất** nếu với mọi $p, q \in M$ có một phép đẳng cự $\varphi$ của $M$ với $\varphi(p) = q$. Nó là một **đa tạp Riemann đẳng hướng** nếu với mỗi $p \in M$ và mọi vectơ đơn vị $u, v \in T_pM$ có một phép đẳng cự $\varphi$ với $\varphi(p) = p$ và $d\varphi_p u = v$.
:::

Trên một đa tạp thuần nhất, chỉ cần tính tại một điểm.

::: proposition prop:rmet-models-symmetric (Các mô hình đều thuần nhất và đẳng hướng)
Cho $M$ là $\mathbb{R}^n$, $S^n$ hoặc $\mathbb{H}^n$. Với hai điểm bất kỳ $p, q \in M$ và các cơ sở trực chuẩn bất kỳ $(u_i)$ của $T_pM$ và $(v_i)$ của $T_qM$, có một phép đẳng cự $\varphi$ với $\varphi(p) = q$ và $d\varphi_p u_i = v_i$ với mỗi $i$.
:::

::: proof
Chỉ cần xét một điểm cố định $p$ và một cơ sở cố định $(u_i)$, vì ta có thể hợp với một ánh xạ nghịch đảo. Với $\mathbb{R}^n$, lấy $p = 0$ và cơ sở chính tắc. Ánh xạ $x \mapsto Ax + q$, trong đó $A$ có các cột $v_i$, là một phép đẳng cự.

Với $S^n$, lấy $p = e_{n+1}$ và $u_i = e_i$. Ma trận $A$ có các cột $v_1, \dots, v_n, q$ là trực giao, vì $T_qS^n = q^\perp$. Vậy $x \mapsto Ax$ là một phép đẳng cự của $S^n$.

Với $\mathbb{H}^n$, lấy $p$, $u_i$ và $A$ như trên. Các cột thỏa mãn $\langle v_i, v_j \rangle_{\mathrm{L}} = \delta_{ij}$, $\langle v_i, q \rangle_{\mathrm{L}} = 0$ và $\langle q, q \rangle_{\mathrm{L}} = -1$. Vậy $A$ bảo toàn $\langle \cdot, \cdot \rangle_{\mathrm{L}}$ và biến mặt hyperboloid thành chính nó. Nó biến tầng trên, vốn liên thông, vào tầng chứa $Ae_{n+1} = q$, chính là tầng trên. Điều tương tự đúng với $A^{-1}$. Vậy $A$ cho một phép đẳng cự của $\mathbb{H}^n$.
:::

::: example ex:rmet-hyperbolic-distance (Khoảng cách trong không gian hyperbolic)
Với $x, y \in \mathbb{H}^n$ ta có $\cosh d(x, y) = -\langle x, y \rangle_{\mathrm{L}}$. Các phép đẳng cự $A$ của chứng minh vừa rồi bảo toàn cả hai vế, nên ta có thể lấy $x = e_{n+1}$. Khi đó $y = (\sinh r \, \omega, \cosh r)$ với $r = d(x, y)$ theo @eq:rmet-hyperbolic-polar, và $-\langle x, y \rangle_{\mathrm{L}} = \cosh r$.

Cho $x$ và $y$ tương ứng với các điểm $a, b$ của hình cầu. Theo @eq:rmet-sigma-inverse,
$$ -\langle x, y \rangle_{\mathrm{L}} = \frac{(1 + |a|^2)(1 + |b|^2) - 4 a \cdot b}{(1 - |a|^2)(1 - |b|^2)} = 1 + \frac{2 |a - b|^2}{(1 - |a|^2)(1 - |b|^2)} . $$
Đặt $p = \kappa(a)$ và $q = \kappa(b)$. Bằng cách bình phương, ta thấy $|\iota(z) - \iota(w)| = \frac{2|z - w|}{|z| |w|}$, nên $|p - q| = \frac{2|a - b|}{|a + e| |b + e|}$. Với các độ cao @eq:rmet-kappa-height, trong nửa không gian ta được
$$ d(p, q) = \operatorname{arcosh} \Big( 1 + \frac{|p - q|^2}{2 p_n q_n} \Big) . $$ {#eq:rmet-half-space-distance}
Với $p = (-1, 1)$ và $q = (1, 1)$, giá trị này là $\operatorname{arcosh} 3 = 1.76275$.
:::

Một xuyến phẳng $\mathbb{R}^n/\Lambda$ với $n \ge 2$ là thuần nhất, nhờ các phép tịnh tiến, nhưng không đẳng hướng. Một phép đẳng cự cố định $q(0)$ có vi phân tại đó là $A \in O(n)$ với $A\Lambda = \Lambda$, theo chứng minh của @prop:rmet-flat-tori. Chỉ có hữu hạn ma trận $A$ như vậy, vì $\Lambda$ chỉ có hữu hạn vectơ dài bằng các $v_i$.

## Mêtric trên các nhóm Lie

Cho $G$ là một nhóm Lie với phần tử đơn vị $e$. Một mêtric trên $G$ là bất biến trái nếu mọi phép tịnh tiến trái $L_g$ đều là phép đẳng cự. Mỗi tích trong trên $T_eG$ mở rộng được thành đúng một mêtric như vậy, trong đó mỗi $d(L_g)_e$ là một phép đẳng cự từ $T_eG$ đến $T_gG$. Mêtric này trơn, vì các thành phần của nó trong một khung gồm các trường bất biến trái (@prop:lgp-orientable) là các hằng số. Với một mêtric như vậy, $G$ là thuần nhất.

::: definition def:rmet-biinvariant (Mêtric song bất biến)
Một **mêtric song bất biến** trên một nhóm Lie là một mêtric Riemann mà với nó mọi phép tịnh tiến trái và mọi phép tịnh tiến phải đều là phép đẳng cự.
:::

Với $h \in G$, gọi $\operatorname{Ad}(h)$ là vi phân tại $e$ của ánh xạ $x \mapsto hxh^{-1}$. Đây là một ánh xạ tuyến tính của $T_eG$, trơn theo $h$, và $\operatorname{Ad}(gh) = \operatorname{Ad}(g)\operatorname{Ad}(h)$. Vì $R_h(x) = xh = h(h^{-1}xh)$ nên ta có $d(R_h)_e = d(L_h)_e \circ \operatorname{Ad}(h^{-1})$. Các phép tịnh tiến phải giao hoán với các phép tịnh tiến trái. Vậy với một mêtric bất biến trái, mọi $R_h$ đều là phép đẳng cự khi và chỉ khi chúng đẳng cự tại điểm $e$, tức là khi
$$ \langle \operatorname{Ad}(h)X, \operatorname{Ad}(h)Y \rangle_e = \langle X, Y \rangle_e \qquad \text{với mọi } h \in G, \ X, Y \in T_eG . $$ {#eq:rmet-ad-invariant}

::: proposition prop:rmet-biinvariant (Nhóm compact có một mêtric song bất biến)
Mỗi nhóm Lie compact $G$, liên thông hay không, có một mêtric song bất biến.
:::

::: proof
Trước hết ta cần một tích phân được các phép tịnh tiến phải bảo toàn. Cho $v_1, \dots, v_n$ là một cơ sở của $T_eG$, và đặt $F_k(g) = d(R_g)_e v_k$. Như trong @prop:lgp-orientable, các trường này là một khung trơn, và $d(R_h) F_k(g) = F_k(gh)$. Gọi $\mu$ là $n$-dạng với $\mu(F_1, \dots, F_n) = 1$. Khi đó $R_h^*\mu = \mu$. Hãy định hướng $G$ bằng $\mu$. Khi đó $R_h$ bảo toàn định hướng. Với một hàm trơn $u$, tích phân $\int_G u \, \mu$ của @def:stk-integral tồn tại, vì $G$ compact, và theo @thm:stk-integral-well-defined
$$ \int_G (u \circ R_h) \, \mu = \int_G R_h^*(u\mu) = \int_G u \, \mu . $$ {#eq:rmet-group-integral}

Bây giờ hãy lấy trung bình của một tích trong bất kỳ $\langle \cdot, \cdot \rangle_0$ trên $T_eG$ theo nhóm:
$$ \langle X, Y \rangle_e = \int_G u_{X, Y} \, \mu , \qquad u_{X, Y}(g) = \langle \operatorname{Ad}(g)X, \operatorname{Ad}(g)Y \rangle_0 . $$
Biểu thức này song tuyến tính và đối xứng. Với $X \ne 0$, hàm $u_{X, X}$ dương, vì $\operatorname{Ad}(g)$ khả nghịch, nên $\langle X, X \rangle_e > 0$. Với $h \in G$ ta có $u_{\operatorname{Ad}(h)X, \operatorname{Ad}(h)Y}(g) = u_{X, Y}(gh)$, vì $\operatorname{Ad}(g)\operatorname{Ad}(h) = \operatorname{Ad}(gh)$. Theo @eq:rmet-group-integral, điều này cho @eq:rmet-ad-invariant. Vậy mêtric bất biến trái có giá trị $\langle \cdot, \cdot \rangle_e$ tại $e$ là song bất biến.
:::

Một nhóm không compact có thể không có mêtric nào như vậy (@exr:rmet-sl2).

::: example ex:rmet-su2 (SU(2) là mặt cầu đơn vị)
Trên không gian các ma trận phức $2 \times 2$, lấy tích trong $\frac12 \operatorname{Re} \operatorname{tr}(X^*Y)$. Phép nhân với một ma trận unita, từ bên trái hay từ bên phải, bảo toàn tích trong này. Vậy thu hẹp của nó lên $SU(2)$ là một mêtric song bất biến. Theo @eq:lgp-su2, một ma trận $A$ của $SU(2)$ có cột đầu tiên $(\alpha, \beta)$ với $|\alpha|^2 + |\beta|^2 = 1$, và $\frac12 \operatorname{Re} \operatorname{tr}(A^*A') = \operatorname{Re}(\bar{\alpha}\alpha' + \bar{\beta}\beta')$ là tích vô hướng của $\mathbb{R}^4$. Vậy $A \mapsto (\alpha, \beta)$ là một phép đẳng cự từ $SU(2)$ lên mặt cầu đơn vị $S^3$. Theo @thm:lgp-su2-so3, $SO(3)$ là thương của nhóm này theo $\{ 1, -1 \}$. Với mêtric của @prop:rmet-covering-metric, nó đẳng cự với $\mathbb{R}P^3$, và mêtric này cũng song bất biến.
:::

::: check chk:rmet-symmetry
1. Tích $S^2 \times \mathbb{R}$ có thuần nhất không?
2. Vì sao mỗi mêtric bất biến trái trên một nhóm Lie giao hoán là song bất biến?
3. Cho $x \in \mathbb{H}^2$ có $x_3 = 2$. Khoảng cách từ $x$ đến $(0, 0, 1)$ bằng bao nhiêu?
:::
