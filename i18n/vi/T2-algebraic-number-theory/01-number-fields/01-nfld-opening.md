---
title: "Một phương trình cần những số nguyên mới"
source: content/T2-algebraic-number-theory/01-number-fields/01-nfld-opening.md
source_hash: "54c3148d"
translator: agent
reviewed_by: ""
---

Ta tìm mọi số nguyên $x$ và $y$ sao cho
$$ y^2 + 26 = x^3 . $$ {#eq:nfld-opening}
Một chương trình thử mọi $x \leq 100000$ tìm được hai nghiệm với $y \geq 0$, là $(3, 1)$ và $(35, 207)$. T1 đã giải phương trình $y^2 + 2 = x^3$ trong vành $\mathbb{Z}[\sqrt{-2}]$ (T1, @prop:dio-mordell-minus-two). Ở đây ta thử cùng các bước đó.

## Một nghiệm được giải thích

Trong $\mathbb{Z}[\sqrt{-26}]$ vế trái của @eq:nfld-opening phân tích thành $(y + \sqrt{-26})(y - \sqrt{-26})$. Giả sử hai nhân tử không có nhân tử chung, và điều này buộc mỗi nhân tử là một lập phương, như trong $\mathbb{Z}$. Khi đó với các số nguyên $a$ và $b$ nào đó
$$ y + \sqrt{-26} = (a + b\sqrt{-26})^3 = a(a^2 - 78b^2) + b(3a^2 - 26b^2)\sqrt{-26} . $$
Các hệ số của $\sqrt{-26}$ cho $b(3a^2 - 26b^2) = 1$, nên $b = \pm 1$. Với $b = -1$ ta được $3a^2 = 25$, là điều không thể. Với $b = 1$ ta được $3a^2 = 27$, nên $a = \pm 3$ và $y = \pm 3(9 - 78) = \mp 207$. Chẳng hạn
$$ (-3 + \sqrt{-26})^3 = 207 + \sqrt{-26} . $$
[[ring-norm|Chuẩn]] $a^2 + 26b^2$ của $-3 + \sqrt{-26}$ là $35$, và đây là $x$. Vậy nghiệm thứ hai là một lập phương trong vành lớn hơn.

## Nghiệm còn lại

Lập luận chỉ tìm được $y = \pm 207$, nhưng $y = \pm 1$ cũng là một nghiệm. Vậy một trong các bước của nó là sai. Với $y = 1$ phương trình trở thành
$$ 3 \cdot 3 \cdot 3 = 27 = (1 + \sqrt{-26})(1 - \sqrt{-26}) . $$ {#eq:nfld-27}

::: example ex:nfld-27 (Hai cách phân tích của 27)
Trong $\mathbb{Z}[\sqrt{-26}]$ bốn số $3$, $1 + \sqrt{-26}$, $1 - \sqrt{-26}$ và $-1$ có các chuẩn $9$, $27$, $27$ và $1$. Chuẩn $a^2 + 26b^2$ có tính nhân, và nó không bao giờ bằng $3$. Nó chỉ bằng $1$ với $\pm 1$, là các phần tử khả nghịch. Một cách phân tích $3$ thành hai nhân tử không khả nghịch cần chuẩn $3$ hai lần, và một cách phân tích một trong hai số $1 \pm \sqrt{-26}$ cần các chuẩn $3$ và $9$. Vậy cả ba số đều bất khả quy. Khi đó @eq:nfld-27 cho thấy hai cách phân tích $27$ thành các phần tử bất khả quy, một cách có ba nhân tử và một cách có hai nhân tử.
:::

Vậy phân tích duy nhất không đúng trong $\mathbb{Z}[\sqrt{-26}]$, và cùng với nó là bước đi từ “tích là một lập phương” đến “mỗi nhân tử là một lập phương”. Các số $1 + \sqrt{-26}$ và $1 - \sqrt{-26}$ không phải là lập phương, dù tích của chúng là một lập phương.

Hai câu hỏi nảy sinh từ đây.

1. $\mathbb{Z}[\sqrt{-26}]$ có phải là vành đúng không? Có thể $\mathbb{Q}(\sqrt{-26})$ có thêm những số hành xử như số nguyên, và $27$ phân tích tiếp được ở đó. Điều này đã xảy ra trong A7 với $\mathbb{Z}[\sqrt{-3}]$, khi vành lớn hơn $\mathbb{Z}[(1 + \sqrt{-3})/2]$ có phân tích duy nhất còn vành nhỏ hơn thì không (A7, @sec:intx-opening).
2. Nếu vành là đúng mà phân tích duy nhất vẫn sai, thì cái gì thay thế nó?

Chương này trả lời câu hỏi thứ nhất cho mọi trường: @sec:nfld-integers định nghĩa các số nguyên của một trường số. Với $\sqrt{-26}$ nó không tìm thấy gì mới, nên vành đã là vành đúng. Chương 3 trả lời câu hỏi thứ hai. Chương đó phân tích các iđêan thay cho các số, và giải thích nghiệm $27 = 1 + 26$ bằng chúng. Chương đó cũng phát biểu, kèm nguồn, rằng không có nghiệm thứ ba.

::: check chk:nfld-opening
1. Khai triển $(3 + \sqrt{-26})^3$. Nó cho nghiệm nào của @eq:nfld-opening?
2. Chứng tỏ rằng $35$ có hai cách phân tích thành các phần tử bất khả quy trong $\mathbb{Z}[\sqrt{-26}]$.
3. Với những số nguyên $c$ nào thỏa $1 \leq c \leq 10$ thì $3$ là chuẩn của một phần tử của $\mathbb{Z}[\sqrt{-c}]$?
:::
