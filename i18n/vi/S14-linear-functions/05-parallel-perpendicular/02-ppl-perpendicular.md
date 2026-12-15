---
title: Các đường thẳng vuông góc
source: content/S14-linear-functions/05-parallel-perpendicular/02-ppl-perpendicular.md
source_hash: "37e6dcc6"
translator: agent
reviewed_by: ""
---

Một người thợ xây đặt một viên gạch vuông lên một bản vẽ mặt sàn có lưới ô vuông. Một cạnh của viên gạch nằm dọc theo đường thẳng $y = 2x$, đường thẳng đi lên 2 với mỗi bước sang phải. Cạnh tiếp theo phải rời góc theo một góc vuông. Nó có hệ số góc nào? Nhiều người học đoán là $-2$, vì cạnh đó phải “đi theo chiều ngược lại”. Một hình vẽ cho thấy $-2$ là sai: các đường thẳng $y = 2x$ và $y = -2x$ gặp nhau theo một góc rộng hơn nhiều so với một góc vuông. Trong mục này, ta tìm hệ số góc đúng bằng cách quay một tam giác hệ số góc.

## Quay quanh một điểm

Nhắc lại từ S12 rằng một phép quay quanh một điểm $P$ giữ nguyên độ dài và góc. Một phép quay một phần tư vòng là một phép quay một góc vuông. Ta luôn quay ngược chiều kim đồng hồ. Một phép quay một phần tư vòng thay đổi bốn hướng của lưới: sang phải trở thành lên trên, lên trên trở thành sang trái, sang trái trở thành xuống dưới, và xuống dưới trở thành sang phải.

::: proposition prop:ppl-turn (Phép quay một phần tư vòng trên lưới)
Cho $P = (p, q)$ là một điểm, và cho $u$ và $v$ là các số. Phép quay một phần tư vòng quanh $P$ biến điểm $A = (p + u, q + v)$ thành điểm $A' = (p - v, q + u)$.
:::

::: proof
Cho $E = (p + u, q)$. Để đi từ $P$ đến $A$, ta có thể đi ngang từ $P$ đến $E$, một quãng đi ngang $u$, rồi từ $E$ đến $A$, một quãng đi dọc $v$. Phép quay biến đường đi $P, E, A$ thành một đường đi $P, E', A'$ với cùng các độ dài và cùng góc tại chỗ rẽ.

Quãng đi ngang từ $P$ đến $E$ là $u$ sang phải khi $u > 0$, và $-u$ sang trái khi $u < 0$. Phép quay đổi “sang phải” thành “lên trên” và “sang trái” thành “xuống dưới”. Vậy $P E'$ là một quãng đi dọc $u$: trong cả hai trường hợp, $E' = (p, q + u)$.

Quãng đi dọc từ $E$ đến $A$ là $v$ lên trên khi $v > 0$, và $-v$ xuống dưới khi $v < 0$. Phép quay đổi “lên trên” thành “sang trái” và “xuống dưới” thành “sang phải”. Vậy $E' A'$ là một quãng đi ngang $-v$: trong cả hai trường hợp, $A' = (p - v, q + u)$. Khi $u$ hoặc $v$ bằng 0, một quãng đi là rỗng, và công thức vẫn đúng.
:::

@fig:ppl-turn minh họa mệnh đề với $P = (2, 1)$, $u = 2$ và $v = 4$. Tam giác hệ số góc $PEA$ quay thành tam giác bằng nó $PE'A'$, và $A = (4, 5)$ được biến thành $A' = (-2, 3)$.

::: figure fig:ppl-turn {fig=s14-ppl-turn width=0.6}
Một phép quay một phần tư vòng quanh $P = (2, 1)$. Tam giác hệ số góc với độ dời ngang 2 và độ dời dọc 4 quay thành một tam giác bằng nó với một cạnh thẳng đứng dài 2 và một cạnh nằm ngang dài 4 về bên trái. Điểm $(4, 5)$ được biến thành $(-2, 3)$, và góc tại $P$ giữa hai cạnh dài là một góc vuông.
:::

Đường thẳng $PA$ có hệ số góc $\frac{4}{2} = 2$. Đường thẳng sau khi quay $PA'$ có hệ số góc $\frac{3 - 1}{-2 - 2} = \frac{2}{-4} = -\tfrac{1}{2}$. Hệ số góc mới không phải là $-2$. Nó là $-\tfrac{1}{2}$: phân số bị lật ngược, và dấu bị đổi.

