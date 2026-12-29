---
title: "Đủ điểm"
source: content/F10-topos-theory/07-geometric-morphisms/07-gmor-enough-points.md
source_hash: "c5327f39"
translator: agent
reviewed_by: ""
---

Một bó trên một không gian được biết khi các thớ và các mầm của nó được biết. Một ánh xạ bó là một đẳng cấu khi nó là đẳng cấu trên mỗi thớ. Mục này hỏi những topos nào có tính chất đó, tìm một phép thử cho tính chất đó trên một site, và cho một topos không có điểm nào cả.

::: definition def:gmor-enough-points (Đủ điểm) {lean="none: chương này không có liên kết với Lean"}
Một lớp $\mathcal{P}$ các điểm của một topos $\mathcal{E}$ *tách các ánh xạ* nếu hai ánh xạ $f, g \colon X \to Y$ có $p^\ast f = p^\ast g$ với mọi $p \in \mathcal{P}$ thì bằng nhau. Topos $\mathcal{E}$ có **đủ điểm** nếu lớp tất cả các điểm của nó tách các ánh xạ.
:::

Một lớp tách cũng nhận biết các đẳng cấu. Cho $f$ là một ánh xạ sao cho mỗi $p^\ast f$ là một song ánh, và cho $k_1, k_2$ là cặp hạt nhân của $f$. Mỗi $p^\ast$ bảo toàn các tích thớ, nên $p^\ast k_1, p^\ast k_2$ là cặp hạt nhân của $p^\ast f$, và $p^\ast k_1 = p^\ast k_2$. Vậy $k_1 = k_2$, và $f$ là một đơn cấu. Do đó chỉ cần xét các đơn cấu. Cho $m \colon X \to Y$ là một đơn cấu sao cho mỗi $p^\ast m$ là một song ánh, và cho $u, v \colon Y \to Y \sqcup_X Y$ là hai ánh xạ vào đối tích thớ của $m$ với chính nó. Hàm tử $p^\ast$ bảo toàn các đối tích thớ, và đối tích thớ của một song ánh với chính nó có hai ánh xạ bằng nhau, nên $p^\ast u = p^\ast v$. Vậy $u = v$, và khi đó $m$ là một toàn cấu. Trong một topos các bó, một đơn cấu đồng thời là toàn cấu thì là một đẳng cấu (@cor:shfs-balanced).

## Một phép thử trên site

