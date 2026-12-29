---
title: "Lời giải"
source: content/F10-topos-theory/03-sheaves-sites/solutions.md
source_hash: "386ee503"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shfs-opening
1. Không. Hàm $1/x$ không bị chặn trên $(0, 1)$. Trên mỗi khoảng $(1/n, 1)$ với $n \ge 2$, nó bị chặn bởi $n$, và các khoảng này phủ $(0, 1)$.
2. Có, $[\sin x] = 0$, vì $\sin$ bị chặn. Trong $Q((0, 1))$, cả $x^2$ lẫn $x$ đều bị chặn, nên $[x^2] = 0 = [x]$. Trong $Q(\mathbb{R})$, hiệu $x^2 - x$ không bị chặn, nên $[x^2] \neq [x]$.
3. Một phần tử dán của họ rỗng là một phần tử bất kỳ của $P(\varnothing)$, nên có hai phần tử dán. Đây là lỗi thừa một lát cắt: $P$ không tách.
:::

::: answer chk:shfs-plus
1. Sàng rỗng phủ $c$, và $\operatorname{Match}(\varnothing, P)$ có một phần tử. Mỗi cặp $(S, x)$ trùng với cặp rỗng trên sàng rỗng. Vậy $P^+(c)$ có một phần tử.
2. Ở đây $J(c) = \{\top_c\}$. Một họ trên $\top_c$ là $(x \cdot f)_f$ với $x = x_{1_c}$, nên $\eta_c$ là toàn ánh. Hai cặp chỉ bằng nhau nếu chúng trùng nhau trên $\top_c$, nên $\eta_c$ là đơn ánh.
3. Một họ trên $M_X$ có một giá trị $x_\varnothing = x_{\{p\}} = x_{\{q\}}$. Vậy hai phần tử là $[M_X, (0, 0, 0)]$ và $[M_X, (1, 1, 1)]$. Ánh xạ $\eta_X$ gửi $0$ tới phần tử thứ nhất và $1$ tới phần tử thứ hai, và nó là một song ánh.
4. Cho $fg \in T$ với $g \in S_f$, và cho $k$ là một mũi tên vào nguồn của $g$. Khi đó $gk \in S_f$, vì $S_f$ là một sàng, nên $fgk \in T$.
:::

