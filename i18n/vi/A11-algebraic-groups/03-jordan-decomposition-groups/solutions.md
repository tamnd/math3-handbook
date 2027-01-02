---
title: "Lời giải"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/solutions.md
source_hash: "3ce86e52"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jdgr-opening
1. Trong đặc số $5$ ta có $u^m = 1 + mE_{12}$, và $m = 0$ trong $k$ lần đầu tiên với $m = 5$. Vậy $u$ có cấp $5$. Các lũy thừa của $2$ trong $\mathbb{F}_5$ là $2$, $4$, $3$ và $1$, nên $\operatorname{diag}(2, 1)$ có cấp $4$. Cấp $4$ khác $0$ trong $k$, còn cấp $5$ bằng $0$ trong $k$.
2. Cho $A = E_{12} + E_{23}$. Khi đó $A^2 = E_{13}$ và $A^3 = 0$, nên ma trận đó là $v(t) = 1 + tA + \frac{t^2}{2}A^2$. Khi đó
   $$v(s)v(t) = 1 + (s + t)A + \Big(\frac{s^2}{2} + st + \frac{t^2}{2}\Big)A^2 = v(s + t),$$
   vì các số hạng có $A^3$ và $A^4$ bằng $0$. Các phần tử của $v(t)$ là các đa thức theo $t$, nên $v$ là một cấu xạ, và $v(0) = 1$. Phần tử ở vị trí $(1, 2)$ của $v(t)$ là $t$, nên $v$ đơn ánh.
3. Ta có $(-u)^m = (-1)^m(1 + mE_{12})$. Ma trận này bằng $1$ khi và chỉ khi $m$ chẵn và $m = 0$ trong $k$, nghĩa là khi $6$ chia hết $m$. Vậy $-u$ có cấp $6$. Các lũy thừa của $-u$ với $m = 0, \dots, 5$ là $1$, $-(1 + E_{12})$, $1 + 2E_{12}$, $-1$, $1 + E_{12}$ và $-(1 + 2E_{12})$. Mục 3.3 sẽ chỉ ra rằng $(-u)_s = -1$ và $(-u)_u = u$: cấp $6$ là tích của cấp $2$ của $-1$ và cấp $3$ của $u$.
:::

::: answer chk:jdgr-linear
1. Cho $\sigma f(x) = f(x + 1)$. Toán tử này giữ không gian hữu hạn chiều $A_{\le d}$ các đa thức có bậc không quá $d$, và mỗi đa thức nằm trong một không gian như vậy. Vậy $\sigma$ hữu hạn địa phương. Toán tử $\sigma - 1$ hạ bậc, nên $(\sigma - 1)^{d + 1} = 0$ trên $A_{\le d}$. Do đó $k[x] = A_1$, và $\sigma_s = 1$ theo @lem:jdgr-locally-finite, phần 1.
2. Đặt $y = x + 1$. Khi đó $2x + 1 = 2y - 1$, nên $\sigma f$ là đa thức $f(2y - 1)$, và $\sigma(y^d) = (2x + 2)^d = 2^dy^d$. Vậy các đa thức $(x + 1)^d$ với $d \ge 0$ là các vectơ riêng, và các đa thức này tạo thành một cơ sở của $k[x]$. Mỗi $A_{\le d}$ bất biến, nên $\sigma$ hữu hạn địa phương, và $\sigma$ nửa đơn. Điểm $-1$ là điểm bất động của $x \mapsto 2x + 1$.
3. Cho $W$ là một không gian con chứa $1$ và bất biến dưới phép nhân với $x$. Khi đó $x^i \in W$ với mọi $i$, nên $W = k[x]$, là không gian có số chiều vô hạn. Vậy $1$ không nằm trong không gian con bất biến hữu hạn chiều nào.
:::

::: answer chk:jdgr-jordan
1. Cho $g$ có các hàng $(-1, 1)$ và $(0, -1)$. Trị riêng duy nhất của $g$ là $-1$, nên $g_s = -1$, và $g_u = (-1)^{-1}g = -g$ có các hàng $(1, -1)$ và $(0, 1)$. Hai ma trận này giao hoán với nhau, $-1$ là ma trận đường chéo và $-g - 1 = -E_{12}$ lũy linh, nên đây là phân tích của @lem:tnag-jordan. Câu trả lời đúng trong mỗi đặc số. Trong đặc số $2$ câu trả lời nói rằng $g_s = 1$ và $g_u = g = 1 + E_{12}$.
2. Cho $\varphi(t)$ có các hàng $(t, t - 1)$ và $(0, 1)$. Khi đó $\varphi(s)\varphi(t)$ có các hàng $(st, s(t - 1) + s - 1)$ và $(0, 1)$, và $s(t - 1) + s - 1 = st - 1$. Vậy $\varphi(s)\varphi(t) = \varphi(st)$. Các phần tử của ma trận là các đa thức theo $t$, và $\det \varphi(t) = t \neq 0$, nên $\varphi$ là một đồng cấu $\mathbb{G}_m \to \mathrm{GL}_2$. Ta có $\varphi(t)e_1 = te_1$ và $\varphi(t)(1, -1) = (t - t + 1, -1) = (1, -1)$. Vậy trong cơ sở $e_1, (1, -1)$ mỗi $\varphi(t)$ là $\operatorname{diag}(t, 1)$. Định lý dự đoán điều này: mỗi phần tử của $\mathbb{G}_m = \mathrm{GL}_1$ là nửa đơn, và theo phần 2, một đồng cấu đưa các phần tử nửa đơn đến các phần tử nửa đơn.
3. Phép liên hợp $\operatorname{Int} x \colon h \mapsto xhx^{-1}$ là một đồng cấu $G \to G$. Theo @thm:jdgr-jordan, phần 2, $(\operatorname{Int} x)(g_u) = ((\operatorname{Int} x)(g))_u$, nghĩa là $xg_ux^{-1} = (xgx^{-1})_u$.
:::

