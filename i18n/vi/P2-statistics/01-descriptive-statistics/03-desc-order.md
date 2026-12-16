---
title: Thống kê thứ tự và phân vị
source: content/P2-statistics/01-descriptive-statistics/03-desc-order.md
source_hash: "9b64cd3b"
translator: agent
reviewed_by: ""
---

Trung vị, trung bình cắt tỉa, các tứ phân vị và MAD đều bắt đầu từ dữ liệu đã sắp xếp. Mục này sắp xếp chính mẫu, tìm phân phối của mỗi giá trị đã sắp xếp, và định nghĩa các phân vị mẫu mà biểu đồ hộp và các biểu đồ phân vị dùng đến.

## Mẫu đã sắp xếp

::: definition def:desc-order-statistics (Thống kê thứ tự)
Cho $X_1, \ldots, X_n$ là một mẫu. Với mỗi kết cục $\omega$, sắp xếp các số $X_1(\omega), \ldots, X_n(\omega)$ theo thứ tự tăng dần, giữ lại các giá trị lặp, và gọi $X_{(k)}(\omega)$ là số thứ $k$ trong chúng. Các biến ngẫu nhiên $X_{(1)} \le X_{(2)} \le \cdots \le X_{(n)}$ là các **thống kê thứ tự** của mẫu.
:::

Thống kê đầu tiên là giá trị nhỏ nhất và thống kê cuối cùng là giá trị lớn nhất: $X_{(1)} = \min_i X_i$ và $X_{(n)} = \max_i X_i$. Mỗi $X_{(k)}$ là một biến ngẫu nhiên, vì biến cố $\{X_{(k)} \le x\}$ là “ít nhất $k$ trong các $X_i$ không quá $x$”, một hợp hữu hạn của các giao của các biến cố $\{X_i \le x\}$ và phần bù của chúng. Cùng mô tả đó cho ta phân phối của $X_{(k)}$.

::: proposition prop:desc-order-statistic-cdf (Phân phối của một thống kê thứ tự)
Cho $X_1, \ldots, X_n$ là một mẫu độc lập cùng phân phối từ $F$, và $1 \le k \le n$. Với mọi số thực $x$,
$$ \mathbb{P}(X_{(k)} \le x) = \sum_{j = k}^{n} \binom{n}{j} F(x)^j \bigl(1 - F(x)\bigr)^{n - j} . $$
Đặc biệt, giá trị lớn nhất có hàm phân phối $F(x)^n$, và giá trị nhỏ nhất có hàm phân phối $1 - (1 - F(x))^n$.
:::

::: proof
Cố định $x$ và đặt $N(x) = \sum_{i=1}^n \mathbf{1}\{X_i \le x\}$ là số giá trị của mẫu không quá $x$. Các biến chỉ thị độc lập, theo @def:independent-random-variables, và mỗi biến bằng 1 với xác suất $F(x)$. Vậy $N(x)$ có [[binomial-distribution|phân phối nhị thức]] với các tham số $n$ và $F(x)$. Giá trị nhỏ thứ $k$ không quá $x$ khi và chỉ khi có ít nhất $k$ giá trị không quá $x$. Vậy $\mathbb{P}(X_{(k)} \le x) = \mathbb{P}(N(x) \ge k)$, chính là tổng trên. Với $k = n$, tổng có một số hạng, $F(x)^n$. Với $k = 1$, nó là $1 - \mathbb{P}(N(x) = 0) = 1 - (1 - F(x))^n$.
:::

Nếu $F$ có một hàm mật độ $f$, ta có thể lấy đạo hàm của tổng theo $x$. Các số hạng triệt tiêu dần, như trong một bài tập của P1 Chương 6, và hàm mật độ của $X_{(k)}$ là
$$ f_{(k)}(x) = n \binom{n - 1}{k - 1} F(x)^{k - 1} \bigl(1 - F(x)\bigr)^{n - k} f(x) . $$
Công thức này có một cách đọc trực tiếp. Một trong $n$ giá trị rơi gần $x$, cho ta thừa số $n f(x)$. Trong $n - 1$ giá trị còn lại, $k - 1$ giá trị rơi dưới $x$ và $n - k$ giá trị rơi trên nó. Với phân phối đều trên $(0, 1)$, $F(x) = x$ và $U_{(k)}$ có phân phối beta $\operatorname{Beta}(k, n + 1 - k)$, với kỳ vọng $\frac{k}{n + 1}$. @fig:desc-order-stats biểu diễn các hàm mật độ này với $n = 10$.

