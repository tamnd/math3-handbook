---
title: "Lời giải"
source: content/F10-topos-theory/04-giraud/solutions.md
source_hash: "a8c240ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gira-sums
1. Các phần là $f^{-1}(\{a\}) = \{1, 2\}$ và $f^{-1}(\{b, c\}) = \{3, 4\}$, và $\{1, 2, 3, 4\}$ là tổng của chúng.
2. Tích thớ của $\iota_1$ là tập các cặp $(m, n)$ với $(2m, 0) = (n, 0)$, và tập này là một bản sao của $\mathbb{Z}$, đánh chỉ số bởi $m$. Tích thớ của $\iota_2$ là $0$. Tổng của chúng là $\mathbb{Z}$, nên ánh xạ này chia nguồn của nó. Nó phân tích qua $\iota_1$. Chỉ những ánh xạ không phân tích qua một hạng tử, như đường chéo, mới cho thấy lỗi.
3. Bó đầu có $0(U) = \varnothing$ với mỗi $U$ khác rỗng và có một phần tử tại $\varnothing$, theo điều kiện bó cho phủ rỗng. Một ánh xạ $F \to 0$ cho một hàm $F(U) \to \varnothing$, nên $F(U)$ rỗng với mỗi $U$ khác rỗng, và $F$ là vật đầu.
:::

::: answer chk:gira-quotients
1. Cặp hạt nhân là $\{(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)\}$.
2. Không. Nó chứa $(1, 2)$ nhưng không chứa $(2, 1)$, nên nó không đối xứng.
3. Có. Quan hệ $x - y \in \mathbb{Z}$ là cặp hạt nhân của $\mathbb{R} \to \mathbb{R}/\mathbb{Z}$. Xem như một không gian con của $\mathbb{R} \times \mathbb{R}$, cặp hạt nhân này là hợp của các đường thẳng đóng $y = x + n$. Mỗi đường thẳng mở trong nó, vì $\mathbb{Z}$ rời rạc trong $\mathbb{R}$. Vậy nó đồng phôi với $\mathbb{R} \times \mathbb{Z}_d$.
4. Trên $V_-$ ta có $s_2^- = -s_2^+ = -s_1^- = s_1^+$, và trên $V_+$ ta có $s_1^+ = s_2^+ \ne s_2^-$. Vậy $W = V_-$.
:::

::: answer chk:gira-generators
1. Nếu $f \ne g \colon X \to Y$, thì $f(x) \ne g(x)$ với một $x$ nào đó, và ánh xạ $1 \to X$ tại $x$ tách $f$ và $g$. Tập $\{\varnothing\}$ không sinh. Với $X \ne \varnothing$, hai ánh xạ khác nhau $X \to Y$ trùng nhau sau ánh xạ duy nhất $\varnothing \to X$.
2. Tổng $A$ có một bản sao của $\mathsf{y}(V)$ và một bản sao của $\mathsf{y}(E)$. Tổng $B$ có hai bản sao của $\mathsf{y}(V)$, một bản sao cho mỗi đầu mút của khuyên.
3. Mọi tập, kể cả $\varnothing$. Trong một tập sắp thứ tự bộ phận, không có hai mũi tên song song khác nhau. Vậy điều kiện của @def:gira-generating-set luôn thỏa mãn, vì không có cặp nào cần kiểm tra.
:::

