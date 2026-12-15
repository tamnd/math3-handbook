---
title: "Đồ thị của giá trị tuyệt đối"
source: content/S17-functions-and-graphs/04-absolute-value-functions/02-abs-graphs.md
source_hash: "f6be5c8f"
translator: agent
reviewed_by: ""
---

Một quy tắc cho một đầu ra với mỗi đầu vào là một hàm số, và giá trị tuyệt đối là một quy tắc như vậy. Trong mục này ta vẽ đồ thị của nó, rồi dịch chuyển đồ thị bằng các công cụ của Chương 2, và cuối cùng ta dùng nó để gấp các đồ thị khác.

## Hình chữ V

::: definition def:abs-function (Hàm số giá trị tuyệt đối)
**Hàm số giá trị tuyệt đối** là hàm số $x \mapsto |x|$ với tập xác định $\mathbb{R}$.
:::

Theo @prop:abs-cases, đồ thị của $y = |x|$ gồm hai khúc. Với $x \ge 0$ nó là đường thẳng $y = x$, và với $x < 0$ nó là đường thẳng $y = -x$. @fig:abs-v cho thấy hai nửa đường thẳng. Chúng gặp nhau tại gốc tọa độ và tạo thành một chữ V có đỉnh nhọn.

::: figure fig:abs-v {fig=s17-abs-v width=0.6}
Đồ thị của $y = |x|$ (nét liền): nửa của $y = x$ với $x \ge 0$ và nửa của $y = -x$ với $x < 0$. Các đường nét chấm là các nửa còn lại của hai đường thẳng.
:::

Ta đọc ba điều từ công thức và nhìn thấy chúng trên hình.

1. Tập giá trị là $[0, \infty)$. Mọi đầu ra đều dương hoặc bằng 0, và mỗi $c \ge 0$ là đầu ra của $x = c$.
2. Hàm số là hàm số chẵn, vì $|-x| = |x|$ (@def:eo-even). Đồ thị đối xứng qua trục $y$.
3. Điểm thấp nhất là đỉnh $(0, 0)$. Hai nửa có hệ số góc 1 và $-1$.

## Các bản sao đã dịch chuyển của chữ V

Trong Chương 2, ta đã dịch chuyển các đồ thị bằng @thm:tr-combined. Đồ thị của $y = a f(x - h) + k$ nhận được từ đồ thị của $y = f(x)$ bằng một phép co giãn theo phương thẳng đứng với hệ số $a$ và một phép tịnh tiến sang phải $h$ đơn vị và lên trên $k$ đơn vị. Ta dùng điều này với $f(x) = |x|$.

::: proposition prop:abs-v-shape (Đồ thị của $a|x - h| + k$)
Cho $a \ne 0$, $h$ và $k$ là các số thực. Đồ thị của $y = a|x - h| + k$ gồm hai nửa đường thẳng có hệ số góc $a$ và $-a$, gặp nhau tại đỉnh $(h, k)$. Nó đối xứng qua đường thẳng $x = h$. Với $a > 0$, chữ V quay lên trên và $k$ là giá trị nhỏ nhất. Với $a < 0$, chữ V quay xuống dưới và $k$ là giá trị lớn nhất.
:::

::: proof
Theo @prop:abs-cases, với $x \ge h$ ta có $y = a(x - h) + k$, một đường thẳng có hệ số góc $a$ đi qua $(h, k)$. Với $x < h$ ta có $y = -a(x - h) + k$, một đường thẳng có hệ số góc $-a$ đi qua $(h, k)$. Vậy đồ thị gồm hai nửa đường thẳng xuất phát từ $(h, k)$.

Hàm số $g(t) = a|t| + k$ là hàm số chẵn, nên đồ thị của $y = g(x - h)$ đối xứng qua $x = h$ (@thm:eo-line). Cho $a > 0$. Khi đó $a|x - h| \ge 0$, nên $y \ge k$, với dấu bằng tại $x = h$. Với $a < 0$ ta có $a|x - h| \le 0$, nên $y \le k$, với dấu bằng tại $x = h$.
:::

::: example ex:abs-two-vs (Hai bản sao đã dịch chuyển)
Đồ thị của $y = |x - 3| + 1$ có đỉnh tại $(3, 1)$, quay lên trên và có hệ số góc 1 và $-1$. Nó không có nghiệm, vì $y \ge 1$.

Đồ thị của $y = -2|x + 1| + 4$ có đỉnh tại $(-1, 4)$, vì $x + 1 = x - (-1)$ cho $h = -1$. Nó quay xuống dưới và có hệ số góc $-2$ và 2. Các nghiệm của nó là nghiệm của $2|x + 1| = 4$, tức là $|x + 1| = 2$. Vậy $x = 1$ hoặc $x = -3$ theo @ex:abs-distance-read. @fig:abs-family cho thấy cả hai đồ thị.
:::

