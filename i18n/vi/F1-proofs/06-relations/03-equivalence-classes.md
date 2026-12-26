---
title: Quan hệ tương đương và lớp tương đương
source: content/F1-proofs/06-relations/03-equivalence-classes.md
source_hash: "8db165fb"
translator: agent
reviewed_by: ""
---

Một cửa hàng xếp tất theo màu. Với người mua, hai chiếc tất là “như nhau” khi chúng cùng màu, dù chúng là hai vật khác nhau. Quan hệ “cùng màu với” có ba tính chất: mỗi chiếc tất cùng màu với chính nó, quan hệ đi theo cả hai chiều, và nếu tất $a$ cùng màu với $b$ và $b$ cùng màu với $c$, thì $a$ cùng màu với $c$. Ba tính chất này định nghĩa một quan hệ tương đương.

## Quan hệ tương đương

::: definition def:equivalence-relation (Quan hệ tương đương)
Một **quan hệ tương đương** trên một tập $A$ là một quan hệ trên $A$ có tính phản xạ, đối xứng và bắc cầu.
:::

::: lean def:equivalence-relation
:::

Ta thường viết $a \sim b$ cho một quan hệ tương đương, và đọc là “$a$ tương đương với $b$”. Quan hệ cho biết những phần tử nào là “như nhau đối với mục đích của ta”, và nó bỏ qua các khác biệt còn lại.

::: example ex:rel-equivalence-examples (Các quan hệ tương đương)
1. Quan hệ bằng nhau trên một tập bất kỳ. Đây là quan hệ tương đương mịn nhất: không có hai phần tử khác nhau nào tương đương với nhau.
2. Trên một tập người, quan hệ “sinh cùng tháng với”. Mỗi người có một tháng sinh, và hai người tương đương khi tháng sinh của họ trùng nhau.
3. Trên $\mathbb{R}$, quan hệ “$\lvert x \rvert = \lvert y \rvert$”. Ở đây $x \sim y$ nghĩa là $y = x$ hoặc $y = -x$.
4. Trên tập các đường thẳng trong mặt phẳng, quan hệ “song song hoặc trùng với”.
5. Trên tập các phân số $\frac{a}{b}$ với các số nguyên $a$ và $b \neq 0$, quan hệ “$\frac{a}{b} \sim \frac{c}{d}$ khi $ad = bc$”. Các phân số $\frac12$ và $\frac24$ tương đương với nhau. @exr:rel-rationals-quotient chứng minh rằng đây là một quan hệ tương đương.
:::

Ví dụ 2 và 3 có cùng một dạng: mỗi phần tử được gắn một “nhãn”, là tháng sinh hoặc giá trị tuyệt đối, và hai phần tử tương đương khi nhãn của chúng trùng nhau. Mọi quan hệ như thế đều là quan hệ tương đương, vì sự bằng nhau của các nhãn có tính phản xạ, đối xứng và bắc cầu. @exr:rel-kernel-equivalence biến nhận xét này thành một mệnh đề về hàm.

## Đồng dư theo môđun n

Chiếc đồng hồ ở @fig:clock-mod-12 cho ta ví dụ quan trọng nhất.

::: example ex:rel-congruence (Đồng dư theo môđun n)
Cố định một số nguyên dương $n$. Với hai số nguyên $a$ và $b$, ta viết
$$ a \equiv b \pmod{n} $$
và nói rằng $a$ đồng dư với $b$ theo môđun $n$ khi $n$ chia hết $a - b$. Chẳng hạn, $14 \equiv 2 \pmod{12}$, vì $14 - 2 = 12$, và $-10 \equiv 2 \pmod{12}$, vì $-10 - 2 = -12$. Đồng dư theo môđun $n$ là một quan hệ tương đương trên $\mathbb{Z}$.

- Phản xạ: $a - a = 0 = n \cdot 0$.
- Đối xứng: nếu $a - b = nk$, thì $b - a = n(-k)$.
- Bắc cầu: nếu $a - b = nk$ và $b - c = nl$, thì $a - c = (a - b) + (b - c) = n(k + l)$.
:::

Chương 9 nghiên cứu kỹ về đồng dư. Ở đây ta chỉ cần định nghĩa và một sự kiện đã học ở phổ thông: mỗi số nguyên $a$ có một số dư $r \in \{0, 1, \dots, n - 1\}$ khi chia cho $n$, với $a = qn + r$ cho một số nguyên $q$ nào đó. Khi đó $a \equiv r \pmod{n}$, vì $a - r = qn$.