::: answer chk:gira-site
1. Một sàng trên $d$ trong $\mathcal{C}_{\mathcal{G}}$ gồm các mũi tên có nguồn nằm trong $\mathcal{G}$. Tích thớ $d \times_c \operatorname{dom} f$ là một vật của $\mathcal{E}$, và nó không nhất thiết nằm trong $\mathcal{G}$.
2. Site phải nhỏ để các bó trên nó được định nghĩa như trong Chương 3, và các tổng theo các cặp $(A, a)$ phải tồn tại. Với lớp mọi tập, $\mathcal{C}_{\mathcal{G}}$ là $\mathsf{Set}$, và phạm trù này không nhỏ. Các cặp $(A, a)$ với $a \colon A \to X$ tạo thành một lớp thực sự, và lớp này không có tổng trong $\mathsf{Set}$.
3. $\Phi(X)(1)$ là tập các điểm bất động của $\sigma$ trong $X$, tức là điểm $1$, nên nó có một phần tử. $\Phi(X)(\mathbb{Z}/2)$ là $X$, có ba phần tử. Như trong @ex:gira-two-site, $\Phi(X)(1)$ là tập các điểm bất động của $\sigma$ trên $\Phi(X)(\mathbb{Z}/2)$.
:::

::: answer chk:gira-equivalence
1. Có một cặp $(c, *)$ cho mỗi $c \in \mathcal{G}$, nên $A = \coprod_{c \in \mathcal{G}} c$. Bó cuối là $\Phi(1)$, nên $L F \cong L \Phi(1) \cong 1$, vật cuối của $\mathcal{E}$.
2. Hai lần. Khi $D$ là vật đầu, sàng rỗng phủ $D$, và $F(D)$ có đúng một phần tử vì $F$ là một bó. Ở cuối chứng minh, $x$ và $x'$ trùng nhau trên một sàng phủ, và chúng bằng nhau vì $F$ là tách.
3. Tích thớ của hai ánh xạ giữa các vật của $\mathcal{G}_1 \setminus \mathcal{G}_0$ không nhất thiết nằm trong $\mathcal{G}_1$. Mỗi bước thêm các vật mới có các tích thớ mới, và chỉ có hợp là đóng với các tích thớ.
:::

::: answer chk:gira-uses
1. Giới hạn của một biểu đồ bất kỳ gồm các tập có một phần tử là một tập có một phần tử, kể cả với biểu đồ rỗng. Vậy $H$ gửi các đối giới hạn đến các giới hạn, và $H \cong \mathcal{E}(-, T)$ với một vật $T$ nào đó. Khi đó $\mathcal{E}(X, T)$ có một phần tử với mỗi $X$, nên $T$ là vật cuối.
2. Không. Một hàm tử liên hợp trái bảo toàn các tổng. Nhưng $(1 \sqcup 1) \times (1 \sqcup 1)$ có bốn phần tử, còn $(1 \times 1) \sqcup (1 \times 1)$ có hai phần tử.
3. Ở đây $F = 1 \sqcup 1$, và $\mathsf{Sh}(S^1)/F \simeq \mathsf{Sh}(S^1 \sqcup S^1) \simeq \mathsf{Sh}(S^1) \times \mathsf{Sh}(S^1)$. Một bó trên $F$ là một cặp bó trên đường tròn.
:::

::: answer chk:gira-localic
1. Một bó dưới cuối $U$ có nhiều nhất một phần tử tại mỗi giai đoạn. Cho $W$ là hợp của các tập mở $V$ mà $U(V)$ khác rỗng. Theo điều kiện bó, $U(W)$ khác rỗng, và $U = \mathsf{y}(W)$. Vậy các vật dưới cuối là các bó $\mathsf{y}(W)$, và $\operatorname{Sub}(1) \cong \mathsf{Open}(X)$.
2. Có ba vật: $\varnothing \to \varnothing$, $\varnothing \to 1$ và $1 \to 1$. Chúng ứng với các tập mở $\varnothing$, $\{1\}$ và $S$. Không có ánh xạ $1 \to \varnothing$.
3. Một tiền bó con của $1$ là một tập dưới của $P$. Có năm tập: $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ và $P$.
:::