::: answer chk:jdgr-unipotent
1. Dùng cơ sở $e_2, e_1$. Ma trận có các hàng $(1, 0)$ và $(c, 1)$ đưa $e_2$ đến $e_2$ và $e_1$ đến $e_1 + ce_2$. Vậy trong cơ sở $e_2, e_1$ ma trận này có các hàng $(1, c)$ và $(0, 1)$.
2. Cho $\varphi \colon U \to \mathbb{G}_m$ là một đồng cấu và $u \in U$. Khi đó $u$ lũy đơn, nên $\varphi(u) = \varphi(u_u) = \varphi(u)_u$ theo @thm:jdgr-jordan, phần 2, và $\varphi(u)$ là một phần tử lũy đơn của $\mathbb{G}_m = \mathrm{GL}_1$. Một ma trận lũy đơn cỡ $1 \times 1$ là $1$. Vậy $\varphi(u) = 1$.
3. Ma trận $u$ có các hàng $(0, 1)$ và $(-1, 2)$ có vết $2$ và định thức $1$, nên $u$ lũy đơn. Ma trận $u - 1$ có các hàng $(-1, 1)$ và $(-1, 1)$, với hạt nhân sinh bởi $(1, 1)$. Thật vậy $u(1, 1) = (1, -1 + 2) = (1, 1)$.
:::

::: answer chk:jdgr-commutative
1. Ta có $g(3, 6)_s = g(3, 0)$ và $g(3, 6)_u = g(1, 6/3) = g(1, 2)$. Kiểm tra: $g(3, 0)g(1, 2) = g(3, 3 \cdot 2 + 0 \cdot 1) = g(3, 6)$. Ta cần $3 \neq 0$ trong $k$, để $g(3, 6)$ khả nghịch.
2. Ma trận $g$ có hai trị riêng $1$ và $2$, và $2 - 1 = 1 \neq 0$, nên $g$ chéo hóa được. Ma trận $h$ là ma trận đường chéo. Tích $gh$ có các hàng $(2, 1)$ và $(0, 2)$. Trị riêng duy nhất của tích này là $2$, và $gh \neq 2 \cdot 1$, nên $gh$ không chéo hóa được. Nếu $\pi_s$ là một đồng cấu trên $B_2$, thì $(gh)_s = g_sh_s = gh$, và $gh$ sẽ nửa đơn.
3. Nhóm này giao hoán, vì các ma trận $m$ giao hoán với nhau. Cho $g = \operatorname{diag}(t, m)$, và đặt $s = \operatorname{diag}(t, 1, 1)$ và $v = \operatorname{diag}(1, m)$. Khi đó $g = sv = vs$, ma trận $s$ là ma trận đường chéo, và $v$ lũy đơn. Theo tính duy nhất trong @lem:tnag-jordan, $g_s = s$ và $g_u = v$. Vậy $G_s = \{a = 0\}$, tập các ma trận $\operatorname{diag}(t, 1, 1)$, và $G_u = \{t = 1\}$, tập các ma trận $\operatorname{diag}(1, m)$. Ở đây $G \cong \mathbb{G}_m \times \mathbb{G}_a$, như @prop:jdgr-commutative, phần 3, nói.
:::

::: answer chk:jdgr-characteristic
1. Đặt $N_0 = u - 1 = 2E_{12}$. Khi đó $N_0^2 = 0$, nên $\log u = N_0 = 2E_{12}$. Khi đó $\varphi_u(t) = \exp(2tE_{12}) = 1 + 2tE_{12}$. Kiểm tra: $\varphi_u(1) = u$.
2. Đặt $N = E_{12} + E_{23} + E_{34}$. Khi đó $N^2 = E_{13} + E_{24}$, $N^3 = E_{14}$ và $N^4 = 0$. Trong đặc số $3$, $u^3 = 1 + N^3 = 1 + E_{14} \neq 1$ và $u^9 = 1 + N^9 = 1$, như trong chứng minh của @prop:jdgr-char-p-unipotent. Cấp chia hết $9$ và không bằng $1$ cũng không bằng $3$, nên cấp là $9$.
3. Tập này là ảnh của $\mathbb{F}_5 \subseteq \mathbb{G}_a$ dưới đẳng cấu $a \mapsto 1 + aE_{12}$ lên $U_2$. Tập $\mathbb{F}_5$ là một nhóm con của $k$, nên ảnh là một nhóm con. Ảnh có $5$ điểm, nên ảnh đóng. Một tập hữu hạn có nhiều hơn một điểm không bất khả quy, nên nhóm này không liên thông. Đây là nhóm $U_2(\mathbb{F}_5)$ của @prop:jdgr-char-p-unipotent, phần 3.
:::

::: answer chk:jdgr-elements
1. Cả hai đều có. Mỗi phần tử của $D_n$ là ma trận đường chéo, nên $(D_n)_s = D_n$. Một ma trận tam giác trên lũy đơn có các trị riêng, tức là các phần tử trên đường chéo của nó, bằng $1$. Vậy $(B_n)_u = U_n$, tập không điểm của các hàm $x_{ii} - 1$ trong $B_n$. Điều này phù hợp với @prop:jdgr-closed-sets, phần 1.
2. Cho $g$ có các hàng $(1, 1)$ và $(1, 2)$. Khi đó $\det g = 1$ và $t = \operatorname{tr} g = 3$, nên $t^2 - 4 = 5$. Nếu $5 \neq 0$ trong $k$, thì theo @prop:jdgr-sl2-classes, phần 1, lớp của $g$ là tập đóng $\{h \in \mathrm{SL}_2 : \operatorname{tr} h = 3\}$, và $g$ nửa đơn. Nếu $\operatorname{char} k = 5$, thì $t = 3 = -2$, và $g \neq -1$. Theo phần 3, lớp của $g$ là $C(-u)$, và lớp này không đóng: bao đóng của nó chứa $-1$. Thật vậy, trong đặc số $5$ ma trận $g + 1$ có các hàng $(2, 1)$ và $(1, 3)$, với định thức $5 = 0$, nên $-1$ là trị riêng duy nhất của $g$ và $g$ không chéo hóa được.
3. Vết của $g$ là $-2$. Nếu $5 \neq 0$ trong $k$, thì $g \neq -1$, nên $C(g) = C(-u)$, và $-1$ nằm trong bao đóng của lớp này theo @prop:jdgr-sl2-classes, phần 3. Nếu $\operatorname{char} k = 5$, thì $g = -1$, và $C(g) = \{-1\}$ đóng. Trong cả hai trường hợp, phần tử nửa đơn là $-1 = g_s$.
:::

