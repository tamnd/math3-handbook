---
title: Lời giải
source: content/F1-proofs/04-sets/solutions.md
source_hash: "6b48e6e1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sets-elements
1. $\{-2, -1, 0, 1, 2\}$, và $\{0, 1, 4\}$: bình phương của năm số đó là $4, 1, 0, 1, 4$, và một tập hợp chỉ liệt kê mỗi số một lần.
2. Hai, một và hai. Tập hợp $\{\{1, 2\}\}$ có một phần tử, đó là tập hợp $\{1, 2\}$. Tập hợp $\{\varnothing, \{\varnothing\}\}$ có hai phần tử khác nhau $\varnothing$ và $\{\varnothing\}$.
3. Không: các phần tử là $\{1\}$ và $2$, và số 1 không phải là phần tử nào trong hai phần tử đó. Có: $\{1\}$ là một phần tử.
:::

::: answer chk:sets-subsets
1. Đúng, sai, sai, đúng, sai. Tập hợp $\{2\}$ không là tập con của $\{1, \{2\}\}$, vì $2$ không là phần tử của tập này. Khoảng $[0, 1]$ chứa 0, còn $0 \notin (0, 2)$.
2. Cho $n = 4k$ với $k \in \mathbb{Z}$. Khi đó $n = 2(2k)$ với $2k \in \mathbb{Z}$, nên $n$ là số chẵn. Bao hàm là thực sự: $2$ là số chẵn, nhưng $4k = 2$ không có nghiệm nguyên $k$.
3. $\varnothing$, $\{a\}$, $\{b\}$ và $\{a, b\}$.
:::

::: answer chk:sets-operations
1. $A \cup B = \{1, 2, 3, 4, 5, 6, 8, 10\}$, $A \cap B = \{2, 4\}$, $A \setminus B = \{1, 3, 5\}$, $B \setminus A = \{6, 8, 10\}$ và $A^{c} = \{6, 7, 8, 9, 10\}$.
2. $(0, 5) \cap [3, 8) = [3, 5)$ và $(0, 5) \setminus [3, 8) = (0, 3)$.
3. $A \setminus (B \cup C)$ là miền 1. $(A \cup B) \cap C$ gồm các miền 5, 6 và 7.
:::

::: answer chk:sets-laws
1. $B \cap C$ gồm các miền 6 và 7, nên vế trái gồm các miền 1, 4, 5, 6, 7. $A \cup B$ gồm các miền 1, 2, 4, 5, 6, 7 và $A \cup C$ gồm các miền 1, 3, 4, 5, 6, 7. Các miền chung của chúng là 1, 4, 5, 6, 7. Hai vế khớp nhau.
2. Với $x \in U$: $x \in A \setminus B \iff (x \in A \text{ và } x \notin B) \iff (x \in A \text{ và } x \in B^{c}) \iff x \in A \cap B^{c}$.
3. Không. Với $A = B = C = \{1\}$, vế trái là $\{1\} \setminus \varnothing = \{1\}$, còn vế phải là $\varnothing \setminus \{1\} = \varnothing$.
:::

::: answer chk:sets-families
1. Hợp là $\mathbb{N}$, vì mỗi $n$ nằm trong $A_n$. $A_3 \cap A_4 = \{3, 4\} \cap \{4, 5\} = \{4\}$.
2. $\bigcup_{n=1}^{\infty} [0, n] = [0, \infty)$, vì mỗi $x \geq 0$ không vượt quá một số nguyên $n$ nào đó. $\bigcap_{n=1}^{\infty} [0, \tfrac1n] = \{0\}$: số 0 nằm trong mọi khoảng, và mỗi $x > 0$ rời khỏi khoảng ngay khi $\tfrac1n < x$.
3. Các khoảng $[0, \tfrac1n]$ là đóng, nên tất cả đều chứa 0. Các khoảng $(0, \tfrac1n)$ bỏ 0 ra, và mỗi số dương rời khỏi chúng tại một $n$ nào đó.
:::

