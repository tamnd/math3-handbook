---
title: "Đường thẳng khớp tốt đến mức nào?"
source: content/S22-statistics/07-least-squares-line/04-lsl-fit.md
source_hash: "9651bc1a"
translator: agent
reviewed_by: ""
---

Mọi dãy các cặp có $\sigma_x > 0$ đều có một đường thẳng bình phương tối thiểu, kể cả một đám mây tròn hay các điểm của một parabol. Vậy ta cần những cách để nói đường thẳng khớp tốt đến mức nào. Mục này đo độ lớn của các phần dư và xem xét hình mẫu của chúng.

## Phần dư của đường thẳng tốt nhất

::: theorem thm:lsl-residuals (Phần dư của đường thẳng bình phương tối thiểu)
Cho $e_1, \dots, e_n$ là các phần dư của đường thẳng bình phương tối thiểu của các cặp có $\sigma_x > 0$ và $\sigma_y > 0$. Khi đó:

1. tổng các phần dư bằng 0, nên trung bình của chúng bằng 0;
2. $\sum_{i=1}^{n} (x_i - \bar{x}) e_i = 0$;
3. trung bình của các $e_i^2$ là $\sigma_y^2 (1 - r^2)$, nên độ lệch chuẩn của các phần dư là $\sigma_e = \sigma_y \sqrt{1 - r^2}$.
:::

::: proof
Theo @sec:lsl-line, $e_i = (y_i - \bar{y}) - b(x_i - \bar{x})$ với $b = r\frac{\sigma_y}{\sigma_x}$.

1. Tổng các độ lệch của $y$ và tổng các độ lệch của $x$ đều bằng 0, nên $\sum e_i = 0 - b \cdot 0 = 0$.

2. Theo @prop:sig-add, @prop:sig-factor và @prop:crr-formula,
$$ \sum (x_i - \bar{x}) e_i = \sum (x_i - \bar{x})(y_i - \bar{y}) - b \sum (x_i - \bar{x})^2 = n r \sigma_x \sigma_y - r\frac{\sigma_y}{\sigma_x} \cdot n\sigma_x^2 = 0 . $$

3. Theo @thm:lsl-line, $\sum e_i^2 = n\sigma_y^2(1 - r^2)$. Chia cho $n$. Trung bình của các phần dư bằng 0 theo phần 1, nên trung bình các bình phương của chúng là phương sai của chúng.
:::

Phần 2 nói rằng các phần dư không có liên hệ tuyến tính với $x$: nếu $\sigma_e > 0$, tương quan của chúng với $x$ bằng 0, theo @prop:crr-formula. Đường thẳng đã lấy đi toàn bộ xu hướng tuyến tính. Phần còn lại không có xu hướng.

Phần 3 cho độ lớn của một độ lệch điển hình. Với đồ uống, $\sigma_e = 27.97 \sqrt{1 - 0.9662^2} = 7.2$ đồ uống. Với năm học sinh, $\sigma_e = 5\sqrt{2} \cdot \sqrt{0.19} = 3.08$ điểm.

## Phần phương sai được giải thích

::: definition def:lsl-r2 (Hệ số xác định)
**Hệ số xác định** của đường thẳng bình phương tối thiểu là
$$ 1 - \frac{\text{tổng bình phương phần dư của đường thẳng}}{\text{tổng bình phương phần dư của đường thẳng } y = \bar{y}} . $$
:::

Đường thẳng $y = \bar{y}$ là đường thẳng tốt nhất không dùng $x$, với tổng bình phương phần dư $n\sigma_y^2$ (@prop:lsl-constant). Đường thẳng bình phương tối thiểu có $n\sigma_y^2(1 - r^2)$. Vậy hệ số xác định là
$$ 1 - \frac{n\sigma_y^2 (1 - r^2)}{n\sigma_y^2} = r^2 . $$
Nó là phần phương sai của $y$ mà đường thẳng giải thích được bằng $x$, và $1 - r^2$ là phần còn lại trong các phần dư.

::: proposition prop:lsl-split (Phương sai tách làm hai)
Các giá trị dự đoán $\hat{y}_i$ của đường thẳng bình phương tối thiểu có trung bình $\bar{y}$ và phương sai $r^2 \sigma_y^2$. Vậy
$$ \sigma_y^2 = r^2 \sigma_y^2 + \sigma_y^2 (1 - r^2) , $$
tức là phương sai của các dự đoán cộng với phương sai của các phần dư.
:::

