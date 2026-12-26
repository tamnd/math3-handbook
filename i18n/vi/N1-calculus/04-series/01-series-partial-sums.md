---
title: Chuỗi và các tổng riêng của nó
source: content/N1-calculus/04-series/01-series-partial-sums.md
source_hash: "85d4e1f2"
translator: agent
reviewed_by: ""
---

Bạn đi về phía một bức tường cách 1 mét. Trước hết bạn đi một nửa quãng đường, rồi một nửa phần còn lại, rồi một nửa của phần đó. Sau $n$ bước, bạn đã đi được
$$ s_n = \frac12 + \frac14 + \dots + \frac1{2^n} = 1 - \frac1{2^n} $$
mét, vì phần còn lại là $1/2^n$. @fig:ser-geometric-squares cho thấy cùng tổng này dưới dạng các mảnh của một hình vuông đơn vị: mỗi mảnh bằng một nửa phần còn lại. Các số $s_1, s_2, s_3, s_4$ là $0.5$, $0.75$, $0.875$, $0.9375$. Chúng không bao giờ đạt tới 1, nhưng tới gần 1 bao nhiêu cũng được, nên $s_n \to 1$. Vì thế, nói rằng tổng vô hạn $\tfrac12 + \tfrac14 + \tfrac18 + \dots$ bằng 1 là điều tự nhiên.

::: figure fig:ser-geometric-squares {fig=n1-geometric-squares width=0.5}
Hình vuông đơn vị được cắt thành các mảnh có diện tích $\tfrac12, \tfrac14, \tfrac18, \dots$: mỗi mảnh bằng một nửa phần còn lại. Sau $n$ mảnh, phần còn lại có diện tích $1/2^n$, nên tổng các diện tích bằng 1.
:::

Ý tưởng chung cũng như vậy. Ta không thể cộng vô hạn số, nhưng với mỗi $n$ ta có thể cộng $n$ số đầu tiên, rồi hỏi xem các tổng hữu hạn này có giới hạn hay không.

::: definition def:series (Chuỗi)
Cho $(a_n)_{n \ge 1}$ là một dãy số thực. **Chuỗi** với các số hạng $a_n$ là cặp gồm dãy này và dãy các tổng riêng của nó (@def:partial-sum). Ta viết chuỗi đó là
$$ \sum_{n=1}^{\infty} a_n \quad\text{hoặc}\quad a_1 + a_2 + a_3 + \cdots . $$
:::

::: lean def:series
:::

::: definition def:partial-sum (Tổng riêng)
**Tổng riêng** thứ $n$ của chuỗi $\sum_{n=1}^\infty a_n$ là tổng hữu hạn
$$ s_n = a_1 + a_2 + \dots + a_n = \sum_{k=1}^{n} a_k . $$
:::

::: lean def:partial-sum
:::

::: definition def:series-converges (Chuỗi hội tụ, tổng)
Chuỗi $\sum_{n=1}^\infty a_n$ là một **chuỗi hội tụ**, hay hội tụ, khi dãy các tổng riêng $(s_n)$ của nó hội tụ. Giới hạn $L = \lim_{n \to \infty} s_n$ là tổng của chuỗi, và ta viết $\sum_{n=1}^\infty a_n = L$. Một chuỗi không hội tụ thì phân kỳ. Nếu $s_n \to \infty$, ta nói chuỗi phân kỳ ra $\infty$ và viết $\sum_{n=1}^\infty a_n = \infty$.
:::

::: lean def:series-converges
:::

Vậy một chuỗi là một dãy dưới dạng khác. Các số hạng cho ta các tổng riêng bằng phép cộng, $s_n = s_{n-1} + a_n$, và các tổng riêng cho lại các số hạng bằng phép trừ, $a_n = s_n - s_{n-1}$ (với $s_0 = 0$). Mỗi khẳng định về chuỗi là một khẳng định về dãy $(s_n)$, và @def:sequence-limit cho biết giới hạn của dãy này nghĩa là gì: với mỗi $\varepsilon > 0$ có một $N$ sao cho $|s_n - L| < \varepsilon$ với mọi $n \ge N$.

Ký hiệu $\sum_{n=1}^\infty a_n$ có hai vai trò. Nó gọi tên chuỗi, dù chuỗi hội tụ hay không, và nó gọi tên tổng khi tổng tồn tại. Ngữ cảnh luôn cho biết đó là vai trò nào. Một chuỗi cũng có thể bắt đầu từ $n = 0$ hoặc từ một chỉ số khác, như $\sum_{n=0}^\infty r^n$; khi đó $s_n$ là tổng các số hạng có chỉ số tới $n$.

