---
title: "Dãy có gần chuẩn không?"
source: content/S22-statistics/05-z-scores/05-zsc-checking.md
source_hash: "08c4e85f"
translator: agent
reviewed_by: ""
---

Các phương pháp của @sec:zsc-percents và @sec:zsc-percentiles giả thiết rằng dãy gần chuẩn. Chương 4 đã đưa ra một phép kiểm tra đầu tiên với các phần trăm nằm trong phạm vi một và hai độ lệch chuẩn quanh trung bình. Ở đây ta thêm hai phép kiểm tra nữa: các tứ phân vị, và một biểu đồ của cả dãy so với các bách phân vị chuẩn.

## Phép kiểm tra bằng tứ phân vị

Với một dãy chuẩn có trung bình $\bar{x}$ và độ lệch chuẩn $\sigma$, @sec:zsc-percentiles cho trung vị $\bar{x}$ và các tứ phân vị $\bar{x} \pm 0.674\sigma$. Vậy hãy so sánh ba cặp số: trung vị của dãy với $\bar{x}$, và các tứ phân vị của dãy với $\bar{x} - 0.674\sigma$ và $\bar{x} + 0.674\sigma$. Với một dãy gần chuẩn, mỗi cặp đều gần nhau. Ngoài ra hai nửa của hộp, từ $Q_1$ đến trung vị và từ trung vị đến $Q_3$, có độ dài gần bằng nhau.

::: example ex:zsc-check-heights (Các chiều cao đạt)
20 chiều cao của @ex:nor-heights có trung bình 170.5 cm và độ lệch chuẩn 7.41 cm. Các giá trị chuẩn là $170.5 - 0.674 \cdot 7.41 = 165.5$, 170.5 và $170.5 + 0.674 \cdot 7.41 = 175.5$. Theo quy tắc của S13, dãy có $Q_1 = 165.5$, trung vị 170 và $Q_3 = 175$. Ba cặp khác nhau nhiều nhất 0.5 cm, ít hơn một phần mười độ lệch chuẩn (@fig:zsc-check (a)).
:::

::: example ex:zsc-check-waits (Các thời gian chờ không đạt)
20 thời gian chờ của @ex:nor-waits là 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 8, 9, 10, 12, 14, 17, 21, 26, 33 phút. Chúng có trung bình 10 và độ lệch chuẩn 8.15. Các giá trị chuẩn là $10 - 0.674 \cdot 8.15 = 4.5$, 10 và $10 + 0.674 \cdot 8.15 = 15.5$.

Nửa dưới là 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, nên $Q_1 = 4.5$. Nửa trên là 7, 8, 9, 10, 12, 14, 17, 21, 26, 33, nên $Q_3 = 13$. Trung vị là $\frac{6 + 7}{2} = 6.5$. Tứ phân vị dưới khớp, nhưng trung vị thấp hơn trung bình 3.5 phút. Phần hộp từ 4.5 đến 6.5 ngắn, và phần hộp từ 6.5 đến 13 dài. Dãy có một đuôi dài về bên phải (@fig:zsc-check (b)).
:::

::: figure fig:zsc-check {fig=s22-zsc-check width=0.95}
Các tứ phân vị và trung vị của mỗi dãy (hộp trên) so với các giá trị $\bar{x} \pm 0.674\sigma$ và $\bar{x}$ của một dãy chuẩn có cùng trung bình và độ lệch chuẩn (hộp dưới). (a) Các chiều cao: hai hộp gần như khớp nhau. (b) Các thời gian chờ: hộp của dữ liệu bị lệch một bên.
:::

## Biểu đồ bách phân vị chuẩn

Phép kiểm tra bằng tứ phân vị dùng ba điểm của dãy. Một biểu đồ có thể dùng tất cả các giá trị. Ý tưởng là so sánh mỗi giá trị trong dãy đã sắp thứ tự với giá trị mà một dãy chuẩn sẽ có ở cùng vị trí đó.

