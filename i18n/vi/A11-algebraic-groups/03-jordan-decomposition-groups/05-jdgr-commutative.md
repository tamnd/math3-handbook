---
title: "Nhóm giao hoán"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/05-jdgr-commutative.md
source_hash: "c7c976f4"
translator: agent
reviewed_by: ""
---

Trong $B_2$ phần nửa đơn không phải là một cấu xạ, và tập $(B_2)_s$ không đóng (@ex:jdgr-borel). Trong một nhóm giao hoán cả hai vấn đề này đều mất đi. Có một cơ sở trong đó mọi phần tử đều tam giác trên và mọi phần nửa đơn đều là ma trận đường chéo. Khi đó $g_s$ là phần đường chéo của $g$, và nhóm tách thành một tích.

## Một cơ sở cho một nhóm giao hoán

::: lemma lem:jdgr-common-basis (Một cơ sở cho các toán tử giao hoán với nhau) {lean="none: Mathlib has the joint generalized eigenspaces of a commuting family, but not a common triangular basis in which the semisimple parts are diagonal"}
Cho $V \neq 0$ là một không gian hữu hạn chiều trên $k$, và cho $\Gamma$ là một tập các toán tử khả nghịch trên $V$ đôi một giao hoán với nhau.

1. Có một vectơ $v \neq 0$ là vectơ riêng của mỗi phần tử của $\Gamma$.
2. Có một cơ sở của $V$ trong đó mỗi $T \in \Gamma$ có ma trận tam giác trên và phần nửa đơn $T_s$ của nó có ma trận đường chéo. Trong cơ sở này, $T_s$ là phần đường chéo của $T$.
:::

::: proof
*Phần 1.* Phần này mở rộng @prop:inv-common-eigenvector cho các tập toán tử. Trong các không gian con khác không của $V$ bất biến dưới mỗi $T \in \Gamma$, chọn một không gian con $E$ có số chiều nhỏ nhất. Cho $T \in \Gamma$. Vì $k$ đóng đại số, $T|_E$ có một trị riêng $\lambda$, nên $E' = E \cap \ker(T - \lambda)$ khác $0$. Mỗi $T' \in \Gamma$ giao hoán với $T$, nên $T'$ giữ $\ker(T - \lambda)$ (@prop:inv-commuting-eigenspaces), và do đó $T'$ giữ $E'$. Theo cách chọn $E$, ta được $E' = E$, nên $T$ là vô hướng $\lambda$ trên $E$. Điều này đúng với mỗi $T \in \Gamma$, nên mỗi $v \in E$ khác không là một vectơ riêng chung.

*Một cơ sở tam giác chung.* Trước hết ta chứng minh rằng có một cơ sở trong đó mỗi $T \in \Gamma$ là tam giác trên. Ta dùng quy nạp theo $\dim V$. Cho $v_1$ như trong phần 1, và cho $L = kv_1$. Mỗi $T \in \Gamma$ giữ $L$, nên $T$ cảm sinh một toán tử $\bar{T}$ trên $V/L$, và các toán tử này giao hoán với nhau. Theo giả thiết quy nạp, $V/L$ có một cơ sở $\bar{v}_2, \dots, \bar{v}_m$ trong đó mỗi $\bar{T}$ là tam giác trên. Nâng $\bar{v}_i$ lên $v_i \in V$. Khi đó $Tv_i \in \operatorname{span}(v_1, \dots, v_i)$ với mỗi $i$, như trong chứng minh của @thm:inv-triangularization.

*Phần 2.* Với $T, T' \in \Gamma$, toán tử $T_s$ là một đa thức theo $T$ (@thm:minp-jordan-chevalley), và $T'_s$ là một đa thức theo $T'$. Vậy các toán tử $T_s$ với $T \in \Gamma$ giao hoán với nhau và với mọi phần tử của $\Gamma$. Không gian $S$ sinh bởi các toán tử này trong $\operatorname{End}(V)$ có số chiều hữu hạn. Chọn $T_1, \dots, T_m \in \Gamma$ sao cho $(T_1)_s, \dots, (T_m)_s$ sinh ra $S$.

