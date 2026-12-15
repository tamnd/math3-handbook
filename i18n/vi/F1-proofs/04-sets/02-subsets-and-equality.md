---
title: Tập con và sự bằng nhau
source: content/F1-proofs/04-sets/02-subsets-and-equality.md
source_hash: "99a2f154"
translator: agent
reviewed_by: ""
---

Mỗi ước của 6 đều là một ước của 12. Vậy tập hợp $\{1, 2, 3, 6\}$ nằm bên trong tập hợp $\{1, 2, 3, 4, 6, 12\}$. Quan hệ này giữa hai tập hợp là quan hệ phổ biến nhất trong toán học, và nó có tên riêng.

::: definition def:subset (Tập con)
Cho $A$ và $B$ là các tập hợp. Tập hợp $A$ là một **tập con** của $B$, ký hiệu $A \subseteq B$, khi mỗi phần tử của $A$ là một phần tử của $B$:
$$ \text{với mọi } x, \quad x \in A \implies x \in B . $$
Tập hợp $A$ là một **tập con thực sự** của $B$, ký hiệu $A \subsetneq B$, khi $A \subseteq B$ và $A \neq B$.
:::

Ta cũng nói $A$ được chứa trong $B$, hay $B$ chứa $A$. Khi $A$ không là tập con của $B$, ta viết $A \not\subseteq B$. Sau đây là vài tập con. $\{1, 2\} \subseteq \{1, 2, 3\}$, và bao hàm này là thực sự. Các số nguyên chẵn tạo thành một tập con của $\mathbb{Z}$. Khoảng $[1, 2]$ là một tập con của $[0, 3]$. Các tập hợp số của @sec:sets-and-elements tạo thành một dãy bao hàm,
$$ \mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R} , $$
và mỗi bao hàm đều là thực sự: $-2 \in \mathbb{Z}$ nhưng $-2 \notin \mathbb{N}$, và cứ thế. @fig:subset-chain vẽ dãy bao hàm này.

::: figure fig:subset-chain {fig=f1-subset-chain width=0.8}
Các tập hợp số $\mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R}$. Mỗi số nằm trong tập nhỏ nhất trong bốn tập có chứa nó. Vậy $-2$ là một số nguyên nhưng không là số tự nhiên, và $\tfrac12$ là số hữu tỉ nhưng không là số nguyên. Các số $\sqrt{2}$ và $\pi$ là số thực nhưng không là số hữu tỉ.
:::

## Cách chứng minh một bao hàm

Định nghĩa của $A \subseteq B$ là một mệnh đề “với mọi $x$, nếu $x \in A$ thì $x \in B$”. Chương 3 cho bạn biết cách chứng minh một mệnh đề như vậy. Bạn lấy một $x$ tùy ý, giả sử $x \in A$, rồi suy ra $x \in B$. Vậy một chứng minh của $A \subseteq B$ bắt đầu bằng câu “Lấy $x \in A$.” Sau đó nó dùng định nghĩa của $A$ để biết thêm điều gì đó về $x$, và dùng định nghĩa của $B$ để chỉ ra $x \in B$. Nó kết thúc bằng câu “Vì $x$ là một phần tử tùy ý của $A$, nên $A \subseteq B$.”

::: example ex:sets-six-even (Các bội của 6 là số chẵn)
Cho $S = \{n \in \mathbb{Z} \mid n = 6k \text{ với một } k \in \mathbb{Z} \text{ nào đó}\}$, tập các bội của 6, và cho $E = \{n \in \mathbb{Z} \mid n = 2m \text{ với một } m \in \mathbb{Z} \text{ nào đó}\}$, tập các số nguyên chẵn. Ta chứng minh $S \subseteq E$.

Lấy $n \in S$. Khi đó $n = 6k$ với một số nguyên $k$ nào đó. Vậy $n = 2(3k)$, và $3k$ là một số nguyên. Lấy $m = 3k$: khi đó $n = 2m$, nên $n \in E$. Vì $n$ là một phần tử tùy ý của $S$, nên $S \subseteq E$.
:::

Để chỉ ra $A \not\subseteq B$, bạn phủ định “với mọi” như ở Chương 2: có một $x$ với $x \in A$ và $x \notin B$. Một phần tử như vậy là đủ. Đó là một phản ví dụ. Chẳng hạn $E \not\subseteq S$, vì $2 \in E$ và $2 \notin S$: không có số nguyên $k$ nào thỏa mãn $6k = 2$.

::: proposition prop:sets-subset-basics (Các tính chất đầu tiên của tập con)
Cho $A$, $B$ và $C$ là các tập hợp.

1. $\varnothing \subseteq A$.
2. $A \subseteq A$.
3. Nếu $A \subseteq B$ và $B \subseteq C$, thì $A \subseteq C$.
:::

::: proof
1. Ta phải chỉ ra: với mọi $x$, nếu $x \in \varnothing$ thì $x \in A$. Giả thiết $x \in \varnothing$ sai với mọi $x$. Một phép kéo theo có giả thiết sai thì đúng (Chương 1). Vậy mệnh đề được thỏa mãn. Ta nói rằng nó đúng một cách trống rỗng.
2. Nếu $x \in A$, thì $x \in A$.
3. Lấy $x \in A$. Vì $A \subseteq B$, nên $x \in B$. Vì $B \subseteq C$, nên $x \in C$. Vậy $A \subseteq C$.
:::

