---
title: "Dàn các mặt"
source: content/G26-convex-geometry/04-face-numbers/02-fltc-lattice.md
source_hash: "beceb40b"
translator: agent
reviewed_by: ""
---

## Các mặt theo thứ tự

Cho $T = \operatorname{conv}\{a, b, c\}$ là một tam giác. Các mặt của nó là $\varnothing$, ba đỉnh, ba cạnh và $T$, nên $T$ có $8$ mặt. Ta sắp chúng theo quan hệ bao hàm. Khi đó $\varnothing$ nằm dưới mọi mặt, $T$ nằm trên mọi mặt, và đỉnh $\{a\}$ nằm dưới các cạnh $[a, b]$ và $[a, c]$ nhưng không nằm dưới $[b, c]$. Hình chóp đáy vuông
$$ P = \operatorname{conv}\{(\pm 1, \pm 1, 0), (0, 0, 1)\} $$
có $f = (5, 8, 5)$, nên nó có $1 + 5 + 8 + 5 + 1 = 20$ mặt. @fig:fltc-lattice vẽ các mặt này thành các hàng theo số chiều, với một đường nối từ mỗi mặt tới mỗi mặt ở hàng kế tiếp chứa nó.

Một *tập sắp thứ tự* là một tập cùng với một quan hệ $\le$ có tính phản xạ, phản đối xứng và bắc cầu. Tập đó là một *dàn* nếu mỗi hai phần tử $x, y$ có một cận trên nhỏ nhất $x \vee y$, gọi là hội, và một cận dưới lớn nhất $x \wedge y$, gọi là giao. Quan hệ bao hàm giữa các tập là một quan hệ như vậy, và định nghĩa sau dùng quan hệ này.

::: definition def:fltc-face-lattice (Dàn các mặt) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi. **Dàn các mặt của đa diện** $L(P)$ là tập mọi mặt của $P$, kể cả $\varnothing$ và $P$, sắp theo quan hệ bao hàm. Với các mặt $F \subseteq G$, *đoạn* $[F, G]$ là tập các mặt $H$ có $F \subseteq H \subseteq G$. *Độ dài* của đoạn này là $\dim G - \dim F$.
:::

::: figure fig:fltc-lattice {fig=g26-fltc-lattice width=0.9}
Dàn các mặt của hình chóp đáy vuông có đỉnh chóp $5$ trên hình vuông $1234$. Các hàng chứa các mặt có số chiều $-1$, $0$, $1$, $2$ và $3$, với $1$, $5$, $8$, $5$ và $1$ phần tử. Một đường nối hai mặt ở hai hàng kề nhau nếu mặt này chứa mặt kia. Đoạn được đánh dấu, từ đỉnh chóp tới hình chóp, có $10$ phần tử, bằng số phần tử của dàn các mặt của một hình vuông.
:::

Các mặt của một mặt là các mặt nằm trong mặt đó. Ta dùng sự kiện này nhiều lần.

::: lemma lem:fltc-faces-of-face (Các mặt của một mặt) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $G$ là một mặt của một đa diện lồi $P$. Một tập $H \subseteq G$ là một mặt của $G$ khi và chỉ khi nó là một mặt của $P$. Vậy $L(G) = [\varnothing, G]$.
:::

::: proof
Theo @prop:pltp-faces, phần 5, một mặt của $G$ là một mặt của $P$. Ngược lại, cho $H \subseteq G$ là một mặt của $P$. Nếu $H = \varnothing$, thì $H$ là một mặt của $G$. Nếu $H \ne \varnothing$, thì $H = F(P, u)$ với một $u$ nào đó. Vì $G \subseteq P$, ta có $h_G(u) \le h_P(u)$. Các điểm của $H$ nằm trong $G$ và có $\langle x, u \rangle = h_P(u)$, nên $h_G(u) = h_P(u)$. Khi đó $F(G, u) = G \cap F(P, u) = H$, và $H$ là một mặt của $G$.
:::

## Định lý về dàn

Hình chóp cho thấy các đặc điểm chính. Các mặt xếp thành các hàng theo số chiều, và mỗi bước bao hàm giữa hai hàng kề nhau tăng số chiều đúng một đơn vị. Mỗi đoạn có độ dài $2$ trông như một hình thoi, với hai mặt ở giữa. Định lý sau phát biểu các sự kiện này cho mọi đa diện lồi.

::: theorem thm:fltc-lattice (Dàn các mặt) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi khác rỗng có số chiều $d$.