Ta tách $V$ thành các không gian riêng chung của $(T_1)_s, \dots, (T_m)_s$. Không gian $V$ là tổng trực tiếp của các không gian riêng của $(T_1)_s$. Mỗi không gian riêng này bất biến dưới $(T_2)_s, \dots, (T_m)_s$ và dưới $\Gamma$, theo @prop:inv-commuting-eigenspaces. Hạn chế của một toán tử nửa đơn lên một không gian con bất biến là nửa đơn (@lem:jdgr-locally-finite, phần 3). Vậy ta có thể tách mỗi không gian riêng của $(T_1)_s$ thành các không gian riêng của $(T_2)_s$, và cứ như vậy. Ta được

$$V = V_1 \oplus \dots \oplus V_r,$$

trong đó mỗi $V_j \neq 0$ bất biến dưới $\Gamma$, và mỗi $(T_i)_s$ là một vô hướng trên mỗi $V_j$. Khi đó mỗi phần tử của $S$ là một vô hướng trên mỗi $V_j$.

Với mỗi $j$, áp dụng cơ sở tam giác chung cho các toán tử giao hoán với nhau $T|_{V_j}$ với $T \in \Gamma$, và ghép các cơ sở của $V_1, \dots, V_r$ lại. Trong cơ sở này mỗi $T \in \Gamma$ là chéo khối với các khối tam giác trên, nên $T$ là tam giác trên. Mỗi $T_s$ là chéo khối với các khối vô hướng, nên $T_s$ là ma trận đường chéo. Toán tử $T_u = T_s^{-1}T$ là tam giác trên. Toán tử này lũy đơn, nên các trị riêng của nó, tức là các phần tử trên đường chéo của nó, đều bằng $1$. Vậy $T = T_sT_u$ có cùng các phần tử trên đường chéo với $T_s$, và $T_s$ là phần đường chéo của $T$.
:::

Bổ đề cần các phần nửa đơn trong phần 2. Tự một cơ sở tam giác chung không cho các phần nửa đơn là ma trận đường chéo. Chẳng hạn, trong cơ sở $e_1, e_2$, ma trận có các hàng $(1, 1)$ và $(0, 2)$ là tam giác. Các trị riêng $1$ và $2$ của ma trận này khác nhau, nên phần nửa đơn của nó là chính ma trận đó, và ma trận này không phải là ma trận đường chéo.

## Phép tách

Cho $\delta \colon B_n \to D_n$ đưa một ma trận tam giác trên đến phần đường chéo của nó. Ánh xạ này là một cấu xạ, vì các phần tử của nó là các hàm tọa độ. Ánh xạ này là một đồng cấu, vì với $b$ và $c$ tam giác trên ta có $(bc)_{ii} = \sum_l b_{il}c_{li} = b_{ii}c_{ii}$: một số hạng với $l \neq i$ có $l < i$ hoặc $l > i$, và khi đó $c_{li} = 0$ hoặc $b_{il} = 0$.

::: proposition prop:jdgr-commutative (Nhóm giao hoán tách thành tích) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số giao hoán.

1. Các ánh xạ $\pi_s \colon g \mapsto g_s$ và $\pi_u \colon g \mapsto g_u$ là các đồng cấu nhóm đại số $G \to G$.
2. Các tập $G_s$ và $G_u$ là các nhóm con đóng của $G$, và $G_u$ là một nhóm lũy đơn.
3. Ánh xạ $\mu \colon G_s \times G_u \to G$, $(s, u) \mapsto su$, là một đẳng cấu nhóm đại số, với nghịch đảo $g \mapsto (g_s, g_u)$.
4. Nếu $G$ liên thông, thì $G_s$ và $G_u$ liên thông, và $\dim G = \dim G_s + \dim G_u$.
:::

