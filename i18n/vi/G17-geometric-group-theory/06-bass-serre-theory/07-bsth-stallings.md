---
title: "Định lý Stallings"
source: content/G17-geometric-group-theory/06-bass-serre-theory/07-bsth-stallings.md
source_hash: "a4e2c613"
translator: agent
reviewed_by: ""
---

Chương 5 dựng một cây từ các lát cắt hẹp của một đồ thị Cayley. Với định lý cấu trúc, bây giờ ta đọc ra nhóm từ cây này.

Ta nói rằng một nhóm $G$ *tách* trên một nhóm $C$ nếu xảy ra một trong hai trường hợp sau. Hoặc $G = A *_C B$ với $C \neq A$ và $C \neq B$, hoặc $G$ là một mở rộng HNN $A *_\varphi$ với $\varphi \colon C \to D$. Các điều kiện này là cần thiết, vì $G = G *_C C$ với mỗi nhóm con $C$.

::: theorem thm:bsth-stallings (Định lý Stallings về các đầu) {lean="none: Mathlib has the ends of a graph and no theorem of this kind; the statement is new"}
Một nhóm hữu hạn sinh có nhiều hơn một đầu khi và chỉ khi nó tách trên một nhóm hữu hạn.
:::

::: proof
*Từ các đầu đến một phép tách.* Theo @thm:gend-structure-tree, nhóm $G$ tác động không đảo cạnh lên một cây $T$ với một quỹ đạo các cạnh. Các nhóm con ổn định của các cạnh hữu hạn, và không có đỉnh nào được $G$ cố định. Vậy đồ thị thương có một cạnh $e$, và nó liên thông. Nếu nó là một khuyên, thì $G$ là một mở rộng HNN của một nhóm đỉnh bởi một đẳng cấu giữa hai nhóm con hữu hạn (@thm:bsth-structure). Nếu không, ta có $G = A *_C B$. Ở đây $A$ và $B$ là các nhóm con ổn định của hai đầu mút của một cạnh của $T$, và $C$ là nhóm con ổn định hữu hạn của cạnh này. Nếu $C = A$, thì $G = B$ cố định một đỉnh, và điều này sai. Tương tự, ta có $C \neq B$.

*Từ một phép tách đến các đầu.* Giả sử $G$ tách trên nhóm hữu hạn $C$, và gọi $T$ là cây của phép tách. Gọi $o$ là cạnh bắt đầu tại đỉnh $A$ và ứng với lớp kề tầm thường. Khi bỏ $o$, cây rời ra thành hai phần, $T_-$ chứa đỉnh $A$ và $T_+$. Gọi $M$ là tập mọi $g \in G$ sao cho $gA$ là một đỉnh của $T_+$. Ta chứng tỏ rằng $M$ là một lát cắt của đồ thị Cayley với một tập phần tử sinh hữu hạn $S$.

Cho $g \in M$ và $gs \notin M$, hoặc ngược lại, với $s \in S$. Khi đó $o$ nằm trên đường đi $[gA, gsA] = g[A, sA]$, nên $g^{-1}o$ nằm trên $[A, sA]$. Có hữu hạn cạnh như vậy, và với mỗi cạnh trong số đó, các $g$ có thể có tạo thành một lớp kề của một nhóm con ổn định hữu hạn. Vậy $\partial M$ hữu hạn.

Với một tích hỗn hợp, chọn $a \in A \setminus C$ và $b \in B \setminus C$. Đường đi từ đỉnh $A$ đến $(ba)^nA$ với $n \geq 1$ bắt đầu bằng $o$, và đường đi đến $(ab)^nA$ bắt đầu bằng $aC \neq o$. Vậy mọi $(ba)^n$ nằm trong $M$ và mọi $(ab)^n$ nằm trong $M^*$. Với một mở rộng HNN, đường đi từ $A$ đến $t^nA$ bắt đầu bằng $o$ khi $n \geq 1$, và khi $n \leq -1$ nó bắt đầu bằng một cạnh khác. Theo các dạng chuẩn tắc, các phần tử này đôi một khác nhau. Vậy $M$ và $M^*$ vô hạn. Theo @prop:gend-cuts-ends, nhóm $G$ có nhiều hơn một đầu.
:::

