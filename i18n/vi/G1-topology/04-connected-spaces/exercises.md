---
title: Bài tập
source: content/G1-topology/04-connected-spaces/exercises.md
source_hash: "734ba2cb"
translator: agent
reviewed_by: ""
---

::: exercise exr:tcon-plane-sets {level=1}
Tập con nào sau đây của $\mathbb{R}^2$ là liên thông, và tập nào là liên thông đường?

1. Tập các điểm có ít nhất một tọa độ hữu tỉ.
2. Tập các điểm có cả hai tọa độ hữu tỉ.
3. Hợp của các đĩa mở bán kính $1$ quanh $(0, 0)$ và quanh $(2, 0)$.
4. Cũng hợp đó, thêm điểm $(1, 0)$.
:::

::: exercise exr:tcon-q-cantor {level=1}
1. Chứng tỏ rằng các thành phần liên thông của $\mathbb{Q}$ là các điểm của nó, và các tựa thành phần của nó cũng vậy.
2. Chứng tỏ rằng các thành phần liên thông của tập Cantor là các điểm của nó.
:::

::: exercise exr:tcon-sorgenfrey {level=1}
Chứng tỏ rằng mỗi tập $[a, b)$ vừa mở vừa đóng trong đường thẳng Sorgenfrey, và suy ra rằng đường thẳng này hoàn toàn không liên thông. Nó có liên thông địa phương không?
:::

::: exercise exr:tcon-union-proof {level=2}
Chứng minh phần 2 của @thm:tcon-union. Chứng tỏ bằng quy nạp rằng $A_1 \cup \dots \cup A_n$ liên thông, rồi áp dụng phần 1 cho các tập này.
:::

::: exercise exr:tcon-cofinite {level=2}
Cho $X$ là một tập vô hạn với tôpô đối hữu hạn.

1. Chứng tỏ rằng $X$ liên thông, và mỗi tập con vô hạn của $X$ cũng vậy.
2. So sánh với @exr:mcon-countable: một không gian mêtric liên thông có hai điểm thì không đếm được. Tìm một không gian liên thông đếm được có từ hai điểm trở lên.
:::

::: exercise exr:tcon-path-relation {level=2}
Chứng tỏ rằng quan hệ $\simeq$ của @def:tcon-path-component là một quan hệ tương đương. Viết đường đi cho bước bắc cầu thành một ánh xạ trên $[0, 1]$, và chứng tỏ rằng nó liên tục nhờ @thm:tmap-pasting.
:::

::: exercise exr:tcon-interval-square {level=2}
1. Chứng tỏ rằng $[0, 1]$ và $[0, 1]^2$ không đồng phôi.
2. Chứng tỏ rằng đường tròn bỏ đi hai điểm bất kỳ thì không liên thông, và đường theta của @fig:tcon-cut-points bỏ đi một cặp điểm nào đó thì liên thông. Suy ra rằng hai không gian này không đồng phôi.
3. Chứng tỏ rằng đường tròn $S^1$ và mặt cầu $S^2$ không đồng phôi.
:::

::: exercise exr:tcon-sine-local {level=2}
1. Chứng tỏ rằng đường cong sin của nhà tôpô không liên thông địa phương tại điểm $(0, 0)$.
2. Chứng tỏ rằng một thành phần liên thông của một không gian liên thông địa phương là mở và đóng.
:::

::: exercise exr:tcon-lean {level=2 lean=true}
Trong Mathlib, một tập `s` là liên thông khi `IsConnected s` đúng. Chứng minh hai sự kiện sau trong Lean.

1. Ảnh của một tập liên thông qua một ánh xạ liên tục là liên thông.
2. Cho `s i` là một tập con liên thông của `X i` với mỗi `i`. Khi đó tập tích `Set.univ.pi s` là liên thông.
:::

::: lean exr:tcon-lean
:::

