---
title: "Phép đối xứng"
source: content/S17-functions-and-graphs/02-moving-graphs/04-tr-reflect.md
source_hash: "a72b73f0"
translator: agent
reviewed_by: ""
---

Một phép co giãn với hệ số $a > 0$ giữ đồ thị ở cùng phía của trục $x$. Một hệ số âm lật ngược nó. Đặt một chiếc gương dọc theo trục $x$: ảnh của một điểm ở phía trên trục nằm ở phía dưới trục, cách trục một khoảng như nhau. Hệ số $-1$ ở đầu ra làm điều này. Hệ số $-1$ ở đầu vào đặt chiếc gương dọc theo trục $y$.

## Phép đối xứng qua trục hoành

Ảnh của điểm $(p, q)$ qua trục $x$ là $(p, -q)$. Đoạn thẳng từ $(p, q)$ tới $(p, -q)$ là thẳng đứng, và trục $x$ cắt nó thành hai nửa bằng nhau.

::: theorem thm:tr-mirror-x (Đối xứng qua trục hoành)
Cho $f$ là một hàm số và $g(x) = -f(x)$ trên tập xác định của $f$. Khi đó một điểm $(p, q)$ nằm trên đồ thị của $f$ khi và chỉ khi điểm $(p, -q)$ nằm trên đồ thị của $g$. Vậy đồ thị của $g$ là ảnh của đồ thị của $f$ qua trục $x$.
:::

::: proof
Hai tập xác định là như nhau. Với $p$ thuộc tập xác định, $q = f(p)$ đúng khi và chỉ khi $-q = -f(p) = g(p)$.
:::

Phép biến đổi này là **phép đối xứng qua trục hoành**. Nó giữ nguyên tập xác định. Nó đổi dấu mọi giá trị, nên tập giá trị của $-f$ là tập các số $-y$ với $y$ thuộc tập giá trị của $f$. Các điểm trên trục $x$ không di chuyển, nên $f$ và $-f$ có cùng các nghiệm. Hai đồ thị chỉ gặp nhau tại các điểm này, vì $f(p) = -f(p)$ cho $f(p) = 0$.

::: example ex:tr-mirror-parabola
Đồ thị của $y = -x^2$ là ảnh của parabol $y = x^2$ qua trục $x$. Nó quay xuống dưới, và tập giá trị của nó là $(-\infty, 0]$. Theo cùng cách đó, $y = -\sqrt x$ là nửa dưới của parabol $x = y^2$, với tập giá trị $(-\infty, 0]$ và tập xác định $[0, \infty)$.
:::

Một hệ số âm $a$ là một phép co giãn kèm theo một phép đối xứng. Với $a = -c$ và $c > 0$, ta có $a f(x) = -(c f(x))$. Vậy $y = -3x^2$ là parabol $y = x^2$ được kéo giãn tới gấp ba chiều cao, rồi được lấy đối xứng qua trục $x$. S15 đã mô tả các parabol này trong @prop:par-ax2.

## Phép đối xứng qua trục tung

Ảnh của điểm $(p, q)$ qua trục $y$ là $(-p, q)$.

::: theorem thm:tr-mirror-y (Đối xứng qua trục tung)
Cho $f$ là một hàm số và $g(x) = f(-x)$ với mọi $x$ mà $-x$ thuộc tập xác định của $f$. Khi đó một điểm $(p, q)$ nằm trên đồ thị của $f$ khi và chỉ khi điểm $(-p, q)$ nằm trên đồ thị của $g$. Vậy đồ thị của $g$ là ảnh của đồ thị của $f$ qua trục $y$.
:::

::: proof
Lấy $(p, q)$ trên đồ thị của $f$. Số $x = -p$ có $-x = p$ thuộc tập xác định của $f$, và $g(-p) = f(p) = q$. Vậy $(-p, q)$ nằm trên đồ thị của $g$. Bây giờ lấy $(c, q)$ trên đồ thị của $g$, và đặt $p = -c$. Khi đó $p$ thuộc tập xác định của $f$, và $q = g(c) = f(-c) = f(p)$. Vậy $(p, q)$ nằm trên đồ thị của $f$, và $(c, q) = (-p, q)$.
:::

Phép biến đổi này là **phép đối xứng qua trục tung**. Nó giữ nguyên tập giá trị, và nó lấy đối xứng tập xác định: $x$ thuộc tập xác định của $f(-x)$ khi và chỉ khi $-x$ thuộc tập xác định của $f$. Các điểm trên trục $y$ không di chuyển.