Đây là **định lý Stallings về các đầu**. Trường hợp hai đầu cũng nằm trong đó: nhóm $\mathbb{Z}$ là một mở rộng HNN của nhóm tầm thường, và $D_\infty = \mathbb{Z}/2 * \mathbb{Z}/2$. Với vô số đầu, các nhóm đỉnh có thể lại tách tiếp.

::: remark rem:bsth-accessible (Các nhóm tiếp cận được)
Hãy lặp lại phép tách trên các nhóm hữu hạn chừng nào còn một nhóm đỉnh có nhiều hơn một đầu. Nếu quá trình này dừng, thì ta được một đồ thị hữu hạn các nhóm, với các nhóm cạnh hữu hạn và các nhóm đỉnh có không quá một đầu. Các nhóm có dạng này chính là các nhóm tiếp cận được của @def:gend-accessible [@thomassenwoess1993]. Theo @thm:gend-dunwoody, mọi nhóm trình bày hữu hạn đều tiếp cận được, nhưng không phải mọi nhóm hữu hạn sinh đều như vậy.
:::

## Các nhóm có một nhóm con tự do với chỉ số hữu hạn

::: lemma lem:bsth-pieces (Các mảnh là hữu hạn sinh) {lean="none: no Mathlib theorem of this kind"}
Cho $G$ là một nhóm hữu hạn sinh, và giả sử $G = A *_C B$ hoặc $G = A *_\varphi$ với một nhóm hữu hạn $C$. Khi đó $A$ hữu hạn sinh, và $B$ cũng vậy.
:::

::: proof
Viết hữu hạn phần tử sinh của $G$ thành các tích của các phần tử của $A$ và $B$, hoặc của $A$ và $t^{\pm 1}$. Gọi $A_0 \leq A$ là nhóm con sinh bởi các nhân tử thuộc $A$ và bởi $C$, và trong trường hợp thứ hai còn bởi cả $\varphi(C)$. Định nghĩa $B_0$ theo cùng cách. Cho $a \in A$, và viết $a$ thành một tích của các nhân tử thuộc $A_0$ và $B_0$, hoặc thành một từ như trong @eq:bsth-word với mọi $g_k \in A_0$. Ta lấy một tích như vậy với số nhân tử nhỏ nhất, hoặc với số chữ cái ổn định nhỏ nhất. Khi đó nó rút gọn, vì $C \leq A_0 \cap B_0$ và $C, \varphi(C) \leq A_0$. Theo @cor:bsth-amalgam-reduced hoặc @thm:bsth-britton, nó chỉ gồm một phần tử của $A_0$. Vậy $A = A_0$, và tương tự $B = B_0$.
:::

::: theorem thm:bsth-virtually-free-torsion (Các nhóm tự do ảo không xoắn) {lean="none: no Mathlib theorem of this kind; the statement is new"}
Một nhóm hữu hạn sinh không xoắn có một nhóm con tự do với chỉ số hữu hạn là một nhóm tự do.
:::

::: proof
Một nhóm con tự do có chỉ số hữu hạn chứa một nhóm con chuẩn tắc có chỉ số hữu hạn (@lem:wmet-finitely-many), và nhóm con này là tự do với hạng hữu hạn (@thm:wmet-finite-index). Với một nhóm tự do ảo hữu hạn sinh $G$, gọi $r(G)$ là hạng nhỏ nhất của một nhóm con chuẩn tắc tự do có chỉ số hữu hạn. Ta dùng quy nạp theo $r(G)$. Gọi $F$ là một nhóm con như vậy có hạng $r = r(G)$.

*Trường hợp $r = 0$.* Nhóm $G$ hữu hạn và không xoắn, nên $G = 1$.

*Trường hợp $r = 1$.* Theo @thm:gend-two, nhóm $G$ có một nhóm con chuẩn tắc hữu hạn $N$ sao cho $G/N$ là $\mathbb{Z}$ hoặc $\mathbb{Z}/2 * \mathbb{Z}/2$. Nhóm $G$ không xoắn, nên $N = 1$ và $G \cong \mathbb{Z}$.