::: figure fig:abs-family {fig=s17-abs-family width=0.7}
Đồ thị của $y = |x|$ (nét liền), đồ thị của $y = |x - 3| + 1$ (nét đứt) với đỉnh $(3, 1)$, và đồ thị của $y = -2|x + 1| + 4$ (nét chấm) với đỉnh $(-1, 4)$ và các nghiệm $-3$ và 1.
:::

Một thừa số ở bên trong dấu giá trị tuyệt đối đi ra ngoài theo @prop:abs-product. Chẳng hạn $|2x - 6| = 2|x - 3|$, nên đồ thị của $y = |2x - 6|$ là một chữ V có đỉnh $(3, 0)$ và hệ số góc $\pm 2$. Đỉnh nằm tại nghiệm của biểu thức bên trong dấu giá trị tuyệt đối.

## Gấp một đồ thị

Giá trị tuyệt đối có thể tác động sau một hàm số khác hoặc trước nó. Hai thứ tự cho hai phép gấp khác nhau.

::: proposition prop:abs-fold (Hai phép gấp)
Cho $f$ là một hàm số.

1. Đồ thị của $y = |f(x)|$ trùng với đồ thị của $f$ ở những chỗ $f(x) \ge 0$. Ở những chỗ $f(x) < 0$, nó là ảnh của đồ thị của $f$ qua trục $x$.
2. Giả sử tập xác định của $f$ chứa $-x$ với mỗi $x$ thuộc nó. Đồ thị của $y = f(|x|)$ trùng với đồ thị của $f$ với $x \ge 0$. Với $x < 0$, nó là ảnh qua trục $y$ của phần có $x > 0$.
:::

::: proof
1. Theo @prop:abs-cases, $|f(x)| = f(x)$ ở những chỗ $f(x) \ge 0$, và $|f(x)| = -f(x)$ ở những chỗ $f(x) < 0$. Phép đối xứng qua trục $x$ biến $(p, q)$ thành $(p, -q)$ (@thm:tr-mirror-x).
2. Với $x \ge 0$, $|x| = x$, nên $f(|x|) = f(x)$. Hàm số $x \mapsto f(|x|)$ là hàm số chẵn, vì $f(|-x|) = f(|x|)$. Vậy đồ thị của nó đối xứng qua trục $y$ (@thm:eo-even-graph), và phần có $x < 0$ là ảnh của phần có $x > 0$.
:::

Nói bằng lời: $|f(x)|$ gấp các phần nằm dưới trục $x$ lên trên, còn $f(|x|)$ bỏ nửa bên trái đi và thay nó bằng một bản sao của nửa bên phải.

::: example ex:abs-folds (Gấp một parabol)
Cho $f(x) = x^2 - 4x + 3 = (x - 1)(x - 3)$. Nó âm giữa hai nghiệm 1 và 3, với giá trị nhỏ nhất $f(2) = -1$.

Đồ thị của $y = |x^2 - 4x + 3|$ gấp cung giữa 1 và 3 lên trên. Đồ thị mới có một điểm cao cục bộ tại $(2, 1)$ và các đỉnh nhọn tại $(1, 0)$ và $(3, 0)$.

Vì $|x|^2 = x^2$, hàm số $f(|x|)$ là $x^2 - 4|x| + 3$. Đồ thị của nó giữ phần với $x \ge 0$ và lấy đối xứng phần đó sang nửa bên trái. Nó có bốn nghiệm, $\pm 1$ và $\pm 3$, và hai điểm thấp nhất $(\pm 2, -1)$. @fig:abs-fold cho thấy cả hai đồ thị.
:::

::: figure fig:abs-fold {fig=s17-abs-fold width=1}
(a) Đồ thị của $y = |x^2 - 4x + 3|$ (nét liền). Cung nét đứt là phần của parabol nằm dưới trục $x$ trước khi gấp. (b) Đồ thị của $y = x^2 - 4|x| + 3$, đối xứng qua trục $y$.
:::

::: pitfall pit:abs-corner-sign (Đỉnh của $|x + h|$)
Đỉnh của $y = |x + 2|$ nằm tại $x = -2$, không phải tại $x = 2$. Đỉnh nằm ở chỗ biểu thức bên trong dấu giá trị tuyệt đối bằng 0. Lỗi giống như ở Chương 2 ẩn ở đây: $x + 2 = x - (-2)$ là một phép tịnh tiến sang trái.
:::

::: check chk:abs-graphs
1. Cho biết đỉnh, hướng quay và các hệ số góc của $y = 3|x + 2| - 6$. Tìm các nghiệm của nó.
2. Viết $y = |4 - 2x| + 1$ dưới dạng $a|x - h| + k$ với $a > 0$.
3. Vẽ đồ thị của $y = |x^2 - 1|$ và $y = x^2 - 2|x|$. Cho biết các nghiệm của chúng.
4. Một đồ thị hình chữ V có đỉnh $(2, 5)$ và đi qua $(4, 1)$. Tìm phương trình của nó.
:::
