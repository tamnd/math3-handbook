---
title: Ứng dụng của bảng xét dấu
source: content/S17-functions-and-graphs/12-sign-charts/05-sgn-uses.md
source_hash: "bfbd6caf"
translator: agent
reviewed_by: ""
---

Nhiều câu hỏi thoạt nhìn không giống bất phương trình. Một công thức chứa căn bậc hai có giá trị ở đâu? Một đồ thị nằm trên một đồ thị khác ở đâu? Một cái hộp có thể lớn đến mức nào? Trong mục này mỗi câu hỏi như vậy trở thành một bất phương trình, và một bảng xét dấu trả lời nó.

## Tập xác định tự nhiên

Tập xác định tự nhiên của một công thức là tập tất cả các $x$ mà tại đó công thức có giá trị (@def:dom-natural). Mẫu số phải khác 0, và số dưới dấu căn bậc hai không được âm. Với căn bậc hai của một đa thức hoặc của một thương, điều này cho một bất phương trình như ở Mục 2 hoặc Mục 3.

::: example ex:sgn-domain (Ba tập xác định tự nhiên)
Tìm tập xác định tự nhiên của
$$ f(x) = \sqrt{x^3 - x^2 - 6x}, \qquad g(x) = \sqrt{\frac{x - 1}{x + 3}}, \qquad h(x) = \frac{1}{\sqrt{4 - x^2}}. $$

Với $f$ ta cần $x^3 - x^2 - 6x \ge 0$. Vì $x^3 - x^2 - 6x = x(x - 3)(x + 2)$, với các nghiệm $-2$, 0, 3 và hằng số 1, các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Vậy tập xác định tự nhiên là $[-2, 0] \cup [3, \infty)$.

Với $g$ ta cần $\frac{x - 1}{x + 3} \ge 0$ và $x \ne -3$. Theo @prop:sgn-rational, thương dương trên $(-\infty, -3)$ và trên $(1, \infty)$, và bằng 0 tại 1. Vậy tập xác định tự nhiên là $(-\infty, -3) \cup [1, \infty)$.

Với $h$ ta cần $4 - x^2 \ge 0$ cho căn, và $\sqrt{4 - x^2} \ne 0$ cho mẫu số. Gộp lại, đó là $4 - x^2 > 0$, hay $(x - 2)(x + 2) < 0$. Vậy tập xác định tự nhiên là $(-2, 2)$.
:::

## Đồ thị này nằm trên đồ thị kia

Điểm $(x, f(x))$ nằm trên điểm $(x, g(x))$ khi và chỉ khi $f(x) > g(x)$, tức là khi $f(x) - g(x) > 0$. Vì vậy tập hợp những nơi đồ thị của $f$ nằm trên đồ thị của $g$ là tập nghiệm của $f(x) - g(x) > 0$. Hai đồ thị gặp nhau tại nơi $f(x) - g(x) = 0$. Ta đã gặp ý này ở @fig:sgn-compare và @fig:sgn-sqrt.

::: example ex:sgn-above (Một đường bậc ba và một đường thẳng)
Đồ thị của $y = x^3$ nằm trên đường thẳng $y = 4x$ ở đâu?

Ta giải $x^3 - 4x > 0$. Vì $x^3 - 4x = x(x - 2)(x + 2)$, với các nghiệm $-2$, 0 và 2, các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Vậy đồ thị bậc ba nằm trên đường thẳng trên $(-2, 0) \cup (2, \infty)$, và nằm dưới nó trên $(-\infty, -2) \cup (0, 2)$. Hai đồ thị gặp nhau tại $x = -2$, 0 và 2.
:::

## Hàng rào và cái hộp

::: example ex:sgn-fence (Một hàng rào)
Một bác nông dân có 40 m hàng rào để quây một chuồng hình chữ nhật. Với những độ dài cạnh nào thì diện tích ít nhất là 96 m²?

