---
title: "Lời giải"
source: content/F10-topos-theory/10-classifying-toposes/solutions.md
source_hash: "13936d76"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:clto-opening
1. Tập rỗng cho $A_{\varnothing}([n]) = \varnothing^{n}$. Đây là một tập có một phần tử khi $n = 0$ và là tập rỗng khi $n \ge 1$, nên $A_{\varnothing} \cong \mathsf{FinSet}(-, [0])$. Điểm đó là phép lấy giá trị tại $[0]$, và ảnh ngược của nó gửi $F$ đến $F([0])$. Nó gửi $U$ đến $[0] = \varnothing$, và cũng vậy với mỗi hàm tử $F$ có $F([0]) = \varnothing$.
2. Cho $s$ là cấu xạ hình học từ $[\mathsf{FinSet}, \mathsf{Set}]$ vào chính nó phân loại $U \times U$, và cho $f$ phân loại $X$. Khi đó $(s f)^\ast U \cong f^\ast (U \times U) \cong f^\ast U \times f^\ast U \cong X \times X$, vì $f^\ast$ bảo toàn các tích. Theo @thm:clto-object-classifier, $s f$ đẳng cấu với cấu xạ hình học phân loại $X \times X$. Ảnh ngược $s^\ast$ gửi $U$ đến $U \times U$, tức là $[n] \mapsto [n] \times [n]$.
:::

::: answer chk:clto-theories
1. $\top \vdash_{y : B} \exists x \colon A \, (f(x) = y)$.
2. Có, đây là một lý thuyết hình học: nó không có $\Rightarrow$, không có $\forall$ và không có $\neg$. Nó cũng là một lý thuyết mạch lạc, vì phép hợp duy nhất của nó có hai phần. Nó không phải là một lý thuyết chính quy.
:::

::: answer chk:clto-deduction
1. Dùng quy tắc 6 hai lần cho $(P \wedge P') \vee (P \wedge Q') \vee (Q \wedge P') \vee (Q \wedge Q')$, với quy tắc 3 cho thứ tự của các phần của một phép giao. Nó có $4$ công thức chính quy.
2. Quy tắc 1 cho $\exists y \, \varphi \vdash_{\vec{x}} \exists y \, \varphi$. Biến $y$ không tự do trong $\exists y \, \varphi$, nên quy tắc 5 đọc từ dưới lên cho $\varphi \vdash_{\vec{x}, y} \exists y \, \varphi$: một công thức kéo theo bao đóng tồn tại của nó trong ngữ cảnh lớn hơn.
:::

::: answer chk:clto-syntactic
1. Mũi tên là $\theta = \{x, y, z . m(x, y) = z\}$. Tính chất thứ nhất là $\theta \vdash \top \wedge \top$. Nó là toàn phần: $\top \vdash_{x, y} m(x, y) = m(x, y)$ theo quy tắc 2, và quy tắc tồn tại với nhân chứng $m(x, y)$ cho $\top \vdash_{x, y} \exists z \, (m(x, y) = z)$. Nó là đơn trị: từ $m(x, y) = z$ và $m(x, y) = z'$, các quy tắc đẳng thức cho $z = z'$.
2. Nếu mũi tên có một nghịch đảo, thì sẽ có một mũi tên $\theta \colon \{() . \top\} \to \{x . \top\}$, với $\top \vdash_{()} \exists x \, \theta$. Trong mô hình $\varnothing$ trong $\mathsf{Set}$, $\exists x \, \theta$ có nghĩa là $\varnothing \subseteq 1$. Vậy theo @thm:clto-soundness, dãy suy diễn không chứng minh được, và mũi tên không phải là một đẳng cấu.
:::

::: answer chk:clto-site
1. Các phép bao hàm của $\{x, y . x \le y\}$ và $\{x, y . y \le x\}$. Các ảnh của chúng có phép hợp là $\{x, y . x \le y \vee y \le x\}$, và theo tiên đề, đây là $\{x, y . \top\}$.
2. Sàng rỗng phủ $c$ khi $\bot$ là phép hợp $c$. Trên $\{() . \top\}$, điều này cần $\top \vdash_{()} \bot$, mà dãy suy diễn này sai trong mô hình $[1]$, nên câu trả lời là không. Trên $\{x . \bot\}$, phép hợp của họ rỗng chính là $\bot$, nên sàng rỗng phủ nó.
:::

::: answer chk:clto-classifying-topos
1. Cho $f \colon \mathcal{E} \to \mathsf{Set}[\mathbb{T}]$ phân loại $M$. Khi đó $(f g)^\ast G_{\mathbb{T}} \cong g^\ast f^\ast G_{\mathbb{T}} \cong g^\ast M$, nên $f g$ phân loại $g^\ast M$.
2. Theo tính đúng đắn, $\top \vdash_{()} \bot$ hằng đúng trong $G_{\mathbb{T}}$, nên $1 \le 0$ trong $\operatorname{Sub}(1)$ và $1 \cong 0$. Khi đó mỗi vật $X$ có $X \cong X \times 1 \cong X \times 0 \cong 0$, vì $X \times -$ là một liên hợp trái và giữ vật đầu. Vậy mọi vật đều là vật đầu, và topos tương đương với phạm trù có một vật và một mũi tên.
:::