::: answer chk:gira-non-examples
1. (G2) không thỏa mãn. Nhóm tầm thường là một vật không, và theo @exr:gira-zero-object, các tổng ổn định sẽ làm mỗi nhóm hữu hạn thành tầm thường. Các tổng đếm được cũng không tồn tại, như trong phần 4 của @prop:gira-non-examples.
2. Ánh xạ $e$ là đơn ánh, nên cặp hạt nhân của nó là đường chéo $\{(a, a), (b, b)\}$.
3. Không. Họ rỗng không có tổng, vì không có vật đầu, nên (G2) không thỏa mãn. (G1) cũng không thỏa mãn: hai ánh xạ $1 \to \{0, 1\}$ không có tích thớ, vì không có tập khác rỗng nào có ánh xạ đến cả hai điểm.
:::

::: solution exr:gira-kernel-four
Cặp hạt nhân là tập các cặp $(i, j)$ với $q(i) = q(j)$: $9$ cặp với $i, j \in \{1, 2, 3\}$ và cặp $(4, 4)$, tổng cộng $10$ cặp. Nó là một quan hệ tương đương với các lớp $\{1, 2, 3\}$ và $\{4\}$. Một hàm từ $\{1, 2, 3, 4\}$ đối cân bằng hai phép chiếu khi và chỉ khi nó hằng trên mỗi lớp. Khi đó nó phân tích theo đúng một cách qua $q$. Vậy $q$ là một bộ đối cân bằng.
:::

::: solution exr:gira-pointed
Các đơn cấu của các tập có điểm gốc là các ánh xạ đơn ánh, và các phép nhúng vào $X \vee Y$ là đơn ánh. Tích thớ của chúng là tập các cặp $(x, y)$ có cùng ảnh trong $X \vee Y$. Chỉ có các điểm gốc gặp nhau, nên tích thớ là $\{*\}$, một vật không, và nó là vật đầu.

Tổng $1 \vee 1$ là $1$, với cả hai phép nhúng đều bằng $1_1$. Cho $X = \{*, x\}$. Kéo lùi mỗi phép nhúng theo $X \to 1$ cho $X$. Nếu các tổng ổn định, thì $X$ sẽ là tổng $X \vee X$ với cả hai phép nhúng là $1_X$. Nhưng $X \vee X$ có ba phần tử, và ánh xạ $X \vee X \to X$ bằng $1_X$ trên cả hai hạng tử không phải là một song ánh.
:::

::: solution exr:gira-preorder
Trong một tiền thứ tự, có nhiều nhất một mũi tên giữa hai vật, nên hai phép nhúng là một mũi tên $\iota$. Nó là một đơn cấu theo (G2). Tích thớ của một đơn cấu với chính nó là nguồn của nó, với các ánh xạ đồng nhất. Vậy tích thớ của $\iota_1$ và $\iota_2$ là $1$, và theo tính rời, $1$ là vật đầu. Mỗi vật $X$ có một ánh xạ $X \to 1$ đến một vật đầu ngặt, nên $X$ là vật đầu. Mọi vật đều đẳng cấu với nhau, và mỗi tập hom có một phần tử. Hàm tử đến phạm trù có một mũi tên là đầy đủ và trung thành, và nó toàn ánh cốt yếu, nên nó là một phép tương đương (@thm:eqv-criterion).
:::

::: solution exr:gira-zero-object
Các ánh xạ đi ra từ $0$ là duy nhất, nên $0$ cùng với hai phép nhúng $1_0$ là một tổng của $0$ và $0$. Cho $u \colon A \to 0$. Kéo lùi $1_0$ theo $u$ cho $A$ với phép chiếu $1_A$. Theo tính ổn định, $A$ là một tổng của $A$ và $A$ với cả hai phép nhúng là $1_A$. Vậy với hai ánh xạ bất kỳ $f, g \colon A \to Y$, có một ánh xạ $h$ với $h = h 1_A = f$ và $h = g$, nên $f = g$. Áp dụng điều này cho $1_A$ và cho hợp thành $A \to 0 \to A$. Chúng bằng nhau, và hợp thành $0 \to A \to 0$ là $1_0$, vì $0$ là vật đầu. Vậy $A \cong 0$.
:::