Gọi một cạnh là $x$ mét. Tổng hai cạnh kề nhau bằng nửa hàng rào, tức là 20 m, nên cạnh kia là $20 - x$ mét, và $0 < x < 20$. Ta cần $x(20 - x) \ge 96$, tức là $x^2 - 20x + 96 \le 0$. Vì $x^2 - 20x + 96 = (x - 8)(x - 12)$, tập nghiệm là $[8, 12]$. Toàn bộ tập này nằm trong $(0, 20)$. Vậy cạnh phải dài từ 8 m đến 12 m.
:::

::: example ex:sgn-box (Cái hộp lớn nhất)
Từ một tấm bìa 16 cm nhân 10 cm, ta cắt ở mỗi góc một hình vuông cạnh $x$ cm. Sau đó ta gấp các mép lên để được một cái hộp không nắp. Thể tích của nó là
$$ V(x) = x(16 - 2x)(10 - 2x) \text{ cm}^3, \qquad 0 < x < 5. $$
(a) Chứng minh rằng $V(x) \le 144$, và dấu bằng chỉ xảy ra tại $x = 2$. (b) Với những $x$ nào thì $V(x) \ge 112$?

(a) Ta khai triển: $V(x) = 4x^3 - 52x^2 + 160x$. Khi đó
$$ V(x) - 144 = 4(x^3 - 13x^2 + 40x - 36). $$
Giá trị của đa thức bậc ba tại 2 là $8 - 52 + 80 - 36 = 0$. Chia cho $x - 2$ bằng sơ đồ Horner được thương $x^2 - 11x + 18 = (x - 2)(x - 9)$. Vậy
$$ V(x) - 144 = 4(x - 2)^2(x - 9). $$
Với $0 < x < 5$, nhân tử $x - 9$ âm, và $(x - 2)^2 \ge 0$. Vậy $V(x) - 144 \le 0$, và dấu bằng chỉ xảy ra khi $x = 2$. Thể tích lớn nhất là 144 cm³, khi $x = 2$ cm.

(b) Tương tự, $V(x) - 112 = 4(x^3 - 13x^2 + 40x - 28)$, và đa thức bậc ba có nghiệm 1. Sơ đồ Horner cho thương $x^2 - 12x + 28$, có các nghiệm $6 \pm 2\sqrt{2}$ theo công thức nghiệm. Vậy
$$ V(x) - 112 = 4(x - 1)\left(x - 6 + 2\sqrt{2}\right)\left(x - 6 - 2\sqrt{2}\right). $$
Các nghiệm là $1 < 6 - 2\sqrt{2} < 6 + 2\sqrt{2}$, xấp xỉ 1, 3.17 và 8.83, và các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Trong $(0, 5)$ tập nghiệm là $[1, 6 - 2\sqrt{2}]$. Vậy thể tích ít nhất là 112 cm³ khi $x$ từ 1 cm đến khoảng 3.17 cm. @fig:sgn-box cho thấy cả hai phần.
:::

::: figure fig:sgn-box {fig=s17-sgn-box width=0.8}
Thể tích $V(x) = x(16 - 2x)(10 - 2x)$ của cái hộp với $0 < x < 5$. Đồ thị tiếp xúc với đường thẳng $V = 144$ tại $x = 2$ và nằm dưới nó ở mọi nơi khác. Đồ thị nằm trên đường thẳng $V = 112$ với $x$ từ 1 đến $6 - 2\sqrt{2} \approx 3.17$.
:::

::: pitfall pit:sgn-model-domain (Những nghiệm không hợp với bài toán)
Trong @ex:sgn-box (b), bất phương trình $V(x) \ge 112$ trên cả trục số còn có các nghiệm $x \ge 6 + 2\sqrt{2} \approx 8.83$. Chẳng hạn, $V(10) = 10 \cdot (-4) \cdot (-10) = 400$. Nhưng với $x = 10$ các cạnh $16 - 2x$ và $10 - 2x$ là số âm, và không có cái hộp nào cả. Trong một bài toán có lời văn, trước hết hãy viết các điều kiện của $x$, ở đây là $0 < x < 5$. Sau đó chỉ giữ lại những nghiệm thỏa mãn các điều kiện đó.
:::