::: answer chk:jdgr-next
1. Hàm mũ và hàm lôgarit (@eq:jdgr-exp-log), @prop:jdgr-char-zero-unipotent và @ex:jdgr-u3-log cần đặc số $0$. @prop:jdgr-char-p-unipotent và @ex:jdgr-order-four cần đặc số $p$. Các kết quả khác, @thm:jdgr-jordan, @prop:jdgr-lie, @thm:jdgr-kolchin, @cor:jdgr-unipotent-nilpotent, @prop:jdgr-commutative, @prop:jdgr-closed-sets và @prop:jdgr-sl2-classes, đúng trong mỗi đặc số. Một số ví dụ loại trừ một đặc số chỉ để làm cho một ma trận khả nghịch.
2. Cho $\operatorname{char} k = p > 0$, và cho $G = \mathbb{F}_p \subseteq \mathbb{G}_a$, tập không điểm của $t^p - t$. Nhóm này giao hoán và lũy đơn, nên $G_u = G$, và nhóm có $p$ điểm, nên không liên thông. Trong đặc số $0$ không có ví dụ nào, vì mỗi nhóm lũy đơn là liên thông (@prop:jdgr-char-zero-unipotent, phần 3).
3. Cho $G = \mathbb{G}_m \times U_3$, như nhóm con đóng gồm các ma trận $\operatorname{diag}(t, u)$ trong $\mathrm{GL}_4$. Nhóm này không lũy đơn: với $t \neq 1$, phần tử $\operatorname{diag}(t, 1)$, trong đó $1$ là phần tử đơn vị của $U_3$, là nửa đơn và khác $e$. Nhóm này không giao hoán, vì $1 + E_{12}$ và $1 + E_{23}$ không giao hoán với nhau trong $U_3$. Nhóm này lũy linh: $G \supseteq \{1\} \times Z \supseteq \{1\}$, với $Z = \{1 + cE_{13}\}$ là tâm của $U_3$, là một dãy tâm, vì $(G, G) = \{1\} \times (U_3, U_3) \subseteq \{1\} \times Z$ theo chứng minh của @cor:jdgr-unipotent-nilpotent.
:::

## Bài tập

::: solution exr:jdgr-triangular
Cho $\operatorname{char} k \neq 2$. Ma trận $g$ là tam giác trên với các phần tử trên đường chéo là $1$ và $-1$, và $1 \neq -1$. Vậy $g$ có hai trị riêng khác nhau và chéo hóa được, với các vectơ riêng $e_1$ và $(1, -2)$: thật vậy $g(1, -2) = (1 - 2, 2) = -(1, -2)$. Do đó $g_s = g$ và $g_u = 1$. Phần đường chéo $\operatorname{diag}(1, -1)$ không phải là $g$, như trong @ex:jdgr-borel.

Cho $\operatorname{char} k = 2$. Khi đó $-1 = 1$, nên $g = 1 + E_{12}$ lũy đơn. Do đó $g_s = 1$ và $g_u = g$.
:::

::: solution exr:jdgr-trace-test
Với $g \in \mathrm{GL}_2$, đa thức đặc trưng là $\chi_g = x^2 - (\operatorname{tr} g)x + \det g$. Ma trận $g$ lũy đơn khi và chỉ khi $1$ là trị riêng duy nhất của nó, nghĩa là khi $\chi_g = (x - 1)^2 = x^2 - 2x + 1$; khi đó $(g - 1)^2 = 0$ theo định lý Cayley-Hamilton. Điều này nói rằng $\operatorname{tr} g = 2$ và $\det g = 1$.

Trong $\mathrm{GL}_3$ đa thức đặc trưng có một hệ số thứ ba, là tổng của ba định thức con chính cỡ $2 \times 2$, và vết cùng định thức không xác định hệ số này. Cho $\operatorname{char} k \notin \{2, 3\}$ và $g = \operatorname{diag}(-\frac{1}{2}, -\frac{1}{2}, 4)$. Khi đó $\operatorname{tr} g = -1 + 4 = 3$ và $\det g = \frac{1}{4} \cdot 4 = 1$. Ma trận $g$ nửa đơn, và $g \neq 1$ vì $-\frac{1}{2} = 1$ sẽ cho $3 = 0$. Chỉ $e$ vừa nửa đơn vừa lũy đơn, nên $g$ không lũy đơn.
:::

::: solution exr:jdgr-finite-order
Theo @prop:lnag-embedding có một biểu diễn hữu tỉ đơn ánh $r$ của $G$. Khi đó $r(g)^m = 1$, nên đa thức tối tiểu của $r(g)$ chia hết $f = x^m - 1$. Ta có $f' = mx^{m-1}$ với $m \neq 0$ trong $k$, nên nghiệm duy nhất của $f'$ là $0$, và $f(0) = -1 \neq 0$. Vậy $f$ và $f'$ không có nghiệm chung, và $f$ có $m$ nghiệm khác nhau. Khi đó đa thức tối tiểu của $r(g)$ có các nghiệm khác nhau, nên $r(g)$ chéo hóa được, và $g$ nửa đơn theo @thm:jdgr-jordan.

Điều kiện về $m$ là cần thiết. Trong đặc số $p > 1$ phần tử $u = 1 + E_{12}$ có cấp $p$, và $p = 0$ trong $k$. Phần tử này lũy đơn và $u \neq 1$, nên không nửa đơn.
:::

::: solution exr:jdgr-unipotent-images
*Nhóm con đóng.* Cho $K \subseteq H$ là một nhóm con đóng và $i \colon K \to H$ là phép nhúng. Theo @thm:jdgr-jordan, phần 2, $i(h_u) = i(h)_u$ với $h \in K$. Vậy các phần của $h$ trong $K$ và trong $H$ là như nhau, và $h$ lũy đơn trong $K$ khi và chỉ khi $h$ lũy đơn trong $H$.

*Ảnh.* Theo @prop:lnag-image, $\varphi(U)$ là một nhóm con đóng của $H$. Với $u \in U$ ta có $\varphi(u) = \varphi(u_u) = \varphi(u)_u$ theo @thm:jdgr-jordan, phần 2. Vậy $\varphi(u)$ lũy đơn trong $H$, và do đó trong $\varphi(U)$.

