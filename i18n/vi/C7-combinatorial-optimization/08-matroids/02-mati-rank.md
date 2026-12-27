---
title: "Hạng và mạch"
source: content/C7-combinatorial-optimization/08-matroids/02-mati-rank.md
source_hash: "cc1610b7"
translator: agent
reviewed_by: ""
---

Lấy các cạnh $c, f, g, i, h$ của đồ thị mở đầu. Ta có thể giữ lại bao nhiêu cạnh mà không có chu trình? Các cạnh $f, g, i$ tạo thành tam giác 3, 5, 6, và hai cạnh kia gắn vào tam giác này. Vậy ta giữ được bốn cạnh. Nói chung, một tập cạnh $S$ chia $n$ đỉnh thành một số thành phần, và số cạnh của một rừng lớn nhất trong $S$ bằng $n$ trừ đi số thành phần này (@prop:tree-forest-edges). Với $S = \{c, f, g, h, i\}$, các thành phần là $\{1, 3, 4, 5, 6\}$ và $\{2\}$, và $6 - 2 = 4$. Mỗi matroid đều có một số như vậy.

## Hàm hạng

Cho $M = (E, \mathcal{I})$ là một matroid. Ta viết $S + e$ thay cho $S \cup \{e\}$ và $S - e$ thay cho $S \setminus \{e\}$. D12 đã chứng minh rằng mọi tập con độc lập tối đại của một tập $S$ có cùng kích thước (ở sau @def:grd-matroid-base). Khi xem số này là một hàm của $S$, ta đặt tên cho nó.

::: definition def:mati-rank (Hàm hạng)
**Hàm hạng của một matroid** $M$ trên $E$ gán cho mỗi tập $S \subseteq E$ kích thước lớn nhất $r(S)$ của một tập con độc lập của $S$. Khi có nhiều matroid, ta viết $r_M$, hoặc $r_1$ và $r_2$. Hạng của $M$ là $r(E)$.
:::

Vậy một tập $S$ độc lập khi và chỉ khi $r(S) = \lvert S \rvert$. Trong matroid của một đồ thị có $n$ đỉnh, $r(S) = n - c(S)$, trong đó $c(S)$ là số thành phần của đồ thị $(V, S)$. Trong matroid của các cột của một ma trận, $r(S)$ là hạng của ma trận gồm các cột này.

Ta dùng nhiều lần một hệ quả của việc các kích thước bằng nhau: *mỗi tập con độc lập của $S$ có thể mở rộng bên trong $S$ thành một tập độc lập có $r(S)$ phần tử*. Chỉ cần thêm các phần tử của $S$ cho đến khi không thêm được nữa.

::: lemma lem:mati-no-gain (Không tăng) {lean="none: không có trong Mathlib ở dạng này"}
Cho $S, T \subseteq E$ sao cho $r(S + e) = r(S)$ với mỗi $e \in T$. Khi đó $r(S \cup T) = r(S)$.
:::

::: proof
Gọi $K$ là một tập con độc lập tối đại của $S$. Với $e \in T \setminus S$, tập $K + e$ phụ thuộc, vì $r(S + e) = \lvert K \rvert$. Vậy $K$ cũng tối đại trong $S \cup T$.
:::

::: theorem thm:mati-rank-axioms (Các tiên đề của hạng) {lean="none: Mathlib có tiên đề thứ ba dưới tên Matroid.eRk_inter_add_eRk_union_le"}
Cho $E$ là một tập hữu hạn, và cho $r$ là một hàm từ các tập con của $E$ đến các số nguyên. Khi đó $r$ là hàm hạng của một matroid trên $E$ khi và chỉ khi với mọi $S, T \subseteq E$:

1. $0 \le r(S) \le \lvert S \rvert$;
2. nếu $S \subseteq T$, thì $r(S) \le r(T)$;
3. $r(S \cup T) + r(S \cap T) \le r(S) + r(T)$.

Matroid này là duy nhất. Các tập độc lập của nó là các tập $S$ có $r(S) = \lvert S \rvert$.
:::

