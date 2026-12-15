---
title: "Tiếp tuyến"
source: content/S15-polynomials-and-quadratic-equations/12-line-meets-parabola/03-sys-tangent.md
source_hash: "560bc830"
translator: agent
reviewed_by: ""
---

Trong Mục 2 đường thẳng $y = 2x - 4$ gặp parabol $y = x^2 - 4x + 5$ tại đúng một điểm, và nó không cắt ngang parabol. Nó tiếp xúc với parabol. Một đường thẳng thẳng đứng cũng gặp parabol tại đúng một điểm, nhưng nó cắt ngang parabol. Trong mục này ta đặt tên cho loại đường thẳng thứ nhất và tìm mọi đường thẳng như vậy.

## Định nghĩa

Trục của parabol $y = ax^2 + bx + c$ là một đường thẳng thẳng đứng (@def:par-vertex). Các đường thẳng song song với trục là các đường thẳng thẳng đứng, và theo @prop:sys-vertical mỗi đường thẳng đó gặp parabol tại một điểm. Ta không tính các đường thẳng này. @fig:sys-vertical so sánh một đường thẳng như vậy với một đường thẳng thuộc loại mà ta cần.

::: definition def:sys-tangent (Tiếp tuyến)
Cho $a \ne 0$. Một **tiếp tuyến** của parabol $y = ax^2 + bx + c$ là một đường thẳng không thẳng đứng và có đúng một điểm chung với parabol. Điểm chung đó là tiếp điểm, và ta nói rằng đường thẳng tiếp xúc với parabol tại điểm này.
:::

Theo @thm:sys-line-parabola, đường thẳng $y = mx + n$ là một tiếp tuyến khi và chỉ khi phương trình kết hợp $ax^2 + (b - m)x + (c - n) = 0$ có biệt thức bằng 0. Khi đó nghiệm là một nghiệm kép (@def:qf-double-root), và nó là hoành độ của tiếp điểm.

::: figure fig:sys-vertical {fig=s15-sys-vertical width=1}
(a) Đường thẳng thẳng đứng $x = 1$ gặp parabol $y = x^2$ chỉ tại $(1, 1)$, nhưng nó cắt ngang parabol: nó không phải là một tiếp tuyến. (b) Đường thẳng $y = 2x - 1$ cũng gặp parabol chỉ tại $(1, 1)$. Parabol nằm phía trên nó. Đường thẳng này là tiếp tuyến tại $(1, 1)$.
:::

## Tiếp tuyến của y = x²

::: proposition prop:sys-tangent-slope (Tiếp tuyến của $y = x^2$)
Cho $t$ là một số. Parabol $y = x^2$ có đúng một tiếp tuyến với tiếp điểm $(t, t^2)$. Tiếp tuyến đó có hệ số góc $2t$, và phương trình của nó là
$$ y = 2tx - t^2. $$
:::

::: proof
Một đường thẳng đi qua $(t, t^2)$ và không thẳng đứng có phương trình $y = k(x - t) + t^2$ với một hệ số góc $k$ nào đó. Các điểm chung của nó với $y = x^2$ đến từ phương trình $x^2 = k(x - t) + t^2$, tức là
$$ x^2 - t^2 - k(x - t) = 0, \qquad (x - t)(x + t - k) = 0. $$
Theo tính chất tích bằng không (@thm:zp-zero-product), các nghiệm là $x = t$ và $x = k - t$. Đường thẳng có đúng một điểm chung với parabol khi hai nghiệm bằng nhau, tức là khi $k - t = t$, hay $k = 2t$. Với mọi hệ số góc $k$ khác, đường thẳng có điểm chung thứ hai với $x = k - t$. Vậy tiếp tuyến duy nhất tại $(t, t^2)$ có hệ số góc $2t$, và phương trình của nó là $y = 2t(x - t) + t^2 = 2tx - t^2$.
:::

Hệ số góc $2t$ tăng theo $t$. Tại đỉnh $(0, 0)$ tiếp tuyến là đường thẳng nằm ngang $y = 0$. Ở xa về bên phải các tiếp tuyến dốc lên, và ở bên trái chúng dốc xuống (@fig:sys-tangents).

::: figure fig:sys-tangents {fig=s15-sys-tangents width=0.8}
Parabol $y = x^2$ với các tiếp tuyến của nó tại các điểm có $t = -1$, $0$, $1$ và $2$. Hệ số góc của chúng là $-2$, $0$, $2$ và $4$. Mỗi tiếp tuyến gặp trục $y$ ở độ cao $-t^2$.
:::

Tiếp tuyến $y = 2tx - t^2$ gặp trục $y$ tại điểm $(0, -t^2)$. Điểm này nằm dưới gốc tọa độ một khoảng bằng khoảng cách từ tiếp điểm tới trục $x$. Vậy ta có thể vẽ tiếp tuyến tại $(t, t^2)$ bằng thước thẳng: nối tiếp điểm với điểm $(0, -t^2)$. Với $t = 2$, nối $(2, 4)$ với $(0, -4)$.

::: example ex:sys-tangent-at
Tìm tiếp tuyến của $y = x^2$ tại điểm $(3, 9)$, và kiểm tra nó bằng biệt thức.

Ở đây $t = 3$, nên tiếp tuyến là $y = 6x - 9$. Kiểm tra: phương trình kết hợp là $x^2 - 6x + 9 = 0$, với $D = 36 - 36 = 0$. Nó là $(x - 3)^2 = 0$, nên điểm chung duy nhất có $x = 3$.
:::

## Mọi parabol

Cùng một chứng minh dùng được cho mọi parabol. Nó cũng cho thấy parabol nằm về phía nào của tiếp tuyến.