## Hai loại trung bình

Trong @ex:sgn-fence, chuồng hình vuông cạnh 10 m có diện tích lớn nhất, 100 m². Đây là một trường hợp của một bất đẳng thức giữa hai loại trung bình.

::: definition def:sgn-means (Trung bình nhân)
Cho $a \ge 0$ và $b \ge 0$. **Trung bình nhân** của $a$ và $b$ là $\sqrt{ab}$. Số trung bình $\frac{a + b}{2}$ còn được gọi là trung bình cộng của $a$ và $b$.
:::

Chẳng hạn, trung bình nhân của 4 và 9 là $\sqrt{36} = 6$, còn trung bình cộng của chúng là 6.5. S15 đã chứng minh rằng trung bình cộng không bao giờ nhỏ hơn trung bình nhân (@prop:mm-mean): $\frac{a + b}{2} \ge \sqrt{ab}$, và dấu bằng xảy ra khi và chỉ khi $a = b$. Chứng minh rất ngắn: $\frac{a + b}{2} - \sqrt{ab} = \frac{1}{2}\left(\sqrt{a} - \sqrt{b}\right)^2 \ge 0$. Một bảng xét dấu cho một bất đẳng thức có liên quan.

::: proposition prop:sgn-reciprocal (Một số và nghịch đảo của nó)
Với mọi $x > 0$, $x + \frac{1}{x} \ge 2$, và dấu bằng chỉ xảy ra khi $x = 1$. Với mọi $x < 0$, $x + \frac{1}{x} \le -2$, và dấu bằng chỉ xảy ra khi $x = -1$.
:::

::: proof
Với $x \ne 0$,
$$ x + \frac{1}{x} - 2 = \frac{x^2 - 2x + 1}{x} = \frac{(x - 1)^2}{x}. $$
Tử số dương khi $x \ne 1$ và bằng 0 khi $x = 1$. Theo @prop:sgn-quotient, thương cùng dấu với $x$ khi $x \ne 1$. Vậy với $x > 0$ thương không âm, và chỉ bằng 0 khi $x = 1$. Với $x < 0$, áp dụng điều này cho $-x > 0$: $(-x) + \frac{1}{-x} \ge 2$, và dấu bằng chỉ xảy ra khi $-x = 1$. Nhân với $-1$ (@prop:ine-moves).
:::

Trường hợp $x > 0$ cũng chính là bất đẳng thức giữa hai trung bình với $a = x$ và $b = \frac{1}{x}$, vì khi đó $\sqrt{ab} = 1$.

::: example ex:sgn-means-non (Không phải ví dụ: các số âm)
Bất đẳng thức giữa hai trung bình đòi hỏi $a \ge 0$ và $b \ge 0$. Với $a = b = -4$, số $\sqrt{ab} = \sqrt{16} = 4$ có giá trị, nhưng trung bình cộng là $-4 < 4$. Tương tự, $x + \frac{1}{x} \ge 2$ sai với $x = -1$, khi đó vế trái bằng $-2$. Đó là phần thứ hai của @prop:sgn-reciprocal.
:::

::: check chk:sgn-uses
1. Tìm tập xác định tự nhiên của $\sqrt{x^2 - 5x + 4}$.
2. Đồ thị của $y = x^2$ nằm trên đường thẳng $y = x + 2$ ở đâu?
3. Một chuồng dựa vào một bức tường dài có hàng rào ở ba phía, tổng cộng 30 m hàng rào. Hai cạnh vuông góc với tường dài $x$ mét. Với những $x$ nào thì diện tích ít nhất là 100 m²?
:::
