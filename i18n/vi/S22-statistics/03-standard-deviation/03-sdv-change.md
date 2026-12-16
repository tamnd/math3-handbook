---
title: "Đổi đơn vị"
source: content/S22-statistics/03-standard-deviation/03-sdv-change.md
source_hash: "14b7206f"
translator: agent
reviewed_by: ""
---

Dữ liệu thường đổi đơn vị. Điểm số được cộng thưởng, phút được đổi thành giờ, và điểm một bài kiểm tra được quy đổi theo thang khác. Chương 2 đã cho thấy điều gì xảy ra với trung bình (@prop:dst-linear). Độ lệch chuẩn tuân theo một quy tắc đơn giản hơn.

## Cộng và nhân

::: proposition prop:sdv-linear (Độ lệch chuẩn của a + bx)
Cho dãy $x_1, \ldots, x_n$ có độ lệch chuẩn $\sigma_x$, và cho $y_i = a + b x_i$ với các số $a$ và $b$. Khi đó dãy $y_1, \ldots, y_n$ có độ lệch chuẩn $\sigma_y = |b| \, \sigma_x$.
:::

::: proof
Theo @prop:dst-linear, $\bar{y} = a + b\bar{x}$. Vậy mỗi độ lệch là $y_i - \bar{y} = (a + b x_i) - (a + b \bar{x}) = b(x_i - \bar{x})$. Khi đó
$$ \sigma_y^2 = \frac{1}{n} \sum_{i=1}^{n} b^2 (x_i - \bar{x})^2 = b^2 \sigma_x^2 , $$
theo @prop:sig-factor. Lấy căn bậc hai: $\sigma_y = \sqrt{b^2} \, \sigma_x = |b| \, \sigma_x$.
:::

Hai trường hợp đặc biệt được dùng nhiều nhất. Cộng cùng một số $a$ vào mỗi giá trị làm dịch chuyển dãy nhưng không đổi độ phân tán của nó, nên độ lệch chuẩn giữ nguyên. Nhân mỗi giá trị với $b$ làm độ lệch chuẩn nhân lên $|b|$ lần. @fig:sdv-units cho thấy cả hai.

::: figure fig:sdv-units {fig=s22-sdv-units width=1}
Dãy $x$ = 1, 2, 4, 7, 11, dãy $x + 5$ và dãy $2x$. Mỗi thanh chạy từ một độ lệch chuẩn dưới trung bình đến một độ lệch chuẩn trên trung bình. Cộng thêm 5 làm dịch chuyển thanh, và nhân đôi làm độ dài của thanh tăng gấp đôi.
:::

::: example ex:sdv-hours (Từ phút sang giờ)
Các thời gian chờ có độ lệch chuẩn 13.87 phút. Tính bằng giờ, mỗi thời gian chờ bằng $\frac{1}{60}$ giá trị của nó tính bằng phút, nên độ lệch chuẩn là $\frac{13.87}{60} \approx 0.231$ giờ. Nếu mỗi thời gian chờ được rút ngắn 10 phút, độ lệch chuẩn vẫn là 13.87 phút.
:::

::: pitfall pit:sdv-negative (Độ lệch chuẩn không bao giờ âm)
Với $y = 100 - x$, quy tắc cho $\sigma_y = |-1| \, \sigma_x = \sigma_x$, chứ không phải $-\sigma_x$. Dãy bị lật ngược, nhưng độ phân tán của nó giữ nguyên.
:::

## Trung bình làm cho trung bình bình phương nhỏ nhất

Ở Chương 2, trung vị làm cho tổng các khoảng cách nhỏ nhất (@prop:dst-median-min). Trung bình có cùng vai trò đó đối với các bình phương. Đẳng thức tiếp theo cho biết chính xác trung bình bình phương tăng bao nhiêu khi ta đo từ một số $c$ khác trung bình.

::: proposition prop:sdv-min (Trung bình bình phương độ lệch so với c)
Với mọi dãy và mọi số $c$,
$$ \frac{1}{n} \sum_{i=1}^{n} (x_i - c)^2 = \sigma^2 + (\bar{x} - c)^2 . $$
Vậy vế trái nhỏ nhất đúng khi $c = \bar{x}$, và giá trị nhỏ nhất của nó là $\sigma^2$.
:::

::: proof
Viết $x_i - c = (x_i - \bar{x}) + (\bar{x} - c)$ rồi bình phương:
$$ (x_i - c)^2 = (x_i - \bar{x})^2 + 2(\bar{x} - c)(x_i - \bar{x}) + (\bar{x} - c)^2 . $$
Lấy trung bình theo $i$. Các số hạng đầu cho $\sigma^2$. Các số hạng giữa cho $2(\bar{x} - c) \cdot \frac{1}{n} \sum (x_i - \bar{x}) = 0$, theo @prop:dst-deviations. Số hạng cuối như nhau với mọi $i$, nên trung bình của nó là $(\bar{x} - c)^2$. Bình phương $(\bar{x} - c)^2$ bằng 0 đúng khi $c = \bar{x}$, và dương trong các trường hợp còn lại.
:::

@fig:sdv-parabola cho thấy parabol ứng với dãy 1, 2, 4, 7, 11. Hãy so sánh nó với @fig:dst-absdev của Chương 2. Tổng các khoảng cách có các góc gãy và nhỏ nhất tại trung vị. Trung bình bình phương thì trơn và nhỏ nhất tại trung bình. Hai giá trị trung tâm này trả lời hai câu hỏi khác nhau.

::: figure fig:sdv-parabola {fig=s22-sdv-parabola width=0.85}
Trung bình bình phương độ lệch $Q(c)$ so với $c$ của dãy 1, 2, 4, 7, 11. Đó là parabol $13.2 + (5 - c)^2$, nhỏ nhất tại trung bình 5.
:::

::: check chk:sdv-change
1. Các điểm số có trung bình 61 và độ lệch chuẩn 8. Mỗi học sinh được cộng thưởng 5 điểm. Cho biết trung bình và độ lệch chuẩn mới.
2. Các độ dài có độ lệch chuẩn 4.2 cm. Độ lệch chuẩn của chúng tính bằng milimét là bao nhiêu?
3. Dãy 2, 4, 9 có phương sai $\frac{26}{3}$. Dùng @prop:sdv-min để tìm $\frac13 \sum (x_i - 4)^2$, và kiểm tra trực tiếp.
:::
