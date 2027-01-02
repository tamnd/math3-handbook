---
title: "Nhóm lũy đơn"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/04-jdgr-unipotent.md
source_hash: "04400a5e"
translator: agent
reviewed_by: ""
---

Một nhóm mà mọi phần tử đều lũy đơn có thể đưa về dạng tam giác trên với $1$ trên đường chéo. Chứng minh chỉ dùng vết và một định lý về đại số ma trận, và chứng minh này dùng được cho các nhóm ma trận trừu tượng. Do đó một nhóm như vậy là lũy linh.

::: definition def:jdgr-unipotent-group (Nhóm lũy đơn) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Một nhóm đại số $G$ là một **nhóm lũy đơn** khi mỗi phần tử của $G$ là lũy đơn, nghĩa là $G = G_u$.
:::

Theo @thm:jdgr-jordan, phần 3, một nhóm con đóng của $\mathrm{GL}_n$ là lũy đơn khi và chỉ khi các phần tử của nhóm con đó là các ma trận lũy đơn. Vậy $U_n$ lũy đơn, và mỗi nhóm con đóng của một nhóm lũy đơn cũng vậy. Nhóm $\mathbb{G}_a$ lũy đơn, vì $a \mapsto 1 + aE_{12}$ là một đẳng cấu lên $U_2$. Nhóm $\mathbb{G}_m = \mathrm{GL}_1$ không lũy đơn, vì một ma trận lũy đơn cỡ $1 \times 1$ là $1$.

## Định lý Burnside

Cho $V$ là một không gian vectơ hữu hạn chiều, và cho $A \subseteq \operatorname{End}(V)$ là một đại số con với $1 \in A$. Khi đó $V$ là một $A$-môđun. Môđun này là một [[simple-module|môđun đơn]] khi $V \neq 0$ và các không gian con bất biến dưới $A$ chỉ có $0$ và $V$.

::: lemma lem:jdgr-burnside (Định lý Burnside về đại số ma trận) {lean="none: Mathlib has the Jacobson density theorem jacobson_density, but not this corollary for subalgebras of End(V)"}
Cho $k$ đóng đại số, cho $V$ là một không gian hữu hạn chiều trên $k$, và cho $A \subseteq \operatorname{End}(V)$ là một đại số con với $1 \in A$. Nếu $V$ là một $A$-môđun đơn, thì $A = \operatorname{End}(V)$.
:::

Đây là **định lý Burnside về đại số ma trận**. Trường phải đóng đại số: các phép quay của $\mathbb{R}^2$ sinh ra một đại số con thực sự của $\operatorname{End}(\mathbb{R}^2)$, và chúng không giữ cố định đường thẳng nào (@exr:jdgr-burnside-real).

::: proof
Cho $v_1, \dots, v_n$ là một cơ sở của $V$, và cho $M = V^n$, một $A$-môđun với $a(m_1, \dots, m_n) = (am_1, \dots, am_n)$. Môđun này là một tổng các môđun đơn, nên là một [[semisimple-module|môđun nửa đơn]], và mỗi môđun con của $M$ có một phần bù (@thm:ssm-equivalent). Theo bổ đề Schur trên một trường đóng đại số (@prop:ssm-schur-closed), mỗi ánh xạ $A$-tuyến tính $V \to V$ là một vô hướng. Một ánh xạ $A$-tuyến tính $M \to M$ là một ma trận gồm các ánh xạ $A$-tuyến tính $V \to V$, nên mỗi phần tử của $\operatorname{End}_A(M)$ có dạng

$$(m_1, \dots, m_n) \mapsto \Big(\sum_j c_{1j}m_j, \dots, \sum_j c_{nj}m_j\Big) \quad \text{với } c_{ij} \in k.$$

Cho $\varphi \in \operatorname{End}(V)$, và cho $\Phi(m_1, \dots, m_n) = (\varphi m_1, \dots, \varphi m_n)$. Vì $\varphi$ tuyến tính, $\Phi$ giao hoán với mỗi phần tử của $\operatorname{End}_A(M)$.