Cho $(\mathcal{C}, J)$ là một site nhỏ và $\mathcal{E} = \mathsf{Sh}(\mathcal{C}, J)$. Với một điểm $p$, cho $A_p = p^\ast \mathbf{a} \mathsf{y}$, hàm tử phẳng liên tục của $p$ (@thm:gmor-continuous). Hợp thành của $p$ với phép bao hàm vào các tiền bó có ảnh ngược $p^\ast \mathbf{a}$. Vậy theo @thm:gmor-diaconescu, $p^\ast \mathbf{a} P \cong P \otimes_{\mathcal{C}} A_p$ với mỗi tiền bó $P$. Với một sàng $S$ trên $c$, ánh xạ $S \otimes A_p \to \mathsf{y}(c) \otimes A_p = A_p(c)$ là đơn ánh, vì $p^\ast \mathbf{a}$ bảo toàn các đơn cấu. Theo @eq:gmor-tensor-relation, ảnh của nó là
$$ S_p = \bigcup_{f \colon d \to c, \ f \in S} A_p(f)\bigl(A_p(d)\bigr) \subseteq A_p(c) . $$ {#eq:gmor-sieve-stalk}
Vậy $p^\ast \mathbf{a}(S \to \mathsf{y}(c))$ là một song ánh khi và chỉ khi $S_p = A_p(c)$. Tính liên tục của $A_p$ nói rằng $S_p = A_p(c)$ khi $S$ là sàng phủ.

::: proposition prop:gmor-enough-points (Một phép thử cho tính đủ điểm) {lean="none: chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site nhỏ và $\mathcal{P}$ là một lớp các điểm của $\mathsf{Sh}(\mathcal{C}, J)$. Các điều sau là tương đương.

1. $\mathcal{P}$ tách các ánh xạ.
2. Với mỗi vật $c$ và mỗi sàng $S$ trên $c$, $S \in J(c)$ khi và chỉ khi $S_p = A_p(c)$ với mọi $p \in \mathcal{P}$.
:::

::: proof
*Từ 1 suy ra 2.* Một chiều của 2 là tính liên tục. Cho $S$ là một sàng có $S_p = A_p(c)$ với mọi $p \in \mathcal{P}$, và cho $m = \mathbf{a}(S \to \mathsf{y}(c))$. Nó là một đơn cấu, vì $\mathbf{a}$ bảo toàn các đơn cấu, và mỗi $p^\ast m$ là một song ánh. Theo nhận xét sau định nghĩa, $m$ là một đẳng cấu. Vậy $S \in J(c)$ (@prop:shfs-local-iso).

*Từ 2 suy ra 1.* Cho $f, g \colon X \to Y$ là các ánh xạ bó có $p^\ast f = p^\ast g$ với mọi $p \in \mathcal{P}$. Cho $x \in X(c)$, và cho $S$ là sàng các $h \colon d \to c$ có $f(x \cdot h) = g(x \cdot h)$. Là một tiền bó, $S$ là kéo lùi theo $\hat{x} \colon \mathsf{y}(c) \to X$ của bộ cân bằng $Q \to X$ của $f$ và $g$. Hàm tử $p^\ast \mathbf{a}$ bảo toàn các tích thớ và các bộ cân bằng, và $\mathbf{a} X \cong X$. Vậy $p^\ast \mathbf{a} Q$ là bộ cân bằng của $p^\ast f = p^\ast g$, tức là toàn bộ $p^\ast X$, và kéo lùi của nó $p^\ast \mathbf{a}(S \to \mathsf{y}(c))$ là một song ánh. Do đó $S_p = A_p(c)$ với mỗi $p$, và $S \in J(c)$ theo 2. Bây giờ $f(x) \cdot h = g(x) \cdot h$ với mọi $h \in S$, và $Y$ là một bó, nên $f(x) = g(x)$.
:::

::: corollary cor:gmor-set-of-points (Một tập các điểm là đủ) {lean="none: chương này không có liên kết với Lean"}
Nếu $\mathsf{Sh}(\mathcal{C}, J)$ có đủ điểm, thì có một tập các điểm tách các ánh xạ.
:::

::: proof
Các cặp $(c, S)$ với $S$ là một sàng trên $c$ và $S \notin J(c)$ tạo thành một tập, vì $\mathcal{C}$ là nhỏ. Theo mệnh đề cho lớp tất cả các điểm, mỗi cặp có một điểm $p$ với $S_p \neq A_p(c)$. Theo @thm:gmor-continuous, các điểm được cho bởi các hàm tử phẳng liên tục $\mathcal{C} \to \mathsf{Set}$. Với mỗi cặp, các hàm tử mà điểm của chúng có tính chất này tạo thành một lớp khác rỗng, và các phần tử có hạng nhỏ nhất của lớp đó tạo thành một tập. Dùng tiên đề chọn, chọn một phần tử của tập này cho mỗi cặp, và lấy điểm của nó. Tập các điểm này thỏa mãn điều kiện 2, nên nó tách các ánh xạ.
:::

Phép thử dễ chạy trên hai site.

1. *Một site không dưới chính tắc.* Trên $\mathbb{G}$, cho các sàng $\{s, t\}$ trên $E$ và các sàng cực đại là sàng phủ. Một bó $X$ có $X(E) \to X(V) \times X(V)$, $e \mapsto (e \cdot s, e \cdot t)$, là song ánh: mỗi cặp có thứ tự các đỉnh có đúng một cạnh. Vậy $X \mapsto X(V)$ là một tương đương giữa các bó và $\mathsf{Set}$, và $\mathsf{y}(E)$, với một cạnh và hai đỉnh, không phải là một bó. Trong hai điểm của các đồ thị, $\mathbb{G}(V, -)$ là liên tục: các ảnh của $\{1_V\}$ qua $s$ và $t$ lấp đầy $\mathbb{G}(V, E) = \{s, t\}$. Điểm $\mathbb{G}(E, -)$ không liên tục, vì $\mathbb{G}(E, V) = \varnothing$ cho $S_p = \varnothing$. Điều kiện 2 đúng cho lớp chỉ gồm một điểm $\operatorname{ev}_V$: sàng rỗng trên $V$ cho $S_p = \varnothing \neq \{1_V\}$, và sàng rỗng cùng các sàng $\{s\}$ và $\{t\}$ trên $E$ cho $S_p \neq \{s, t\}$.
2. *Sàng rỗng.* Nếu sàng rỗng phủ $c$, thì $A_p(c) = \varnothing$ với mỗi điểm. Với một không gian, $c = \varnothing$ có phủ rỗng, và mỗi thớ của $\mathsf{y}(\varnothing)$ là rỗng. Ngược lại, điều kiện 2 nói rằng $c$ có phủ rỗng khi $A_p(c) = \varnothing$ với mọi $p \in \mathcal{P}$.

Với một không gian $X$, các thớ tại các điểm của $X$ tách các ánh xạ. Cho $f_x = g_x$ với mọi $x$, và cho $s \in F(U)$. Mỗi $x \in U$ có một tập mở $W \ni x$ với $f(s)|_W = g(s)|_W$, vì các mầm trùng nhau. Các tập $W$ này phủ $U$, nên $f(s) = g(s)$. Vậy $\mathsf{Sh}(X)$ có đủ điểm. Với một topos tiền bó, các điểm $\operatorname{ev}_c$ tách các ánh xạ, vì các ánh xạ tiền bó bằng nhau khi chúng bằng nhau tại mỗi giai đoạn.

## Một topos không có điểm

::: proposition prop:gmor-no-points (Một topos không có điểm) {lean="none: chương này không có liên kết với Lean"}
Cho $B$ là một đại số Boole đầy đủ, với tôpô hợp. Nếu $\mathsf{Sh}(B)$ có một điểm, thì $B$ có một nguyên tử. Vậy $\mathsf{Sh}(B)$ không có điểm nào khi $B$ không có nguyên tử, và cũng không có điểm nào khi $B$ tầm thường.
:::

::: proof
Vì $\mathsf{Set} \simeq \mathsf{Sh}(\{0, 1\})$, một điểm cho một ánh xạ khung $\varphi \colon B \to \{0, 1\}$ (@prop:gmor-frames). Cho $F = \{ b : \varphi(b) = 1 \}$ và $a = \bigwedge F$. Với $b \in F$, $\varphi(b) \wedge \varphi(\neg b) = \varphi(0) = 0$, nên $\varphi(\neg b) = 0$. Trong một đại số Boole đầy đủ, $\neg a = \bigvee_{b \in F} \neg b$, và $\varphi$ bảo toàn các hợp, nên $\varphi(\neg a) = 0$. Từ $\varphi(a) \vee \varphi(\neg a) = \varphi(1) = 1$ ta được $\varphi(a) = 1$. Vậy $a \in F$ và $a \neq 0$.

Cho $0 \leq b \leq a$. Nếu $\varphi(b) = 1$, thì $b \in F$, nên $a \leq b$ và $b = a$. Nếu $\varphi(b) = 0$, thì $a = b \vee (a \wedge \neg b)$ cho $\varphi(a \wedge \neg b) = 1$. Vậy $a \leq a \wedge \neg b \leq \neg b$, và $b \leq a \wedge \neg a = 0$. Do đó $a$ là một nguyên tử. Nếu $B$ tầm thường, thì $0 = 1$, và $\varphi(0) = 0 \neq 1 = \varphi(1)$ là không thể.
:::

Cho $B$ là tập các tập mở chính quy của $\mathbb{R}$, khung của @ex:gtop-pointless. Nó là một đại số Boole đầy đủ (@prop:gtop-regular-elements). Các giao của nó là các giao tập hợp, nhưng các hợp của nó không phải là các hợp tập hợp: $(0, 1) \vee (1, 2) = \operatorname{int}\overline{(0, 1) \cup (1, 2)} = (0, 2)$. Nó không có nguyên tử, như @ex:gtop-pointless chỉ ra bằng cách chia đôi các khoảng. @fig:gmor-atomless vẽ cả hai sự kiện. Vậy $\mathsf{Sh}(B)$ không có điểm nào. Nó không tầm thường: các vật dưới cuối $\mathsf{y}(0)$ và $\mathsf{y}(1)$ khác nhau. Vậy các điểm của nó không phân biệt được phép bao hàm $\mathsf{y}(0) \to \mathsf{y}(1)$ với một đẳng cấu, và $\mathsf{Sh}(B)$ không có đủ điểm. Định lý Barr trong phần ghi chú giải thích vì sao các topos như vậy vẫn hành xử tốt [@barr1974].

::: figure fig:gmor-atomless {fig=f10-gmor-atomless width=0.9}
Các tập mở chính quy của đường thẳng. Trên: hợp của $(0, 1)$ và $(1, 2)$ trong đại số Boole là $(0, 2)$, vì bao đóng của hợp tập hợp chứa $1$. Dưới: các khoảng $(0, 1) \supset (0, 1/2) \supset (0, 1/4) \supset \cdots$ khác không và ngày càng nhỏ, nên không có tập mở chính quy nào là nguyên tử. Một điểm sẽ cho một phần tử nhỏ nhất của một bộ lọc, và không có phần tử như vậy. Chương trình tính phần trong của bao đóng cho các hợp của các khoảng có đầu mút hữu tỉ, và kiểm tra cả hai hàng.
:::

::: check chk:gmor-enough-points
Cho $P = \{0, 1\}$ với $0 \leq 1$, để $\mathsf{PSh}(P)$ là topos các ánh xạ giữa các tập. Các điểm của nó là $\operatorname{ev}_0$ và $\operatorname{ev}_1$. Dùng điều kiện 2 để chỉ ra rằng sàng $\{0\}$ trên $1$ không phủ trong tôpô tầm thường.
:::
