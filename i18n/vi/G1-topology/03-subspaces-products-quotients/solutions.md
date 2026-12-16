---
title: Lời giải
source: content/G1-topology/03-subspaces-products-quotients/solutions.md
source_hash: "d15072e9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spq-subspaces
1. Mỗi điểm $1/n$ là mở trong $A$, vì nó là vết của một khoảng nhỏ quanh nó. Một tập mở của $A$ chứa $0$ thì chứa mọi $1/n$ kể từ một $n$ nào đó. Vậy các tập mở của $A$ là các tập không chứa $0$, và các tập chứa $0$ và chứa mọi điểm $1/n$ trừ hữu hạn điểm.
2. Các vết của $\varnothing$ và $X$ là $\varnothing$ và $A$, nên $A$ có tôpô thô.
3. Nó không mở: mỗi khoảng mở quanh $1$ chứa những số hữu tỉ trong $(1, 2)$. Nó đóng, vì nó là vết $A \cap [0, 1]$ của một tập đóng.
:::

::: answer chk:spq-products
1. Các tập mở cơ sở là các tích $U \times V$ với $U, V \in \{ \varnothing, \{ 1 \}, S \}$. Ngoài $\varnothing$ và $S \times S$, chúng là $\{ (1, 1) \}$, $\{ 1 \} \times S$ và $S \times \{ 1 \}$.
2. Tôpô tích của $\mathbb{R} \times \mathbb{R}$ là tôpô mêtric của mặt phẳng, và $|(x + y) - (x' + y')| \le |x - x'| + |y - y'|$.
3. Nó mở trong tôpô hộp, vì nó là một hộp. Nó không mở trong tôpô tích: mỗi tập mở cơ sở quanh $0$ để tự do một tọa độ nào đó, nên nó chứa một điểm có tọa độ đó bằng $2$.
:::

::: answer chk:spq-quotients
1. Nghịch ảnh của $\{ 0 \}$ và $\{ 1 \}$ là $(-\infty, 0)$ và $[0, \infty)$. Chỉ tập thứ nhất là mở, nên các tập mở là $\varnothing$, $\{ 0 \}$ và $\{ 0, 1 \}$: một không gian Sierpiński.
2. Phép chiếu là một toàn ánh liên tục, vì $Y$ khác rỗng, và nó là ánh xạ mở theo @prop:spq-projection-open. Áp dụng @prop:spq-closed-surjection.
3. Một đoạn thẳng. Ánh xạ $t \mapsto \max(0, t - \tfrac12)$ từ $[0, 1]$ lên $[0, \tfrac12]$ là liên tục và đóng, vì $[0, 1]$ compact, và nó dán đúng các điểm của $[0, \tfrac12]$.
:::

::: answer chk:spq-gluing
1. Với các điểm gốc $0$ và $0$ thì có. Gửi $t$ trong bản sao thứ nhất vào $-t$ và $t$ trong bản sao thứ hai vào $t$: đây là một toàn ánh liên tục đóng lên $[-1, 1]$ dán đúng hai số không. Với các điểm gốc $1$ và $0$, tổng nêm là $[0, 2]$, cũng là một đoạn thẳng.
2. Hai đoạn thẳng nối với nhau tại đỉnh nón: một bản sao của $[-1, 1]$, với đỉnh nón ở giữa.
3. Ánh xạ thương $q$ là ánh xạ mở, theo chứng minh của @prop:spq-two-origins, và $X \setminus \{ (0, 1) \}$ mở và là một hợp của các lớp. Vậy ảnh của nó, phần bù của $\{ 0_1 \}$, là mở.
:::

