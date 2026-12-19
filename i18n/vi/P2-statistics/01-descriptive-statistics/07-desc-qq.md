---
title: Biểu đồ phân vị-phân vị
source: content/P2-statistics/01-descriptive-statistics/07-desc-qq.md
source_hash: "98f42b6c"
translator: agent
reviewed_by: ""
---

Nhiều phương pháp của cuốn sách này giả định rằng dữ liệu đến từ một phân phối chuẩn. S22 kiểm tra điều này bằng biểu đồ phân vị chuẩn. Mục này giải thích vì sao biểu đồ đó hoạt động, và dùng cùng ý tưởng để so sánh dữ liệu với một phân phối bất kỳ và so sánh hai mẫu với nhau.

## Ý tưởng

Cho dữ liệu là một mẫu độc lập cùng phân phối từ một $F$ liên tục. Theo Mục 3, $F(X_{(k)})$ có phân phối $\operatorname{Beta}(k, n + 1 - k)$, với kỳ vọng $\frac{k}{n + 1}$ và độ lệch chuẩn không quá $\frac{1}{2\sqrt{n + 2}}$. Vậy $F(x_{(k)})$ gần $\frac{k}{n+1}$, và $x_{(k)}$ gần phân vị $F^{-1}(\frac{k}{n+1})$. Nếu ta vẽ dữ liệu đã sắp xếp theo các phân vị này, các điểm nằm gần đường thẳng $y = x$.

Ta hiếm khi biết $F$, nhưng ta thường biết hình dạng của nó. Một họ vị trí-tỉ lệ là tập các phân phối của $\mu + \sigma Z$, trong đó $Z$ có một hàm phân phối cố định $G$, $\mu$ là số thực và $\sigma > 0$. Các phân phối chuẩn tạo thành một họ như vậy, với $G = \Phi$. Nếu $F(x) = G(\frac{x - \mu}{\sigma})$, thì $F^{-1}(p) = \mu + \sigma G^{-1}(p)$. Vậy các điểm $(G^{-1}(p_k), x_{(k)})$ nằm gần đường thẳng $y = \mu + \sigma x$, dù $\mu$ và $\sigma$ là gì. Biểu đồ kiểm tra hình dạng mà không cần ước lượng các tham số trước.

Các vị trí vẽ $p_k$ là các số gần $\frac{k}{n+1}$. Các chương trình dùng $\frac{k}{n+1}$, $\frac{k - 1/2}{n}$ và các giá trị khác, và với $n \ge 20$ thì lựa chọn này ít ảnh hưởng. Ta dùng $p_k = \frac{k - 1/2}{n}$.

Một **biểu đồ phân vị-phân vị** của dữ liệu theo phân phối $G$ là tập các điểm $(G^{-1}(p_k), x_{(k)})$ với $k = 1, \ldots, n$. Với $G = \Phi$, nó là biểu đồ phân vị chuẩn của S22.

Đường thẳng dùng để so sánh không nên phụ thuộc vào các giá trị mà ta muốn đánh giá. Một lựa chọn tốt đi qua các tứ phân vị: nó nối các điểm $(G^{-1}(\frac14), Q_1)$ và $(G^{-1}(\frac34), Q_3)$. Với phân phối chuẩn, hệ số góc của nó là $\frac{Q_3 - Q_1}{1.349}$, một ước lượng bền vững của $\sigma$.

## Đọc các hình dạng

@fig:desc-qq cho thấy ba biểu đồ phân vị-phân vị chuẩn. Hình dạng của đám điểm cho biết $F$ khác họ chuẩn thế nào.

::: figure fig:desc-qq {fig=p2-desc-qq width=1}
Các biểu đồ phân vị-phân vị chuẩn, với đường thẳng đi qua các tứ phân vị. (a) 50 giá trị chuẩn mô phỏng: các điểm đi theo đường thẳng, và hai đầu lệch khỏi nó một chút. (b) 50 khoảng thời gian chờ mô phỏng với cường độ 1: các điểm uốn cong lên trên, một phân phối lệch phải. (c) Dữ liệu giấc ngủ: chín điểm gần đường thẳng, và 4.6 nằm xa phía trên nó.
:::