::: solution exr:gira-cring
Với $\mathbb{Q}$, mỗi tenxơ $(a/b) \otimes (c/d)$ bằng $(ac/bd) \otimes 1$, và phép nhân cho một đẳng cấu $\mathbb{Q} \otimes \mathbb{Q} \to \mathbb{Q}$. Cả hai phép nhúng trở thành ánh xạ đồng nhất của $\mathbb{Q}$. Chúng là các đơn cấu, nhưng tích thớ của chúng là $\mathbb{Q}$, không phải vành đầu $\mathbb{Z}$. Vậy tổng này không rời.

Với $\mathbb{Z}/2$ và $\mathbb{Z}/3$, ta có $1 \otimes 1 = 3 (1 \otimes 1) - 2 (1 \otimes 1) = 1 \otimes 3 - 2 \otimes 1 = 0$. Vậy tổng là vành không. Phép nhúng $\mathbb{Z}/2 \to 0$ không phải là một đơn cấu: hai ánh xạ khác nhau $\mathbb{Z}[x] \to \mathbb{Z}/2$ với $x \mapsto 0$ và $x \mapsto 1$ trùng nhau sau nó.
:::

::: solution exr:gira-set-op
Vật đầu của $\mathsf{Set}^{\mathrm{op}}$ là tập cuối $1$. Một ánh xạ $X \to 1$ trong $\mathsf{Set}^{\mathrm{op}}$ là một ánh xạ tập $1 \to X$, và ánh xạ này tồn tại với mỗi $X$ khác rỗng. Với $X = \{0, 1\}$, vật $X$ không phải là vật đầu trong $\mathsf{Set}^{\mathrm{op}}$, vì $X$ không phải là vật cuối trong $\mathsf{Set}$. Vậy vật đầu không ngặt, và (G2) không thỏa mãn.
:::

::: solution exr:gira-groups
Một quan hệ tương đương nội tại là một nhóm con $R \subseteq G \times G$ có tính phản xạ, đối xứng và bắc cầu. Tập $N$ là một nhóm con. Với $h \in G$ và $(g, 1) \in R$, ta cũng có $(h, h)(g, 1)(h^{-1}, h^{-1}) = (h g h^{-1}, 1) \in R$, nên $N$ là nhóm con chuẩn tắc. Nếu $(a, b) \in R$, thì $(a, b)(b^{-1}, b^{-1}) = (a b^{-1}, 1) \in R$, nên $a b^{-1} \in N$. Ngược lại, nếu $a b^{-1} \in N$, thì $(a b^{-1}, 1)(b, b) = (a, b) \in R$. Vậy $R$ là cặp hạt nhân của $G \to G/N$.

Nhóm tầm thường là một vật không. Theo @exr:gira-zero-object, các tổng ổn định sẽ làm mỗi nhóm thành tầm thường, nên (G2) không thỏa mãn.
:::