## Chuỗi hình học

Quãng đường đi tới bức tường là một trường hợp của một họ chuỗi xuất hiện trong mọi chương sau. Với một số thực $r$, **chuỗi hình học** với công bội $r$ là
$$ \sum_{n=0}^{\infty} r^n = 1 + r + r^2 + r^3 + \cdots . $$

::: proposition prop:ser-geometric (Chuỗi hình học)
Cho $r$ là một số thực. Nếu $|r| < 1$, chuỗi hình học hội tụ và
$$ \sum_{n=0}^{\infty} r^n = \frac{1}{1 - r} . $$ {#eq:ser-geometric}
Nếu $|r| \ge 1$, chuỗi hình học phân kỳ.
:::

::: proof
Với $r \neq 1$, nhân tổng riêng $s_n = 1 + r + \dots + r^n$ với $1 - r$. Mọi số hạng triệt tiêu theo từng cặp, trừ số hạng đầu và số hạng cuối:
$$ (1 - r)s_n = (1 + r + \dots + r^n) - (r + r^2 + \dots + r^{n+1}) = 1 - r^{n+1} . $$
Vậy $s_n = (1 - r^{n+1})/(1 - r)$. Nếu $|r| < 1$ thì $r^{n+1} \to 0$ theo @prop:geometric-sequence-limit, và các quy tắc tính giới hạn (@thm:limit-algebra) cho $s_n \to 1/(1 - r)$.

Nếu $|r| \ge 1$ thì $|r^n| = |r|^n \ge 1$ với mọi $n$, nên các số hạng không dần tới 0. Một chuỗi có số hạng không dần tới 0 thì phân kỳ, như @prop:ser-terms-to-zero ở mục sau chỉ ra. (Với $r = 1$, ta cũng thấy trực tiếp điều này: $s_n = n + 1 \to \infty$.)
:::

::: lean prop:ser-geometric
:::

Quãng đường tới bức tường là trường hợp $r = \tfrac12$ bỏ đi số hạng đầu: $\sum_{n=1}^\infty (1/2)^n = 1/(1 - \tfrac12) - 1 = 1$. Hai ví dụ nữa cho thấy công thức được dùng thế nào.

::: example ex:ser-decimal (Một số thập phân tuần hoàn)
Số thập phân $0.\overline{36} = 0.363636\ldots$ có nghĩa là chuỗi $\tfrac{36}{100} + \tfrac{36}{100^2} + \tfrac{36}{100^3} + \cdots$. Chuỗi này bằng $\tfrac{36}{100}$ nhân với chuỗi hình học có $r = \tfrac1{100}$, nên tổng của nó là
$$ \frac{36}{100} \cdot \frac{1}{1 - \frac{1}{100}} = \frac{36}{99} = \frac{4}{11} . $$
Tương tự, $0.999\ldots = \tfrac{9}{10} \cdot \tfrac{1}{1 - 1/10} = 1$. Hai số thập phân $0.999\ldots$ và $1.000\ldots$ chỉ cùng một số thực.
:::

::: example ex:ser-telescoping (Một chuỗi rút gọn)
Các số hạng của $\sum_{n=1}^\infty \frac{1}{n(n + 1)}$ tách được thành $\frac{1}{n(n+1)} = \frac1n - \frac1{n+1}$. Trong tổng riêng, mỗi $-\tfrac1{k+1}$ triệt tiêu với $+\tfrac1{k+1}$ đứng ngay sau nó:
$$ s_n = \Bigl(1 - \frac12\Bigr) + \Bigl(\frac12 - \frac13\Bigr) + \dots + \Bigl(\frac1n - \frac1{n+1}\Bigr) = 1 - \frac{1}{n + 1} . $$
Vậy $s_n \to 1$ và $\sum_{n=1}^\infty \frac{1}{n(n+1)} = 1$. Một chuỗi có các tổng riêng thu gọn lại như thế được gọi là chuỗi rút gọn. Đây là một trong số ít loại chuỗi mà ta tính được tổng bằng tay.
:::

::: example ex:ser-grandi (Một chuỗi có các tổng riêng bị chặn nhưng phân kỳ)
Các tổng riêng của $1 - 1 + 1 - 1 + \cdots$ là $1, 0, 1, 0, \dots$. Chúng nằm giữa 0 và 1, nhưng không có giới hạn, nên chuỗi phân kỳ. Nhóm các số hạng theo từng cặp thành $(1 - 1) + (1 - 1) + \cdots$ thì được 0, còn nhóm thành $1 + (-1 + 1) + \cdots$ thì được 1. Cả hai cách nhóm đều là những chuỗi mới với các tổng riêng khác, nên chúng không cho biết gì về chuỗi ban đầu.
:::

## Các quy tắc cho chuỗi hội tụ

Có thể cộng hai chuỗi hội tụ theo từng số hạng, và có thể nhân một chuỗi hội tụ với một hằng số. Cả hai quy tắc đều suy ra từ các quy tắc tương ứng cho dãy.

::: proposition prop:ser-linear (Tổng và bội của chuỗi)
Cho $\sum a_n = A$ và $\sum b_n = B$ là các chuỗi hội tụ, và $c$ là một số thực. Khi đó $\sum (a_n + b_n)$ và $\sum c\,a_n$ hội tụ, và
$$ \sum_{n=1}^\infty (a_n + b_n) = A + B, \qquad \sum_{n=1}^\infty c\,a_n = cA . $$
:::

::: proof
Các tổng riêng của $\sum (a_n + b_n)$ là $\sum_{k=1}^n (a_k + b_k) = \sum_{k=1}^n a_k + \sum_{k=1}^n b_k$, tức là tổng các tổng riêng của hai chuỗi. Theo @thm:limit-algebra, chúng dần tới $A + B$. Các tổng riêng của $\sum c\,a_n$ bằng $c$ nhân các tổng riêng của $\sum a_n$, nên dần tới $cA$.
:::

::: lean prop:ser-linear
:::

Các số hạng đầu của một chuỗi làm thay đổi tổng của nó nhưng không làm thay đổi tính hội tụ. Nhờ đó, trong các tiêu chuẩn ở phần sau, ta có thể nói “các số hạng thỏa điều này với $n \ge N$”.

::: proposition prop:ser-tail (Một chuỗi và các phần đuôi của nó)
Cho $N \ge 1$. Chuỗi $\sum_{n=1}^\infty a_n$ hội tụ khi và chỉ khi phần đuôi $\sum_{n=N+1}^\infty a_n$ hội tụ, và khi đó
$$ \sum_{n=1}^\infty a_n = (a_1 + \dots + a_N) + \sum_{n=N+1}^\infty a_n . $$
Nói riêng, các phần đuôi $\sum_{n=N+1}^\infty a_n$ của một chuỗi hội tụ dần tới 0 khi $N \to \infty$.
:::

::: proof
Với $n > N$, tổng riêng $t_n = a_{N+1} + \dots + a_n$ của phần đuôi bằng $s_n - s_N$, trong đó $s_N$ là một số cố định. Vậy $(t_n)$ hội tụ khi và chỉ khi $(s_n)$ hội tụ, và $\lim t_n = \lim s_n - s_N$. Nếu tổng là $L$ thì phần đuôi sau $N$ có tổng $L - s_N$, và tổng này dần tới $L - L = 0$.
:::

::: lean prop:ser-tail
:::

::: pitfall pit:ser-sequence-or-series
Một chuỗi và dãy các số hạng của nó là hai thứ khác nhau. Dãy $1/n$ hội tụ về 0; chuỗi $\sum 1/n$ phân kỳ, như mục sau chỉ ra. Dãy $1, -1, 1, -1, \dots$ phân kỳ, và chuỗi tương ứng cũng vậy. Khi đọc chữ “hội tụ”, bạn hãy kiểm tra xem nó nói về các số hạng $a_n$ hay về các tổng riêng $s_n$.
:::

::: check chk:ser-partial-sums
1. Tìm bốn tổng riêng đầu tiên của $\sum_{n=1}^\infty (-\tfrac13)^n$, và tổng của chuỗi.
2. Viết $0.\overline{7}$ và $0.1\overline{2} = 0.1222\ldots$ thành phân số bằng một chuỗi hình học.
3. Các tổng riêng của một chuỗi là $s_n = 3 - 2/n$. Tìm $a_1$, số hạng tổng quát $a_n$ với $n \ge 2$, và tổng của chuỗi.
:::
