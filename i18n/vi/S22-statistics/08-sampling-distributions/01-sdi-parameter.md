---
title: "Tham số và thống kê"
source: content/S22-statistics/08-sampling-distributions/01-sdi-parameter.md
source_hash: "67d3e6be"
translator: agent
reviewed_by: ""
---

Một cuộc thăm dò hỏi 1000 cử tri của một nước xem họ có ủng hộ một đạo luật mới không, và 520 người trả lời có. Tờ báo in “52% ủng hộ đạo luật”. Nhưng 52% là một sự kiện về 1000 người. Con số mà tờ báo muốn là phần trăm của tất cả cử tri trong nước, và không ai biết nó. Trong mục này, ta xem lại hai loại số, và xem thống kê mà chương này nghiên cứu nhiều nhất.

## Hai loại số

Chương 1 đã đặt tên cho chúng. Một [[population-parameter|tham số]] là một số mô tả cả một tổng thể. Một [[sample-statistic|thống kê]] là một số được tính từ một mẫu.

Một tham số là cố định, nhưng trong phần lớn các nghiên cứu, ta không biết nó. Một thống kê được biết ngay khi ta có mẫu, nhưng nó thay đổi từ mẫu này sang mẫu khác. Ta dùng một thống kê để ước lượng một tham số. Bảng sau cho các cặp mà cuốn sách này dùng.

| | Tham số (tổng thể) | Thống kê (mẫu) |
| --- | --- | --- |
| tỉ lệ có một tính chất | $p$ | $\hat{p}$ |
| trung bình | $\mu$ | $\bar{x}$ |
| độ lệch chuẩn | $\sigma$ | $s$ |

Ký hiệu $\hat{p}$ được đọc là “p mũ”. Dấu mũ cho biết con số là một ước lượng của $p$ từ số liệu.

::: definition def:sdi-sample-proportion (Tỉ lệ mẫu)
Lấy một mẫu gồm $n$ phần tử từ một tổng thể, và giả sử có $X$ phần tử trong đó có một tính chất cho trước. **Tỉ lệ mẫu** là $\hat{p} = \frac{X}{n}$. Tỉ lệ $p$ các phần tử của cả tổng thể có tính chất đó là tỉ lệ tổng thể.
:::

::: example ex:sdi-poll-names (Các con số của một cuộc thăm dò)
Trong cuộc thăm dò ở trên, $n = 1000$ và $X = 520$, nên $\hat{p} = 0.52$. Đây là một thống kê. Tỉ lệ $p$ của tất cả cử tri ủng hộ đạo luật là một tham số. Một cuộc thăm dò thứ hai với 1000 cử tri khác cho một $\hat{p}$ khác, nhưng cùng một $p$.
:::

::: example ex:sdi-heights (Chiều cao trong một trường)
Một trường có 1200 học sinh. Một giáo viên đo chiều cao của 40 học sinh được chọn ngẫu nhiên, và tìm được chiều cao trung bình $\bar{x} = 163.2$ cm và độ lệch chuẩn mẫu $s = 8.1$ cm. Các số này là thống kê. Chiều cao trung bình $\mu$ của cả 1200 học sinh là một tham số. Nếu giáo viên đo cả 1200 học sinh, nghiên cứu sẽ là một cuộc điều tra toàn bộ, và ta sẽ biết $\mu$.
:::

## Một lần rút ngẫu nhiên

Trong chương này, một mẫu luôn là một mẫu ngẫu nhiên, và ta lấy nó có hoàn lại. Ta chọn ngẫu nhiên một phần tử của tổng thể, sao cho mỗi phần tử có cùng một xác suất. Ta ghi lại nó và trả nó về. Rồi ta chọn lại theo cùng cách đó, $n$ lần. Các lần chọn là các phép thử độc lập theo nghĩa của S21. Một phần tử có thể xuất hiện hai lần. Các cuộc thăm dò thực tế rút không hoàn lại, nhưng ở Mục 4 ta sẽ thấy rằng với một tổng thể lớn, sự khác biệt là nhỏ.

Cho một tổng thể có $N$ phần tử, trong đó $M$ phần tử có một tính chất. Trong một lần rút ngẫu nhiên, mỗi phần tử có xác suất $\frac{1}{N}$, nên xác suất rút được một phần tử có tính chất là $\frac{M}{N} = p$. Trong $n$ lần rút có hoàn lại, các lần rút là các phép thử độc lập với cùng xác suất thành công $p$. Vậy số $X$ các phần tử có tính chất trong mẫu có phân phối nhị thức với $n$ và $p$.

::: pitfall
Tỉ lệ mẫu $\hat{p}$ không phải là tỉ lệ tổng thể $p$. Một bản tin viết “52% cử tri ủng hộ đạo luật” sau một cuộc thăm dò là đưa ra một thống kê như thể nó là một tham số. Phần còn lại của chương này đo xem hai số đó có thể cách nhau bao xa.
:::

Một thống kê chỉ cho ta biết về tổng thể khi mẫu công bằng. Một mẫu gồm những người trả lời một câu hỏi trên mạng, hay gồm bạn bè của người thăm dò, không phải là mẫu ngẫu nhiên. Chương 1 cho thấy một mẫu như vậy có thể cách xa tổng thể đến đâu, dù nó lớn bao nhiêu. Các công thức của chương này chỉ đúng cho mẫu ngẫu nhiên.

::: check chk:sdi-parameter
1. Một nhà máy làm ra 50000 bóng đèn trong một tuần. Một người kiểm tra thử 200 bóng được chọn ngẫu nhiên, và 6 bóng không sáng. Cho biết $n$, $X$ và $\hat{p}$. Tham số ở đây là gì?
2. Với mỗi số, hãy nói nó là tham số hay thống kê. (a) Tuổi trung bình của tất cả người dân một thị trấn, từ một cuộc điều tra toàn bộ. (b) Phần trăm học sinh thuận tay trái trong một lớp 30 người mà một học sinh dùng để ước lượng phần trăm đó trong cả nước. (c) Khối lượng trung bình của 20 quả táo được lấy ngẫu nhiên từ một xe tải.
3. Một tổng thể có 5 phần tử, trong đó 2 phần tử có một tính chất. Trong 3 lần rút ngẫu nhiên có hoàn lại, xác suất để cả 3 lần đều rút được phần tử có tính chất là bao nhiêu?
:::
