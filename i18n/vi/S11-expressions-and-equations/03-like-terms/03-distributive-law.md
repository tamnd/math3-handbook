---
title: Tính chất phân phối
source: content/S11-expressions-and-equations/03-like-terms/03-distributive-law.md
source_hash: "c2d8e870"
translator: agent
reviewed_by: ""
---

$6 \cdot 47$ bằng bao nhiêu? Bạn có thể tính nhẩm. Tách $47$ thành $40 + 7$. Khi đó $6 \cdot 40 = 240$ và $6 \cdot 7 = 42$, và $240 + 42 = 282$. @fig:lik-mental cho thấy vì sao cách tính này đúng: một hình chữ nhật $6$ nhân $47$ được cắt thành hai hình chữ nhật.

::: figure fig:lik-mental {fig=s11-lik-mental width=0.6}
Một hình chữ nhật $6$ nhân $47$, được cắt thành một hình chữ nhật $6$ nhân $40$ và một hình chữ nhật $6$ nhân $7$. Hai diện tích $240$ và $42$ cộng lại bằng diện tích của cả hình, nên $6 \cdot 47 = 282$.
:::

Hình vẽ dùng diện tích của hình chữ nhật: chiều dài nhân chiều rộng. Ta dùng những hình vẽ như vậy trong suốt chương này, nên ta đặt cho chúng một cái tên.

::: definition def:lik-area-model (Mô hình diện tích) {lean="none: a picture for a product, not a statement"}
**Mô hình diện tích** của một tích là một hình chữ nhật có các cạnh là các thừa số, nên diện tích của nó là tích đó. Khi một cạnh là một tổng, một đường thẳng cắt hình chữ nhật thành các phần, mỗi phần ứng với một hạng tử của tổng.
:::

## Tính chất

Cách cắt ở @fig:lik-mental đúng với mọi số dương, không chỉ với $6$, $40$ và $7$. Ta viết nó bằng chữ.

::: proposition prop:lik-distributive (Tính chất phân phối)
Với mọi số $a$, $b$ và $c$, ta có $a(b + c) = ab + ac$.
:::

::: lean prop:lik-distributive
:::

Quy tắc này là **tính chất phân phối**. Thừa số $a$ đứng trước dấu ngoặc được chia cho từng hạng tử bên trong dấu ngoặc. @fig:lik-area-law vẽ nó dưới dạng mô hình diện tích.

::: figure fig:lik-area-law {fig=s11-lik-area-law width=0.55}
Một hình chữ nhật có chiều cao $a$ và chiều rộng $b + c$, được cắt thành hai phần có diện tích $ab$ và $ac$. Ở đây $a = 2$, $b = 4$ và $c = 3$, nên bạn có thể đếm các ô: $14 = 8 + 6$.
:::

::: proof
Ta chứng minh tính chất này cho các số dương $a$, $b$ và $c$. Vẽ một hình chữ nhật có chiều cao $a$ và chiều rộng $b + c$, như @fig:lik-area-law. Diện tích của nó là $a(b + c)$. Một đường thẳng cắt nó thành một hình chữ nhật $a$ nhân $b$ và một hình chữ nhật $a$ nhân $c$. Diện tích của chúng là $ab$ và $ac$. Hai phần phủ kín cả hình chữ nhật và không chồng lên nhau, nên diện tích của chúng cộng lại bằng diện tích của cả hình: $a(b + c) = ab + ac$.
:::

::: remark rem:lik-other-numbers (Các số khác)
Cạnh của một hình chữ nhật không thể âm hoặc bằng không, nên chứng minh bằng diện tích chỉ dành cho các số dương. Tính chất này đúng với mọi số. Thật ra, các quy tắc dấu, như $(-2) \cdot 3 = -6$, được chọn sao cho tính chất này vẫn đúng. Chẳng hạn, $(-2)(3 + 5) = (-2) \cdot 8 = -16$, và $(-2) \cdot 3 + (-2) \cdot 5 = -6 - 10 = -16$. Vì $ba = ab$ nên tính chất này cũng cho $(b + c)a = ba + ca$. Vì $b - c = b + (-c)$ nên nó cho $a(b - c) = ab - ac$.
:::

## Khai triển dấu ngoặc

Tính chất phân phối biến một tích thành một tổng. Lấy $3(x + 2)$. Đó là ba bản sao của $x + 2$, như @fig:lik-three-copies. Thu gọn các hạng tử đồng dạng của $(x + 2) + (x + 2) + (x + 2)$: có ba thẻ $x$ và sáu thẻ đơn vị. Vậy $3(x + 2) = 3x + 6$.

::: figure fig:lik-three-copies {fig=s11-lik-three-copies width=0.5}
Ba bản sao của $x + 2$, mỗi bản sao trong một vòng khoanh. Gộp lại, chúng có ba thẻ $x$ và sáu thẻ đơn vị, nên $3(x + 2) = 3x + 6$.
:::

