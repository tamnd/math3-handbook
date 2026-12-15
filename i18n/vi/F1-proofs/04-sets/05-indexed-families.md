---
title: Họ các tập hợp được đánh chỉ số
source: content/F1-proofs/04-sets/05-indexed-families.md
source_hash: "2bc023d4"
translator: agent
reviewed_by: ""
---

Hợp của hai tập hợp mở rộng được cho ba tập hợp, và theo @prop:sets-basic-laws thì dấu ngoặc không quan trọng. Ta thường cần hợp của nhiều tập hợp cùng lúc, thậm chí của vô hạn tập hợp. Ta đặt tên cho mỗi tập hợp bằng một chỉ số, như $A_1, A_2, A_3, \dots$, rồi lấy hợp của tất cả chúng.

::: definition def:indexed-union (Hợp và giao của một họ)
Cho $I$ là một tập hợp, và với mỗi $i \in I$, cho $A_i$ là một tập hợp. Các tập $A_i$ tạo thành một **họ được đánh chỉ số** $(A_i)_{i \in I}$ với tập chỉ số $I$. Hợp và giao của họ là
$$ \bigcup_{i \in I} A_i = \{x \mid x \in A_i \text{ với ít nhất một } i \in I\}, \qquad \bigcap_{i \in I} A_i = \{x \mid x \in A_i \text{ với mọi } i \in I\} . $$
Với giao, ta đòi hỏi $I$ khác rỗng.
:::

Hợp của một họ ứng với lượng từ “tồn tại”, còn giao ứng với “với mọi”, của Chương 2. Khi $I = \{1, 2\}$, hợp của họ là $A_1 \cup A_2$, và giao là $A_1 \cap A_2$. Vậy định nghĩa này mở rộng các phép toán của @sec:set-operations. Khi $I = \{1, 2, 3, \dots\}$, ta cũng viết $\bigcup_{n=1}^{\infty} A_n$ và $\bigcap_{n=1}^{\infty} A_n$. Ký hiệu $\infty$ ở trên chỉ nói rằng chỉ số chạy qua mọi số nguyên dương.

Vì sao ta cần $I \neq \varnothing$ cho giao? Nếu $I$ rỗng, thì mệnh đề “$x \in A_i$ với mọi $i \in I$” đúng một cách trống rỗng với mọi đối tượng $x$. Khi đó giao sẽ chứa mọi đối tượng, và @sec:russell-paradox chỉ ra rằng một bộ sưu tập như vậy không phải là một tập hợp. Bên trong một tập vũ trụ $U$, ta có thể quy ước rằng giao của họ rỗng là $U$, nhưng ta không cần điều này.

::: example ex:sets-finite-family (Một họ gồm ba tập hợp)
Cho $A_1 = \{1, 2\}$, $A_2 = \{2, 3, 4\}$ và $A_3 = \{3, 4, 5, 6\}$, một họ với $I = \{1, 2, 3\}$. Hợp của họ là $\{1, 2, 3, 4, 5, 6\}$. Giao của họ là rỗng: không có số nào thuộc cả ba tập. Thế nhưng hai tập liên tiếp bất kỳ của họ đều giao nhau, vì $A_1 \cap A_2 = \{2\}$ và $A_2 \cap A_3 = \{3, 4\}$. Một phần tử phải vượt qua mọi phép thử thì mới thuộc giao.
:::

## Họ các khoảng

Các họ vô hạn cho những kết quả thú vị nhất. Sau đây là hai kết quả như vậy, với các khoảng của trục số.

::: example ex:sets-union-intervals (Một hợp các khoảng)
Với $n = 2, 3, 4, \dots$, cho $A_n = (\tfrac1n, 1]$. Ta khẳng định
$$ \bigcup_{n=2}^{\infty} \left(\tfrac1n, 1\right] = (0, 1] . $$
@fig:indexed-union vẽ các khoảng đầu tiên. Chúng lớn dần về bên trái, và không bao giờ chạm tới 0.

Trước hết là bao hàm $\subseteq$. Lấy $x$ thuộc hợp. Khi đó $x \in (\tfrac1n, 1]$ với một $n \geq 2$ nào đó. Vậy $0 < \tfrac1n < x \leq 1$, và $x \in (0, 1]$.

Bây giờ là bao hàm $\supseteq$. Lấy $x \in (0, 1]$. Khi đó $1/x$ là một số thực dương, và có một số nguyên $n$ với $n \geq 2$ và $n > 1/x$. Khi đó $\tfrac1n < x$, nên $x \in (\tfrac1n, 1] = A_n$, và $x$ thuộc hợp. Số 0 không thuộc $A_n$ nào, nên hợp không chứa nó.
:::

