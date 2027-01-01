---
title: "Tích rút gọn và siêu tích"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/03-jns-ultraproducts.md
source_hash: "4a6b741c"
translator: agent
reviewed_by: ""
---

Bổ đề Jónsson thay các tích bằng các siêu tích. F2 xây dựng siêu tích của các cấu trúc (@def:lsk-ultraproduct). Mục này xây dựng lại chúng cho các đại số, qua các tương đẳng của tích, vì chứng minh của bổ đề diễn ra bên trong dàn tương đẳng.

Cố định một tập khác rỗng $I$ và các đại số $A_i$ với $i \in I$, và đặt $P = \prod_{i \in I} A_i$. Như trong F2, ta viết $a(i)$ cho tọa độ $i$ của $a \in P$. Với $a, b \in P$, đặt
$$ \lVert a = b \rVert = \{ i \in I : a(i) = b(i) \} , $$
tức là tập các tọa độ mà tại đó $a$ và $b$ bằng nhau. Với $J \subseteq I$, đặt
$$ \theta_J = \{ (a, b) \in P^2 : J \subseteq \lVert a = b \rVert \} . $$

::: lemma lem:jns-theta-j (Bằng nhau trên một tập tọa độ) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $J, K \subseteq I$.

1. $\theta_J$ là hạt nhân của đồng cấu $a \mapsto a|_J$ từ $P$ lên $\prod_{i \in J} A_i$, nên $\theta_J \in \operatorname{Con} P$.
2. $\theta_I = \Delta_P$ và $\theta_\varnothing = \nabla_P$.
3. Nếu $J \subseteq K$, thì $\theta_K \subseteq \theta_J$.
4. $\theta_{J \cup K} = \theta_J \cap \theta_K$.
:::

::: proof
(1) Các phép toán của cả hai tích tác động theo từng tọa độ, nên phép thu hẹp lên $J$ là một đồng cấu. Nó là toàn ánh. Thật vậy, mỗi phần tử của $\prod_{i \in J} A_i$ mở rộng được thành một phần tử của $P$: chọn một tọa độ trong $A_i$ với mỗi $i \notin J$. Hai phần tử có cùng thu hẹp khi và chỉ khi chúng bằng nhau trên $J$. Một hạt nhân là một tương đẳng (@def:alc-kernel). Với $J = \varnothing$, đích có một phần tử, là họ rỗng.

(2), (3) và (4) suy ra từ định nghĩa: $J \cup K \subseteq \lVert a = b \rVert$ đúng khi và chỉ khi cả $J$ và $K$ đều nằm trong $\lVert a = b \rVert$.
:::

Chứng minh của (1) chọn một phần tử của $A_i$ với mỗi $i \notin J$. Việc này cần tiên đề chọn, trừ khi ta đã biết một phần tử của $P$. Các chứng minh về sau chỉ dùng tính chất tương đẳng của $\theta_J$. Tính chất này đúng mà không cần tiên đề chọn, vì tương đẳng này là hạt nhân của ánh xạ thu hẹp vào $\prod_{i \in J} A_i$, dù ánh xạ đó có là toàn ánh hay không.

Nhắc lại từ F3 rằng một bộ lọc trên $I$ là một họ $\mathcal{F}$ các tập con của $I$ với $I \in \mathcal{F}$ và $\varnothing \notin \mathcal{F}$ (@def:club-filter). Nó đóng đối với việc lấy tập chứa một thành viên và đối với giao của hai thành viên. Nó là một siêu lọc khi nó chứa $J$ hoặc $I \setminus J$ với mỗi $J \subseteq I$ (@def:club-ultrafilter).

