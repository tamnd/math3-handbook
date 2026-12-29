---
title: "Lời giải"
source: content/F10-topos-theory/07-geometric-morphisms/solutions.md
source_hash: "2d48bd2d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gmor-opening
Đồ thị $\mathsf{y}(E)$ có các đỉnh $\mathbb{G}(V, E) = \{s, t\}$ và một cạnh duy nhất $1_E$. Vậy $\operatorname{ev}_V X = \{s, t\}$ và $\operatorname{ev}_E X = \{1_E\}$, với $\sigma_X(1_E) = 1_E \cdot s = s$ và $\tau_X(1_E) = t$. Đồ thị $i_\ast \{a, b\} = K(\{a, b\})$ có các đỉnh $a$ và $b$ và một cạnh cho mỗi cặp có thứ tự: các khuyên $(a, a)$ và $(b, b)$ và các cạnh $(a, b)$ và $(b, a)$.
:::

::: answer chk:gmor-definition
Ảnh ngược là $u^\ast$; nó gửi $P$ đến $P(c)$, nên nó là $\operatorname{ev}_c$. Mũi tên $g$ cho các ánh xạ $P(c) \to P(d)$, $x \mapsto x \cdot g$, tự nhiên theo $P$. Đây là một phép biến đổi $\operatorname{ev}_c \Rightarrow \operatorname{ev}_d$ giữa các ảnh ngược, nên nó đi từ cấu xạ ứng với $c$ đến cấu xạ ứng với $d$, ngược chiều với $g$.
:::

::: answer chk:gmor-flat
Theo @eq:gmor-tensor-relation với $A = 1$, tập $X \otimes A$ là tổng của $X(V)$ và $X(E)$ lấy thương theo $x \cdot f \sim x$. Điều này đồng nhất mỗi cạnh với nguồn và với đích của nó, nên các lớp là các thành phần liên thông. Đồ thị $\mathsf{y}(E)$ liên thông, nên $\mathsf{y}(E) \otimes A = 1$. Tích $\mathsf{y}(E) \times \mathsf{y}(E)$ có các đỉnh $\{s, t\}^2$ và một cạnh từ $(s, s)$ đến $(t, t)$, nên nó có $3$ thành phần liên thông. Do đó $- \otimes A$ không bảo toàn các tích, và $A$ không phẳng.
:::

::: answer chk:gmor-filtering
(F1) và (F2) đúng với $1$: hai phần tử tại $V$ và $E$ đến từ $V$ qua $1_V$ và $s$, và hai phần tử tại cùng một vật đến từ chính vật đó. (F3) không thỏa mãn tại $s, t \colon V \to E$ và phần tử của $A(V)$: mũi tên duy nhất đi vào $V$ là $1_V$, và $s 1_V \neq t 1_V$. Với $\mathbb{G}(E, -)$, (F1) đúng vì $A(E) = \{1_E\}$. (F2) chỉ cần xét cặp $(1_E, 1_E)$, và cặp này đến từ $E$. (F3) đúng: với $s, t$, bộ cân bằng nằm trong $A(V) = \varnothing$, và với một cặp mũi tên bằng nhau, $h = 1$ thỏa mãn.
:::

::: answer chk:gmor-continuous
Một ánh xạ khung bảo toàn $0$ và $1$, nên nó được xác định bởi giá trị tại $m$. Cả hai giá trị đều dùng được: $m \mapsto 0$ và $m \mapsto 1$ bảo toàn các giao và các hợp trong một xích. Chúng được sắp thứ tự bởi $\varphi_0 \leq \varphi_1$. Theo @prop:gmor-frames, sai khác đẳng cấu, không gian Sierpiński có hai điểm: điểm $0$ ứng với $\varphi_0$ và điểm $1$ ứng với $\varphi_1$. Có đúng một phép biến đổi từ $0$ đến $1$ và không có phép biến đổi nào theo chiều ngược lại.
:::

::: answer chk:gmor-points
Không gian này là không gian Sierpiński với $a$ là điểm mở. Nó là sober, và các điểm của nó là $a$ và $b$. Tập mở nhỏ nhất chứa $b$ là $X$, nên $F_b = F(X) = \{1, 2\}$, và $F_a = F(\{a\}) = \{1\}$. Vì $b \in \overline{\{a\}} = X$, có đúng một phép biến đổi từ thớ tại $b$ đến thớ tại $a$, đó là phép hạn chế $1, 2 \mapsto 1$. Vì $a \notin \overline{\{b\}} = \{b\}$, không có phép biến đổi nào theo chiều ngược lại. Các phép biến đổi khác là các phép đồng nhất.
:::