Cho $m = (v_1, \dots, v_n)$, và cho $N = Am = \{ (av_1, \dots, av_n) : a \in A \}$. Đây là một môđun con, và $m \in N$ vì $1 \in A$. Cho $N'$ là một phần bù của $N$, và cho $\pi \colon M \to M$ là phép chiếu lên $N$ dọc theo $N'$. Phép chiếu này $A$-tuyến tính, nên $\Phi\pi = \pi\Phi$. Do đó $\Phi(m) = \Phi(\pi m) = \pi\Phi(m) \in N$. Vậy có một $a \in A$ với $\varphi v_i = av_i$ với $i = 1, \dots, n$. Vì các $v_i$ tạo thành một cơ sở, $\varphi = a \in A$.
:::

## Định lý Kolchin

::: theorem thm:jdgr-kolchin (Định lý Kolchin) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
1. Cho $V \neq 0$ là một không gian hữu hạn chiều, và cho $\Gamma \subseteq \mathrm{GL}(V)$ là một nhóm con gồm các toán tử lũy đơn. Khi đó có một $v \neq 0$ trong $V$ với $\gamma v = v$ với mọi $\gamma \in \Gamma$.
2. Với cùng giả thiết đó, có một cơ sở của $V$ trong đó mỗi phần tử của $\Gamma$ có ma trận tam giác trên với $1$ trên đường chéo. Vậy, sau khi ta chọn một cơ sở của $V$ với $n = \dim V$, $\Gamma$ liên hợp với một nhóm con của $U_n$.
3. Cho $G$ là một nhóm lũy đơn, và cho $V \neq 0$ là một đối môđun của $k[G]$, có số chiều bất kỳ. Khi đó $V$ có một vectơ khác không được $G$ giữ cố định.
:::

Đây là **định lý Kolchin**. Trong phần 1, nhóm $\Gamma$ là một nhóm trừu tượng: nhóm này không cần đóng.

::: proof
1. Cho $W \neq 0$ là một không gian con bất biến dưới $\Gamma$ có số chiều $d$ nhỏ nhất. Cho $A$ là không gian sinh bởi các hạn chế $\gamma|_W$ trong $\operatorname{End}(W)$, với $\gamma \in \Gamma$. Đây là một đại số con với $1 \in A$, vì $\Gamma$ là một nhóm. Một không gian con của $W$ bất biến dưới $A$ khi và chỉ khi không gian con đó bất biến dưới $\Gamma$, nên $W$ là một $A$-môđun đơn. Theo @lem:jdgr-burnside, $A = \operatorname{End}(W)$.

   Đa thức đặc trưng của một toán tử lũy đơn trên $W$ là $(t - 1)^d$, nên vết của toán tử đó là $d \cdot 1$. Với $\gamma, \delta \in \Gamma$, tích $\gamma\delta$ nằm trong $\Gamma$, nên

   $$\operatorname{tr}\big((\gamma - 1)\delta|_W\big) = \operatorname{tr}(\gamma\delta|_W) - \operatorname{tr}(\delta|_W) = d - d = 0.$$

   Vế trái tuyến tính theo $\delta|_W$, nên $\operatorname{tr}((\gamma - 1)|_W\,a) = 0$ với mọi $a \in A = \operatorname{End}(W)$. Cho $Y$ là ma trận của $(\gamma - 1)|_W$ trong một cơ sở của $W$. Khi đó $\operatorname{tr}(YE_{ji}) = Y_{ij}$, nên $Y = 0$ và $\gamma|_W = 1$. Vậy mỗi phần tử của $\Gamma$ tác động lên $W$ như ánh xạ đồng nhất. Khi đó mỗi đường thẳng trong $W$ bất biến dưới $\Gamma$, và tính nhỏ nhất của $d$ cho $d = 1$. Mỗi $v \in W$ khác không được $\Gamma$ giữ cố định.