::: answer chk:sets-power-products
1. $\{a, b\}$, $\{a, c\}$ và $\{b, c\}$. $\mathcal{P}(\{1\})$ có 2 phần tử, nên $\mathcal{P}(\mathcal{P}(\{1\}))$ có $2^2 = 4$ phần tử.
2. $\{(0, 0), (0, 1), (1, 0), (1, 1)\}$. $\{0, 1\}^3$ có $2^3 = 8$ phần tử.
3. Có: $1 \in \{1, 2\}$ và $\{2\} \in \mathcal{P}(\{2\})$.
:::

::: answer chk:sets-russell
1. Có, ô ở hàng $s_2$ và cột $s_2$ bằng 1. Vậy $s_2$ không có tính chất $x \notin x$, và $s_2$ không thuộc $R$: ô của $R$ ở hàng $s_2$ bằng 0.
2. $\varnothing \notin \varnothing$ và $\{\varnothing\} \notin \{\varnothing\}$, nên tập hợp đó là $\{\varnothing, \{\varnothing\}\} = A$. Nó không là phần tử của $A$: nó có hai phần tử, trong khi $\varnothing$ không có phần tử nào và $\{\varnothing\}$ có một phần tử.
3. Quy tắc chỉ nói về đàn ông, nên nó không nói gì về chính người thợ cạo. Bà có thể tự cạo cho mình hoặc không, và không có mệnh đề nào dẫn tới phủ định của chính nó.
:::

## Bài tập

::: solution exr:sets-list-elements
1. $\{-2, -1, 0, 1, 2\}$.
2. $x^2 = 2x$ nghĩa là $x(x - 2) = 0$, nên tập hợp là $\{0, 2\}$.
3. $\{1, 4, 7, 10\}$.
4. Các ước của 30 là 1, 2, 3, 5, 6, 10, 15, 30, và các ước lẻ tạo thành $\{1, 3, 5, 15\}$.
5. $x + 5 = 2$ cho $x = -3$, số này không thuộc $\mathbb{N}$. Tập hợp là $\varnothing$.
:::

::: solution exr:sets-member-or-subset
1. Đúng.
2. Cả hai đều đúng: $\{1\}$ là một phần tử của $A$, và phần tử duy nhất của nó là 1 thuộc $A$.
3. Sai: 2 là phần tử của phần tử $\{2, 3\}$, không phải của $A$.
4. Sai, vì $2 \notin A$. (Nhưng $\{2, 3\} \in A$ là đúng.)
5. $\varnothing \in A$ là sai. $\varnothing \subseteq A$ là đúng, như với mọi tập hợp.
6. Đúng: các phần tử là $1$, $\{1\}$ và $\{2, 3\}$.
:::

::: solution exr:sets-operations-compute
Ở đây $A = \{2, 4, 6, 8, 10, 12\}$, $B = \{1, 2, 3, 4, 6, 12\}$ và $C = \{8, 9, 10, 11, 12\}$. Khi đó $A \cap B = \{2, 4, 6, 12\}$, $A \cup C = \{2, 4, 6, 8, 9, 10, 11, 12\}$, $B \setminus A = \{1, 3\}$, $C^{c} = \{1, 2, \dots, 7\}$, $(A \cup B)^{c} = \{5, 7, 9, 11\}$ và $A \cap B \cap C = \{12\}$.
:::

::: solution exr:sets-intervals
1. $(2, 4)$.
2. $[-1, 6]$.
3. $[-1, 2]$: các số từ $-1$ đến 2 được giữ lại, và 2 được giữ lại vì khoảng $(2, 6]$ không chứa nó.
4. $\{x \in \mathbb{R} \mid x \leq 0\} \cup (1, \infty)$, mà ta cũng viết là $(-\infty, 0] \cup (1, \infty)$.
5. $x^2 > 4$ đúng khi $x > 2$ hoặc $x < -2$, nên tập hợp là $(-\infty, -2) \cup (2, \infty)$.
:::