::: solution exr:gira-graph-generators
1. $\{\mathsf{y}(V)\}$ không sinh. Cho $Y$ có hai đỉnh $u, w$ và hai cạnh từ $u$ đến $w$. Hai ánh xạ $\mathsf{y}(E) \to Y$ trùng nhau trên các đỉnh, nên chúng trùng nhau sau mỗi ánh xạ từ $\mathsf{y}(V)$. Tập $\{\mathsf{y}(E)\}$ không sinh. Đồ thị $\mathsf{y}(V)$ không có cạnh, nên không có ánh xạ $\mathsf{y}(E) \to \mathsf{y}(V)$, và hai ánh xạ $\mathsf{y}(V) \to \mathsf{y}(V) \sqcup \mathsf{y}(V)$ trùng nhau sau mỗi ánh xạ từ $\mathsf{y}(E)$. Tập $\{\mathsf{y}(V), \mathsf{y}(E)\}$ sinh, theo @ex:gira-generators. Đồ thị $\mathsf{y}(V) \sqcup \mathsf{y}(E)$ có một cạnh, nên nó không có ánh xạ nào vào $\mathsf{y}(V)$, và cặp thứ hai cho thấy nó không sinh. Tổng quát, một đồ thị có cạnh không sinh do cặp thứ hai, và một đồ thị không có cạnh không sinh do cặp thứ nhất.
2. Các mũi tên $s$ và $r$ cho các ánh xạ $\mathsf{y}(s) \colon \mathsf{y}(V) \to \mathsf{y}(E)$ và $\mathsf{y}(r) \colon \mathsf{y}(E) \to \mathsf{y}(V)$ với $\mathsf{y}(r) \mathsf{y}(s) = \mathsf{y}(r s) = 1$. Giả sử $f a \ne g a$ với một $a \colon \mathsf{y}(V) \to X$ nào đó. Khi đó $a = (a \, \mathsf{y}(r)) \mathsf{y}(s)$, nên $f a \mathsf{y}(r) \ne g a \mathsf{y}(r)$. Vì các tiền bó biểu diễn được sinh, nên $\{\mathsf{y}(E)\}$ sinh.
3. Theo bổ đề Yoneda, các ánh xạ $G \to X$ là các phần tử của $X$. Nếu $f(x) \ne g(x)$, thì ánh xạ $G \to X$ tại $x$ tách $f$ và $g$.
:::

::: solution exr:gira-countable
(G1): một giới hạn hữu hạn của các tập đếm được là một tập con của một tích hữu hạn các tập đếm được, nên nó đếm được, và nó là một giới hạn trong $\mathcal{E}$. (G3) và (G4): thương của một tập đếm được là đếm được, nên các lập luận cho $\mathsf{Set}$ vẫn áp dụng được. Tập $\{0, 1\}$ nằm trong $\mathcal{E}$, nên các toàn cấu là các toàn ánh, như trong $\mathsf{Set}$. (G5): điểm $1$ sinh.

(G2) không thỏa mãn. Cho $K$ là một tổng của một họ các bản sao của $1$ được đánh chỉ số bởi $\mathbb{R}$. Nếu hai phép nhúng $\iota_i$ và $\iota_j$ là cùng một điểm, thì tích thớ của chúng sẽ là $1$, và $1$ không phải là vật đầu. Vậy các phép nhúng là các điểm khác nhau của $K$, nên $K$ không đếm được, mâu thuẫn.
:::

::: solution exr:gira-product
Trong $\mathcal{C} \sqcup \mathcal{D}$, không có mũi tên nào giữa $\mathcal{C}$ và $\mathcal{D}$. Vậy một sàng trên $c \in \mathcal{C}$ là một sàng trong $\mathcal{C}$. Cho các phủ của $c$ là $J(c)$, và các phủ của $d \in \mathcal{D}$ là $K(d)$. Ba quy tắc đều thỏa mãn, vì mỗi quy tắc chỉ liên quan đến các mũi tên vào một vật. Một tiền bó trên $\mathcal{C} \sqcup \mathcal{D}$ là một cặp tiền bó, và điều kiện bó tại $c$ chỉ liên quan đến phần trên $\mathcal{C}$. Vậy $\mathsf{Sh}(\mathcal{C} \sqcup \mathcal{D}) \simeq \mathsf{Sh}(\mathcal{C}, J) \times \mathsf{Sh}(\mathcal{D}, K)$. Phạm trù $\mathcal{C} \sqcup \mathcal{D}$ là nhỏ. Một tích của các phạm trù tương đương với hai phạm trù này thì tương đương với tích của chúng.
:::