::: proposition prop:sys-tangent-general (Tiếp tuyến của một parabol)
Cho $a \ne 0$, cho $f(x) = ax^2 + bx + c$, và cho $t$ là một số. Parabol $y = f(x)$ có đúng một tiếp tuyến với tiếp điểm $(t, f(t))$. Hệ số góc của nó là $2at + b$, và phương trình của nó là
$$ y = f(t) + (2at + b)(x - t). $$
Với mọi $x$, độ cao của parabol so với tiếp tuyến này là
$$ f(x) - \big(f(t) + (2at + b)(x - t)\big) = a(x - t)^2. $$
:::

::: proof
Một đường thẳng đi qua $(t, f(t))$ với hệ số góc $k$ có phương trình $y = f(t) + k(x - t)$. Hiệu giữa parabol và đường thẳng là
$$ f(x) - f(t) - k(x - t) = a(x^2 - t^2) + b(x - t) - k(x - t) = (x - t)\big(a(x + t) + b - k\big). $$
Hiệu này bằng 0 với $x = t$ và với $x$ thỏa mãn $a(x + t) + b - k = 0$, tức là $x = \frac{k - b}{a} - t$. Hai nghiệm bằng nhau khi và chỉ khi $\frac{k - b}{a} = 2t$, tức là $k = 2at + b$. Với hệ số góc này, nhân tử thứ hai là $a(x + t) + b - 2at - b = a(x - t)$. Vậy hiệu bằng $a(x - t)^2$.
:::

Nếu $a > 0$, thì $a(x - t)^2 > 0$ với mọi $x \ne t$. Vậy một parabol quay lên trên nằm phía trên mỗi tiếp tuyến của nó, và nó chỉ tiếp xúc với tiếp tuyến tại tiếp điểm. Nếu $a < 0$, parabol nằm phía dưới mỗi tiếp tuyến của nó. Đây là sự khác nhau giữa một tiếp tuyến và một đường thẳng thẳng đứng: tiếp tuyến không cắt ngang parabol.

Tại đỉnh $t = -\frac{b}{2a}$ hệ số góc là $2at + b = 0$. Vậy tiếp tuyến tại đỉnh nằm ngang, như ta đã thấy với $y = x^2$.

::: example ex:sys-tangent-general
Tìm tiếp tuyến của $y = x^2 - 4x + 5$ tại điểm có $x = 3$.

Ở đây $a = 1$, $b = -4$ và $f(3) = 9 - 12 + 5 = 2$. Hệ số góc là $2 \cdot 1 \cdot 3 - 4 = 2$. Tiếp tuyến là $y = 2 + 2(x - 3) = 2x - 4$. Đây là đường thẳng của @ex:sys-three-lines tiếp xúc với parabol tại $(3, 2)$. Độ cao của parabol so với nó là $(x - 3)^2$.
:::

## Tiếp tuyến đi qua một điểm cho trước

Từ một điểm nằm dưới parabol $y = x^2$ ta có thể vẽ hai tiếp tuyến. Đó là những tiếp tuyến nào?

::: example ex:sys-from-point
Tìm các tiếp tuyến của $y = x^2$ đi qua điểm $(0, -1)$.

Cách thứ nhất. Tiếp tuyến tại $(t, t^2)$ là $y = 2tx - t^2$. Nó đi qua $(0, -1)$ khi $-1 = 2t \cdot 0 - t^2$, tức là $t^2 = 1$. Vậy $t = 1$ hoặc $t = -1$. Các tiếp tuyến là $y = 2x - 1$ và $y = -2x - 1$, với các tiếp điểm $(1, 1)$ và $(-1, 1)$.

Cách thứ hai. Một đường thẳng đi qua $(0, -1)$ và không thẳng đứng là $y = kx - 1$. Phương trình kết hợp là $x^2 - kx + 1 = 0$. Đường thẳng là một tiếp tuyến khi $D = k^2 - 4 = 0$, tức là $k = 2$ hoặc $k = -2$. Ta tìm được cùng hai đường thẳng (@fig:sys-from-point).
:::

::: figure fig:sys-from-point {fig=s15-sys-from-point width=0.8}
Từ điểm $(0, -1)$ có hai tiếp tuyến đi tới parabol $y = x^2$. Chúng tiếp xúc với parabol tại $(1, 1)$ và $(-1, 1)$, và hệ số góc của chúng là $2$ và $-2$.
:::

::: pitfall pit:sys-vertical-tangent (Một điểm chung là chưa đủ)
Đường thẳng $x = 2$ gặp parabol $y = x^2$ chỉ tại $(2, 4)$. Nó vẫn không phải là một tiếp tuyến: nó thẳng đứng, và nó cắt ngang parabol. Với một parabol, “đúng một điểm chung” chỉ định nghĩa tiếp tuyến cho các đường thẳng không thẳng đứng. Với các đường cong khác, những từ này không cho tiếp tuyến. Đường thẳng $y = 3x - 2$ tiếp xúc với đồ thị của $y = x^3$ tại $(1, 1)$, và nó gặp lại đồ thị tại $(-2, -8)$. Các cuốn sách sau định nghĩa tiếp tuyến của những đường cong như vậy theo một cách khác.
:::

::: check chk:sys-tangent
1. Tìm tiếp tuyến của $y = x^2$ tại điểm $(-2, 4)$.
2. Đường thẳng $y = 4x - 3$ có phải là một tiếp tuyến của $y = x^2$ không? Còn đường thẳng $y = 4x - 4$ thì sao?
3. Tìm tiếp tuyến của $y = 2x^2 - x$ tại điểm có $x = 1$.
4. Tìm các tiếp tuyến của $y = x^2$ đi qua điểm $(1, -8)$.
:::