::: answer chk:gmor-enough-points
Với $p = \operatorname{ev}_1$, ta có $A_p = P(1, -)$, nên $A_p(1) = \{1_1\}$ và $A_p(0) = P(1, 0) = \varnothing$. Sàng $\{0\}$ trên $1$ gồm mũi tên $0 \to 1$, và ảnh của nó trong $A_p(1)$ là rỗng. Vậy $S_p \neq A_p(1)$, và theo điều kiện 2, sàng này không phủ.
:::

::: answer chk:gmor-deligne
Tập sắp thứ tự bộ phận này hữu hạn, có phép giao $\min$ và phần tử lớn nhất $1$, nên site này là mạch lạc. Một điểm là một bộ lọc $F$ sao cho mỗi sàng phủ trên một phần tử của $F$ gặp $F$. Sàng rỗng phủ $0$, nên $0 \notin F$. Còn lại các bộ lọc $\{a, 1\}$ và $\{1\}$, và cả hai đều liên tục. Với sàng $\{0\}$ trên $a$ và điểm $\{a, 1\}$, tập $A_p(a)$ có một phần tử và $A_p(0) = \varnothing$. Vậy $S_p \neq A_p(a)$, và quả thật sàng này không phủ.
:::

::: answer chk:gmor-torsors
$\mathsf{Set}/\{a, b\}$ tương đương với phạm trù các cặp tập $(T_a, T_b)$. Các toàn cấu, các tích, các tổng và các đẳng cấu được lấy tại từng vị trí. Vậy một torsor là một cặp torsor trong $\mathsf{Set}$, tức là hai tập có hai phần tử với phép đổi chỗ. Mỗi torsor đó là tầm thường, nên mọi torsor đều đẳng cấu với nhau, và sai khác đẳng cấu, chỉ có một ánh xạ $\mathcal{E} \to \mathsf{PSh}(G)$.
:::

::: solution exr:gmor-constant-inverse
Hàm tử $f^\ast$ là một liên hợp trái, nên nó bảo toàn các tổng, và nó là khớp trái, nên $f^\ast 1 \cong 1$. Do đó $f^\ast(\coprod_S 1) \cong \coprod_S f^\ast 1 \cong \coprod_S 1$. Trong $\mathsf{Sh}(Y)$, bó hằng với giá trị $S$ là $\mathbf{a} \Delta S$, và $\Delta S = \coprod_S 1$ trong các tiền bó. Liên hợp trái $\mathbf{a}$ bảo toàn các tổng và $1$, nên bó hằng là $\coprod_S 1$. Theo @ex:gmor-examples, $h^{-1}$ là ảnh ngược của một cấu xạ hình học, nên nó gửi $\coprod_S 1$ đến $\coprod_S 1$, bó hằng trên $X$.
:::

::: solution exr:gmor-points-slice-set
Cho $p$ là một điểm của $\mathsf{Set}/I$. Theo @prop:gmor-to-sets, $\pi_I p \cong 1_{\mathsf{Set}}$. Chọn một đẳng cấu $\gamma$. Khi đó $(p, \gamma)$ là một vật của $\mathsf{Geom}_{\mathsf{Set}}(\mathsf{Set}, \mathsf{Set}/I)$ với $f = 1$. Mỗi phép biến đổi $\alpha \colon p^\ast \Rightarrow p'^\ast$ là một mũi tên $(p, \gamma) \to (p', \gamma')$: hai phép biến đổi $\gamma$ và $\gamma' \circ \alpha I^\ast$ từ $p^\ast I^\ast$ đến $1$ sai khác nhau một tự đồng cấu của hàm tử đồng nhất của $\mathsf{Set}$, và tự đồng cấu đó là phép đồng nhất theo @prop:gmor-to-sets. Vậy việc bỏ quên $\gamma$ là một tương đương, và theo @prop:gmor-slice-maps, $\mathsf{Pt}(\mathsf{Set}/I)$ tương đương với tập $\mathsf{Set}(1, I) = I$ chỉ có các mũi tên đồng nhất.
:::