::: proof
Ở đây $\hat{y}_i = \bar{y} + b(x_i - \bar{x})$. Tổng các độ lệch của $x$ bằng 0, nên trung bình của các $\hat{y}_i$ là $\bar{y}$. Các độ lệch của chúng là $b(x_i - \bar{x})$, nên theo @prop:sig-factor, phương sai của chúng là $b^2 \sigma_x^2 = r^2 \frac{\sigma_y^2}{\sigma_x^2} \sigma_x^2 = r^2 \sigma_y^2$. Theo @thm:lsl-residuals, các phần dư có phương sai $\sigma_y^2 (1 - r^2)$. Tổng của hai phương sai là $\sigma_y^2$.
:::

::: example ex:lsl-r2 (Phần được giải thích của đồ uống)
Với đồ uống, $r^2 = 0.9662^2 = 0.934$. Nhiệt độ giải thích khoảng 93% phương sai của doanh số. Tổng bình phương phần dư là 623.6, so với $12 \cdot 27.97^2 = 9390.7$ của đường thẳng $y = \bar{y}$. Với hai bài kiểm tra của @ex:lsl-tests, $r^2 = 0.37$: bài thứ nhất chỉ giải thích được khoảng một phần ba phương sai của bài thứ hai.
:::

::: pitfall pit:lsl-r2 (r bình phương nhỏ hơn r)
Một tương quan 0.5 nghe như một nửa, nhưng nó chỉ giải thích $0.5^2 = 25\%$ phương sai. Độ lệch chuẩn của các phần dư bằng $\sqrt{1 - 0.25} = 0.87$ lần $\sigma_y$. Vậy một tương quan 0.5 chỉ làm sai số điển hình của một dự đoán giảm đi 13%.
:::

## Biểu đồ phần dư

Các số $r^2$ và $\sigma_e$ cho biết các phần dư lớn đến mức nào. Chúng không cho biết đường thẳng có phải là dạng đúng hay không. Để biết điều đó, ta vẽ biểu đồ các phần dư.

::: definition def:lsl-residual-plot (Biểu đồ phần dư)
**Biểu đồ phần dư** của một đường thẳng là biểu đồ phân tán của các điểm $(x_i, e_i)$: mỗi giá trị $x$ đi cùng phần dư của điểm ứng với nó.
:::

Theo @thm:lsl-residuals, các phần dư của đường thẳng bình phương tối thiểu có trung bình 0 và không có liên hệ tuyến tính với $x$. Khi đường thẳng là dạng đúng, biểu đồ phần dư là một dải quanh 0 không có hình mẫu nào. Một đường cong, một hình rẻ quạt loe rộng ra, hoặc một điểm đơn lẻ nằm xa trong biểu đồ phần dư là một lời cảnh báo. @fig:lsl-residuals cho thấy một biểu đồ tốt và một biểu đồ xấu.

::: figure fig:lsl-residuals {fig=s22-lsl-residuals width=1}
Biểu đồ phần dư của bộ I và bộ II của Anscombe [@anscombe1973] với đường thẳng chung của chúng $y = 3 + 0.5x$. Bộ I không có hình mẫu nào. Các phần dư của bộ II đi theo một hình vòm, nên một đường cong khớp với bộ II tốt hơn một đường thẳng.
:::

::: example ex:lsl-anscombe (Hai bộ có cùng đường thẳng)
Bộ I và bộ II của @fig:crr-anscombe có cùng đường thẳng bình phương tối thiểu $y = 3 + 0.5x$ và cùng $r^2 = 0.816^2 = 0.67$. @fig:lsl-residuals cho thấy biểu đồ phần dư của chúng. Với bộ I, các phần dư phân tán phía trên và phía dưới 0 ở mọi $x$. Với bộ II, chúng âm ở cả hai đầu và dương ở giữa. Đường thẳng lệch theo một quy luật đều đặn, nên đường thẳng là dạng sai cho bộ II.
:::

::: check chk:lsl-fit
Đường thẳng bình phương tối thiểu của một số cặp có $r = -0.8$ và $\sigma_y = 15$. (a) Đường thẳng giải thích được bao nhiêu phần phương sai của $y$? (b) Hãy tìm độ lệch chuẩn của các phần dư. (c) Biểu đồ phần dư có hình rẻ quạt: phần dư nhỏ với $x$ nhỏ, phần dư lớn với $x$ lớn. Điều này nói lên gì?
:::