## Số đối của nghịch đảo

::: definition def:ppl-neg-recip (Số đối của nghịch đảo) {lean="none: the school name for the number minus one over a, for a number a that is not zero"}
Cho $a$ là một số với $a \neq 0$. **Số đối của nghịch đảo** của $a$ là số $-\tfrac{1}{a}$.
:::

Để tìm nó, hãy lật ngược số đó, như khi tìm số nghịch đảo, rồi đổi dấu của nó. Một vài ví dụ:

1. Số đối của nghịch đảo của 2 là $-\tfrac{1}{2}$.
2. Số đối của nghịch đảo của $-\tfrac{3}{4}$ là $\tfrac{4}{3}$.
3. Số đối của nghịch đảo của 1 là $-1$, và số đối của nghịch đảo của $-1$ là 1.
4. Số 0 không có số đối của nghịch đảo, vì $\tfrac{1}{0}$ không phải là một số.

Một số nhân với số đối của nghịch đảo của nó luôn bằng $-1$, vì $a \times (-\tfrac{1}{a}) = -1$. Và số đối của nghịch đảo của $-\tfrac{1}{a}$ lại là $a$: ta lật phân số trở lại và đổi dấu trở lại.

## Định lý

::: theorem thm:ppl-perp (Đường thẳng vuông góc và hệ số góc)
Cho $L_1$ là một đường thẳng có hệ số góc $m_1$ và $L_2$ là một đường thẳng có hệ số góc $m_2$. Khi đó $L_1$ và $L_2$ vuông góc khi và chỉ khi
$$m_1 \times m_2 = -1.$$
Nói cách khác, khi $m_1 \neq 0$, hai đường thẳng vuông góc khi và chỉ khi $m_2$ là số đối của nghịch đảo của $m_1$.
:::

::: proof
Trước hết ta chỉ ra rằng theo cả hai chiều, hai đường thẳng gặp nhau. Các đường thẳng vuông góc gặp nhau, theo định nghĩa của chúng. Nếu $m_1 \times m_2 = -1$ thì $m_1 \neq m_2$, vì $m_1 \times m_1$ không bao giờ âm. Vậy hai đường thẳng gặp nhau theo @thm:ppl-parallel. Cho $P = (p, q)$ là điểm mà chúng gặp nhau.

Điểm $A = (p + 1, q + m_1)$ nằm trên $L_1$, vì hệ số góc từ $P$ đến $A$ là $\frac{m_1}{1} = m_1$. Theo @prop:ppl-turn, phép quay một phần tư vòng quanh $P$ biến $A$ thành $A' = (p - m_1, q + 1)$. Phép quay biến tia từ $P$ qua $A$ thành tia từ $P$ qua $A'$, nên góc $APA'$ là một góc vuông. Cho $K$ là đường thẳng qua $P$ và $A'$. Khi đó $K$ vuông góc với $L_1$ tại $P$. Qua $P$ có đúng một đường thẳng vuông góc với $L_1$, theo S12. Vậy $L_2$ vuông góc với $L_1$ khi và chỉ khi $L_2 = K$.

Trường hợp $m_1 = 0$. Khi đó $A' = (p, q + 1)$, và $K$ là đường thẳng đứng qua $P$. Đường thẳng $L_2$ có hệ số góc, nên nó không thẳng đứng, và $L_2 \neq K$. Vậy $L_2$ không vuông góc với $L_1$. Và $m_1 \times m_2 = 0 \neq -1$. Cả hai vế của định lý đều sai.

Trường hợp $m_1 \neq 0$. Hệ số góc của $K$ từ $P$ đến $A'$ là $\frac{(q + 1) - q}{(p - m_1) - p} = \frac{1}{-m_1} = -\tfrac{1}{m_1}$. Các đường thẳng $L_2$ và $K$ đều đi qua $P$. Theo Chương 4, chúng là cùng một đường thẳng khi và chỉ khi chúng có cùng hệ số góc, tức là khi $m_2 = -\tfrac{1}{m_1}$. Nhân với $m_1$: điều này nói rằng $m_1 \times m_2 = -1$. Vậy $L_2$ vuông góc với $L_1$ khi và chỉ khi $m_1 \times m_2 = -1$.
:::

