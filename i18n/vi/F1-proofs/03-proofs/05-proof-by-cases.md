---
title: Chứng minh chia trường hợp và chứng minh vét cạn
source: content/F1-proofs/03-proofs/05-proof-by-cases.md
source_hash: "7ec06277"
translator: agent
reviewed_by: ""
---

Đôi khi một lập luận không dùng được cho mọi đối tượng, nhưng hai lập luận thì được: một cho các số nguyên chẵn và một cho các số nguyên lẻ. Theo @prop:even-or-odd, mỗi số nguyên thuộc một trong hai nhóm đó. Vậy nếu khẳng định đúng trong mỗi nhóm, thì nó đúng với mọi số nguyên.

Một **chứng minh chia trường hợp** tách giả thiết thành các trường hợp phủ hết mọi khả năng, và chứng minh kết luận trong từng trường hợp. Logic đứng sau nó là một hằng đúng theo nghĩa của Chương 1:
$$ \bigl( (P_1 \Rightarrow Q) \wedge (P_2 \Rightarrow Q) \bigr) \Rightarrow \bigl( (P_1 \vee P_2) \Rightarrow Q \bigr) . $$
Bạn có thể kiểm tra nó bằng một bảng chân trị tám hàng. Điều tương tự đúng với ba trường hợp hoặc nhiều hơn.

::: proposition prop:pf-consecutive-product (Hai số nguyên liên tiếp)
Với mỗi số nguyên $n$, tích $n(n + 1)$ là số chẵn.
:::

::: proof
Cho $n$ là một số nguyên. Theo @prop:even-or-odd, $n$ chẵn hoặc $n$ lẻ.

Trường hợp 1: $n$ chẵn, chẳng hạn $n = 2k$. Khi đó $n(n + 1) = 2 \cdot k(2k + 1)$, và $k(2k + 1)$ là một số nguyên, nên $n(n + 1)$ là số chẵn.

Trường hợp 2: $n$ lẻ, chẳng hạn $n = 2k + 1$. Khi đó $n + 1 = 2k + 2 = 2(k + 1)$, và $n(n + 1) = 2 \cdot (2k + 1)(k + 1)$ là số chẵn.

Hai trường hợp phủ hết mọi số nguyên, nên $n(n + 1)$ là số chẵn với mỗi số nguyên $n$.
:::

::: lean prop:pf-consecutive-product
:::

@fig:pf-cases-tree vẽ chứng minh thành một cây. Gốc là giả thiết, mỗi nhánh là một trường hợp, và mọi nhánh đều phải kết thúc ở kết luận.

::: figure fig:pf-cases-tree {fig=f1-cases-tree width=0.75}
Một chứng minh chia trường hợp rằng $n(n + 1)$ là số chẵn. Các số nguyên tách thành các số chẵn và các số lẻ, và mỗi nhánh đều đi tới kết luận.
:::

::: example ex:pf-squares-mod-four (Bình phương và số 4)
Khẳng định: với mỗi số nguyên $n$, bình phương $n^2$ có dạng $4j$ hoặc $4j + 1$ với một số nguyên $j$.

Trường hợp 1: $n = 2k$. Khi đó $n^2 = 4k^2$, tức là $4j$ với $j = k^2$.

Trường hợp 2: $n = 2k + 1$. Khi đó $n^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1$, tức là $4j + 1$ với $j = k^2 + k$.

Vậy không bình phương nào có dạng $4j + 2$ hoặc $4j + 3$. Chẳng hạn, $4 \cdot 500 + 3 = 2003$ không phải là một số chính phương, và bạn biết điều này mà không cần máy tính.
:::

## Chứng minh vét cạn

Khi chỉ có hữu hạn trường hợp, bạn có thể kiểm tra từng trường hợp. Một **chứng minh vét cạn** là một chứng minh chia trường hợp, trong đó mỗi trường hợp là một đối tượng, hoặc một nhóm nhỏ các đối tượng, mà ta kiểm tra bằng tính toán.

::: example ex:pf-last-digit (Chữ số tận cùng của một bình phương)
Khẳng định: không có bình phương nào của một số nguyên tận cùng bằng chữ số 2, 3, 7 hoặc 8.

Viết $n = 10a + b$, trong đó $b$ là chữ số tận cùng của $n$ (với $n \ge 0$). Khi đó
$$ n^2 = 100a^2 + 20ab + b^2 = 10(10a^2 + 2ab) + b^2 , $$
nên $n^2$ có cùng chữ số tận cùng với $b^2$. Có mười trường hợp cho $b$:

| $b$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $b^2$ | 0 | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 |
| chữ số tận cùng | 0 | 1 | 4 | 9 | 6 | 5 | 6 | 9 | 4 | 1 |

Các chữ số tận cùng là 0, 1, 4, 5, 6 và 9. Không chữ số nào trong đó là 2, 3, 7 hay 8. Với $n$ âm, ta có $n^2 = (-n)^2$ với $-n > 0$, nên khẳng định đúng với mọi số nguyên.
:::

Chứng minh có mười trường hợp, và tất cả đều được kiểm tra. Đó là một chứng minh, khác với những lần kiểm tra ở phần mở đầu chương: ở đây các trường hợp phủ hết mọi số nguyên, vì mỗi số nguyên có một trong mười chữ số tận cùng. Một máy tính có thể thực hiện một chứng minh vét cạn với hàng triệu trường hợp. Khi đó phần khó là lập luận rằng các trường hợp phủ hết mọi khả năng.

::: pitfall pit:pf-missing-case (Một trường hợp bị thiếu)
“Cho $x$ là một số thực. Nếu $x > 0$ thì ... . Nếu $x < 0$ thì ... .” Chứng minh này quên mất $x = 0$. Trước khi bắt đầu xét các trường hợp, hãy viết ra vì sao chúng phủ hết mọi khả năng, như ta đã làm với @prop:even-or-odd ở trên. Trường hợp mà bạn quên thường lại chính là trường hợp khẳng định sai.
:::

::: check chk:pf-cases
1. Chứng minh rằng $n^2 + n + 1$ là số lẻ với mỗi số nguyên $n$, bằng hai trường hợp.
2. Chứng minh rằng $|x| \ge x$ với mỗi số thực $x$. Bạn dùng những trường hợp nào?
3. 4444447 có phải là một số chính phương không? Hãy trả lời bằng @ex:pf-squares-mod-four hoặc @ex:pf-last-digit.
:::
