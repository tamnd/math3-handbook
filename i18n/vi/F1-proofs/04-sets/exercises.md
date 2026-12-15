---
title: Bài tập
source: content/F1-proofs/04-sets/exercises.md
source_hash: "5dc64429"
translator: agent
reviewed_by: ""
---

::: exercise exr:sets-list-elements {level=1}
Liệt kê các phần tử của mỗi tập hợp sau.

1. $\{x \in \mathbb{Z} \mid \lvert x \rvert \leq 2\}$.
2. $\{x \in \mathbb{R} \mid x^2 = 2x\}$.
3. $\{3k + 1 \mid k \in \{0, 1, 2, 3\}\}$.
4. $\{n \in \mathbb{N} \mid n \text{ là ước của } 30 \text{ và } n \text{ là số lẻ}\}$.
5. $\{x \in \mathbb{N} \mid x + 5 = 2\}$.
:::

::: exercise exr:sets-member-or-subset {level=1}
Cho $A = \{1, \{1\}, \{2, 3\}\}$. Đúng hay sai?

1. $1 \in A$.
2. $\{1\} \in A$ và $\{1\} \subseteq A$.
3. $2 \in A$.
4. $\{2, 3\} \subseteq A$.
5. $\varnothing \in A$ và $\varnothing \subseteq A$.
6. $\lvert A \rvert = 3$.
:::

::: exercise exr:sets-operations-compute {level=1}
Cho $U = \{1, 2, \dots, 12\}$, $A = \{n \in U \mid n \text{ là số chẵn}\}$, $B = \{n \in U \mid n \text{ là ước của } 12\}$ và $C = \{n \in U \mid n \geq 8\}$. Tìm $A \cap B$, $A \cup C$, $B \setminus A$, $C^{c}$, $(A \cup B)^{c}$ và $A \cap B \cap C$.
:::

::: exercise exr:sets-intervals {level=1}
Viết mỗi tập hợp sau dưới dạng một khoảng hoặc một hợp các khoảng.

1. $[-1, 4) \cap (2, 6]$.
2. $[-1, 4) \cup (2, 6]$.
3. $[-1, 4) \setminus (2, 6]$.
4. Phần bù của $(0, 1]$ trong $\mathbb{R}$.
5. $\{x \in \mathbb{R} \mid x^2 > 4\}$.
:::

::: exercise exr:sets-power-set-compute {level=1}
1. Liệt kê các phần tử của $\mathcal{P}(\{a, b, c\})$.
2. Liệt kê các phần tử của $\mathcal{P}(\varnothing)$ và của $\mathcal{P}(\mathcal{P}(\varnothing))$.
3. $\mathcal{P}(\{1, 2, 3, 4, 5\})$ và $\mathcal{P}(\mathcal{P}(\{1, 2\}))$ có bao nhiêu phần tử?
:::

::: exercise exr:sets-product-compute {level=1}
Cho $A = \{1, 2\}$ và $B = \{x, y, z\}$.

1. Liệt kê các phần tử của $A \times B$ và của $B \times A$.
2. Liệt kê các phần tử của $A \times A$, và cho biết $\lvert A \times B \times A \rvert$.
3. Tìm $(A \times B) \cap (B \times A)$.
:::

::: exercise exr:sets-union-subset {level=2}
Cho $A$ và $B$ là các tập hợp. Chứng minh rằng $A \subseteq B$ khi và chỉ khi $A \cup B = B$.
:::

::: exercise exr:sets-difference-laws {level=2}
Cho $A$, $B$ và $C$ là các tập hợp. Chứng minh bằng cách đuổi theo phần tử:

1. $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$;
2. $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$;
3. $A \setminus (A \setminus B) = A \cap B$.
:::

::: exercise exr:sets-false-laws {level=2}
Mỗi công thức sau sai với một số tập hợp nào đó. Hãy tìm các tập hợp cho thấy điều này, và vẽ một biểu đồ Venn giải thích chỗ sai.

1. $(A \setminus B) \cup B = A$.
2. $A \cup (B \cap C) = (A \cup B) \cap C$.
3. $A \setminus (B \setminus C) = (A \setminus B) \setminus C$.
4. Nếu $A \cup C = B \cup C$, thì $A = B$.
:::