::: answer chk:spq-groups
1. Nghịch ảnh của $\mathbb{Z} \setminus \{ 0 \}$ qua phép cộng là phần bù của tập $\{ (m, -m) \}$. Mỗi tập mở cơ sở khác rỗng $(\mathbb{Z} \setminus F) \times (\mathbb{Z} \setminus F')$, với $F$ và $F'$ hữu hạn, chứa những điểm $(m, -m)$. Vậy nghịch ảnh không chứa tập mở khác rỗng nào và không mở.
2. Ánh xạ $x \mapsto |x|$ từ $\mathbb{R}$ lên $[0, \infty)$ là liên tục và hằng trên các quỹ đạo $\{ x, -x \}$, và nó không dán gì khác. Nó gửi các khoảng mở thành các khoảng mở trong $[0, \infty)$, nên nó là ánh xạ mở và là một ánh xạ thương. Áp dụng @thm:spq-quotient-universal.
3. $U A$ là hợp của các tập $U a$, và $x \mapsto x a$ là một phép đồng phôi (@exr:spq-translations).
:::

## Bài tập

::: solution exr:spq-subspace-examples
1. $\{ n \} = \mathbb{Z} \cap (n - \tfrac12, n + \tfrac12)$ mở trong $\mathbb{Z}$, nên mỗi tập con đều mở.
2. $\{ 2 \} = A \cap (\tfrac32, \tfrac52)$ và $[0, 1] = A \cap (-1, \tfrac32)$ là mở, và mỗi tập là phần bù của tập kia trong $A$. Tập $\{ 1 \}$ không mở trong $A$: mỗi khoảng mở quanh $1$ chứa những điểm của $[0, 1)$.
:::

::: solution exr:spq-open-subspace
Nếu $B$ mở trong $X$ thì $B = B \cap A$ mở trong $A$. Nếu $B = U \cap A$ với $U$ mở trong $X$ thì $B$ là giao của hai tập mở của $X$. Với $A = [0, 1]$ trong $\mathbb{R}$, tập $B = A$ mở trong $A$ nhưng không mở trong $\mathbb{R}$.
:::

::: solution exr:spq-three-factors
1. Các tập $U \times V \times W$ với $U$, $V$, $W$ lần lượt mở trong $X$, $Y$, $Z$.
2. Ánh xạ này là một song ánh. Nó gửi mỗi tập cơ sở $U \times V \times W$ lên tập cơ sở $(U \times V) \times W$ của $(X \times Y) \times Z$, và các tập $(U \times V) \times W$ tạo thành một cơ sở ở đó. Vậy ánh xạ và nghịch đảo của nó gửi tập mở thành tập mở.
:::

::: solution exr:spq-edge-words
1. Mặt xuyến và chai Klein có $V = 1$ và $E = 2$, nên $V - E + F = 0$. Mặt phẳng xạ ảnh có $V = 2$ và $E = 2$, nên được $1$. Dải Möbius có $V = 2$ và $E = 3$, với hai cạnh tự do, nên được $0$.
2. Các đỉnh tạo thành ba lớp, nên $V - E + F = 3 - 2 + 1 = 2$. Kéo khóa $a a^{-1}$ tạo thành một hình nón với cạnh $b b^{-1}$ quanh đáy của nó; kéo khóa đó cho một mặt cầu.
:::

::: solution exr:spq-product-closure
Các tập mở cơ sở quanh $x$ tạo thành một cơ sở tại $x$, và mỗi tập mở quanh $x$ chứa một tập như thế; điều này cho khẳng định thứ nhất. Cho $x \in \prod_i \overline{A_i}$ và cho $\prod_i U_i$ là một tập cơ sở quanh $x$. Mỗi $U_i$ là một tập mở quanh $x_i \in \overline{A_i}$, nên nó giao $A_i$ tại một điểm $a_i$, và $(a_i)$ nằm trong $\prod_i U_i \cap \prod_i A_i$. Vậy $x$ thuộc bao đóng. Nếu $x \notin \prod_i \overline{A_i}$ thì có $x_j \notin \overline{A_j}$, và có một tập mở $U_j$ quanh $x_j$ không giao $A_j$. Khi đó $p_j^{-1}(U_j)$ là một tập mở quanh $x$ không giao $\prod_i A_i$.
:::

::: solution exr:spq-subspace-of-subspace
Các tập mở của $B$ trong $A$ là các tập $(U \cap A) \cap B$ với $U$ mở trong $X$. Vì $B \subseteq A$, đây là các tập $U \cap B$, tức các tập mở của $B$ trong $X$.
:::

::: solution exr:spq-hausdorff-product
1. Nếu $U$ và $V$ tách $a$ và $b$ trong $X$ thì $U \cap A$ và $V \cap A$ tách chúng trong $A$.
2. Nếu $x \ne y$ trong $\prod_i X_i$ thì $x_j \ne y_j$ với một $j$ nào đó. Các tập mở rời nhau $U$ và $V$ quanh $x_j$ và $y_j$ cho các tập mở rời nhau $p_j^{-1}(U)$ và $p_j^{-1}(V)$ quanh $x$ và $y$.
3. Điểm $(x, y)$ với $x \ne y$ nằm ngoài bao đóng của đường chéo đúng khi có một tập cơ sở $U \times V$ quanh nó không giao đường chéo, tức là khi $U \cap V = \varnothing$.
:::

::: solution exr:spq-r-mod-q
Cho $V$ là một tập mở khác rỗng của $\mathbb{R}/\mathbb{Q}$. Khi đó $q^{-1}(V)$ mở, khác rỗng và là một hợp của các lớp kề, nên nó chứa một khoảng và mọi tịnh tiến của khoảng đó bởi các số hữu tỉ. Mỗi số thực $y$ nằm trong một tịnh tiến như thế, vì $y - x \in \mathbb{Q}$ với một $x$ nào đó trong khoảng, do $\mathbb{Q}$ trù mật. Vậy $q^{-1}(V) = \mathbb{R}$ và $V$ là cả không gian.
:::

::: solution exr:spq-cone-suspension
1. Ánh xạ $(p, t) \mapsto (1 - t) p$ từ $S^1 \times [0, 1]$ lên $D^2$ là liên tục và đóng, vì miền xác định của nó compact. Nó gửi cả đường tròn $S^1 \times \{ 1 \}$ vào $0$, và nó là đơn ánh ở những chỗ khác, vì $p$ và $1 - t$ là hướng và độ dài của một điểm khác không. Áp dụng @thm:spq-quotient-universal.
2. Dùng $(p, t) \mapsto (\sqrt{1 - t^2}\, p, t)$ từ $S^1 \times [-1, 1]$ lên $S^2$. Nó gửi đường tròn trên cùng và đường tròn dưới cùng vào hai cực và là đơn ánh ở những chỗ khác.
:::

::: solution exr:spq-translations
1. Ánh xạ $x \mapsto x g$ là liên tục, với nghịch đảo liên tục $x \mapsto x g^{-1}$. Phép lấy nghịch đảo là liên tục và là nghịch đảo của chính nó.
2. Ánh xạ $m(x, y) = x y^{-1}$ là liên tục, và $m(H \times H) \subseteq H$. Theo @prop:spq-product-closure và @exr:tmap-closure-image, $m(\overline{H} \times \overline{H}) = m(\overline{H \times H}) \subseteq \overline{H}$. Vậy $\overline{H}$ là một nhóm con.
:::

::: solution exr:spq-lean
Mathlib cho tính chất phổ dụng của tích dưới tên `continuous_pi_iff`, và tính liên tục của ánh xạ thương dưới tên `continuous_quot_mk`:

```lean
example {Z : Type*} [TopologicalSpace Z] {ι : Type*} {X : ι → Type*}
    [∀ i, TopologicalSpace (X i)] (f : Z → ∀ i, X i) :
    Continuous f ↔ ∀ i, Continuous fun z => f z i :=
  continuous_pi_iff

example {X : Type*} [TopologicalSpace X] (r : X → X → Prop) :
    Continuous (Quot.mk r : X → Quot r) :=
  continuous_quot_mk
```
:::

::: solution exr:spq-quotient-universal
Mỗi $y \in Y$ bằng $f(x)$ với một $x$ nào đó, vì $f$ là toàn ánh, và $h(y) = g(x)$ không phụ thuộc vào cách chọn $x$, vì $g$ hằng trên $f^{-1}(y)$. Đây là ánh xạ duy nhất với $h \circ f = g$. Với $W$ mở trong $Z$, $f^{-1}(h^{-1}(W)) = g^{-1}(W)$ là mở, nên $h^{-1}(W)$ mở, vì $f$ là một ánh xạ thương. Ở phần cuối, phần đầu áp dụng cho $g$ và $f$ cho một ánh xạ liên tục $k \colon Z \to Y$ với $k \circ g = f$. Khi đó $k \circ h \circ f = f$ và $h \circ k \circ g = g$, và vì $f$ và $g$ là toàn ánh, $k \circ h$ và $h \circ k$ là các ánh xạ đồng nhất.
:::

::: solution exr:spq-box-fails
1. Một tập mở cơ sở quanh một điểm $y$ ràng buộc hữu hạn tọa độ $n_1, \dots, n_m$ vào các khoảng mở. Nếu mỗi dãy tọa độ hội tụ, thì điểm thứ $k$ nằm trong mỗi khoảng này khi $k$ đủ lớn, nên nằm trong tập cơ sở. Chiều ngược lại đúng vì các phép chiếu liên tục. Ở đây mỗi tọa độ của $x_k$ là $1/k \to 0$.
2. Hộp $\prod_n (-1/n, 1/n)$ không chứa $x_k$ nào, vì tọa độ $n = k$ của $x_k$ là $1/k$. Nếu $x_k \to y$ trong tôpô hộp thì cũng vậy trong tôpô tích thô hơn, nên $y = 0$ theo phần 1. Vậy không có giới hạn.
:::

::: solution exr:spq-projective-plane
Với $x \in S^2$, cho $P(x) = x x^{T}$, ma trận của phép chiếu lên đường thẳng qua $x$. Nó liên tục, và $P(x) = P(y)$ đúng khi $y = \pm x$. Vậy $P$ là một toàn ánh liên tục đóng từ $S^2$ compact lên ảnh $M$ của nó trong không gian các ma trận $3 \times 3$, và nó dán đúng các quỹ đạo: $\mathbb{R}P^2 \cong M$. Tiếp theo, cho $s(u, v) = (u, v, \sqrt{1 - u^2 - v^2})$, từ $D^2$ lên nửa trên đóng của $S^2$. Mỗi quỹ đạo $\{ x, -x \}$ gặp nửa này tại một điểm, hoặc tại hai điểm đối xứng tâm trên đường xích đạo. Vậy $P \circ s$ là một toàn ánh liên tục đóng từ $D^2$ lên $M$ dán đúng các cặp $x \sim -x$ của đường tròn biên, và $D^2/{\sim} \cong M$. Cắt đường tròn biên thành bốn cung: các cung đối xứng tâm được dán với nhau, và một hình vuông với từ $a b a b$ dán các cạnh của nó theo cùng cách đó.
:::

::: solution exr:spq-closed-subgroup
1. Ánh xạ $(x, y) \mapsto x^{-1} y$ là liên tục, và $R$ là nghịch ảnh của tập đóng $H$.
2. $q$ là ánh xạ mở theo @prop:spq-orbit-open, và ảnh của một tập mở cơ sở $U \times V$ qua $q \times q$ là $q(U) \times q(V)$, là một tập mở.
3. Cho $q(x) \ne q(y)$. Khi đó $(x, y) \notin R$, và vì $R$ đóng, có một tập $U \times V$ quanh $(x, y)$ không giao $R$. Vậy $q(U) \times q(V)$ không giao đường chéo của $G/H$, tức là $q(U)$ và $q(V)$ rời nhau.
:::

::: solution exr:spq-two-origins
1. Theo @prop:spq-two-origins, $q(\mathbb{R} \times \{ 1 \})$ và $q(\mathbb{R} \times \{ 2 \})$ là các bản sao mở của $\mathbb{R}$ phủ $L$. Các ảnh của các khoảng có đầu mút hữu tỉ trong cả hai bản sao tạo thành một cơ sở đếm được, vì $q$ là ánh xạ mở.
2. Mỗi lân cận của $0_1$ giao mỗi lân cận của $0_2$, theo @prop:spq-two-origins.
3. Cả hai ánh xạ đều là $q$ hợp với các phép bao hàm liên tục của hai bản sao. Nếu hai ánh xạ liên tục $f$ và $g$ vào một không gian Hausdorff khác nhau tại một điểm $x$, thì các tập mở rời nhau quanh $f(x)$ và $g(x)$ cho một tập mở quanh $x$ trên đó $f \ne g$. Vậy tập nơi chúng trùng nhau là đóng, và nếu nó trù mật thì chúng trùng nhau khắp nơi.
:::

::: solution exr:spq-tychonoff
1. Đây là phần 1 của @exr:spq-box-fails, với các tọa độ đánh chỉ số theo $S$.
2. Các ánh xạ $f_k(x) = x^k$ là liên tục và hội tụ tại mỗi điểm về ánh xạ bằng $0$ trên $[0, 1)$ và bằng $1$ tại $1$, ánh xạ này không liên tục.
3. Hộp $\prod_n [0, 1/n)$ mở trong tôpô hộp và không chứa $f_k$ nào, vì $f_k(k) = 1/k$; như trong @exr:spq-box-fails, ứng viên giới hạn duy nhất là $0$. Vậy tôpô hộp không mô tả sự hội tụ tại từng điểm, còn theo phần 1, tôpô tích thì có. Đây là lý do sự hội tụ tại từng điểm cũng được gọi là sự hội tụ trong tôpô tích.
:::
