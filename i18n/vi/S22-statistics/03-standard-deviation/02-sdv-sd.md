---
title: "Độ lệch chuẩn của một dãy"
source: content/S22-statistics/03-standard-deviation/02-sdv-sd.md
source_hash: "f3e7c618"
translator: agent
reviewed_by: ""
---

Căn bậc hai của trung bình bình phương các độ lệch đo xem các giá trị của một dãy thường nằm cách trung bình của chúng bao xa. Đây là thước đo độ phân tán được dùng nhiều nhất, nên nó có tên riêng.

## Định nghĩa

::: definition def:sdv-sd (Độ lệch chuẩn)
Cho $x_1, \ldots, x_n$ là một dãy có trung bình $\bar{x}$. **Phương sai của dãy số liệu** là trung bình của các bình phương độ lệch của nó, và **độ lệch chuẩn của dãy số liệu** là căn bậc hai của phương sai:
$$ \sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2} . $$
:::

Vậy độ lệch chuẩn là căn bậc hai của trung bình bình phương các độ lệch, và phương sai là $\sigma^2$. Độ lệch chuẩn có đơn vị của dữ liệu: phút cho các thời gian chờ, và phần tỉ (ppb) cho ozone. Phương sai có đơn vị bình phương, chẳng hạn phút bình phương, nên các báo cáo nêu độ lệch chuẩn.

Khi dãy là cả một tổng thể, ta viết trung bình của nó là $\mu$ thay cho $\bar{x}$. Khi đó $\sigma = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (x_i - \mu)^2}$. Chữ $\bar{x}$ được dành cho trung bình của một mẫu, dùng để ước lượng $\mu$. Mục 5 trở lại với các mẫu.

::: example ex:sdv-small (Hai dãy nhỏ)
Dãy 1, 2, 3 có trung bình 2 và các độ lệch $-1$, 0 và 1. Phương sai là $\frac{1 + 0 + 1}{3} = \frac23$, và độ lệch chuẩn là $\sqrt{2/3} \approx 0.816$. Dãy 1, 2, 4, 7, 11 có độ lệch chuẩn $\sqrt{13.2} \approx 3.63$, theo @ex:sdv-rms.
:::

Với 299 thời gian chờ của Old Faithful, máy tính cho $\sigma \approx 13.9$ phút. Thời gian chờ điển hình khác trung bình 72.3 phút khoảng 14 phút. Một số thời gian chờ khác nhiều hơn, và nhiều thời gian chờ khác ít hơn. Phần lớn giá trị của phần lớn các dãy nằm trong phạm vi 2 độ lệch chuẩn quanh trung bình, và Mục 4 chứng minh một dạng chính xác của điều này.

::: proposition prop:sdv-zero (Khi nào độ lệch chuẩn bằng 0)
Độ lệch chuẩn của một dãy bằng 0 đúng khi mọi giá trị của nó bằng nhau.
:::

::: proof
Nếu mọi giá trị bằng $c$, thì $\bar{x} = c$, mỗi độ lệch bằng 0, và do đó $\sigma = 0$. Ngược lại, nếu $\sigma = 0$, thì $\sum (x_i - \bar{x})^2 = 0$. Một tổng các số không âm bằng 0 chỉ khi mỗi số hạng bằng 0. Vậy $x_i = \bar{x}$ với mỗi $i$.
:::

## Một công thức rút gọn

Với một dãy dài, việc tính các độ lệch rất mệt. Công thức tiếp theo chỉ cần tổng các giá trị và tổng các bình phương của chúng.

::: proposition prop:sdv-shortcut (Công thức rút gọn cho phương sai)
Với mọi dãy,
$$ \sigma^2 = \frac{1}{n} \sum_{i=1}^{n} x_i^2 - \bar{x}^2 . $$
Nói bằng lời: phương sai bằng trung bình của các bình phương trừ bình phương của trung bình.
:::