Định lý xét các đường thẳng có hệ số góc. Một đường thẳng nằm ngang $y = k$ và một đường thẳng đứng $x = h$ cũng vuông góc, như hai trục tọa độ. Định lý không thể nói điều này, vì đường thẳng đứng không có hệ số góc.

## Sử dụng định lý

::: example ex:ppl-perp (Hai đường thẳng có vuông góc không?)
Hãy quyết định xem $y = 2x - 1$ và $x + 2y = 8$ có vuông góc không. @fig:ppl-perp cho thấy hai đường thẳng này.

Bước 1. Đường thẳng thứ nhất có hệ số góc 2.

Bước 2. Giải phương trình thứ hai theo $y$: $2y = -x + 8$, nên $y = -\tfrac{1}{2}x + 4$. Hệ số góc của nó là $-\tfrac{1}{2}$.

Bước 3. Nhân các hệ số góc: $2 \times (-\tfrac{1}{2}) = -1$.

Bước 4. Theo @thm:ppl-perp, hai đường thẳng vuông góc. Chúng gặp nhau khi $2x - 1 = -\tfrac{1}{2}x + 4$, tức là $\tfrac{5}{2}x = 5$, nên $x = 2$ và $y = 3$.
:::

::: figure fig:ppl-perp {fig=s14-ppl-perp width=0.55}
Các đường thẳng $y = 2x - 1$ và $y = -\tfrac{1}{2}x + 4$ gặp nhau tại $(2, 3)$ theo một góc vuông. Các hệ số góc 2 và $-\tfrac{1}{2}$ của chúng có tích bằng $-1$.
:::

Ta cũng có thể kiểm tra góc vuông bằng định lý Pythagoras đảo từ S12. Lấy điểm gặp nhau $P = (2, 3)$, điểm $A = (3, 5)$ trên đường thẳng thứ nhất, và điểm $B = (4, 2)$ trên đường thẳng thứ hai. Với khoảng cách trong mặt phẳng tọa độ từ S12, $PA^{2} = 1^{2} + 2^{2} = 5$, $PB^{2} = 2^{2} + 1^{2} = 5$ và $AB^{2} = 1^{2} + 3^{2} = 10$. Vì $5 + 5 = 10$, góc tại $P$ là một góc vuông. Hai phép chứng minh khác nhau cho cùng một câu trả lời.

::: example ex:ppl-not-perp (Một phản ví dụ)
Các đường thẳng $y = 2x$ và $y = \tfrac{1}{2}x$ đều đi qua gốc tọa độ. Các hệ số góc là nghịch đảo của nhau, nhưng chúng cùng dấu, và tích của chúng là $2 \times \tfrac{1}{2} = 1$, không phải $-1$. Vậy hai đường thẳng không vuông góc. Cả hai đều đi lên về bên phải, nên góc giữa chúng nhỏ hơn một góc vuông. Các đường thẳng $y = 2x$ và $y = -2x$ cũng không vuông góc: tích các hệ số góc của chúng là $-4$.
:::

::: pitfall pit:ppl-half-rule (Một nửa quy tắc)
Với một đường thẳng vuông góc với một đường thẳng có hệ số góc 3, Mai viết hệ số góc $-3$, và Nam viết hệ số góc $\tfrac{1}{3}$. Mỗi bạn chỉ làm một nửa công việc. Mai đổi dấu nhưng không lật ngược số đó, còn Nam lật ngược nhưng không đổi dấu. Hệ số góc đúng là $-\tfrac{1}{3}$. Kiểm tra bằng tích: $3 \times (-3) = -9$ và $3 \times \tfrac{1}{3} = 1$, nhưng $3 \times (-\tfrac{1}{3}) = -1$.
:::

::: check chk:ppl-perp
1. Cho số đối của nghịch đảo của 5, $-\tfrac{2}{7}$, $\tfrac{1}{4}$ và $-1$.
2. Phép quay một phần tư vòng quanh $(1, 2)$ biến điểm $(4, 3)$ thành điểm nào?
3. Những đường thẳng nào sau đây vuông góc với $y = \tfrac{2}{3}x + 1$: $y = -\tfrac{2}{3}x$, $y = -\tfrac{3}{2}x + 5$, $y = \tfrac{3}{2}x - 1$, $3x + 2y = 4$?
4. Vì sao quy tắc “tích các hệ số góc bằng $-1$” không áp dụng được cho các đường thẳng $y = 4$ và $x = -1$? Các đường thẳng này có vuông góc không?
:::
