---
title: "Các lát cắt lồng nhau"
source: content/G17-geometric-group-theory/05-ends-of-groups/06-gend-nested.md
source_hash: "c023f13a"
translator: agent
reviewed_by: ""
---

Hai lát cắt hẹp có thể cắt nhau, như hai đường thẳng trên một tờ giấy. Ta muốn có một họ các lát cắt không cắt nhau.

::: definition def:gend-nested (Các lát cắt lồng nhau)
Cho $A$ và $B$ là các lát cắt. Bốn tập $A \cap B$, $A \cap B^*$, $A^* \cap B$ và $A^* \cap B^*$ là các *góc* của $A$ và $B$. Hai góc $A \cap B$ và $A^* \cap B^*$ là *đối nhau*, và hai góc còn lại cũng vậy. Ta nói $A$ và $B$ là **các lát cắt lồng nhau** nếu ít nhất một góc rỗng. Nếu không, chúng *cắt nhau*.
:::

Vậy $A$ và $B$ lồng nhau khi và chỉ khi một trong các bao hàm $A \subseteq B$, $A \subseteq B^*$, $A^* \subseteq B$ và $A^* \subseteq B^*$ đúng. Một góc hữu hạn thì chưa đủ. Các phần bù có cùng bốn góc đó. @fig:gend-corners cho thấy các cạnh giữa các góc.

::: figure fig:gend-corners {fig=g17-gend-corners width=0.95}
Bên trái: hai lát cắt $A$ và $B$ và các cạnh giữa bốn góc của chúng. Các cạnh từ $1$ đến $4$ nối các góc kề nhau và được tính một lần ở mỗi vế của @eq:gend-corners. Cạnh $5$ giữa các góc $A \cap B$ và $A^* \cap B^*$ được tính hai lần ở mỗi vế. Cạnh $6$ giữa hai góc còn lại chỉ được tính ở vế phải. Bên phải: hai góc đối nhau $A \cap B$ và $A^* \cap B^*$ không cắt nhau.
:::