::: solution exr:sets-power-set-compute
1. $\varnothing$, $\{a\}$, $\{b\}$, $\{c\}$, $\{a, b\}$, $\{a, c\}$, $\{b, c\}$, $\{a, b, c\}$.
2. $\mathcal{P}(\varnothing) = \{\varnothing\}$ và $\mathcal{P}(\mathcal{P}(\varnothing)) = \mathcal{P}(\{\varnothing\}) = \{\varnothing, \{\varnothing\}\}$.
3. $2^5 = 32$. Tập hợp $\mathcal{P}(\{1, 2\})$ có 4 phần tử, nên tập lũy thừa của nó có $2^4 = 16$ phần tử.
:::

::: solution exr:sets-product-compute
1. $A \times B = \{(1, x), (1, y), (1, z), (2, x), (2, y), (2, z)\}$ và
   $$ B \times A = \{(x, 1), (y, 1), (z, 1), (x, 2), (y, 2), (z, 2)\} . $$
2. $A \times A = \{(1, 1), (1, 2), (2, 1), (2, 2)\}$, và $\lvert A \times B \times A \rvert = 2 \cdot 3 \cdot 2 = 12$.
3. Một cặp thuộc cả hai tập có thành phần thứ nhất thuộc $A$ và thuộc $B$. Vì $A \cap B = \varnothing$, không có cặp nào như vậy, và giao là $\varnothing$.
:::

::: solution exr:sets-union-subset
Giả sử $A \subseteq B$. Theo phần 5 của @prop:sets-basic-laws, $B \subseteq A \cup B$. Với bao hàm còn lại, lấy $x \in A \cup B$. Khi đó $x \in A$ hoặc $x \in B$. Trong trường hợp thứ nhất, $x \in B$ vì $A \subseteq B$, và trong trường hợp thứ hai, $x \in B$ ngay lập tức. Vậy $A \cup B \subseteq B$, và $A \cup B = B$.

Ngược lại, giả sử $A \cup B = B$, và lấy $x \in A$. Khi đó $x \in A \cup B$, và $A \cup B = B$, nên $x \in B$. Do đó $A \subseteq B$.
:::

::: solution exr:sets-difference-laws
1. Với mỗi $x$: $x \in A \setminus (B \cup C)$ nghĩa là $x \in A$ và không phải ($x \in B$ hoặc $x \in C$). Theo luật De Morgan, điều này là $x \in A$ và $x \notin B$ và $x \notin C$. Điều đó cũng giống như ($x \in A$ và $x \notin B$) và ($x \in A$ và $x \notin C$), nghĩa là $x \in (A \setminus B) \cap (A \setminus C)$.
2. Tương tự: $x \in A$ và không phải ($x \in B$ và $x \in C$) nghĩa là $x \in A$ và ($x \notin B$ hoặc $x \notin C$). Theo luật phân phối, điều này là ($x \in A$ và $x \notin B$) hoặc ($x \in A$ và $x \notin C$), nghĩa là $x \in (A \setminus B) \cup (A \setminus C)$.
3. $x \in A \setminus (A \setminus B)$ nghĩa là $x \in A$ và không phải ($x \in A$ và $x \notin B$), nghĩa là $x \in A$ và ($x \notin A$ hoặc $x \in B$). Nếu $x \in A$, thì trường hợp $x \notin A$ không thể xảy ra, nên điều này nói rằng $x \in A$ và $x \in B$, nghĩa là $x \in A \cap B$.
:::

::: solution exr:sets-false-laws
1. $A = \varnothing$ và $B = \{1\}$: vế trái là $\{1\}$, vế phải là $\varnothing$. Tổng quát, $(A \setminus B) \cup B = A \cup B$.
2. $A = \{1\}$ và $B = C = \varnothing$: vế trái là $\{1\}$, vế phải là $\varnothing$. Vế trái chứa toàn bộ $A$; vế phải chỉ chứa phần của $A$ nằm trong $C$.
3. $A = B = C = \{1\}$: vế trái là $\{1\}$, vế phải là $\varnothing$. Vế trái giữ lại phần của $A$ nằm trong $B \cap C$, còn vế phải thì không.
4. $A = \{1\}$, $B = \varnothing$, $C = \{1\}$: cả hai hợp đều là $\{1\}$, nhưng $A \neq B$. Phép hợp không nhìn thấy được phần của $A$ nằm trong $C$.
:::

