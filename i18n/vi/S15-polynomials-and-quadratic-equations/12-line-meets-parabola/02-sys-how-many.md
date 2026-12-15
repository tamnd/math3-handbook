---
title: "Hai điểm, một điểm hay không có điểm chung"
source: content/S15-polynomials-and-quadratic-equations/12-line-meets-parabola/02-sys-how-many.md
source_hash: "1c3a957f"
translator: agent
reviewed_by: ""
---

Hai đường thẳng phân biệt gặp nhau tại nhiều nhất một điểm. Một đường thẳng và một parabol có thể gặp nhau tại hai điểm, như ở Mục 1. Chúng có thể gặp nhau tại một điểm, hoặc không gặp nhau không? Biệt thức trả lời câu hỏi này mà không cần hình vẽ.

## Số điểm chung

::: theorem thm:sys-line-parabola (Một đường thẳng và một parabol)
Cho $a \ne 0$. Đường thẳng $y = mx + n$ và parabol $y = ax^2 + bx + c$ có số điểm chung bằng số nghiệm của phương trình
$$ ax^2 + (b - m)x + (c - n) = 0 $$
Gọi $D = (b - m)^2 - 4a(c - n)$ là biệt thức của nó. Nếu $D > 0$, chúng có hai điểm chung. Nếu $D = 0$, chúng có một điểm chung. Nếu $D < 0$, chúng không có điểm chung.
:::

::: proof
Một điểm $(x, y)$ là một điểm chung khi và chỉ khi nó là nghiệm của hệ $y = mx + n$, $y = ax^2 + bx + c$. Theo phương pháp của Mục 1, các nghiệm là các cặp $(x, mx + n)$, trong đó $x$ là một nghiệm của $ax^2 + bx + c = mx + n$. Phương trình này là $ax^2 + (b - m)x + (c - n) = 0$. Các nghiệm khác nhau cho các điểm khác nhau, vì các điểm có hoành độ khác nhau. Vậy số điểm chung bằng số nghiệm. Vì $a \ne 0$, phương trình là phương trình bậc hai, và @thm:qf-discriminant cho số nghiệm từ dấu của $D$.
:::

Hệ số cao nhất của phương trình kết hợp là $a$, hệ số cao nhất của parabol. Đường thẳng không có hạng tử chứa $x^2$. Vậy phương trình kết hợp luôn là phương trình bậc hai, và nó có nhiều nhất hai nghiệm. Một đường thẳng và một parabol không bao giờ có ba điểm chung.

::: example ex:sys-three-lines
Lấy parabol $y = x^2 - 4x + 5$ và ba đường thẳng song song $y = 2x - 3$, $y = 2x - 4$ và $y = 2x - 5$ (@fig:sys-three-lines).

Với $y = 2x - 3$ phương trình kết hợp là $x^2 - 6x + 8 = 0$. Ở đây $D = 36 - 32 = 4 > 0$, và các nghiệm là 2 và 4. Các điểm chung là $(2, 1)$ và $(4, 5)$.

Với $y = 2x - 4$ phương trình kết hợp là $x^2 - 6x + 9 = 0$, tức là $(x - 3)^2 = 0$. Ở đây $D = 0$, và điểm chung duy nhất là $(3, 2)$.

Với $y = 2x - 5$ phương trình kết hợp là $x^2 - 6x + 10 = 0$. Ở đây $D = 36 - 40 < 0$, nên đường thẳng và parabol không có điểm chung.
:::

::: figure fig:sys-three-lines {fig=s15-sys-three-lines width=0.8}
Parabol $y = x^2 - 4x + 5$ và ba đường thẳng song song có hệ số góc 2. Đường thẳng $y = 2x - 3$ cắt parabol tại $(2, 1)$ và $(4, 5)$. Đường thẳng $y = 2x - 4$ tiếp xúc với nó tại $(3, 2)$. Đường thẳng $y = 2x - 5$ đi qua phía dưới nó.
:::

Ta có thể xét mọi đường thẳng có hệ số góc 2 cùng một lúc. Với đường thẳng $y = 2x + n$ phương trình kết hợp là $x^2 - 6x + (5 - n) = 0$. Biệt thức thu gọn của nó là $D' = 9 - (5 - n) = n + 4$. Vậy đường thẳng cắt parabol tại hai điểm khi $n > -4$, tại một điểm khi $n = -4$, và không cắt khi $n < -4$. Khi ta dịch đường thẳng lên trên, số điểm chung tăng từ 0 lên 1 rồi lên 2.

