---
title: "Hàm hệ số góc"
source: content/S24-precalculus/09-secant-slopes/05-sec-slope-function.md
source_hash: "46d2e7f1"
translator: agent
reviewed_by: ""
---

Đồ thị của $y = x^2$ có hệ số góc $2a$ tại điểm có $x = a$. Điểm được giữ cố định trong mỗi lần tính, nhưng câu trả lời là một công thức theo $a$. Tại $x = 1$ hệ số góc là 2, tại $x = 3$ nó là 6, và tại $x = -2$ nó là $-4$. Vậy các hệ số góc của một hàm số tạo thành một hàm số mới.

## Các hệ số góc tạo thành một hàm số

::: definition def:sec-slope-function (Hàm hệ số góc)
Cho $f$ xác định trên một khoảng mở, và giả sử đồ thị của nó có hệ số góc tại mỗi điểm của khoảng đó. Hàm số biến mỗi $x$ của khoảng thành hệ số góc của đồ thị tại $(x, f(x))$ là **hàm hệ số góc** của $f$.
:::

Các kết quả của @sec:sec-powers và @sec:sec-exp-sin cho một bảng.

| hàm số | $x^n$ | $\frac1x$ | $\sqrt x$ | $e^x$ | $b^x$ | $\sin x$ | $\cos x$ |
|---|---|---|---|---|---|---|---|
| hàm hệ số góc | $n x^{n-1}$ | $-\frac{1}{x^2}$ | $\frac{1}{2\sqrt x}$ | $e^x$ | $(\ln b)\, b^x$ | $\cos x$ | $-\sin x$ |

Ở đây $n \ge 1$ là một số tự nhiên và $b > 0$. Hàm nghịch đảo cần $x \ne 0$, và hàm căn cần $x > 0$. Theo @prop:sec-sum-rule, hàm hệ số góc của một tổng là tổng các hàm hệ số góc, và một thừa số hằng giữ nguyên ở phía trước. Vậy hàm hệ số góc của $5x^3 - 2\sin x + 7$ là $15x^2 - 2\cos x$.

Hai dòng của bảng đáng chú ý. Hàm số $e^x$ là hàm hệ số góc của chính nó. Hàm số $2^x$ có hàm hệ số góc $(\ln 2)\, 2^x \approx 0.693 \cdot 2^x$, một bội cố định của chính nó.

::: example ex:sec-growth-rate (Tốc độ tăng của vi khuẩn)
Trong @ex:sec-population có $P(t) = 1000 \cdot 2^t$ tế bào sau $t$ giờ. Theo @cor:sec-base và quy tắc cho bội, hệ số góc của $P$ tại thời điểm $t$ là
$$ 1000 \cdot (\ln 2)\, 2^t = (\ln 2)\, P(t) \approx 0.693\, P(t) $$
tế bào mỗi giờ. Lúc đầu mẻ cấy tăng với tốc độ khoảng 693 tế bào mỗi giờ, và khi có 8000 tế bào, với tốc độ khoảng 5545 tế bào mỗi giờ. Tốc độ tăng tỉ lệ với kích thước, và đó là lý do nó tăng gấp đôi sau mỗi giờ, giống như kích thước.
:::

## Phác họa hàm hệ số góc

Ta có thể phác họa hàm hệ số góc từ một đồ thị mà không cần công thức. Đọc đồ thị từ trái sang phải.

1. Ở đâu tiếp tuyến nằm ngang, hàm hệ số góc bằng 0.
2. Ở đâu đồ thị đi lên, hàm hệ số góc dương, và ở đâu nó đi xuống, hàm hệ số góc âm.
3. Ở đâu đồ thị dốc hơn, hàm hệ số góc nằm xa 0 hơn.
4. Tại một góc nhọn, hàm hệ số góc có một chỗ đứt.

::: example ex:sec-sketch (Hàm hệ số góc của một hàm bậc ba)
@fig:sec-slope-function vẽ đồ thị của $f(x) = x^3 - 3x$ ở trên và hàm hệ số góc của nó ở dưới. Đồ thị đi lên cho tới $x = -1$, đi xuống từ $-1$ đến $1$, và lại đi lên sau 1. Vậy hàm hệ số góc dương, rồi âm, rồi dương, với các không điểm tại $\pm 1$. Đồ thị đi xuống dốc nhất tại $x = 0$, nơi hàm hệ số góc có giá trị nhỏ nhất. Công thức của @ex:sec-cubic xác nhận hình phác họa: hàm hệ số góc là $3x^2 - 3$, một parabol với các không điểm tại $\pm 1$ và giá trị nhỏ nhất $-3$ tại 0.
:::

::: figure fig:sec-slope-function {fig=s24-sec-slope-function width=0.85}
Ở trên, đồ thị của $f(x) = x^3 - 3x$, với các tiếp tuyến nằm ngang tại đỉnh $(-1, 2)$ và tại đáy $(1, -2)$. Ở dưới, với cùng tỉ lệ của $x$, hàm hệ số góc $3x^2 - 3$ của nó. Hàm này dương ở nơi $f$ đi lên, âm ở nơi $f$ đi xuống, và bằng 0 ngay bên dưới đỉnh và đáy.
:::

