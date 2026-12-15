---
title: Hợp, giao và hiệu
source: content/F1-proofs/04-sets/03-set-operations.md
source_hash: "f889e586"
translator: agent
reviewed_by: ""
---

Từ hai tập hợp ta có thể tạo ra các tập hợp mới, giống như ta tạo ra các số mới từ hai số bằng phép cộng và phép nhân. Lấy lại các ước của 12 và của 18 từ @fig:sets-opening:
$$ A = \{1, 2, 3, 4, 6, 12\}, \qquad B = \{1, 2, 3, 6, 9, 18\} . $$
Ta có thể gom các số thuộc ít nhất một trong hai tập, các số thuộc cả hai tập, hoặc các số thuộc $A$ nhưng không thuộc $B$. Mỗi tập trong ba tập mới này ứng với một phép nối của Chương 1: “hoặc”, “và”, và “và không”.

::: definition def:union (Hợp)
**Hợp** của hai tập hợp $A$ và $B$ là tập hợp các đối tượng thuộc $A$ hoặc thuộc $B$:
$$ A \cup B = \{x \mid x \in A \text{ hoặc } x \in B\} . $$
:::

::: definition def:intersection (Giao)
**Giao** của hai tập hợp $A$ và $B$ là tập hợp các đối tượng thuộc cả $A$ lẫn $B$:
$$ A \cap B = \{x \mid x \in A \text{ và } x \in B\} . $$
Hai tập hợp là **rời nhau** khi chúng không có phần tử chung nào, nghĩa là khi $A \cap B = \varnothing$.
:::

::: definition def:set-difference (Hiệu)
**Hiệu** của hai tập hợp $A$ và $B$ là tập hợp các phần tử của $A$ không thuộc $B$:
$$ A \setminus B = \{x \in A \mid x \notin B\} . $$
:::

Hãy đọc $A \cup B$ là “$A$ hợp $B$”, $A \cap B$ là “$A$ giao $B$”, và $A \setminus B$ là “$A$ trừ $B$”. Với các ước của 12 và 18,
$$ A \cup B = \{1, 2, 3, 4, 6, 9, 12, 18\}, \quad A \cap B = \{1, 2, 3, 6\}, \quad A \setminus B = \{4, 12\}, \quad B \setminus A = \{9, 18\} . $$
Tập $A \setminus B$ không phải là tập $B \setminus A$, nên thứ tự của hai tập hợp có ý nghĩa đối với hiệu. Thứ tự không có ý nghĩa đối với hợp và giao: $A \cup B = B \cup A$ và $A \cap B = B \cap A$.

::: pitfall pit:sets-inclusive-or
Trong toán học, “hoặc” luôn bao gồm cả trường hợp “cả hai”. Vậy $A \cup B$ chứa các phần tử của $A \cap B$: trong ví dụ trên, 6 thuộc $A \cup B$, và nó chỉ được liệt kê một lần. Trong lời nói hằng ngày, câu hỏi “trà hay cà phê?” thường có nghĩa là “một trong hai thứ, không phải cả hai”. Toán học chỉ dùng nghĩa loại trừ này khi nói rõ ra, như trong cụm “đúng một trong”.
:::

::: example ex:sets-interval-operations (Các phép toán trên khoảng)
Cho $I = [0, 2]$ và $J = [1, 3]$. Một số $x$ nằm trong $I \cup J$ khi $0 \leq x \leq 2$ hoặc $1 \leq x \leq 3$, và điều này xảy ra khi và chỉ khi $0 \leq x \leq 3$. Vậy $I \cup J = [0, 3]$. Tương tự, $I \cap J = [1, 2]$, $I \setminus J = [0, 1)$ và $J \setminus I = (2, 3]$. Trong $I \setminus J$, đầu mút 1 bị bỏ ra, vì $1 \in J$. Các khoảng $[0, 1)$ và $[1, 2]$ rời nhau, và hợp của chúng là $[0, 2]$.
:::

## Biểu đồ Venn và phần bù

