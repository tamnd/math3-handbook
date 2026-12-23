---
title: "Các nghiệm không nhìn thấy được modulo 2"
source: content/T5-local-fields/03-hensels-lemma/01-lhen-opening.md
source_hash: "448b817e"
translator: agent
reviewed_by: ""
---

Ta xem lại đa thức ở phần mở đầu,
$$ P(x) = x^3 + x^2 - 2x + 8 . $$ {#eq:lhen-cubic}
Đa thức này gắn với trường bậc ba của Dedekind trong T2 (@prop:ramk-no-power-basis): nếu $a$ là một nghiệm của $x^3 - x^2 - 2x - 8$ thì $-a$ là một nghiệm của $P(x)$. $P(x)$ có bao nhiêu nghiệm trong $\mathbb{Z}_2$?

Modulo $2$, ta có $P(x) \equiv x^2(x + 1)$. Nghiệm $1$ là nghiệm đơn, nên @thm:padl-hensel nâng nó thành một nghiệm trong $\mathbb{Z}_2$. Nghiệm $0$ là nghiệm kép. Nó có thể che giấu hai nghiệm, hoặc một nghiệm kép, hoặc không có nghiệm nào cả.

Ta xét các lũy thừa cao hơn của $2$. Một nghiệm trong $\mathbb{Z}_2$ cho một nghiệm của $P(x) \equiv 0$ modulo mỗi lũy thừa $2^m$. Các nghiệm modulo $4$ là $0$, $1$ và $2$. Modulo $8$, chúng là $0, 1, 2, 4, 6$, và modulo $16$, chúng là $2, 4, 9, 10, 12$. Không bao giờ có nhiều hơn năm nghiệm, và chỉ ba trong số đó tiếp tục mãi mãi. Các lớp chứa một nghiệm là các lớp trong @fig:lhen-opening. Ba nghiệm là
$$ 42 , \qquad 44 , \qquad 169 \pmod{256} . $$ {#eq:lhen-cubic-roots}

Vậy rút gọn modulo $2$ chỉ cho thấy một nghiệm, nhưng hai nghiệm kia vẫn có ở đó. Làm thế nào để chắc chắn về chúng sau hữu hạn bước? Một đẳng thức cho ta câu trả lời:
$$ P(x) = x(x - 1)(x + 2) + 8 . $$ {#eq:lhen-cubic-split}
Modulo $8$, đa thức có ba nhân tử bậc $1$. Chúng khác nhau, nhưng không nguyên tố cùng nhau modulo $2$, vì $x \equiv x + 2$. Sai số $8$ là nhỏ, và các nhân tử $x$ và $x + 2$ hơn kém nhau $2$. Ta sẽ chứng minh rằng sai số này đủ nhỏ vì $\lvert 8 \rvert_2 < \lvert 2 \rvert_2^2$.

Từ đó ta có kế hoạch của chương. Trước hết, ta nâng các nhân tử nguyên tố cùng nhau $x^2$ và $x + 1$ (@sec:lhen-factorization). Sau đó, ta nâng các nhân tử không nguyên tố cùng nhau, nếu sai số nhỏ so với kết thức của chúng (@sec:lhen-several).

::: pitfall pit:lhen-solutions-not-roots (Nghiệm modulo một lũy thừa chưa phải là nghiệm)
Modulo $8$, đồng dư thức $P(x) \equiv 0$ có nghiệm $x = 0$, và modulo $16$ không có nghiệm nào nằm trên nghiệm này. Lớp $0$ modulo $8$ không chứa nghiệm nào. Một nghiệm modulo $2^m$ chỉ bảo đảm có một nghiệm thật sự khi có một định lý khẳng định điều đó.
:::

::: check chk:lhen-opening
1. Những nghiệm nào trong các nghiệm $0, 1, 2, 4, 6$ modulo $8$ là rút gọn của một nghiệm trong $\mathbb{Z}_2$?
2. Ba nghiệm trong @eq:lhen-cubic-roots có tổng $255$. Hệ số nào của $P(x)$ giải thích điều này?
3. Tìm các nghiệm của $x^2 \equiv 5$ modulo $2$, $4$ và $8$. $x^2 - 5$ có nghiệm trong $\mathbb{Z}_2$ hay không?
:::
