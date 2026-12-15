---
title: "Các trục đối xứng khác và các tâm đối xứng khác"
source: content/S17-functions-and-graphs/03-symmetry/05-eo-other-centres.md
source_hash: "454c7c4f"
translator: agent
reviewed_by: ""
---

Parabol $y = x^2 - 4x + 1$ không chẵn, nhưng nó có một trục đối xứng: trục của nó, đường thẳng $x = 2$. Đường cong bậc ba $y = x^3 - 6x^2 + 9x - 4$ không lẻ, nhưng nó có một tâm đối xứng: một điểm mà phép quay nửa vòng quanh nó biến đồ thị thành chính nó. Trong mục này, ta tìm các trục đối xứng và các tâm đối xứng như vậy. Ý tưởng là dùng Chương 2 để dịch chuyển đồ thị cho tới khi trục đối xứng là trục $y$ hoặc tâm đối xứng là gốc tọa độ.

## Một trục đối xứng thẳng đứng

Phép đối xứng qua đường thẳng đứng $x = m$ biến điểm $(m + t, q)$ thành $(m - t, q)$. Một đồ thị là đối xứng qua đường thẳng $x = m$ khi phép đối xứng này biến nó thành chính nó.

::: theorem thm:eo-line (Đối xứng qua một đường thẳng đứng)
Cho $f$ là một hàm số và $m$ là một số, và giả sử $m - t$ thuộc tập xác định của $f$ mỗi khi $m + t$ thuộc tập xác định đó. Ba khẳng định sau là tương đương.

1. Đồ thị của $f$ đối xứng qua đường thẳng $x = m$.
2. $f(m - t) = f(m + t)$ với mọi $t$ mà $m + t$ thuộc tập xác định.
3. Hàm số $g(t) = f(t + m)$ là chẵn.
:::

::: proof
Các khẳng định 2 và 3 nói cùng một điều, vì $g(-t) = f(m - t)$ và $g(t) = f(m + t)$. Đồ thị của $g$ là đồ thị của $f$ được dịch sang trái $m$ đơn vị (@thm:tr-horizontal). Phép biến đổi này biến đường thẳng $x = m$ thành trục $y$, và nó biến một cặp điểm đối xứng nhau qua $x = m$ thành một cặp điểm đối xứng nhau qua trục $y$. Vậy khẳng định 1 đúng với $f$ khi và chỉ khi đồ thị của $g$ đối xứng qua trục $y$. Theo @thm:eo-even-graph, điều này đúng khi và chỉ khi $g$ là chẵn.
:::

::: example ex:eo-parabola-axis
Cho $f(x) = x^2 - 4x + 1$. Khi đó $g(t) = f(t + 2) = (t + 2)^2 - 4(t + 2) + 1 = t^2 - 3$, là một hàm số chẵn. Vậy đồ thị của $f$ đối xứng qua đường thẳng $x = 2$. @fig:eo-axis cho thấy các cặp điểm $(0, 1)$ và $(4, 1)$, và $(1, -2)$ và $(3, -2)$. Đây là trục đối xứng của S15: với $y = ax^2 + bx + c$, nó là đường thẳng $x = -\frac{b}{2a}$ (@thm:par-vertex).
:::

::: figure fig:eo-axis {fig=s17-eo-axis width=1}
(a) Parabol $y = x^2 - 4x + 1$ đối xứng qua đường thẳng $x = 2$ (nét đứt). Các cặp điểm có cùng độ cao nằm cách đường thẳng đó những khoảng bằng nhau. (b) Đồ thị của $y = |x - 3| + 1$ đối xứng qua đường thẳng $x = 3$.
:::

::: example ex:eo-abs-axis
Đồ thị của $y = |x - 3| + 1$ là đồ thị của hàm số chẵn $|x| + 1$ được dịch sang phải 3 đơn vị. Vậy nó đối xứng qua đường thẳng $x = 3$. Hình (b) của @fig:eo-axis cho thấy điều đó.
:::

## Một tâm đối xứng

Phép quay nửa vòng quanh điểm $(m, c)$ biến $(m + t, c + s)$ thành $(m - t, c - s)$. Một đồ thị là đối xứng qua điểm $(m, c)$ khi phép quay nửa vòng này biến nó thành chính nó.

::: theorem thm:eo-centre (Đối xứng qua một điểm)
Cho $f$ là một hàm số và $(m, c)$ là một điểm, và giả sử $m - t$ thuộc tập xác định của $f$ mỗi khi $m + t$ thuộc tập xác định đó. Ba khẳng định sau là tương đương.

1. Đồ thị của $f$ đối xứng qua điểm $(m, c)$.
2. $f(m - t) + f(m + t) = 2c$ với mọi $t$ mà $m + t$ thuộc tập xác định.
3. Hàm số $g(t) = f(t + m) - c$ là lẻ.
:::

