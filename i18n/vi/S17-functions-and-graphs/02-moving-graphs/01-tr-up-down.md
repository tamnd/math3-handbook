---
title: "Lên và xuống"
source: content/S17-functions-and-graphs/02-moving-graphs/01-tr-up-down.md
source_hash: "b2039277"
translator: agent
reviewed_by: ""
---

Một quả bóng được ném lên từ mặt đất. Sau $t$ giây, độ cao của nó là $h(t) = 20t - 5t^2$ mét. Bây giờ một bạn gái ném cùng quả bóng đó theo cùng cách từ một ban công cao 15 m so với mặt đất. Tại mỗi thời điểm, quả bóng cao hơn trước 15 m. Độ cao của nó là $h(t) + 15$. Đồ thị của độ cao mới là đồ thị cũ được dịch lên trên 15 đơn vị. Trong mục này, ta chứng minh điều đó cho mọi hàm số.

## Một hình để dịch chuyển

Để thấy một thay đổi của công thức làm gì, ta cần một hàm số có đồ thị với một hình dạng rõ ràng. Ta dùng hàm số $f$ có tập xác định $[-3, 3]$, với đồ thị là đường gấp khúc đi qua bốn điểm
$$ (-3, 1), \quad (-1, 3), \quad (1, 0), \quad (3, 2). $$
@fig:tr-shape cho thấy đồ thị này. Giữa hai điểm liên tiếp trong các điểm đó, đồ thị là một đoạn thẳng. Vậy $f(-3) = 1$, $f(-2) = 2$, $f(-1) = 3$, $f(0) = 1.5$, $f(1) = 0$ và $f(3) = 2$. Tập giá trị là $[0, 3]$. Đồ thị không có tính đối xứng nào, nên ta có thể thấy mọi phép biến đổi của nó. Ta dùng hàm số $f$ này trong suốt chương.

::: figure fig:tr-shape {fig=s17-tr-shape width=0.8}
Hàm số $f$ của chương này. Đồ thị của nó là đường gấp khúc đi qua $(-3, 1)$, $(-1, 3)$, $(1, 0)$ và $(3, 2)$. Tập xác định của nó là $[-3, 3]$ và tập giá trị của nó là $[0, 3]$. Bản sao nét đứt là đồ thị của $y = f(x) + 2$, cao hơn 2 đơn vị.
:::

## Cộng một số vào đầu ra

Cho $k$ là một số, và đặt $g(x) = f(x) + k$ với mọi $x$ thuộc tập xác định của $f$. Cỗ máy $g$ cho cỗ máy $f$ chạy, rồi cộng $k$ vào đầu ra.

::: theorem thm:tr-vertical (Phép tịnh tiến theo phương thẳng đứng)
Cho $f$ là một hàm số, $k$ là một số, và $g(x) = f(x) + k$ trên tập xác định của $f$. Khi đó một điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi điểm $(a, b + k)$ nằm trên đồ thị của $g$. Vậy đồ thị của $g$ là đồ thị của $f$ được dịch lên trên $k$ đơn vị khi $k > 0$, và xuống dưới $-k$ đơn vị khi $k < 0$.
:::

::: proof
Hai hàm số $f$ và $g$ có cùng tập xác định. Lấy $a$ thuộc tập đó. Điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi $b = f(a)$. Điều này đúng khi và chỉ khi $b + k = f(a) + k = g(a)$, tức là khi $(a, b + k)$ nằm trên đồ thị của $g$. Một điểm của đồ thị của $g$ có hoành độ $a$ thuộc tập xác định, nên mọi điểm của đồ thị của $g$ đều nhận được theo cách này.
:::

Phép biến đổi này là một **phép tịnh tiến theo phương thẳng đứng**. Mỗi điểm di chuyển dọc theo một đường thẳng đứng, và mọi điểm di chuyển cùng một khoảng $|k|$. Vậy hình dạng của đồ thị không thay đổi. Tập xác định giữ nguyên, và mọi giá trị tăng thêm $k$. Vậy tập giá trị của $g$ là tập giá trị của $f$ với $k$ được cộng vào mỗi phần tử.