::: proposition prop:jns-filter-congruence (Tương đẳng của một bộ lọc) {lean="none: Mathlib has Filter.Germ at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $\mathcal{F}$ là một bộ lọc trên $I$. Quan hệ
$$ \theta_{\mathcal{F}} = \{ (a, b) \in P^2 : \lVert a = b \rVert \in \mathcal{F} \} $$
là một tương đẳng của $P$, và $\theta_{\mathcal{F}} = \bigcup_{J \in \mathcal{F}} \theta_J$.
:::

::: proof
Nếu $(a, b) \in \theta_J$ với $J \in \mathcal{F}$, thì $\lVert a = b \rVert \supseteq J$ nằm trong $\mathcal{F}$. Ngược lại, nếu $J = \lVert a = b \rVert \in \mathcal{F}$, thì $(a, b) \in \theta_J$. Điều này chứng minh đẳng thức.

$\theta_{\mathcal{F}}$ phản xạ, vì $\lVert a = a \rVert = I$, và nó đối xứng. Nó bắc cầu, vì $\lVert a = c \rVert \supseteq \lVert a = b \rVert \cap \lVert b = c \rVert$. Cho $f$ là một phép toán cơ bản có số ngôi $r$, và cho $(a_k, b_k) \in \theta_{\mathcal{F}}$ với $k = 1, \dots, r$. Khi đó
$$ \lVert f(a_1, \dots, a_r) = f(b_1, \dots, b_r) \rVert \supseteq \lVert a_1 = b_1 \rVert \cap \dots \cap \lVert a_r = b_r \rVert , $$
và vế phải nằm trong $\mathcal{F}$. Với $r = 0$, vế trái là $I$. Vậy $\theta_{\mathcal{F}}$ tương thích.
:::

::: definition def:jns-reduced-product (Tích rút gọn, siêu tích) {lean="none: Mathlib has Filter.Product at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $\mathcal{F}$ là một bộ lọc trên $I$. *Tích rút gọn* của các $A_i$ theo $\mathcal{F}$ là
$$ \prod_{i \in I} A_i / \mathcal{F} = P / \theta_{\mathcal{F}} , $$
và $[a]$ ký hiệu lớp của $a \in P$. Khi $\mathcal{U}$ là một siêu lọc trên $I$, tích rút gọn $\prod_{i \in I} A_i / \mathcal{U}$ là một *siêu tích*. Khi mọi $A_i$ bằng cùng một đại số $A$, nó là một *siêu lũy thừa* $A^I / \mathcal{U}$. Với một lớp $\mathcal{K}$ các đại số, $\mathsf{P}_{\mathrm{u}}(\mathcal{K})$ là lớp các đại số đẳng cấu với một siêu tích $\prod_{i \in I} A_i / \mathcal{U}$ của các thành viên $A_i$ của $\mathcal{K}$. Ở đây $I$ là một tập khác rỗng.
:::

Không có bộ lọc nào trên tập rỗng, vì nó sẽ chứa $\varnothing = I$. Đó là lý do $I$ khác rỗng. Một đại số là một cấu trúc có ngôn ngữ không có ký hiệu quan hệ nào. Với một cấu trúc như thế, quan hệ $\sim_U$ của @def:lsk-ultraproduct là $\theta_{\mathcal{U}}$, và các phép toán của nó là các phép toán của $P / \theta_{\mathcal{U}}$. Vậy hai định nghĩa cho cùng một siêu tích, và định lý Łoś (@thm:lsk-los) áp dụng được cho nó.

Như với các toán tử khác, ta viết $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$ thay cho $\mathsf{H}(\mathsf{S}(\mathsf{P}_{\mathrm{u}}(\mathcal{K})))$, nên $\mathsf{H}$ tác động sau cùng. Mỗi siêu tích là một đại số thương của một tích, nên $\mathsf{P}_{\mathrm{u}}(\mathcal{K}) \subseteq \mathsf{HP}(\mathcal{K})$ và $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K}) \subseteq \mathsf{V}(\mathcal{K})$. Một siêu lọc chính trả lại một thừa số (@exr:jns-principal-filter), nên $\mathcal{K} \subseteq \mathsf{P}_{\mathrm{u}}(\mathcal{K})$.

::: example ex:jns-chains (Một siêu tích của các xích hữu hạn)
Với $n \geq 1$, cho $C_n$ là xích $\{1, \dots, n\}$ xem như một dàn, và cho $\mathcal{U}$ là một siêu lọc không chính trên $\mathbb{N}_{\geq 1}$. Một siêu lọc như thế tồn tại theo bổ đề siêu lọc áp dụng cho bộ lọc các tập đối hữu hạn (@thm:club-ultrafilter-exists), và bổ đề này dùng tiên đề chọn. Theo @prop:club-finite-principal, nó chứa mỗi tập đối hữu hạn. Đặt $C = \prod_n C_n / \mathcal{U}$.

Câu $\forall x \forall y\, (x \wedge y \approx x \;\text{hoặc}\; x \wedge y \approx y)$ đúng trong mỗi $C_n$. Theo định lý Łoś, nó đúng trong $C$, nên $C$ là một xích. Với $k \geq 1$, câu nói rằng “có ít nhất $k$ phần tử” đúng trong $C_n$ với mọi $n \geq k$. Đây là một tập đối hữu hạn, nên câu đó đúng trong $C$. Vậy $C$ là một xích vô hạn, và $\mathsf{P}_{\mathrm{u}}$ tạo ra các đại số không nằm trong $\mathsf{I}(\{C_n : n \geq 1\})$.
:::