::: figure fig:desc-order-stats {fig=p2-desc-order-stats width=1}
Các hàm mật độ của các thống kê thứ tự $U_{(1)}, U_{(3)}, U_{(5)}, U_{(8)}$ và $U_{(10)}$ của 10 giá trị độc lập có phân phối đều trên $(0, 1)$. Hàm mật độ của $U_{(k)}$ là hàm mật độ của $\operatorname{Beta}(k, 11 - k)$, với kỳ vọng $\frac{k}{11}$ của nó được đánh dấu trên trục. Các giá trị cực biên dồn lại gần hai đầu.
:::

Trường hợp đều cho ta mọi trường hợp liên tục. Nếu $F$ liên tục, thì $F(X_1), \ldots, F(X_n)$ độc lập và có phân phối đều trên $(0, 1)$. Đây là phần 2 của phép biến đổi ngược của P1, @thm:inverse-transform. Ánh xạ $F$ không giảm, nên nó giữ thứ tự, và $F(X_{(k)})$ có phân phối của $U_{(k)}$. Vậy trung bình $X_{(k)}$ nằm ở chỗ $F$ bằng $\frac{k}{n + 1}$. Mục 7 dùng điều này để vẽ dữ liệu đã sắp xếp theo các phân vị của một mô hình.

::: example ex:desc-median-of-five (Trung vị của năm giá trị)
Cho $X_1, \ldots, X_5$ độc lập cùng phân phối từ một $F$ liên tục có trung vị $m$, sao cho $F(m) = \frac12$. Ở đây $N(m)$ có phân phối nhị thức với $n = 5$ và $p = \frac12$. Trung vị mẫu $X_{(3)}$ nằm trên $m$ khi $N(m) \le 2$, với xác suất $\frac{1 + 5 + 10}{32} = \frac12$. Trung vị thật nằm ngoài $[X_{(1)}, X_{(5)}]$ khi $N(m) = 0$ hoặc $N(m) = 5$, với xác suất $\frac{2}{32}$. Vậy $[X_{(1)}, X_{(5)}]$ chứa $m$ với xác suất $\frac{15}{16}$, dù $F$ là gì. Chương 8 dựng các khoảng cho trung vị theo cách này.
:::

## Phân vị mẫu

Một phân vị bậc $p$ của $F$ là một điểm mà phân phối có phần $p$ nằm tại hoặc dưới nó. Hàm phân vị của P1 chọn điểm nhỏ nhất như vậy, $F^{-1}(p) = \inf\{x : F(x) \ge p\}$. Cùng quy tắc đó, áp dụng cho dữ liệu, cho quy ước thứ nhất cho một phân vị của dữ liệu.

::: definition def:desc-sample-quantile (Phân vị mẫu)
Cho $0 < p \le 1$. **Phân vị mẫu** bậc $p$ là $X_{(k)}$ với $k = \lceil np \rceil$: giá trị nhỏ nhất của mẫu mà ít nhất phần $p$ của mẫu nằm tại hoặc dưới nó.
:::

Với $n = 100$, phân vị mẫu bậc $0.25$ là $X_{(25)}$, và phân vị mẫu bậc $0.5$ là $X_{(50)}$. Câu trả lời thứ hai không phải là trung vị của dữ liệu, vốn là $\frac12 (X_{(50)} + X_{(51)})$. Hai số khác nhau vì với $n$ chẵn, mọi điểm của $[X_{(50)}, X_{(51)}]$ đều chia đôi dữ liệu, và hai quy tắc chọn những điểm khác nhau. Mục 4 cho thấy định nghĩa này là hàm phân vị của hàm phân phối thực nghiệm.

Các chương trình thống kê dùng những quy ước khác, nội suy giữa các thống kê thứ tự. Rob Hyndman và Yanan Fan đếm được chín quy ước đang được dùng [@hyndman1996]. Một quy ước phổ biến đặt $x_{(k)}$ ở bậc $\frac{k - 1}{n - 1}$ và nối các điểm này bằng các đoạn thẳng:

```go file=examples/P2/describe/describe.go region=linear
h := float64(n-1) * p // the place, counted from 0
k := int(math.Floor(h))
if k >= n-1 {
    return sorted[n-1]
}
return sorted[k] + (h-float64(k))*(sorted[k+1]-sorted[k])
```

