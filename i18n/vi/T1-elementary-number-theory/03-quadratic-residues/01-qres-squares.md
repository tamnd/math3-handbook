---
title: Bình phương modulo một số nguyên tố
source: content/T1-elementary-number-theory/03-quadratic-residues/01-qres-squares.md
source_hash: "d4647fc1"
translator: agent
reviewed_by: ""
---

Trong suốt chương này, $p$ là một số nguyên tố lẻ. Số nguyên tố 2 thì đơn giản, vì mọi số nguyên đều $\equiv 0$ hoặc $1 \equiv 1^2$ modulo 2.

::: definition def:qres-residue (Thặng dư bậc hai)
Cho $p$ là một số nguyên tố lẻ và $a$ là một số nguyên với $p \nmid a$. Khi đó $a$ là một **thặng dư bậc hai** modulo $p$ nếu phương trình đồng dư $x^2 \equiv a \pmod p$ có nghiệm, và là một **phi thặng dư bậc hai** modulo $p$ nếu nó vô nghiệm.
:::

::: lean def:qres-residue
:::

Các bội của $p$ không là thặng dư cũng không là phi thặng dư. Việc $a$ có là thặng dư hay không chỉ phụ thuộc vào lớp của nó modulo $p$, nên ta liệt kê các lớp $1, \dots, p - 1$. Modulo 13, các thặng dư là 1, 3, 4, 9, 10, 12, như trong @fig:qres-opening. Modulo 17, bình phương của $1, \dots, 8$ là $1, 4, 9, 16, 8, 2, 15, 13$, nên các thặng dư là
$$
1, 2, 4, 8, 9, 13, 15, 16,
$$
và các phi thặng dư là 3, 5, 6, 7, 10, 11, 12, 14. Trong cả hai trường hợp, một nửa số phần tử khả nghịch là thặng dư.

::: proposition prop:qres-half (Một nửa số phần tử khả nghịch là số chính phương)
Cho $p$ là một số nguyên tố lẻ. Trong các số $1, \dots, p - 1$ có đúng $(p - 1)/2$ thặng dư bậc hai, là các lớp của $1^2, 2^2, \dots, \bigl(\frac{p-1}{2}\bigr)^2$. Mỗi thặng dư $a$ có đúng hai căn bậc hai modulo $p$, có dạng $x$ và $-x$.
:::

::: proof
Nếu $x^2 \equiv y^2 \pmod p$, thì $p \mid (x - y)(x + y)$, nên $y \equiv x$ hoặc $y \equiv -x$ theo bổ đề Euclid. Vì $p$ lẻ, $x \not\equiv -x$ với $p \nmid x$, nên mỗi thặng dư có đúng hai căn $\pm x$. Mọi phần tử khả nghịch đều $\equiv \pm x$ với một $x$ thỏa $1 \leq x \leq (p - 1)/2$. Vậy các thặng dư là bình phương của các $x$ này, và chúng khác nhau, vì $x \not\equiv \pm y$ với hai số khác nhau $x, y$ trong khoảng này.
:::

Chứng minh cũng giải thích vì sao bảng bình phương modulo 13 đọc từ hai đầu đều như nhau: $(p - x)^2 \equiv x^2$. Để liệt kê các thặng dư modulo $p$, chỉ cần bình phương $1, \dots, (p - 1)/2$.

## Thặng dư và căn nguyên thủy

Một căn nguyên thủy chia ngay các phần tử khả nghịch thành thặng dư và phi thặng dư. Cho $g$ là một căn nguyên thủy modulo $p$ (@thm:ord-primitive-p). Mọi phần tử khả nghịch đều là $g^k$ với một $k$ duy nhất thỏa $0 \leq k < p - 1$, là chỉ số của nó.

::: proposition prop:qres-even-index (Thặng dư là các lũy thừa chẵn)
Cho $g$ là một căn nguyên thủy modulo số nguyên tố lẻ $p$. Phần tử khả nghịch $g^k$ là một thặng dư bậc hai khi và chỉ khi $k$ chẵn. Do đó:

1. tích của hai thặng dư là một thặng dư;
2. tích của một thặng dư và một phi thặng dư là một phi thặng dư;
3. tích của hai phi thặng dư là một thặng dư.
:::

::: proof
Các lũy thừa chẵn $g^0, g^2, \dots, g^{p-3}$ là số chính phương, và có $(p - 1)/2$ lũy thừa như vậy. Chúng khác nhau, vì $g$ có cấp $p - 1$. Theo @prop:qres-half có đúng $(p - 1)/2$ thặng dư, nên đây là tất cả các thặng dư, và các lũy thừa lẻ là các phi thặng dư. Chỉ số cộng lại khi các phần tử khả nghịch được nhân với nhau (@prop:ord-index-rules), và tổng hai chỉ số là chẵn khi và chỉ khi cả hai cùng chẵn hoặc cùng lẻ.
:::

Đây là trường hợp $k = 2$ của @thm:ord-power-residue. Modulo 13, 2 là một căn nguyên thủy, và các lũy thừa của nó là $1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7$. Các vị trí chẵn cho $1, 4, 3, 12, 9, 10$, lại là các thặng dư. Quy tắc thứ ba thoạt đầu gây ngạc nhiên: hai phi thặng dư 2 và 5 modulo 13 có tích là 10, một thặng dư, vì $6^2 = 36 \equiv 10$.

::: pitfall pit:qres-composite (Quy tắc thứ ba cần một số nguyên tố)
Modulo một hợp số, quy tắc thứ ba có thể sai. Modulo 15, bình phương của các phần tử khả nghịch chỉ là 1 và 4. Vậy 2 và 7 không là bình phương của phần tử khả nghịch nào, và tích 14 của chúng cũng không. Các quy tắc đúng modulo $p$ vì các phần tử khả nghịch là lũy thừa của một căn nguyên thủy, và một nửa trong số đó là số chính phương.
:::

@fig:qres-pattern cho thấy các thặng dư với các số nguyên tố dưới 60. Mỗi hàng có một nửa ô tối. Với $p \equiv 1 \pmod 4$, mỗi hàng đọc từ hai đầu đều như nhau, nên $a$ và $p - a$ cùng là thặng dư hoặc cùng là phi thặng dư. Với $p \equiv 3 \pmod 4$, hai đầu ngược nhau. @sec:qres-minus-one-two giải thích điều này: $-1$ là một thặng dư khi và chỉ khi $p \equiv 1 \pmod 4$, và $p - a \equiv (-1) \cdot a$. Ngoài tính đối xứng này, không có quy luật nào xuất hiện, và @sec:qres-sums sẽ trở lại với điều này.

::: figure fig:qres-pattern {fig=t1-qres-pattern width=0.95}
Các thặng dư bậc hai modulo các số nguyên tố lẻ $p < 60$. Hàng $p$ có một ô cho mỗi $a = 1, \dots, p - 1$, tối với một thặng dư và nhạt với một phi thặng dư. Các số nguyên tố $p \equiv 1 \pmod 4$ có màu cam, và các hàng của chúng đối xứng qua điểm giữa.
:::

::: check chk:qres-squares
1. Hãy liệt kê các thặng dư bậc hai modulo 11 và modulo 19.
2. Modulo 17, 3 là một căn nguyên thủy. Những số nào trong 3, 9, 10 và 13 là thặng dư? Hãy dùng các lũy thừa $3^2 = 9$, $3^3 \equiv 10$ và $3^4 \equiv 13$.
3. Modulo 23, 5 là một phi thặng dư và 2 là một thặng dư. 10 có là thặng dư không? Còn 25 thì sao?
:::
