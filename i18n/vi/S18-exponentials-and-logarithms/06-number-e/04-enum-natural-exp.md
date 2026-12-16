---
title: "Hàm số e mũ x"
source: content/S18-exponentials-and-logarithms/06-number-e/04-enum-natural-exp.md
source_hash: "af68ceff"
translator: agent
reviewed_by: ""
---

Số $e$ nằm giữa 2 và 3, nên nó là một cơ số như mọi cơ số khác, và Chương 3 cho $e^x$ một nghĩa với mọi số thực $x$. Kết quả là [[exp-function|hàm số mũ]] quan trọng nhất trong tất cả.

::: definition def:enum-natural-exp (Hàm mũ tự nhiên)
**Hàm mũ tự nhiên** là hàm số $x \mapsto e^x$, với tập xác định là tập mọi số thực. Nó cũng được viết là $\exp x$.
:::

Vì $2 < e < 3$, quy tắc “cơ số lớn hơn, lũy thừa lớn hơn” (@prop:rexp-base-order) cho $2^x < e^x < 3^x$ với $x > 0$, và thứ tự ngược lại với $x < 0$. Vậy đồ thị của $y = e^x$ chạy giữa đồ thị của $y = 2^x$ và $y = 3^x$, và cả ba đều đi qua $(0, 1)$ (@fig:enum-graphs).

::: figure fig:enum-graphs {fig=s18-enum-graphs width=1}
(a) Đồ thị của $y = 2^x$, $y = e^x$ và $y = 3^x$. Cả ba đều đi qua $(0, 1)$, và đồ thị của $e^x$ chạy giữa hai đồ thị kia. (b) Gần $(0, 1)$, mỗi đồ thị gần với một đường thẳng đi qua điểm này. Hệ số góc của các đường thẳng là khoảng 0.69 với $2^x$, đúng bằng 1 với $e^x$, và khoảng 1.10 với $3^x$.
:::

## Hệ số góc tại (0, 1)

Hãy nhìn phần (b) của @fig:enum-graphs. Gần điểm $(0, 1)$, mỗi đồ thị trông gần như thẳng. Ở đó nó dốc đến đâu? Ta không thể lấy hai điểm của đồ thị tại cùng một chỗ, nên ta lấy một điểm thứ hai $(h, b^h)$ gần $(0, 1)$, và tính hệ số góc của dây cung nối chúng:
$$ \text{hệ số góc của dây cung} = \frac{b^h - 1}{h}. $$

| $h$ | 0.1 | 0.01 | 0.001 |
|---|---|---|---|
| $\frac{2^h - 1}{h}$ | 0.7177 | 0.6956 | 0.6934 |
| $\frac{e^h - 1}{h}$ | 1.0517 | 1.0050 | 1.0005 |
| $\frac{3^h - 1}{h}$ | 1.1612 | 1.1047 | 1.0992 |

Với cơ số 2, hệ số góc dừng lại gần $0.693$, và với cơ số 3 gần $1.099$. Với cơ số $e$, chúng dừng lại ở 1. Bây giờ ta chứng minh điều này cho cơ số $e$, không dùng máy tính.

::: proposition prop:enum-chord (Các dây cung của e mũ x tại (0, 1))
Cho $k \ge 2$ là một số tự nhiên, và đặt $h = \frac1k$. Khi đó
$$ 1 + h < e^h < \frac{1}{1 - h}, \qquad \text{nên} \qquad 1 < \frac{e^h - 1}{h} < \frac{1}{1 - h}. $$
:::

::: proof
Với bất đẳng thức bên trái, $a_k < e$ theo @def:enum-e. Nâng cả hai vế lên lũy thừa $\frac1k$ bằng @prop:rexp-base-order:
$$ e^{1/k} > a_k^{1/k} = \left(\left(1 + \tfrac1k\right)^k\right)^{1/k} = 1 + \tfrac1k = 1 + h. $$
Với bất đẳng thức bên phải, dùng dãy trên với $k - 1$, một số tự nhiên không nhỏ hơn 1: $e < b_{k-1} = \left(1 + \frac{1}{k-1}\right)^k$. Nâng cả hai vế lên lũy thừa $\frac1k$:
$$ e^{1/k} < 1 + \frac{1}{k-1} = \frac{k}{k-1} = \frac{1}{1 - \frac1k} = \frac{1}{1 - h}. $$
Với các hệ số góc, trừ đi 1 và chia cho $h > 0$. Ở vế trái, $\frac{(1 + h) - 1}{h} = 1$. Ở vế phải, $\frac{1}{1 - h} - 1 = \frac{h}{1 - h}$, và chia cho $h$ được $\frac{1}{1 - h}$.
:::