::: proof
Gọi $r$ là hàm hạng của một matroid. Hai tính chất đầu thấy ngay từ định nghĩa. Với tính chất thứ ba, gọi $K$ là một tập con độc lập tối đại của $S \cap T$, và mở rộng nó thành một tập con độc lập $B$ của $S \cup T$ có $r(S \cup T)$ phần tử. Khi đó $B \cap S \cap T = K$, vì $K$ tối đại. Các tập $B \cap S$ và $B \cap T$ độc lập, và hợp của chúng là $B$. Vậy
$$ r(S) + r(T) \ge \lvert B \cap S \rvert + \lvert B \cap T \rvert = \lvert B \rvert + \lvert B \cap S \cap T \rvert = r(S \cup T) + r(S \cap T) . $$
Ta cũng đã thấy rằng các tập độc lập là các tập có $r(S) = \lvert S \rvert$. Vậy matroid có hàm hạng này là duy nhất. Chiều ngược lại, tức là ba tính chất này cho một matroid, là @exr:mati-rank-to-independent. Trước đó, ta chỉ dùng chiều được chứng minh ở đây.
:::

Một hàm có tính chất thứ ba được gọi là *dưới môđun* (submodular). Dấu bằng có thể xảy ra, và bất đẳng thức ngặt cũng vậy. Trong đồ thị mở đầu, lấy $S = \{b, c\}$ và $T = \{b, h\}$. Khi đó $r(S \cup T) + r(S \cap T) = 2 + 1$ và $r(S) + r(T) = 2 + 2$, vì $b, c, h$ tạo thành một chu trình. Gộp hai tập này lại cũng không được thêm gì mới.

::: pitfall pit:mati-maximal (Với hai matroid, tối đại không phải là lớn nhất)
Trong một matroid, mỗi tập con độc lập tối đại của $S$ là một tập con độc lập lớn nhất. Với hai matroid, điều này sai. Tập $\{a, b, c, d\}$ của Mục 8.1 là một tập độc lập chung tối đại, và $\{c, e, f, g, h\}$ thì lớn hơn.
:::

## Mạch

::: definition def:mati-circuit (Mạch)
Một **mạch của matroid** (circuit) là một tập phụ thuộc $C$ sao cho $C - e$ độc lập với mỗi $e \in C$. Một phần tử $e$ là một *phần tử khuyên* (loop) nếu $\{e\}$ là một mạch. Hai phần tử $e \neq f$ không phải là phần tử khuyên thì *song song* nếu $\{e, f\}$ là một mạch.
:::

Mỗi tập phụ thuộc chứa một mạch: hãy bỏ dần các phần tử chừng nào tập còn phụ thuộc. Trong matroid của một đồ thị, các mạch là các tập cạnh của các chu trình. Một khuyên của đồ thị là một chu trình có một cạnh, và hai cạnh song song tạo thành một chu trình có hai cạnh. Các tên gọi trên bắt nguồn từ đây.

Một cây thêm một cạnh có đúng một chu trình, và ta có thể bỏ bất kỳ cạnh nào của chu trình này (@prop:tree-exchange). Điều tương tự đúng trong mỗi matroid. Thuật toán cho hai matroid dựa trên bổ đề sau.

::: lemma lem:mati-unique-circuit (Một mạch mới) {lean="none: Mathlib có mạch duy nhất này dưới tên Matroid.fundCircuit"}
Giả sử $I$ độc lập và $I + e$ phụ thuộc. Khi đó $I + e$ chứa đúng một mạch $C$. Mạch này chứa $e$. Với $y \in I$, tập $I - y + e$ độc lập khi và chỉ khi $y \in C$.
:::

::: proof
Vì $I + e$ phụ thuộc, nó chứa một mạch. Gọi $C$ là một mạch bất kỳ trong $I + e$. Nó không phải là tập con của $I$, nên $e \in C$.

Lấy $y \in I$, và giả sử $I - y + e$ độc lập. Khi đó $C \not\subseteq I - y + e$, nên $y \in C$. Ngược lại, giả sử $y \in C$ và $y \neq e$. Tập $C - y$ độc lập. Mở rộng nó bên trong $I + e$ thành một tập độc lập $J$ có $r(I + e) = \lvert I \rvert$ phần tử. Phần tử $y$ không nằm trong $J$, vì nếu nằm trong $J$ thì $C \subseteq J$. Vậy $J = I + e - y$, và tập này độc lập.

Vậy $C$ gồm $e$ và mọi $y \in I$ sao cho $I - y + e$ độc lập. Mô tả này không phụ thuộc vào cách chọn $C$, nên chỉ có một mạch.
:::

Nếu $e$ là một phần tử khuyên, thì $C = \{e\}$, và không thể trao đổi gì.

## Bốn loại matroid

@fig:mati-rank cho thấy một matroid thuộc mỗi loại mà ta dùng, cùng với một mạch.

