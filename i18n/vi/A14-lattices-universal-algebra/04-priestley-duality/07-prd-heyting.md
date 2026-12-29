---
title: "Đại số Heyting"
source: content/A14-lattices-universal-algebra/04-priestley-duality/07-prd-heyting.md
source_hash: "91b273d6"
translator: agent
reviewed_by: ""
---

Một đại số Heyting là một dàn bị chặn $L$ trong đó, với mọi $a, b \in L$, có một phần tử $c$ lớn nhất sao cho $a \wedge c \le b$; phần tử $c$ này được viết là $a \to b$. Khái niệm này thuộc về F10. Mỗi đại số Heyting đều phân phối (@exr:prd-heyting-distributive). Trong một đại số Boole, $a \to b = a' \vee b$.

Hai họ ví dụ đến từ các không gian và các thứ tự.

- Các tập mở của một không gian tôpô $X$ lập thành một đại số Heyting, với $U \to V$ là phần trong của $(X \setminus U) \cup V$ (@exr:prd-open-heyting).
- Các tập dưới của một tập sắp thứ tự $P$ lập thành một đại số Heyting, với $D \to E = \{x \in P : \mathord{\downarrow} x \cap D \subseteq E\}$. Tập này là một tập dưới, và giao của nó với $D$ nằm trong $E$. Nếu $B$ là một tập dưới với $B \cap D \subseteq E$ và $x \in B$, thì $\mathord{\downarrow} x \subseteq B$, nên $x \in D \to E$.

Theo @prop:mdi-finite-birkhoff, mỗi dàn phân phối hữu hạn là một đại số Heyting. Một dàn phân phối vô hạn thì không nhất thiết như vậy. Trong dàn của @exr:prd-finite-subsets, không có phần tử $c$ lớn nhất nào với $\{0\} \wedge c = \varnothing$.

Chứng minh điều kiện của Esakia cần thêm một sự kiện về các tập vừa mở vừa đóng.

::: lemma lem:prd-clopen-pieces (Tập vừa mở vừa đóng) {lean="none: Mathlib at commit fc4f59e577f has no form of this lemma; the tie waits for Math3/A14/Ch04Priestley.lean"}
Cho $X$ là một không gian Priestley. Mỗi tập vừa mở vừa đóng $K \subseteq X$ là một hợp hữu hạn của các tập $U \setminus V$ với $U, V \in \operatorname{ClopUp} X$.
:::

::: proof
Cho $x \in K$, và cho $y \notin K$. Khi đó $x \ne y$, nên $x \not\le y$ hoặc $y \not\le x$. Nếu $x \not\le y$, chọn một tập trên vừa mở vừa đóng $W_y$ chứa $x$ và không chứa $y$. Nếu không, chọn một tập trên vừa mở vừa đóng $V_y$ chứa $y$ và không chứa $x$, và đặt $W_y = X \setminus V_y$. Trong cả hai trường hợp, $W_y$ vừa mở vừa đóng, chứa $x$ và không chứa $y$.

Các tập mở $X \setminus W_y$ phủ $X \setminus K$, và tập này compact theo @thm:tcpt-closed-subset. Vậy hữu hạn tập trong số chúng, ứng với $y_1, \dots, y_n$, phủ tập đó. Gọi $U$ là giao của các tập $W_{y_i}$ thuộc trường hợp thứ nhất, với $U = X$ khi không có tập nào như thế. Gọi $V$ là hợp của các tập $V_{y_i}$ thuộc trường hợp thứ hai, với $V = \varnothing$ khi không có tập nào như thế. Khi đó $U \setminus V = W_{y_1} \cap \dots \cap W_{y_n}$. Tập này chứa $x$ và nằm trong $K$.

Vậy các tập mở $U \setminus V$ nằm trong $K$ phủ $K$. Tập $K$ đóng, nên nó compact, và hữu hạn tập trong số đó phủ nó.
:::

Esakia đã tìm ra các không gian Priestley của các đại số Heyting. Theo thứ tự của chương này, điều kiện của ông được phát biểu như sau.

::: theorem thm:prd-esakia (Đối ngẫu Esakia) {lean="none: Mathlib has HeytAlg, and EsakiaHom and PseudoEpimorphism for the maps of part 2, at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch04Priestley.lean"}
1. Cho $L$ là một dàn phân phối bị chặn. Với $K \subseteq X(L)$, gọi $\mathord{\downarrow} K$ là tập các điểm nằm dưới ít nhất một điểm của $K$. Khi đó $L$ là một đại số Heyting khi và chỉ khi $\mathord{\downarrow} K$ vừa mở vừa đóng với mỗi tập vừa mở vừa đóng $K$.
2. Cho $h \colon L \to M$ là một đồng cấu bị chặn giữa các đại số Heyting. Khi đó $h$ bảo toàn $\to$ khi và chỉ khi điều sau đúng. Với mọi $G \in X(M)$ và $F \in X(L)$ thỏa mãn $h^*(G) \subseteq F$, có một $G' \supseteq G$ với $h^*(G') = F$.
:::