::: exercise exr:tcon-products-proof {level=3}
Cho $(X_i)_{i \in I}$ là các không gian khác rỗng và cho $X = \prod_i X_i$ khác rỗng.

1. Chứng tỏ rằng nếu $X$ liên thông thì mỗi $X_i$ liên thông.
2. Viết ra bước của chứng minh @thm:tcon-products rằng tập $X_F$ đồng phôi với $\prod_{i \in F} X_i$.
3. Chứng tỏ rằng tập $D$ của chứng minh đó không đóng khi có vô hạn $X_i$ có từ hai điểm trở lên.
:::

::: exercise exr:tcon-quasi-proof {level=3}
Chứng minh các phần 1 và 2 của @prop:tcon-quasi.
:::

::: exercise exr:tcon-local-quotient {level=3}
Cho $X$ liên thông địa phương và cho $q \colon X \to Y$ là một ánh xạ thương.

1. Cho $W$ mở trong $Y$ và cho $C$ là một thành phần liên thông của $W$. Chứng tỏ rằng $q^{-1}(C)$ là một hợp của các thành phần liên thông của tập mở $q^{-1}(W)$.
2. Suy ra rằng $Y$ liên thông địa phương.
:::

::: exercise exr:tcon-cofinite-paths {level=3}
Cho $X = \mathbb{N}$ với tôpô đối hữu hạn. Chứng tỏ rằng $X$ không liên thông đường. Cho $\gamma$ là một đường đi với $\gamma(0) \ne \gamma(1)$, và áp dụng @exr:mcon-sierpinski cho các tập $\gamma^{-1}(n)$.
:::

::: exercise exr:tcon-compact-quasi {level=3}
Cho $X$ là một không gian Hausdorff compact. Chương 6 chứng minh rằng hai tập đóng rời nhau của $X$ nằm trong hai tập mở rời nhau. Dùng sự kiện này để chứng tỏ rằng mỗi tựa thành phần $Q$ của $X$ liên thông, và do đó $Q$ là một thành phần liên thông.

1. Giả sử $Q = A \cup B$ với $A$ và $B$ rời nhau, đóng và khác rỗng, và lấy các tập mở rời nhau $U \supseteq A$ và $V \supseteq B$.
2. Chứng tỏ rằng có hữu hạn tập vừa mở vừa đóng chứa một điểm của $Q$ có giao $W \subseteq U \cup V$.
3. Chứng tỏ rằng $W \cap U$ vừa mở vừa đóng, và tìm ra một mâu thuẫn.
:::

::: exercise exr:tcon-sura-bura {level=4 source=engelking1989}
Bổ đề Šura-Bura nói rằng trong một không gian Hausdorff compact $X$, mỗi thành phần liên thông $C$ là giao của các tập vừa mở vừa đóng chứa nó.

1. Suy ra bổ đề từ @exr:tcon-compact-quasi.
2. Cho $U$ mở với $C \subseteq U$. Chứng tỏ rằng có một tập vừa mở vừa đóng $W$ với $C \subseteq W \subseteq U$.
3. Suy ra rằng một không gian Hausdorff compact hoàn toàn không liên thông có một cơ sở gồm các tập vừa mở vừa đóng.
:::

::: exercise exr:tcon-lennes {level=4 source=lennes1911}
Lennes gọi hai tập là tách rời khi không tập nào gặp bao đóng của tập kia, và gọi một tập là liên thông khi nó không phải là hợp của hai tập tách rời khác rỗng.

1. Chứng tỏ rằng một tập con $A$ của một không gian $X$ liên thông theo nghĩa của @def:tcon-connected khi và chỉ khi nó không phải là hợp của hai tập tách rời khác rỗng.
2. Chứng tỏ rằng hai tập đóng rời nhau là tách rời, và $(0, 1)$ và $(1, 2)$ là tách rời, còn $(0, 1]$ và $(1, 2)$ thì không.
:::