Trong nhiều bài toán, mọi tập hợp đều là tập con của một tập hợp cố định. Trong một bài toán về số nguyên, tập này là $\mathbb{Z}$, và trong một bài toán về các điểm của mặt phẳng, nó là mặt phẳng. Ta gọi tập cố định này là tập vũ trụ, và ký hiệu nó là $U$.

::: definition def:complement (Phần bù)
Cho $U$ là một tập hợp, **tập vũ trụ** của bài toán, và cho $A \subseteq U$. **Phần bù** của $A$ là tập hợp các phần tử của $U$ không thuộc $A$:
$$ A^{c} = U \setminus A = \{x \in U \mid x \notin A\} . $$
:::

::: lean def:complement
:::

Một biểu đồ Venn vẽ $U$ là một hình chữ nhật và các tập hợp là các hình tròn bên trong nó. Một điểm của hình vẽ đại diện cho một phần tử có thể có, và một miền được tô đậm đại diện cho tập hợp mà ta tạo ra. @fig:venn-two vẽ bốn phép toán.

::: figure fig:venn-two {fig=f1-venn-two width=1.0}
Các phép toán trên hai tập hợp $A$ và $B$ trong một tập vũ trụ $U$. (a) Hợp. (b) Giao. (c) Hiệu $A \setminus B$: phần của $A$ nằm ngoài $B$. (d) Phần bù của $A$: phần của $U$ nằm ngoài $A$.
:::

Phần bù phụ thuộc vào tập vũ trụ. Với $U = \mathbb{Z}$, phần bù của $\mathbb{N}$ là tập các số nguyên âm $\{-1, -2, -3, \dots\}$. Với $U = \mathbb{R}$, phần bù của $\mathbb{N}$ còn chứa $\tfrac12$, $\pi$ và mọi số thực khác không phải là số tự nhiên. Vậy ta luôn nói rõ $U$ là gì. Hai tính chất đúng với mỗi $A \subseteq U$: $(A^{c})^{c} = A$, vì “không phải không thuộc $A$” nghĩa là “thuộc $A$”, và $A \setminus B = A \cap B^{c}$ khi $B \subseteq U$ nữa.

## Ba tập hợp

Với ba tập hợp $A$, $B$ và $C$, mỗi phần tử của $U$ có tám khả năng: thuộc $A$ hoặc không, thuộc $B$ hoặc không, thuộc $C$ hoặc không, và $2 \cdot 2 \cdot 2 = 8$. Một biểu đồ Venn gồm ba hình tròn chia $U$ thành tám miền, mỗi miền ứng với một khả năng, như @fig:venn-three cho thấy. Mỗi tập hợp mà ta dựng từ $A$, $B$ và $C$ bằng các phép toán là hợp của một số miền trong tám miền đó.

::: figure fig:venn-three {fig=f1-venn-three width=0.5}
Ba tập hợp trong một tập vũ trụ $U$ chia nó thành tám miền: các miền 1, 2, 3 nằm trong đúng một tập, các miền 4, 5, 6 nằm trong đúng hai tập, miền 7 nằm trong cả ba tập (được tô đậm), và miền 8 không nằm trong tập nào.
:::

Chẳng hạn, $A \cap B$ gồm các miền 4 và 7, và $(A \cap B) \setminus C$ là miền 4. Tập hợp $A \cup B \cup C$ gồm các miền từ 1 đến 7, và phần bù của nó là miền 8. Ở đây ta viết $A \cup B \cup C$ mà không có dấu ngoặc. Mục tiếp theo chỉ ra rằng $(A \cup B) \cup C = A \cup (B \cup C)$, nên dấu ngoặc không quan trọng.

::: check chk:sets-operations
1. Cho $U = \{1, 2, \dots, 10\}$, $A = \{1, 2, 3, 4, 5\}$ và $B = \{2, 4, 6, 8, 10\}$. Tìm $A \cup B$, $A \cap B$, $A \setminus B$, $B \setminus A$ và $A^{c}$.
2. Tìm $(0, 5) \cap [3, 8)$ và $(0, 5) \setminus [3, 8)$.
3. Những miền nào của @fig:venn-three tạo thành $A \setminus (B \cup C)$? Những miền nào tạo thành $(A \cup B) \cap C$?
:::