1. Tập $L(P)$ là một dàn hữu hạn. Giao của hai mặt là $F \wedge G = F \cap G$, và hội $F \vee G$ là giao của mọi mặt chứa $F \cup G$. Hội này là mặt nhỏ nhất chứa cả $F$ và $G$.
2. Nếu $F \subsetneq G$ là các mặt, thì $\dim F < \dim G$. Nếu $F \subseteq G$ và $\dim G - \dim F \ge 2$, thì có một mặt $H$ với $F \subsetneq H \subsetneq G$.
3. Do đó, mỗi xích các mặt $\varnothing = F_{-1} \subsetneq F_0 \subsetneq \dots \subsetneq F_d = P$ mà không mặt nào có thể làm dài thêm đều có $\dim F_i = i$ với mọi $i$.
4. Mỗi đoạn $[F, G]$ có độ dài $2$ có đúng bốn phần tử: $F$, $G$ và hai mặt có số chiều $\dim F + 1$.
:::

::: proof

1. Theo @prop:pltp-faces, phần 1, $L(P)$ hữu hạn. Theo phần 5, $F \cap G$ là một mặt, và đó là mặt lớn nhất nằm dưới $F$ và $G$. Các mặt chứa $F \cup G$ gồm cả $P$, và có hữu hạn mặt như vậy. Theo phần 5, giao của chúng là một mặt. Mặt này chứa $F$ và $G$, và nó nằm trong mỗi mặt chứa cả hai, nên nó là mặt nhỏ nhất như vậy.
2. Cho $F \subsetneq G$. Theo @lem:fltc-faces-of-face, $F$ là một mặt thực sự của đa diện lồi $G$, nên $\dim F < \dim G$ theo @prop:pltp-faces, phần 3. Bây giờ cho $\dim G - \dim F \ge 2$. Khi đó $\dim G \ge 1$. Nếu $F = \varnothing$, thì theo @prop:pltp-faces, phần 4, $G$ có một đỉnh $v$, và $H = \{v\}$ thỏa mãn $\varnothing \subsetneq H \subsetneq G$. Nếu $F \ne \varnothing$, thì $F$ là một mặt thực sự của $G$. Theo @thm:pltp-facets, phần 3, áp dụng cho $G$, mặt $F$ là giao của các mặt tối đa của $G$ chứa nó. Vì $F \ne G$, có ít nhất một mặt tối đa $H$ của $G$ chứa $F$. Khi đó $\dim H = \dim G - 1 > \dim F$, nên $F \subsetneq H \subsetneq G$, và theo @lem:fltc-faces-of-face, $H$ là một mặt của $P$.
3. Theo phần 2, số chiều tăng ngặt dọc theo xích, từ $-1$ tới $d$. Nếu một bước $F_{i-1} \subsetneq F_i$ tăng số chiều thêm $2$ hoặc hơn, thì phần 2 cho một mặt nằm giữa hai mặt này, và xích không phải là xích tối đại. Vậy mỗi bước tăng số chiều đúng $1$.
4. Cho $\dim G - \dim F = 2$. Khi đó $F$ là một gờ của đa diện lồi $G$, có số chiều $\dim G \ge 1$. Theo phần 2, các mặt nằm ngặt giữa $F$ và $G$ có số chiều $\dim G - 1$, nên chúng là các mặt tối đa của $G$ chứa $F$. Theo @prop:pltp-ridge, áp dụng cho $G$, có đúng hai mặt như vậy.
:::

Phần 4 có hai dạng đặc biệt. Nếu $F = \varnothing$ và $G$ là một cạnh, thì $G$ có đúng hai đỉnh. Nếu $F = \{v\}$ là một đỉnh và $G$ là một mặt có số chiều $2$, thì $v$ nằm trên đúng hai cạnh của đa giác $G$. Trong số chiều $3$, đoạn $[E, P]$ của một cạnh $E$ cho biết mỗi cạnh nằm trên đúng hai mặt tối đa.

Trong ngôn ngữ của các tập sắp thứ tự, phần 3 nói rằng $L(P)$ là *phân bậc*: hàm $\dim F + 1$ đếm số bước của mỗi xích tối đại từ $\varnothing$ tới $F$. Đa diện cực lật ngược dàn. Nếu $0 \in \operatorname{int} P$, thì theo @prop:pltp-polar-faces, $F \mapsto \widehat{F}$ là một song ánh từ $L(P)$ lên $L(P^\circ)$ đảo ngược quan hệ bao hàm. Dàn các mặt của khối bát diện là dàn các mặt của hình lập phương đọc từ trên xuống.

## Mỗi đoạn là một dàn các mặt

Trong hình chóp, đoạn $[\{5\}, P]$ từ đỉnh chóp lên tới $P$ chứa đỉnh chóp, $4$ cạnh tại đỉnh chóp, $4$ tam giác và $P$. Cả $10$ mặt này được sắp như các mặt $\varnothing$, $4$ đỉnh, $4$ cạnh và chính hình vuông. Trong hình lập phương, đoạn từ một đỉnh tới hình lập phương có $1 + 3 + 3 + 1 = 8$ phần tử, được sắp như các mặt của một tam giác. Kết quả sau nói rằng mỗi đoạn là dàn các mặt của một đa diện lồi nào đó.