::: proof
Khai triển bình phương và dùng các quy tắc về tổng của S20:
$$ \frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2 = \frac{1}{n} \sum_{i=1}^{n} x_i^2 - 2\bar{x} \cdot \frac{1}{n} \sum_{i=1}^{n} x_i + \frac{1}{n} \cdot n \bar{x}^2 . $$
Số hạng giữa là $-2\bar{x} \cdot \bar{x}$, và số hạng cuối là $\bar{x}^2$. Gộp lại, chúng cho $-\bar{x}^2$.
:::

Vì $\sigma^2 \geq 0$, mệnh đề cũng cho thấy trung bình của các bình phương ít nhất bằng bình phương của trung bình.

::: example ex:sdv-shortcut (Các thời gian chờ với công thức rút gọn)
Với 299 thời gian chờ, trung bình của các bình phương là khoảng 5421.666, và trung bình là khoảng 72.3144. Vậy $\sigma^2 \approx 5421.666 - 72.3144^2 \approx 192.30$, và $\sigma \approx 13.87$ phút.
:::

## Một bảng tần số

Dữ liệu thường được cho dưới dạng bảng: các giá trị khác nhau $v_1, \ldots, v_k$ với các tần số $f_1, \ldots, f_k$, trong đó $f_1 + \cdots + f_k = n$. Khi đó trung bình là trung bình có trọng số $\bar{x} = \frac{1}{n} \sum_{j=1}^{k} f_j v_j$ của Chương 2, và độ lệch chuẩn có một dạng tương tự.

::: proposition prop:sdv-table (Độ lệch chuẩn từ một bảng)
Với một dãy cho bởi các giá trị $v_j$ với các tần số $f_j$,
$$ \sigma^2 = \frac{1}{n} \sum_{j=1}^{k} f_j (v_j - \bar{x})^2 = \frac{1}{n} \sum_{j=1}^{k} f_j v_j^2 - \bar{x}^2 . $$
:::

::: proof
Trong tổng $\sum_{i=1}^{n} (x_i - \bar{x})^2$, mỗi giá trị trong $f_j$ giá trị bằng $v_j$ cho số hạng $(v_j - \bar{x})^2$. Gom chúng lại để được $f_j (v_j - \bar{x})^2$. Điều này cho dạng thứ nhất. Tương tự, $\sum_{i} x_i^2 = \sum_{j} f_j v_j^2$, và @prop:sdv-shortcut cho dạng thứ hai.
:::

::: example ex:sdv-grouped (Độ lệch chuẩn từ các thời gian chờ đã ghép nhóm)
Trong @ex:dst-geyser-table, các thời gian chờ được chia thành các lớp 10 phút với các tần số 16, 60, 32, 81, 90, 19 và 1. Đặt mỗi thời gian chờ ở giữa lớp của nó: 45, 55, ..., 105. Khi đó $\frac{1}{299} \sum f_j v_j^2 = \frac{1637475}{299} \approx 5476.505$, và trung bình là $\frac{21735}{299} \approx 72.6923$. Vậy $\sigma^2 \approx 5476.505 - 72.6923^2 \approx 192.33$, và $\sigma \approx 13.87$ phút. Kết quả này khớp với độ lệch chuẩn thật đến hai chữ số thập phân. Với các bảng khác, ước lượng có thể kém sát hơn, vì các giá trị không nằm ở giữa lớp.
:::

::: pitfall pit:sdv-rounding (Làm tròn trong công thức rút gọn)
Công thức rút gọn trừ hai số lớn gần bằng nhau, nên các sai số nhỏ trong chúng trở thành sai số lớn trong $\sigma^2$. Với trung bình làm tròn thành 72.3, các thời gian chờ cho $5421.67 - 72.3^2 = 194.38$, và $\sigma \approx 13.94$. Hãy giữ nhiều chữ số của trung bình, hoặc dùng các độ lệch.
:::

::: check chk:sdv-sd
1. Tìm trung bình và độ lệch chuẩn của 2, 4, 4, 4, 5, 5, 7, 9.
2. Dùng công thức rút gọn để tìm độ lệch chuẩn của 10, 11, 12, 13, 14.
3. Độ lệch chuẩn của một dãy có thể lớn hơn độ lớn của độ lệch lớn nhất không? Giải thích.
:::