::: lemma lem:gend-corners (Các góc)
1. Nếu $A$ và $B$ là các tập đỉnh có biên hữu hạn, thì
$$ |\partial(A \cap B)| + |\partial(A \cup B)| \leq |\partial A| + |\partial B| , $$ {#eq:gend-corners}
và hiệu của hai vế bằng hai lần số các cạnh giữa $A \cap B^*$ và $A^* \cap B$.
2. Nếu $A$ và $B$ là các lát cắt hẹp, thì có một cặp góc đối nhau mà cả hai đều vô hạn. Hai góc của mỗi cặp như vậy là các lát cắt hẹp.
:::

::: proof
*Phần 1.* Tập $A \cup B$ là phần bù của $A^* \cap B^*$. Vậy vế trái đếm các cạnh rời góc $A \cap B$ và các cạnh rời góc $A^* \cap B^*$. Một cạnh nằm bên trong một góc không được tính ở vế nào. Một cạnh giữa hai góc kề nhau, chẳng hạn $A \cap B$ và $A \cap B^*$, nằm trong đúng một trong hai tập $\partial A$ và $\partial B$, và nó rời đúng một trong hai góc $A \cap B$ và $A^* \cap B^*$. Vậy nó được tính một lần ở cả hai vế. Một cạnh giữa $A \cap B$ và $A^* \cap B^*$ được tính hai lần ở vế trái và hai lần ở vế phải. Một cạnh giữa $A \cap B^*$ và $A^* \cap B$ không được tính ở vế trái và được tính hai lần ở vế phải.

*Phần 2.* Nếu cả bốn góc đều vô hạn, thì có hai cặp như vậy. Giả sử có một góc hữu hạn. Ta có thể thay $A$ hoặc $B$ bằng phần bù của nó, nên cho $A \cap B$ hữu hạn. Khi đó $A \cap B^*$ vô hạn, vì $A$ vô hạn, và $A^* \cap B$ vô hạn, vì $B$ vô hạn. Hai góc này đối nhau.

Bây giờ cho $C$ và $D$ là hai góc đối nhau đều vô hạn. Sau khi thay $B$ bằng $B^*$, nếu cần, ta có $C = A \cap B$ và $D = A^* \cap B^*$. Phần bù của $C$ chứa $D$, nên $C$ là một lát cắt, và tương tự $D$ là một lát cắt. Vậy $|\partial C| \geq k$ và $|\partial D| \geq k$. Theo phần 1 ta có $|\partial C| + |\partial D| \leq 2k$. Vậy cả hai số đều bằng $k$.
:::

Nếu hai lát cắt hẹp cắt nhau, thì ta có thể thay chúng bằng hai góc đối nhau, và hai góc này rời nhau. Để thấy rằng việc này đưa ta tiến lên, ta đếm số lần cắt nhau. Với một lát cắt hẹp $A$, gọi $m(A)$ là số các lát cắt hẹp cắt nhau với $A$.

::: theorem thm:gend-nested (Các lát cắt hẹp với số lần cắt nhau nhỏ nhất)
Cho $X$ là một đồ thị hữu hạn địa phương có ít nhất hai đầu.

1. Số $m(A)$ hữu hạn với mỗi lát cắt hẹp $A$.
2. Gọi $\mathcal{M}$ là tập các lát cắt hẹp $A$ có $m(A)$ nhỏ nhất có thể. Hai lát cắt bất kỳ trong $\mathcal{M}$ lồng nhau.
3. Nếu $A \in \mathcal{M}$, thì $A^* \in \mathcal{M}$, và $gA \in \mathcal{M}$ với mỗi tự đẳng cấu $g$ của $X$.
:::

::: proof
*Phần 1.* Chọn một tập đỉnh hữu hạn $K$ liên thông và chứa các đầu mút của mọi cạnh của $\partial A$. Cho $B$ là một lát cắt hẹp cắt nhau với $A$. Ta khẳng định rằng $\partial B$ chứa một cạnh giữa hai đỉnh của $K$. Nếu không, thì $K$ nằm trong $B$ hoặc trong $B^*$, vì $K$ liên thông. Cho $K \subseteq B$. Trường hợp kia cũng như vậy khi đổi vai trò của $B$ và $B^*$. Theo @prop:gend-connected-sides, tập $B^*$ liên thông, và nó không chứa đầu mút nào của một cạnh của $\partial A$. Vậy $B^*$ nằm trong $A$ hoặc trong $A^*$. Khi đó có một góc rỗng, và $A$ và $B$ không cắt nhau. Điều này chứng minh khẳng định. Chỉ có hữu hạn cạnh giữa các đỉnh của $K$, và theo @lem:gend-finitely-many, mỗi cạnh đó nằm trong $\partial B$ chỉ với hữu hạn lát cắt hẹp $B$.

*Phần 2.* Giả sử $A, B \in \mathcal{M}$ cắt nhau. Theo @lem:gend-corners có hai góc đối nhau là các lát cắt hẹp. Sau khi thay $B$ bằng $B^*$, nếu cần, đó là $C = A \cap B$ và $D = A^* \cap B^*$. Ta so sánh số lần cắt nhau với từng lát cắt hẹp $E$.

- *Nếu $E$ cắt $C$ hoặc $D$, thì nó cắt $A$ hoặc $B$.* Cho $E$ lồng nhau với $A$ và với $B$. Nếu $E$ hoặc $E^*$ nằm trong $A^*$ hoặc trong $B^*$, thì nó rời với $C$, và $E$ và $C$ lồng nhau. Nếu không, một trong hai tập $E, E^*$ nằm trong $A$, và một trong hai tập đó nằm trong $B$. Nếu đó là cùng một tập, thì nó nằm trong $C$. Nếu đó là hai tập khác nhau, chẳng hạn $E \subseteq A$ và $E^* \subseteq B$, thì $A^* \subseteq E^* \subseteq B$. Khi đó $D = \emptyset$, và điều này sai. Vậy $E$ và $C$ lồng nhau. Cùng lập luận với $A^*, B^*$ thay cho $A, B$ cho thấy $E$ và $D$ lồng nhau.
- *Nếu $E$ cắt cả $C$ và $D$, thì nó cắt cả $A$ và $B$.* Cho $E$ lồng nhau với $A$. Nếu $E$ hoặc $E^*$ nằm trong $A$, thì nó rời với $D$. Nếu $E$ hoặc $E^*$ nằm trong $A^*$, thì nó rời với $C$. Vậy $E$ không cắt cả hai. Điều tương tự đúng với $B$.

Vậy số lát cắt mà mỗi $E$ cắt trong cặp $C, D$ không lớn hơn số đó trong cặp $A, B$. Lát cắt $E = A$ cắt $B$, và nó lồng nhau với $C \subseteq A$ và với $D \subseteq A^*$. Vậy với $E = A$, số này nhỏ hơn ngặt. Mọi số này đều hữu hạn theo phần 1, và do đó ta có
$$ m(C) + m(D) < m(A) + m(B) . $$ {#eq:gend-crossings}
Một trong hai số $m(C), m(D)$ nhỏ hơn giá trị nhỏ nhất $m(A) = m(B)$, một mâu thuẫn.

*Phần 3.* Các lát cắt $A$ và $A^*$ có cùng các góc với mỗi $B$, nên $m(A^*) = m(A)$. Một tự đẳng cấu đưa các lát cắt hẹp đến các lát cắt hẹp, và đưa hai lát cắt cắt nhau đến hai lát cắt cắt nhau.
:::

Trong các đồ thị của @ex:gend-narrow, không có hai lát cắt hẹp nào cắt nhau, nên $\mathcal{M}$ gồm mọi lát cắt hẹp. Trong ví dụ tiếp theo có những lát cắt cắt nhau.

::: example ex:gend-crossing (Các lát cắt hẹp cắt nhau)
Thay mỗi cạnh của đường thẳng $\mathbb{Z}$ bằng một hình vuông: các đỉnh là $v_n$, $a_n$ và $b_n$ với $n \in \mathbb{Z}$, và $v_n$ và $v_{n+1}$ được nối bởi hai đường đi qua $a_n$ và qua $b_n$. Một lát cắt phải làm đứt cả hai đường đi của một hình vuông nào đó, nên $k = 2$. Trong mỗi hình vuông có bốn cách chọn một cạnh từ mỗi đường đi. Vậy đồ thị có bốn cặp $A, A^*$ các lát cắt hẹp cho mỗi hình vuông. Ta gọi tên một lát cắt như vậy theo vị trí của hai cạnh của nó. Chẳng hạn $(1, 2)$ chỉ cạnh thứ nhất trên đường đi qua $a_n$ và cạnh thứ hai trên đường đi qua $b_n$. Khi đó $(1, 2)$ và $(2, 1)$ cắt nhau. Các góc của chúng cho $(1, 1)$ và $(2, 2)$, và hai lát cắt này lồng nhau với mọi lát cắt khác. Vậy $m = 2$ với $(1, 2)$ và $(2, 1)$, vì cả lát cắt lẫn phần bù của nó đều được tính, và $m = 0$ với $(1, 1)$ và $(2, 2)$. Tập $\mathcal{M}$ gồm các lát cắt có hai cạnh gặp nhau tại một đỉnh $v_n$.
:::

::: check chk:gend-nested
1. Chứng tỏ rằng $\{ x \geq 0 \} \cup \{ -3 \}$ và $\{ x \geq -1 \}$ là các lát cắt của $\mathbb{Z}$ cắt nhau. Những góc nào hữu hạn?
2. Cho $A \subseteq B$ là các lát cắt. Góc nào rỗng? Trong @eq:gend-corners có dấu bằng không?
3. Chứng minh của phần 1 dùng ở đâu việc $B$ hẹp, chứ không chỉ là một lát cắt?
:::