::: figure fig:indexed-union {fig=f1-indexed-union width=0.9}
Các khoảng $A_n = (\tfrac1n, 1]$ với $n$ từ $2$ đến $8$, mỗi khoảng mở ở đầu mút bên trái và đóng tại 1. Thanh dưới cùng là hợp của chúng theo mọi $n \geq 2$, tức là khoảng $(0, 1]$, mở tại 0.
:::

Chứng minh đã dùng một tính chất của các số thực: với mỗi số thực $t$, có một số nguyên $n > t$. Tính chất này là tính chất Archimedes. Bạn đã biết nó từ chương trình phổ thông, và tập sách về số thực chứng minh nó từ các tiên đề của $\mathbb{R}$.

::: example ex:sets-intersection-intervals (Một giao rỗng)
Với $n = 1, 2, 3, \dots$, cho $B_n = (0, \tfrac1n)$. Ta khẳng định
$$ \bigcap_{n=1}^{\infty} \left(0, \tfrac1n\right) = \varnothing . $$
Giả sử có một $x$ nào đó nằm trong giao. Khi đó $x \in B_1$, nên $x > 0$. Lấy một số nguyên $n > 1/x$. Khi đó $\tfrac1n < x$, nên $x \notin B_n$, và rốt cuộc $x$ không nằm trong giao. Đây là một mâu thuẫn, nên giao là rỗng.
:::

@fig:indexed-intersection vẽ các thanh $B_n$. Mỗi số dương đều rời khỏi các thanh tại một lúc nào đó: số $x = 0.3$ thuộc $B_1$, $B_2$ và $B_3$, nhưng không thuộc $B_4 = (0, 0.25)$. Hãy so sánh điều này với một phần hữu hạn của họ. Với mỗi $N$, giao $B_1 \cap \dots \cap B_N$ là $B_N = (0, \tfrac1N)$, một tập khác rỗng. Vậy mỗi phần hữu hạn của họ có giao khác rỗng, trong khi cả họ lại có giao rỗng. Các họ vô hạn có thể vận hành theo những cách mà các họ hữu hạn không thể.

::: figure fig:indexed-intersection {fig=f1-indexed-intersection width=0.9}
Các khoảng $B_n = (0, \tfrac1n)$ với $n$ từ $1$ đến $7$, mở ở cả hai đầu mút. Đường nét đứt tại $x = 0.3$ cắt $B_1$, $B_2$ và $B_3$, nhưng không cắt $B_4$, vì $\tfrac14 < 0.3$. Không có số nào nằm trong mọi thanh.
:::

## Các luật De Morgan cho họ

Các luật của @sec:set-algebra mở rộng được cho các họ. Sau đây là các luật De Morgan. Chứng minh của chúng dùng phủ định của lượng từ ở Chương 2 thay cho các luật De Morgan của “và” và “hoặc”.

::: proposition prop:sets-de-morgan-families (Các luật De Morgan cho họ)
Cho $(A_i)_{i \in I}$ là một họ các tập con của một tập vũ trụ $U$, với $I \neq \varnothing$. Khi đó
$$ \Bigl(\bigcup_{i \in I} A_i\Bigr)^{c} = \bigcap_{i \in I} A_i^{c} \quad\text{và}\quad \Bigl(\bigcap_{i \in I} A_i\Bigr)^{c} = \bigcup_{i \in I} A_i^{c} . $$
:::

::: proof
Với mỗi $x \in U$, mệnh đề $x \notin \bigcup_i A_i$ nghĩa là “không phải (có một $i$ với $x \in A_i$)”. Theo quy tắc phủ định ở Chương 2, điều này là “với mọi $i$, $x \notin A_i$”, nghĩa là $x \in \bigcap_i A_i^{c}$. Luật thứ hai suy ra theo cùng cách từ phủ định của “với mọi”.
:::

::: lean prop:sets-de-morgan-families
:::

Tập chỉ số có thể là một tập hợp bất kỳ, không chỉ là một tập các số nguyên. Với mỗi số thực $r$, đường thẳng $L_r = \{(x, y) \in \mathbb{R}^2 \mid y = x + r\}$ là một tập hợp các điểm, và $(L_r)_{r \in \mathbb{R}}$ là một họ với tập chỉ số $\mathbb{R}$. Hợp của họ này là cả mặt phẳng, và hai đường thẳng khác nhau của họ thì rời nhau. Chương 5 chỉ ra rằng một họ là một hàm đi từ tập chỉ số và lấy giá trị là các tập hợp.

::: check chk:sets-families
1. Cho $A_n = \{n, n + 1\}$ với $n \in \mathbb{N}$. Tìm $\bigcup_{n \in \mathbb{N}} A_n$ và $A_3 \cap A_4$.
2. Tìm $\bigcup_{n=1}^{\infty} [0, n]$ và $\bigcap_{n=1}^{\infty} [0, \tfrac1n]$.
3. Vì sao giao ở câu 2 khác rỗng, trong khi giao của @ex:sets-intersection-intervals là rỗng?
:::