::: pitfall pit:sets-in-versus-subset
Các ký hiệu $\in$ và $\subseteq$ là khác nhau, và nhầm lẫn giữa chúng là lỗi phổ biến nhất khi làm việc với tập hợp. Bên trái dấu $\in$ là một đối tượng, còn bên trái dấu $\subseteq$ là một tập hợp. Với $A = \{1, 2\}$: $1 \in A$ và $\{1\} \subseteq A$ là đúng, nhưng $\{1\} \in A$ là sai, vì các phần tử của $A$ là các số 1 và 2, không phải tập hợp $\{1\}$. Với $B = \{1, \{1\}\}$, cả $\{1\} \in B$ lẫn $\{1\} \subseteq B$ đều đúng, vì hai lý do khác nhau.
:::

## Sự bằng nhau của các tập hợp

Một tập hợp được xác định bởi các phần tử của nó và không bởi điều gì khác. Đây là quy tắc đầu tiên của lý thuyết tập hợp, và ta lấy nó làm nghĩa của sự bằng nhau. Hai tập hợp $A$ và $B$ bằng nhau khi chúng có cùng các phần tử, nghĩa là khi $x \in A \iff x \in B$ với mọi $x$. Quy tắc này là tiên đề mở rộng. Nó nói rằng một tập hợp chỉ phụ thuộc vào ngoại diên của nó, tức là các đối tượng mà nó chứa, chứ không phụ thuộc vào những lời mô tả nó. Vậy $\{x \in \mathbb{R} \mid x^2 - 5x + 6 = 0\}$ và $\{2, 3\}$ là cùng một tập hợp, dù ta đã mô tả chúng theo những cách khác nhau.

::: proposition prop:extensionality (Bằng nhau qua hai bao hàm)
Với các tập hợp $A$ và $B$, $A = B$ khi và chỉ khi $A \subseteq B$ và $B \subseteq A$.
:::

::: proof
Theo quy tắc bằng nhau, $A = B$ nghĩa là $x \in A \iff x \in B$ với mọi $x$. Một phép tương đương $P \iff Q$ đúng khi và chỉ khi cả $P \implies Q$ lẫn $Q \implies P$ đều đúng (Chương 1). Vậy $A = B$ nghĩa là: với mọi $x$, $x \in A \implies x \in B$, và với mọi $x$, $x \in B \implies x \in A$. Hai mệnh đề này chính là $A \subseteq B$ và $B \subseteq A$.
:::

::: lean prop:extensionality
:::

Mệnh đề này là phương pháp chính của chương. Để chứng minh $A = B$, hãy chứng minh hai bao hàm: lấy một phần tử của $A$ và chỉ ra rằng nó nằm trong $B$, rồi lấy một phần tử của $B$ và chỉ ra rằng nó nằm trong $A$. Các nhà toán học gọi phương pháp này là bao hàm kép, hay phương pháp đuổi theo phần tử.

Hai hệ quả suy ra ngay. Thứ nhất, thứ tự và sự lặp lại không làm thay đổi một tập hợp: $\{1, 2, 3\} = \{3, 1, 1, 2\}$, vì mỗi tập là tập con của tập kia. Thứ hai, chỉ có một tập rỗng. Nếu $E$ và $E'$ đều là các tập hợp không có phần tử nào, thì $E \subseteq E'$ và $E' \subseteq E$ theo phần 1 của @prop:sets-subset-basics, nên $E = E'$. Ngoài ra, $A \subsetneq B$ xảy ra khi và chỉ khi $A \subseteq B$ và có một phần tử của $B$ không thuộc $A$.

::: example ex:sets-interval-equality (Một tập hợp bằng một khoảng)
Ta chứng minh $\{x \in \mathbb{R} \mid x^2 - 3x + 2 < 0\} = (1, 2)$. Gọi vế trái là $L$. Chú ý rằng $x^2 - 3x + 2 = (x - 1)(x - 2)$.

Trước hết, $L \subseteq (1, 2)$. Lấy $x \in L$, khi đó $(x - 1)(x - 2) < 0$. Tích của hai số thực là số âm chỉ khi một thừa số dương và thừa số kia âm. Vì $x - 1 > x - 2$, thừa số dương là $x - 1$ và thừa số âm là $x - 2$. Vậy $x > 1$ và $x < 2$, nghĩa là $x \in (1, 2)$.

Tiếp theo, $(1, 2) \subseteq L$. Lấy $x \in (1, 2)$. Khi đó $x - 1 > 0$ và $x - 2 < 0$, nên $(x - 1)(x - 2) < 0$, và $x \in L$. Theo @prop:extensionality, $L = (1, 2)$.
:::

Mỗi nửa của ví dụ cần một lập luận riêng. Một chứng minh hai tập hợp bằng nhau mà chỉ kiểm tra một bao hàm thì chưa đầy đủ, và nửa còn thiếu có thể sai. Tập hợp $\{x \in \mathbb{R} \mid x^2 < 4\}$ là một tập con của $(-3, 3)$, nhưng hai tập hợp này không bằng nhau.

::: check chk:sets-subsets
1. Những khẳng định nào sau đây đúng? $\varnothing \subseteq \{1\}$; $\varnothing \in \{1\}$; $\{2\} \subseteq \{1, \{2\}\}$; $\{2\} \in \{1, \{2\}\}$; $[0, 1] \subseteq (0, 2)$.
2. Chứng minh rằng $\{n \in \mathbb{Z} \mid n = 4k \text{ với một } k \in \mathbb{Z} \text{ nào đó}\} \subseteq \{n \in \mathbb{Z} \mid n \text{ là số chẵn}\}$, và chỉ ra rằng bao hàm này là thực sự.
3. Liệt kê tất cả các tập con của $\{a, b\}$.
:::