*Tích.* Cho $w = (u, u') \in U \times U'$, và cho $\mathrm{pr}_1$ và $\mathrm{pr}_2$ là các phép chiếu. Các phép chiếu là các đồng cấu, nên $\mathrm{pr}_1(w_s) = (\mathrm{pr}_1 w)_s = u_s = e$, và theo cách tương tự $\mathrm{pr}_2(w_s) = u'_s = e$. Vậy $w_s = (e, e)$, và $w$ lũy đơn.
:::

::: solution exr:jdgr-dim-zero-unipotent
Theo @exr:lnag-dim-zero, một nhóm có số chiều $0$ là hữu hạn, và một nhóm liên thông có số chiều $0$ là tầm thường. Trong đặc số $0$ một nhóm lũy đơn là liên thông theo @prop:jdgr-char-zero-unipotent, phần 3, nên một nhóm lũy đơn có số chiều $0$ là tầm thường.

Trong đặc số $p > 0$ nhóm $U_2(\mathbb{F}_p) = \{1 + aE_{12} : a \in \mathbb{F}_p\}$ có $p$ phần tử, và nhóm này lũy đơn theo @prop:jdgr-char-p-unipotent, phần 3. Nhóm này có số chiều $0$, vì nó hữu hạn.
:::

::: solution exr:jdgr-ad-semisimple
Ma trận của $\operatorname{Ad}(g)$ trong cơ sở gồm các $E_{ij}$ có các phần tử là các đa thức theo các phần tử của $g$ và theo $1/\det g$, và $\operatorname{Ad}(gh) = \operatorname{Ad}(g)\operatorname{Ad}(h)$. Vậy $\operatorname{Ad} \colon \mathrm{GL}_n \to \mathrm{GL}(\mathfrak{gl}_n)$ là một đồng cấu nhóm đại số. Theo @thm:jdgr-jordan, phần 2,

$$\operatorname{Ad}(g)_s = \operatorname{Ad}(g_s), \qquad \operatorname{Ad}(g)_u = \operatorname{Ad}(g_u).$$

Ta cần một sự kiện: một ma trận $z$ với $zX = Xz$ với mọi $X \in \mathfrak{gl}_n$ là một vô hướng. Thật vậy, $zE_{ii} = E_{ii}z$ nói rằng hàng thứ $i$ và cột thứ $i$ của $z$ bằng $0$ ngoài đường chéo, và $zE_{ij} = E_{ij}z$ cho $z_{ii} = z_{jj}$.

*Nửa đơn.* Nếu $g$ nửa đơn, thì $\operatorname{Ad}(g) = \operatorname{Ad}(g_s) = \operatorname{Ad}(g)_s$ nửa đơn. Trực tiếp: với $g = xdx^{-1}$, trong đó $d = \operatorname{diag}(d_1, \dots, d_n)$, các ma trận $xE_{ij}x^{-1}$ tạo thành một cơ sở gồm các vectơ riêng, với các trị riêng $d_id_j^{-1}$. Ngược lại, cho $\operatorname{Ad}(g)$ nửa đơn. Khi đó $\operatorname{Ad}(g_u) = \operatorname{Ad}(g)_u = 1$, nên $g_u$ giao hoán với mọi ma trận và là một vô hướng $c \cdot 1$. Vô hướng này lũy đơn, nên $c = 1$. Do đó $g = g_s$.

*Lũy đơn.* Toán tử $\operatorname{Ad}(g)$ lũy đơn khi và chỉ khi $\operatorname{Ad}(g_s) = \operatorname{Ad}(g)_s = 1$, nghĩa là khi $g_s = c \cdot 1$ là một vô hướng. Khi đó $g = cg_u$ với $g_u$ lũy đơn. Ngược lại, nếu $g = cu$ với $u$ lũy đơn, thì $c \cdot 1$ nửa đơn và giao hoán với $u$, nên $g_s = c \cdot 1$ theo tính duy nhất trong @lem:tnag-jordan, và $\operatorname{Ad}(g) = \operatorname{Ad}(u)$ lũy đơn. Vậy với $n \ge 2$, toán tử $\operatorname{Ad}$ chỉ thấy $g$ sai khác một vô hướng, và hạt nhân của nó là nhóm các ma trận vô hướng.
:::

::: solution exr:jdgr-orthogonal
*Ba quy tắc.* Cho $g = g_sg_u$ như trong @lem:tnag-jordan, với $g_s = xdx^{-1}$ và $d$ là ma trận đường chéo.

- Chuyển vị: $g^{\mathsf T} = g_u^{\mathsf T}g_s^{\mathsf T} = g_s^{\mathsf T}g_u^{\mathsf T}$, vì $g_s$ và $g_u$ giao hoán với nhau. Ma trận $g_s^{\mathsf T} = (x^{\mathsf T})^{-1}dx^{\mathsf T}$ chéo hóa được, và $g_u^{\mathsf T} - 1 = (g_u - 1)^{\mathsf T}$ lũy linh.
- Nghịch đảo: $g^{-1} = g_s^{-1}g_u^{-1}$, và hai thừa số giao hoán với nhau. Ma trận $g_s^{-1} = xd^{-1}x^{-1}$ chéo hóa được, và $g_u^{-1} - 1 = -g_u^{-1}(g_u - 1)$ là tích của hai ma trận giao hoán với nhau, trong đó một ma trận lũy linh, nên tích này lũy linh.
- Liên hợp: $ygy^{-1} = (yg_sy^{-1})(yg_uy^{-1})$, các thừa số giao hoán với nhau, $yg_sy^{-1} = (yx)d(yx)^{-1}$, và $yg_uy^{-1} - 1 = y(g_u - 1)y^{-1}$ lũy linh.

Trong mỗi trường hợp, tính duy nhất trong @lem:tnag-jordan cho quy tắc, đối với phần nửa đơn và đối với phần lũy đơn.

*Các phần nằm trong nhóm.* Điều kiện $g^{\mathsf T}Bg = B$ nói rằng $g = B^{-1}(g^{\mathsf T})^{-1}B$. Áp dụng ba quy tắc cho vế phải:

$$g_s = \big(B^{-1}(g^{\mathsf T})^{-1}B\big)_s = B^{-1}\big((g_s)^{\mathsf T}\big)^{-1}B.$$

Vậy $g_s^{\mathsf T}Bg_s = B$, và theo cách tương tự $g_u^{\mathsf T}Bg_u = B$. Với $B$ đối xứng đây là nhóm trực giao, và với $B = J_m$ đây là nhóm symplectic. @thm:jdgr-jordan, phần 3, cho cùng kết quả này với mỗi nhóm con đóng, mà không cần tính toán.
:::

::: solution exr:jdgr-noncommutative-semisimple
Cho $P = \{x_1 + x_2 + x_3 = 0\}$ với cơ sở $f_1 = e_1 - e_2$ và $f_2 = e_2 - e_3$. Chu trình độ dài $3$ $c \colon e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$ đưa $f_1$ đến $f_2$ và $f_2$ đến $e_3 - e_1 = -f_1 - f_2$. Phép chuyển trí $\tau$ của $e_1$ và $e_2$ đưa $f_1$ đến $-f_1$ và $f_2$ đến $e_1 - e_3 = f_1 + f_2$. Vậy ma trận của $c$ và của $\tau$ là

$$c = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}, \qquad \tau = \begin{pmatrix} -1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad c\tau = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}, \qquad \tau c = \begin{pmatrix} 1 & 0 \\ 1 & -1 \end{pmatrix}.$$