## Lớp tương đương

::: definition def:equivalence-class (Lớp tương đương)
Cho $\sim$ là một quan hệ tương đương trên một tập $A$, và cho $a \in A$. **Lớp tương đương** của $a$ là tập
$$ [a] = \{x \in A : x \sim a\} $$
gồm mọi phần tử tương đương với $a$. Mỗi phần tử của $[a]$ là một đại diện của lớp.
:::

::: lean def:equivalence-class
:::

::: example ex:rel-classes-mod-3 (Các lớp theo môđun 3)
Với quan hệ đồng dư theo môđun 3 trên $\mathbb{Z}$, có ba lớp:
$$ \begin{aligned} [0] &= \{\dots, -6, -3, 0, 3, 6, \dots\}, \\ [1] &= \{\dots, -5, -2, 1, 4, 7, \dots\}, \\ [2] &= \{\dots, -4, -1, 2, 5, 8, \dots\}. \end{aligned} $$
Mỗi số nguyên nằm trong đúng một lớp, tùy theo số dư của nó khi chia cho 3. Một lớp có nhiều tên: $[1] = [4] = [-2]$, vì 1, 4 và $-2$ là các đại diện của cùng một lớp.
:::

Với những người trong ví dụ 2, có nhiều nhất mười hai lớp, mỗi lớp ứng với một tháng, và một lớp chỉ rỗng khi không có ai sinh vào tháng đó. Nhưng một lớp tương đương thì không bao giờ rỗng, vì $a \in [a]$. @fig:equivalence-classes vẽ các lớp của một quan hệ trên một tập hữu hạn.

::: figure fig:equivalence-classes {fig=f1-equivalence-classes width=0.55}
Tập $\{1, \dots, 12\}$ với quan hệ “$a - b$ là một bội của 4”. Bốn lớp là bốn miếng. Lớp của 5 được tô đậm: đó là $\{1, 5, 9\}$, và 1 và 9 là các đại diện khác của lớp này.
:::

Hình vẽ gợi ý rằng hai lớp hoặc bằng nhau, hoặc rời nhau. Đây là sự kiện chính về các lớp.

::: proposition prop:class-equal-or-disjoint (Các lớp hoặc bằng nhau hoặc rời nhau)
Cho $\sim$ là một quan hệ tương đương trên $A$ và cho $a, b \in A$.

1. $a \in [a]$.
2. $[a] = [b]$ khi và chỉ khi $a \sim b$.
3. Nếu $[a] \cap [b] \neq \varnothing$, thì $[a] = [b]$.
:::

::: proof
1. Quan hệ có tính phản xạ, nên $a \sim a$, và $a \in [a]$.

2. Giả sử $[a] = [b]$. Theo phần 1, $a \in [a] = [b]$, nên $a \sim b$.

Ngược lại, giả sử $a \sim b$. Ta chứng minh $[a] \subseteq [b]$. Lấy $x \in [a]$. Khi đó $x \sim a$ và $a \sim b$, nên $x \sim b$ theo tính bắc cầu, và $x \in [b]$. Theo tính đối xứng $b \sim a$, nên cùng lập luận đó với $a$ và $b$ đổi chỗ cho ta $[b] \subseteq [a]$. Do đó $[a] = [b]$.

3. Lấy $x \in [a] \cap [b]$. Khi đó $x \sim a$ và $x \sim b$. Theo tính đối xứng $a \sim x$, và theo tính bắc cầu $a \sim b$. Phần 2 cho $[a] = [b]$.
:::

::: lean prop:class-equal-or-disjoint
:::

Chứng minh dùng mỗi tính chất trong ba tính chất một lần: tính phản xạ ở phần 1, tính bắc cầu và tính đối xứng ở phần 2. Phần 2 là quy tắc mà bạn dùng nhiều nhất: để chứng tỏ hai lớp bằng nhau, hãy chứng tỏ hai đại diện tương đương với nhau.

::: check chk:rel-equivalence
1. Hãy liệt kê các lớp của quan hệ “$\lvert x \rvert = \lvert y \rvert$” trên $\{-2, -1, 0, 1, 2\}$.
2. Những số nào trong các số nguyên $17$, $-3$, $29$ và $100$ nằm trong lớp $[5]$ theo môđun 12?
3. Trên $\mathbb{Z}$, cho $a \sim b$ nghĩa là $a - b$ chẵn. Có bao nhiêu lớp, và đó là những lớp nào?
:::