::: solution exr:gira-arrows
Cho $U = (\varnothing \to 1)$ và $T = (1 \to 1)$. Một ánh xạ $U \to (A \to B)$ là một phần tử của $B$. Một ánh xạ $T \to (A \to B)$ là một phần tử của $A$, cùng với ảnh của nó trong $B$. Hai ánh xạ khác nhau $(\alpha, \beta)$ và $(\alpha', \beta')$ khác nhau tại một phần tử nào đó của $A$ hoặc của $B$, và ánh xạ tương ứng từ $T$ hoặc từ $U$ tách chúng. Vậy $\{U, T\}$ sinh.

Có một ánh xạ $U \to T$ và không có ánh xạ $T \to U$, vì không có ánh xạ $1 \to \varnothing$. Vậy $\mathcal{C}_{\mathcal{G}}$ là xích $U < T$. Sàng rỗng trên $U$ không phủ, vì $U$ không phải là vật đầu. Sàng $\{U \to T\}$ không phủ $T$, vì phần $\varnothing \to 1$ của nó trên các nguồn không phải là toàn ánh. Vậy chỉ các sàng cực đại phủ, và $\mathcal{E} \simeq \mathsf{PSh}(U < T)$. Đây là site con trù mật gồm các tập mở khác rỗng $\{1\} < S$ của không gian Sierpiński, và cả hai cách đều cho phạm trù các ánh xạ giữa các tập.
:::

::: solution exr:gira-graph-subterminal
Đồ thị cuối là một đỉnh có một khuyên. Các đồ thị con của nó là $\varnothing$, đỉnh $v$ không có khuyên, và $1$, với $\varnothing < v < 1$. Cho $Y$ có một đỉnh và hai khuyên, và cho $f, g \colon \mathsf{y}(E) \to Y$ gửi cạnh đến hai khuyên. Các ánh xạ từ các đồ thị dưới cuối vào $\mathsf{y}(E)$ đi ra từ $\varnothing$ và từ $v$, vì $\mathsf{y}(E)$ không có khuyên. Sau một ánh xạ như vậy, $f$ và $g$ trùng nhau, vì $Y$ có một đỉnh. Vậy các đồ thị dưới cuối không sinh, và theo @thm:gira-localic, topos các đồ thị không phải là topos locale.
:::

::: solution exr:gira-slice-epi
Cho $h \colon (A, p h) \to (B, p)$ là một ánh xạ trên $X$. Các ánh xạ của $\mathcal{E}/X$ là các ánh xạ của $\mathcal{E}$, nên một toàn cấu của $\mathcal{E}$ là một toàn cấu của $\mathcal{E}/X$. Ngược lại, cho $h$ là một toàn cấu của $\mathcal{E}/X$, và cho $u h = v h$ với $u, v \colon B \to Y$. Các ánh xạ $(u, p), (v, p) \colon B \to Y \times X$ là các ánh xạ trên $X$ đến phép chiếu $Y \times X \to X$. Chúng thỏa mãn $(u, p) h = (u h, p h) = (v h, p h) = (v, p) h$. Vậy $(u, p) = (v, p)$, và $u = v$ sau phép chiếu thứ nhất.
:::

::: solution exr:gira-colimit-generators
Với một mũi tên $k \colon (d, y) \to (c, x)$ của biểu đồ, ta có $y = x k$, nên các ánh xạ $x$ tạo thành một đối nón. Cho $(h_{(c, x)} \colon c \to Y)$ là một đối nón khác. Khi đó $h_{(c, x)} k = h_{(d, x k)}$ với mỗi $k$ của $\mathcal{C}_{\mathcal{G}}$. Vậy $\tau(x) = h_{(c, x)}$ là một ánh xạ tiền bó $\Phi(X) \to \Phi(Y)$. Theo phần 3 của @lem:gira-restricted-yoneda, $\tau = \Phi(h)$ với đúng một $h \colon X \to Y$. Tức là $h x = h_{(c, x)}$ với mọi $(c, x)$, và có đúng một $h$ như vậy. Vậy đối nón là một đối giới hạn.
:::