Vậy $c\tau \neq \tau c$. Hạt nhân của $S_3 \to \mathrm{GL}_2$ là một nhóm con chuẩn tắc, nên hạt nhân này là $1$, nhóm $A_3$ gồm các chu trình độ dài $3$, hoặc $S_3$. Hạt nhân không chứa $c$, nên hạt nhân là $1$, và $G \cong S_3$. Nhóm $G$ hữu hạn, nên $G$ đóng.

Các phần tử của $G$ có cấp $1$, $2$ và $3$, và các số này khác $0$ trong $k$. Theo @exr:jdgr-finite-order mọi phần tử của $G$ là nửa đơn. Nếu $yGy^{-1} \subseteq D_2$ với một $y$ nào đó, thì $G$ sẽ giao hoán. Vậy $G$ không liên hợp với một nhóm con của $D_2$. @lem:jdgr-common-basis cần các toán tử giao hoán với nhau, và $c$ và $\tau$ không giao hoán với nhau. Vậy với các nhóm không giao hoán, "mọi phần tử là nửa đơn" không cho một dạng đường chéo chung.

Điều kiện về đặc số là cần thiết. Trong đặc số $3$ ta có $\chi_c = x^2 + x + 1 = (x - 1)^2$, nên $c \neq 1$ lũy đơn. Trong đặc số $2$ ma trận $\tau = 1 + E_{12}$ lũy đơn.
:::

::: solution exr:jdgr-order-unipotent
Viết $u = 1 + N$ với $N$ lũy linh. Các khối Jordan của $u$ và của $N$ có cùng các cỡ. Một khối Jordan lũy linh cỡ $l$ có lũy thừa bậc $(l - 1)$ $\neq 0$ và lũy thừa bậc $l$ bằng $0$. Vì $N$ là ma trận chéo khối với các khối Jordan của nó, $N^j = 0$ khi và chỉ khi $j \ge m$.

Theo chứng minh của @prop:jdgr-char-p-unipotent, phần 1, $u^{p^r} = 1 + N^{p^r}$ với mỗi $r$. Ma trận này bằng $1$ với $p^r \ge n$, nên cấp của $u$ chia hết một lũy thừa của $p$, và cấp đó là một lũy thừa $p^r$. Khi đó $u^{p^r} = 1$ khi và chỉ khi $N^{p^r} = 0$, nghĩa là khi $p^r \ge m$. Vậy cấp là $p^r$ với $r$ nhỏ nhất sao cho $p^r \ge m$. Vì $u \neq 1$, ta có $m \ge 2$ và $r \ge 1$.

Ví dụ, trong đặc số $2$ một khối cỡ $3$ cho cấp $4$ (@ex:jdgr-order-four), và trong đặc số $3$ một khối cỡ $4$ cho cấp $9$ (@chk:jdgr-characteristic). Trong đặc số $p$ cấp là $p$ khi và chỉ khi mọi khối có cỡ không quá $p$.
:::

::: solution exr:jdgr-sl2-cone
Một ma trận $N$ cỡ $2 \times 2$ lũy linh khi và chỉ khi $\chi_N = x^2$, nghĩa là khi $\operatorname{tr} N = 0$ và $\det N = 0$. Một ma trận có vết $0$ có các hàng $(a, b)$ và $(c, -a)$, và định thức của ma trận này là $-a^2 - bc$. Vậy các ma trận lũy linh là các ma trận có dạng này với $a^2 + bc = 0$. Với một $N$ như vậy,

$$\det(1 + N) = (1 + a)(1 - a) - bc = 1 - (a^2 + bc) = 1,$$

nên $1 + N \in \mathrm{SL}_2$, và $1 + N$ lũy đơn. Ngược lại, với $g \in (\mathrm{SL}_2)_u$ ma trận $g - 1$ lũy linh. Vậy $N \mapsto 1 + N$ là một song ánh lên $(\mathrm{SL}_2)_u$. Ánh xạ này và ánh xạ ngược $g \mapsto g - 1$ cho bởi các đa thức, nên ánh xạ này là một đẳng cấu đa tạp, như trong @prop:jdgr-closed-sets, phần 3.

