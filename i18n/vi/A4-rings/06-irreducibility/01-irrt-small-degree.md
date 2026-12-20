---
title: Đa thức bậc nhỏ
source: content/A4-rings/06-irreducibility/01-irrt-small-degree.md
source_hash: "e4b32e7d"
translator: agent
reviewed_by: ""
---

Một đa thức bậc 1 trên một trường luôn bất khả quy. Với bậc 2 và 3, một câu hỏi giải quyết vấn đề: đa thức có nghiệm không? Mục này chứng minh phép kiểm tra, áp dụng nó trên $\mathbb{Q}$ và trên $\mathbb{F}_p$, và chỉ ra nơi nó dừng lại.

## Nghiệm và nhân tử bậc 1

::: theorem thm:irrt-degree-three (Bậc 2 và 3)
Cho $F$ là một trường, và cho $f \in F[x]$ có bậc 2 hoặc 3. Khi đó $f$ bất khả quy trên $F$ khi và chỉ khi $f$ không có nghiệm trong $F$.
:::

::: proof
Giả sử $f$ có một nghiệm $c$ trong $F$. Theo định lý về nghiệm và nhân tử (@prop:pring-factor-theorem), $f = (x - c)q$, và $q$ có bậc $\deg f - 1 \geq 1$. Vậy $f$ là tích của hai đa thức có bậc nhỏ hơn, và $f$ khả quy.

Ngược lại, giả sử $f = gh$ với $1 \leq \deg g$ và $1 \leq \deg h$. Tổng các bậc bằng 2 hoặc 3, nên một nhân tử, chẳng hạn $g$, có bậc 1. Khi đó $g = ax + b$ với $a \neq 0$, và $c = -b/a$ là một nghiệm của $g$. Vậy $f(c) = g(c) h(c) = 0$, và $f$ có một nghiệm.
:::

::: lean thm:irrt-degree-three
:::

Chứng minh chỉ dùng sự kiện rằng một phân tích của một đa thức bậc không quá 3 có một nhân tử bậc 1. Với bậc 4 các nhân tử có thể có bậc 2 và 2, và việc tìm nghiệm không thấy được chúng.

Trên $\mathbb{Q}$ ta tìm nghiệm bằng phép kiểm tra nghiệm hữu tỉ. Nếu $f = a_n x^n + \dots + a_0$ có hệ số nguyên và $r/s$ là một nghiệm tối giản, thì $r \mid a_0$ và $s \mid a_n$ (@cor:pring-rational-roots). Vậy chỉ có hữu hạn phân số cần kiểm tra.

::: example ex:irrt-cubic-q (Một đa thức bậc ba trên Q)
Cho $f = x^3 - 3x - 1$. Một nghiệm hữu tỉ $r/s$ có $r \mid -1$ và $s \mid 1$, nên nó bằng $1$ hoặc $-1$. Nhưng $f(1) = -3$ và $f(-1) = 1$. Vậy $f$ không có nghiệm hữu tỉ, và theo @thm:irrt-degree-three nó bất khả quy trên $\mathbb{Q}$. Nội dung của nó bằng 1, nên nó cũng bất khả quy trong $\mathbb{Z}[x]$ (@prop:pring-irreducible-over-fraction-field). Đa thức bậc ba này có ba nghiệm thực, trong đó có $2\cos 20^\circ$, và tính bất khả quy của nó là lý do vì sao góc $60^\circ$ không thể chia thành ba phần bằng nhau bằng thước kẻ và compa.
:::

Hai vành $\mathbb{Q}[x]$ và $\mathbb{Z}[x]$ có thể không đồng ý với nhau về các hằng số. Đa thức $2x^2 + 4$ không có nghiệm hữu tỉ, nên nó bất khả quy trên $\mathbb{Q}$. Trong $\mathbb{Z}[x]$ nó bằng $2 \cdot (x^2 + 2)$, và $2$ không phải phần tử khả nghịch của $\mathbb{Z}[x]$, nên nó khả quy ở đó. Với một đa thức nguyên bản hai vành đồng ý với nhau, theo bổ đề Gauss. Trong chương này “bất khả quy trên $\mathbb{Q}$” là câu hỏi chính, và một đa thức trong $\mathbb{Z}[x]$ trước hết được chia cho nội dung của nó.

## Bậc nhỏ trên một trường hữu hạn

Trên $\mathbb{F}_p$ chỉ có $p$ ứng viên cho một nghiệm, và ta có thể thử hết. Đây là phép kiểm tra hữu hạn đầu tiên của chương.