::: answer chk:clto-examples
1. Vành $\operatorname{ev}_{\mathbb{Z}[x]}(U) = U(\mathbb{Z}[x]) = \mathbb{Z}[x]$, vành các đa thức một biến.
2. Có một loại $c$, và theo nhóm 1, ký hiệu $1_c$ là phép đồng nhất. Tiên đề (F1) nói rằng $M$ khác rỗng. Cặp $u, u'$ duy nhất là $1_c, 1_c$, nên (F2) nói $\top \vdash_{x, x'} \exists z \, (z = x \wedge z = x')$, và hai phần tử bất kỳ đều bằng nhau. Các tiên đề (F3) và tính liên tục đúng với $h = 1_c$. Vậy các mô hình là các tập có một phần tử. Tất cả chúng đều đẳng cấu với nhau, và $\mathsf{Sh}(\mathcal{C}, J) = \mathsf{Set}$ có một điểm, như ta chờ đợi.
:::

::: answer chk:clto-points
1. Theo @thm:clto-object-classifier với $\mathcal{E} = \mathsf{Set}$, các điểm là các tập, và các phép biến đổi là các ánh xạ giữa các tập. Điểm của $[n]$ có ảnh ngược $\operatorname{ev}_{[n]}$, như trong @ex:clto-three.
2. Các tiên đề 1 và 3 có các phép hợp vô hạn, nên lý thuyết không mạch lạc. Site cú pháp của nó có các sàng phủ không chứa họ phủ hữu hạn nào, nên nó không phải là một site mạch lạc, và @thm:gmor-deligne không áp dụng được. Thật vậy, topos này không có điểm nào cả.
:::

::: answer chk:clto-bridges
1. Không có đẳng thức nào: $a_1, a_2, b_1, b_2$ đôi một phân biệt. Có một đẳng thức: $a_1 = b_1$, $a_1 = b_2$, $a_2 = b_1$ hoặc $a_2 = b_2$, các điểm còn lại phân biệt. Có hai đẳng thức: $a_1 = b_1$ và $a_2 = b_2$, hoặc $a_1 = b_2$ và $a_2 = b_1$. Ta được $1 + 4 + 2 = 7$.
2. Mô hình generic là $\mathsf{y}(\{1\})$. Tương đương của @prop:clto-schanuel-site gửi nó đến $\Phi(\{1\}) = \operatorname{Inj}(\{1\}, \mathbb{N}_{>0}) \cong \mathbb{N}_{>0}$, với $g \cdot n = g(n)$. Quan hệ $\#$ là ảnh của $\Phi(\{1, 2\})$, tập các cặp $(m, n)$ với $m \ne n$, với tác động lên cả hai thành phần.
:::

## Bài tập

::: solution exr:clto-graph
Lý thuyết không có tiên đề nào ngoài $\top \vdash_{x : V} \exists e \colon E \, (s(e) = x \vee t(e) = x)$. Trong $\mathsf{Set}$, tiên đề này nói rằng mỗi đỉnh là đầu hoặc cuối của một cạnh nào đó. Công thức có một phép hợp hữu hạn và không có phép hợp vô hạn nào, nên lý thuyết là mạch lạc. Cho $G$ có các đỉnh $a, b$ và một cạnh $e$ từ $a$ đến $b$. Khi đó $G \times G$ có bốn đỉnh $(a, a)$, $(a, b)$, $(b, a)$, $(b, b)$ và một cạnh $(e, e)$, từ $(a, a)$ đến $(b, b)$. Vậy $(a, b)$ không là đầu mút của cạnh nào, và $G \times G$ không phải là một mô hình.
:::

::: solution exr:clto-injective
Với câu thứ nhất, lấy $f(x) = f(y) \vdash_{x, y} x = y$. Với câu thứ hai, lấy hai dãy suy diễn $\top \vdash_{x} \exists y \, R(x, y)$ và $R(x, y) \wedge R(x, z) \vdash_{x, y, z} y = z$. Trong $\mathsf{Set}$, câu thứ hai nói rằng mỗi $x$ có một $y$ với $R(x, y)$, và rằng mỗi $z$ với $R(x, z)$ đều bằng $y$ này. Dãy suy diễn thứ nhất cho sự tồn tại, và dãy suy diễn thứ hai cho biết hai phần tử như vậy bằng nhau. Ngược lại, câu đó cho cả hai dãy suy diễn.
:::

::: solution exr:clto-empty-sort
Một mô hình trong $\mathcal{E}$ là một vật $X = MA$ với $X = [\![ x . \top ]\!] \le [\![ x . \bot ]\!] = 0$ trong $\operatorname{Sub}(X)$. Vậy $0 \to X$ là một đẳng cấu, và $X$ là vật đầu. Giữa hai vật đầu có đúng một mũi tên. Vậy $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$ tương đương với phạm trù có một vật và một mũi tên, và $f^\ast$ giữ vật đầu. Theo @prop:gmor-to-sets, $\mathsf{Geom}(\mathcal{E}, \mathsf{Set})$ tương đương với cùng phạm trù đó. Vậy $\mathsf{Set}$ phân loại $\mathbb{T}$, và mô hình generic là $\varnothing$.

Tiên đề $\top \vdash_{()} \bot$ nói $1 \le 0$ trong $\operatorname{Sub}(1)$. Chỉ topos tầm thường có một mô hình, như trong lời giải của @chk:clto-classifying-topos, và topos phân loại là tầm thường. Hai tiên đề khác nhau, vì không thể bỏ một biến khỏi một ngữ cảnh.
:::

::: solution exr:clto-sierpinski
Không có loại nào, nên ngữ cảnh duy nhất là $()$, và công thức nguyên tử là $p$. Một công thức ở dạng chuẩn tắc chính quy là một phép giao của các bản sao của $p$ và $\top$, nên nó tương đương với $\top$ hoặc với $p$. Theo @lem:clto-normal-form, mỗi công thức là một phép hợp của các công thức này. Vậy nó tương đương với $\bot$, với $p$ hoặc với $\top$, và $\bot \vdash p \vdash \top$. Ba lớp này khác nhau, theo @thm:clto-soundness áp dụng cho hai mô hình trong $\mathsf{Set}$, với $p$ sai và với $p$ đúng.

Một mũi tên $\{() . \varphi\} \to \{() . \psi\}$ là một công thức $\theta$ trong ngữ cảnh $()$ với $\theta \vdash \varphi \wedge \psi$ và $\varphi \vdash \theta$. Tính đơn trị không có nội dung gì. Vậy $\theta \dashv\vdash \varphi$, và có một mũi tên khi và chỉ khi $\varphi \vdash \psi$. Do đó $\mathcal{C}_{\mathbb{T}}$ là xích $\bot < p < \top$. Sàng rỗng phủ $\bot$. Mỗi sàng trên $p$ hay trên $\top$ không chứa mũi tên đồng nhất có phép hợp nhiều nhất là $\bot$ hay $p$, nên chỉ sàng cực đại là phủ.

Một bó $F$ có $F(\bot) = 1$, do sàng rỗng, và không có điều kiện nào khác. Vậy một bó là một ánh xạ $F(\top) \to F(p)$, và các mũi tên giữa các bó là các hình vuông giao hoán. Đây là $\mathsf{Set}^{\to}$, với $X_1 = F(\top)$ và $X_0 = F(p)$. Mô hình generic là $\mathsf{y}(p) \subseteq \mathsf{y}(\top) = 1$, vật $\varnothing \to 1$ bên trong $1 \to 1$. Các điểm là hai mô hình trong $\mathsf{Set}$, với một mũi tên từ điểm mà tại đó $p$ sai đến điểm mà tại đó $p$ đúng. Cùng phạm trù này là topos các bó trên không gian Sierpiński $\{0, 1\}$ với các tập mở $\varnothing$, $\{1\}$ và $\{0, 1\}$.
:::

::: solution exr:clto-fields
1. Ta dùng @cor:intl-site-forcing trên site các tập mở của $X$, trong đó các sàng phủ đến từ các phủ mở. Một lát cắt $s \in R(V)$ cưỡng bức $x = 0$ khi $s = 0$. Nó cưỡng bức $\exists y \, (x y = 1)$ khi $V$ có một phủ mà trên mỗi phần của phủ đó $s$ có một nghịch đảo. Các nghịch đảo là duy nhất, nên chúng dán lại được, và điều này có nghĩa là $s$ là một phần tử khả nghịch trong $R(V)$. Theo phần 2 của hệ quả, $s$ cưỡng bức phép hợp khi $V$ có một phủ bởi các phần mà trên đó $s$ là $0$ hoặc là một phần tử khả nghịch. Tiên đề có $\top$ ở vế trái đòi hỏi điều này với mỗi $s$. Giai đoạn $V$ cưỡng bức $0 = 1$ khi $0 = 1$ trong $R(V)$, và nó cưỡng bức $\bot$ khi họ rỗng phủ $V$, tức là khi $V = \varnothing$. Vậy $0 = 1 \vdash \bot$ nói $R(V) \ne 0$ với $V \ne \varnothing$.
2. Cho $s \in R(X)$. Cho $V_0$ là hợp của các tập mở mà trên đó hạn chế của $s$ là $0$, và $V_1$ là hợp của các tập mở mà trên đó hạn chế của $s$ là một phần tử khả nghịch. Điều kiện bó cho $s = 0$ trên $V_0$, và $s$ là một phần tử khả nghịch trên $V_1$, vì các nghịch đảo dán lại được. Theo phần 1, $V_0 \cup V_1 = X$. Trên $V_0 \cap V_1$, $0$ là một phần tử khả nghịch, nên $R(V_0 \cap V_1) = 0$, và $V_0 \cap V_1 = \varnothing$. Vì $X$ liên thông, $V_0 = X$ hoặc $V_1 = X$. Vậy $s$ là $0$ hoặc là một phần tử khả nghịch, và $0 \ne 1$ trong $R(X)$ vì $X \ne \varnothing$. Do đó $R(X)$ là một trường.
3. Lấy lát cắt $s(t) = t$ trên $\mathbb{R}$. Một tập mở $W$ chứa $0$ cũng chứa các điểm khác, nên $s$ không là $0$ trên $W$. Và $s(0) = 0$, nên $s$ không có nghịch đảo trên $W$. Vậy không có phủ nào của $\mathbb{R}$ như trong phần 1, và $\mathcal{C}_{\mathbb{R}}$ không phải là một mô hình. Ngược lại, bó các hàm hằng địa phương nhận giá trị trong một trường là một mô hình.
:::

::: solution exr:clto-groups
Nhóm generic là $U$, với $U(B) = B$. Trong một topos tiền bó, nghĩa của một phương trình được lấy tại từng giai đoạn (@cor:intl-site-forcing). Vậy $[\![ x . x x = e ]\!](B) = \{ b \in B : b b = e \}$. Đặt $Z = \langle x \mid x x = e \rangle$. Một đồng cấu $Z \to B$ được xác định bởi ảnh $b$ của $x$, và mỗi $b$ với $b b = e$ đều xuất hiện. Vậy $\mathsf{Grp}_{\mathrm{fp}}(Z, B) \cong \{ b : b b = e \}$, một cách tự nhiên theo $B$, và vật con này biểu diễn được. Điều này khớp với $[\![ \vec{x} . \varphi ]\!]_{G_{\mathbb{T}}} = \mathsf{y}\{\vec{x} . \varphi\}$ của Mục 10.6.

Một dãy suy diễn $\top \vdash \psi$ là hằng đúng khi mỗi bộ tại mỗi giai đoạn thỏa mãn $\psi$ tại đó. Tại giai đoạn $B = \langle x, y \mid \; \rangle$, nhóm tự do trên hai chữ, ta có $x y \ne y x$. Vậy dãy suy diễn thứ nhất không hằng đúng. Trong các tiền bó, một phép hợp của các vật con là hợp tại từng giai đoạn. Tại giai đoạn $\langle x \mid \; \rangle \cong \mathbb{Z}$, chữ $x$ không có lũy thừa $x^n = e$ nào với $n \ge 1$. Vậy dãy suy diễn thứ hai cũng không hằng đúng.
:::

::: solution exr:clto-orders
1. Một thứ tự tuyến tính $\le$ trên một tập cho $x < y$ khi $x \le y$ và $x \ne y$. Một thứ tự ngặt $<$ cho $x \le y$ khi $x < y$ hoặc $x = y$. Hai phép gán này là nghịch đảo của nhau, và mỗi phép gán gửi mô hình đến mô hình.
2. Một đồng cấu giữa các mô hình của $\mathbb{T}_{<}$ trong $\mathsf{Set}$ giữ $<$. Nếu $x \ne y$, thì $x < y$ hoặc $y < x$, nên $h(x) \ne h(y)$. Vậy mỗi mũi tên của $\mathsf{Mod}_{\mathbb{T}_{<}}(\mathsf{Set})$ là đơn ánh, và do đó là đơn cấu. Trong $\mathsf{Mod}_{\mathbb{T}_{\le}}(\mathsf{Set})$, ánh xạ từ $\{0 < 1\}$ vào $\{0\}$ là đơn điệu, và nó không là đơn cấu: hai ánh xạ từ $\{0\}$ vào $\{0 < 1\}$ có cùng hợp thành với nó. Một tương đương là trung thành, và một hàm tử trung thành phản ánh các đơn cấu. Vậy hai phạm trù không tương đương. Chúng là các phạm trù điểm của các topos phân loại, nên các topos không tương đương.
3. Gọi lý thuyết mới là $\mathbb{T}'$. Trong $\mathbb{T}_{<}$, đặt $x \le' y$ là $x < y \vee x = y$ và $x \#' y$ là $x < y \vee y < x$. Trong $\mathbb{T}'$, đặt $x <' y$ là $x \le y \wedge x \# y$. Các tiên đề đúng với các ký hiệu mới, nhờ các phép suy dẫn sau.
   - Từ $x \# y$ và $y = x$ suy ra $x \# x$, nên $\bot$. Do đó $\mathbb{T}'$ chứng minh được $x \# y \vdash y \# x$, nhờ tiên đề $y = x \vee y \# x$ và quy tắc 6.
   - Trong $\mathbb{T}'$: $x <' x$ cho $x \# x$, nên $\bot$. Với tính bắc cầu, cho $x \le y$, $x \# y$, $y \le z$, $y \# z$. Khi đó $x \le z$. Theo tiên đề, $x = z$ hoặc $x \# z$. Nếu $x = z$, thì $y \le x$ và $x \le y$, nên $x = y$, và $x \# y$ cho $\bot$. Vậy $x \# z$. Với tính tam phân, kết hợp $x \le y \vee y \le x$ với $x = y \vee x \# y$ và tính đối xứng của $\#$.
   - Trong $\mathbb{T}_{<}$: $x \#' x$ cho $x < x$, nên $\bot$. Tiên đề tam phân cho $x = y \vee x \#' y$ và $x \le' y \vee y \le' x$. Với tính phản đối xứng, phân phối $(x < y \vee x = y) \wedge (y < x \vee y = x)$. Phần $x < y \wedge y < x$ cho $x < x$ theo tính bắc cầu, và các phần khác cho $x = y$.

   Các phép dịch là nghịch đảo của nhau sai khác một tương đương chứng minh được. Trong $\mathbb{T}_{<}$, $(x < y \vee x = y) \wedge (x < y \vee y < x) \dashv\vdash x < y$, vì các phần có $x = y$ và có $y < x$ cho $x < x$. Trong $\mathbb{T}'$, $(x \le y \wedge x \# y) \vee x = y \dashv\vdash x \le y$ nhờ tiên đề $x = y \vee x \# y$, và $(x \le y \wedge x \# y) \vee (y \le x \wedge y \# x) \dashv\vdash x \# y$ nhờ tính tuyến tính và tính đối xứng. Theo @thm:clto-soundness, các phép dịch cho các ánh xạ nghịch đảo nhau giữa các mô hình trong mỗi topos. Theo @lem:clto-homomorphisms, một đồng cấu giữ các quan hệ được định nghĩa. Vậy các phạm trù mô hình là đẳng cấu. Theo @prop:clto-inverse-image, $f^\ast$ giữ nghĩa của các công thức định nghĩa, nên các đẳng cấu giao hoán với $f^\ast$. Do đó $\mathbb{T}'$ và $\mathbb{T}_{<}$ là tương đương Morita.
:::

::: solution exr:clto-torsion
Trên một không gian rời rạc, các tập mở $\{n\}$ với $n \in V$ phủ $V$, và một bó $F$ có $F(V) = \prod_{n \in V} F(\{n\})$. Vậy $G$ là một bó, và các tích của các nhóm làm nó thành một nhóm trong $\mathsf{Sh}(X)$. Theo @prop:shfs-subsheaves, phép hợp của các bó con $[\![ x . x^k = e ]\!]$ là bao đóng của hợp của chúng. Vậy một lát cắt $s \in G(V)$ nằm trong $[\![ x . \bigvee_{k \ge 1} x^k = e ]\!]$ khi $V$ có một phủ mở mà trên mỗi phần của phủ đó $s$ có cấp hữu hạn. Phủ $V$ bằng các tập $\{n\}$. Trên $\{n\}$, lát cắt nằm trong $\mathbb{Z}/(n + 1)$, và lũy thừa bậc $n + 1$ của nó là $e$. Vậy $G$ là một mô hình.

Đặt $s = (1, 1, 1, \dots) \in G(X)$. Nếu $s^k = e$ với một $k \ge 1$ nào đó, thì $k$ chia hết cho $n + 1$ với mỗi $n$, điều này sai với $n = k$. Vậy $s$ có cấp vô hạn. Nhóm $G(X)$ là $\gamma_\ast G$, một ảnh trực tiếp, nên điều này khớp với Mục 10.2.
:::

::: solution exr:clto-not-provable
Trong $\mathsf{Set}$, mỗi chữ là đúng hoặc sai. Nếu $q$ đúng, thì các tiên đề là các tiên đề của @ex:clto-onto-reals, và chúng cho một ánh xạ từ $\mathbb{N}$ lên $\mathbb{R}$, mà ánh xạ như vậy không tồn tại. Vậy $q$ sai trong mỗi mô hình, và $q \vdash \bot$ hằng đúng trong mỗi mô hình. Cấu trúc có mọi chữ đều sai là một mô hình, vì mỗi vế trái đều sai.

Cho $\mathcal{E}$ và $V_{n, r}$ như trong chứng minh của @prop:clto-onto-reals. Đặt $q = 1$ và $p_{n, r} = V_{n, r}$. Khi đó $[\![ q \wedge \varphi ]\!] = [\![ \varphi ]\!]$, nên mỗi tiên đề mới đúng vì tiên đề cũ đúng. Và $[\![ q ]\!] = 1 \ne 0$. Theo @thm:clto-soundness, lý thuyết không chứng minh được $q \vdash \bot$.

Cho $Q = [\![ q ]\!]$ trong mô hình generic, một vật con của $1$ trong topos phân loại. Mỗi điểm $x$ ứng với một mô hình trong $\mathsf{Set}$, nên $x^\ast Q = 0$. Hai phép nhúng $\iota_1, \iota_2 \colon Q \to Q + Q$ có $x^\ast \iota_1 = x^\ast \iota_2$, vì cả hai đều xuất phát từ $0$. Nếu các điểm tách các ánh xạ, thì $\iota_1 = \iota_2$. Các tổng là rời nhau (@thm:gira-giraud), nên tích thớ của $\iota_1$ và $\iota_2$ là $0$. Với $\iota_1 = \iota_2$, tích thớ này là $Q$, nên $Q \cong 0$. Khi đó $q \vdash \bot$ hằng đúng trong mô hình generic, và @thm:clto-completeness cho một chứng minh, mà chứng minh như vậy không tồn tại. Vậy topos không có đủ điểm.
:::

::: solution exr:clto-germs
Điểm $x$ có hàm tử thớ làm ảnh ngược, nên $x^\ast \mathcal{C}_X$ là vành các mầm tại $x$. Theo @ex:clto-continuous-functions, $\mathcal{C}_X$ là một vành địa phương, và theo @prop:clto-inverse-image, thớ của nó là một vành địa phương trong $\mathsf{Set}$. Một mầm của $f$ với $f(x) \ne 0$ là một phần tử khả nghịch, vì $f$ không có không điểm nào gần $x$ và $1 / f$ liên tục ở đó. Một mầm với $f(x) = 0$ không khả nghịch, vì $(f g)(x) = 0 \ne 1$. Vậy các phần tử không khả nghịch là các mầm triệt tiêu tại $x$, và chúng tạo thành iđêan cực đại.

Trên đường thẳng, các hàm $t \mapsto t$ và $t \mapsto 1 - t$ có các không điểm $0$ và $1$. Vậy không hàm nào trong hai hàm đó khả nghịch trong $\mathcal{C}(\mathbb{R})$, và tổng của chúng là $1$. Do đó $\mathcal{C}(\mathbb{R})$ không phải là vành địa phương. Nó là $\gamma_\ast \mathcal{C}_{\mathbb{R}}$, một ảnh trực tiếp.
:::

::: solution exr:clto-lean-frame
Các công thức tạo thành một kiểu quy nạp với các chữ, $\top$, các phép giao nhị phân và các phép hợp trên một kiểu chỉ số bất kỳ. Chứng minh là phép quy nạp của @lem:clto-normal-form. Một chữ là một phép hợp của một phép giao, và $\top$ là một phép hợp của phép giao rỗng. Với một phép giao của hai phép hợp, luật khung `iSup_inf_iSup` cho một phép hợp trên các cặp chỉ số, và `Finset.inf_union` gộp hai tập hữu hạn. Với một phép hợp của các phép hợp, `iSup_sigma` cho một phép hợp trên một kiểu sigma. Chúng tôi đã biên dịch tệp này với Mathlib trên máy thử của chúng tôi.

```lean
import Mathlib.Order.CompleteBooleanAlgebra
import Mathlib.Data.Finset.Lattice.Fold

universe u v

/-- Geometric formulas of propositional logic over the letters `P`:
letters, truth, binary meets and joins over any type of indices. -/
inductive GForm (P : Type u) : Type (u + 1)
  | letter : P → GForm P
  | top : GForm P
  | conj : GForm P → GForm P → GForm P
  | join : (ι : Type u) → (ι → GForm P) → GForm P

namespace GForm

variable {P : Type u}

/-- The value of a formula in a frame, for a value of each letter. -/
def eval {α : Type v} [Order.Frame α] (w : P → α) : GForm P → α
  | letter p => w p
  | top => ⊤
  | conj φ ψ => eval w φ ⊓ eval w ψ
  | join _ φ => ⨆ i, eval w (φ i)

/-- Each formula is a join of finite meets of letters, with one family of
finite sets of letters that serves in every frame. -/
theorem normal_form [DecidableEq P] (φ : GForm P) :
    ∃ (I : Type u) (S : I → Finset P), ∀ (α : Type v) [Order.Frame α] (w : P → α),
      eval w φ = ⨆ i, (S i).inf w := by
  induction φ with
  | letter p => exact ⟨PUnit, fun _ => {p}, fun α _ w => by
    simp only [eval, Finset.inf_singleton]
    exact iSup_const.symm⟩
  | top => exact ⟨PUnit, fun _ => ∅, fun α _ w => by
    simp only [eval, Finset.inf_empty]
    exact iSup_const.symm⟩
  | conj φ ψ ihφ ihψ =>
    obtain ⟨I, S, hS⟩ := ihφ
    obtain ⟨K, T, hT⟩ := ihψ
    refine ⟨I × K, fun x => S x.1 ∪ T x.2, fun α _ w => ?_⟩
    rw [eval, hS α w, hT α w, iSup_inf_iSup]
    simp only [Finset.inf_union]
  | join ι φ ih =>
    choose I S hS using ih
    refine ⟨Σ k, I k, fun x => S x.1 x.2, fun α _ w => ?_⟩
    rw [eval, iSup_sigma]
    exact iSup_congr fun k => hS k α w

end GForm
```
:::

::: solution exr:clto-pairs
1. Ta theo chứng minh của @thm:clto-algebraic. Phạm trù $\mathsf{Pair}$ là nhỏ và có các đối giới hạn hữu hạn. Vật đầu là $([0], \varnothing)$, và tổng của $([n], S)$ và $([m], T)$ là $([n + m], S + T)$. Cho $f, g \colon ([n], S) \to ([m], T)$. Bộ đối cân bằng của chúng là ánh xạ thương $q \colon [m] \to [k]$ theo quan hệ tương đương sinh bởi $f(i) \sim g(i)$, với tập con $q(T)$. Vậy $\mathcal{D} = \mathsf{Pair}^{\mathrm{op}}$ có các giới hạn hữu hạn. Theo @thm:gmor-diaconescu và @thm:gmor-lex-extension, chỉ cần chỉ ra $\mathsf{Lex}(\mathcal{D}, \mathcal{E}) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$, một cách tự nhiên theo $\mathcal{E}$.

   Đặt $\mathsf{x} = ([1], \varnothing)$ và $\mathsf{u} = ([1], \{1\})$. Ánh xạ đồng nhất của $[1]$ là một mũi tên $\mathsf{x} \to \mathsf{u}$ của $\mathsf{Pair}$, và nó là toàn cấu, vì một ánh xạ giữa các cặp được xác định bởi ánh xạ giữa các tập của nó. Vậy nó là một đơn cấu $\mathsf{u} \to \mathsf{x}$ trong $\mathcal{D}$. Mỗi $([n], S)$ là tổng trong $\mathsf{Pair}$ của một bản sao của $\mathsf{u}$ cho mỗi $i \in S$ và một bản sao của $\mathsf{x}$ cho mỗi $i \notin S$. Vậy nó là một tích của các vật này trong $\mathcal{D}$. Một ánh xạ $f \colon ([n], S) \to ([m], T)$ được xác định bởi các phần của nó tại các điểm $i$, và mỗi phần là một phép nhúng vào tổng hợp thành với một ánh xạ đồng nhất của $\mathsf{x}$ hay $\mathsf{u}$, hoặc với $\mathsf{x} \to \mathsf{u}$.

   Một hàm tử khớp trái $A$ cho $X = A(\mathsf{x})$ và đơn cấu $A(\mathsf{u}) \to X$, một mô hình $M_A$. Ngược lại, một mô hình $U \subseteq X$ cho $A_M([n], S) = \prod_{i \in [n]} Y_i$ với $Y_i = U$ khi $i \in S$ và $Y_i = X$ khi $i \notin S$. Ánh xạ $f$ cho $A_M(f) \colon \prod_j Y'_j \to \prod_i Y_i$ với thành phần $\pi_{f(i)}$, hợp thành tiếp với phép bao hàm $U \subseteq X$ khi $i \notin S$ và $f(i) \in T$. Đây là một hàm tử. Nó gửi vật đầu đến $1$ và gửi các tổng đến các tích. Với bộ đối cân bằng $q$ ở trên, $A_M([m], T) = [\![ \vec{y} . \bigwedge_{j \in T} U(y_j) ]\!]$, và bộ cân bằng của $A_M(f)$ và $A_M(g)$ thêm vào các phương trình $y_{f(i)} = y_{g(i)}$. Theo các quy tắc đẳng thức, các phương trình này cho $y_j = y_{j'}$ khi $j \sim j'$, và $U(y_j)$ với $j \in T$ cho $U$ tại mỗi điểm của lớp của $j$. Vậy $A_M(q)$ là đơn cấu có ảnh là bộ cân bằng này, và $A_M$ bảo toàn các giới hạn hữu hạn.

   Một hàm tử khớp trái $A$ được xác định sai khác đẳng cấu bởi $M_A$. Thật vậy, mỗi vật là một tích hữu hạn của $\mathsf{x}$ và $\mathsf{u}$, và mỗi mũi tên được dựng từ các phép chiếu và $\mathsf{u} \to \mathsf{x}$. Vậy $A \cong A_{M_A}$, và $M_{A_M} = M$. Một phép biến đổi $\alpha \colon A \Rightarrow B$ được xác định bởi $\alpha_{\mathsf{x}}$, vì $\alpha_{\mathsf{u}}$ là hạn chế của nó. Tính tự nhiên tại $\mathsf{u} \to \mathsf{x}$ nói rằng $\alpha_{\mathsf{x}}$ ánh xạ $U$ vào $U$, tức là nó là một đồng cấu. Hàm tử $g^\ast$ của một cấu xạ hình học giữ các tích và các đơn cấu, nên tương đương là tự nhiên. Mô hình generic là hàm tử Yoneda: $\mathsf{Pair}(\mathsf{x}, -)$ gửi $([n], S)$ đến $[n]$, và $\mathsf{Pair}(\mathsf{u}, -)$ gửi nó đến $S$.
