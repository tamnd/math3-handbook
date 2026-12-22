---
title: "Iđêan $(x^2, xy)$"
source: content/A7-commutative-algebra/04-primary-decomposition/01-pdec-opening.md
source_hash: "6eb19a77"
translator: agent
reviewed_by: ""
---

Cho $k$ là một trường và $I = (x^2, xy)$ trong $k[x, y]$. Cả hai phần tử sinh đều là bội của $x$, và $x^2 \in I$, nên $\operatorname{rad}(I) = (x)$ và $V(I)$ là đường thẳng $x = 0$. Nhưng $I \neq (x)$: mọi hạng tử của một phần tử thuộc $I$ đều có bậc ít nhất $2$, nên $x \notin I$. @ex:prsp-embedded đã để ngỏ một câu hỏi. Ngoài đường thẳng, $I$ còn chứa thông tin gì?

## Hai mảnh

Câu trả lời là giao của hai iđêan:
$$ (x^2, xy) = (x) \cap (x^2, y) . $$ {#eq:pdec-opening}
Cả hai phần tử sinh đều nằm trong $(x)$ và trong $(x^2, y)$, nên ta có một chiều bao hàm. Với chiều kia, cho $f \in (x) \cap (x^2, y)$ và viết $f = xg$. Mọi phần tử của $(x^2, y)$ trở thành bội của $x^2$ khi ta đặt $y = 0$. Vậy $x \, g(x, 0)$ là bội của $x^2$, và $g(x, 0)$ là bội của $x$. Khi đó $g \in (x, y)$, và $f = xg \in (x^2, xy)$.

Mảnh thứ nhất $(x)$ là một iđêan nguyên tố: đó là iđêan của đường thẳng. Mảnh thứ hai $(x^2, y)$ là nguyên sơ với căn $(x, y)$, theo A4, @def:noeth-primary. Thương của nó $k[x, y]/(x^2, y) \cong k[x]/(x^2)$ có cơ sở $1, x$. Một đa thức $f$ nằm trong $(x^2, y)$ đúng khi $f(0, 0) = 0$ và $\partial f / \partial x (0, 0) = 0$. Vậy mảnh thứ hai là một điểm tại gốc tọa độ, điểm này nhớ một đạo hàm, theo hướng của trục $x$.

Gộp lại, @eq:pdec-opening nói rằng $f \in I$ đúng khi $f$ triệt tiêu trên đường thẳng $x = 0$ và đạo hàm ngang của nó triệt tiêu tại gốc tọa độ. Về mặt tập hợp, điểm thêm vào không thêm gì cho đường thẳng, nó chỉ thêm một điều kiện cấp một. Các nhà hình học gọi nó là một *điểm nhúng* (@fig:pdec-opening).

## Một phân tích thứ hai

Các mảnh không duy nhất. Với mọi $a \in k$,
$$ (x^2, xy) = (x) \cap (x^2, y + ax) . $$ {#eq:pdec-opening-a}
Để thấy điều này, đặt $y' = y + ax$. Khi đó $k[x, y] = k[x, y']$, và $xy' = xy + ax^2$, nên $(x^2, xy') = (x^2, xy)$. Lập luận cho @eq:pdec-opening, với $y'$ thay cho $y$, cho ta @eq:pdec-opening-a. Iđêan $(x^2, y + ax)$ lại là nguyên sơ với căn $(x, y)$. Lần này điểm béo nhớ đạo hàm theo hướng $(1, -a)$, dọc theo đường thẳng $y + ax = 0$ (@fig:pdec-two-decompositions).

Mọi hướng rời khỏi đường thẳng đều dùng được, và chỉ những hướng đó. Hướng $(0, 1)$ của chính đường thẳng cho $(x, y^2)$, và $(x) \cap (x, y^2) = (x)$ làm mất điều kiện. A4, @exr:noeth-two-decompositions cho thêm một lựa chọn nữa, $(x) \cap (x, y)^2$, trong đó điểm nhớ cả hai đạo hàm.

::: figure fig:pdec-two-decompositions {fig=a7-pdec-two-decompositions width=0.95}
Hai phân tích của $(x^2, xy)$. Bên trái, $(x) \cap (x^2, y)$: điểm béo tại gốc tọa độ hướng dọc theo trục $x$. Bên phải, $(x) \cap (x^2, y + x)$: nó hướng dọc theo đường thẳng $y = -x$. Đường thẳng $x = 0$ như nhau ở cả hai hình.
:::

## Điều gì không đổi

A4, @thm:noeth-lasker-noether chứng minh rằng mọi iđêan thực sự của một vành Noether đều là giao của hữu hạn iđêan nguyên sơ. Ví dụ của ta cho thấy một phân tích như vậy có thể và không thể cho ta biết điều gì. Trong mọi phân tích ở trên:

1. có hai mảnh, với các căn $(x)$ và $(x, y)$;
2. mảnh có căn $(x)$ chính là $(x)$;
3. mảnh có căn $(x, y)$ thay đổi từ phân tích này sang phân tích khác.

Chương này chứng minh dạng tổng quát của hai sự kiện đầu, cho các phân tích tối tiểu của iđêan trong một vành Noether, và giải thích sự kiện thứ ba. @sec:pdec-first-uniqueness cố định các căn, và @sec:pdec-associated tìm chúng bên trong $A/I$. @sec:pdec-embedded chứng minh rằng các thành phần tại các iđêan nguyên tố tối tiểu là duy nhất, còn các thành phần khác thì không nhất thiết.

::: check chk:pdec-opening
1. Chứng minh rằng $x^2 y^5 \in (x) \cap (x^2, y)$ và viết nó trong $(x^2, xy)$.
2. Chứng minh rằng $x \notin (x) \cap (x^2, y + 3x)$.
3. Có phải $(x^2, xy) = (x) \cap (x^2, y^2)$ không?
:::