::: example ex:irrt-cubics-f5 (Ba đa thức bậc ba trên $\mathbb{F}_5$)
Lấy $p = 5$ và ba đa thức bậc ba
$$ f_1 = x^3 + x + 1 , \qquad f_2 = x^3 + 2x + 1 , \qquad f_3 = x^3 + x + 2 . $$
Các giá trị của chúng tại $0, 1, 2, 3, 4$ là, modulo 5,
$$ f_1 : 1, 3, 1, 1, 4 ; \qquad f_2 : 1, 4, 3, 4, 3 ; \qquad f_3 : 2, 4, 2, 2, 0 . $$
Vậy $f_1$ và $f_2$ không có nghiệm, và chúng bất khả quy trên $\mathbb{F}_5$. Đa thức bậc ba $f_3$ có nghiệm $4 = -1$, và phép chia cho $x + 1$ cho $f_3 = (x + 1)(x^2 - x + 2)$. Đa thức bậc hai $x^2 - x + 2$ nhận các giá trị $2, 2, 4, 3, 4$, nên nó không có nghiệm và bất khả quy (@fig:irrt-roots-cubic).
:::

::: figure fig:irrt-roots-cubic {fig=a4-irrt-roots-cubic width=0.95}
Các giá trị của ba đa thức bậc ba trên $\mathbb{F}_5$ tại năm điểm của $\mathbb{F}_5$, vẽ thành các cột trên $0, 1, 2, 3, 4$. Trái: $x^3 + x + 1$. Giữa: $x^3 + 2x + 1$. Phải: $x^3 + x + 2$. Chỉ đa thức bên phải nhận giá trị $0$, tại $x = 4$, nên nó là đa thức duy nhất trong ba đa thức có một nhân tử bậc 1.
:::

Với bậc 4 và 5 cùng ý tưởng đó dùng được với thêm một bước. Một phân tích của một đa thức bậc 4 hoặc 5 có một nhân tử bậc 1 hoặc một nhân tử bậc 2. Vậy $f$ bất khả quy khi nó không có nghiệm và không có nhân tử bất khả quy bậc 2 nào. Trên $\mathbb{F}_2$ chỉ có một đa thức bậc hai bất khả quy, $x^2 + x + 1$, vì $x^2$, $x^2 + 1 = (x + 1)^2$ và $x^2 + x = x(x + 1)$ đều có nghiệm.

::: example ex:irrt-quintic-f2 (Một đa thức bậc năm trên $\mathbb{F}_2$)
Cho $f = x^5 + x^2 + 1$ trên $\mathbb{F}_2$. Khi đó $f(0) = 1$ và $f(1) = 1$, nên $f$ không có nghiệm. Để chia cho $q = x^2 + x + 1$, chú ý rằng $x^3 - 1 = (x - 1)q$, nên $x^3 \equiv 1$ modulo $q$. Khi đó $x^5 = x^2 \cdot x^3 \equiv x^2$, và
$$ f \equiv x^2 + x^2 + 1 = 1 \pmod q . $$
Vậy $q$ không chia hết $f$, và $f$ bất khả quy trên $\mathbb{F}_2$.
:::

## Nơi phép kiểm tra dừng lại

::: pitfall pit:irrt-degree-four (Không có nghiệm không có nghĩa là bất khả quy)
Một đa thức bậc 4 trở lên có thể không có nghiệm mà vẫn phân tích được. Trên $\mathbb{Q}$,
$$ x^4 + 4 = (x^2 + 2x + 2)(x^2 - 2x + 2) , $$
và không đa thức bậc hai nào có nghiệm thực, vì biệt thức của chúng bằng $-4$. Trên $\mathbb{F}_2$, đa thức $x^4 + x^2 + 1$ không có nghiệm, nhưng nó bằng $(x^2 + x + 1)^2$. Phép kiểm tra của @thm:irrt-degree-three chỉ đúng với bậc 2 và 3.
:::

Đồng nhất thức cho $x^4 + 4$ là của Sophie Germain. Nó đến từ $x^4 + 4 = (x^2 + 2)^2 - (2x)^2$, một hiệu của hai bình phương. Tương tự $x^4 + 4a^4$ phân tích được với mọi $a$.

Với bậc lớn hơn, về nguyên tắc có thể tìm kiếm đầy đủ các nhân tử trên $\mathbb{Z}$. @sec:irrt-factoring chặn các hệ số của một nhân tử, và khi đó chỉ còn hữu hạn ứng viên. Nhưng số ứng viên tăng nhanh, và các phép kiểm tra của hai mục tiếp theo nhanh hơn nhiều khi chúng áp dụng được.

::: check chk:irrt-small-degree
1. $x^3 + 2x + 3$ có bất khả quy trên $\mathbb{Q}$ không? Trên $\mathbb{F}_5$ thì sao?
2. Tìm các đa thức bậc hai monic bất khả quy trên $\mathbb{F}_3$.
3. Chỉ ra rằng $x^4 + 2$ không có nghiệm hữu tỉ. Vì sao điều này không chứng minh được rằng nó bất khả quy?
4. Phân tích $x^3 + 1$ trên $\mathbb{F}_2$ và trên $\mathbb{F}_3$.
:::