2. Trong $\mathsf{Set}$, phần bù của $U$ trong $X$ là $X \setminus U$. Trong topos tiền bó, các phép giao và các phép hợp của các hàm tử con được lấy tại từng giai đoạn. Cho $W$ là một phần bù của vật con generic $V \subseteq Y$, với $V \cap W = \varnothing$ và $V \cup W = Y$. Tại giai đoạn $\mathsf{x}$, điểm $1$ thuộc $Y(\mathsf{x})$ và không thuộc $V(\mathsf{x}) = \varnothing$, nên $1 \in W(\mathsf{x})$. Mũi tên $\mathsf{x} \to \mathsf{u}$ của $\mathsf{Pair}$ gửi nó đến $1 \in W(\mathsf{u})$, vì $W$ là một hàm tử con. Nhưng $V(\mathsf{u}) = \{1\}$, nên $1 \in V(\mathsf{u}) \cap W(\mathsf{u})$, mâu thuẫn.
:::

::: solution exr:clto-compactness
1. Giả sử $\mathbb{T}$ không có mô hình nào trong $\mathsf{Set}$. Theo @thm:clto-coherent-completeness, $\mathbb{T}$ chứng minh được $\top \vdash_{()} \bot$, và theo Mục 10.8, có một phép suy dẫn mạch lạc chứng minh nó. Mỗi quy tắc của một phép suy dẫn mạch lạc có hữu hạn tiền đề. Một cây có cơ sở với phân nhánh hữu hạn là hữu hạn, vì theo bổ đề König, một cây như vậy mà vô hạn thì có một nhánh vô hạn. Vậy phép suy dẫn dùng một tập hữu hạn $\mathbb{T}_0$ các tiên đề, và $\mathbb{T}_0$ chứng minh được $\top \vdash_{()} \bot$. Theo @thm:clto-soundness, một mô hình của $\mathbb{T}_0$ trong $\mathsf{Set}$ sẽ có $1 \le \varnothing$, điều này sai. Vậy có một tập con hữu hạn không có mô hình.
2. Thêm một quan hệ $\#$ với các tiên đề $x \# x \vdash_{x} \bot$ và $\top \vdash_{x, y} x = y \vee x \# y$, và với mỗi $n \ge 0$ tiên đề $\top \vdash_{x_1, \dots, x_n} \exists y \, \bigwedge_{i} y \# x_i$. Lý thuyết mới $\mathbb{T}'$ là mạch lạc. Một tập con hữu hạn chỉ dùng các tiên đề này với $n \le N$. Một mô hình của $\mathbb{T}$ có ít nhất $N + 1$ phần tử, với $x \# y$ khi $x \ne y$, thỏa mãn chúng. Theo phần 1, $\mathbb{T}'$ có một mô hình $M$ trong $\mathsf{Set}$. Trong $M$, hai tiên đề đầu làm cho $\#$ là quan hệ $\ne$. Khi đó các tiên đề cuối nói rằng không tập con hữu hạn nào là toàn bộ $M$, nên $M$ là vô hạn, và nó là một mô hình của $\mathbb{T}$.
:::

