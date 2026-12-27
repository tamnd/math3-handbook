---
title: Phân hoạch
source: content/F1-proofs/06-relations/04-partitions.md
source_hash: "8907bd1e"
translator: agent
reviewed_by: ""
---

Một giáo viên chia một lớp học sinh thành các nhóm để làm một dự án. Mỗi học sinh ở trong một nhóm, không học sinh nào ở trong hai nhóm, và không nhóm nào rỗng. Kết quả là một phân hoạch của lớp học. Mục này chỉ ra rằng phân hoạch và quan hệ tương đương là hai cách mô tả cùng một điều.

## Định nghĩa

::: definition def:partition (Phân hoạch)
Một **phân hoạch** của một tập $A$ là một tập $\mathcal{P}$ gồm các tập con của $A$, gọi là các khối của phân hoạch, sao cho

1. mỗi khối khác rỗng;
2. hai khối khác nhau thì rời nhau: nếu $S, T \in \mathcal{P}$ và $S \neq T$, thì $S \cap T = \varnothing$;
3. hợp của các khối là $A$: mỗi $a \in A$ nằm trong một khối nào đó.
:::

::: lean def:partition
:::

Điều kiện 2 và 3 cùng nhau nói rằng mỗi phần tử của $A$ nằm trong đúng một khối.

::: example ex:rel-partitions-small (Các phân hoạch của một tập ba phần tử)
Tập $\{1, 2, 3\}$ có đúng năm phân hoạch:
$$ \begin{gathered} \{\{1\}, \{2\}, \{3\}\}, \quad \{\{1, 2\}, \{3\}\}, \quad \{\{1, 3\}, \{2\}\}, \\ \{\{2, 3\}, \{1\}\}, \quad \{\{1, 2, 3\}\} . \end{gathered} $$
Để thấy không có phân hoạch nào khác, hãy đếm theo cỡ của khối lớn nhất. Cỡ đó bằng 1 ở một phân hoạch, bằng 2 ở ba phân hoạch (mỗi phân hoạch ứng với một cách chọn cặp), và bằng 3 ở một phân hoạch. Tập $\{\{1, 2\}, \{2, 3\}\}$ không phải là một phân hoạch, vì hai khối có chung phần tử 2. Tập $\{\{1\}, \{2\}\}$ cũng không phải, vì nó thiếu 3.
:::

::: example ex:rel-partition-integers (Hai phân hoạch của tập số nguyên)
Các số nguyên chẵn và các số nguyên lẻ tạo thành một phân hoạch của $\mathbb{Z}$ gồm hai khối. Các tập $\{0\}$, $\{1, -1\}$, $\{2, -2\}$, $\{3, -3\}$, và cứ thế tiếp tục, tạo thành một phân hoạch của $\mathbb{Z}$ gồm vô hạn khối.
:::

## Quan hệ tương đương cho phân hoạch, và ngược lại

::: theorem thm:equivalence-partition (Quan hệ tương đương và phân hoạch)
Cho $A$ là một tập.

1. Nếu $\sim$ là một quan hệ tương đương trên $A$, thì tập các lớp tương đương của nó là một phân hoạch của $A$.
2. Nếu $\mathcal{P}$ là một phân hoạch của $A$, thì quan hệ “$a$ và $b$ nằm trong cùng một khối của $\mathcal{P}$” là một quan hệ tương đương trên $A$, và các lớp của nó là các khối của $\mathcal{P}$.
3. Hai cách dựng này đảo ngược nhau. Nếu bạn bắt đầu từ $\sim$, lập phân hoạch theo phần 1 rồi lập quan hệ theo phần 2, bạn nhận lại $\sim$. Nếu bạn bắt đầu từ $\mathcal{P}$, lập quan hệ rồi lập các lớp của nó, bạn nhận lại $\mathcal{P}$.
:::