::: solution exr:gmor-finite-discrete
$\mathsf{Sh}(m)$ là $\mathsf{Sh}(\mathcal{P}(m))$, với khung gồm mọi tập con. Cho $\varphi \colon \mathcal{P}(n) \to \mathcal{P}(m)$ là một ánh xạ khung. Với $i \in m$, đẳng thức $m = \varphi(n) = \bigcup_j \varphi(\{j\})$ đặt $i$ vào một $\varphi(\{j\})$ nào đó, và đẳng thức $\varphi(\{j\}) \cap \varphi(\{j'\}) = \varphi(\varnothing) = \varnothing$ với $j \neq j'$ làm cho $j$ là duy nhất. Gọi nó là $h(i)$. Khi đó $\varphi(U) = \bigcup_{j \in U} \varphi(\{j\}) = h^{-1}(U)$. Ngược lại, mỗi $h^{-1}$ là một ánh xạ khung. Nếu $h^{-1} \leq k^{-1}$, thì $i \in h^{-1}\{h(i)\} \subseteq k^{-1}\{h(i)\}$, nên $h = k$. Vậy thứ tự là rời rạc, và @prop:gmor-frames cho một song ánh giữa các lớp đẳng cấu của các cấu xạ hình học và các hàm $m \to n$.
:::

::: solution exr:gmor-indiscrete
Các tập mở là $\varnothing$ và $X$. Một sàng trên $X$ có hợp là $X$ thì chứa $X$, nên chỉ có sàng cực đại phủ $X$, và sàng rỗng phủ $\varnothing$. Vậy một bó có $F(\varnothing) = 1$ và một tập $F(X)$ bất kỳ, và $F \mapsto F(X)$ là một tương đương với $\mathsf{Set}$. Theo @prop:gmor-to-sets, $\mathsf{Geom}(\mathsf{Set}, \mathsf{Set})$ tương đương với $1$, nên sai khác đẳng cấu, chỉ có một điểm. Tập $X$ là bất khả quy và đóng, và $\overline{\{p\}} = \overline{\{q\}} = X$. Hai điểm có cùng bao đóng, nên $X$ không sober.
:::

::: solution exr:gmor-composite
Theo @prop:adj-compose, $g^\ast f^\ast \dashv f_\ast g_\ast$, và một hợp thành của các hàm tử khớp trái là khớp trái. Điểm thớ tại $x$ là cấu xạ của $x \colon 1 \to X$, với ảnh trực tiếp $x_\ast$. Các ảnh trực tiếp hợp thành với nhau: $(h x)_\ast G (V) = G((h x)^{-1} V) = G(x^{-1} h^{-1} V) = (h_\ast x_\ast G)(V)$. Vậy $(h x)^{-1}$ và $x^{-1} h^{-1}$ là các liên hợp trái của cùng một hàm tử, và chúng đẳng cấu với nhau (@thm:adj-unique). Cấu xạ của $h x$ là điểm thớ tại $h(x)$.
:::

::: solution exr:gmor-presheaf-test
Với $p = \operatorname{ev}_d$, ta có $A_p = \mathcal{C}(d, -)$. Với một sàng $S$ trên $c$, $S_p$ là tập các $f g$ với $f \in S$ và $g \colon d \to \operatorname{dom} f$. Một sàng đóng với các hợp thành như vậy, và mỗi $f \in S$ có miền xác định $d$ là $f 1_d$. Vậy $S_p$ là tập các mũi tên $d \to c$ nằm trong $S$. Do đó $S_p = A_p(c)$ với mọi $d$ khi và chỉ khi $S$ chứa mọi mũi tên đi vào $c$, tức là khi $S$ là cực đại. Đây là điều kiện 2 cho tôpô tầm thường.
:::

::: solution exr:gmor-finite-poset
Cho $F$ là một bộ lọc. Nó khác rỗng và hữu hạn. Hai phần tử của $F$ có một cận dưới trong $F$, nên theo quy nạp, mọi phần tử của $F$ có một cận dưới chung $b$ trong $F$. Vì $F$ đóng lên trên, $F = {\uparrow} b$, và $b$ là nhỏ nhất. Theo phần 2 của @ex:gmor-points-examples, mỗi điểm đẳng cấu với một $\operatorname{ev}_b$ nào đó. Theo @prop:gmor-points-presheaf, $c \mapsto \operatorname{ev}_c$ là đầy đủ và trung thành trên $P^{\mathrm{op}}$, nên nó là một tương đương $P^{\mathrm{op}} \simeq \mathsf{Pt}(\mathsf{PSh}(P))$.
:::

::: solution exr:gmor-monoid-points
1. Một mũi tên $(z) \to (a)$ của $\operatorname{el}(A)$ là một số $n$ với $\sigma^n z = a$. Theo Mục 7.4, $A$ là phẳng khi và chỉ khi $\operatorname{el}(A)$ là đối lọc. Ba điều kiện của tính đối lọc nói rằng: $T \neq \varnothing$; với hai phần tử $a, b$ có một $z$ với $a = \sigma^m z$ và $b = \sigma^n z$; và với các mũi tên $m, n \colon (t) \to (t')$, có một $k \colon (z) \to (t)$ với $m + k = n + k$, tức là $m = n$.
2. Nếu $\sigma a = \sigma b$, viết $a = \sigma^m z$ và $b = \sigma^n z$. Khi đó $\sigma^{m+1} z = \sigma^{n+1} z$, nên $m = n$ và $a = b$. Nếu có một $r$ không nằm trong ảnh của $\sigma$, thì với mỗi $a$, phần tử $z$ với $r = \sigma^m z$ phải là $r$, với $m = 0$, nên $a = \sigma^n r$. Ánh xạ $\mathbb{N} \to T$, $n \mapsto \sigma^n r$, là toàn ánh, và là đơn ánh theo điều kiện thứ ba. Trong trường hợp ngược lại, $\sigma$ là một song ánh. Cố định $t_0$ và gửi $k \in \mathbb{Z}$ đến $\sigma^k t_0$. Từ $a = \sigma^m z$ và $t_0 = \sigma^n z$ ta được $a = \sigma^{m - n} t_0$, nên ánh xạ này là toàn ánh. Nếu $\sigma^k t_0 = \sigma^l t_0$ với $k < l$, thì $t_0 = \sigma^{l - k} t_0$, trái với điều kiện thứ ba. Vậy $T \cong \mathbb{Z}$. Hai điểm này không đẳng cấu với nhau, vì chỉ với $\mathbb{Z}$ thì $\sigma$ mới là toàn ánh. Điểm $\mathbb{N}$ là $M(\ast, -)$, tức là điểm $\operatorname{ev}$.
3. Một phép biến đổi là một ánh xạ giao hoán với $\sigma$, nên nó được xác định bởi ảnh $k$ của $0$. Từ $\mathbb{N}$ đến $\mathbb{N}$: $n \mapsto n + k$ với $k \in \mathbb{N}$. Từ $\mathbb{N}$ đến $\mathbb{Z}$: $n \mapsto n + k$ với $k \in \mathbb{Z}$. Từ $\mathbb{Z}$ đến $\mathbb{Z}$: các phép tịnh tiến, tất cả đều khả nghịch. Từ $\mathbb{Z}$ đến $\mathbb{N}$ không có phép biến đổi nào: ảnh $n_j$ của $-j$ sẽ thỏa mãn $n_j + j = k$, và điều này sai khi $j > k$.
:::

::: solution exr:gmor-discrete-flat
Các mũi tên duy nhất là các mũi tên đồng nhất. Vậy với $a \in A(i)$ và $b \in A(j)$, (F2) đòi hỏi một phần tử có mũi tên đến cả hai, và điều này buộc $i = j$ và $a = b$. Cùng với (F1), đúng một $A(i)$ là khác rỗng, và nó có đúng một phần tử. (F3) đúng, vì các mũi tên song song thì bằng nhau. Vậy các hàm tử phẳng là các hàm tử $\delta_i$ bằng $1$ tại $i$ và rỗng tại mọi chỗ khác. Một phép biến đổi $\delta_i \Rightarrow \delta_j$ cần một ánh xạ $1 \to \delta_j(i)$, nên nó chỉ tồn tại khi $i = j$. Đây là câu trả lời của @exr:gmor-points-slice-set, vì $\mathsf{PSh}(\mathcal{C}) = \mathsf{Set}^I \simeq \mathsf{Set}/I$.
:::

::: solution exr:gmor-lean-stalk
Từ trái sang phải, $V \leq U$ gửi $x \in V$ đến $x \in U$. Từ phải sang trái, lấy $V = U$. Trong Mathlib, thứ tự trên `Opens X` là quan hệ bao hàm, nên `hV hx` là một chứng minh của `x ∈ U`.

```lean
import Mathlib.Topology.Sets.Opens

open TopologicalSpace

example {X : Type*} [TopologicalSpace X] (x : X) (U : Opens X) :
    (∃ V : Opens X, x ∈ V ∧ V ≤ U) ↔ x ∈ U :=
  ⟨fun ⟨_, hx, hV⟩ => hV hx, fun h => ⟨U, h, le_rfl⟩⟩
```
:::

::: solution exr:gmor-finite-sober
Bao đóng của một điểm là bất khả quy: một tập mở gặp $\overline{\{x\}}$ thì chứa $x$. Vậy nếu hai điểm có cùng bao đóng, thì bao đóng đó có hai điểm tổng quát, và không gian không sober. Ngược lại, giả sử các điểm khác nhau có các bao đóng khác nhau, và cho $C$ là bất khả quy và đóng. Một tập đóng bất khả quy không là hợp của hai tập đóng nhỏ hơn $C_1$ và $C_2$: nếu không, $X \setminus C_1$ và $X \setminus C_2$ gặp $C$, và giao của chúng không gặp $C$. Ta có $C = \bigcup_{x \in C} \overline{\{x\}}$ là một hợp hữu hạn, nên theo quy nạp, $C = \overline{\{x\}}$ với một $x$ nào đó, và theo giả thiết, $x$ là duy nhất. Không gian của @exr:gmor-indiscrete là hữu hạn và không sober.
:::

::: solution exr:gmor-cofinite-sober
Hai tập con đối hữu hạn khác rỗng của tập vô hạn $Z$ thì gặp nhau, và giao của chúng là đối hữu hạn. Vậy các tập $U \cup \{\omega\}$ đóng với phép giao hữu hạn và với phép hợp, và $Z^+$ là một không gian. Ánh xạ $\varnothing \mapsto \varnothing$, $U \mapsto U \cup \{\omega\}$ là một song ánh $\mathsf{Open}(Z) \to \mathsf{Open}(Z^+)$ bảo toàn thứ tự, nên nó là một đẳng cấu khung, và $\mathsf{Sh}(Z) \simeq \mathsf{Sh}(Z^+)$. Các tập đóng của $Z^+$ là $Z^+$ và các tập con hữu hạn của $Z$. Một tập hữu hạn có ít nhất hai điểm là hợp của hai tập đóng nhỏ hơn, nên nó không bất khả quy. Các tập đóng bất khả quy là các tập $\{x\} = \overline{\{x\}}$ và $Z^+$. Mỗi tập mở khác rỗng chứa $\omega$, nên $\overline{\{\omega\}} = Z^+$, và không có $x \in Z$ nào có bao đóng này. Vậy $Z^+$ là sober.
:::

::: solution exr:gmor-nno
Theo @prop:etop-nno-grothendieck, $L \mathbb{N}$ với $L(0)$ và $L(s)$ là một vật số tự nhiên của $\mathcal{E}$. Vì $L$ bảo toàn các tổng và $1$, ta có $L \mathbb{N} = \coprod_{n} 1$, với $L(0)$ là hạng tử $0$ và $L(s)$ là ánh xạ gửi hạng tử $n$ đến hạng tử $n + 1$. Hàm tử $f^\ast$ bảo toàn các tổng và $1$. Vậy $f^\ast L \mathbb{N} \cong \coprod_n 1$ trong $\mathcal{F}$, với cùng các ánh xạ giữa các hạng tử, và theo cùng mệnh đề đó, đây là vật số tự nhiên của $\mathcal{F}$. Một vật số tự nhiên là duy nhất sai khác một đẳng cấu duy nhất, nên $f^\ast$ gửi mỗi vật số tự nhiên đến một vật số tự nhiên.
:::

::: solution exr:gmor-torsor-section
Các tích thớ phân phối với các tổng (@lem:gira-sum-pullback). Vậy kéo lùi của $m$ theo $(t, 1) \colon T \to T \times T$ là tổng, lấy trên các $g$, của các kéo lùi $P_g$ của $(1, g \cdot -)$ theo $(t, 1)$. Một phần tử suy rộng của $P_g$ là một cặp $(u, v)$ với $u = t$ và $v = g \cdot u$, nên $P_g \cong 1$, và ánh xạ của nó đến $T$ là $g \cdot t$. Vì $m$ là một đẳng cấu, kéo lùi $\coprod_g 1 \to T$ của nó cũng là một đẳng cấu, và thành phần của kéo lùi này trên hạng tử $g$ là $g \cdot t$. Nó tôn trọng tác động: $h \cdot (g \cdot t) = (h g) \cdot t$, và $h$ gửi hạng tử $g$ đến hạng tử $h g$. Vậy $T$ đẳng cấu với torsor tầm thường. Ngược lại, torsor tầm thường có phần tử toàn cục ứng với hạng tử $1$.
:::

::: solution exr:gmor-retracts
1. Theo Mục 7.4, $\operatorname{el}(A)$ là đối lọc. Cho $b_1, \dots, b_k$ là các phần tử khác nhau của $A(d)$. Các cận dưới chung cho một $(e, a)$ với các mũi tên $f_i \colon e \to d$ và $A(f_i) a = b_i$. Các $f_i$ khác nhau, nên $k \leq |\mathcal{C}(e, d)|$. Vậy mỗi $A(d)$ là hữu hạn, và $\operatorname{el}(A)$ có hữu hạn vật và hữu hạn mũi tên.
2. Một phạm trù đối lọc hữu hạn có một nón trên toàn bộ biểu đồ của nó (đối ngẫu của @lem:lim-finite-cocone). Vậy có $(c, a)$ và các mũi tên $\nu_X \colon (c, a) \to X$ với mọi vật $X$ của $\operatorname{el}(A)$, sao cho $k \nu_X = \nu_Y$ với mỗi mũi tên $k \colon X \to Y$. Định nghĩa $r \colon \mathcal{C}(c, -) \to A$ bởi $r(h) = A(h) a$, và $i \colon A \to \mathcal{C}(c, -)$ bởi $i(b) = \nu_{(d, b)}$ với $b \in A(d)$. Với $g \colon d \to d'$, $g$ là một mũi tên $(d, b) \to (d', A(g) b)$, nên $\nu_{(d', A(g) b)} = g \nu_{(d, b)}$, và $i$ là tự nhiên. Khi đó $r(i(b)) = A(\nu_{(d, b)}) a = b$, vì $\nu_{(d, b)}$ là một mũi tên của $\operatorname{el}(A)$ từ $(c, a)$ đến $(d, b)$. Vậy $r i = 1$, và $A$ là một co rút của $\mathcal{C}(c, -)$. Mũi tên lũy đẳng $i r$ là phép hợp thành với $e = \nu_{(c, a)}$, và $e e = e$ theo điều kiện nón tại $k = \nu_{(c, a)}$. Với vị nhóm $\{1, e\}$ và $A = 1$, tập $\{e\}$ là co rút của $\mathcal{C}(\ast, -) = \{1, e\}$.
:::

::: solution exr:gmor-binary-words
Một hàm tử phẳng trên một tập sắp thứ tự bộ phận là một bộ lọc (phần 2 của @ex:gmor-points-examples). Ở đây một bộ lọc $F$ đóng với phép lấy tiền tố, và hai phần tử của $F$ có một phần mở rộng chung trong $F$, nên một trong hai phần tử là tiền tố của phần tử còn lại. Vậy $F$ là một xích các từ đóng với phép lấy tiền tố, tức là tập các tiền tố của một từ hữu hạn hoặc vô hạn $\alpha$. Ngược lại, mỗi tập như vậy là một bộ lọc. Một bộ lọc là liên tục khi mỗi sàng phủ $S$ trên một phần tử $v$ của nó gặp $F$, vì $A(v) = 1$ phải là hợp các ảnh của các $A(w)$, $w \in S$. Cho $v \in F$. Nếu $\alpha$ vô hạn, cho $S$ là tập các từ bắt đầu bằng $v$ và không là tiền tố của $\alpha$. Nó là một sàng. Nó trù mật dưới $v$: một từ $u$ bắt đầu bằng $v$ thì hoặc nằm trong $S$, hoặc là một tiền tố của $\alpha$, và khi đó $u 0$ hoặc $u 1$ nằm trong $S$. Nó không gặp $F$. Nếu $\alpha$ hữu hạn, lấy $v = \alpha$ và cho $S$ là tập các từ dài hơn $\alpha$ bắt đầu bằng $\alpha$; tập này trù mật dưới $\alpha$ và không gặp $F$. Vậy không có bộ lọc nào là liên tục, và theo @thm:gmor-continuous, không có điểm nào. Sàng rỗng trên $\varepsilon$ không trù mật, nên nó không phủ, và $\mathbf{a}(\varnothing \to \mathsf{y}(\varepsilon))$ không là một đẳng cấu (@prop:shfs-local-iso). Vậy bó khởi đầu không là bó cuối, và topos này không tầm thường.
:::

::: solution exr:gmor-circle-conjugacy
Ta dùng @exr:gmor-torsor-section: một torsor có một lát cắt trên $W$ thì tầm thường trên $W$. Các lát cắt của $\Delta G$ trên một tập mở liên thông là các phần tử của $G$, vì một hàm hằng địa phương trên một tập liên thông là hàm hằng. Vậy trên một tập liên thông $W$, hai lát cắt $t, t'$ của một torsor thỏa mãn $t' = g \cdot t$ với đúng một $g$.

1. Gọi một khoảng mở là tốt nếu torsor có một lát cắt trên nó. Mỗi điểm có một khoảng mở tốt chứa nó, vì $T \to 1$ là một toàn cấu. Nếu $J$ và $J'$ là tốt và $J \cap J'$ là một khoảng khác rỗng, thì $J \cup J'$ là tốt: các lát cắt $t$ trên $J$ và $t'$ trên $J'$ thỏa mãn $t' = g \cdot t$ trên $J \cap J'$, và $g \cdot t$ và $t'$ dán được với nhau. Một khoảng compact $[a, b]$ được phủ bởi hữu hạn khoảng tốt, và trong một phủ cực tiểu như vậy, sắp theo đầu mút trái, hai thành viên liên tiếp gặp nhau theo một khoảng. Vậy một khoảng mở chứa $[a, b]$ là tốt. Viết khoảng mở $I$ như một hợp tăng của các khoảng $I_n$ như vậy, với các lát cắt $t_n$. Trên $I_n$, ta có $t_{n+1} = g_n \cdot t_n$; thay $t_{n+1}$ bởi $g_n^{-1} \cdot t_{n+1}$, lần lượt từng bước. Các lát cắt mới trùng nhau trên các phần giao và dán thành một lát cắt trên $I$.
2. Cho $U_1 = S^1 \setminus \{1\}$ và $U_2 = S^1 \setminus \{-1\}$, với $U_1 \cap U_2 = W_+ \sqcup W_-$, các nửa đường tròn mở. Theo phần 1, một torsor $T$ có các lát cắt $t_1$ trên $U_1$ và $t_2$ trên $U_2$. Trên $W_\pm$, ta có $t_2 = g_\pm \cdot t_1$. Các lựa chọn khác là $a \cdot t_1$ và $b \cdot t_2$, và chúng đổi $g_\pm$ thành $b g_\pm a^{-1}$. Vậy $g_+^{-1} g_-$ đổi thành $a (g_+^{-1} g_-) a^{-1}$, và lớp liên hợp của nó được xác định bởi $T$. Một đẳng cấu torsor mang các lát cắt đến các lát cắt, nên các torsor đẳng cấu cho cùng một lớp. Giả sử $T$ và $T'$ cho cùng một lớp. Với cả hai, thay $t_2$ bởi $g_+^{-1} \cdot t_2$, để có $g_+ = 1$. Các phép đổi với $b = a$ giữ $g_+ = 1$ và liên hợp $g_-$, nên ta có thể đạt tới $g_- = g'_-$. Các ánh xạ $g \cdot t_i \mapsto g \cdot t'_i$ trên $U_i$ trùng nhau trên $W_\pm$ và dán thành một đẳng cấu. Mỗi lớp $[c]$ đều xuất hiện: dán $\Delta G$ trên $U_1$ với $\Delta G$ trên $U_2$ bởi phép đồng nhất trên $W_+$ và bởi $x \mapsto x c^{-1}$ trên $W_-$. Điều này cho $g_+ = 1$ và $g_- = c$. Phép nhân bên phải tôn trọng tác động trái, và với hai tập thì không có điều kiện nào trên các giao ba.
3. Nhóm tầm thường có một lớp, nên có một torsor. $\mathbb{Z}/2$ có hai lớp: torsor tầm thường và phủ kép của @ex:gmor-circle-torsors. $S_3$ có ba lớp: phần tử đơn vị, ba phép chuyển vị và hai chu trình độ dài $3$. Vậy nó có ba torsor.
:::

::: solution exr:gmor-zariski-points
Nhắc lại rằng một mũi tên $R \to A$ của site là một đồng cấu vành $A \to R$, và rằng các sàng phủ là các sàng chứa một phủ Zariski. Mỗi điểm của topos này có dạng như ở phần 1 [@maclanemoerdijk1992]. Ta không chứng minh điều đó, và không có gì ở phần sau dựa vào nó.

1. Các giới hạn hữu hạn trong $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$ là các đối giới hạn hữu hạn của các vành, và $\mathsf{CRing}(-, L)$ gửi các đối giới hạn đến các giới hạn. Vậy $A_L$ là khớp trái, và là phẳng theo @thm:gmor-lex-extension. Cho $(f_1, \dots, f_n) = R$, chẳng hạn $\sum a_i f_i = 1$, và cho $\varphi \colon R \to L$. Trong vành địa phương $L$, các phần tử không khả nghịch tạo thành một iđêan, nên có một $\varphi(f_i)$ khả nghịch, và $\varphi$ phân tích qua $R \to R[1/f_i]$. Với $n = 0$, vành là $0$, và $\mathsf{CRing}(0, L) = \varnothing$, vì $L \neq 0$. Vậy các ảnh của mỗi phủ Zariski lấp đầy $A_L(R)$, và các ảnh của mỗi sàng phủ cũng vậy. Theo @thm:gmor-continuous, $A_L$ là một điểm.
2. Nếu $S$ phủ, nó chứa một phủ $R \to R[1/f_i]$ với $(f_i) = R$, và các $f_i$ nằm trong $F$. Nếu $F$ sinh ra iđêan đơn vị, thì hữu hạn phần tử $f_i \in F$ cũng sinh ra nó, và phủ của chúng nằm trong $S$, nên $S$ phủ.
3. Cho $\varphi \colon R \to R_{\mathfrak{p}}$ là phép địa phương hóa, và giả sử $\varphi = \psi g$ với $g \colon R \to R'$ trong $S$ và $\psi \colon R' \to R_{\mathfrak{p}}$. Ta biết $R_{\mathfrak{p}}$ là đối giới hạn lọc của các $R[1/f]$ với $f \notin \mathfrak{p}$. Vì $R'$ có trình bày hữu hạn, $\psi$ phân tích qua một $R' \to R[1/f]$ nào đó. Hai ánh xạ $R \to R[1/f]$, phép địa phương hóa và hợp thành qua $R'$, trùng nhau trong $R_{\mathfrak{p}}$. Vì $R$ có trình bày hữu hạn, chúng trùng nhau trong một $R[1/f f']$ nào đó với $f' \notin \mathfrak{p}$. Vậy $R \to R[1/f f']$ phân tích qua $g$, và nó nằm trong $S$. Khi đó $f f' \in F \subseteq \mathfrak{p}$, nhưng $f f' \notin \mathfrak{p}$, vì $\mathfrak{p}$ là nguyên tố.
4. Cho $\mathcal{P}$ gồm các điểm $A_{R_{\mathfrak{p}}}$. Nếu $S$ phủ, thì $S_p = A_p(R)$ theo tính liên tục. Nếu $S$ không phủ, thì $(F) \neq R$ theo phần 2, và theo bổ đề Zorn, có một iđêan nguyên tố $\mathfrak{p} \supseteq F$. Theo phần 3, $\varphi \in A_p(R) \setminus S_p$ với $p = A_{R_{\mathfrak{p}}}$. Vậy điều kiện 2 của @prop:gmor-enough-points được thỏa mãn, và $\mathcal{P}$ tách các ánh xạ.
:::