::: example ex:tr-mirror-root
Hàm số $\sqrt{-x}$ xác định khi $-x \ge 0$, tức là với $x \le 0$. Đồ thị của nó là ảnh của đồ thị của $\sqrt x$ qua trục $y$. Nó bắt đầu tại $(0, 0)$ và đi sang trái. Chẳng hạn, tại $x = -4$ ta được $\sqrt{-(-4)} = \sqrt4 = 2$, là giá trị của $\sqrt x$ tại 4. Tập giá trị vẫn là $[0, \infty)$.
:::

::: example ex:tr-mirror-shape
@fig:tr-reflect cho thấy các ảnh đối xứng của hàm số $f$ của @fig:tr-shape. Đồ thị của $y = -f(x)$ đi qua $(-3, -1)$, $(-1, -3)$, $(1, 0)$ và $(3, -2)$, và tập giá trị của nó là $[-3, 0]$. Đồ thị của $y = f(-x)$ đi qua $(3, 1)$, $(1, 3)$, $(-1, 0)$ và $(-3, 2)$. Tập xác định của nó vẫn là $[-3, 3]$, vì khoảng này là ảnh của chính nó qua trục $y$.
:::

::: figure fig:tr-reflect {fig=s17-tr-reflect width=1}
Hàm số $f$ (nét liền) và ba ảnh (nét đứt). (a) $y = -f(x)$, ảnh qua trục $x$. (b) $y = f(-x)$, ảnh qua trục $y$. (c) $y = -f(-x)$, ảnh qua cả hai phép đối xứng: một phép quay nửa vòng quanh gốc tọa độ.
:::

## Cả hai phép đối xứng

Hàm số $g(x) = -f(-x)$ dùng cả hai phép đối xứng. Theo @thm:tr-mirror-y và @thm:tr-mirror-x, điểm $(p, q)$ của đồ thị của $f$ trước hết đi tới $(-p, q)$, rồi tới $(-p, -q)$. Điểm $(-p, -q)$ là ảnh của $(p, q)$ qua một phép quay nửa vòng quanh gốc tọa độ: gốc tọa độ là trung điểm của đoạn thẳng nối hai điểm đó. Vậy đồ thị của $y = -f(-x)$ là đồ thị của $f$ được quay nửa vòng quanh gốc tọa độ. Hình (c) của @fig:tr-reflect cho thấy điều đó.

Một số đồ thị là ảnh của chính chúng. Parabol $y = x^2$ không thay đổi qua phép đối xứng qua trục $y$, vì $(-x)^2 = x^2$. Đồ thị của $y = x^3$ không thay đổi qua phép quay nửa vòng, vì $-(-x)^3 = x^3$. Chương 3 nghiên cứu hai loại đối xứng này. Chương đó gọi một hàm số với $f(-x) = f(x)$ là hàm số chẵn, và một hàm số với $f(-x) = -f(x)$ là hàm số lẻ.

::: example ex:tr-mirror-cubic
Cho $f(x) = x^3 - 3x + 4$. Khi đó $f(-x) = -x^3 + 3x + 4$ và $-f(-x) = x^3 - 3x - 4$. Vậy ảnh của đồ thị của $f$ qua phép quay nửa vòng quanh gốc tọa độ là đồ thị của $y = x^3 - 3x - 4$. Hai đồ thị này là ảnh của đồ thị của $y = x^3 - 3x$ qua các phép tịnh tiến theo phương thẳng đứng, lên trên 4 đơn vị và xuống dưới 4 đơn vị.
:::

::: pitfall pit:tr-minus-placement (Dấu trừ đặt ở đâu)
Ba hàm số $-x^2$, $(-x)^2$ và $-(-x)^2$ lần lượt là $-x^2$, $x^2$ và $-x^2$. Dấu trừ ở phía trước tác động lên đầu ra. Dấu trừ bên trong dấu ngoặc tác động lên đầu vào. Khi không có dấu ngoặc, $-x^2$ có nghĩa là $-(x^2)$, vì lũy thừa được thực hiện trước dấu.
:::

::: check chk:tr-reflect
1. Điểm $(2, 5)$ nằm trên đồ thị của $f$. Điểm nào nằm trên đồ thị của $y = -f(x)$, của $y = f(-x)$, và của $y = -f(-x)$?
2. Tìm tập xác định và tập giá trị của $y = -\sqrt{-x}$, và mô tả đồ thị của nó bằng các phép đối xứng.
3. Cho $f(x) = x^2 - 4x$. Viết công thức của $f(-x)$ và $-f(x)$, và cho biết đỉnh của mỗi đồ thị.
4. Tập xác định của $f$ là $[1, 4]$. Tập xác định của $y = f(-x)$ là gì?
:::