::: exercise exr:sets-power-set-laws {level=2}
Cho $A$ và $B$ là các tập hợp.

1. Chứng minh rằng $A \subseteq B$ khi và chỉ khi $\mathcal{P}(A) \subseteq \mathcal{P}(B)$.
2. Chứng minh rằng $\mathcal{P}(A \cap B) = \mathcal{P}(A) \cap \mathcal{P}(B)$.
3. Chứng minh rằng $\mathcal{P}(A) \cup \mathcal{P}(B) \subseteq \mathcal{P}(A \cup B)$, và chỉ ra bằng một ví dụ rằng hai tập hợp này có thể khác nhau.
:::

::: exercise exr:sets-product-laws {level=2}
Cho $A$, $B$ và $C$ là các tập hợp. Chứng minh rằng $A \times (B \cup C) = (A \times B) \cup (A \times C)$ và $A \times (B \cap C) = (A \times B) \cap (A \times C)$. Vẽ luật thứ nhất bằng một lưới như ở @fig:product-grid.
:::

::: exercise exr:sets-lean-laws {level=2 lean=true}
Trong Lean với Mathlib, một tập hợp `A : Set α` là một tính chất của các đối tượng thuộc kiểu `α`, và `x ∈ A` là tính chất đó tại `x`. Hai tập hợp bằng nhau khi chúng có cùng các phần tử: đây là bổ đề `Set.ext`, quy tắc của @prop:extensionality.

1. Chứng minh luật phân phối thứ nhất của @prop:distributive-sets cho các tập hợp `A B C : Set α`. Hãy bắt đầu bằng `ext x` để đưa đẳng thức về một `↔` cho một phần tử `x`.
2. Chứng minh luật thứ nhất trong các luật De Morgan của @thm:de-morgan-sets, trong đó Lean viết phần bù của `A` là `Aᶜ`.
:::

::: exercise exr:sets-symmetric-difference {level=3}
Hiệu đối xứng của hai tập hợp là $A \mathbin{\triangle} B = (A \setminus B) \cup (B \setminus A)$, tập hợp các phần tử thuộc đúng một trong hai tập $A$ và $B$.

1. Tính $\{1, 2, 3, 4\} \mathbin{\triangle} \{3, 4, 5\}$, và tô đậm $A \mathbin{\triangle} B$ trong một biểu đồ Venn.
2. Chứng minh rằng $A \mathbin{\triangle} B = (A \cup B) \setminus (A \cap B)$, $A \mathbin{\triangle} \varnothing = A$ và $A \mathbin{\triangle} A = \varnothing$.
3. Chứng minh rằng $(A \mathbin{\triangle} B) \mathbin{\triangle} C = A \mathbin{\triangle} (B \mathbin{\triangle} C)$.
4. Chỉ ra rằng với các tập hợp $A$ và $B$ cho trước, phương trình $A \mathbin{\triangle} X = B$ có đúng một nghiệm $X$.
:::

::: exercise exr:sets-interval-families {level=3}
Tìm mỗi hợp hoặc giao sau, và chứng minh câu trả lời của bạn bằng hai bao hàm.

1. $\bigcup_{n=1}^{\infty} [\tfrac1n, 2 - \tfrac1n]$.
2. $\bigcap_{n=1}^{\infty} (-\tfrac1n, \tfrac1n)$.
3. $\bigcap_{n=1}^{\infty} [n, \infty)$.
4. $\bigcup_{n=1}^{\infty} [-n, n]$ và $\bigcap_{n=1}^{\infty} (1 - \tfrac1n, 1 + \tfrac1n)$.
:::

::: exercise exr:sets-kuratowski {level=3}
Định nghĩa $(a, b) = \{\{a\}, \{a, b\}\}$ như ở @rem:sets-kuratowski. Chứng minh rằng $\{\{a\}, \{a, b\}\} = \{\{c\}, \{c, d\}\}$ khi và chỉ khi $a = c$ và $b = d$. Hãy xét riêng hai trường hợp $a = b$ và $a \neq b$. Sau đó chỉ ra rằng cách chọn đơn giản hơn $\{a, \{b\}\}$ không dùng được: tìm $a$, $b$, $c$, $d$ với $\{a, \{b\}\} = \{c, \{d\}\}$ nhưng $(a, b) \neq (c, d)$.
:::