::: solution exr:clto-dlo
*Mở rộng.* Cho $M$ là một mô hình trong $\mathsf{Set}$, cho $u \colon c \to d$ thuộc $\mathsf{O}$, và cho $a \colon c \to M$ là tăng ngặt. Khi đó $a = b u$ với một $b \colon d \to M$ tăng ngặt nào đó. Thêm các điểm của $d$ nằm ngoài $u(c)$ từng điểm một. Một điểm mới nằm giữa hai điểm cũ, hoặc dưới mọi điểm cũ, hoặc trên mọi điểm cũ, hoặc không có điểm cũ nào. Nhờ tính trù mật, nhờ hai tiên đề về đầu mút hoặc nhờ $\top \vdash_{()} \exists x \, \top$, $M$ có một điểm ở cùng vị trí.

1. Các số hữu tỷ tạo thành một mô hình. Cho $i \colon c \to d$ và $j \colon c \to e$ thuộc $\mathsf{O}$. Theo tính chất mở rộng từ $[0]$, có $\alpha \colon d \to \mathbb{Q}$. Theo tính chất mở rộng dọc theo $j$, có $\beta \colon e \to \mathbb{Q}$ với $\beta j = \alpha i$. Tập hữu hạn $\alpha(d) \cup \beta(e) \subseteq \mathbb{Q}$ đẳng cấu với một $[k]$ nào đó, và $\alpha$ và $\beta$ cho $i_2 \colon d \to [k]$ và $j_2 \colon e \to [k]$ với $i_2 i = j_2 j$. Đây là điều kiện hình vuông của @def:gtop-atomic cho $\mathsf{O}^{\mathrm{op}}$.
2. Theo @thm:gmor-continuous và @thm:gmor-filtering, các điểm là các hàm tử lọc liên tục $A \colon \mathsf{O}^{\mathrm{op}} \to \mathsf{Set}$. Ta theo chứng minh của @thm:clto-schanuel với $\mathcal{E} = \mathsf{Set}$, trong đó “địa phương” có nghĩa là “với một phần tử nào đó”. Với $u \colon c' \to c$ thuộc $\mathsf{O}$, ta viết $A(u) \colon A(c) \to A(c')$. Cho $\iota_i \colon [1] \to c$ chọn $i$.

   *Từ mô hình đến hàm tử.* Cho $A_M(c)$ là tập các ánh xạ tăng ngặt $c \to M$, với $A_M(u) a = a u$. (F1) đúng vì $A_M([0])$ có một phần tử. Với (F2), hợp của các ảnh của $a$ và $a'$ là một thứ tự hữu hạn $e \subseteq M$, và cả hai ánh xạ đều phân tích qua nó. Với (F3), $a f = a g$ với $a$ đơn ánh cho $f = g$. Một sàng khác rỗng chứa một $u \colon c \to d$ nào đó, và $A_M(u)$ là ánh xạ lên nhờ tính chất mở rộng, nên $A_M$ là liên tục. Một đồng cấu giữ $<$, nên nó cho một phép biến đổi.

   *Từ hàm tử đến mô hình.* Đặt $M = A([1])$, và $x < y$ nếu $(x, y) = (A(\iota_1) a, A(\iota_2) a)$ với một $a \in A([2])$ nào đó. Theo (F3), nếu $A(f) a = A(g) a$, thì $h f = h g$ với một $h$ đơn ánh, nên $f = g$. Gọi sự kiện này là (E).

   1. Nếu $z \in A(e)$ và $u, u' \colon [1] \to e$ có $u(1) < u'(1)$, thì $A(u) z < A(u') z$: lấy $a = A(v) z$, trong đó $v \colon [2] \to e$ chọn $u(1)$ và $u'(1)$.
   2. $x < x$ sai theo (E), vì $\iota_1 \ne \iota_2$. Theo (F2), $x$ và $y$ là $A(u) z$ và $A(u') z$ với một $z$ nào đó, và theo bước 1, $x < y$, $x = y$ hoặc $y < x$.
   3. Cho $x < y$ đến từ $p \in A([2])$ và $y < w$ đến từ $q \in A([2])$. Theo (F2), $p = A(v) z$ và $q = A(v') z$. Theo (E), $v(2) = v'(1)$. Vậy $v(1) < v'(2)$, và bước 1 cho $x < w$.
   4. Ánh xạ $A(c) \to M^c$, $a \mapsto (A(\iota_i) a)_i$, là đơn ánh. Nếu $a$ và $b$ có cùng ảnh, (F2) cho $a = A(v) z$ và $b = A(v') z$, và (E) cho $v \iota_i = v' \iota_i$ với mỗi $i$, nên $v = v'$.
   5. Ảnh của nó là tập các bộ tăng ngặt. Theo bước 1, ảnh nằm trong tập đó. Ngược lại, $A([0])$ khác rỗng theo (F1), và nó có một phần tử theo bước 4. Cho $x_1 < \dots < x_n$ với $(x_1, \dots, x_{n - 1})$ là ảnh của $a$. Theo (F2), $a = A(v) z$ và $x_n = A(v') z$. Theo các bước 1 đến 3, $v'(1)$ nằm trên mỗi $v(i)$. Vậy $v$ và $v'$ cho một $w \colon [n] \to e$, và $A(w) z$ có ảnh $(x_1, \dots, x_n)$.
   6. Tính liên tục làm cho $A(u)$ là ánh xạ lên với mỗi $u$. Với $[0] \to [1]$, $M$ khác rỗng. Với $\iota_1$ và $\iota_2 \colon [1] \to [2]$, không điểm nào là lớn nhất hay nhỏ nhất. Với ánh xạ $[2] \to [3]$ có ảnh $\{1, 3\}$, mỗi $x < y$ có một $z$ với $x < z < y$, theo bước 1.

   Theo các bước 4 và 5, $A \cong A_M$. Một phép biến đổi được xác định bởi thành phần của nó tại $[1]$, và tính tự nhiên tại $[2]$ cho thấy thành phần này giữ $<$. Vậy các điểm là các mô hình trong $\mathsf{Set}$, với các ánh xạ giữ $<$. Với các phần tử tại các giai đoạn, như trong chứng minh của @thm:clto-schanuel, cùng các bước đó đúng trong mỗi topos Grothendieck, nên topos này phân loại lý thuyết đó.
3. Theo phần 2, một đẳng cấu giữa các điểm là một đẳng cấu giữa các mô hình. Hai thứ tự trù mật đếm được không có đầu mút là đẳng cấu theo định lý Cantor (@thm:dfn-cantor). Vậy mỗi điểm có mô hình đếm được đều đẳng cấu với điểm của $\mathbb{Q}$.
:::

::: solution exr:clto-add-letter
1. Một $\Sigma[p]$-cấu trúc là một $\Sigma$-cấu trúc $M$ cùng với một vật con $P = [\![ p ]\!]$ của $M() = 1$. Các tiên đề của $\mathbb{T}$ không dùng $p$, nên cấu trúc là một mô hình khi $M$ là một mô hình của $\mathbb{T}$. Một đồng cấu là một đồng cấu $h$ giữa các $\Sigma$-cấu trúc với $P \le h_{()}^{-1}(P') = P'$. Vậy $\mathsf{Mod}_{\mathbb{T}[p]}(\mathcal{F}) \cong \mathsf{Mod}_{\mathbb{T}}(\mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1)$, trong đó tập sắp thứ tự bộ phận $\operatorname{Sub}_{\mathcal{F}}(1)$ được xem là một phạm trù. Theo @prop:clto-inverse-image, $f^\ast$ tác động lên cả hai nhân tử.
2. Viết $S_k = \{ g : (g, 1_k) \in S \}$, một sàng trên $c$. Sàng cực đại phủ. Với tính ổn định, cho $(f, h) \colon (c', k') \to (c, k)$. Nếu $f g \in S_k$, thì $(f g, h) = (f g, 1_k)(1, h) \in S$. Vậy $((f, h)^\ast S)_{k'}$ chứa $f^\ast S_k$, mà sàng này thuộc $J_{\mathbb{T}}(c')$. Với tính bắc cầu, giả sử $(f, h)^\ast R$ phủ với mỗi $(f, h) \in S$. Với $g \in S_k$, $((g, 1_k)^\ast R)_k = g^\ast R_k$ phủ, nên $R_k$ phủ theo tính bắc cầu của $J_{\mathbb{T}}$.

   Một tiền bó $F$ trên $\mathcal{D}$ là một cặp tiền bó $F_k = F(-, k)$ cùng với một ánh xạ $F_1 \to F_0$, phép hạn chế dọc theo $(1, 0 < 1)$. Ta chỉ ra rằng $F$ là một bó khi và chỉ khi $F_0$ và $F_1$ là các bó. Giả sử $F_0$ và $F_1$ là các bó, và cho $S \in K(c, k)$ với một họ tương thích $x$. Khi $k = 0$, $S$ là $S_0$ với mũi tên đồng nhất của $0$, và $F_0$ cho một phần tử dán duy nhất. Khi $k = 1$, các mũi tên $(g, 1_1)$ với $g \in S_1$ cho một họ tương thích của $F_1$, với một phần tử dán duy nhất $y$. Cho $(g, h) \in S$ với $h \colon 0 \to 1$ và $g \colon d \to c$. Với mỗi $g'$ trong sàng phủ $g^\ast S_1$, tính tương thích cho $x_{(g, h)} \cdot (g', 1_0) = x_{(g g', 1_1)} \cdot (1, h) = y \cdot (g, h) \cdot (g', 1_0)$. Vì $F_0$ là tách, $x_{(g, h)} = y \cdot (g, h)$. Ngược lại, cho $F$ là một bó và $R \in J_{\mathbb{T}}(c)$. Sàng $R \times \{1_0\}$ phủ $(c, 0)$, nên $F_0$ là một bó. Sàng sinh bởi các $(g, 1_1)$ với $g \in R$ phủ $(c, 1)$. Mỗi mũi tên của nó là $(g, 1_1)(1, h)$ với $g \in R$, nên một họ tương thích của $F_1$ trên $R$ mở rộng lên sàng đó bằng $x_{(g, h)} = x_g \cdot (1, h)$. Vậy $F_1$ là một bó. Do đó $\mathsf{Sh}(\mathcal{D}, K) \simeq \mathcal{E}^{\to}$, với $X_1 = F_1$ và $X_0 = F_0$.
3. Theo @prop:clto-syntactic-structure, $\mathcal{C}_{\mathbb{T}}$ có các giới hạn hữu hạn, và xích $\mathsf{2}$ có các phép giao và phần tử lớn nhất $1$. Các giới hạn trong $\mathcal{D}$ được lấy trong từng nhân tử, nên $(c, k) \cong (c, 1) \times (t, k)$. Giả sử $A$ bảo toàn các giới hạn hữu hạn. Khi đó $A(t, 1) \cong 1$, và $(t, 0) \to (t, 1)$ là đơn cấu, nên $P = A(t, 0)$ là một vật con của $1$. Do đó $A(c, 1) = B(c)$ với $B$ khớp trái, $A(c, 0) \cong B(c) \times P$, và $A$ gửi $(1, 0 < 1)$ đến phép chiếu $B(c) \times P \to B(c)$. Ngược lại, $B$ và $P$ cho $A(c, k) = B(c) \times Q(k)$, với $Q(1) = 1$ và $Q(0) = P$. Hàm tử $Q \colon \mathsf{2} \to \mathcal{F}$ bảo toàn các giới hạn hữu hạn, vì $P \times P \cong P$. Một tích của hai hàm tử bảo toàn các giới hạn hữu hạn thì bảo toàn chúng, vì các giới hạn giao hoán với các tích. Một phép biến đổi $A \Rightarrow A'$ là một phép biến đổi $B \Rightarrow B'$ cùng với $P \le P'$. Vậy $\mathsf{Lex}(\mathcal{D}, \mathcal{F}) \simeq \mathsf{Lex}(\mathcal{C}_{\mathbb{T}}, \mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1)$.
4. $A$ là liên tục khi và chỉ khi $B$ là liên tục. Thật vậy, $S \in K(c, k)$ chứa các mũi tên $(g, 1_k)$ với $g \in S_k$, và $A(g, 1_k) = B(g) \times Q(k)$. Hàm tử $- \times Q(k)$ là một liên hợp trái, nên nó giữ các họ toàn cấu đồng thời. Ngược lại, sàng sinh bởi $R \times \{1_1\}$ phủ $(c, 1)$, và mỗi mũi tên của nó phân tích qua một $(g, 1_1)$ nào đó. Theo @thm:gmor-continuous và @thm:gmor-lex-extension, và theo @thm:clto-models-functors,
   $$ \mathsf{Geom}(\mathcal{F}, \mathcal{E}^{\to}) \simeq \mathsf{Lex}_{J_{\mathbb{T}}}(\mathcal{C}_{\mathbb{T}}, \mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1) , $$
   trong đó $\mathsf{Lex}_{J_{\mathbb{T}}}$ chứa các hàm tử khớp trái liên tục. Cùng với phần 1, đây là $\mathsf{Mod}_{\mathbb{T}[p]}(\mathcal{F})$. Mỗi bước giao hoán với $g^\ast$, nên $\mathcal{E}^{\to}$ phân loại $\mathbb{T}[p]$.

   Với lý thuyết rỗng không có loại nào, $\mathcal{E} = \mathsf{Set}$, và $\mathsf{Set}^{\to}$ là topos Sierpiński của @exr:clto-sierpinski, topos này phân loại các vật con của $1$. Vậy công thức hiển thị trên nói $\mathsf{Geom}(\mathcal{F}, \mathcal{E}^{\to}) \simeq \mathsf{Geom}(\mathcal{F}, \mathcal{E}) \times \mathsf{Geom}(\mathcal{F}, \mathsf{Set}^{\to})$, một cách tự nhiên theo $\mathcal{F}$. Đây là tính chất của một tích của $\mathcal{E}$ và topos Sierpiński. [@breiner2014, Bổ đề 4.1.2] phát biểu công thức tích này.
:::
