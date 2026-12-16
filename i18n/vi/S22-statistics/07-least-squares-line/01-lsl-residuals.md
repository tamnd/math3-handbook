---
title: "Phần dư"
source: content/S22-statistics/07-least-squares-line/01-lsl-residuals.md
source_hash: "d1b5c9e7"
translator: agent
reviewed_by: ""
---

Một đường thẳng $y = a + bx$ cho một giá trị ứng với mỗi $x$. Với một điểm $(x_i, y_i)$ của số liệu, đường thẳng cho giá trị dự đoán $\hat{y}_i = a + b x_i$, đọc là “y mũ”. Điểm nằm phía trên đường thẳng, trên nó hoặc phía dưới nó. Ta đo độ lệch theo chiều của $y$, vì đường thẳng được dùng để dự đoán $y$.

## Phần dư và bình phương của chúng

::: definition def:lsl-residual (Phần dư và tổng bình phương phần dư)
Cho $(x_1, y_1), \dots, (x_n, y_n)$ là các cặp giá trị và cho $y = a + bx$ là một đường thẳng. **Phần dư** của điểm $i$ là
$$ e_i = y_i - \hat{y}_i = y_i - (a + b x_i) . $$
**Tổng bình phương phần dư** của đường thẳng là $\sum_{i=1}^{n} e_i^2$.
:::

Trong S14, phần dư được gọi là sai số của điểm. Một điểm nằm phía trên đường thẳng có phần dư dương, và một điểm nằm phía dưới có phần dư âm. Trong @fig:lsl-opening, các phần dư là những đoạn thẳng đứng.

Vì sao lại là bình phương? Trong S14, ta đã chứng minh rằng tổng các phần dư bằng 0 khi và chỉ khi đường thẳng đi qua điểm trung bình (@prop:trd-means). Vậy mọi đường thẳng đi qua $(\bar{x}, \bar{y})$ đều có tổng bằng 0, cả những đường thoải lẫn những đường dốc. Tổng các phần dư không thể chọn giữa chúng. Bình phương không bao giờ âm, nên một phần dư dương và một phần dư âm không thể triệt tiêu nhau. Bình phương cũng phạt các độ lệch lớn nặng hơn các độ lệch nhỏ, và chúng dẫn đến những phép biến đổi đại số mà ta làm được bằng cách hoàn thành bình phương.

::: example ex:lsl-residuals (Phần dư của hai đường thẳng)
Lấy năm học sinh của @ex:crr-study, với số giờ $x = 1, 2, 3, 4, 5$ và điểm số $y = 50, 55, 65, 60, 70$.

Với đường thẳng $y = 50 + 4x$, các giá trị dự đoán là 54, 58, 62, 66, 70. Các phần dư là $-4, -3, 3, -6, 0$, và tổng bình phương phần dư là $16 + 9 + 9 + 36 + 0 = 70$.

Với đường thẳng $y = 46.5 + 4.5x$, các giá trị dự đoán là 51, 55.5, 60, 64.5, 69. Các phần dư là $-1, -0.5, 5, -4.5, 1$, và tổng bình phương phần dư là $1 + 0.25 + 25 + 20.25 + 1 = 47.5$. Đường thẳng thứ hai khớp tốt hơn. Mục 2 chỉ ra rằng không đường thẳng nào làm tốt hơn 47.5.
:::

## Hằng số tốt nhất

Ta bắt đầu với những đường thẳng đơn giản nhất, các đường nằm ngang $y = c$. Chúng dự đoán cùng một giá trị $c$ cho mọi điểm, dù $x$ của điểm đó là bao nhiêu. Giá trị $c$ nào là tốt nhất?

::: proposition prop:lsl-constant (Trung bình là hằng số tốt nhất)
Cho $y_1, \dots, y_n$ là một dãy có trung bình $\bar{y}$ và độ lệch chuẩn $\sigma_y$. Với mọi số $c$,
$$ \sum_{i=1}^{n} (y_i - c)^2 = n\sigma_y^2 + n(\bar{y} - c)^2 . $$
Vậy tổng bình phương nhỏ nhất khi và chỉ khi $c = \bar{y}$, và giá trị nhỏ nhất của nó là $n\sigma_y^2$.
:::