*Đa thức bất khả quy.* Một phân tích của đa thức thuần nhất $a^2 + bc$ có hai nhân tử tuyến tính $(\alpha a + \beta b + \gamma c)(\alpha' a + \beta' b + \gamma' c)$. Hệ số của $b^2$ cho $\beta\beta' = 0$. Ta có thể lấy $\beta = 0$; khi đó hệ số $\beta'\gamma$ của $bc$ là $1$, nên $\beta' \neq 0$ và $\gamma \neq 0$, và hệ số $\gamma\gamma'$ của $c^2$ cho $\gamma' = 0$. Hệ số $\alpha\beta'$ của $ab$ cho $\alpha = 0$, và hệ số $\alpha'\gamma$ của $ac$ cho $\alpha' = 0$. Khi đó hệ số $\alpha\alpha'$ của $a^2$ là $0$, không phải $1$. Lập luận này đúng trong mỗi đặc số.

Vậy iđêan $(a^2 + bc)$ của $k[a, b, c]$ là nguyên tố, và theo Nullstellensatz iđêan này là iđêan của tập không điểm $Z$ của nó. Do đó $Z$ bất khả quy, và $k[Z] = k[a, b, c]/(a^2 + bc)$. Trong trường các thương của $k[Z]$ ta có $c = -a^2/b$, và $a$ và $b$ độc lập đại số, vì không phần tử khác không nào của $k[a, b]$ là bội của $a^2 + bc$. Vậy $\dim Z = 2$. Điều này phù hợp với phần 3 của @exr:lnag-nilpotent-orbits với $n = 2$: quỹ đạo của $E_{12}$ có số chiều $n^2 - n = 2$.
:::

::: solution exr:jdgr-compute
Gói phần mềm tính toán với các phần tử chính xác của $\mathbb{F}_7$. Lời gọi `Decompose(F, g)`, với `F = hopf.NewFp(7)`, trả về $g_s$ và $g_u$. Trước hết hàm này tìm đa thức đặc trưng $\chi$ bằng `CharPoly` và căn $P = \operatorname{rad}\chi$ của nó, tức là tích của các nhân tử bất khả quy chuẩn hóa khác nhau, bằng `Radical`. Sau đó hàm chạy phương pháp Newton $S \mapsto S - P(S)P'(S)^{-1}$ từ $S = g$. Phương pháp này cho một đa thức $S$ theo $g$ với $P(S) = 0$ và $S - g$ lũy linh. Vì $P$ có các nghiệm khác nhau, $S$ nửa đơn, và $S$ giao hoán với $g$. Vậy $S = g_s$ theo tính duy nhất trong @thm:minp-jordan-chevalley, áp dụng trên một bao đóng đại số của $\mathbb{F}_7$, nơi đa thức đặc trưng phân rã. Các phần tử của $S$ nằm trong $\mathbb{F}_7$, cũng khi các trị riêng không nằm trong $\mathbb{F}_7$. Cuối cùng $g_u = g_s^{-1}g$. Phép thử `TestExercise` kiểm tra các giá trị dưới đây. Phép thử `TestRandom` kiểm tra phương pháp trên các ma trận ngẫu nhiên trên $\mathbb{Q}$ và trên $\mathbb{F}_p$ với $p = 2, 3, 5, 7$. Các phép thử `TestSymplectic` (với $p = 2, 3, 5, 7$) và `TestOrthogonal` (với $p = 3, 5, 7$) kiểm tra rằng các phần của một ma trận symplectic hoặc trực giao lại là symplectic hoặc trực giao.

Các hàm in một đa thức với số hạng tự do ở đầu.

| Ma trận | Các hàng | Đa thức đặc trưng |
| --- | --- | --- |
| $g$ | $(4, 2, 4, 4)$, $(5, 2, 3, 3)$, $(5, 2, 4, 2)$, $(3, 3, 3, 4)$ | $x^4 + 2x^2 + 1 = (x^2 + 1)^2$ |
| $g_s$ | $(4, 2, 3, 4)$, $(4, 3, 1, 4)$, $(5, 2, 4, 2)$, $(4, 2, 4, 3)$ | $(x^2 + 1)^2$ |
| $g_u$ | $(3, 5, 3, 5)$, $(1, 0, 1, 6)$, $(0, 0, 1, 0)$, $(1, 6, 2, 0)$ | $(x - 1)^4$ |
| $h$ | $(5, 6, 6, 0)$, $(1, 0, 6, 3)$, $(6, 1, 4, 4)$, $(4, 3, 6, 6)$ | $x^4 + 6x^3 + 6x + 1 = (x - 1)^2(x - 2)(x - 4)$ |
| $h_s$ | $(5, 3, 2, 5)$, $(1, 2, 4, 2)$, $(6, 1, 4, 4)$, $(4, 0, 2, 4)$ | $(x - 1)^2(x - 2)(x - 4)$ |
| $h_u$ | $(1, 3, 4, 2)$, $(0, 6, 2, 1)$, $(0, 0, 1, 0)$, $(0, 3, 4, 3)$ | $(x - 1)^4$ |

1. Với $g$, căn là $x^2 + 1$. Các số chính phương trong $\mathbb{F}_7$ là $0$, $1$, $2$ và $4$, nên $-1 = 6$ không là số chính phương, và $x^2 + 1$ bất khả quy trên $\mathbb{F}_7$. Ta có $g_s^2 + 1 = 0$. Vậy các trị riêng của $g_s$ là các nghiệm $\pm i$ của $x^2 + 1$, và các nghiệm này không nằm trong $\mathbb{F}_7$. Do đó $g_s$ không chéo hóa được trên $\mathbb{F}_7$. Trên $\mathbb{F}_{49} = \mathbb{F}_7(i)$ đa thức tối tiểu $x^2 + 1 = (x - i)(x + i)$ của $g_s$ có hai nghiệm khác nhau, nên $g_s$ chéo hóa được trên trường đó. Bản thân ma trận $g$ không nửa đơn: $g^2 + 1$ có hạng $2$.
2. Ma trận $g_u - 1$ có hạng $2$ và bình phương của ma trận này bằng $0$, nên $g_u$ có hai khối Jordan cỡ $2$. Khi đó $g_u^7 = 1 + (g_u - 1)^7 = 1$, như @prop:jdgr-char-p-unipotent, phần 1, dự đoán vì $7 \ge 4$, và theo @exr:jdgr-order-unipotent cấp là $7$.
3. Các ma trận $h$, $h_s$ và $h_u$ thỏa mãn $x^{\mathsf T}Jx = J$. Ma trận $h_s - 1$ có hạng $2$, và $h_s - 2$ và $h_s - 4$ có hạng $3$, nên $h_s$ có các trị riêng $1, 1, 2, 4$ trong $\mathbb{F}_7$ và chéo hóa được trên $\mathbb{F}_7$. Các trị riêng $2$ và $4 = 2^{-1}$ tạo thành một cặp, như điều phải xảy ra với một ma trận symplectic. Ma trận $h_u - 1$ có hạng $1$ và bình phương $0$. Phép thử dựng $h = ydvy^{-1}$ với $d = \operatorname{diag}(2, 1, 4, 1)$, $v = 1 + E_{24}$ và $y$ là tích của ba phép co dịch symplectic, và phép thử kiểm tra $h_s = ydy^{-1}$ và $h_u = yvy^{-1}$.

Phần nửa đơn của $g$ không phải là phần đường chéo của $g$, và phần nửa đơn của $h$ không phải là phần đường chéo của $h$. Phương pháp này không cần trị riêng nào, nên phương pháp đúng trên trường của các phần tử ma trận, cũng với $g$, là ma trận có các trị riêng chỉ nằm trong $\mathbb{F}_{49}$.
:::

::: solution exr:jdgr-lean
```lean
import Mathlib

example (f : Module.End ℚ (Fin 3 → ℚ)) :
    ∃ n s : Module.End ℚ (Fin 3 → ℚ),
      IsNilpotent n ∧ s.IsSemisimple ∧ Commute n s ∧ f = n + s := by
  obtain ⟨n, hn, s, hs, hnil, hss, hf⟩ := f.exists_isNilpotent_isSemisimple
  have hsf : Commute s f := (Algebra.commute_of_mem_adjoin_self hs).symm
  exact ⟨n, s, hnil, hss, (Algebra.commute_of_mem_adjoin_singleton_of_commute hn hsf).symm, hf⟩
```

Trường $\mathbb{Q}$ hoàn thiện và $\mathbb{Q}^3$ có số chiều hữu hạn, nên `Module.End.exists_isNilpotent_isSemisimple` áp dụng được. Định lý này cho $n$ và $s$ với `hn : n ∈ Algebra.adjoin ℚ {f}` và `hs : s ∈ Algebra.adjoin ℚ {f}`, nên cả $n$ và $s$ là các đa thức theo $f$, như trong @thm:minp-jordan-chevalley. Một phần tử của đại số con sinh bởi $f$ giao hoán với $f$ (`Algebra.commute_of_mem_adjoin_self`), nên $s$ giao hoán với $f$. Một phần tử của đại số con sinh bởi $f$ giao hoán với mỗi phần tử giao hoán với $f$ (`Algebra.commute_of_mem_adjoin_singleton_of_commute`), nên $n$ giao hoán với $s$. Chứng minh này đã được kiểm tra với Mathlib trên máy thử của chúng tôi.
:::

::: solution exr:jdgr-burnside-real
1. Ta có $J^2 = -1$, nên $(a + bJ)(c + dJ) = (ac - bd) + (ad + bc)J$, và $A$ là một đại số con với $1 \in A$. Đại số con này có số chiều $2$, còn $\operatorname{End}(\mathbb{R}^2)$ có số chiều $4$, nên $A \neq \operatorname{End}(\mathbb{R}^2)$. Một đường thẳng $\mathbb{R}v$ bất biến dưới $A$ sẽ bất biến dưới $J$, và $v$ sẽ là một vectơ riêng thực của $J$. Nhưng $\chi_J = x^2 + 1$ không có nghiệm thực. Vậy $\mathbb{R}^2$ là một $A$-môđun đơn, và kết luận của @lem:jdgr-burnside không đúng. Bước không đúng là bổ đề Schur ở dạng của @prop:ssm-schur-closed: ánh xạ $J$ là $A$-tuyến tính, vì $A$ giao hoán, nhưng $J$ không phải là một vô hướng thực.
2. Nhóm $\{1 + tE_{12}\}$ cố định $e_1$. Bây giờ cho $F$ là một trường, cho $\Gamma \subseteq \mathrm{GL}_n(F)$ là một nhóm gồm các ma trận lũy đơn, và cho $K$ là một bao đóng đại số của $F$. Với một trường $L \supseteq F$, cho $V_L$ là tập các $v \in L^n$ với $(\gamma - 1)v = 0$ với mọi $\gamma \in \Gamma$. Các hàng của mọi ma trận $\gamma - 1$ sinh ra một không gian con của $F^n$. Chọn hữu hạn phần tử $\gamma_1, \dots, \gamma_r$ mà các hàng của các ma trận $\gamma_i - 1$ sinh ra không gian con đó, và xếp chồng các ma trận $\gamma_i - 1$ thành một ma trận $M$ trên $F$. Mỗi hàng của mỗi $\gamma - 1$ là một tổ hợp $F$-tuyến tính của các hàng của $M$, nên $V_L = \{v \in L^n : Mv = 0\}$, và $\dim_L V_L = n - \operatorname{rank} M$. Hạng được tìm bằng phép khử hàng bên trong $F$, nên hạng là như nhau trên $F$ và trên $K$. Do đó $\dim_F V_F = \dim_K V_K$. Nhóm $\Gamma \subseteq \mathrm{GL}_n(K)$ gồm các ma trận lũy đơn, nên $V_K \neq 0$ theo @thm:jdgr-kolchin, phần 1. Vậy $V_F \neq 0$, và $\Gamma$ cố định một vectơ khác không của $F^n$. Khi đó phép quy nạp trong chứng minh của phần 2 đúng trên $F$, và cho một cơ sở của $F^n$ trong đó $\Gamma$ là tam giác trên với $1$ trên đường chéo.
:::

::: solution exr:jdgr-unipotent-variety
1. Theo chứng minh của @cor:jdgr-unipotent-nilpotent, phần tử $(N^m)_{ij}$ bằng $0$ trừ khi $j - i \ge m$. Phần tử $(N^{n-1})_{1n}$ là tổng của các tích $N_{1l_1}N_{l_1l_2} \cdots N_{l_{n-2}n}$ với $1 < l_1 < \dots < l_{n-2} < n$, và dãy duy nhất như vậy là $l_i = i + 1$. Vậy $N^{n-1} = \big(\prod_i N_{i, i+1}\big)E_{1n} \neq 0$, còn $N^n = 0$. Do đó dạng Jordan của $N$ có một khối cỡ $n$, và $N = x(u_0 - 1)x^{-1}$ với một $x$ nào đó. Do đó $1 + N \in C(u_0)$. Tập $O$ gồm các $N \in \mathfrak{n}_n$ với $\prod_i N_{i, i+1} \neq 0$ là một tập con mở khác rỗng của đa tạp bất khả quy $\mathfrak{n}_n \cong k^{n(n-1)/2}$, nên $O$ trù mật. Do đó $1 + O$ trù mật trong $1 + \mathfrak{n}_n = U_n$, và $U_n \subseteq \overline{C(u_0)}$.
2. Cho $Z = \overline{C(u_0)}$. Mỗi phép liên hợp là một phép đồng phôi của $\mathrm{GL}_n$ đưa $C(u_0)$ lên chính nó, nên phép liên hợp đó đưa $Z$ lên chính nó. Mỗi ma trận lũy đơn $g$ liên hợp với một phần tử của $U_n$, theo @thm:jdgr-kolchin, phần 2, áp dụng cho nhóm các lũy thừa của $g$. Vậy $(\mathrm{GL}_n)_u \subseteq Z$. Ngược lại, $(\mathrm{GL}_n)_u$ đóng (@prop:jdgr-closed-sets, phần 1) và chứa $C(u_0)$, nên $Z \subseteq (\mathrm{GL}_n)_u$. Lớp $C(u_0)$ là ảnh của đa tạp bất khả quy $\mathrm{GL}_n$ dưới cấu xạ $x \mapsto xu_0x^{-1}$, nên lớp này bất khả quy, và bao đóng $Z = (\mathrm{GL}_n)_u$ của lớp này cũng bất khả quy.
3. Theo @prop:jdgr-closed-sets, phần 3, ánh xạ $N \mapsto 1 + N$ đưa quỹ đạo của $u_0 - 1$, một khối Jordan cỡ $n$, lên $C(u_0)$, và ánh xạ này giữ số chiều. Theo @exr:lnag-nilpotent-orbits, phần 3, quỹ đạo này có số chiều $n^2 - n$. Lớp này mở và trù mật trong bao đóng $(\mathrm{GL}_n)_u$ của nó (@prop:lnag-orbit, phần 1), nên $\dim (\mathrm{GL}_n)_u = n^2 - n$. Với $n = 2$ đây là mặt nón của @exr:jdgr-sl2-cone, vì một ma trận lũy đơn có định thức $1$.
:::

::: solution exr:jdgr-gln-classes
1. Viết $g = xJx^{-1}$ với $J$ ở dạng Jordan, $J = D + M$, trong đó $D$ là phần đường chéo và $M$ có các phần tử khác không, tất cả bằng $1$, trên đường chéo ngay phía trên đường chéo chính. Trên mỗi khối Jordan $D$ là một vô hướng, nên $D$ và $M$ giao hoán với nhau, và $J_s = D$. Theo quy tắc liên hợp, $g_s = xDx^{-1}$. Với $s \neq 0$ cho $d(s) = \operatorname{diag}(1, s^{-1}, \dots, s^{1-n})$. Khi đó $(d(s)Jd(s)^{-1})_{ij} = s^{j-i}J_{ij}$, nên $d(s)Jd(s)^{-1} = D + sM$. Ánh xạ $\beta(s) = x(D + sM)x^{-1}$ là một cấu xạ $k \to \mathrm{GL}_n$, vì $\det(D + sM) = \det D \neq 0$. Với $s \neq 0$ giá trị của ánh xạ này là $(xd(s))J(xd(s))^{-1} \in C(g)$. Tập $k \setminus \{0\}$ trù mật trong $k$, nên, như trong chứng minh của @prop:jdgr-sl2-classes,
   $$g_s = \beta(0) \in \beta\big(\overline{k \setminus \{0\}}\big) \subseteq \overline{\beta(k \setminus \{0\})} \subseteq \overline{C(g)}.$$
2. Cho $m(x) = (x - \lambda_1) \cdots (x - \lambda_r)$ và cho $Z$ là tập các $y \in \mathrm{GL}_n$ với $\chi_y = \chi_g$ và $m(y) = 0$. Các hệ số của $\chi_y$ và các phần tử của $m(y)$ là các đa thức theo các phần tử của $y$, nên $Z$ đóng. Mỗi liên hợp của $g$ nằm trong $Z$. Ngược lại, cho $y \in Z$. Đa thức $m$ có các nghiệm khác nhau và $m(y) = 0$, nên $y$ chéo hóa được, với các trị riêng nằm trong số các $\lambda_i$. Bội của $\lambda_i$ là bội của $\lambda_i$ trong $\chi_y = \chi_g$. Vậy $y$ và $g$ liên hợp với cùng một ma trận đường chéo, và $y \in C(g)$. Do đó $C(g) = Z$ đóng.
3. Nếu $g$ nửa đơn, thì $C(g)$ đóng theo phần 2. Nếu $C(g)$ đóng, thì $g_s \in C(g)$ theo phần 1, nên $g = yg_sy^{-1}$ với một $y$ nào đó, và $g$ nửa đơn vì $g$ là liên hợp của một ma trận nửa đơn. Với $g = u$ lũy đơn, điều này cho lại rằng $\{1\}$ là lớp lũy đơn đóng duy nhất, như trong @exr:lnag-nilpotent-orbits.
:::

::: solution exr:jdgr-log-unipotent
1. Tập $\mathcal{N} = \{N : N^n = 0\}$ đóng trong $\mathfrak{gl}_n$, và $(\mathrm{GL}_n)_u = \{g : (g - 1)^n = 0\}$ đóng trong $\mathrm{GL}_n$. Trên các tập này $\exp N = \sum_{m < n} N^m/m!$ và $\log g = \sum_{0 < m < n} (-1)^{m+1}(g - 1)^m/m$ cho bởi các đa thức, nên $\exp$ và $\log$ là các cấu xạ. Hai cấu xạ này là ngược của nhau theo @eq:jdgr-exp-log và quy tắc thế của Mục 3.6.
2. Cho $u \in U$ và $N = \log u$. Theo @prop:jdgr-char-zero-unipotent, phần 1, và chứng minh của mệnh đề đó, $\exp(tN) \in U$ với mọi $t \in k$. Cho $f \in J_U$. Hàm $f$ là một đa thức theo các phần tử ma trận và theo $1/\det$, và $\det \exp(tN) = 1$. Vậy $F(t) = f(\exp(tN))$ là một đa thức theo $t$, với giá trị $0$ tại mỗi $t \in k$. Vì $k$ vô hạn, $F = 0$ trong $k[t]$. Áp dụng đồng cấu vành $k[t] \to k[\varepsilon]$ với $t \mapsto \varepsilon$ và $\varepsilon^2 = 0$. Đồng cấu này đưa $\exp(tN)$ đến $1 + \varepsilon N$, và $f$ giao hoán với đồng cấu này, nên $f(1 + \varepsilon N) = 0$. Điều này đúng với mọi $f \in J_U$, nên $N \in \mathfrak{u}$ theo @thm:lnag-lie-algebra, phần 1.
3. Theo bước 2, $\log(U) \subseteq \mathfrak{u}$. Theo bước 1, $\log$ là một đẳng cấu từ $(\mathrm{GL}_n)_u$ lên tập đóng $\mathcal{N}$, và $U$ đóng trong $(\mathrm{GL}_n)_u$, nên $\log(U)$ đóng trong $\mathfrak{gl}_n$, và $\log(U)$ đẳng cấu với $U$. Theo @prop:jdgr-char-zero-unipotent, phần 3, nhóm $U$ liên thông, nên $U$ bất khả quy (@thm:lnag-identity-component). Vậy $\log(U)$ là một tập con đóng bất khả quy của không gian tuyến tính $\mathfrak{u}$, và $\dim \log(U) = \dim U = \dim \mathfrak{u}$ theo @thm:lnag-lie-algebra, phần 2. Một tập con đóng bất khả quy của một đa tạp bất khả quy có cùng số chiều là toàn bộ đa tạp đó. Vậy $\log(U) = \mathfrak{u}$. Khi đó $\exp$ đưa $\mathfrak{u}$ lên $U$, và các thu hẹp của $\exp$ và $\log$ là các cấu xạ ngược của nhau giữa các tập đóng $\mathfrak{u}$ và $U$.

Ví dụ, với $U = U_3$ ta được $\mathfrak{u} = \mathfrak{n}_3$, tập các ma trận tam giác trên ngặt, và @ex:jdgr-u3-log tính $\log$ trên tập đó. Milne chứng minh kết quả này, và chứng minh rằng $\exp$ là một đẳng cấu nhóm khi $U$ giao hoán [@milne2015a, Proposition 15.31]. Trong đặc số $p$ các chuỗi không tồn tại, và kết quả không đúng: nhóm $U_2(\mathbb{F}_p)$ của @prop:jdgr-char-p-unipotent, phần 3, có $p$ điểm, nhưng đại số Lie của nhóm này có số chiều $0$ theo @thm:lnag-lie-algebra, phần 2.
:::