@fig:lik-area-bracket cho cùng kết quả đó bằng mô hình diện tích. Hình chữ nhật có chiều cao $3$ và chiều rộng $x + 2$. Hai phần của nó có diện tích $3 \cdot x = 3x$ và $3 \cdot 2 = 6$.

::: figure fig:lik-area-bracket {fig=s11-lik-area-bracket width=0.5}
Mô hình diện tích của $3(x + 2)$. Hình chữ nhật có chiều cao $3$ và chiều rộng $x + 2$ gồm hai phần, có diện tích $3x$ và $6$.
:::

::: definition def:lik-expand (Khai triển) {lean="none: the name of a step of work, not a statement"}
**Khai triển** một tích có dấu ngoặc là viết nó thành một tổng các hạng tử bằng tính chất phân phối: bạn nhân thừa số đứng trước với từng hạng tử trong dấu ngoặc.
:::

::: example ex:lik-expand (Khai triển một dấu ngoặc)
Khai triển $4(2x - 5)$ và $-2(x + 3)$.

$$
\begin{aligned} 4(2x - 5) &= 4 \cdot 2x + 4 \cdot (-5) && \text{nhân từng hạng tử, kèm theo dấu của nó} \\ &= 8x - 20 && \text{tính các tích} \end{aligned}
$$

$$
\begin{aligned} -2(x + 3) &= (-2) \cdot x + (-2) \cdot 3 && \text{nhân từng hạng tử} \\ &= -2x - 6 && \text{dùng quy tắc dấu} \end{aligned}
$$

Kiểm tra với $x = 1$: $4(2 - 5) = -12$ và $8 - 20 = -12$; $-2(1 + 3) = -8$ và $-2 - 6 = -8$.
:::

Tính chất này dành cho một thừa số nhân với một tổng. Trong $3 \cdot (2x)$, dấu ngoặc chứa một hạng tử, là một tích, nên không có gì để chia. Bạn chỉ nhân một lần: $3 \cdot (2x) = 6x$. Nếu bạn nhân cả hai thừa số với $3$, bạn được $(3 \cdot 2)(3x) = 18x$, và kết quả này sai: với $x = 1$, giá trị là $6$, không phải $18$.

::: pitfall pit:lik-first-term-only (3(x + 2) không phải là 3x + 2)
Thừa số nhân với mọi hạng tử trong dấu ngoặc, không chỉ với hạng tử đầu tiên. Với $x = 1$, $3(x + 2) = 3 \cdot 3 = 9$, nhưng $3x + 2 = 5$. Kết quả đúng là $3x + 6$, bằng $9$ khi $x = 1$. Hãy vẽ một mũi tên từ thừa số đến từng hạng tử trong dấu ngoặc.
:::

## Dấu trừ đứng trước dấu ngoặc

Biểu thức $-(x - 4)$ là số đối của $x - 4$. Nó bằng $(-1)(x - 4)$, nên tính chất phân phối cho $(-1) \cdot x + (-1) \cdot (-4) = -x + 4$. Mỗi hạng tử trong dấu ngoặc đổi dấu. Với thẻ, bạn đổi mỗi thẻ thành thẻ đối của nó, như @fig:lik-minus-bracket.

::: figure fig:lik-minus-bracket {fig=s11-lik-minus-bracket width=0.7}
Các thẻ của $x - 4$ và, ở phần (b), thẻ đối của mỗi thẻ. Số đối của $x - 4$ là $-x + 4$: một thẻ $-x$ và bốn thẻ đơn vị.
:::

::: example ex:lik-minus (Trừ đi một dấu ngoặc)
Thu gọn $10 - (x - 4)$.

Bước 1. Viết dấu trừ thành thừa số $-1$: $10 + (-1)(x - 4)$.

Bước 2. Khai triển: $(-1)(x - 4) = -x + 4$.

Bước 3. Thu gọn các hạng tử đồng dạng: $10 - x + 4 = 14 - x$.

Kiểm tra với $x = 1$: $10 - (1 - 4) = 10 + 3 = 13$, và $14 - 1 = 13$.
:::

::: pitfall pit:lik-minus-bracket (-(x - 4) là -x + 4, không phải -x - 4)
Dấu trừ đứng trước dấu ngoặc làm đổi dấu mọi hạng tử bên trong, kể cả hạng tử cuối cùng. Với $x = 0$, $-(x - 4) = -(-4) = 4$, nhưng $-x - 4 = -4$. Kết quả đúng $-x + 4$ bằng $4$ khi $x = 0$.
:::

::: check chk:lik-expand
1. Khai triển $5(x + 4)$.
2. Khai triển $-3(2a - 1)$.
3. Bỏ dấu ngoặc: $-(3 - m)$.
4. Tính nhẩm $8 \cdot 53$ bằng tính chất phân phối.
:::