::: exercise exr:sets-count-union {level=3}
Với các tập hữu hạn, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$.

1. Chứng minh quy tắc này. Hãy viết $A \cup B$ thành hợp của các tập rời nhau $A \setminus B$, $A \cap B$ và $B \setminus A$.
2. Tìm quy tắc cho $\lvert A \cup B \cup C \rvert$, bằng các miền của @fig:venn-three.
3. Có bao nhiêu số nguyên từ 1 đến 1000 chia hết cho 2, cho 3 hoặc cho 5?
:::

::: exercise exr:sets-power-set-induction {level=3 lean=true}
Chứng minh @prop:sets-power-set-size theo một cách thứ hai. Cho $A$ có $n + 1$ phần tử, và cố định một phần tử $a \in A$. Chia các tập con của $A$ thành các tập con chứa $a$ và các tập con không chứa $a$. Chỉ ra rằng mỗi nhóm có số thành viên bằng số phần tử của $\mathcal{P}(A \setminus \{a\})$. Suy ra $\lvert \mathcal{P}(A) \rvert = 2 \lvert \mathcal{P}(A \setminus \{a\}) \rvert$. Chương 7 biến bước này thành một chứng minh bằng quy nạp. Trong Lean với Mathlib, kết quả cho một tập hữu hạn `s : Finset α` là bổ đề `Finset.card_powerset`; hãy tìm nó, và đọc phát biểu của nó.
:::

::: exercise exr:sets-no-universal-set {level=4 source=vanheijenoort1967}
Lá thư năm 1902 của Russell gửi Frege [@vanheijenoort1967, pages 124 to 125] chỉ ra rằng quy tắc của Frege dẫn tới một mâu thuẫn. Hãy dùng tiên đề tách ở @sec:russell-paradox: với mỗi tập hợp $A$ và mỗi tính chất $P$, $\{x \in A \mid P(x)\}$ là một tập hợp.

1. Cho $A$ là một tập hợp, và cho $R_A = \{x \in A \mid x \notin x\}$. Chứng minh rằng $R_A \notin A$.
2. Suy ra rằng không có tập hợp nào chứa mọi tập hợp làm phần tử.
3. Chứng minh rằng với mỗi tập hợp $A$, có một tập hợp không là phần tử của $A$, và tìm một tập như vậy khi $A = \{\varnothing\}$.
4. Giải thích vì sao bộ sưu tập mọi tập hợp có một phần tử không phải là một tập hợp. (Hãy chỉ ra rằng từ nó, cùng với hợp của một tập hợp các tập hợp, bạn có thể dựng một tập hợp của mọi tập hợp.)
:::

## Cùng trao đổi

- Thảo luận với một bạn học vì sao $\{1, 2\} = \{2, 1\}$ nhưng $(1, 2) \neq (2, 1)$. Tìm ba thứ trong đời sống hằng ngày mà thứ tự có ý nghĩa và ba thứ mà thứ tự không có ý nghĩa.
- Giải thích cho một người bạn sự khác nhau giữa $\in$ và $\subseteq$, bằng một chiếc hộp đựng các chiếc hộp. Sau đó hỏi họ xem $\varnothing \in \varnothing$ có đúng không, và $\varnothing \subseteq \varnothing$ có đúng không.
- Thảo luận vì sao một biểu đồ Venn có ba hình tròn chứng minh được một luật của ba tập hợp, và vì sao bốn hình tròn không đủ cho bốn tập hợp. Hãy thử vẽ bốn tập hợp với đủ mười sáu miền.
- Dạy cho một người khác chứng minh của $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ bằng hai bao hàm. Hãy để họ nói ra, ở mỗi bước, bước đó dùng luật nào của logic hay định nghĩa nào.
- Một dự án nhỏ: tìm các họ tập hợp mà một thư viện hay một cửa hàng dùng, chẳng hạn các cuốn sách trên mỗi giá hay các món hàng trong mỗi danh sách. Viết ra một số hợp và giao của chúng, và tìm hai tập rời nhau.
