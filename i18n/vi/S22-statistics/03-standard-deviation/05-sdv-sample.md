---
title: "Độ lệch chuẩn mẫu"
source: content/S22-statistics/03-standard-deviation/05-sdv-sample.md
source_hash: "2f7f1bc3"
translator: agent
reviewed_by: ""
---

Dãy thường là một mẫu, và ta muốn biết độ lệch chuẩn của tổng thể mà mẫu được lấy ra. Độ lệch chuẩn của mẫu là ước lượng tự nhiên. Nhưng nó có xu hướng quá nhỏ, và một thay đổi nhỏ trong công thức sửa được điều này.

## Hai phím trên máy tính cầm tay

::: definition def:sdv-sample (Độ lệch chuẩn mẫu)
**Độ lệch chuẩn mẫu** của một mẫu $x_1, \ldots, x_n$ với $n \geq 2$ là
$$ s = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2} . $$
:::

Khác biệt duy nhất so với $\sigma$ là số chia $n - 1$ thay cho $n$. Nhiều máy tính cầm tay có một phím cho mỗi loại. Phím cho $\sigma$ thường được ghi là $\sigma_x$ hoặc $\sigma_n$, còn phím cho $s$ thường được ghi là $s_x$ hoặc $\sigma_{n-1}$. Với dãy 1, 2, 3, tổng các bình phương độ lệch là 2. Vậy $\sigma = \sqrt{2/3} \approx 0.816$ và $s = \sqrt{2/2} = 1$. Hãy thử máy tính của bạn trên dãy này để biết phím nào là phím nào.

::: proposition prop:sdv-s-sigma (Hai độ lệch chuẩn)
Với một dãy $n \geq 2$ giá trị, $s = \sigma \sqrt{\frac{n}{n - 1}}$. Vậy $s > \sigma$ trừ khi $\sigma = 0$.
:::

::: proof
Cả hai đều là căn bậc hai của cùng một tổng $\sum (x_i - \bar{x})^2$, lần lượt chia cho $n - 1$ và cho $n$. Vậy $s^2 = \frac{n}{n - 1} \sigma^2$. Lấy căn bậc hai. Nếu $\sigma > 0$, thì $\sqrt{n/(n - 1)} > 1$ cho $s > \sigma$.
:::

Với các dãy lớn, hai con số gần nhau. Với 299 thời gian chờ, $\sqrt{299/298} \approx 1.0017$, nên $s \approx 13.89$ phút và $\sigma \approx 13.87$ phút. Với các mẫu nhỏ, sự khác biệt đáng kể: với $n = 4$, hệ số là $\sqrt{4/3} \approx 1.155$.

## Vì sao số chia là n - 1

Cho một tổng thể có trung bình $\mu$ và độ lệch chuẩn $\sigma$, và cho một mẫu $n$ giá trị có trung bình $\bar{x}$. Nếu biết $\mu$, ta sẽ đo các độ lệch so với $\mu$. Nhưng ta phải dùng $\bar{x}$, và @prop:sdv-min với $c = \mu$ cho
$$ \frac{1}{n} \sum_{i=1}^{n} (x_i - \mu)^2 = \frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2 + (\bar{x} - \mu)^2 . $$ {#eq:sdv-split}
Vậy các độ lệch so với $\bar{x}$ nhỏ hơn các độ lệch so với $\mu$, trừ khi $\bar{x} = \mu$. Trung bình mẫu nằm ở giữa chính mẫu của nó, gần các giá trị hơn so với trung bình tổng thể. Chia cho $n - 1$ làm ước lượng lớn hơn và sửa được điều này.

Một tổng thể nhỏ cho thấy chính xác hiệu ứng này. Lấy tổng thể 1, 2, 3, với $\mu = 2$ và $\sigma^2 = \frac23$. Rút một mẫu 2 giá trị có hoàn lại. 9 mẫu có thứ tự (1, 1), (1, 2), ..., (3, 3) đồng khả năng. @fig:sdv-samples cho thấy, với mỗi mẫu, trung bình bình phương độ lệch $v$ với số chia 2 và giá trị $s^2$ với số chia 1.

::: figure fig:sdv-samples {fig=s22-sdv-samples width=1}
9 mẫu cỡ 2 từ tổng thể 1, 2, 3. Trung bình của 9 giá trị $v$ là $\frac13$, quá nhỏ. Trung bình của 9 giá trị $s^2$ là $\frac23$, đúng bằng phương sai của tổng thể.
:::

::: example ex:sdv-nine (Chín mẫu)
Các mẫu (1, 1), (2, 2) và (3, 3) cho $v = 0$. Bốn mẫu (1, 2), (2, 1), (2, 3) và (3, 2) cho $v = \frac14$, còn (1, 3) và (3, 1) cho $v = 1$. Trung bình của $v$ là $\frac{0 + 4 \cdot \frac14 + 2 \cdot 1}{9} = \frac13$. Mỗi $s^2$ bằng $2v$, nên trung bình của $s^2$ là $\frac23 = \sigma^2$.
:::

Điều tương tự đúng với mọi tổng thể và mọi $n$ khi các giá trị được rút ngẫu nhiên có hoàn lại: trung bình dài hạn của $s^2$ là $\sigma^2$. Chứng minh dùng giá trị kỳ vọng của S21, và Chương 8 trở lại với độ phân tán của các mẫu.

::: pitfall pit:sdv-which (Nên báo cáo độ lệch chuẩn nào)
Dùng $\sigma$ cho một dãy là toàn bộ nhóm ta quan tâm, chẳng hạn điểm số của một lớp. Dùng $s$ để ước lượng độ lệch chuẩn của một tổng thể từ một mẫu. Với $n = 1$ thì không có $s$: một giá trị không cho biết gì về độ phân tán.
:::

::: check chk:sdv-sample
1. Với mẫu 4, 8, hãy tìm $\sigma$ và $s$.
2. Với mẫu 12, 15, 18, 15, hãy tìm $\sigma$ và $s$.
3. Một mẫu 100 giá trị có $\sigma = 5$. Tìm $s$ với hai chữ số thập phân.
:::