## Đỉnh, đáy và điểm phẳng

Một hàm số $f$ có một đỉnh tại $a$ nếu $f(x) \le f(a)$ với mọi $x$ trong một khoảng mở quanh $a$. Nó có một đáy tại $a$ nếu $f(x) \ge f(a)$ với mọi $x$ như vậy. Trên đỉnh của một ngọn đồi trơn, con đường nằm ngang trong một khoảnh khắc. Định lý tiếp theo nói điều này bằng hệ số góc.

::: theorem thm:sec-peak (Hệ số góc tại một đỉnh hay một đáy)
Nếu $f$ có một đỉnh hay một đáy tại $a$, và đồ thị của nó có hệ số góc tại $(a, f(a))$, thì hệ số góc này bằng 0.
:::

::: proof
Cho $f$ có một đỉnh tại $a$, và gọi $m$ là hệ số góc. Với các bước $h_n = \frac1n$, từ một chỉ số nào đó trở đi $a + h_n$ nằm trong khoảng, nên $f(a + h_n) - f(a) \le 0$ và hệ số góc của các cát tuyến $\le 0$. Theo @exr:sql-sign, giới hạn của các số $\le 0$ thì $\le 0$, nên $m \le 0$. Với $h_n = -\frac1n$, tử số $\le 0$ và mẫu số âm, nên hệ số góc của các cát tuyến $\ge 0$, và $m \ge 0$. Do đó $m = 0$. Nếu $f$ có một đáy tại $a$ thì $-f$ có một đỉnh tại đó, với hệ số góc $-m$ theo @prop:sec-sum-rule. Vậy $-m = 0$.
:::

Điều ngược lại sai. Đồ thị của $y = x^3$ có hệ số góc $3 \cdot 0^2 = 0$ tại gốc tọa độ, nhưng nó đi lên ở cả hai phía: $x^3 < 0$ khi $x < 0$ và $x^3 > 0$ khi $x > 0$. Gốc tọa độ là một điểm phẳng, không phải đỉnh cũng không phải đáy. @fig:sec-peaks vẽ ba trường hợp.

::: figure fig:sec-peaks {fig=s24-sec-peaks width=0.9}
(a) Một đỉnh và một đáy của $y = x^3 - 3x$, với các tiếp tuyến nằm ngang. (b) Một điểm phẳng của $y = x^3$ tại gốc tọa độ: tiếp tuyến nằm ngang, chính là trục $x$, nhưng đồ thị đi lên ở cả hai phía và cắt qua nó.
:::

::: example ex:sec-box (Lại là chiếc hộp lớn nhất)
Trong @ex:ieq-box, một tấm bìa cạnh 12 trở thành một chiếc hộp không nắp có thể tích $V(x) = x(12 - 2x)^2 = 4x^3 - 48x^2 + 144x$, với $0 < x < 6$. Hàm hệ số góc của nó là
$$ 12x^2 - 96x + 144 = 12(x - 2)(x - 6). $$
Trong khoảng $0 < x < 6$, hàm này chỉ bằng 0 tại $x = 2$. Thể tích nhỏ khi ở gần cả hai đầu, và N1 chứng minh rằng nó có một giá trị lớn nhất ở bên trong. Theo @thm:sec-peak, giá trị này nằm ở nơi hệ số góc bằng 0, tức là tại $x = 2$, với $V(2) = 128$. Bất đẳng thức giữa các trung bình của Chương 3 đã cho cùng chiếc hộp ấy.
:::

::: pitfall pit:sec-flat (Hệ số góc bằng 0 không phải lúc nào cũng là đỉnh)
Một không điểm của hàm hệ số góc đánh dấu một ứng viên, chứ không phải một đỉnh. Điểm đó có thể là một đáy hay một điểm phẳng, như $x^3$ tại 0. Và một đỉnh không nhất thiết có hệ số góc: $-|x|$ có một đỉnh tại 0 và không có hệ số góc tại đó. Hãy kiểm tra từng ứng viên bằng dấu của hệ số góc ở hai phía, và cũng kiểm tra các góc nhọn và các đầu mút của khoảng.
:::

::: check chk:sec-slope-function
1. Viết hàm hệ số góc của $4x^5 - x^2$, $3e^x + \cos x$ và $10^x$.
2. Phác họa một đồ thị đi lên, có tiếp tuyến nằm ngang tại $x = 2$, rồi đi xuống. Phác họa hàm hệ số góc của nó ở bên dưới.
3. Tìm các đỉnh và các đáy của $x^3 - 12x$, và cho biết cái nào là đỉnh, cái nào là đáy.
4. Hệ số góc của $f(x) = x^4$ tại 0 bằng 0. Gốc tọa độ là một đỉnh, một đáy hay một điểm phẳng?
:::