- Các điểm nằm dọc một đường thẳng: phân phối thuộc họ đó. Tung độ gốc ước lượng $\mu$, và hệ số góc ước lượng $\sigma$.
- Một đường cong uốn lên trên, lồi, với đầu trên nằm trên đường thẳng: phân phối lệch phải, như một thời gian chờ. Một đường cong uốn xuống dưới là lệch trái.
- Một hình chữ S, với đầu trái nằm dưới đường thẳng và đầu phải nằm trên nó: các đuôi nặng hơn đuôi chuẩn, như với các phân phối $t$ của Chương 2. Hình chữ S ngược có nghĩa là các đuôi nhẹ hơn, như với một phân phối đều.
- Một hoặc hai điểm nằm xa đường thẳng ở một đầu: các giá trị nằm xa, có thể là lỗi hoặc là dấu hiệu của một đuôi nặng.

Hai đầu của biểu đồ lệch đi ngay cả với dữ liệu chuẩn, vì các thống kê thứ tự cực biên có độ phân tán lớn nhất. Với dữ liệu giấc ngủ có $n = 10$, điểm thấp nhất ở 0.0 và điểm cao nhất ở 4.6 đều nằm ngoài đường thẳng. Điểm thấp nằm trong mức lệch thông thường. Điểm cao nằm trên đường thẳng 2.2 giờ, gần bốn lần ước lượng bền vững 0.593 của $\sigma$. Một biểu đồ mười điểm không thể chứng minh rằng một phân phối là chuẩn. Nó có thể cho thấy một giá trị đáng được xem lại.

::: example ex:desc-qq-sleep (Biểu đồ của dữ liệu giấc ngủ)
Với $n = 10$, các vị trí $p_k = \frac{k - 1/2}{10}$ là $0.05, 0.15, \ldots, 0.95$, và các phân vị chuẩn là $\pm 0.126$, $\pm 0.385$, $\pm 0.674$, $\pm 1.036$ và $\pm 1.645$. Dữ liệu đã sắp xếp được vẽ theo các phân vị này. Với các tứ phân vị phổ thông 1.0 và 1.8, đường thẳng qua các tứ phân vị có hệ số góc $\frac{0.8}{1.349} = 0.593$ và đi qua $(0, 1.4)$. Tại $1.645$, đường thẳng cho $1.4 + 0.593 \cdot 1.645 = 2.38$, còn dữ liệu cho 4.6.
:::

## Hai mẫu

Cùng ý tưởng đó so sánh hai mẫu. Cho $x_1, \ldots, x_n$ và $y_1, \ldots, y_n$ có cùng cỡ. Vẽ các điểm $(x_{(k)}, y_{(k)})$. Nếu hai phân phối bằng nhau, các điểm nằm gần $y = x$. Nếu phân phối thứ hai là phân phối thứ nhất tịnh tiến một lượng $b$, chúng nằm gần $y = x + b$. Nếu nó là phân phối thứ nhất giãn theo hệ số $c$ quanh một tâm $m$, chúng nằm gần $y = m + c(x - m)$. Với các mẫu có cỡ khác nhau, biểu đồ dùng các phân vị mẫu của mẫu lớn hơn tại các vị trí của mẫu nhỏ hơn.

Biểu đồ này chỉ dùng các thống kê thứ tự của mỗi mẫu, không dùng cách ghép cặp. Với dữ liệu giấc ngủ, hai cột đến từ cùng mười bệnh nhân. Biểu đồ của các cột đã sắp xếp bỏ qua điều đó, và Mục 8 dùng các cặp.

::: pitfall pit:desc-qq-axes (Trục nào chứa dữ liệu)
S22 đặt dữ liệu trên trục tung, như ở đây, nhưng một số sách và chương trình đặt dữ liệu trên trục hoành và các phân vị chuẩn trên trục tung. Khi đó một độ lệch phải làm đường cong uốn xuống dưới thay vì lên trên, và hệ số góc của đường thẳng ước lượng $\frac{1}{\sigma}$. Hãy đọc nhãn của các trục trước khi đọc hình dạng.
:::

::: check chk:desc-qq
1. Dữ liệu có một biểu đồ phân vị-phân vị chuẩn nằm dọc đường thẳng $y = 3 + 2x$. Hãy ước lượng kỳ vọng và độ lệch chuẩn của phân phối.
2. Dữ liệu là các bình phương $z^2$ của 100 giá trị chuẩn. Bạn dự đoán hình dạng nào trong biểu đồ chuẩn?
3. Tìm các vị trí vẽ và các phân vị chuẩn với $n = 4$, với $p_k = \frac{k - 1/2}{n}$.
:::