::: definition def:zsc-plot (Biểu đồ bách phân vị chuẩn)
Sắp $n$ giá trị của một dãy theo thứ tự, $x_{(1)} \le x_{(2)} \le \dots \le x_{(n)}$. Với $i = 1, \dots, n$, gọi $z_i$ là số có $\Phi(z_i) = \frac{i - \frac12}{n}$. **Biểu đồ bách phân vị chuẩn** của dãy là tập hợp $n$ điểm $\big(z_i, x_{(i)}\big)$.
:::

Tại sao lại là $i - \frac12$? Trong $n$ giá trị, $i - 1$ giá trị nằm dưới $x_{(i)}$ và $n - i$ giá trị nằm trên nó. Tính $x_{(i)}$ một nửa ở dưới và một nửa ở trên. Khi đó phần của dãy nằm dưới $x_{(i)}$ là $\frac{i - \frac12}{n}$. Vậy $z_i$ là vị trí trên đường cong chuẩn tắc tương ứng với vị trí của $x_{(i)}$ trong dãy. Ví dụ, với $n = 20$, giá trị nhỏ nhất đi với diện tích $\frac{0.5}{20} = 0.025$, tức là với $z_1 = -1.96$.

Nếu dãy gần chuẩn với trung bình $\bar{x}$ và độ lệch chuẩn $\sigma$, thì $x_{(i)}$ gần với bách phân vị $\bar{x} + z_i \sigma$. Vậy các điểm nằm gần đường thẳng $x = \bar{x} + \sigma z$, có hệ số góc $\sigma$. Một biểu đồ uốn cong ra xa một đường thẳng cho thấy một dãy không chuẩn.

::: example ex:zsc-plots (Hai biểu đồ)
@fig:zsc-qq cho thấy các biểu đồ bách phân vị chuẩn của các chiều cao và của các thời gian chờ, mỗi biểu đồ cùng với đường thẳng $x = \bar{x} + \sigma z$ của nó. Các chiều cao nằm gần đường thẳng của chúng từ đầu đến cuối. Các thời gian chờ nằm trên đường thẳng ở cả hai đầu và dưới nó ở giữa. Bên trái, các điểm nằm phẳng: các thời gian chờ nhỏ nhất gần nhau và không thể xuống dưới 0. Bên phải, chúng leo lên nhanh: các thời gian chờ lớn nhất cách xa nhau. Chỗ uốn cong này là dấu hiệu của một đuôi dài bên phải.
:::

::: figure fig:zsc-qq {fig=s22-zsc-qq width=0.95}
Các biểu đồ bách phân vị chuẩn của 20 giá trị, với giá trị $x_{(i)}$ theo chiều dọc và $z_i$ theo chiều ngang. Đường thẳng màu xám là $x = \bar{x} + \sigma z$. (a) Các chiều cao nằm gần đường thẳng. (b) Các thời gian chờ uốn cong lên trên, dấu hiệu của một đuôi dài bên phải.
:::

::: remark rem:zsc-qq (Biểu đồ vẽ bằng máy tính)
Các chương trình thống kê vẽ biểu đồ này cho mọi dãy, thường với tên “normal quantile plot” hoặc “Q-Q plot”. Một số chương trình dùng một quy tắc hơi khác cho $z_i$, và một số đặt $z_i$ theo chiều dọc và các giá trị theo chiều ngang. Cách đọc vẫn như nhau: một dải thẳng có nghĩa là gần chuẩn.
:::

::: pitfall pit:zsc-small-lists (Các dãy ngắn dao động)
Một dãy 10 hoặc 20 giá trị lấy từ một tổng thể chuẩn không nằm đúng trên một đường thẳng. Hai đầu của nó dao động nhiều nhất, vì chỉ vài giá trị quyết định chúng. Đừng bác bỏ tính chuẩn chỉ vì một điểm ở một đầu. Hãy tìm một chỗ uốn cong rõ ràng qua nhiều điểm, như ở @fig:zsc-qq (b).
:::

::: check chk:zsc-checking
Một dãy 8 giá trị là 1, 2, 2, 3, 3, 4, 9, 16. (a) Tìm $z_1$ và $z_8$ cho biểu đồ bách phân vị chuẩn của nó. (b) Dãy có trung bình 5 và độ lệch chuẩn 4.74. Dùng phép kiểm tra bằng tứ phân vị để quyết định dãy có gần chuẩn không.
:::
