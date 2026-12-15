---
title: "Dịch chuyển parabol"
source: content/S15-polynomials-and-quadratic-equations/09-parabolas/02-par-shifts.md
source_hash: "4c5a3f71"
translator: agent
reviewed_by: ""
---

Đồ thị của $y = x^2 + 3$ là đồ thị của $y = x^2$ được nâng lên 3 đơn vị: ở trên mỗi $x$, giá trị lớn hơn 3. Đồ thị của $y = (x - 3)^2$ là gì? Các giá trị của nó là các giá trị của $x^2$, nhưng chậm hơn 3 vị trí: giá trị của $(x - 3)^2$ tại $x = 5$ là giá trị của $x^2$ tại $x = 2$.

## Lên và xuống, sang trái và sang phải

| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|
| $y = (x - 3)^2$ | 9 | 4 | 1 | 0 | 1 | 4 | 9 |

Bảng giá trị của $y = (x - 3)^2$ là bảng giá trị của $y = x^2$ được dịch sang phải 3 đơn vị. Đỉnh ở $x = 3$, không phải ở $x = 0$ (@fig:par-shifts).

::: figure fig:par-shifts {fig=s15-par-shifts width=1}
(a) Đồ thị của $y = x^2 + 3$ là đồ thị của $y = x^2$ được dịch lên trên 3 đơn vị. (b) Đồ thị của $y = (x - 3)^2$ là đồ thị của $y = x^2$ được dịch sang phải 3 đơn vị. Các mũi tên cho thấy các điểm $(-1, 1)$, $(0, 0)$ và $(2, 4)$ đi tới đâu.
:::

Ta chứng minh điều đó bằng cách theo dõi từng điểm. Lấy một điểm $(u, u^2)$ của đồ thị $y = x^2$. Dịch nó sang phải 3 đơn vị: nó tới $(u + 3, u^2)$. Điểm này nằm trên đồ thị của $y = (x - 3)^2$, vì $\big((u + 3) - 3\big)^2 = u^2$. Ngược lại, mỗi điểm $(x, y)$ của đồ thị $y = (x - 3)^2$ đến từ điểm $(x - 3, y)$ của $y = x^2$. Vậy đồ thị sau khi dịch chính là toàn bộ đồ thị mới, không hơn không kém.

::: pitfall pit:par-shift-direction
Đồ thị của $y = (x - 3)^2$ được dịch sang phải, và đồ thị của $y = (x + 3)^2$ được dịch sang trái. Dấu trừ đi cùng với phép dịch sang phải. Hãy kiểm tra bằng đỉnh: $(x - 3)^2 = 0$ tại $x = 3$, ở bên phải của 0.
:::

## Dạng đỉnh

Kết hợp phép dịch lên trên và phép dịch sang phải, ta được hình ảnh tổng quát.

::: definition def:par-vertex-form (Dạng đỉnh)
**Dạng đỉnh** của một hàm số bậc hai là $f(x) = a(x - h)^2 + k$, với các số $a \ne 0$, $h$ và $k$.
:::

Đây là dạng hoàn thành bình phương của Chương 7. Cái tên này đến từ mệnh đề tiếp theo.

::: proposition prop:par-vertex-form (Đồ thị của dạng đỉnh)
Cho $a \ne 0$. Đồ thị của $y = a(x - h)^2 + k$ là đồ thị của $y = ax^2$ được dịch sang phải $h$ đơn vị và lên trên $k$ đơn vị. Nó là một parabol có đỉnh $(h, k)$ và trục đối xứng $x = h$. Nó quay lên trên nếu $a > 0$ và quay xuống dưới nếu $a < 0$.
:::

::: proof
Lấy một điểm $(u, au^2)$ của đồ thị $y = ax^2$. Nó được dịch tới $(u + h, au^2 + k)$. Điểm này nằm trên đồ thị mới, vì $a\big((u + h) - h\big)^2 + k = au^2 + k$. Ngược lại, một điểm $(x, y)$ của đồ thị mới đến từ điểm $(x - h, y - k)$, và $y - k = a(x - h)^2$, nên điểm này nằm trên đồ thị của $y = ax^2$. Vậy đồ thị mới là đồ thị đã được dịch.

Phép dịch đưa đỉnh $(0, 0)$ của $y = ax^2$ tới $(h, k)$, và trục $x = 0$ tới đường thẳng $x = h$. Bằng các số: với mọi $t$,
$$ f(h + t) = at^2 + k = a(-t)^2 + k = f(h - t), $$
nên các điểm cách $x = h$ cùng một khoảng $t$ ở hai phía có cùng độ cao. Nếu $a > 0$, thì $f(x) - k = a(x - h)^2 \ge 0$, với dấu bằng chỉ tại $x = h$, nên $(h, k)$ là điểm thấp nhất. Nếu $a < 0$, cùng hiệu đó $\le 0$, và $(h, k)$ là điểm cao nhất.
:::