Các đại số hữu hạn thì khác. Mệnh đề tiếp theo đi theo Burris và Sankappanavar [@burrissankappanavar1981, Chapter IV, Lemma 6.5, pp. 146-147], và nó không cần cả định lý Łoś lẫn tiên đề chọn.

::: proposition prop:jns-finite-ultraproduct (Siêu tích của một số hữu hạn đại số hữu hạn) {lean="none: Mathlib has the instance FirstOrder.Language.Ultraproduct.structure on Filter.Product at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $\mathcal{K} = \{B_1, \dots, B_r\}$ là một tập hữu hạn các đại số hữu hạn. Khi đó mỗi thành viên của $\mathsf{P}_{\mathrm{u}}(\mathcal{K})$ đẳng cấu với ít nhất một $B_k$.
:::

::: proof
Cho $C = \prod_{i \in I} A_i / \mathcal{U}$ với mọi $A_i \in \mathcal{K}$. Các tập $J_k = \{ i \in I : A_i = B_k \}$ phủ $I$. Theo @prop:club-ultrafilter-char (3) và quy nạp theo $r$, có ít nhất một $J_k$ nằm trong $\mathcal{U}$. Cố định nó, và viết $B = B_k$ và $J = J_k$. Khi đó $I \setminus J \notin \mathcal{U}$, vì $J \cap (I \setminus J) = \varnothing$.

Cố định một phần tử $e_l \in B_l$ với mỗi $l \leq r$; đây là hữu hạn lần chọn. Với $b \in B$, cho $\hat{b} \in P$ có $\hat{b}(i) = b$ với $i \in J$, và $\hat{b}(i) = e_l$ khi $i \notin J$ và $A_i = B_l$. Định nghĩa $d \colon B \to C$ bởi $d(b) = [\hat{b}]$.

$d$ là một đồng cấu. Cho $f$ là một phép toán cơ bản có số ngôi $n$ và $b_1, \dots, b_n \in B$. Các phần tử $f(\hat{b}_1, \dots, \hat{b}_n)$ và $\widehat{f(b_1, \dots, b_n)}$ của $P$ bằng nhau trên $J \in \mathcal{U}$. Vậy chúng có cùng lớp, và $f(d(b_1), \dots, d(b_n)) = d(f(b_1, \dots, b_n))$.

$d$ là đơn ánh. Nếu $b \ne b'$, thì $\lVert \hat{b} = \hat{b}' \rVert \subseteq I \setminus J$, nên tập này không nằm trong $\mathcal{U}$.

$d$ là toàn ánh. Cho $a \in P$. Với $b \in B$, đặt $S_b = \{ i \in J : a(i) = b \}$. Các tập này chỉ có hữu hạn, và chúng phủ $J \in \mathcal{U}$, nên có ít nhất một $S_b$ nằm trong $\mathcal{U}$, như trên. Khi đó $\lVert a = \hat{b} \rVert \supseteq S_b$, nên $[a] = d(b)$.
:::

Định lý Łoś cho một chứng minh thứ hai của tính toàn ánh. Một câu bậc nhất $\sigma$ nói rằng có đúng $|B|$ phần tử, và nó đúng trong $A_i$ với mọi $i \in J$. Vậy $|C| = |B|$, và đơn ánh $d$ là toàn ánh.

Công cụ cuối cùng của mục này tìm một siêu lọc bên trong một họ các tập cho trước. Chứng minh của nó dùng bổ đề Zorn.

::: lemma lem:jns-ultrafilter-inside (Một siêu lọc bên trong một họ) {lean="none: Mathlib has the structure Ultrafilter at commit fc4f59e577f, but not this lemma; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $I$ là một tập khác rỗng, và cho $W$ là một họ các tập con của $I$ có các tính chất sau:

(i) $I \in W$;

(ii) nếu $J \in W$ và $J \subseteq K \subseteq I$, thì $K \in W$;

(iii) nếu $J \cup K \in W$, thì $J \in W$ hoặc $K \in W$.

Khi đó có một siêu lọc $\mathcal{U}$ trên $I$ với $\mathcal{U} \subseteq W$.
:::

::: proof
Nếu $\varnothing \in W$, thì $W$ là tập mọi tập con của $I$, theo (ii). Khi đó siêu lọc chính tại một điểm bất kỳ của $I$ nằm trong $W$.

Cho $\varnothing \notin W$. Cho $\Phi$ là tập các bộ lọc $\mathcal{F}$ trên $I$ với $\mathcal{F} \subseteq W$, sắp thứ tự theo quan hệ bao hàm. Ta áp dụng bổ đề Zorn (@thm:cho-zorn), và bổ đề này dùng tiên đề chọn. Họ $\{I\}$ là một bộ lọc, vì $I \ne \varnothing$, và nó nằm trong $W$ theo (i). Nó là một cận trên của xích rỗng. Cho $\mathcal{C}$ là một xích khác rỗng trong $\Phi$. Hợp của nó chứa $I$, không chứa $\varnothing$, và đóng đối với việc lấy tập chứa một thành viên. Hai thành viên của hợp nằm trong cùng một bộ lọc của $\mathcal{C}$, nên giao của chúng nằm trong hợp. Vậy hợp là một bộ lọc bên trong $W$, tức là một cận trên của $\mathcal{C}$. Bổ đề Zorn cho một phần tử tối đại $\mathcal{F}$ của $\Phi$.

Ta chứng minh rằng $\mathcal{F}$ là một siêu lọc. Cho $J \subseteq I$. Trước hết giả sử rằng $J \cap F \in W$ với mọi $F \in \mathcal{F}$. Cho $\mathcal{G}$ là họ các tập $K \subseteq I$ sao cho $K \supseteq J \cap F$ với ít nhất một $F \in \mathcal{F}$. Khi đó $\mathcal{G} \subseteq W$ theo (ii), nên $\varnothing \notin \mathcal{G}$. Ngoài ra $I \in \mathcal{G}$, $\mathcal{G}$ đóng đối với việc lấy tập chứa một thành viên, và $(J \cap F) \cap (J \cap F') = J \cap (F \cap F')$ cho thấy nó đóng đối với phép giao. Vậy $\mathcal{G} \in \Phi$. Nó chứa $\mathcal{F}$, nên $\mathcal{G} = \mathcal{F}$ do tính tối đại. Do đó $J \in \mathcal{F}$, vì $J \supseteq J \cap I$. Tương tự, nếu $(I \setminus J) \cap F \in W$ với mọi $F \in \mathcal{F}$, thì $I \setminus J \in \mathcal{F}$.

Giả sử không trường hợp nào đúng. Khi đó có $F_1, F_2 \in \mathcal{F}$ với $J \cap F_1 \notin W$ và $(I \setminus J) \cap F_2 \notin W$. Đặt $F = F_1 \cap F_2 \in \mathcal{F} \subseteq W$. Khi đó $F = (J \cap F) \cup ((I \setminus J) \cap F)$, nên (iii) đặt $J \cap F$ hoặc $(I \setminus J) \cap F$ vào $W$. Theo (ii), $J \cap F_1$ hoặc $(I \setminus J) \cap F_2$ nằm trong $W$, mâu thuẫn.
:::

@fig:jns-ultrafilter minh họa một trường hợp nhỏ. Burris và Sankappanavar phát biểu bổ đề dưới dạng này và chứng minh nó bằng một iđêan tối đại [@burrissankappanavar1981, Chapter IV, Lemma 6.6, p. 147].

::: figure fig:jns-ultrafilter {fig=a14-jns-ultrafilter width=0.6}
Các tập con của $I = \{1, 2, 3\}$. Các tập được tô bóng là các tập có giao khác rỗng với $\{1, 2\}$, và chúng lập thành họ $W$. Họ này thỏa mãn (i), (ii) và (iii) của @lem:jns-ultrafilter-inside, nhưng nó không là một bộ lọc, vì $\{1\} \cap \{2\} = \varnothing$. Siêu lọc gồm các tập chứa $1$, vẽ bằng nét đậm, nằm bên trong $W$.
:::

::: check chk:jns-ultraproducts

1. Cho $I = \{1, 2\}$ và $\mathcal{F} = \{I\}$. Hãy mô tả $\theta_{\mathcal{F}}$ và $\prod_{i \in I} A_i / \mathcal{F}$.
2. Trong @fig:jns-ultrafilter, hãy tìm một siêu lọc thứ hai bên trong $W$. Siêu lọc gồm các tập chứa $3$ có nằm bên trong $W$ không?
:::
