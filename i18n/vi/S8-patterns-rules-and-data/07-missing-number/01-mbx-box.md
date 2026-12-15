---
title: Một ô trống thay cho một số
source: content/S8-patterns-rules-and-data/07-missing-number/01-mbx-box.md
source_hash: "a5739eb4"
translator: agent
reviewed_by: ""
---

Câu $\square + 7 = 15$ của Ben có một dấu bằng, nên nó nói rằng hai thứ là cùng một số. Một câu như thế là một phương trình. Ô trống thay cho một số mà bạn chưa biết: đó là ẩn. Giải phương trình là tìm số làm cho câu đó đúng.

Bạn đã biết các ô trống với một bước từ S1, S2 và S3. Hãy nghĩ đến các phần và tổng thể (@sec:find-a-part). Trong $\square + 7 = 15$, tổng thể là 15 và một phần là 7. Vậy ô trống là phần kia: $15 - 7 = 8$. @fig:mbx-box cho thấy một sơ đồ đoạn thẳng cho mỗi loại trong bốn loại ô trống với một bước.

::: figure fig:mbx-box {fig=s8-mbx-box width=1}
Một sơ đồ đoạn thẳng cho mỗi loại ô trống. (a) Ô trống và 7 làm thành 15. (b) Lấy 4 ra khỏi ô trống thì còn 9: ô trống là tổng thể. (c) 4 ô trống bằng nhau làm thành 28. (d) Ô trống được chia thành 3 phần bằng nhau, mỗi phần là 6.
:::

::: proposition prop:mbx-one-step (Làm ngược một bước)
Để tìm ô trống, hãy làm bước ngược lại với vế kia:

- nếu $\square + a = b$, thì $\square = b - a$;
- nếu $\square - a = b$, thì $\square = b + a$;
- nếu $a \times \square = b$, thì $\square = b \div a$;
- nếu $\square \div a = b$, thì $\square = b \times a$.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn các sơ đồ đoạn thẳng. Ở (a), 15 là tổng thể và ô trống là một phần, nên hãy bớt đi phần kia. Ở (b), ô trống là tổng thể, và các phần của nó là 9 và 4, nên hãy cộng chúng lại. Ở (c), 28 được chia thành 4 phần bằng nhau, và ô trống là một phần, nên hãy chia cho 4. Ở (d), ô trống được chia thành 3 phần bằng nhau, mỗi phần là 6, nên ô trống bằng 3 lần 6.
:::

Ô trống cũng có thể là một chữ cái (@sec:ltr-number). Phương trình $n + 7 = 15$ nói cùng một điều như $\square + 7 = 15$, và $n = 8$. Một chữ cái có ích khi bạn có nhiều hơn một ẩn, hoặc khi ẩn nằm trong một quy tắc.

::: example ex:mbx-four (Bốn ô trống)
(a) $\square + 26 = 40$, nên $\square = 40 - 26 = 14$. (b) $\square - 15 = 27$, nên $\square = 27 + 15 = 42$. (c) $6 \times \square = 54$, nên $\square = 54 \div 6 = 9$. (d) $\square \div 5 = 7$, nên $\square = 7 \times 5 = 35$. Để kiểm tra, hãy đặt số đó vào ô trống: $14 + 26 = 40$, $42 - 15 = 27$, $6 \times 9 = 54$ và $35 \div 5 = 7$.
:::

::: pitfall pit:mbx-answer-sign (Dấu bằng không có nghĩa là "đáp số là")
Với $8 + 4 = \square + 5$, Ben viết 12 vào ô trống. Nhưng dấu bằng nói rằng hai vế là cùng một số. Vế trái là 12, nên $\square + 5$ phải bằng 12, và ô trống là 7. Hai đoạn thẳng ở @fig:mbx-equal dài bằng nhau.
:::

::: figure fig:mbx-equal {fig=s8-mbx-equal width=0.58}
Đoạn thẳng của $8 + 4$ và đoạn thẳng của $\square + 5$ đều dài 12. Vậy ô trống là 7.
:::

::: check chk:mbx-box
1. Tìm ô trống. (a) $\square + 18 = 50$ (b) $\square - 9 = 23$ (c) $7 \times \square = 63$ (d) $\square \div 4 = 12$
2. Tìm ô trống: $6 + 9 = \square + 10$.
3. Tìm $n$: $n - 25 = 75$.
:::