::: example ex:par-read-vertex
Đọc ra đỉnh, trục và hướng.

(a) $y = 2(x - 1)^2 - 3$: đỉnh $(1, -3)$, trục $x = 1$, quay lên trên.

(b) $y = -(x + 2)^2 + 4$: ở đây $x + 2 = x - (-2)$, nên $h = -2$. Đỉnh $(-2, 4)$, trục $x = -2$, quay xuống dưới.

(c) $y = \frac{1}{2}x^2 - 5$: ở đây $h = 0$. Đỉnh $(0, -5)$, trục $x = 0$, quay lên trên.

(d) $y = 3(x - 4)^2$: ở đây $k = 0$. Đỉnh $(4, 0)$, trục $x = 4$, quay lên trên. Đỉnh nằm trên trục $x$.
:::

@fig:par-vertex-form cho thấy parabol của (a) với đỉnh, trục và hai điểm đối xứng của nó.

::: figure fig:par-vertex-form {fig=s15-par-vertex-form width=0.75}
Đồ thị của $y = 2(x - 1)^2 - 3$, với đỉnh $(1, -3)$ và trục nét đứt $x = 1$. Các điểm $(0, -1)$ và $(2, -1)$ nằm ở cùng độ cao ở hai phía của trục. Đồ thị gặp trục $x$ tại $1 \pm \sqrt{1.5}$.
:::

Dạng đỉnh cũng cho ta các giao điểm với các trục. Trong (a), tại $x = 0$: $y = 2 \cdot 1 - 3 = -1$. Để tìm các giao điểm với trục $x$, hãy giải $2(x - 1)^2 - 3 = 0$: $(x - 1)^2 = \frac{3}{2}$, nên $x = 1 \pm \sqrt{1.5}$, khoảng $-0.22$ và $2.22$. Trong (b), $-(x + 2)^2 + 4 = 0$ cho $(x + 2)^2 = 4$, nên $x = 0$ hoặc $x = -4$.

## Từ hình vẽ tới phương trình

Nếu ta biết đỉnh và một điểm nữa, ta biết parabol.

::: example ex:par-from-vertex
Một parabol có đỉnh $(3, -2)$ và đi qua $(5, 6)$. Tìm phương trình của nó.

Theo @prop:par-vertex-form, $y = a(x - 3)^2 - 2$ với một số $a$ nào đó. Điểm $(5, 6)$ cho $6 = a \cdot 4 - 2$, nên $a = 2$. Phương trình là $y = 2(x - 3)^2 - 2$, hoặc, sau khi khai triển, $y = 2x^2 - 12x + 16$.
:::

::: example ex:par-arch
Một nhịp cầu có hình dạng một parabol. Nó rộng 20 m ở mặt nước và cao 5 m ở chính giữa. Nó cao bao nhiêu ở chỗ cách một đầu 4 m?

Đặt gốc tọa độ ở trung điểm của đường mặt nước. Đỉnh là $(0, 5)$, và nhịp cầu gặp mặt nước tại $(-10, 0)$ và $(10, 0)$. Vậy $y = a x^2 + 5$, và $0 = 100a + 5$ cho $a = -\frac{1}{20}$. Ở chỗ cách đầu 4 m, $x = 6$: $y = -\frac{36}{20} + 5 = 3.2$. Ở đó nhịp cầu cao 3.2 m.
:::

Cách chọn gốc tọa độ làm cho công việc ngắn gọn. Với gốc tọa độ ở một đầu, đỉnh sẽ là $(10, 5)$, và phương trình $y = -\frac{1}{20}(x - 10)^2 + 5$ cho cùng độ cao 3.2 tại $x = 4$.

::: check chk:par-shifts
1. Cho biết đỉnh, trục và hướng: (a) $y = (x - 5)^2 + 1$ (b) $y = -3(x + 1)^2$ (c) $y = 4 - x^2$.
2. Đồ thị của $y = x^2$ được dịch sang trái 2 đơn vị và xuống dưới 3 đơn vị. Viết phương trình của đồ thị mới.
3. Một parabol có đỉnh $(-1, 4)$ và đi qua $(1, 0)$. Tìm phương trình của nó.
4. Tìm các giao điểm với trục $x$ của $y = (x - 2)^2 - 9$.
:::