::: proof
Viết $y_i - c = (y_i - \bar{y}) + (\bar{y} - c)$ và bình phương lên:
$$ (y_i - c)^2 = (y_i - \bar{y})^2 + 2(\bar{y} - c)(y_i - \bar{y}) + (\bar{y} - c)^2 . $$
Cộng theo $i$ nhờ @prop:sig-add, @prop:sig-factor và @prop:sig-constant. Tổng các số hạng thứ nhất là $n\sigma_y^2$, theo định nghĩa của $\sigma_y$. Tổng các số hạng ở giữa là $2(\bar{y} - c) \sum (y_i - \bar{y}) = 0$, vì tổng các độ lệch so với trung bình bằng 0 (@prop:zsc-mean-sd). Số hạng cuối giống nhau với mọi $i$, nên tổng của chúng là $n(\bar{y} - c)^2$.

Số hạng thứ nhất $n\sigma_y^2$ không phụ thuộc vào $c$. Số hạng thứ hai lớn hơn hoặc bằng 0, và bằng 0 khi và chỉ khi $c = \bar{y}$. Đây là @prop:cs-least với biến $c$, đỉnh $h = \bar{y}$ và $k = n\sigma_y^2$.
:::

::: example ex:lsl-constant (Lại các điểm số)
Năm điểm số có trung bình 60 và các độ lệch $-10, -5, 5, 0, 10$. Tổng các bình phương của chúng là 250, nên $5\sigma_y^2 = 250$. Theo @prop:lsl-constant, đường thẳng $y = c$ có tổng bình phương phần dư là $250 + 5(c - 60)^2$. Với $c = 55$, tổng đó là $250 + 125 = 375$. @fig:lsl-constant cho thấy parabol này.
:::

::: figure fig:lsl-constant {fig=s22-lsl-constant width=1}
(a) Năm điểm số với đường nằm ngang $y = 60$ và các phần dư của chúng. (b) Tổng bình phương phần dư của đường thẳng $y = c$ là $250 + 5(c - 60)^2$, nhỏ nhất tại trung bình $c = 60$.
:::

Mệnh đề cho một lý do mới để dùng trung bình: đó là giá trị duy nhất dự đoán một dãy tốt nhất theo nghĩa bình phương. Nó cũng cho một cách đọc mới của phương sai. Phương sai $\sigma_y^2$ là trung bình bình phương phần dư của hằng số tốt nhất. Đường thẳng $y = \bar{y}$ bỏ qua $x$, nên ta dùng nó làm mốc so sánh. Một đường thẳng có dùng $x$ nên làm tốt hơn $n\sigma_y^2$.

::: pitfall pit:lsl-horizontal (Phần dư đo theo chiều dọc)
Một phần dư là khoảng cách theo chiều dọc từ điểm đến đường thẳng, không phải khoảng cách ngắn nhất. Khoảng cách ngắn nhất vuông góc với đường thẳng. Với các khoảng cách theo chiều dọc, đường thẳng là tốt nhất để dự đoán $y$ từ $x$. Mục 5 chỉ ra rằng dự đoán $x$ từ $y$ cần một đường thẳng khác.
:::

::: remark rem:lsl-median
Nếu ta cộng các độ lớn $|y_i - c|$ thay cho các bình phương, hằng số tốt nhất là một trung vị của dãy, không phải trung bình. @exr:lsl-median kiểm tra điều này cho một dãy ngắn. Bình phương dễ xử lý bằng đại số hơn, và chúng dẫn đến trung bình.
:::

::: check chk:lsl-residuals
Với bốn điểm $(0, 1)$, $(1, 3)$, $(2, 2)$, $(3, 6)$ và đường thẳng $y = 1 + x$, hãy tìm các phần dư và tổng bình phương phần dư. Sau đó tìm đường nằm ngang tốt nhất và tổng bình phương phần dư của nó.
:::