::: proof
(1) Đặt $X = X(L)$. Trước hết, giả sử $L$ là một đại số Heyting, và cho $a, b \in L$. Ta chứng minh rằng
$$ \mathord{\downarrow} (\widehat{a} \setminus \widehat{b}) = X \setminus \widehat{a \to b} . $$ {#eq:prd-esakia-down}
Cho $F \subseteq G$ với $a \in G$ và $b \notin G$. Nếu $a \to b \in F$, thì $G$ chứa $a$ và $a \to b$. Vậy nó chứa $a \wedge (a \to b)$, phần tử này nằm dưới $b$, nên $b \in G$. Điều đó sai, nên $F \notin \widehat{a \to b}$.

Ngược lại, cho $F$ là một lọc nguyên tố với $a \to b \notin F$. Gọi $G_0$ là tập các $c \in L$ sao cho $c \ge f \wedge a$ với ít nhất một $f \in F$. Nó là một lọc chứa $F$ và $a$. Nếu $b \in G_0$, thì $f \wedge a \le b$ với ít nhất một $f \in F$. Khi đó $f \le a \to b$, và $a \to b \in F$, điều này sai. Vậy $G_0$ và iđêan $\mathord{\downarrow} b$ rời nhau. Theo @thm:mdi-prime-ideal và @lem:mdi-prime-complement, có một lọc nguyên tố $G$ chứa $G_0$ và không chứa $b$. Khi đó $F \subseteq G$ và $G \in \widehat{a} \setminus \widehat{b}$. Điều này chứng minh đẳng thức.

Cho $K \subseteq X$ là một tập vừa mở vừa đóng. Theo @lem:prd-clopen-pieces và @thm:prd-recover (1), $K$ là hợp của hữu hạn tập $\widehat{a_i} \setminus \widehat{b_i}$. Phép toán $\mathord{\downarrow}$ giao hoán với phép hợp. Vậy $\mathord{\downarrow} K$ là hợp của các tập vừa mở vừa đóng $X \setminus \widehat{a_i \to b_i}$, và nó vừa mở vừa đóng.

Bây giờ giả sử $\mathord{\downarrow} K$ vừa mở vừa đóng với mỗi tập vừa mở vừa đóng $K$. Theo @thm:prd-recover (1), chỉ cần chứng minh rằng $\operatorname{ClopUp} X$ là một đại số Heyting. Với $U, V \in \operatorname{ClopUp} X$, đặt $U \to V = X \setminus \mathord{\downarrow} (U \setminus V)$. Tập $U \setminus V$ vừa mở vừa đóng, nên $\mathord{\downarrow} (U \setminus V)$ là một tập dưới vừa mở vừa đóng. Vậy $U \to V$ là một tập trên vừa mở vừa đóng.

Cho $W$ là một tập trên vừa mở vừa đóng. Giả sử $W$ chứa một điểm của $\mathord{\downarrow} (U \setminus V)$, gọi điểm đó là $w$, và $w \le z$ với ít nhất một $z \in U \setminus V$. Khi đó $z \in W$, vì $W$ là một tập trên, nên $W \cap U \not\subseteq V$. Ngược lại, nếu $W \cap U \not\subseteq V$, thì $W$ có giao khác rỗng với $U \setminus V$. Vậy $W \cap U \subseteq V$ khi và chỉ khi $W \subseteq U \to V$, và $U \to V$ là tập $W$ lớn nhất như thế.

(2) Với mọi $a, b \in L$, ta có $h(a) \wedge h(a \to b) = h(a \wedge (a \to b)) \le h(b)$. Vậy $h(a \to b) \le h(a) \to h(b)$ luôn đúng.

Giả sử $h$ bảo toàn $\to$. Cho $G \in X(M)$ và $F \in X(L)$ với $h^*(G) \subseteq F$. Gọi $G_0$ là tập các $d \in M$ sao cho $d \ge g \wedge h(f)$ với ít nhất một $g \in G$ và ít nhất một $f \in F$. Nó là một lọc chứa $G$ và $h(F)$. Tập $L \setminus F$ là một iđêan, vì $F$ là nguyên tố. Vậy tập $I$ của các $d \le h(c)$ với $c \notin F$ là một iđêan của $M$.

Hai tập $G_0$ và $I$ rời nhau. Nếu không, $g \wedge h(f) \le h(c)$ với $g \in G$, $f \in F$ và $c \notin F$. Khi đó $g \le h(f) \to h(c) = h(f \to c)$, nên $f \to c \in h^*(G) \subseteq F$. Vậy $F$ chứa $f \wedge (f \to c)$, phần tử này nằm dưới $c$, nên $c \in F$. Điều đó sai.

Theo @thm:mdi-prime-ideal và @lem:mdi-prime-complement, có một lọc nguyên tố $G'$ chứa $G_0$ và rời nhau với $I$. Khi đó $G \subseteq G'$ và $F \subseteq h^*(G')$. Nếu $c \notin F$, thì $h(c) \in I$, nên $c \notin h^*(G')$. Vậy $h^*(G') = F$.

Ngược lại, giả sử điều kiện đúng, và cho $a, b \in L$. Giả sử $h(a) \to h(b) \not\le h(a \to b)$. Theo nhận xét sau @thm:mdi-prime-ideal, có một lọc nguyên tố $G$ của $M$ chứa $h(a) \to h(b)$ và không chứa $h(a \to b)$. Khi đó $a \to b \notin h^*(G)$. Theo @eq:prd-esakia-down, có một $F \supseteq h^*(G)$ với $a \in F$ và $b \notin F$.

Điều kiện cho một $G' \supseteq G$ với $h^*(G') = F$. Vậy $h(a) \in G'$ và $h(b) \notin G'$, trong khi $h(a) \to h(b) \in G \subseteq G'$. Khi đó $G'$ chứa $h(a) \wedge (h(a) \to h(b))$, phần tử này nằm dưới $h(b)$. Điều đó sai, nên $h(a \to b) = h(a) \to h(b)$.
:::

::: example ex:prd-not-esakia (Một không gian Priestley không thỏa mãn điều kiện)
Cho $X = \{x_0, x_1, x_2, \dots\} \cup \{x_\infty, t\}$. Cho $\{x_0, x_1, \dots, x_\infty\}$ tôpô của $\mathbb{N}^*$ trong Chương 3, với $x_\infty$ là điểm ở vô cực. Cho $t$ là một điểm cô lập. Quan hệ thứ tự ngặt duy nhất là $x_\infty < t$, và @fig:prd-not-esakia vẽ không gian này.

Đây là một không gian Priestley. Tập $\{t\}$ là một tập trên vừa mở vừa đóng, và mỗi tập $\{x_n\}$ cũng vậy. Với mỗi $n$, tập $X \setminus \{x_n\}$ cũng là một tập trên vừa mở vừa đóng. Các tập này tách $x$ khỏi $y$ mỗi khi $x \not\le y$.

Tập $K = \{t\}$ vừa mở vừa đóng, nhưng $\mathord{\downarrow} K = \{x_\infty, t\}$ không mở. Vì $X$ là không gian đối ngẫu của $\operatorname{ClopUp} X$ (@thm:prd-recover), phần 1 cho thấy $\operatorname{ClopUp} X$ không phải là một đại số Heyting. Thật vậy, phần tử còn thiếu là $\{t\} \to \varnothing$, tập trên vừa mở vừa đóng lớn nhất rời nhau với $\{t\}$. Các tập trên vừa mở vừa đóng không chứa $t$ là các tập hữu hạn gồm các điểm $x_n$, và không có tập lớn nhất trong số đó.

Trái lại, xích $C$ của @ex:prd-omega-dual là một đại số Heyting, với $a \to b = 1$ khi $a \le b$ và $a \to b = b$ trong trường hợp còn lại. F2 dùng cùng công thức này trên xích $0 < \tfrac{1}{2} < 1$ để chứng minh rằng luật Peirce cần đến quy tắc RAA (@prop:psc-peirce-not-intuitionistic). Trong $X(C)$, mỗi tập vừa mở vừa đóng khác rỗng $K$ chứa ít nhất một điểm $\mathord{\uparrow} k$, vì $\{\mathord{\uparrow} \omega\}$ không mở. Với $k$ nhỏ nhất như thế, $\mathord{\downarrow} K = \{\mathord{\uparrow} m : m \ge k\} \cup \{\mathord{\uparrow} \omega\}$. Phần bù của nó là một tập hữu hạn các điểm cô lập, nên nó vừa mở vừa đóng, đúng như phần 1 dự đoán.
:::

::: figure fig:prd-not-esakia {fig=a14-prd-not-esakia width=0.75}
Không gian của @ex:prd-not-esakia. Các điểm $x_n$ hội tụ về $x_\infty$, và đoạn thẳng từ $x_\infty$ lên $t$ là quan hệ ngặt duy nhất. Với tập vừa mở vừa đóng $K = \{t\}$, tập được viền quanh $\mathord{\downarrow} K$ không mở.
:::

Gehrke và van Gool chứng minh @thm:prd-esakia từ đối ngẫu Priestley [@gehrkevangool2024, Propositions 4.71 and 4.72]. Các không gian đối ngẫu của họ mang thứ tự đảo ngược, nên các điều kiện của họ được viết là $\mathord{\uparrow} K$ và $x' \le x$ [@gehrkevangool2024, Definition 4.73]. Quan hệ $x' \le x$ của họ là $G' \supseteq G$ theo thứ tự bao hàm. Họ chứng minh rằng các đại số Heyting tương đương đối ngẫu với các không gian của phần 1 cùng với các ánh xạ của phần 2. Họ viết rằng đối ngẫu này ban đầu là của Esakia, vào năm 1974 [@gehrkevangool2024, Section 4.6 and Theorem 4.74].

::: check chk:prd-heyting

1. Trong các tập dưới của xích $0 < 1 < 2$, tìm $\{0, 1\} \to \{0\}$.
2. Trong các tập mở của $\mathbb{R}$, tìm $U \to \varnothing$ với $U = (0, \infty)$.
:::
