---
title: "Biến dự báo phân loại và tương tác"
source: content/C5-data-analysis/02-linear-models/04-linm-categorical.md
source_hash: "d1984f15"
translator: agent
reviewed_by: ""
---

Xuất xứ của một chiếc xe là một mã: 1 cho 245 xe, 2 cho 68 xe và 3 cho 79 xe. Tệp dữ liệu không đặt tên cho các mã, nhưng tên của các xe thì có: mã 1 chứa các xe Chevrolet và Ford, mã 2 các xe Volkswagen và Peugeot, mã 3 các xe Toyota và Datsun. Vậy các mã là Mỹ, châu Âu và Nhật Bản. Trung bình các xe Nhật đi được 30.45 dặm trên một galông, các xe châu Âu 27.60 và các xe Mỹ 20.03. Nhưng các xe Mỹ cũng nặng hơn, với khối lượng trung bình 3372 pound so với 2433 và 2221. Bao nhiêu phần của khoảng chênh lệch là do khối lượng?

## Các biến chỉ thị

Một mã không phải là một con số để đặt vào một cột. P2 đưa một biến dự báo phân loại vào mô hình bằng các [[indicator-regressor|biến hồi quy chỉ thị]] (@ex:ols-indicator). Chương 1 đã cho thấy rằng khi có hệ số chặn, một bộ đầy đủ $G$ biến chỉ thị là thừa một biến (@prop:dmx-one-hot-rank, @pit:ols-dummy-trap). Vậy cho $d_{\mathrm E}$ và $d_{\mathrm J}$ là các biến chỉ thị của châu Âu và Nhật Bản, và lấy Mỹ làm mức tham chiếu. Với khối lượng $x$ tính bằng 1000 pound, mô hình cộng tính khớp được
$$ \hat y = 43.732 + 0.971\, d_{\mathrm E} + 2.327\, d_{\mathrm J} - 7.027\, x , \qquad \mathrm{RSS} = 7097.1 . $$ {#eq:linm-additive}
Ở cùng khối lượng, một xe châu Âu đi được nhiều hơn một xe Mỹ 0.97 dặm trên một galông và một xe Nhật nhiều hơn 2.33. Phần lớn khoảng chênh lệch 10.4 dặm trên một galông giữa Nhật Bản và Mỹ là do khối lượng.

## Tích của các cột

Mô hình @eq:linm-additive khớp các đường thẳng song song. Để các hệ số góc có thể khác nhau, ta thêm các cột $x d_{\mathrm E}$ và $x d_{\mathrm J}$. Một **số hạng tương tác** là một cột bằng tích của hai cột của ma trận thiết kế. Nó cho phép tác động của một biến dự báo phụ thuộc vào biến kia. P2 đã dùng một số hạng như vậy cho hai đường thẳng (@ex:ols-interaction), và [[interaction-effect|hiệu ứng tương tác]] của hai nhân tố là cùng một ý tưởng (@def:anova-interaction). Mô hình đầy đủ có sáu cột, $\mathbf{1}, d_{\mathrm E}, d_{\mathrm J}, x, x d_{\mathrm E}, x d_{\mathrm J}$, và khớp các đường thẳng của @fig:linm-interaction:
$$ \hat y = 43.148 + 1.125\, d_{\mathrm E} + 11.112\, d_{\mathrm J} - 6.854\, x + 0.004\, x d_{\mathrm E} - 3.865\, x d_{\mathrm J} , \qquad \mathrm{RSS} = 6982.8 . $$ {#eq:linm-full}

| khu vực | số xe | đường thẳng | khối lượng trong dữ liệu |
| --- | --- | --- | --- |
| Mỹ | 245 | $43.148 - 6.854\, x$ | 1800 đến 5140 pound |
| Châu Âu | 68 | $44.273 - 6.850\, x$ | 1825 đến 3820 pound |
| Nhật Bản | 79 | $54.260 - 10.719\, x$ | 1613 đến 2930 pound |

::: figure fig:linm-interaction {fig=c5-linm-interaction width=0.85}
Mức tiết kiệm nhiên liệu theo khối lượng, với các xe của mỗi khu vực có màu riêng (các xe châu Âu là điểm rỗng) và đường thẳng của mỗi khu vực trên khoảng khối lượng của nó. Đường thẳng của Mỹ và của châu Âu có hệ số góc gần bằng nhau, $-6.85$ dặm trên một galông trên 1000 pound, và đường của châu Âu nằm cao hơn khoảng 1.1. Đường của Nhật Bản dốc hơn, với hệ số góc $-10.7$, và nằm cao nhất ở đầu nhẹ.
:::

Hệ số góc dốc hơn của Nhật Bản có thật không? Mô hình cộng tính là mô hình đầy đủ với hai hệ số của các tích bằng 0, một giả thuyết tuyến tính của P2 (@def:nlm-linear-hypothesis). Kiểm định F (@thm:nlm-f-test) cho
$$ F = \frac{(7097.1 - 6982.8)/2}{6982.8/386} = 3.16 $$
với $(2, 386)$ bậc tự do, và giá trị p là 0.044. Bằng chứng cho các hệ số góc khác nhau là vừa phải, và nó dựa vào các xe Nhật nhẹ.

## Thứ bậc của một mô hình

::: proposition prop:linm-interaction (Tương tác với một biến dự báo phân loại) {lean="none: Mathlib có phép chiếu trực giao, nhưng không có ma trận thiết kế dựng từ các biến chỉ thị và các tương tác, cũng không có phép khớp bình phương tối thiểu một đường thẳng cho mỗi mức"}
Cho một biến dự báo phân loại có $G$ mức với các biến chỉ thị $d_1, \ldots, d_G$, và cho biến dự báo $x$ nhận ít nhất hai giá trị trong mỗi mức.

1. Ma trận thiết kế $[\mathbf{1} \ d_2 \cdots d_G \ x \ x d_2 \cdots x d_G]$ có cùng không gian cột với $[d_1 \cdots d_G \ x d_1 \cdots x d_G]$. Mô hình khớp bình phương tối thiểu của nó là đường thẳng bình phương tối thiểu của mỗi mức, khớp chỉ với dữ liệu của mức đó.
2. Ma trận thiết kế $[\mathbf{1} \ x \ x d_2 \cdots x d_G]$, không có các biến chỉ thị, khớp $G$ đường thẳng nhận cùng một giá trị tại $x = 0$. Nếu ta dịch $x$ thành $x - c$, các đường thẳng của mô hình khớp thay vào đó nhận cùng một giá trị tại $x = c$.
:::

::: proof
1. Vì $\mathbf{1} = \sum_g d_g$ và $x = \sum_g x d_g$, và $d_1 = \mathbf{1} - \sum_{g \ge 2} d_g$ và $x d_1 = x - \sum_{g \ge 2} x d_g$, mỗi ma trận thiết kế có các cột nằm trong không gian cột của ma trận kia. Trong ma trận thiết kế thứ hai, $d_g$ và $x d_g$ bằng 0 ngoài các hàng của mức $g$. Vậy tổng bình phương tách thành một đường thẳng bình phương tối thiểu cho mỗi mức, duy nhất vì $x$ nhận hai giá trị ở đó.
2. Một hàm trong không gian sinh là $\beta_0 + \beta_1 x + \sum_{g \ge 2} \gamma_g x d_g$, mà trong mức $g$ là $\beta_0 + (\beta_1 + \gamma_g) x$, với $\gamma_1 = 0$. Mọi đường thẳng này có giá trị $\beta_0$ tại $x = 0$, và với $x - c$ thay cho $x$ chúng gặp nhau tại $x = c$.
:::

Phần 2 là một lời cảnh báo. Không có các biến chỉ thị, các đường thẳng gặp nhau tại gốc của $x$, mà một khối lượng không có gốc tự nhiên nào. Với các xe, mô hình này cho $\mathrm{RSS} = 7157.6$, và với khối lượng đo từ 3000 pound nó cho 7019.6. Có các biến chỉ thị thì $x d_g - c\, d_g$ vẫn ở trong không gian cột, và mô hình khớp không thay đổi.

Vậy một mô hình có một tương tác giữ lại các hiệu ứng chính, tức là các cột mà nó dùng tích của chúng. Quy tắc này là thứ bậc của một mô hình. Các hệ số của các biến chỉ thị trong @eq:linm-full là các hiệu tại $x = 0$, một chiếc xe không có khối lượng. Quy tâm $x$ biến chúng thành các hiệu tại khối lượng trung bình. Với hai biến dự báo dạng số, cùng quy tắc ấy vẫn đúng, và quy tâm cả hai trước khi lấy tích giữ cho số điều kiện nhỏ.

::: check chk:linm-categorical
1. Mô hình đầy đủ của mức tiết kiệm nhiên liệu theo khối lượng và ba khu vực có bao nhiêu cột, và tại sao không phải bảy?
2. Trong mô hình cộng tính @eq:linm-additive, hệ số 2.327 so sánh những gì?
3. Tại sao phép dịch $x$ thay đổi mô hình khớp trong phần 2 của @prop:linm-interaction nhưng không thay đổi trong phần 1?
:::