::: proof
1. Ta kiểm tra ba điều kiện của @def:partition cho các lớp. Mỗi lớp $[a]$ chứa $a$, theo @prop:class-equal-or-disjoint, nên nó khác rỗng, và mỗi $a \in A$ nằm trong một lớp, cụ thể là $[a]$. Nếu hai lớp khác nhau, thì chúng rời nhau, theo phần 3 của @prop:class-equal-or-disjoint.

2. Viết $a \approx b$ khi $a$ và $b$ nằm trong cùng một khối. Phản xạ: $a$ nằm trong một khối nào đó, và nó nằm cùng khối với chính nó. Đối xứng: điều kiện “cùng khối” không phụ thuộc vào thứ tự của $a$ và $b$. Bắc cầu: giả sử $a, b$ nằm trong một khối $S$ và $b, c$ nằm trong một khối $T$. Khi đó $b \in S \cap T$, nên $S = T$ theo điều kiện 2, và $a, c$ nằm trong cùng khối $S$.

Về các lớp, lấy $a \in A$ và gọi $S$ là khối chứa $a$. Khi đó $x \approx a$ nghĩa là $x$ nằm trong khối chứa $a$, tức là $x \in S$. Vậy lớp của $a$ là $S$. Mỗi khối khác rỗng, nên mỗi khối chứa một $a$ nào đó và là lớp của $a$ ấy.

3. Bắt đầu từ $\sim$. Trong phân hoạch thành các lớp, $a$ và $b$ nằm trong cùng một khối đúng khi $[a] = [b]$, tức là khi $a \sim b$, theo @prop:class-equal-or-disjoint. Vậy quan hệ ở phần 2 lại là $\sim$. Bắt đầu từ $\mathcal{P}$. Theo phần 2, các lớp của quan hệ “cùng khối” là các khối của $\mathcal{P}$, nên ta nhận lại $\mathcal{P}$.
:::

::: lean thm:equivalence-partition
:::

Như vậy, cho một quan hệ tương đương trên $A$ cũng chính là cho một phân hoạch của $A$. Đôi khi quan hệ dễ mô tả hơn, như với đồng dư, và đôi khi phân hoạch dễ mô tả hơn, như với các nhóm học sinh.

::: example ex:rel-partition-to-relation (Từ một phân hoạch đến quan hệ của nó)
Phân hoạch $\{\{1, 2\}, \{3\}\}$ của $\{1, 2, 3\}$ cho quan hệ
$$ \{(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)\} . $$
Mỗi khối $S$ góp vào mọi cặp trong $S \times S$. Trong bảng của quan hệ, các khối hiện ra thành các hình vuông toàn số 1 nằm trên đường chéo, khi bạn liệt kê các phần tử theo từng khối.
:::

::: corollary cor:rel-count-equivalences (Năm quan hệ tương đương)
Một tập ba phần tử có đúng năm quan hệ tương đương.
:::

::: proof
Theo @thm:equivalence-partition, các quan hệ tương đương trên một tập tương ứng một đối một với các phân hoạch của nó. Một tập ba phần tử có năm phân hoạch, theo @ex:rel-partitions-small.
:::

::: lean cor:rel-count-equivalences
:::

Số phân hoạch của một tập $n$ phần tử là số Bell $B_n$. Các giá trị đầu tiên là $B_1 = 1$, $B_2 = 2$, $B_3 = 5$, $B_4 = 15$ và $B_5 = 52$. @exr:rel-five-equivalences yêu cầu bạn kiểm tra $B_4 = 15$.

::: check chk:rel-partitions
1. $\{\{1, 4\}, \{2\}, \{3, 5\}\}$ có phải là một phân hoạch của $\{1, 2, 3, 4, 5\}$ không? Còn $\{\{1, 4\}, \{2\}, \{3, 4, 5\}\}$ thì sao?
2. Hãy viết quan hệ tương đương của phân hoạch $\{\{a\}, \{b, c\}\}$ của $\{a, b, c\}$ dưới dạng một tập các cặp.
3. Phân hoạch nào của $\mathbb{Z}$ ứng với quan hệ đồng dư theo môđun 2?
:::