::: proof
*Một dạng tam giác.* Theo @prop:lnag-embedding có một môđun hữu tỉ $(V, r)$ sao cho $r$ là một đẳng cấu từ $G$ lên một nhóm con đóng của $\mathrm{GL}(V)$. Theo @thm:jdgr-jordan, phần 2, $r(g_s) = r(g)_s$ và $r(g_u) = r(g)_u$. Vậy ta có thể thay $G$ bởi $r(G)$. Các phần tử của $G$ giao hoán với nhau, nên @lem:jdgr-common-basis, phần 2, cho một cơ sở của $V$. Sau phép đổi cơ sở, là một tự đẳng cấu của $\mathrm{GL}_n$ và giữ phân tích Jordan, ta có $G \subseteq B_n$, và $g_s = \delta(g)$ với mọi $g \in G$.

*Phần 1.* Ánh xạ $\pi_s$ là hạn chế của cấu xạ $\delta$ lên $G$, và các giá trị của nó nằm trong $G$ theo @thm:jdgr-jordan, phần 3. Cấu xạ $\delta|_G$ có các giá trị trong đa tạp con đóng $G$, nên nó là một cấu xạ $G \to G$, và nó là một đồng cấu. Vậy $\pi_s \colon G \to G$ là một đồng cấu nhóm đại số. Ánh xạ $\pi_u(g) = \pi_s(g)^{-1}g$ là một cấu xạ, vì là tích của các cấu xạ. Ánh xạ này là một đồng cấu vì $G$ giao hoán:

$$(gh)_u = (gh)_s^{-1}gh = g_s^{-1}h_s^{-1}gh = (g_s^{-1}g)(h_s^{-1}h) = g_uh_u.$$

*Phần 2.* Một phần tử $g$ lũy đơn khi và chỉ khi $g_s = e$, vì $g = g_sg_u$. Vậy $G_u = \ker \pi_s$. Theo cách tương tự $G_s = \ker \pi_u$. Hạt nhân của một đồng cấu nhóm đại số là một nhóm con đóng, vì là nghịch ảnh của điểm đóng $e$. Các phần tử của $G_u$ lũy đơn trong $G$, nên chúng là các ma trận lũy đơn, và $G_u$ là một nhóm lũy đơn theo @thm:jdgr-jordan, phần 3.

*Phần 3.* Ánh xạ $\mu$ là hạn chế của phép nhân của $G$, nên nó là một cấu xạ. Ánh xạ này là một đồng cấu vì $G$ giao hoán. Ánh xạ $\nu \colon g \mapsto (g_s, g_u)$ là một cấu xạ $G \to G_s \times G_u$ theo phần 1, vì $g_s$ nửa đơn và $g_u$ lũy đơn. Ta có $\mu(\nu(g)) = g_sg_u = g$. Cho $s \in G_s$ và $u \in G_u$. Khi đó $su = us$, ma trận $s$ chéo hóa được và $u$ lũy đơn. Theo tính duy nhất trong @lem:tnag-jordan, $(su)_s = s$ và $(su)_u = u$. Vậy $\nu(\mu(s, u)) = (s, u)$, và $\nu$ là nghịch đảo của $\mu$.

*Phần 4.* Ảnh của một không gian bất khả quy dưới một ánh xạ liên tục là bất khả quy. Vậy $G_s = \pi_s(G)$ và $G_u = \pi_u(G)$ bất khả quy khi $G$ bất khả quy. Số chiều của một tích các đa tạp là tổng các số chiều, và $\mu$ là một đẳng cấu.
:::

Các nhóm $G_s$ và $G_u$ không phụ thuộc vào phép nhúng, vì chúng được định nghĩa bởi @def:jdgr-semisimple-unipotent. Vậy các ánh xạ $\pi_s$ và $\pi_u$ cũng không phụ thuộc vào phép nhúng. Với một nhóm giao hoán, phần đường chéo là phần nửa đơn, nhưng chỉ trong cơ sở của @lem:jdgr-common-basis. Trong cơ sở chuẩn của $B_2$ hai phần này khác nhau, như @ex:jdgr-borel chỉ ra.