::: example ex:sys-lines-origin
Những đường thẳng nào đi qua gốc tọa độ gặp parabol $y = x^2 + 1$?

Một đường thẳng đi qua gốc tọa độ và không thẳng đứng có phương trình $y = kx$. Phương trình kết hợp là $x^2 - kx + 1 = 0$, với $D = k^2 - 4$. Vậy đường thẳng $y = kx$ cắt parabol tại hai điểm khi $k^2 > 4$, tức là khi $k > 2$ hoặc $k < -2$. Nó gặp parabol tại một điểm khi $k = 2$ hoặc $k = -2$. Với $-2 < k < 2$ không có điểm chung. Đường thẳng thẳng đứng $x = 0$ gặp parabol tại $(0, 1)$ (@fig:sys-lines-origin).
:::

::: figure fig:sys-lines-origin {fig=s15-sys-lines-origin width=0.8}
Parabol $y = x^2 + 1$ và ba đường thẳng đi qua gốc tọa độ. Đường thẳng $y = x$ không gặp parabol. Đường thẳng $y = 2x$ tiếp xúc với nó tại $(1, 2)$. Đường thẳng $y = 3x$ cắt nó tại hai điểm.
:::

Với $k = 2$ phương trình kết hợp là $x^2 - 2x + 1 = (x - 1)^2 = 0$. Điểm chung duy nhất là $(1, 2)$. Với $k = -2$ nó là $(-1, 2)$.

## Đường thẳng thẳng đứng

Định lý xét các đường thẳng $y = mx + n$. Một đường thẳng thẳng đứng $x = p$ không có phương trình như vậy, và ta xét nó riêng. Parabol $y = ax^2 + bx + c$ có đúng một điểm với $x = p$, đó là điểm $(p, ap^2 + bp + c)$. Vậy mọi đường thẳng thẳng đứng gặp parabol tại đúng một điểm.

::: proposition prop:sys-vertical (Đường thẳng thẳng đứng)
Mọi đường thẳng thẳng đứng $x = p$ gặp parabol $y = ax^2 + bx + c$ tại đúng một điểm, đó là điểm $(p, ap^2 + bp + c)$.
:::

Trên hình vẽ, một đường thẳng thẳng đứng đi qua parabol $y = x^2$ đi từ phía dưới parabol lên phía trên nó. Nó cắt ngang parabol. Đường thẳng $y = 0$ cũng gặp $y = x^2$ tại một điểm, tại đỉnh, nhưng nó không cắt ngang: parabol nằm về một phía của nó. Mục 3 phân biệt hai loại điểm chung duy nhất này.

::: pitfall pit:sys-which-discriminant (Biệt thức của phương trình sai)
Để biết đường thẳng $y = 2x - 5$ có gặp parabol $y = x^2 - 4x + 5$ hay không, một học sinh tính biệt thức của $x^2 - 4x + 5$: $16 - 20 < 0$. Học sinh kết luận rằng không có điểm chung. Kết luận này tình cờ đúng, nhưng lý do thì sai. Biệt thức đó chỉ nói rằng parabol không gặp trục $x$. Với cùng lý do, học sinh sẽ nói rằng đường thẳng $y = 2x - 3$ cũng không gặp parabol. Nhưng nó gặp parabol tại hai điểm. Hãy dùng biệt thức của phương trình kết hợp $ax^2 + (b - m)x + (c - n) = 0$.
:::

::: check chk:sys-how-many
1. Parabol $y = x^2 - 3x + 4$ và đường thẳng sau có bao nhiêu điểm chung: (a) $y = x$ (b) $y = 2x - 2$ (c) $y = -x + 2$?
2. Với những số $n$ nào thì đường thẳng $y = n$ gặp parabol $y = x^2 - 6x + 11$ tại hai điểm?
3. Chứng tỏ rằng đường thẳng $y = -2x$ và parabol $y = x^2 + 1$ có một điểm chung, và tìm điểm đó.
4. Một đường thẳng và một parabol có thể có đúng ba điểm chung không? Hãy giải thích.
:::