2. Ta dùng quy nạp theo $n = \dim V$. Với $n = 1$, phần 1 cho khẳng định. Với $n > 1$, cho $v_1 \neq 0$ được $\Gamma$ giữ cố định. Mỗi $\gamma \in \Gamma$ cảm sinh một toán tử $\bar{\gamma}$ trên $V/kv_1$, và $(\bar{\gamma} - 1)^n = 0$, vì $(\gamma - 1)^n = 0$. Theo giả thiết quy nạp, có $v_2, \dots, v_n \in V$ mà các lớp của chúng tạo thành một cơ sở của $V/kv_1$, trong đó mỗi $\bar{\gamma}$ là tam giác trên với $1$ trên đường chéo. Khi đó $\gamma v_j \in v_j + kv_1 + \dots + kv_{j - 1}$ với mọi $j$, nên $v_1, \dots, v_n$ là cơ sở cần tìm.
3. Cho $v \neq 0$ trong $V$. Theo @thm:rphf-finiteness, $v$ nằm trong một đối môđun con hữu hạn chiều $W$. Theo @sec:lnag-definition, $W$ là một môđun hữu tỉ $(W, \rho)$. Mỗi $\rho(g)$ là lũy đơn, vì $\rho(g) = \rho(g_u) = \rho(g)_u$ theo @thm:jdgr-jordan. Phần 1 cho $\Gamma = \rho(G)$ cho một vectơ cố định khác không trong $W$.
:::

Milne chứng minh phần 1 bằng định lý tâm hóa tử kép và iđêan sinh bởi các toán tử $\gamma - 1$ [@milne2015a, Proposition 15.1]. Chứng minh của ta thay định lý tâm hóa tử kép bởi @lem:jdgr-burnside.

::: example ex:jdgr-u3-flag (Cờ của $U_3$)
Cho $\Gamma = U_3$ và $u = 1 + aE_{12} + bE_{23} + cE_{13}$. Với $v = (v_1, v_2, v_3)$ ta được $(u - 1)v = (av_2 + cv_3, bv_3, 0)$. Vectơ này bằng $0$ với mọi $a, b, c$ khi và chỉ khi $v_2 = v_3 = 0$. Vậy các vectơ cố định tạo thành đường thẳng $ke_1$. Trên $k^3/ke_1$, với cơ sở $\bar{e}_2, \bar{e}_3$, phần tử $u$ có các hàng $(1, b)$ và $(0, 1)$, và đường thẳng cố định là $k\bar{e}_2$. Như vậy chứng minh của phần 2 cho cờ $ke_1 \subset ke_1 + ke_2 \subset k^3$ (@fig:jdgr-kolchin).

Cờ này là cờ đầy đủ duy nhất gồm các không gian con bất biến dưới $U_3$. Một đường thẳng bất biến $kv$ có $uv = \chi(u)v$, và $\chi(u) = 1$ vì $u$ lũy đơn, nên $v \in ke_1$. Một mặt phẳng bất biến $P$ chứa một đường thẳng cố định theo phần 1, nên $e_1 \in P$, và $P/ke_1$ là một đường thẳng bất biến trong $k^3/ke_1$, nên $P = ke_1 + ke_2$.
:::

::: figure fig:jdgr-kolchin {fig=a11-jdgr-kolchin width=0.6}
Cờ $V_1 = ke_1 \subset V_2 = ke_1 + ke_2 \subset k^3$ được $U_3$ giữ cố định. Phần tử $u = 1 + aE_{12} + bE_{23} + cE_{13}$ giữ cố định $e_1$, dời $e_2$ đi một vectơ trong $V_1$, và dời $e_3$ đi một vectơ trong $V_2$. Ở đây $a = 0.6$, $b = 0.7$ và $c = 0.5$.
:::

::: example ex:jdgr-one-element (Một ma trận lũy đơn)
Cho $u$ là ma trận có các hàng $(2, 1)$ và $(-1, 0)$. Vết của ma trận này là $2$ và định thức là $1$, nên đa thức đặc trưng là $(t - 1)^2$, và $u$ lũy đơn. Ma trận $u - 1$ có các hàng $(1, 1)$ và $(-1, -1)$, và hạt nhân của ma trận này được sinh bởi $v = (1, -1)$. Khi đó $ue_1 = (2, -1) = v + e_1$. Trong cơ sở $v, e_1$, ma trận của $u$ có các hàng $(1, 1)$ và $(0, 1)$. Vậy với nhóm $\Gamma = \{u^m : m \in \mathbb{Z}\}$, cơ sở $v, e_1$ là một cơ sở như trong phần 2.
:::