::: figure fig:mati-rank {fig=c7-mati-rank width=0.98}
Bốn matroid, và trong mỗi matroid có một mạch được tô màu. (a) Các cạnh của một đồ thị: một chu trình. (b) Các vectơ trong mặt phẳng: ba vectơ, trong đó không có hai vectơ nào song song. (c) Một phân hoạch của năm phần tử thành hai lớp với các giới hạn 2 và 1: ba phần tử của lớp thứ nhất. (d) Một đồ thị hai phía: các đỉnh 1, 2, 3 chỉ có hai đỉnh kề, và với hai đỉnh bất kỳ trong ba đỉnh đó, có một cặp ghép phủ cả hai.
:::

*Đồ thị* và *vectơ* thì ta đã biết từ D12. Với các vectơ, tiên đề trao đổi là bổ đề trao đổi của A1 (@thm:exchange). Các màu của Mục 8.1 cho loại thứ ba.

::: definition def:mati-partition (Matroid phân hoạch)
Cho $E$ là hợp của các tập rời nhau $E_1, \dots, E_k$, và cho $d_1, \dots, d_k \ge 0$ là các số nguyên. **Matroid phân hoạch** với các lớp và các giới hạn này có các tập độc lập
$$ \mathcal{I} = \{ I \subseteq E : \lvert I \cap E_i \rvert \le d_i \ \text{ với } i = 1, \dots, k \} . $$
:::

Đây là một matroid. Hai tiên đề đầu là rõ ràng. Nếu $I, J \in \mathcal{I}$ và $\lvert I \rvert < \lvert J \rvert$, thì có một lớp với $\lvert I \cap E_i \rvert < \lvert J \cap E_i \rvert \le d_i$, và có thể thêm vào $I$ một phần tử của $J \setminus I$ trong lớp này. Hạng là
$$ r(S) = \sum_{i=1}^{k} \min \{ \lvert S \cap E_i \rvert, \, d_i \} . $$ {#eq:mati-partition-rank}
Các mạch là các tập gồm $d_i + 1$ phần tử của cùng một lớp $E_i$. Khi mọi giới hạn bằng 1, $r(S)$ là số lớp có phần tử trong $S$. Với các cạnh có màu, đó là số màu trong $S$.

*Cặp ghép.* Cho $G$ là một đồ thị hai phía với hai phía $X$ và $Y$. Ta gọi một tập $I \subseteq X$ là độc lập nếu có một cặp ghép phủ mọi đỉnh của $I$. Các tập này tạo thành một matroid trên $X$, gọi là [matroid ngang]{.idx} (transversal matroid) của $G$. Ở đây tiên đề trao đổi không hiển nhiên. Ta chứng minh nó trong @exr:mati-transversal bằng các hợp của Mục 8.7, và trước đó ta không dùng nó. Theo định lý Hall (@thm:hall), một mạch là một tập $C \subseteq X$ có ít hơn $\lvert C \rvert$ đỉnh kề và không có tập con thực sự nào như vậy.

::: example ex:mati-ranks (Hai hạng của cùng một tập)
Lấy đồ thị mở đầu với các cạnh $d, f, g, i$ có màu 4, và gọi $r_1$ là hạng đối với đồ thị, $r_2$ là hạng đối với các màu. Với $S = \{a, b, c, e, h\}$, đồ thị có các thành phần $\{1, 2, 4, 5\}$, $\{3\}$, $\{6\}$, nên $r_1(S) = 6 - 3 = 3$. Các màu trong $S$ là 1, 2, 3, 5, nên $r_2(S) = 4$. Với phần còn lại $T = \{d, f, g, i\}$, ta được $r_1(T) = 3$, vì $f, g, i$ tạo thành một chu trình, và $r_2(T) = 1$. Tập $T$ có mạch $\{f, g, i\}$ trong matroid thứ nhất. Trong matroid thứ hai, mỗi cặp phần tử của nó là một mạch.
:::

::: check chk:mati-rank
1. Hàm hạng của matroid đều $U_{k,n}$ là gì, và các mạch của nó là gì?
2. Trong đồ thị mở đầu, lấy $I = \{a, b, c, d\}$. Tìm mạch trong $I + f$, và mọi tập $I - y + f$ là rừng.
3. Giả sử $r(S + e) = r(S)$. Chứng minh rằng $r(T + e) = r(T)$ với mỗi $T \supseteq S$.
4. Một matroid trên $E$ không có mạch nào. Đó là matroid nào?
:::