::: solution exr:gira-chaus-pretopos
Các giới hạn hữu hạn được tạo như trong $\mathsf{Top}$ (@prop:aft-compact-complete). Một tổng hữu hạn là hợp rời, và nó là Hausdorff compact. Các mảnh của nó vừa mở vừa đóng, nên kéo lùi theo một ánh xạ cho hợp rời của các nghịch ảnh. Vậy các tổng là rời và ổn định.

Một toàn cấu $e \colon K \to L$ là toàn ánh. Giả sử $y \notin e(K)$. Khi đó $e(K)$ compact, nên đóng, và bổ đề Urysohn cho $h \colon L \to [0, 1]$ với $h = 0$ trên $e(K)$ và $h(y) = 1$. Khi đó $h e = 0 e$, nhưng $h \ne 0$. Một ánh xạ liên tục từ một không gian compact lên một không gian Hausdorff là một ánh xạ đóng, nên $e$ là một ánh xạ thương, và $L$ là thương của $K$ theo cặp hạt nhân của $e$. Vậy $e$ là hữu hiệu. Kéo lùi của một toàn ánh là toàn ánh, vì các tích thớ được tạo trên các điểm.

Một quan hệ tương đương nội tại $R \to K \times K$ là một đơn cấu của các không gian Hausdorff compact, nên nó là một phép đồng phôi lên một tập con đóng. Vậy $R$ là một quan hệ tương đương đóng trong $K \times K$. Theo sự kiện trong gợi ý, $K/R$ là Hausdorff compact, và $R$ là cặp hạt nhân của $K \to K/R$.
:::

::: solution exr:gira-limits-direct
Cho $q \colon Y \to Q$ là thương của $R$, khi đã biết $R$ là một quan hệ tương đương.

*$R$ là một quan hệ tương đương.* $R_0$ chứa đường chéo, nên $R$ cũng chứa đường chéo, và $R$ có tính phản xạ. $R_0$ đối xứng, và theo quy nạp mỗi $R_n$ đối xứng, nên $R$ đối xứng. Vì $R_n$ chứa đường chéo, nên $R_n \le R_{n+1}$. Kéo lùi toàn cấu $\coprod_n R_n \to R$ theo cả hai phép chiếu của $R \times_Y R$ cho một toàn cấu từ $\coprod_{n, m} R_n \times_Y R_m$ đến $R \times_Y R$, theo (G2) và (G4). Mỗi mảnh đi vào $R_k \times_Y R_k$ với $k = \max(n, m)$, và hợp thành của nó rơi vào $R_{k+1} \le R$. Theo phần 2 của @lem:gira-image, hợp thành $R \times_Y R \to Y \times Y$ phân tích qua $R$. Vậy $R$ có tính bắc cầu.

*Bộ đối cân bằng.* Ánh xạ $(f, g)$ phân tích qua $R_0 \le R$, và $q r_1 = q r_2$, nên $q f = q g$. Cho $h \colon Y \to Z$ với $h f = h g$. Cặp hạt nhân $K_h$ của $h$ là một quan hệ tương đương, và $(f, g)$, $(g, f)$ và đường chéo đều phân tích qua nó. Theo phần 3 của @lem:gira-image, $R_0 \le K_h$. Theo tính bắc cầu của $K_h$, mỗi $R_n \le K_h$, và do đó $R \le K_h$. Vậy $h$ đối cân bằng $R$, và $h$ phân tích qua $q$. Phép phân tích là duy nhất, vì $q$ là một toàn cấu.
:::