## Nhóm lũy đơn là lũy linh

::: corollary cor:jdgr-unipotent-nilpotent (Nhóm lũy đơn là lũy linh) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Một nhóm lũy đơn là một [[nilpotent-group|nhóm lũy linh]]. Tổng quát hơn, mỗi nhóm các toán tử lũy đơn trên một không gian hữu hạn chiều là lũy linh.
:::

::: proof
Một nhóm lũy đơn $G$ đẳng cấu với một nhóm $r(G)$ gồm các toán tử lũy đơn, theo @prop:lnag-embedding và @thm:jdgr-jordan. Theo @thm:jdgr-kolchin, một nhóm các toán tử lũy đơn liên hợp với một nhóm con $H$ của $U_n$. Ta chứng minh rằng $H$ lũy linh theo nghĩa của A3 (@def:solv-nilpotent): nhóm này có một dãy tâm (@def:solv-central-series).

Với $m \ge 1$, cho $\mathfrak{n}^{(m)}$ là không gian các ma trận $N$ cỡ $n \times n$ với $N_{ij} = 0$ mỗi khi $j - i < m$, và cho $U^{(m)} = 1 + \mathfrak{n}^{(m)}$. Như vậy $U^{(1)} = U_n$ và $U^{(n)} = \{1\}$. Nếu $N \in \mathfrak{n}^{(a)}$ và $M \in \mathfrak{n}^{(b)}$, thì $(NM)_{ij} = \sum_l N_{il}M_{lj}$ có một số hạng khác không chỉ nếu $l - i \ge a$ và $j - l \ge b$, nên $NM \in \mathfrak{n}^{(a + b)}$.

Cho $x = 1 + N$ với $N \in \mathfrak{n}^{(1)}$, và $y = 1 + M$ với $M \in \mathfrak{n}^{(m)}$.

- $U^{(m)}$ là một nhóm con: $(1 + N')(1 + M) = 1 + N' + M + N'M$ với $N' \in \mathfrak{n}^{(m)}$, và $y^{-1} = \sum_{i \ge 0} (-M)^i$ là một tổng hữu hạn trong $1 + \mathfrak{n}^{(m)}$.
- $U^{(m)}$ chuẩn tắc trong $U_n$: $xyx^{-1} = 1 + xMx^{-1}$, và $xMx^{-1} \in \mathfrak{n}^{(m)}$ vì $x$ và $x^{-1}$ nằm trong $1 + \mathfrak{n}^{(1)}$.
- Hoán tử nằm thấp hơn một bậc: $xy - yx = NM - MN \in \mathfrak{n}^{(m + 1)}$, nên

  $$(x, y) = \big(yx + (xy - yx)\big)x^{-1}y^{-1} = 1 + (xy - yx)x^{-1}y^{-1} \in U^{(m + 1)}.$$

Vậy $U_n = U^{(1)} \supseteq U^{(2)} \supseteq \dots \supseteq U^{(n)} = \{1\}$ là một dãy tâm của $U_n$. Với nhóm con $H$, các nhóm $H \cap U^{(m)}$ chuẩn tắc trong $H$, và $(H, H \cap U^{(m)}) \subseteq H \cap U^{(m + 1)}$. Vậy các nhóm này tạo thành một dãy tâm của $H$, và $H$ lũy linh.
:::

Điều ngược lại sai: $\mathbb{G}_m$ và $D_n$ giao hoán, nên lũy linh, nhưng chúng không lũy đơn. Mục 3.5 tách mỗi nhóm giao hoán thành một phần lũy đơn và một phần gồm các phần tử nửa đơn.

::: check chk:jdgr-unipotent
1. Tìm một cơ sở của $k^2$ trong đó mỗi ma trận có các hàng $(1, 0)$ và $(c, 1)$ là tam giác trên với $1$ trên đường chéo.
2. Chứng minh rằng mỗi đồng cấu từ một nhóm lũy đơn vào $\mathbb{G}_m$ là tầm thường.
3. Tìm một vectơ khác không được ma trận có các hàng $(0, 1)$ và $(-1, 2)$ giữ cố định.
:::
