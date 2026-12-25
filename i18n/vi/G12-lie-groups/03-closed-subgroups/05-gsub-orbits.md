---
title: "Các quỹ đạo"
source: content/G12-lie-groups/03-closed-subgroups/05-gsub-orbits.md
source_hash: "5f4b3203"
translator: agent
reviewed_by: ""
---

G4 phác thảo một chứng minh rằng một đa tạp với một tác động bắc cầu là một thương của nhóm (@thm:lgp-homogeneous). Với @thm:gsub-quotient, ta có thể xét mỗi [[orbit|quỹ đạo]] của mỗi tác động trơn, và hoàn thành chứng minh đó.

::: proposition prop:gsub-orbit (Các quỹ đạo là các thương) {lean="none: chứng minh cần cấu trúc trơn trên thương G/H, mà Mathlib không có"}
Cho một nhóm Lie $G$ tác động trơn lên một đa tạp $M$. Cho $x \in M$ có quỹ đạo $Gx$ và nhóm con ổn định $G_x$, và cho
$$ j \colon G/G_x \to M , \qquad j(gG_x) = gx . $$ {#eq:gsub-orbit-map}

1. $j$ là một phép dìm đơn ánh với ảnh $Gx$. Nó thỏa mãn $j(g \cdot p) = g \cdot j(p)$. Số chiều của $G/G_x$ là số chiều của không gian vectơ $\{ V_X(x) : X \in \mathfrak{g} \}$.
2. Cho tôpô của $G$ có một cơ sở đếm được. Nếu $Gx$ đóng địa phương, tức là nó là một tập con đóng của một tập mở nào đó của $M$, thì $j$ là một phép nhúng. Vậy $Gx$ là một đa tạp con nhúng.
3. Cho tôpô của $G$ có một cơ sở đếm được. Nếu $G$ tác động bắc cầu thì $j$ là một vi phôi $G/G_x \to M$.
:::

::: proof
1\. $G_x$ đóng, nên $G/G_x$ là một đa tạp. Ánh xạ $j$ được định nghĩa tốt và là đơn ánh, và $j \circ \pi$ là ánh xạ trơn $\theta(g) = gx$. Vậy $j$ trơn. Cho $dj_p(v) = 0$ tại điểm $p = eG_x$, và cho $v = d\pi_e(X)$. Khi đó $0 = d\theta_e(X) = V_X(x)$, nên $X$ nằm trong đại số Lie của $G_x$ theo @cor:gsub-centralizer. Theo @thm:gsub-quotient, $v = 0$. Vậy $dj$ là đơn ánh tại $eG_x$, và ảnh của nó là tập mọi $V_X(x)$. Phương trình $j(g \cdot p) = g \cdot j(p)$ rõ ràng từ định nghĩa của $j$. Vì $g$ tác động bằng các vi phôi ở cả hai phía, $dj$ là đơn ánh ở mọi nơi.

2\. Ta chứng minh rằng $\theta \colon G \to Gx$ là một ánh xạ mở, với tôpô không gian con của $Gx$. Khi đó $j$ mở lên ảnh của nó, và do đó nó là một phép nhúng. Một tập con đóng địa phương của một đa tạp là một không gian Hausdorff compact địa phương, nên $Gx$ là một [[baire-space|không gian Baire]] (@thm:cplt-baire-lch). Cho $U$ là một lân cận của $e$. Chọn một lân cận compact $A$ của $e$ với $A^{-1}A \subseteq U$. Vì $G$ có một cơ sở đếm được, đếm được tập $g_iA$ phủ $G$. Vậy $Gx$ là hợp của các tập compact $g_iAx$, và chúng đóng trong $Gx$. Theo tính chất Baire, một trong chúng có một điểm trong trong $Gx$, và do đó $Ax$ có một điểm trong, chẳng hạn $ax$ với $a \in A$. Khi đó $x$ là một điểm trong của $a^{-1}Ax \subseteq Ux$. Ta đã chứng minh rằng $Ux$ là một lân cận của $x$ trong $Gx$, với mỗi $U$. Nếu $U' \subseteq G$ mở và $g \in U'$ thì $g^{-1}U'x$ là một lân cận của $x$, nên $U'x$ là một lân cận của $gx$. Do đó $U'x$ mở trong $Gx$.

3\. Bây giờ $Gx = M$ đóng trong $M$. Theo phần 2, $M$ là một đa tạp con nhúng của $M$ có số chiều của $G/G_x$. Trong một bản đồ lát cắt, ta thấy rằng số chiều này là $\dim M$. Vậy $j$ là một phép dìm song ánh giữa các đa tạp có cùng số chiều, và là một vi phôi.
:::

Một quỹ đạo không đóng địa phương vẫn là một đa tạp con dìm. Nhóm $\mathbb{R}$ tác động lên $T^2$ bởi $t \cdot (u, v) = (u + t, v + \sqrt 2 \, t)$, và mọi quỹ đạo của nó trù mật. Nếu $G$ compact thì mỗi quỹ đạo compact, nên mỗi quỹ đạo là nhúng. Và nếu tôpô của $G$ không có cơ sở đếm được thì phần 3 có thể sai. Nhóm rời rạc $\mathbb{R}$ tác động bắc cầu lên $\mathbb{R}$ bằng các phép tịnh tiến.

::: example ex:gsub-sl2-orbits (Các quỹ đạo phụ hợp của $SL(2, \mathbb{R})$)
Viết một phần tử của $\mathfrak{sl}(2, \mathbb{R})$ thành $X = \begin{pmatrix} x & y + z \\ y - z & -x \end{pmatrix}$. Khi đó $-\det X = x^2 + y^2 - z^2$, và $gXg^{-1}$ có cùng định thức. Vậy mỗi quỹ đạo nằm trong một tập mức $x^2 + y^2 - z^2 = c$. Với $X \ne 0$, các ma trận của $\mathfrak{sl}(2, \mathbb{R})$ giao hoán với $X$ là các bội của $X$, nên mỗi quỹ đạo trừ $\{0\}$ có số chiều $3 - 1 = 2$. Một tập mức bỏ đi $0$ là một mặt theo @thm:sie-regular-level-set. Ánh xạ quỹ đạo của $X$ là một phép dìm đơn ánh từ một đa tạp có số chiều $2$ vào mặt đó, nên quỹ đạo là một tập con mở của mặt này. Nhóm liên thông, nên mỗi quỹ đạo liên thông. Các quỹ đạo khác nhau thì rời nhau, nên các quỹ đạo đúng là các thành phần của các tập mức bỏ đi $0$, và $\{0\}$. Với $c > 0$, quỹ đạo là một hyperboloid một tầng. Với $c < 0$, mỗi tầng trong hai tầng là một quỹ đạo. Với $c = 0$, mặt nón tách thành $\{0\}$ và hai nửa nón (@fig:gsub-orbits). Một nửa nón đóng địa phương nhưng không đóng.
:::

::: figure fig:gsub-orbits {fig=g12-gsub-orbits width=1.0}
Các quỹ đạo phụ hợp của $SL(2, \mathbb{R})$ trong các tọa độ $(x, y, z)$ của @ex:gsub-sl2-orbits. (a) Mặt nón $c = 0$ gồm điểm $0$ và hai nửa nón. (b) Một hyperboloid một tầng, với $c > 0$, là một quỹ đạo. (c) Với $c < 0$, hai tầng là hai quỹ đạo.
:::

## Khung, không gian con và cờ

Cho $F$ là $\mathbb{R}$ hoặc $\mathbb{C}$, và cho $K(n)$ là $O(n)$ hoặc $U(n)$.

**Các khung.** **Đa tạp Stiefel** $V_k(F^n)$ là tập các bộ $k$ vectơ trực chuẩn trong $F^n$, với $0 \le k \le n$. Ta xem nó là một tập các ma trận $n \times k$ $A$ với $A^*A = I$. Nhóm $K(n)$ tác động lên nó bởi $gA$, và tác động bắc cầu, vì ta có thể bổ sung một bộ $k$ vectơ thành một cơ sở trực chuẩn. Nhóm con ổn định của $(e_1, \dots, e_k)$ gồm các ma trận $\operatorname{diag}(I, B)$ với $B \in K(n - k)$. Theo @prop:gsub-orbit, đa tạp Stiefel được nhúng trong không gian các ma trận, và
$$ V_k(\mathbb{R}^n) \cong O(n)/O(n - k) , \qquad V_k(\mathbb{C}^n) \cong U(n)/U(n - k) . $$ {#eq:gsub-stiefel}
Các số chiều là $k(2n - k - 1)/2$ và $k(2n - k)$. Với $k = 1$, đó là một mặt cầu. Với $k < n$, các nhóm $SO(n)$ và $SU(n)$ cũng tác động bắc cầu, vì ta có thể đổi dấu hoặc đổi pha của vectơ cuối cùng của cơ sở. Vậy $S^{n-1} \cong SO(n)/SO(n - 1)$ với $n \ge 2$ và $S^{2n-1} \cong SU(n)/SU(n - 1)$ với $n \ge 2$. Theo cùng cách, $S^{4n-1} \cong Sp(n)/Sp(n - 1)$ với $n \ge 1$.

**Các không gian con.** [[grassmannian|Đa tạp Grassmann]] $\mathrm{Gr}(k, n)$ là tập các $k$-phẳng trong $F^n$. Nhóm con ổn định trong $K(n)$ của mặt phẳng sinh bởi $e_1, \dots, e_k$ là $K(k) \times K(n - k)$. Trên $\mathbb{R}$, số chiều là $k(n - k)$, như G4 chứng minh, và trên $\mathbb{C}$ nó là $2k(n - k)$. Vậy $\mathrm{Gr}(2, 4)$ thực có số chiều $4$.

**Các cờ.** Một [[flag|cờ đầy đủ]] trong $F^n$ là một dây chuyền các không gian con $E_1 \subset E_2 \subset \dots \subset E_{n-1}$ với $\dim E_i = i$. **Đa tạp cờ** là tập mọi cờ đầy đủ. Mỗi cờ có một cơ sở trực chuẩn $v_1, \dots, v_n$ với $E_i$ sinh bởi $v_1, \dots, v_i$, và $v_i$ là duy nhất sai khác một thừa số có giá trị tuyệt đối $1$. Vậy $K(n)$ tác động bắc cầu, và đa tạp cờ có cấu trúc trơn của thương của $K(n)$ theo một nhóm con ổn định. Đa tạp Grassmann phức có cấu trúc của nó theo cùng cách. Trong $U(n)$, nhóm con ổn định của cờ chuẩn là nhóm $T^n$ các ma trận đường chéo. Trong $O(n)$, nó là nhóm hữu hạn $\{\pm 1\}^n$. Các số chiều là $n^2 - n = n(n - 1)$ và $n(n - 1)/2$.

::: example ex:gsub-flags (Số chiều 6, hai lần)
Các cờ trong $\mathbb{C}^3$ tạo thành một đa tạp có số chiều $9 - 3 = 6$. Các cờ trong $\mathbb{R}^4$ tạo thành một đa tạp có số chiều $6 - 0 = 6$. Trong $\mathbb{R}^3$, số chiều là $3$. Trong mặt phẳng xạ ảnh, một cờ như vậy là một điểm $p$ trên một đường thẳng $\ell$ (@fig:gsub-flag). Hai số xác định $p$, và một số nữa xác định hướng của $\ell$.
:::

::: figure fig:gsub-flag {fig=g12-gsub-flag width=0.95}
Một cờ đầy đủ trong $\mathbb{R}^3$. (a) Một đường thẳng $E_1$ trong một mặt phẳng $E_2$. (b) Thiết diện với mặt phẳng $z = 1$ cho một điểm $p$ trên một đường thẳng $\ell$ của mặt phẳng xạ ảnh.
:::

::: proposition prop:gsub-flag (Hai nhóm, một đa tạp cờ) {lean="none: chứng minh cần cấu trúc trơn trên thương G/H, mà Mathlib không có"}
Cho $B$ là nhóm các ma trận tam giác trên khả nghịch trong $GL(n, \mathbb{C})$. Ánh xạ $U(n)/T^n \to GL(n, \mathbb{C})/B$, $gT^n \mapsto gB$, là một vi phôi.
:::

::: proof
Nhóm con ổn định trong $GL(n, \mathbb{C})$ của cờ chuẩn là $B$. Nó đóng, nên $GL(n, \mathbb{C})/B$ là một đa tạp, và $U(n)$ tác động trơn lên nó. Tác động này bắc cầu, vì $U(n)$ tác động bắc cầu lên các cờ. Nhóm con ổn định của điểm $eB$ là $U(n) \cap B$. Một ma trận unita tam giác trên có nghịch đảo tam giác trên, và nghịch đảo này là chuyển vị liên hợp của nó, tức là tam giác dưới. Vậy ma trận đó là đường chéo, và $U(n) \cap B = T^n$. Phần 3 của @prop:gsub-orbit cho khẳng định.
:::

Chương 9 và Chương 11 trở lại hai mặt này của đa tạp cờ. Với một dây chuyền các không gian con có các số chiều $n_1$, $n_1 + n_2, \dots$ với $n_1 + \dots + n_r = n$, cùng lập luận cho $U(n)/(U(n_1) \times \dots \times U(n_r))$. Đó là đa tạp Grassmann khi $r = 2$.

::: check chk:gsub-orbits
1. Tìm các nhóm con ổn định của $e_1$ và của đường thẳng $\mathbb{R}e_1$ trong $GL(2, \mathbb{R})$, và số chiều của hai quỹ đạo.
2. $V_n(\mathbb{R}^n)$ là gì? Nó có bao nhiêu thành phần?
3. Tính số chiều của $U(4)/(U(2) \times U(1) \times U(1))$.
:::
