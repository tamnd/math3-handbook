---
title: Lời giải
source: content/F6-category-theory/12-sheaves/solutions.md
source_hash: "4ea0e2b4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shv-opening
1. Có. Hàm được dán $f$ liên tục, và $f(x) = f_i(x) > 0$ với một $i$ sao cho $x \in U_i$. Tính dương là một điều kiện địa phương.
2. Một hàm hằng địa phương là hằng trên mỗi khoảng trong $3$ khoảng, nên có $2^3 = 8$ hàm như vậy, và $2$ trong số đó là hàm hằng.
3. Nếu $|f_i| \le M_i$ trên $U_i$ với $i = 1, \dots, n$, thì hàm được dán thỏa $|f| \le \max(M_1, \dots, M_n)$.
:::

::: answer chk:shv-presheaves
1. Có một cấu xạ cho mỗi cặp $U \subseteq V$ các tập con. Mỗi điểm không nằm trong tập nào, chỉ nằm trong $V$, hoặc nằm trong cả hai, nên có $3^3 = 27$ cấu xạ.
2. Có, vì các ánh xạ đồng nhất hợp thành cho ra ánh xạ đồng nhất. Nó không là một bó, vì $F(\varnothing)$ có $2$ phần tử.
3. Các tập mở $W$ với $W \cap \{a, b\} = \{a\}$. Vì $X \cap \{a, b\} = \{a, b\}$, chỉ có $W = \{a\}$.
:::

::: answer chk:shv-sheaves
1. Không. Đó là tiền bó hằng $P_{\mathbb{R}}$, và $(0, 1) \cup (2, 3)$ là một tập mở khác rỗng không liên thông, nên @prop:shv-constant-connected áp dụng được.
2. Có. Tập $F(\varnothing)$ là một điểm, nên nó là một bó theo @prop:shv-sierpinski.
3. Theo @ex:shv-span, $F(\{a, b\}) \cong F(\{a\}) \times F(\{b\})$, với $2 \cdot 3 = 6$ phần tử.
:::

::: answer chk:shv-stalks
1. Chúng như nhau. Một hàm liên tục bị chặn trên $[-1/2, 1/2]$, nên mầm của nó tại $0$ là mầm của một hàm bị chặn trên $(-1/2, 1/2)$. Vậy ánh xạ $B_0 \to C_0$ là một song ánh.
2. Ta có $U_0 = S$ và $U_1 = \{1\}$, nên $F_0 = F(S)$ và $F_1 = F(\{1\})$.
3. Tại $0$, không: $\max(0, x) > 0$ với $x > 0$, nên hai hàm khác nhau trên mỗi khoảng quanh $0$. Tại $-1$, có: cả hai đều bằng $0$ trên $(-2, 0)$.
:::

::: answer chk:shv-etale
1. Tập này có $3$ thành phần liên thông, nên có $2^3 = 8$ lát cắt.
2. Ánh xạ $t \mapsto t^2$ trên $\mathbb{R}$ không là đơn ánh trên bất kỳ tập mở nào quanh $0$, nên nó không là một phép đồng phôi địa phương. Trên $\mathbb{R} \setminus \{0\}$, nó ánh xạ mỗi nửa đường thẳng trong hai nửa đường thẳng một cách đồng phôi lên tập mở $(0, \infty)$, nên nó là một phép đồng phôi địa phương.
3. Ánh xạ $\pi$ gửi tập mở cơ sở của $s \in F(U)$ lên $U$, và mỗi tập mở của $\operatorname{Et}(F)$ là một hợp của các tập mở cơ sở.
:::