*Trường hợp $r \geq 2$.* Nhóm $F$ có vô số đầu, nên $G$ cũng vậy (@thm:gend-invariant). Theo @thm:bsth-stallings, nhóm $G$ tách trên một nhóm hữu hạn, và nhóm này tầm thường. Vậy $G = G_1 * G_2$ với $G_1, G_2 \neq 1$, hoặc $G = G_1 * \mathbb{Z}$. Trong trường hợp thứ hai, $G_1 \neq 1$ vì $r(\mathbb{Z}) = 1$, và ta đặt $G_2 = \mathbb{Z}$. Theo @lem:bsth-pieces, cả hai nhóm đều hữu hạn sinh, và chúng vô hạn vì chúng không xoắn. Nhóm $F \cap G_i$ chuẩn tắc và có chỉ số hữu hạn trong $G_i$, nên nó tự do và không tầm thường. Theo @thm:bsth-kurosh, nhóm $F$ là một tích tự do trong đó $F \cap G_1$ và $F \cap G_2$ là hai nhân tử. Các hạng của các nhân tử có tổng bằng $r$, nên $r(G_i) \leq \operatorname{rank}(F \cap G_i) < r$. Theo giả thiết quy nạp, $G_1$ và $G_2$ là tự do, nên $G$ cũng vậy.
:::

Swan đã chứng minh cùng kết quả này mà không cần điều kiện nhóm hữu hạn sinh [@swan1969]. Khi có xoắn, ta được các đồ thị các nhóm hữu hạn.

::: proposition prop:bsth-virtually-free (Các đồ thị hữu hạn các nhóm hữu hạn) {lean="none: Mathlib has no graphs of groups"}
Cho $(\mathcal{G}, Y)$ là một đồ thị hữu hạn các nhóm với các nhóm đỉnh hữu hạn. Khi đó $\pi_1(\mathcal{G})$ là tự do ảo.
:::

::: proof
Cho $X$ là một tập hữu hạn có số phần tử là một bội chung của các cấp $|G_v|$. Ta cho mỗi $G_v$ tác động tự do lên $X$, tức là $X$ là một hợp rời của các bản sao của $G_v$. Với một cạnh $e$, nhóm $G_e$ tác động lên $X$ theo hai cách, qua $\alpha_e$ và qua $\omega_e$. Cả hai tác động đều tự do với cùng số quỹ đạo. Vậy có một hoán vị $\theta_e$ của $X$ sao cho $\theta_e \, \omega_e(c) \, \theta_e^{-1} = \alpha_e(c)$ với mọi $c \in G_e$. Ta muốn $\theta_e = 1$ với các cạnh của $Y_0$. Để làm điều này, ta đi khắp $Y_0$ bắt đầu từ một đỉnh, và tại mỗi đỉnh mới, ta thay tác động bằng một liên hợp của nó.

Bây giờ $t_e \mapsto \theta_e$ và các tác động của các $G_v$ cho một đồng cấu từ $\pi_1(\mathcal{G}, Y_0)$ đến nhóm hữu hạn các hoán vị của $X$. Nó là đơn ánh trên mỗi $G_v$. Vậy hạt nhân của nó chỉ có phần tử chung $1$ với mỗi liên hợp của các $G_v$. Theo @cor:bsth-subgroups, hạt nhân này là tự do, và chỉ số của nó hữu hạn.
:::

Ngược lại, mỗi nhóm tự do ảo hữu hạn sinh là nhóm cơ bản của một đồ thị hữu hạn các nhóm hữu hạn. Ta không chứng minh định lý này của Karrass, Pietrowski và Solitar [@karrass1973].

::: check chk:bsth-stallings
1. Nhóm $SL(2, \mathbb{Z})$ tách trên nhóm hữu hạn nào, và nó có bao nhiêu đầu?
2. Chứng minh rằng $\mathbb{Z}^2$ không tách trên một nhóm hữu hạn. Nó tách trên nhóm nào?
3. Chứng minh của @thm:bsth-virtually-free-torsion không dùng được ở chỗ nào với $SL(2, \mathbb{Z})$?
:::