::: proof
Khẳng định 3 nói rằng $f(-t + m) - c = -\big(f(t + m) - c\big)$ với mọi $t$ như vậy, tức là $f(m - t) + f(m + t) = 2c$. Đây là khẳng định 2. Đồ thị của $g$ là đồ thị của $f$ được dịch sang trái $m$ đơn vị và xuống dưới $c$ đơn vị (@prop:tr-shifts-commute). Phép biến đổi này biến điểm $(m, c)$ thành gốc tọa độ, và nó biến một cặp điểm đối xứng nhau qua $(m, c)$ thành một cặp điểm đối xứng nhau qua gốc tọa độ. Vậy khẳng định 1 đúng với $f$ khi và chỉ khi đồ thị của $g$ đối xứng qua gốc tọa độ. Theo @thm:eo-odd-graph, điều này đúng khi và chỉ khi $g$ là lẻ.
:::

Khẳng định 2 có một hình ảnh. Điểm $(m, c)$ là trung điểm của đoạn thẳng nối $(m - t, f(m - t))$ với $(m + t, f(m + t))$. Trung bình cộng của hai độ cao là $c$.

## Mọi hàm số bậc ba đều có một tâm đối xứng

::: proposition prop:eo-cubic-centre (Tâm đối xứng của một hàm số bậc ba)
Cho $f(x) = x^3 + px^2 + qx + r$, và đặt $m = -\frac p3$. Khi đó đồ thị của $f$ đối xứng qua điểm $(m, f(m))$.
:::

::: proof
Khai triển $f(t + m)$:
$$ (t + m)^3 + p(t + m)^2 + q(t + m) + r = t^3 + (3m + p)t^2 + (3m^2 + 2pm + q)t + (m^3 + pm^2 + qm + r). $$
Với $m = -\frac p3$, hệ số $3m + p$ của $t^2$ bằng 0. Hạng tử tự do là $f(m)$. Vậy $f(t + m) - f(m) = t^3 + kt$ với số $k = 3m^2 + 2pm + q$. Đây là một đa thức lẻ (@prop:eo-polynomial). Theo @thm:eo-centre, đồ thị đối xứng qua $(m, f(m))$.
:::

::: example ex:eo-cubic-centre
Cho $f(x) = x^3 - 6x^2 + 9x - 4$. Ở đây $p = -6$, nên $m = 2$ và $f(2) = 8 - 24 + 18 - 4 = -2$. Tâm đối xứng là $(2, -2)$. Kiểm tra bằng một cặp điểm: $f(0) = -4$ và $f(4) = 64 - 96 + 36 - 4 = 0$. Trung bình cộng của hai độ cao là $\frac{-4 + 0}{2} = -2$. @fig:eo-centre cho thấy đồ thị và cặp điểm đó. Chính hàm số bậc ba này đã xuất hiện trong Chương 2, là đồ thị của $y = x^3 - 3x$ được dịch sang phải 2 đơn vị và xuống dưới 2 đơn vị.
:::

::: figure fig:eo-centre {fig=s17-eo-centre width=0.8}
Đường cong bậc ba $y = x^3 - 6x^2 + 9x - 4$ đối xứng qua điểm $(2, -2)$. Các điểm $(0, -4)$ và $(4, 0)$ là một cặp: tâm đối xứng là trung điểm của đoạn thẳng nối chúng.
:::

::: example ex:eo-fraction-centre
Trong Chương 2, ta đã viết $\frac{x + 1}{x - 2} = 1 + \frac{3}{x - 2}$. Với $m = 2$ và $c = 1$, hàm số $g(t) = \frac{3}{t}$ là lẻ. Vậy đồ thị của $\frac{x + 1}{x - 2}$ đối xứng qua điểm $(2, 1)$. Điểm này không nằm trên đồ thị: nó là giao điểm của hai đường thẳng $x = 2$ và $y = 1$ mà đồ thị tiến sát tới.
:::

::: pitfall pit:eo-centre-on-graph (Tâm đối xứng không nhất thiết nằm trên đồ thị)
Với một hàm số xác định tại $m$, khẳng định 2 với $t = 0$ cho $2f(m) = 2c$, nên tâm đối xứng là $(m, f(m))$ và nằm trên đồ thị. Với một hàm số không xác định tại $m$, như trong @ex:eo-fraction-centre, tâm đối xứng không phải là một điểm của đồ thị.
:::

::: check chk:eo-centres
1. Chứng tỏ rằng đồ thị của $y = x^2 + 6x + 2$ đối xứng qua đường thẳng $x = -3$.
2. Tìm tâm đối xứng của $y = x^3 + 3x^2$.
3. Đồ thị của $f$ đối xứng qua đường thẳng $x = 1$, và $f(5) = 7$. Tìm một giá trị khác của $f$.
4. Đồ thị của $f$ đối xứng qua điểm $(1, 2)$, và $f(4) = 0$. Tìm $f(-2)$ và $f(1)$, nếu 1 thuộc tập xác định.
:::