::: answer chk:shv-sheafification
1. Bó $C$. Một hàm liên tục bị chặn trên một tập mở quanh mỗi điểm, nên phép nhúng $B \to C$ là một song ánh trên các thớ. Vậy cấu xạ $B^{\#} \to C$ mà nó cảm sinh là một song ánh trên các thớ, và là một đẳng cấu theo @thm:shv-stalks-iso.
2. Tập $(a_\ast A)(\{b\})$ là một điểm, vì $a \notin \{b\}$. Thớ tại $c$ là $(a_\ast A)(U_c) = (a_\ast A)(X) = A$.
3. Có. Đối hạt nhân có các thớ $G_x / \varphi_x(F_x) = 0$ theo @thm:shv-abelian, nên nó bằng $0$ theo @thm:shv-stalks-iso, và một cấu xạ có đối hạt nhân $0$ là một toàn cấu.
:::

::: answer chk:shv-images
1. Ta có $f_\ast F = F(p) \times F(q)$, một tập có $6$ phần tử, và $f^{-1}$ của nó là bó hằng với giá trị này. Các thớ của nó tại $p$ và $q$ có $6$ phần tử, và tập các lát cắt toàn cục của nó có $36$ phần tử.
2. Ta có $j_\ast \underline{\mathbb{Z}}((-1, 2)) = \underline{\mathbb{Z}}((-1, 2) \cap (0, 1)) = \underline{\mathbb{Z}}((0, 1)) = \mathbb{Z}$.
3. Theo @eq:shv-inverse-stalk, thớ là $G_y$ tại mỗi $x$.
:::

## Bài tập

::: solution exr:shv-continuous-presheaf
Tổng, tích và hằng của các hàm liên tục là liên tục, và phép thu hẹp bảo toàn chúng, nên phép thu hẹp là một đồng cấu vành. Các hàm $0$ và $\max(0, x - 1)$ trùng nhau trên $(0, 1)$, nên phép thu hẹp không là đơn ánh. Hàm $1/x$ trên $(0, 1)$ không bị chặn, trong khi một hàm liên tục trên $\mathbb{R}$ bị chặn trên $[0, 1]$, nên phép thu hẹp không là toàn ánh.
:::

::: solution exr:shv-two-components
Các khoảng không giao nhau, và $P(\varnothing)$ là một điểm, nên cả $4$ cặp đều tương thích. Tập $P(X) = \{0, 1\}$ có $2$ phần tử, và thu hẹp của chúng là các cặp hằng. Theo @prop:shv-constant, $P^{\#}(X)$ là tập các hàm hằng địa phương, có $2^2 = 4$ phần tử.
:::

::: solution exr:shv-constant-stalks
Một hàm hằng địa phương $f$ là hằng trên một tập mở $V$ quanh $x$, nên mầm của nó tại $x$ là mầm của hàm hằng $f(x)$. Vậy $[f]_x \mapsto f(x)$ là một ánh xạ xác định tốt $\underline{A}_x \to A$. Nó là toàn ánh, vì các hàm hằng là hằng địa phương. Nếu $f(x) = g(x)$ thì $f$ và $g$ trùng nhau trên một tập mở quanh $x$ mà trên đó cả hai đều hằng, nên ánh xạ là đơn ánh.
:::

::: solution exr:shv-section-restriction
Một lát cắt $s$ trên $U$ thỏa $s(x) = x$ với mỗi $x \in U$, nên nó chỉ tồn tại khi $U \subseteq E$, và khi đó nó là phép nhúng, liên tục đối với tôpô con. Với $V \subseteq U$, ánh xạ thu hẹp gửi điểm tới điểm khi $U \subseteq E$, và là ánh xạ rỗng khi $U \not\subseteq E$. Thớ tại $x$ khác rỗng khi và chỉ khi tồn tại một tập mở $U$ với $x \in U \subseteq E$, tức là khi $x$ là một điểm trong, và khi đó nó là một điểm.
:::

::: solution exr:shv-indiscrete
Một phủ của $X$ có hợp là $X$, nên nó chứa $X$, và không đặt ra điều kiện nào. Vậy điều kiện duy nhất đến từ phủ rỗng của $\varnothing$: $F(\varnothing)$ là một điểm. Khi đó một cấu xạ giữa các bó là một ánh xạ $F(X) \to G(X)$, vì thành phần tại $\varnothing$ là duy nhất. Mỗi tập $A$ là $F(X)$ của bó có $F(X) = A$ và $F(\varnothing)$ là một điểm, nên $F \mapsto F(X)$ là một tương đương. Tập mở duy nhất quanh $x$ là $X$, nên $F_x = F(X)$.
:::

::: solution exr:shv-sierpinski-morphisms
Mỗi phủ của $S$ chứa $S$, vì chỉ có $S$ chứa $0$, và mỗi phủ của $\{1\}$ chứa $\{1\}$. Một phủ chứa chính $U$ không đặt ra điều kiện nào, vì một họ tương thích là thu hẹp của thành phần của nó trên $U$. Vậy $F$ là một bó khi và chỉ khi $F(\varnothing)$ là một điểm, và khi đó $F$ là ánh xạ $F(S) \to F(\{1\})$. Một cấu xạ có các thành phần $\varphi_S$ và $\varphi_{\{1\}}$, thành phần tại $\varnothing$ là duy nhất, và tính tự nhiên đối với $\{1\} \subseteq S$ nói rằng hình vuông giao hoán. Với $|F(S)|, |F(\{1\})| \in \{1, 2\}$, số ánh xạ là $1^1 + 1^2 + 2^1 + 2^2 = 8$.
:::

::: solution exr:shv-locally-bounded
Cho $L(U)$ là tập các hàm bị chặn địa phương trên $U$. Thu hẹp của một hàm bị chặn địa phương vẫn bị chặn địa phương. Tính địa phương đúng cho các hàm. Một hàm được dán bị chặn trên một tập mở quanh $x$ nằm trong một $U_i$ nào đó, nên điều kiện dán đúng. Phép nhúng $B' \to L$ là đơn ánh trên các thớ, và là toàn ánh, vì một hàm bị chặn địa phương bị chặn trên một tập mở quanh $x$. Vậy cấu xạ $B'^{\#} \to L$ là một song ánh trên các thớ, và là một đẳng cấu theo @thm:shv-stalks-iso. Hàm $1/x$ trên $(0, 1)$ bị chặn địa phương nhưng không bị chặn.
:::

::: solution exr:shv-skyscraper-image
Ta có $(i_\ast A)(U) = A(i^{-1}(U))$, bằng $A$ khi $x \in U$ và bằng tập một điểm $A(\varnothing)$ khi $x \notin U$. Đó chính là các tập và các ánh xạ của $x_\ast A$. Theo @thm:shv-image-adjunction và @eq:shv-inverse-stalk, các cấu xạ $O \to a_\ast A$ tương ứng với các ánh xạ $O_a \to A$. Ở đây $O_a = O(\{a\}) = \{\varnothing, \{a\}\}$, nên có $2^2 = 4$ cấu xạ.
:::

::: solution exr:shv-germ-units
Nếu $f(x) \ne 0$ thì $f \ne 0$ trên một tập mở $V$ quanh $x$, và $1/f \in C(V)$ cho mầm nghịch đảo. Nếu $[f]_x [g]_x = 1$ thì $f(x) g(x) = 1$, nên $f(x) \ne 0$. Các mầm với $f(x) = 0$ tạo thành hạt nhân của phép lấy giá trị $C_x \to \mathbb{R}$, một iđêan có thương là trường $\mathbb{R}$, nên là một iđêan tối đại. Mỗi iđêan thực sự chỉ gồm các phần tử không khả nghịch, nên nó nằm trong hạt nhân này, và do đó hạt nhân này là iđêan tối đại duy nhất.
:::

::: solution exr:shv-equalizer-ab
Với các đồng cấu, $(p - q)(t) = 0$ khi và chỉ khi $p(t) = q(t)$, nên hạt nhân của $p - q$ là tập các họ tương thích. Tính khớp tại $F(U)$ nói rằng $e$ là đơn ánh, và tính khớp tại $\prod F(U_i)$ nói rằng ảnh của nó là hạt nhân này. Gộp lại, chúng nói rằng $e$ là một song ánh lên tập các họ tương thích, chính là điều kiện của @thm:shv-equalizer.
:::

::: solution exr:shv-separated
Giả sử tính địa phương đúng, và $\eta_U(s) = \eta_U(t)$. Khi đó $s$ và $t$ có cùng mầm tại mỗi $x \in U$, nên chúng trùng nhau trên các tập mở $W_x$ quanh các điểm, và các tập này phủ $U$. Tính địa phương cho $s = t$. Ngược lại, giả sử mỗi $\eta_U$ là đơn ánh, và $s|_{U_i} = t|_{U_i}$ với một phủ. Khi đó $s$ và $t$ có cùng các mầm, nên $\eta_U(s) = \eta_U(t)$ và $s = t$.
:::

::: solution exr:shv-double-cover
Trên một cung mở $A = \{ e^{i \theta} : \alpha < \theta < \beta \}$ với $\beta - \alpha \le 2 \pi$, các ánh xạ $e^{i \theta} \mapsto \pm e^{i \theta / 2}$ là hai lát cắt, và $p$ ánh xạ mỗi cung trong hai cung của $p^{-1}(A)$ một cách đồng phôi lên $A$. Vậy $p$ là một phép đồng phôi địa phương. Với hai căn bậc hai liên tục $s$ và $s'$ trên $A$, thương $s / s'$ liên tục với các giá trị $\pm 1$ trên một tập liên thông, nên nó là hằng, và có đúng $2$ lát cắt. Một lát cắt $s$ trên $S^1$ sẽ cho $s(e^{i \theta}) = \varepsilon e^{i \theta / 2}$ với một dấu hằng $\varepsilon$ khi $0 \le \theta < 2 \pi$. Khi $\theta \to 2 \pi$, biểu thức này dần tới $-\varepsilon \ne s(1)$, mâu thuẫn. Trên một cung $A$ với căn $r$, $s \mapsto s / r$ là một đẳng cấu tới các hàm hằng địa phương nhận giá trị trong $\{\pm 1\}$, nên bó này là hằng địa phương. Một bó hằng có $2$ lát cắt trên các cung sẽ có $2$ lát cắt trên tập liên thông $S^1$, chứ không phải $0$.
:::

::: solution exr:shv-polynomial
Thu hẹp hai lần bằng thu hẹp một lần, nên $\mathrm{Pol}$ là một tiền bó, và tính địa phương đúng vì các lát cắt là các hàm. Các hàm đa thức địa phương tạo thành một bó $L$, vì điều kiện là địa phương. Phép nhúng $\mathrm{Pol} \to L$ là một song ánh trên các thớ, nên ánh xạ cảm sinh $\mathrm{Pol}^{\#} \to L$ là một song ánh trên các thớ, và $\mathrm{Pol}^{\#} \cong L$ theo @thm:shv-stalks-iso. Trên một khoảng, tập các điểm mà gần đó $f$ bằng một đa thức cố định $q$ là mở, và phần bù của nó cũng mở, vì hai đa thức trùng nhau trên một tập mở thì bằng nhau. Vậy $f = q$ trên cả khoảng. Trên $(0, 1) \cup (2, 3)$, hàm bằng $0$ trên $(0, 1)$ và bằng $x$ trên $(2, 3)$ nằm trong $L$, còn một đa thức triệt tiêu trên $(0, 1)$ thì bằng $0$.
:::

::: solution exr:shv-images-compose
Ta có $(g \circ f)_\ast F(W) = F(f^{-1}(g^{-1}(W))) = (g_\ast f_\ast F)(W)$, với cùng các ánh xạ thu hẹp. Theo @thm:shv-image-adjunction, $f^{-1} \circ g^{-1}$ là liên hợp trái của $g_\ast \circ f_\ast = (g \circ f)_\ast$, và $(g \circ f)^{-1}$ cũng vậy. Hai liên hợp trái của cùng một hàm tử thì đẳng cấu với nhau. Với $W \subseteq U$ mở, $j^{-1} G(W) = G(W)$ theo @ex:shv-images, nên $j^{-1} j_\ast F(W) = j_\ast F(W) = F(W \cap U) = F(W)$, với cùng các ánh xạ thu hẹp. Vậy $j^{-1} j_\ast F \cong F$.
:::

::: solution exr:shv-leray
Phần bù của $K$ là một hợp rời của các khoảng mở. Ta mở rộng $f$ một cách tuyến tính trên mỗi khoảng trống bị chặn $(a, b)$ với $a, b \in K$, và bằng một hằng số trên một khoảng trống không bị chặn. Tại một điểm $x \in K$, phần mở rộng liên tục từ mỗi phía. Trên một khoảng trống kết thúc tại $x$, hàm tuyến tính dần tới $f(x)$, và trong trường hợp còn lại, các giá trị mới ở gần nằm giữa các giá trị của $f$ tại các điểm của $K$ gần $x$. Thu hẹp phần mở rộng này về mỗi tập mở $U \supseteq K$ cho thấy ánh xạ từ đối giới hạn là toàn ánh. Với $K = \{0\}$, đối giới hạn là thớ $C_0$, và các mầm của $0$ và của $x$ đều được gửi tới $0 \in C(\{0\}) = \mathbb{R}$, nhưng chúng khác nhau.
:::

::: solution exr:shv-godement
Trên một đĩa $D$ có tâm $z_0$, ta nâng $t \mapsto g(z_0 + t (z - z_0))$ dọc theo $\exp$ bắt đầu từ một lôgarit cố định của $g(z_0)$. Các phép nâng là duy nhất, và một lập luận compact cho thấy các điểm cuối phụ thuộc liên tục vào $z$, nên $g$ có một lôgarit liên tục trên $D$ và $Q(D) = 0$. Với $g$ trên $X$, một phép nâng $L$ trên $[0, 2 \pi]$ tồn tại theo cùng lập luận, và $\exp(L(2 \pi)) = \exp(L(0))$, nên số $(L(2 \pi) - L(0)) / (2 \pi i)$ là một số nguyên. Số này cộng lại khi lấy tích, và bằng $0$ với $g = \exp \circ f$, với $L(t) = f(e^{it})$, nên nó xác định trên $Q(X)$. Nó bằng $n$ với $g(z) = z^n$, nên nó là toàn ánh. Nếu nó bằng $0$, việc nâng dọc theo các tia từ đường tròn cho một lôgarit liên tục của $g$ trên $X$, nên ánh xạ là đơn ánh.
:::

::: solution exr:shv-compute
Chương trình in ra $904$ và $26$. Theo @ex:shv-span, một bó có $F(\{a, b\}) \cong F(\{a\}) \times F(\{b\})$, nên với các tập có nhiều nhất $2$ phần tử, một trong hai tập $F(\{a\})$ và $F(\{b\})$ là một điểm. Nếu cả hai đều là điểm thì $F(X)$ có $1$ hoặc $2$ phần tử: $2$ bó. Nếu $|F(\{b\})| = 2$ thì ánh xạ $F(\{a, b\}) \to F(\{b\})$ là một trong $2$ song ánh, và $F(X) \to F(\{a, b\})$ là một trong $2 + 4$ ánh xạ: $12$ bó. Trường hợp $|F(\{a\})| = 2$ cho thêm $12$ bó, nên $2 + 12 + 12 = 26$. Trên không gian Sierpiński, $\sum o^s e^o = 36$ trên các kích thước $e, o, s \in \{1, 2\}$ của $F(\varnothing)$, $F(\{1\})$ và $F(S)$, và $8$ bó là các số hạng với $e = 1$.
:::

::: solution exr:shv-lean
Định lý `TopCat.Sheaf.eq_of_locally_eq` có đúng phát biểu này, nên chứng minh chỉ có một dòng.

```lean
example {X : TopCat.{0}} (F : TopCat.Sheaf (Type 0) X) {ι : Type} (U : ι → Opens X)
    (s t : F.1.obj (op (iSup U)))
    (h : ∀ i, F.1.map (Opens.leSupr U i).op s = F.1.map (Opens.leSupr U i).op t) :
    s = t :=
  F.eq_of_locally_eq U s t h
```
:::