::: solution exr:sets-power-set-laws
1. Giả sử $A \subseteq B$, và lấy $S \in \mathcal{P}(A)$. Khi đó $S \subseteq A$ và $A \subseteq B$, nên $S \subseteq B$ theo @prop:sets-subset-basics, và $S \in \mathcal{P}(B)$. Ngược lại, giả sử $\mathcal{P}(A) \subseteq \mathcal{P}(B)$. Vì $A \in \mathcal{P}(A)$, nên cũng có $A \in \mathcal{P}(B)$, nghĩa là $A \subseteq B$.
2. Lấy $S \in \mathcal{P}(A \cap B)$. Vì $A \cap B \subseteq A$ và $A \cap B \subseteq B$, ta có $S \subseteq A$ và $S \subseteq B$, nên $S \in \mathcal{P}(A) \cap \mathcal{P}(B)$. Ngược lại, cho $S \subseteq A$ và $S \subseteq B$. Khi đó mỗi $x \in S$ thuộc $A$ và thuộc $B$, nên $S \subseteq A \cap B$.
3. Nếu $S \subseteq A$, thì $S \subseteq A \cup B$, và điều tương tự đúng với $S \subseteq B$. Với $A = \{1\}$ và $B = \{2\}$, tập hợp $\{1, 2\}$ thuộc $\mathcal{P}(A \cup B)$ nhưng không thuộc $\mathcal{P}(A) \cup \mathcal{P}(B)$.
:::

::: solution exr:sets-product-laws
Các phần tử của mỗi vế là các cặp có thứ tự. Với một cặp $(x, y)$:
$$ \begin{aligned} (x, y) \in A \times (B \cup C) &\iff x \in A \text{ và } (y \in B \text{ hoặc } y \in C) \\ &\iff (x \in A \text{ và } y \in B) \text{ hoặc } (x \in A \text{ và } y \in C), \end{aligned} $$
và mệnh đề cuối cùng nói rằng $(x, y) \in (A \times B) \cup (A \times C)$. Bước ở giữa là luật phân phối của “và” đối với “hoặc”. Luật thứ hai có cùng chứng minh, với “và” thay cho “hoặc”. Trong một lưới, $A \times (B \cup C)$ là tập hợp các hàng ứng với các phần tử của $B \cup C$, và nó là hợp của các hàng ứng với $B$ và các hàng ứng với $C$.
:::

::: solution exr:sets-lean-laws
1. Sau `ext x`, mục tiêu là `x ∈ A ∩ (B ∪ C) ↔ x ∈ A ∩ B ∪ A ∩ C`. Tactic `simp only [Set.mem_inter_iff, Set.mem_union]` biến mỗi quan hệ thuộc thành các mệnh đề `x ∈ A`, `x ∈ B` và `x ∈ C` được nối bằng `∧` và `∨`. Khi đó mục tiêu là một luật của logic, và tactic `tauto` chứng minh nó. Mathlib có luật này dưới tên `Set.inter_union_distrib_left`.
2. Sau `ext x`, tactic `simp only [Set.mem_compl_iff, Set.mem_union, Set.mem_inter_iff]` cho mục tiêu `¬(x ∈ A ∨ x ∈ B) ↔ x ∉ A ∧ x ∉ B`, đó là luật De Morgan cho mệnh đề, và `tauto` chứng minh nó. Mathlib có luật này dưới tên `Set.compl_union`.
:::