::: proposition prop:fltc-intervals (Các đoạn là dàn các mặt) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $F \subseteq G$ là các mặt của một đa diện lồi $P$. Có một đa diện lồi $Q$ có số chiều $\dim G - \dim F - 1$ và một song ánh từ $[F, G]$ lên $L(Q)$ bảo toàn quan hệ bao hàm theo cả hai chiều.
:::

::: proof
Ta dùng phép lấy cực hai lần. Nếu $F = G$, lấy $Q = \varnothing$, có số chiều $-1$ và $L(\varnothing) = \{\varnothing\}$. Nếu $F = \varnothing$, lấy $Q = G$, theo @lem:fltc-faces-of-face. Bây giờ cho $\varnothing \ne F \subsetneq G$ và $e = \dim G$, nên $e \ge 1$.

Một song ánh afin từ $\operatorname{aff} G$ lên $\mathbb{R}^e$ bảo toàn các mặt, các quan hệ bao hàm và số chiều, như trong @sec:pltp-faces. Vậy theo @prop:cvxh-relative-interior và một phép tịnh tiến, ta có thể giả thiết $G \subseteq \mathbb{R}^e$ và $0 \in \operatorname{int} G$. Theo @lem:fltc-faces-of-face, đoạn $[F, G]$ trong $L(P)$ là đoạn $[F, G]$ trong $L(G)$. Theo @prop:pltp-polar-faces, ánh xạ $H \mapsto \widehat{H}$ biến đoạn này lên đoạn $[\widehat{G}, \widehat{F}] = [\varnothing, \widehat{F}]$ trong $L(G^\circ)$, và nó đảo ngược quan hệ bao hàm. Ở đây $\widehat{F}$ là một mặt của $G^\circ$ với $\dim \widehat{F} = e - 1 - \dim F = \dim G - \dim F - 1 =: r$, và $r \ge 0$. Theo @lem:fltc-faces-of-face, $[\varnothing, \widehat{F}] = L(\widehat{F})$.

Vậy $[F, G]$ là $L(\widehat{F})$ lật ngược. Nếu $r = 0$, thì $\widehat{F}$ là một điểm, $L(\widehat{F})$ là một xích hai phần tử, và xích này trùng với xích đảo ngược của nó, nên $Q = \widehat{F}$ thỏa mãn. Nếu $r \ge 1$, ta chuyển $\widehat{F}$ vào $\mathbb{R}^r$ sao cho $0$ nằm trong phần trong của nó, như trên. Theo @prop:pltp-polar-faces, $L(\widehat{F})$ lật ngược là $L(\widehat{F}^{\,\circ})$. Vậy $Q = \widehat{F}^{\,\circ}$ có số chiều $r$, và ánh xạ hợp thành của hai song ánh đảo ngược bảo toàn quan hệ bao hàm.
:::

Với một đỉnh $v$ của $P$, đa diện lồi $Q$ của @prop:fltc-intervals cho đoạn $[\{v\}, P]$ là một *hình đỉnh* (vertex figure) của $P$ tại $v$. Nó có số chiều $d - 1$. Các đỉnh của nó ứng với các cạnh của $P$ tại $v$, và các mặt tối đa của nó ứng với các mặt tối đa của $P$ chứa $v$. Với hình lập phương, một hình đỉnh là một tam giác, và với đỉnh chóp của hình chóp đáy vuông, hình đỉnh là một hình vuông. Vì $L(Q)$ là phân bậc, @thm:fltc-lattice cũng áp dụng được cho mỗi đoạn.

Hai đa diện lồi $P$ và $P'$ là *tương đương tổ hợp* nếu có một song ánh từ $L(P)$ lên $L(P')$ bảo toàn quan hệ bao hàm theo cả hai chiều. Theo phần 3 của @thm:fltc-lattice, một song ánh như vậy bảo toàn số chiều, nên hai đa diện lồi tương đương có cùng f-vectơ. Một hình vuông và một hình thang là tương đương, còn một hình vuông và một tam giác thì không.

::: check chk:fltc-lattice

1. Dàn các mặt của một hình vuông có bao nhiêu phần tử, và có bao nhiêu đoạn có độ dài $2$?
2. Trong hình lập phương $[0, 1]^3$, hãy liệt kê các phần tử của đoạn $[\{0\}, G]$ với mặt $G = \{x : x_3 = 0\}$.
3. Cho $E$ là một cạnh của hình lập phương. Đa diện lồi $Q$ của @prop:fltc-intervals cho đoạn $[E, [0, 1]^3]$ có số chiều bao nhiêu, và $Q$ là gì?
:::