::: example ex:jdgr-gm-ga (Một tích của $\mathbb{G}_m$ và $\mathbb{G}_a$)
Cho $G$ là nhóm các ma trận $g(a, b)$ có các hàng $(a, b)$ và $(0, a)$, trong đó $a \neq 0$. Tích là

$$g(a, b)\,g(c, d) = g(ac, ad + bc),$$

và tích này đối xứng theo hai thừa số, nên $G$ giao hoán. Cơ sở chuẩn đã có các tính chất của @lem:jdgr-common-basis: ma trận $g(a, b)$ là tam giác trên, và trị riêng duy nhất của nó là $a$. Vậy $g(a, b)_s = a \cdot 1 = g(a, 0)$, và

$$g(a, b)_u = a^{-1}g(a, b) = g(1, b/a).$$

Do đó $G_s = \{b = 0\} \cong \mathbb{G}_m$ và $G_u = \{a = 1\} \cong \mathbb{G}_a$, và $G \cong \mathbb{G}_m \times \mathbb{G}_a$. Phần lũy đơn $g(1, b/a)$ nằm trên đường thẳng qua $0$ và $(a, b)$, vì tỉ số $b/a$ không đổi trên đường thẳng đó (@fig:jdgr-commutative).
:::

::: figure fig:jdgr-commutative {fig=a11-jdgr-commutative width=0.65}
Nhóm của @ex:jdgr-gm-ga, được vẽ như mặt phẳng các cặp $(a, b)$ bỏ đi đường thẳng nét đứt $a = 0$. Các phần tử nửa đơn tạo thành đường thẳng $G_s = \{b = 0\}$, và các phần tử lũy đơn tạo thành đường thẳng $G_u = \{a = 1\}$. Với $g = (2, 1.5)$, phần nửa đơn $g_s = (2, 0)$ nằm bên dưới $g$, và phần lũy đơn $g_u = (1, 0.75)$ nằm trên đường thẳng qua $0$ và $g$.
:::

Mệnh đề sai với các nhóm không giao hoán. Trong $B_2$ tập $U_2$ các phần tử lũy đơn là một nhóm con đóng, nhưng tập các phần tử nửa đơn không đóng (@ex:jdgr-borel), và tích của hai phần tử nửa đơn không nhất thiết nửa đơn. Mục 3.7 trở lại với các tập $G_s$ và $G_u$ trong một nhóm tổng quát.

Một nhóm giao hoán mà mọi phần tử đều nửa đơn thì đẳng cấu với một nhóm con đóng của một $D_n$ nào đó, theo @lem:jdgr-common-basis. Chương 4 nghiên cứu các nhóm như vậy. Chương đó chứng minh rằng một nhóm như vậy là một xuyến, nghĩa là một nhóm đẳng cấu với $\mathbb{G}_m^r$, khi nhóm đó liên thông. Cùng với phần 3, một nhóm giao hoán liên thông khi đó là tích của một xuyến và một nhóm lũy đơn liên thông.

::: check chk:jdgr-commutative
1. Cho $\operatorname{char} k \neq 3$. Trong nhóm của @ex:jdgr-gm-ga, viết $g(3, 6)$ thành tích của phần nửa đơn và phần lũy đơn của nó.
2. Cho $\operatorname{char} k \neq 2$. Trong $B_2$, cho $g$ có các hàng $(1, 1)$ và $(0, 2)$, và cho $h = \operatorname{diag}(2, 1)$. Chứng minh rằng $g$ và $h$ nửa đơn, nhưng $gh$ không nửa đơn. Vậy $\pi_s$ không phải là một đồng cấu trên $B_2$.
3. Cho $G \subseteq \mathrm{GL}_3$ là nhóm các ma trận khối $\operatorname{diag}(t, m)$, trong đó $t \neq 0$ và $m$ có các hàng $(1, a)$ và $(0, 1)$. Tìm $G_s$ và $G_u$.
:::
