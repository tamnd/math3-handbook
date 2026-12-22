---
title: Thứ tự ngẫu nhiên
source: content/D4-probabilistic-method/01-first-moment/04-fmm-set-pairs.md
source_hash: "64af9722"
translator: agent
reviewed_by: ""
---

Đối tượng ngẫu nhiên không nhất thiết là một cách tô màu. Một thứ tự ngẫu nhiên đều của một tập hữu hạn, tức là một [[permutation|hoán vị]] ngẫu nhiên, có một tính chất đơn giản: thứ tự mà nó cảm sinh trên một tập con cố định bất kỳ cũng là đều. Mục này dùng tính chất đó hai lần, cho một định lý về các cặp tập và cho một [[independent-set|tập độc lập]] trong một đồ thị.

## Các cặp tập

Giả sử ta có các cặp $(A_1, B_1), \dots, (A_h, B_h)$ gồm các tập hữu hạn với $A_i \cap B_i = \emptyset$ với mỗi $i$, và $A_i \cap B_j \ne \emptyset$ với mọi $i \ne j$. Có thể có bao nhiêu cặp khi $|A_i| = a$ và $|B_i| = b$ với mọi $i$? Lấy một tập con $a$ phần tử bất kỳ $A$ của $\{1, \dots, a + b\}$ và phần bù $B$ của nó. $\binom{a+b}{a}$ cặp này thỏa mãn điều kiện, vì $A_i \cap B_j = \emptyset$ nghĩa là $A_i \subseteq A_j$, mà với các tập cùng kích thước thì điều đó nghĩa là $i = j$. Bollobás đã chứng minh rằng không họ nào làm tốt hơn [@bollobas1965].

::: theorem thm:fmm-set-pairs (Bollobás) {lean="none: the random-permutation proof is long, and Mathlib does not have the theorem"}
Cho $(A_1, B_1), \dots, (A_h, B_h)$ là các cặp tập hữu hạn với $|A_i| = a$ và $|B_i| = b$ với mọi $i$. Nếu $A_i \cap B_j = \emptyset$ khi và chỉ khi $i = j$, thì
$$
h \le \binom{a + b}{a}.
$$
:::

::: proof
Cho $V$ là hợp của tất cả các tập $A_i$ và $B_i$, và chọn một thứ tự ngẫu nhiên đều của $V$. Cho $E_i$ là biến cố mọi phần tử của $A_i$ đứng trước mọi phần tử của $B_i$ trong thứ tự này.

Thứ tự này cảm sinh một thứ tự đều trên $a + b$ phần tử của $A_i \cup B_i$, các phần tử này phân biệt vì $A_i \cap B_i = \emptyset$. Trong $(a + b)!$ thứ tự của các phần tử này, có $a! \, b!$ thứ tự đặt $A_i$ lên trước. Vậy
$$
\mathbb{P}(E_i) = \frac{a! \, b!}{(a + b)!} = \binom{a + b}{a}^{-1}.
$$
Tiếp theo, các biến cố $E_i$ rời nhau. Cho $i \ne j$, và chọn $x \in A_i \cap B_j$ và $y \in A_j \cap B_i$. Nếu $E_i$ xảy ra, thì $x \in A_i$ đứng trước $y \in B_i$. Nếu $E_j$ xảy ra, thì $y \in A_j$ đứng trước $x \in B_j$. Hai điều này không thể cùng xảy ra.

Cho $X$ là số biến cố $E_i$ xảy ra. Khi đó $X \le 1$ với mọi kết cục, nên $\mathbb{E} X \le 1$. Theo @eq:fmm-mean-count,
$$
\frac{h}{\binom{a+b}{a}} = \sum_{i=1}^{h} \mathbb{P}(E_i) = \mathbb{E} X \le 1.
$$
:::

Ở đây phương pháp chạy theo chiều ngược lại. Ta biết số đếm nhiều nhất là 1 ở mọi nơi, và khi đó giá trị trung bình chặn số biến cố. @fig:fmm-set-pairs cho thấy ví dụ đạt dấu bằng với $a = 2$ và $b = 1$.

::: figure fig:fmm-set-pairs {fig=d4-fmm-set-pairs width=0.9}
Các cặp $A_i = \{1, 2, 3\} \setminus \{i\}$ và $B_i = \{i\}$ với $i = 1, 2, 3$, và sáu thứ tự của $\{1, 2, 3\}$. Trong mỗi thứ tự, biến cố $E_i$ rằng toàn bộ $A_i$ đứng trước toàn bộ $B_i$ xảy ra với đúng một $i$, là phần tử cuối cùng. Mỗi $E_i$ xảy ra trong 2 trên 6 thứ tự, nên $\mathbb{P}(E_i) = 1/3 = \binom{3}{2}^{-1}$.
:::

Chứng minh không hề dùng việc mọi $A_i$ có cùng một kích thước. Nếu $|A_i| = a_i$ và $|B_i| = b_i$, cùng lập luận đó cho
$$
\sum_{i=1}^{h} \binom{a_i + b_i}{a_i}^{-1} \le 1.
$$ {#eq:fmm-lym}
D7 rút ra các hệ quả cho các họ tập, trong đó có bất đẳng thức LYM và định lý Sperner.

## Tập độc lập nhờ một thứ tự ngẫu nhiên

Cận của Caro và Wei (@thm:tur-caro-wei) nói rằng một đồ thị $G$ có một tập độc lập gồm ít nhất
$$
\sum_{v \in V(G)} \frac{1}{\deg v + 1}
$$
đỉnh, gọi là [[caro-wei-bound|cận Caro-Wei]]. Nó có một chứng minh bằng một thứ tự ngẫu nhiên của các đỉnh.

Chọn một thứ tự ngẫu nhiên đều của $V(G)$, và cho $I$ là tập các đỉnh đứng trước mọi láng giềng của chúng. Với hai đỉnh kề nhau, không thể đỉnh nào cũng đứng trước đỉnh kia, nên $I$ là độc lập. Một đỉnh $v$ thuộc $I$ khi nó đứng đầu trong số $\deg v + 1$ đỉnh của lân cận đóng của nó. Thứ tự trên các đỉnh này là đều, nên $\mathbb{P}(v \in I) = 1/(\deg v + 1)$. Theo @eq:fmm-mean-count,
$$
\mathbb{E}|I| = \sum_{v} \frac{1}{\deg v + 1},
$$
và theo @prop:dp-first-moment, có một thứ tự cho một tập độc lập lớn ít nhất chừng đó.

::: check chk:fmm-set-pairs
1. Trong một thứ tự ngẫu nhiên của $\{1, \dots, 6\}$, xác suất để $1$ và $2$ cùng đứng trước $3$, $4$ và $5$ là bao nhiêu?
2. Kiểm tra điều kiện của @thm:fmm-set-pairs cho ba cặp của @fig:fmm-set-pairs.
3. Cận Caro-Wei cho chu trình $C_5$ là bao nhiêu, và $\alpha(C_5)$ bằng bao nhiêu?
:::