::: answer chk:shfs-sheafification
1. Theo câu hỏi tự kiểm tra thứ nhất của Mục 3.2, $P^+ = 1$. Vậy $\mathbf{a} P = 1^+ = 1$.
2. Với tôpô 2, chỉ sàng cực đại phủ $V$, và sàng phủ nhỏ nhất của $E$ là $\{s, t\}$. Một ánh xạ là song ánh trên các đỉnh thì là toàn ánh địa phương, vì mỗi cạnh của đồ thị đích có hai đầu nằm trong ảnh. Nó là đơn ánh địa phương, vì hai cạnh có cùng ảnh thì có cùng hai đầu. Vậy phép bao hàm của đồ thị có hai đỉnh và không có cạnh nào vào đồ thị có hai đỉnh và cả bốn cạnh là một ví dụ.
3. Có. Mỗi hàm liên tục bị chặn trên một lân cận của mỗi điểm, nên các hạn chế của nó theo một sàng phủ là bị chặn. Phép bao hàm cũng là đơn ánh. Theo @prop:shfs-local-iso, $\mathbf{a} B \cong \mathbf{a} C = C$.
4. Ánh xạ $\varphi$ chỉ là đơn ánh địa phương. Hai phần tử $x$ và $x'$ với $\varphi(x) = \varphi(x') = y \cdot f$ chỉ trùng nhau trên một sàng phủ, và $\gamma(x)$ và $\gamma(x')$ cũng vậy. Tính tách làm cho chúng bằng nhau, nên $z_f$ được định nghĩa tốt.
:::

::: answer chk:shfs-structure
1. Mỗi tiền bó là một bó, và $\mathbf{a}$ là hàm tử đồng nhất. Vậy các giới hạn và các đối giới hạn của các tiền bó được tạo tại mỗi giai đoạn, các đối giới hạn của các tiền bó ổn định qua kéo lùi, và các giới hạn hữu hạn giao hoán với các đối giới hạn lọc tại mỗi giai đoạn.
2. Mỗi bó có một phần tử tại mỗi giai đoạn, nên nó là vật cuối. Đối tích của hai bó và $F^P$ đều là bó $1$.
3. Có. Theo @exr:shfs-connected-sum với $F = G = 1$, một phần tử của $(1 \sqcup 1)(U)$ là một tập $V \subseteq U$ vừa mở vừa đóng. Đó là một ánh xạ hằng địa phương $U \to \{0, 1\}$, nhận giá trị $0$ trên $V$.
:::

::: answer chk:shfs-epis
1. Chỉ $\top_c$ phủ, nên $\varphi$ là toàn ánh địa phương khi và chỉ khi mỗi $y$ nằm trong ảnh. Các toàn cấu là các ánh xạ toàn ánh tại mỗi giai đoạn.
2. Có. Một cung mở $U \neq X$ đồng phôi với một khoảng mở. Trên một khoảng, ta có thể chỉnh lần lượt từng lôgarit địa phương của @ex:shfs-exp bằng các hằng số trong $2 \pi i \mathbb{Z}$. Điều này làm được vì hai lôgarit của cùng một hàm trên một tập liên thông sai khác nhau một hằng số như thế. Trên mỗi $U$ khác rỗng, ánh xạ này không là đơn ánh, vì $f$ và $f + 2 \pi i$ có cùng ảnh.
3. Ánh xạ $\exp$ không là một đơn cấu, vì nó không là đơn ánh.
:::

::: answer chk:shfs-classifier
1. Ở đây $f^* S$ chỉ phủ nếu $f^* S = \top$, tức là nếu $f \in S$. Vậy $\overline{S} = S$ với mỗi $S$, mỗi sàng là đóng, và $\Omega_J = \Omega$.
2. Theo @ex:shfs-closed-spaces, các sàng đóng trên $X$ tương ứng với bốn tập mở $W \subseteq X$: chúng là $\{\varnothing\}$, $\{\varnothing, \{p\}\}$, $\{\varnothing, \{q\}\}$ và $\top_X$. Trên $\varnothing$, chỉ $\top_\varnothing = \{\varnothing\}$ là đóng, vì sàng rỗng phủ $\varnothing$. Sàng rỗng trên $X$ không đóng, vì bao đóng của nó chứa $\varnothing$.
3. Tại mỗi giai đoạn, $\chi_A(*) = \{ f : * \cdot f \in \varnothing \} = \varnothing$. Vậy $\chi_A$ là ánh xạ hằng nhận giá trị $\varnothing$, tức là sàng sai.
:::

::: answer chk:shfs-subsheaves
1. Mỗi sàng là đóng, nên $\overline{A} = A$, và hợp của các bó con là hợp của chúng theo từng giai đoạn.
2. $A \wedge B = A \cap B$ có một phần tử tại $\varnothing$ và không có phần tử nào tại các tập khác. Đây là $\overline{\varnothing}$, bó con nhỏ nhất, vì sàng rỗng phủ $\varnothing$. Phép kéo theo $\neg A$ là bó con lớn nhất $C$ với $C \wedge A = \overline{\varnothing}$, và nó là $B$.
3. $\forall_\varphi(A)(c) = \{*\}$ nếu $A(d) = F(d)$ với mỗi $d$ có một mũi tên $d \to c$, và nó là rỗng trong trường hợp ngược lại.
:::

::: answer chk:shfs-comparison
1. Với $X = \mathcal{C}$, chỉ các sàng cực đại phủ, nên $J_X$ là tôpô tầm thường. Bổ đề nói rằng $\mathsf{PSh}(\mathcal{C}) \simeq \mathsf{PSh}(\mathcal{C})$, qua hàm tử đồng nhất.
2. Có. Mỗi sàng chứa $\varnothing$, nên mỗi sàng phủ, và $\mathcal{D}_p = \varnothing$ phủ. Vậy $\mathsf{Sh}(\mathcal{C}, J_\varnothing) \simeq \mathsf{PSh}(\varnothing)$, phạm trù có một vật: mỗi bó đẳng cấu với $1$.
3. Có. Nó là một tập sắp thứ tự bộ phận con đầy, và mỗi tập mở là hợp của các khoảng mở nằm trong nó, nên $\mathcal{D}_U$ phủ $U$.
:::

::: answer chk:shfs-continuous-actions
1. Nhóm con mở duy nhất là $G$. Vậy mỗi phần tử của $G$ tác động như ánh xạ đồng nhất trên mỗi $G$-tập liên tục, và $\mathsf{B} G \simeq \mathsf{Set}$. Site $\mathcal{O}_G$ có một vật $G/G$ và một mũi tên, nên $\mathsf{Sh}(\mathcal{O}_G, J) = \mathsf{Set}$.
2. Không. Một tập con $A$ có nhóm con ổn định mở khi và chỉ khi $A$ hữu hạn hoặc có phần bù hữu hạn. Nếu $G_F$ giữ cố định $A$ với một tập hữu hạn $F$, thì $A \setminus F$ là rỗng hoặc là toàn bộ $\mathbb{N}_{>0} \setminus F$, vì $G_F$ chuyển mỗi điểm nằm ngoài $F$ tới mỗi điểm khác nằm ngoài $F$. Các tập hữu hạn và các tập có phần bù hữu hạn tạo thành phần liên tục lớn nhất.
3. Mũi tên $k$ với phần tử $t$ phải tồn tại, và nó cần $t^{-1} W t \subseteq V$. Với $W = V \cap t V t^{-1}$ thì điều này đúng, nhưng $t^{-1} V t \subseteq V$ có thể sai.
:::

## Lời giải

::: solution exr:shfs-one-step-glue
Tại $\varnothing$, sàng rỗng phủ. Hai phần tử của $P(\varnothing)$ trùng nhau trên sàng này, nên $P$ không tách. Ta tính $P^+$ bằng $M_c$, như trong Mục 3.2. Tại $\varnothing$ có một họ trên sàng rỗng. Tại $\{p\}$ và tại $\{q\}$, $P^+ = P$ có một phần tử. Tại $X$, một họ trên $M_X = \{\varnothing, \{p\}, \{q\}\}$ có một giá trị tại $\{p\}$ và một giá trị tại $\{q\}$, và giá trị của nó tại $\varnothing$ là hạn chế của chúng. Hai hạn chế này trùng nhau, vì cả hai đều là hạn chế của phần tử duy nhất của $P(X)$. Vậy có một họ. Do đó $P^+ = 1$, và nó là một bó. Khác với @ex:shfs-two-points, không có lát cắt nào bị thiếu phía trên lát cắt thừa.
:::

::: solution exr:shfs-chain-two
Theo @ex:shfs-poset-dense, một bó đối với $J_X$ được xác định bởi các giá trị của nó trên $X$.

1. $X = \{0, 1\}$. Chỉ các sàng cực đại phủ, và $\mathbf{a} P = P$, với các kích thước $(2, 3)$.
2. $X = \{1\}$. Sàng rỗng phủ $0$, và chỉ $\top_1$ phủ $1$. Vậy $\mathbf{a} P(0)$ có một phần tử và $\mathbf{a} P(1) = P(1)$: các kích thước $(1, 3)$.
3. $X = \{0\}$. Sàng $\{0\}$ phủ $1$, và $\mathbf{a} P(1) = \operatorname{Match}(\{0\}, P) = P(0)$. Trong bó này, $\mathbf{a} P(1) \to \mathbf{a} P(0)$ là ánh xạ đồng nhất của $\{a, b\}$, và $\eta_1$ gửi $u, v \mapsto a$, $w \mapsto b$: các kích thước $(2, 2)$.
4. $X = \varnothing$. Mọi sàng đều phủ, và $\mathbf{a} P = 1$: các kích thước $(1, 1)$.

Phép thử `TestChainTwo` của gói kiểm tra bốn hàng này.
:::

::: solution exr:shfs-epi-extreme
Với tôpô tầm thường, các bó là mọi tiền bó, và theo @thm:shfs-epi các toàn cấu là các ánh xạ toàn ánh địa phương. Chỉ $\top_c$ phủ, nên đây là các ánh xạ toàn ánh tại mỗi giai đoạn, như trong @prop:pshf-mono-epi. Nếu mọi sàng đều phủ, mỗi bó có một phần tử tại mỗi giai đoạn. Khi đó mỗi ánh xạ bó là một đẳng cấu, nên mỗi ánh xạ là một toàn cấu.
:::

::: solution exr:shfs-closed-all
Mỗi $f^* S$ đều phủ, nên $\overline{S} = \top_c$ với mỗi $S$. Sàng đóng duy nhất trên $c$ là $\top_c$, và $\Omega_J = 1$. Điều này phù hợp với @thm:shfs-classifier: theo @exr:gtop-all-cover, mỗi bó là $1$, và $1$ có một bó con.
:::

::: solution exr:shfs-irreducible
*Tính tách.* Cho $x, x' \in P(U)$ trùng nhau trên một sàng phủ $S$ của $U$. Nếu $U = \varnothing$, thì $x = x'$. Nếu $U \ne \varnothing$, một thành viên $V$ nào đó của $S$ là khác rỗng, và phép hạn chế lên $V$ là ánh xạ đồng nhất của $A$, nên $x = x'$.

*Điều kiện bó.* Giả sử hai tập mở khác rỗng bất kỳ đều giao nhau, và cho $S$ phủ $U \neq \varnothing$. Cho $(x_V)_{V \in S}$ là một họ tương thích. Với $V, V' \in S$ khác rỗng, tập $V \cap V'$ là một thành viên khác rỗng của $S$, nên $x_V = x_{V \cap V'} = x_{V'}$. Vậy mọi $x_V$ với $V \neq \varnothing$ đều là cùng một phần tử $a \in A$, và $a \in P(U)$ là phần tử dán duy nhất. Tại $U = \varnothing$, mỗi họ có phần tử duy nhất của $P(\varnothing)$ là phần tử dán duy nhất.

Ngược lại, cho $V_1$ và $V_2$ là hai tập mở khác rỗng rời nhau, và cho $a \neq b$ trong $A$. Sàng gồm các tập con mở của $V_1$ hoặc của $V_2$ phủ $U = V_1 \cup V_2$. Họ nhận giá trị $a$ trên các tập con khác rỗng của $V_1$ và giá trị $b$ trên các tập con khác rỗng của $V_2$ là tương thích, vì một tập mở khác rỗng không nằm trong cả hai. Một phần tử dán $x \in A$ có hạn chế bằng $x$ trên mỗi thành viên khác rỗng, nên $x = a$ và $x = b$. Vậy không có phần tử dán nào.

Nếu $P(\varnothing) = A$, sàng rỗng phủ $\varnothing$, và hai phần tử của $A$ trùng nhau trên sàng này. Vậy $P$ không tách.
:::

::: solution exr:shfs-roots-of-unity
Một ánh xạ vành $\mathbb{Z}[x]/(x^2 - 1) \to R$ được xác định bởi ảnh của $x$, và ảnh này có thể là một $r$ bất kỳ với $r^2 = 1$. Vậy $\mu_2(R) \cong \operatorname{Hom}(\mathbb{Z}[x]/(x^2 - 1), R)$, tự nhiên theo $R$. Trong site, đây là tiền bó được biểu diễn bởi $\mathbb{Z}[x]/(x^2 - 1)$, và nó là một bó vì site Zariski là dưới chính tắc (@thm:gtop-zariski-subcanonical).

Ánh xạ $\sigma(u) = u^2$ là tự nhiên, nên nó là một ánh xạ bó $U \to U$. Giả sử nó là một toàn cấu. Theo @thm:shfs-epi, nó là toàn ánh địa phương. Lấy $R = \mathbb{F}_3$ và $u = -1$. Một phủ Zariski $(u_i \colon \mathbb{F}_3 \to A_i)$ có $(f_1, \dots, f_n) = \mathbb{F}_3$, nên một $f_i$ nào đó là khả nghịch và $u_i$ là một đẳng cấu. Vậy mỗi sàng phủ của $\mathbb{F}_3$ chứa một đẳng cấu, và nó là cực đại. Khi đó tính toàn ánh địa phương nói rằng $-1$ là một bình phương trong $\mathbb{F}_3$. Các bình phương trong $\mathbb{F}_3$ là $0$ và $1$, mâu thuẫn. Hạt nhân của $\sigma$, tức là bộ cân bằng của $\sigma$ và ánh xạ hằng $1$, là $\mu_2$.
:::

::: solution exr:shfs-connected-sum
*$Q$ là một bó.* Phép hạn chế theo $W \subseteq U$ là $(V, s, t) \mapsto (V \cap W, s|_{V \cap W}, t|_{W \setminus V})$. Cho $(U_i)$ phủ $U$ và cho các $(V_i, s_i, t_i)$ tương thích. Khi đó $V_i \cap U_j = V_j \cap U_i$. Đặt $V = \bigcup_i V_i$. Phần bù của nó trong $U$ là $\bigcup_i (U_i \setminus V_i)$, và tập này là mở, nên $V$ vừa mở vừa đóng trong $U$, và $V \cap U_i = V_i$. Các $s_i$ tương thích trên phủ $(V_i)$ của $V$, và các $t_i$ tương thích trên phủ $(U_i \setminus V_i)$ của $U \setminus V$. Ta dán chúng thành $s$ và $t$. Khi đó $(V, s, t)$ là một phần tử dán, và nó là phần tử dán duy nhất, vì $V$, $s$ và $t$ được xác định bởi các hạn chế của chúng.

*$Q$ là đối tích.* Cho $P = F \sqcup G$ trong các tiền bó, và cho $\varphi \colon P \to Q$ gửi $s \in F(U)$ tới $(U, s, *)$ và $t \in G(U)$ tới $(\varnothing, *, t)$. Ở đây $*$ là phần tử của $F(\varnothing)$ hoặc của $G(\varnothing)$. Ánh xạ $\varphi$ là đơn ánh tại mỗi $U \neq \varnothing$. Tại $\varnothing$, nó đồng nhất hai phần tử, và hai phần tử này trùng nhau trên sàng rỗng. Vậy $\varphi$ là đơn ánh địa phương. Nó là toàn ánh địa phương: $(V, s, t)$ có hạn chế $\varphi(s)$ trên $V$ và hạn chế $\varphi(t)$ trên $U \setminus V$. Theo @prop:shfs-local-iso, $\mathbf{a} \varphi$ là một đẳng cấu, nên $Q \cong \mathbf{a} P$, và đây là đối tích theo @prop:shfs-limits-colimits.

Nếu $X$ liên thông và khác rỗng, thì $V = X$ hoặc $V = \varnothing$, và hai trường hợp này khác nhau. Vậy $Q(X) = F(X) \sqcup G(X)$.
:::

::: solution exr:shfs-omega-two-points
Theo @ex:shfs-closed-spaces, $\Omega_J(U)$ song ánh với tập các tập con mở của $U$. Theo thứ tự $\varnothing$, $\{p\}$, $\{q\}$, $X$, các số đếm là:

1. rời rạc: $1, 2, 2, 4$;
2. Sierpiński, với các tập mở $\varnothing$, $\{p\}$, $X$: $1, 2, 3$;
3. thô, với các tập mở $\varnothing$, $X$: $1, 2$.

Phép thử `TestTwoPointSpaces` của gói kiểm tra các số đếm này từ @def:shfs-closed-sieve.
:::

::: solution exr:shfs-square-roots
$F$ là một tiền bó con của bó các hàm liên tục, được cho bởi một điều kiện tại mỗi điểm. Một hàm dán được thỏa mãn điều kiện này, nên $F$ là một bó.

*Toàn cấu.* Theo @thm:shfs-epi, chỉ cần $F \to 1$ là toàn ánh địa phương, tức là mỗi điểm có một lân cận mở $V$ với $F(V) \neq \varnothing$. Với $z_0 = e^{i\alpha}$, lấy $V = \{ e^{i\theta} : \alpha - \pi < \theta < \alpha + \pi \}$ và $g(e^{i\theta}) = e^{i\theta/2}$. Hàm này được định nghĩa tốt và liên tục trên $V$, và $g(z)^2 = z$.

*Không có lát cắt toàn cục.* Cho $g \in F(S^1)$, và cho $k(t) = g(e^{it}) e^{-it/2}$ với $t \in [0, 2\pi]$. Khi đó $k(t)^2 = 1$, nên $k$ là một ánh xạ liên tục vào $\{1, -1\}$, và nó là hằng. Nhưng $k(2\pi) = g(1) e^{-i\pi} = -k(0)$, mâu thuẫn.
:::

::: solution exr:shfs-finite-space
$U_x$ là giao của hữu hạn tập mở, nên nó là mở, và nó là tập mở nhỏ nhất chứa $x$. Một tập mở $U$ là hợp của các $U_x$ với $x \in U$. Vậy các tập $U_x$ tạo thành một cơ sở, và tập sắp thứ tự bộ phận con đầy $\mathcal{D}$ trên chúng là trù mật. Cho $S$ là một sàng trên $U_x$ trong $\mathcal{D}$ mà hợp của các thành viên là $U_x$. Khi đó $x \in U_y$ với một thành viên $U_y$ nào đó. Vậy $U_x \subseteq U_y \subseteq U_x$, và $U_x \in S$. Do đó chỉ các sàng cực đại phủ, và tôpô cảm sinh là tôpô tầm thường. Theo @thm:shfs-comparison và @ex:shfs-base, $\mathsf{Sh}(X) \simeq \mathsf{PSh}(\mathcal{D})$, trong đó $\mathcal{D}$ là một tập sắp thứ tự bộ phận hữu hạn.

Với không gian Sierpiński có các tập mở $\varnothing$, $\{p\}$, $X$, ta có $U_p = \{p\}$ và $U_q = X$. Vậy $\mathcal{D}$ là xích $\{p\} \subset X$, và một bó là một ánh xạ giữa các tập $F(X) \to F(\{p\})$.
:::

::: solution exr:shfs-nonempty-fininj
1. Một vật cuối của $\mathcal{C}$ là một tập khác rỗng $c$ có đúng một đơn ánh $c \to d$ với mỗi tập khác rỗng $d$. Nếu $c$ có từ hai phần tử trở lên, thì không có đơn ánh nào vào một tập có một phần tử. Nếu $c$ có một phần tử, thì có hai đơn ánh vào một tập có hai phần tử.
2. Cho $i \colon c \to d$ và $j \colon c \to e$ là các đơn ánh với $c$ khác rỗng. Cách dựng của @ex:gtop-fininj cho các đơn ánh vào một tập $b$ chứa một bản sao của $d$, nên $b$ khác rỗng và nằm trong $\mathcal{C}$.
3. Tiền bó $1$ là một bó đối với mỗi tôpô: một họ tương thích có phần tử dán $*$, và chỉ có phần tử dán này. Nó là vật cuối trong các tiền bó, nên cũng là vật cuối trong các bó. Nó không biểu diễn được. Với $\lvert c \rvert \ge 2$, $\mathsf{y}(c)$ là rỗng tại một tập có một phần tử. Với $\lvert c \rvert = 1$, $\mathsf{y}(c)$ có hai phần tử tại một tập có hai phần tử. Phép thử `TestInjOp` kiểm tra điều này trên các tập có nhiều nhất ba phần tử. Nó cũng kiểm tra rằng $\mathsf{y}(c) \to 1$ là toàn ánh địa phương với $\lvert c \rvert = 1$, nên $1$ là một thương của $\mathsf{y}(c)$. Với $\lvert c \rvert = 1$, $\mathsf{y}(c)$ là một bó. Cho một đơn ánh $i \colon e \to d$ nằm trong một sàng khác rỗng trên $e$, và cho $x_i \in d$ là giá trị của nó trong một họ tương thích. Hai phép bao hàm của $d$ vào $d \sqcup_e d$ trùng nhau trên $e$, nên chúng trùng nhau tại $x_i$, và $x_i$ nằm trong $i(e)$. Nghịch ảnh của nó trong $e$ là phần tử dán, và theo các hình vuông của tôpô, nó không phụ thuộc vào $i$.
4. $\mathcal{C}$ là một phạm trù con đầy của $\mathsf{FinInj}^{\mathrm{op}}$. Với tôpô nguyên tử ở đó, $\mathcal{D}_\varnothing$ chứa các mũi tên vào $\varnothing$ từ các tập khác rỗng, nên nó khác rỗng và phủ. Với $c \ne \varnothing$, ta có $\mathcal{D}_c \ni 1_c$. Vậy $\mathcal{C}$ là trù mật. Một sàng $S$ trong $\mathcal{C}$ phủ đối với tôpô cảm sinh khi và chỉ khi $\langle S \rangle$ khác rỗng, tức là khi $S$ khác rỗng. Vậy tôpô cảm sinh là tôpô nguyên tử của $\mathcal{C}$, và @thm:shfs-comparison cho phép tương đương. Trong $\mathsf{FinInj}^{\mathrm{op}}$, tập rỗng là vật cuối, và $\mathsf{y}(\varnothing)$ là $1$. Vậy bó cuối trên $\mathcal{C}$ là hạn chế của bó biểu diễn được $\mathsf{y}(\varnothing)$: site $\mathcal{C}$ đã mất vật biểu diễn bó này.
:::

::: solution exr:shfs-padic
Các tập $a + p^j \mathbb{Z}$ tạo thành một cơ sở, vì hai tập như thế hoặc giao nhau theo một tập như thế, hoặc không giao nhau. Phép cộng gửi $(a + p^j \mathbb{Z}) + (b + p^j \mathbb{Z})$ vào $a + b + p^j \mathbb{Z}$, và phép lấy số đối gửi $a + p^j \mathbb{Z}$ tới $-a + p^j \mathbb{Z}$. Vậy $\mathbb{Z}$ là một nhóm tôpô.

Một nhóm con là mở khi và chỉ khi nó chứa một $p^j \mathbb{Z}$ nào đó. Một nhóm con có dạng $n \mathbb{Z}$ với $n \ge 0$, và $n \mathbb{Z} \supseteq p^j \mathbb{Z}$ khi và chỉ khi $n$ chia hết $p^j$. Vậy các nhóm con mở là các $p^i \mathbb{Z}$ với $i \ge 0$, và các $\mathbb{Z}$-tập liên tục bắc cầu là các $\mathbb{Z}/p^i$.

Một $\mathbb{Z}$-tập là một tập $X$ với hoán vị $\sigma(x) = 1 \cdot x$. Nhóm con ổn định của $x$ là $n \mathbb{Z}$, trong đó $n$ là số phần tử của quỹ đạo của $x$, hoặc $n = 0$ nếu quỹ đạo là vô hạn. Vậy $X$ là liên tục khi và chỉ khi mỗi quỹ đạo của $\sigma$ là hữu hạn và có số phần tử là một lũy thừa của $p$.

Nhóm này là giao hoán, nên điều kiện $g^{-1} V g \subseteq U$ của Mục 3.9 là $V \subseteq U$. Với $V = p^j \mathbb{Z}$ và $U = p^i \mathbb{Z}$, điều kiện này đúng khi và chỉ khi $i \le j$. Khi đó mỗi lớp kề $g + U$ cho một ánh xạ. Vậy có $p^i$ mũi tên $\mathbb{Z}/p^j \to \mathbb{Z}/p^i$ nếu $i \le j$, và không có mũi tên nào nếu $i > j$.
:::

::: solution exr:shfs-groupoid
Một sàng khác rỗng $S$ trên $c$ chứa một $f$ nào đó, và khi đó $1_c = f f^{-1} \in S$, nên $S = \top_c$. Vậy $J(c)$ là $\{\top_c\}$ hoặc $\{\top_c, \varnothing\}$.

Nếu $J(c) = \{\top_c\}$, thì $P^+(c) \cong P(c)$, theo câu hỏi tự kiểm tra thứ hai của Mục 3.2. Nếu $\varnothing \in J(c)$, thì mỗi cặp $(S, x)$ trùng với cặp rỗng trên sàng rỗng, nên $P^+(c)$ có một phần tử. Bây giờ ta chỉ ra rằng $P^+$ là một bó. Tại một $c$ với $J(c) = \{\top_c\}$, mỗi họ trên $\top_c$ có đúng một phần tử dán trong mọi tiền bó. Tại một $c$ với $\varnothing \in J(c)$, tập $P^+(c)$ có một phần tử, và phần tử này là phần tử dán duy nhất của mỗi họ.

Vậy $\mathbf{a} P \cong P^+$ theo phần 3 của @thm:shfs-plus. Nó bằng $P$ trên các vật mà sàng rỗng không phủ, và nó có một phần tử trên các vật còn lại. Các vật còn lại này tạo thành một hợp của các thành phần, vì $\varnothing \in J(c)$ cho $\varnothing = f^* \varnothing \in J(d)$ với mỗi $f \colon d \to c$. Phép thử `TestGroupoid` kiểm tra, với các tiền bó ngẫu nhiên trên một grupoit, rằng $P^+$ là một bó.
:::

::: solution exr:shfs-lean-epi
Giả thiết nói rằng $\varphi$ là toàn ánh địa phương. Mathlib gói điều này thành lớp `Sheaf.IsLocallySurjective`, mà trường duy nhất là điều kiện trên các sàng ảnh. Khi đó định lý `Sheaf.epi_of_isLocallySurjective'` cho toàn cấu.

```lean
import Mathlib.CategoryTheory.Sites.LocallySurjective

open CategoryTheory

variable {C : Type*} [Category C] {J : GrothendieckTopology C}

/-- A map of sheaves of sets is an epi if each element of the target lies,
on some covering sieve, in the image. -/
example {F G : Sheaf J (Type _)} (φ : F ⟶ G)
    (h : ∀ {U : C} (s : G.obj.obj (Opposite.op U)),
      Presheaf.imageSieve φ.hom s ∈ J U) :
    Epi φ := by
  have : Sheaf.IsLocallySurjective φ := ⟨h⟩
  exact Sheaf.epi_of_isLocallySurjective' φ
```

Chiều ngược lại là một phần của `Sheaf.isLocallySurjective_iff_epi`, và định lý này cần lớp `HasSheafify J (Type w)`. Trong Mathlib, một site không nhất thiết là nhỏ, nên phép bó hóa là một giả thiết ở đó. Chúng tôi đã kiểm tra tệp này với Lean và Mathlib trên máy thử của chúng tôi.
:::

::: solution exr:shfs-image
1. Đặt $I = \overline{\varphi(F)}$. Theo @prop:shfs-subsheaves, nó là một bó con, và nó chứa $\varphi(F)$, nên $\varphi$ phân tích qua nó. Phép bao hàm $I \to G$ là đơn ánh, nên nó là một đơn cấu theo @thm:shfs-epi. Ánh xạ $F \to I$ là toàn ánh địa phương: với $y \in I(c)$, sàng $\{ f : y \cdot f \in \varphi(F) \}$ phủ theo định nghĩa của bao đóng. Vậy nó là một toàn cấu theo @thm:shfs-epi. Nếu $\varphi$ phân tích qua một bó con $B$, thì $\varphi(F) \subseteq B$, và $I \subseteq B$ vì $I$ là bó con nhỏ nhất chứa $\varphi(F)$.
2. Theo @prop:shfs-limits-colimits, đối tích thớ trong các bó là $\mathbf{a}$ của đối tích thớ trong các tiền bó. Các ánh xạ của nó là $\eta \iota_1$ và $\eta \iota_2$, vì $\eta \iota_k = \mathbf{a}(\iota_k) \, \eta_G$ và $\eta_G$ là một đẳng cấu. Tại mỗi giai đoạn, đối tích thớ của các tập $G(c) \sqcup_{F(c)} G(c)$ đồng nhất $\iota_1 \varphi(x)$ với $\iota_2 \varphi(x)$. Đây là đối tích thớ $G(c) \sqcup_{A(c)} G(c)$ theo phép bao hàm của $A = \varphi(F)$. Vậy $Q = \mathbf{a}(G \sqcup_A G)$, và các ánh xạ là các ánh xạ của @lem:shfs-glue-two. Các bộ cân bằng của các bó được tạo tại mỗi giai đoạn, và bổ đề nói rằng $u_1(y) = u_2(y)$ khi và chỉ khi $\{ f : y \cdot f \in A \}$ phủ $c$. Đó là $y \in \overline{A}$.

Vậy hai cách cho cùng một bó con: ảnh là bao đóng của ảnh theo từng giai đoạn, và nó là bộ cân bằng của hai ánh xạ vào đối tích thớ.
:::

::: solution exr:shfs-products
1. Với $n \ge m$ và $n' \ge m$, phần tử $\max(n, n')$ khép kín hình vuông. Một sàng trên $m$ là một tập $S$ gồm các $n \ge m$ sao cho từ $n \in S$ và $n' \ge n$ suy ra $n' \in S$. Vậy một sàng khác rỗng là $S_k = \{ n : n \ge k \}$ với $k = \min S$. Một họ tương thích trên $S_k$ được xác định bởi giá trị của nó tại $k$, nên $\operatorname{Match}(S_k, P) \cong P(k)$. Các sàng phủ của $m$, sắp theo bao hàm ngược, tạo thành xích $S_m \supseteq S_{m+1} \supseteq \cdots$. Vậy
$$ P^+(m) \cong \operatorname*{colim}_{k \ge m} P(k) = \operatorname*{colim}_k P(k) , $$
tức là đối giới hạn của dãy các phép hạn chế $P(0) \to P(1) \to \cdots$. Phép hạn chế từ $P^+(m)$ xuống $P^+(n)$ là ánh xạ đồng nhất của đối giới hạn này. Một tiền bó $F$ là một bó khi và chỉ khi phép hạn chế $F(m) \to F(k)$ là song ánh với mọi $k \ge m$, vì một phần tử dán trên $S_k$ là một $x \in F(m)$ có hạn chế đã cho trong $F(k)$. Vậy $P^+$ là một bó, và $\mathbf{a} P \cong P^+$ theo phần 3 của @thm:shfs-plus. Một bó đẳng cấu với tiền bó hằng nhận giá trị $F(0)$, và một ánh xạ bó được xác định bởi thành phần của nó tại $0$. Vậy $F \mapsto F(0)$ là một tương đương.
2. Dãy của $P_i$ kết thúc ở một phần tử, nên $\mathbf{a} P_i \cong 1$, và $\prod_i \mathbf{a} P_i = 1$ theo @prop:shfs-limits-colimits. Bây giờ cho $P = \prod_i P_i$, một tích tại mỗi giai đoạn. Khi đó $P(n)$ là tập các dãy $(x_i)_{i > n}$ với $x_i \in \{0, 1\}$, và phép hạn chế xuống $P(n')$ bỏ các số hạng với $i \le n'$. Theo phần 1, $\mathbf{a} P(0)$ là tập các dãy trong $\{0, 1\}$ modulo quan hệ bằng nhau kể từ một chỉ số nào đó. Tập này là vô hạn: với $k \ge 1$, các dãy nhận giá trị $1$ đúng tại các bội của $k$ đôi một khác nhau modulo quan hệ này. Vậy $\mathbf{a}$ không bảo toàn tích này.
:::

::: solution exr:shfs-not-full
Cho $\sigma$ là mũi tên của $\mathcal{C}$ khác mũi tên đồng nhất. Mỗi mũi tên của $\mathcal{C}$ có nguồn nằm trong $\mathcal{D}$, nên $\mathcal{D}_c = \top_c$, và sàng này phủ. Các sàng của $\mathcal{D}$ trên vật của nó là $\varnothing$ và $\{1\}$. Ta có $\langle \{1\} \rangle = \{1, \sigma\} = \top$, sàng này phủ, và $\langle \varnothing \rangle = \varnothing$, sàng này không phủ. Vậy $J_{\mathcal{D}}$ là tôpô tầm thường của $\mathcal{D}$.

Các bó trên $\mathcal{C}$ là các tập với một tác động của $\mathbb{Z}/2$, và các bó trên $\mathcal{D}$ là các tập. Phép hạn chế quên tác động. Hàm tử này không đầy. Cho $X = \{0, 1\}$ với $\sigma$ là phép đổi chỗ. Một ánh xạ $\mathbb{Z}/2$-tập $1 \to X$ là một điểm bất động, và $X$ không có điểm bất động nào. Trong các tập, có hai ánh xạ $1 \to X$. Vậy phép hạn chế không là một tương đương.

Sự kiện 1 đúng, nhưng sự kiện 2 sai: với $S = \{1\}$, tập $\langle S \rangle_{\mathcal{D}}$ gồm các mũi tên của $\langle S \rangle$ có nguồn nằm trong $\mathcal{D}$ là $\{1, \sigma\} \neq S$. Chứng minh của bổ đề dùng sự kiện 2 và tính đầy của $\mathcal{D}$ trong mỗi bước.
:::

::: solution exr:shfs-one-step
Ta dùng hai sự kiện về $\eta \colon P \to P^+$. Thứ nhất, $\eta(x) = \eta(x')$ khi và chỉ khi $x$ và $x'$ bằng nhau địa phương, theo phần 2 của @lem:shfs-plus-presheaf với $S = R = \top$. Thứ hai, nếu $z = [R, w] \in P^+(d)$ và $g \in R$, thì $z \cdot g = \eta(w_g)$, theo phần 3 của cùng bổ đề ấy. Quan hệ bằng nhau địa phương là một quan hệ tương đương, vì hai sàng phủ giao nhau theo một sàng phủ (@prop:gtop-saturation).

1. Quan hệ $\approx$ là phản xạ với $T = S$, và là đối xứng. Nếu $T_1$ cho $(S, x) \approx (R, y)$ và $T_2$ cho $(R, y) \approx (Q, z)$, thì $T_1 \cap T_2$ phủ và cho $(S, x) \approx (Q, z)$. Với $h \colon d \to c$, cặp $(h^* S, (x_{hg})_g)$ là một họ địa phương, vì $hg \in S$ với $g \in h^* S$. Nếu $T$ cho $(S, x) \approx (R, y)$, thì $h^* T$ cho quan hệ ấy giữa các hạn chế. Vậy phép hạn chế được định nghĩa tốt, và $([S, x] \cdot h) \cdot h' = [S, x] \cdot hh'$ đúng, vì $(hh')^* S = h'^* h^* S$.
2. Theo tính tự nhiên và sự kiện thứ nhất, $\eta(x_f) \cdot g = \eta(x_f \cdot g) = \eta(x_{fg})$. Vậy $(\eta(x_f))_{f \in S}$ là một họ tương thích cho $P^+$, và $\lambda [S, x]$ nằm trong $P^{++}(c)$. Nếu $T$ cho $(S, x) \approx (R, y)$, thì $\eta(x_f) = \eta(y_f)$ với $f \in T$, nên hai ảnh bằng nhau trong $P^{++}(c)$. Ánh xạ $\lambda$ giao hoán với phép hạn chế, theo các công thức của phép hạn chế trong $L$ và trong $P^{++}$.
3. *Đơn ánh.* Giả sử $\lambda [S, x] = \lambda [R, y]$. Khi đó có một sàng phủ $T \subseteq S \cap R$ sao cho $\eta(x_f) = \eta(y_f)$ với mọi $f \in T$. Theo sự kiện thứ nhất, $x_f$ và $y_f$ bằng nhau địa phương với $f \in T$, nên $(S, x) \approx (R, y)$.

   *Toàn ánh.* Cho $[S, z] \in P^{++}(c)$, và viết $z_f = [R_f, w^f]$ với $f \in S$. Sàng $T$ phủ $c$ theo phần 3 của @prop:gtop-saturation, và $T \subseteq S$. Với $h \in T$, chọn $h = f_h g_h$ với $f_h \in S$ và $g_h \in R_{f_h}$, và đặt $x_h = w^{f_h}_{g_h}$. Cho $h = fg$ là một cách phân tích bất kỳ với $f \in S$ và $g \in R_f$. Theo sự kiện thứ hai và tính tương thích của $z$, ta có $\eta(w^f_g) = z_f \cdot g = z_h$. Nói riêng, $\eta(x_h) = z_h$, nên $x_h$ và $w^f_g$ bằng nhau địa phương.

   Cặp $(T, x)$ là một họ địa phương. Cho $h \in T$ và cho $k$ là một mũi tên vào nguồn của $h$. Khi đó $hk = f_h (g_h k)$ với $g_h k \in R_{f_h}$. Vậy $x_{hk}$ bằng nhau địa phương với $w^{f_h}_{g_h k} = w^{f_h}_{g_h} \cdot k = x_h \cdot k$. Cuối cùng, $\lambda [T, x] = [T, (z_h)_{h \in T}] = [S, z]$, vì hai họ trùng nhau trên $T$.

Vậy $\lambda$ là một đẳng cấu $L \cong P^{++} = \mathbf{a} P$. Các lựa chọn trong bước toàn ánh không quan trọng, vì các họ địa phương cho phép sự bằng nhau địa phương trên các phần giao.
:::