Quy tắc phổ thông của S13, trung vị của mỗi nửa, là một quy ước thứ ba cho các tứ phân vị. @fig:desc-quantile-conventions so sánh hai quy ước đầu trên một mẫu nhỏ, và bảng dưới đây so sánh cả ba trên các giá trị $1, 2, \ldots, 100$.

| | bậc $0.25$ | bậc $0.5$ | bậc $0.75$ |
| --- | --- | --- | --- |
| $X_{(\lceil np \rceil)}$ | 25 | 50 | 75 |
| tuyến tính | 25.75 | 50.5 | 75.25 |
| phổ thông (hai nửa) | 25.5 | 50.5 | 75.5 |

::: figure fig:desc-quantile-conventions {fig=p2-desc-quantile-conventions width=1}
Hai hàm phân vị mẫu của dữ liệu 1, 2, 4, 7, 11. Hàm bậc thang là $p \mapsto x_{(\lceil 5p \rceil)}$, liên tục bên trái, với một bước nhảy tại mỗi bội của $\frac15$. Đường gấp khúc nối các điểm $(\frac{k-1}{4}, x_{(k)})$. Với $p = \frac12$, cả hai cho 4; với $p = 0.3$, hàm bậc thang cho 2 và đường gấp khúc cho 2.4.
:::

Các quy ước khác nhau nhiều nhất khoảng một khoảng cách giữa hai thống kê thứ tự kề nhau. Khi $n$ lớn và $F$ có mật độ dương gần phân vị, khoảng cách đó có cỡ $\frac1n$. Sai số của bất kỳ quy ước nào khi dùng làm ước lượng của $F^{-1}(p)$ có cỡ $\frac{1}{\sqrt n}$. Vậy việc lựa chọn có ý nghĩa với các mẫu nhỏ, và khi so sánh kết quả của hai chương trình.

::: pitfall pit:desc-quantile-convention (Hai chương trình, hai bộ tứ phân vị)
Với dữ liệu giấc ngủ, quy tắc phổ thông cho $Q_1 = 1.0$ và $Q_3 = 1.8$. Quy tắc tuyến tính của gói cho 1.05 và 1.7, và $\lceil np \rceil$ cho 1.0 và 1.8. Trước khi so sánh các tứ phân vị từ hai nguồn, hãy kiểm tra rằng chúng dùng cùng một quy ước.
:::

## Biểu đồ hộp

Bản tóm tắt năm số của S13 liệt kê $x_{(1)}$, $Q_1$, trung vị, $Q_3$ và $x_{(n)}$. John Tukey vẽ nó thành biểu đồ hộp [@tukey1977]. Hộp chạy từ $Q_1$ đến $Q_3$, và một vạch bên trong đánh dấu trung vị. Các rào nằm cách $1.5 (Q_3 - Q_1)$ dưới $Q_1$ và trên $Q_3$. Các râu vươn tới các giá trị cực biên nhất nằm trong các rào, và mỗi giá trị nằm ngoài các rào được vẽ thành một điểm.

Với dữ liệu giấc ngủ, hộp chạy từ 1.0 đến 1.8, và các rào ở $1.0 - 1.2 = -0.2$ và $1.8 + 1.2 = 3.0$. Giá trị 4.6 nằm ngoài, nên biểu đồ hộp của @fig:desc-opening vẽ nó thành một điểm. Với dữ liệu chuẩn, các rào nằm ở $\pm 2.70$ độ lệch chuẩn tính từ trung bình, và một giá trị nằm ngoài chúng có xác suất $0.007$. Vậy một điểm nằm ngoài các rào nói “hãy xem lại giá trị này”. Nó không chứng minh rằng giá trị đó là một lỗi.

::: check chk:desc-order
1. Cho $X_1, X_2, X_3$ độc lập cùng phân phối và có phân phối đều trên $(0, 1)$. Tìm $\mathbb{P}(X_{(3)} \le \frac12)$ và $\mathbb{P}(X_{(2)} \le \frac12)$.
2. Tìm các phân vị mẫu bậc $0.2$ và $0.9$ của dữ liệu 5, 1, 4, 2, 3 theo định nghĩa, và theo quy tắc tuyến tính.
3. Tìm bản tóm tắt năm số và các rào của dữ liệu 2, 3, 3, 4, 5, 6, 30. Những giá trị nào nằm ngoài các rào?
:::