Với $h = \frac{1}{100}$, hệ số góc của dây cung nằm giữa 1 và $\frac{100}{99} \approx 1.0101$. Với $h = \frac{1}{1000}$, nó nằm giữa 1 và $\frac{1000}{999} \approx 1.001$. Khi điểm thứ hai đến gần hơn, các dây cung quay về phía đường thẳng đi qua $(0, 1)$ có hệ số góc 1, tức đường thẳng $y = 1 + x$ (@fig:enum-chords). Đường thẳng này tiếp xúc với đồ thị tại $(0, 1)$: nó là tiếp tuyến của đồ thị tại đó. N1 Giải tích gọi hệ số góc của nó là đạo hàm của $e^x$ tại 0.

::: figure fig:enum-chords {fig=s18-enum-chords width=0.8}
Các dây cung của $y = e^x$ từ $(0, 1)$ tới các điểm tại $h = 1$, $\frac12$ và $\frac14$, với hệ số góc $1.72$, $1.30$ và $1.14$. Khi $h$ nhỏ dần, các dây cung quay về phía đường nét đứt $y = 1 + x$, tiếp tuyến tại $(0, 1)$.
:::

Cùng các bước đó dùng được cho các dây cung bên trái $(0, 1)$ (@exr:enum-left-chords). Với các cơ số 2 và 3, hệ số góc tại $(0, 1)$ không bằng 1. Chương 7 chỉ ra rằng chúng là các số $\ln 2 \approx 0.693$ và $\ln 3 \approx 1.099$.

## Vì sao e là tự nhiên

Trong mọi cơ số, $e$ là cơ số duy nhất có đồ thị cắt trục $y$ với hệ số góc 1. Sự kiện này có một hệ quả mạnh: tại mọi điểm của đồ thị $y = e^x$, hệ số góc bằng độ cao. Lý do như sau. Theo quy tắc tích của các lũy thừa, $e^{x + h} = e^x \cdot e^h$, nên dây cung từ $(x, e^x)$ tới $(x + h, e^{x+h})$ có hệ số góc
$$ \frac{e^{x+h} - e^x}{h} = e^x \cdot \frac{e^h - 1}{h}. $$
Thừa số thứ hai là hệ số góc của một dây cung tại $(0, 1)$, và nó đến gần 1. Vậy hệ số góc tại $(x, e^x)$ là $e^x$. Một đại lượng tăng với tốc độ bằng độ lớn của chính nó là mô hình tăng trưởng đơn giản nhất, và N1 Giải tích xây dựng trên nó.

Tiếp tuyến tại $(0, 1)$ cũng nằm dưới toàn bộ đồ thị, như @fig:enum-above cho thấy.

::: figure fig:enum-above {fig=s18-enum-above width=0.75}
Đồ thị của $y = e^x$ và tiếp tuyến $y = 1 + x$ của nó tại $(0, 1)$. Đồ thị nằm phía trên đường thẳng ở mọi nơi và chỉ chạm nó tại $(0, 1)$.
:::

::: proposition prop:enum-above (Đồ thị nằm phía trên tiếp tuyến)
Cho $k \ge 1$ là một số tự nhiên, và đặt $h = \frac1k$. Khi đó $e^h > 1 + h$ và $e^{-h} > 1 - h$.
:::

::: proof
Với $k = 1$, $e > a_1 = 2$ và $e^{-1} > 0$. Với $k \ge 2$, bất đẳng thức thứ nhất là phần bên trái của @prop:enum-chord. Phần bên phải nói rằng $e^h < \frac{1}{1 - h}$. Cả hai vế đều dương, và lấy nghịch đảo của cả hai vế thì đổi chiều bất đẳng thức, nên $e^{-h} > 1 - h$.
:::

Vậy các điểm của đồ thị tại $x = \pm \frac1k$ nằm phía trên tiếp tuyến. N1 Giải tích chứng minh rằng $e^x \ge 1 + x$ với mọi số thực $x$, dấu bằng chỉ xảy ra tại $x = 0$.

::: check chk:enum-natural-exp
1. Không dùng máy tính, hãy sắp xếp $2^{0.5}$, $e^{0.5}$ và $3^{0.5}$ theo thứ tự. Làm tương tự với $2^{-1}$, $e^{-1}$ và $3^{-1}$.
2. Dùng @prop:enum-chord với $h = \frac15$ để cho một khoảng chứa $e^{0.2}$.
3. Tính hệ số góc của dây cung của $y = e^x$ từ $(0, 1)$ tới $(1, e)$. Nó lớn hơn hay nhỏ hơn 1?
4. Viết phương trình tiếp tuyến của $y = e^x$ tại $(0, 1)$, và kiểm tra rằng điểm $(1, e)$ nằm phía trên nó.
:::