::: hint exr:sets-symmetric-difference
1. $\{1, 2, 5\}$. Với câu 2, một phần tử thuộc đúng một trong hai tập hợp khi nó thuộc hợp nhưng không thuộc giao. Với câu 3, hãy chỉ ra rằng cả hai vế đều là tập hợp các phần tử nằm trong một số lẻ tập trong các tập $A$, $B$, $C$, nghĩa là nằm trong đúng một tập hoặc trong cả ba tập. Trong @fig:venn-three, cả hai vế đều gồm các miền 1, 2, 3 và 7. Với câu 4, hãy thử $X = A \mathbin{\triangle} B$, và dùng các câu 2 và 3 để chỉ ra rằng mọi nghiệm đều bằng nó.
:::

::: hint exr:sets-interval-families
1. $(0, 2)$. Mỗi $x$ với $0 < x < 2$ thỏa mãn $\tfrac1n \leq x \leq 2 - \tfrac1n$ khi $n$ đủ lớn, theo tính chất Archimedes; 0 và 2 không thuộc khoảng nào.
2. $\{0\}$, như ở @ex:sets-intersection-intervals.
3. $\varnothing$: mỗi số thực $x$ không nằm trong $[n, \infty)$ với một số nguyên $n > x$.
4. $\mathbb{R}$ và $\{1\}$.
:::

::: hint exr:sets-kuratowski
Nếu $a = b$, tập hợp $\{\{a\}, \{a, b\}\}$ là $\{\{a\}\}$, có một phần tử. Vậy hai tập hợp có cùng số phần tử, và $a = b$ khi và chỉ khi $c = d$. Trong trường hợp $a \neq b$, tập một phần tử $\{a\}$ phải bằng tập một phần tử $\{c\}$, và khi đó $\{a, b\} = \{c, d\}$ cho $b = d$. Với cách chọn đơn giản hơn, hãy thử $a = \{1\}$, $b = 2$, $c = \{2\}$ và $d = 1$.
:::

::: hint exr:sets-count-union
1. Ba tập hợp này rời nhau, $\lvert A \rvert = \lvert A \setminus B \rvert + \lvert A \cap B \rvert$, và tương tự với $B$.
2. $\lvert A \cup B \cup C \rvert = \lvert A \rvert + \lvert B \rvert + \lvert C \rvert - \lvert A \cap B \rvert - \lvert A \cap C \rvert - \lvert B \cap C \rvert + \lvert A \cap B \cap C \rvert$. Hãy kiểm tra xem mỗi miền từ 1 đến 7 được đếm bao nhiêu lần ở vế phải.
3. $500 + 333 + 200 - 166 - 100 - 66 + 33 = 734$.
:::

::: hint exr:sets-power-set-induction
Các tập con không chứa $a$ là các tập con của $A \setminus \{a\}$. Các tập con $S$ chứa $a$ ứng với các tập con $S \setminus \{a\}$ của $A \setminus \{a\}$, và việc thêm $a$ trở lại sẽ hoàn tác phép ứng này. Vậy $\mathcal{P}(A)$ là hợp của hai nhóm rời nhau, mỗi nhóm có $\lvert \mathcal{P}(A \setminus \{a\}) \rvert$ tập con. Bổ đề của Mathlib nói rằng số phần tử của `s.powerset` là `2 ^ s.card`.
:::

::: hint exr:sets-no-universal-set
1. Nếu $R_A \in A$, thì với $x = R_A$, định nghĩa cho $R_A \in R_A$ khi và chỉ khi $R_A \notin R_A$, như ở @thm:russell.
2. Nếu một tập hợp $V$ chứa mọi tập hợp, thì $R_V$ sẽ là một tập hợp, và câu 1 cho $R_V \notin V$.
3. Câu 1 cho tập hợp $R_A$. Với $A = \{\varnothing\}$, $R_A = \{\varnothing\}$, và $\{\varnothing\} \notin \{\varnothing\}$.
4. Nếu $W$ là tập hợp mọi tập $\{x\}$, thì hợp của các phần tử của $W$ sẽ chứa mọi tập hợp $x$, trái với câu 2.
:::