::: example ex:tr-shape-up
Trong @fig:tr-shape, đồ thị nét đứt là $y = f(x) + 2$. Điểm $(-1, 3)$ di chuyển tới $(-1, 5)$, và $(1, 0)$ di chuyển tới $(1, 2)$. Tập xác định vẫn là $[-3, 3]$, và tập giá trị là $[2, 5]$.
:::

::: example ex:tr-up-family
@fig:tr-up cho thấy $y = x^2$, $y = x^2 + 3$ và $y = x^2 - 2$. Đỉnh $(0, 0)$ di chuyển tới $(0, 3)$ và tới $(0, -2)$. Tập giá trị $[0, \infty)$ trở thành $[3, \infty)$ và $[-2, \infty)$. Đồ thị của $y = x^2 - 2$ gặp trục $x$ tại nơi $x^2 = 2$, tức là tại $x = \pm\sqrt2$. Đồ thị của $y = x^2 + 3$ không bao giờ gặp trục này.
:::

::: figure fig:tr-up {fig=s17-tr-up width=0.8}
Parabol $y = x^2$ (nét liền) và các bản sao $y = x^2 + 3$ và $y = x^2 - 2$ của nó (nét đứt). Mỗi điểm di chuyển dọc theo một đường thẳng đứng một khoảng như nhau, nên các bản sao có cùng hình dạng.
:::

## Các nghiệm di chuyển

Một phép tịnh tiến theo phương thẳng đứng không làm thay đổi tập xác định, nhưng nó làm các nghiệm di chuyển. Các nghiệm của $g(x) = f(x) + k$ là các nghiệm của phương trình $f(x) = -k$. Vậy một phép tịnh tiến theo phương thẳng đứng có thể tạo ra nghiệm và có thể làm mất nghiệm, như trong @ex:tr-up-family.

::: example ex:tr-roots-shift
Với những số $k$ nào thì phương trình $x^2 - 4x + k = 0$ có hai nghiệm? Viết $x^2 - 4x + k = (x - 2)^2 - 4 + k$. Đồ thị của $y = x^2 - 4x$ có đỉnh $(2, -4)$. Cộng thêm $k$ đưa đỉnh tới $(2, k - 4)$. Parabol quay lên trên, nên nó gặp trục $x$ tại hai điểm khi và chỉ khi đỉnh nằm dưới trục: $k - 4 < 0$, tức là $k < 4$. Biệt thức $16 - 4k > 0$ cho cùng một câu trả lời.
:::

::: example ex:tr-reciprocal-up
Đồ thị của $y = \frac1x + 1$ là đồ thị của $y = \frac1x$ được dịch lên trên 1 đơn vị. Hàm số $\frac1x$ không bao giờ nhận giá trị 0, nên $\frac1x + 1$ không bao giờ nhận giá trị 1. Một giá trị bị thiếu như vậy đã xuất hiện trong @ex:dom-range-fraction, ở đó $\frac{x + 1}{x - 2}$ không nhận giá trị 1. Mục 5 cho thấy đồ thị của nó cũng là một bản sao đã dịch chuyển của $y = \frac1x$.
:::

::: pitfall pit:tr-add-output (Cộng vào đầu ra, không phải vào đầu vào)
Công thức $f(x) + 3$ cộng 3 sau khi cỗ máy $f$ đã làm việc. Công thức $f(x + 3)$ cộng 3 trước đó. Chúng là hai hàm số khác nhau. Với $f(x) = x^2$ và $x = 1$, ta được $f(1) + 3 = 4$ nhưng $f(1 + 3) = 16$. Mục 2 cho thấy $f(x + 3)$ làm gì với đồ thị.
:::

::: check chk:tr-up-down
1. Đồ thị của $f$ đi qua $(2, -1)$. Điểm nào của đồ thị của $y = f(x) - 4$ nằm phía trên hoặc phía dưới điểm này?
2. Mô tả đồ thị của $y = \sqrt{x} + 2$ như một đồ thị đã dịch chuyển. Tập xác định và tập giá trị của nó là gì?
3. Hàm số $f$ của @fig:tr-shape có tập giá trị $[0, 3]$. Tìm tập giá trị của $y = f(x) - 3$, và số nghiệm của nó.
4. Với những $k$ nào thì phương trình $x^2 + 6x + k = 0$ vô nghiệm? Hãy dùng một phép tịnh tiến theo phương thẳng đứng.
:::
