---
title: "Kraft và McMillan"
source: content/P5-information-theory/05-source-coding/03-srcd-kraft.md
source_hash: "b2fc72ec"
translator: agent
reviewed_by: ""
---

Một từ mã ngắn thì đắt. Nếu 0 là một từ mã của một mã tiền tố, thì không từ mã nào khác bắt đầu bằng 0, và một nửa của tập mọi từ bị mất. Hình ảnh các khoảng làm cho ý này trở nên chính xác.

Cho $u = u_1 u_2 \ldots u_l$ là một từ gồm các chữ số. Số ứng với từ này là $0.u = \sum_{i=1}^{l} u_i D^{-i}$, và khoảng của từ này là
$$ J(u) = \big[ \, 0.u, \; 0.u + D^{-l} \big) . $$ {#eq:srcd-word-interval}
Một số $t \in [0, 1)$ có các chữ số $t_1, t_2, \ldots$ trong cơ số $D$, với $t_i = \lfloor D^i t \rfloor - D \lfloor D^{i-1} t \rfloor$. Khi đó $J(u)$ là tập mọi $t \in [0, 1)$ có các chữ số bắt đầu bằng $u$, vì $t \in J(u)$ có nghĩa là $\lfloor D^l t \rfloor = D^l \cdot 0.u$.

::: lemma lem:srcd-intervals (Từ và khoảng) {lean="none: chưa có trong Mathlib ở dạng này"}
Nếu từ $u$ là đoạn đầu của từ $v$, thì $J(v) \subseteq J(u)$. Nếu không từ nào trong hai từ là đoạn đầu của từ kia, thì $J(u)$ và $J(v)$ không có điểm chung.
:::

::: proof
Nếu các chữ số của $t$ bắt đầu bằng $v$ và $u$ là đoạn đầu của $v$, thì các chữ số của $t$ bắt đầu bằng $u$. Nếu $t$ nằm trong cả hai khoảng, thì các chữ số của $t$ bắt đầu bằng $u$ và cũng bắt đầu bằng $v$, nên từ ngắn hơn là đoạn đầu của từ dài hơn.
:::

Vậy các từ mã của một mã tiền tố cho các khoảng không có điểm chung trong $[0, 1)$, và một từ có độ dài $l$ chiếm độ dài $D^{-l}$.

::: theorem thm:srcd-kraft (Bất đẳng thức Kraft) {lean="none: Mathlib có phần 1, còn phần 2 chưa được tìm thấy"}
1. Với các độ dài $\ell_x$ của một mã tiền tố, trên một bảng chữ cái hữu hạn hoặc đếm được, ta có $\sum_x D^{-\ell_x} \le 1$.
2. Cho $\ell_1, \ell_2, \ldots$ là một danh sách hữu hạn hoặc vô hạn các số nguyên $\ge 1$ với $\sum_i D^{-\ell_i} \le 1$. Khi đó tồn tại một mã tiền tố có các độ dài này.
:::

::: proof
*Phần 1.* Theo @lem:srcd-intervals, các khoảng $J(c(x))$ không có điểm chung, và chúng nằm trong $[0, 1)$. Vậy hữu hạn khoảng bất kỳ trong số đó có tổng độ dài không vượt quá 1. Tổng của các số hạng không âm là cận trên đúng của các tổng hữu hạn của nó.

*Phần 2.* Với mỗi $l$, có nhiều nhất $D^l$ số trong danh sách bằng $l$, vì mỗi số như vậy góp thêm $D^{-l}$ vào một tổng không vượt quá 1. Vậy chỉ có hữu hạn số không vượt quá $l$, kể cả trong một danh sách vô hạn. Do đó ta có thể đánh số danh sách theo thứ tự tăng dần, $\ell_1 \le \ell_2 \le \cdots$. Đặt $s_i = \sum_{j < i} D^{-\ell_j}$. Khi đó $s_i + D^{-\ell_i} \le 1$, nên $s_i < 1$. Với $j < i$ ta có $\ell_j \le \ell_i$, nên $s_i$ là một bội của $D^{-\ell_i}$. Gọi $c_i$ là từ gồm $\ell_i$ chữ số đầu tiên của $s_i$. Khi đó $0.c_i = s_i$ và $J(c_i) = [s_i, s_{i+1})$. Các khoảng này không có điểm chung. Theo @lem:srcd-intervals, không từ $c_i$ nào là đoạn đầu của một từ $c_j$ khác.
:::

@fig:srcd-kraft cho thấy cách dựng này với hai danh sách độ dài.

::: figure fig:srcd-kraft {fig=p5-srcd-kraft width=1.0}
Các từ mã dưới dạng các khoảng của khoảng đơn vị. Hàng trên có các độ dài 1, 2, 3, 3 và hai chữ số. Hàng dưới có các độ dài 1, 1, 2, 2, 2 và ba chữ số. Trong cả hai hàng, tổng Kraft bằng 1, và không còn chỗ nào trống.
:::

::: example ex:srcd-kraft (Từ các độ dài đến các từ)
Cho $D = 2$ và lấy các độ dài 1, 2, 3, 3. Tổng là $\frac12 + \frac14 + \frac18 + \frac18 = 1$. Các đầu mút trái là 0, $\frac12$, $\frac34$ và $\frac78$, và các từ là 0, 10, 110, 111. Cho $D = 3$ và lấy 1, 1, 2, 2, 2. Tổng là $\frac23 + \frac39 = 1$, và các từ là 0, 1, 20, 21, 22. Đây là hai hàng của @fig:srcd-kraft.

Các độ dài 1, 2, 2, 3 có tổng $\frac98$ với $D = 2$. Không mã tiền tố nào với hai chữ số có các độ dài này.
:::

Nếu tổng của một danh sách hữu hạn đúng bằng 1, thì các khoảng lấp đầy $[0, 1)$. Khi đó mỗi danh sách vô hạn các chữ số bắt đầu bằng một từ mã, và không thể thêm từ nào vào mã. Nếu tổng của một danh sách hữu hạn nhỏ hơn 1, thì còn một khoảng trống, và ta có thể thêm từ. Với một mã vô hạn, tổng bằng 1 cho biết ít hơn. Các từ 1, 01, 001, và cứ tiếp tục như vậy, có tổng $\frac12 + \frac14 + \frac18 + \cdots = 1$, nhưng danh sách $000\ldots$ không bắt đầu bằng từ nào trong số đó.

## Mọi mã đọc lại được

Một mã như $\{0, 01, 11\}$ giải mã được duy nhất nhưng không phải là mã tiền tố. Các mã loại này có thể có các từ ngắn hơn không? Brockway McMillan chứng minh rằng không thể. Ta trình bày chứng minh bằng cách đếm các văn bản gồm $k$ chữ cái.

::: theorem thm:srcd-mcmillan (McMillan) {lean="none: Mathlib có kết quả này cho các tập hữu hạn"}
Các độ dài của mỗi mã giải mã được duy nhất, trên một bảng chữ cái hữu hạn hoặc đếm được, thỏa mãn $\sum_x D^{-\ell_x} \le 1$.
:::

::: proof
Trước hết cho bảng chữ cái là hữu hạn, gọi $m$ là độ dài lớn nhất, và đặt $S = \sum_x D^{-\ell_x}$. Với $k \ge 1$, khai triển lũy thừa:
$$ S^k = \sum_{x_1, \ldots, x_k} D^{-(\ell_{x_1} + \cdots + \ell_{x_k})} = \sum_{l=k}^{km} N_l D^{-l} . $$ {#eq:srcd-power}
Ở đây $N_l$ là số văn bản gồm $k$ chữ cái có từ mã dài $l$. Các văn bản khác nhau có các từ mã khác nhau, và chỉ có $D^l$ từ có độ dài $l$. Vậy $N_l \le D^l$, mỗi số hạng không vượt quá 1, và $S^k \le km$ với mọi $k$. Nếu $S$ lớn hơn 1, thì $S^k$ sẽ tăng nhanh hơn mỗi bội của $k$. Vậy $S \le 1$.

Nếu bảng chữ cái là vô hạn đếm được, thì mỗi phần hữu hạn của mã cũng là một mã giải mã được duy nhất, nên mỗi tổng hữu hạn không vượt quá 1. Khi đó tổng toàn bộ không vượt quá 1.
:::

Chứng minh chỉ dùng tính giải mã được duy nhất cho các văn bản có cùng số chữ cái. Bản thân bất đẳng thức, cho mọi mã giải mã được duy nhất, là **bất đẳng thức McMillan**. Cùng với phần 2 của @thm:srcd-kraft, bất đẳng thức này nói rằng với mỗi mã giải mã được duy nhất, có một mã tiền tố có cùng các độ dài. Nếu ta chỉ quan tâm đến các độ dài, thì các mã tiền tố là đủ.

::: pitfall pit:srcd-kraft (Bất đẳng thức nói về các độ dài)
Các từ 0, 00, 11 có tổng $\frac12 + \frac14 + \frac14 = 1$, nhưng 00 có hai cách đọc. Bất đẳng thức không bao giờ chứng minh rằng một tập từ cho trước là một mã tốt. Nó nói rằng có một mã tốt nào đó có các độ dài này, ở đây là 0, 10, 11.
:::

::: check chk:srcd-kraft
1. Một mã với $D = 2$ có các độ dài 2, 2, 3, 3, 3, và mọi từ khác có độ dài 4. Có bao nhiêu từ có độ dài 4 nếu tổng bằng 1?
2. Một mã với $D = 3$ có năm từ, và tổng Kraft bằng 1. Tìm các độ dài.
3. Trong @eq:srcd-power, $N_l$ bằng bao nhiêu với mã $\{0, 10, 11\}$ và $k = 2$?
:::