::: solution exr:gira-adjoint-sheaf
1. Ánh xạ $p \colon \coprod_{f \in S} \operatorname{dom} f \to c$ là một toàn cấu, nên theo (G4) nó là một bộ đối cân bằng của cặp hạt nhân của nó. Theo (G2), cặp hạt nhân là tổng của các tích thớ $P_{f,g} = \operatorname{dom} f \times_c \operatorname{dom} g$. Cho $(x_f)$ là một đối nón trên $S$. Hãy phủ mỗi $P_{f,g}$ bằng các vật sinh $b \colon B \to P_{f, g}$. Hai hợp thành $B \to \operatorname{dom} f$ và $B \to \operatorname{dom} g$ là các mũi tên $k, k'$ của $\mathcal{C}_{\mathcal{G}}$ với $f k = g k'$, và mũi tên này nằm trong $S$. Vậy $x_f k = x_{f k} = x_{g k'} = x_g k'$. Vì các vật sinh phủ $P_{f, g}$, nên họ $(x_f)$ đối cân bằng cặp hạt nhân, và nó phân tích theo đúng một cách qua $p$.
2. Theo phần 1, và vì $F$ bảo toàn các đối giới hạn, $F c$ là đối giới hạn của các vật $F(\operatorname{dom} f)$ trên $S$. Vậy $\mathcal{D}(F c, D)$ là giới hạn của các tập $\mathcal{D}(F \operatorname{dom} f, D)$. Một phần tử của giới hạn này là một họ tương thích cho $S$, và song ánh nói rằng họ này có đúng một phần tử dán.
3. Theo @thm:gira-giraud, bó của phần 2 là $\Phi(G D)$ với một vật $G D$ nào đó. Với một vật $X$, hãy viết $X$ thành đối giới hạn của các vật sinh trên nó (@exr:gira-colimit-generators). Khi đó $\mathcal{E}(X, G D)$ là giới hạn của các tập $\mathcal{E}(c, G D) \cong \mathcal{D}(F c, D)$, và giới hạn này là $\mathcal{D}(F X, D)$, vì $F$ bảo toàn đối giới hạn. Song ánh đến từ phép hợp thành với các ánh xạ từ các vật sinh, nên nó tự nhiên theo $X$. Cho $\varepsilon_D \colon F G D \to D$ là ánh xạ ứng với ánh xạ đồng nhất của $G D$. Theo tính tự nhiên, mỗi ánh xạ $F X \to D$ là $\varepsilon_D \circ F h$ với đúng một $h \colon X \to G D$. Vậy $(G D, \varepsilon_D)$ là một mũi tên phổ dụng từ $F$ đến $D$. Theo đối ngẫu của @thm:adj-universal-arrows, các vật $G D$ cho một hàm tử liên hợp phải của $F$.
:::

::: solution exr:gira-lean-disjoint
Lớp `CoproductDisjoint` đòi hỏi hai trường. Trường thứ nhất nói rằng tích thớ của hai phép nhúng khác nhau là vật đầu. Một phần tử $z$ của tích thớ cho hai phần tử có cùng ảnh qua các phép nhúng $i$ và $j$, nên $i = j$. Trường thứ hai nói rằng mỗi phép nhúng là một đơn cấu, và với các kiểu, điều này nghĩa là đơn ánh.

```lean
import Mathlib.CategoryTheory.Limits.Shapes.DisjointCoproduct
import Mathlib.CategoryTheory.Limits.Types.Coproducts

open CategoryTheory Limits

universe u

/-- Each coproduct of a family of types is disjoint: the injections are
injective, and two different injections have an empty pullback. -/
example {ι : Type u} (X : ι → Type u) : CoproductDisjoint X where
  nonempty_isInitial_of_ne {c} hc {i j} hij s _ := by
    rw [Types.initial_iff_empty]
    refine ⟨fun z => hij (Cofan.eq_of_inj_apply_eq_of_isColimit hc
      (s.fst z) (s.snd z) ?_)⟩
    simpa using ConcreteCategory.congr_hom s.condition z
  mono_inj {c} hc i :=
    (mono_iff_injective _).2 (Cofan.inj_injective_of_isColimit hc i)
```

Chúng tôi đã kiểm tra tệp này với Lean và Mathlib trên máy thử của chúng tôi.
:::
