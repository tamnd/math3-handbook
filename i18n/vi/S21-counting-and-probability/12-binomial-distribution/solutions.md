---
title: "Lời giải"
source: content/S21-counting-and-probability/12-binomial-distribution/solutions.md
source_hash: "765ff427"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bdi-trials
1. (a) Có, với $n = 20$: thị trấn lớn, nên mỗi lần chọn ra một người thuận tay trái với xác suất gần như bằng nhau. (b) Có, với $n = 5$ và $p = \frac{6}{36} = \frac{1}{6}$. (c) Không. Các lần lấy không độc lập, và lá át cơ xuất hiện đúng một lần.
2. Mỗi dãy 6 lần tung có xác suất $\left(\frac{1}{2}\right)^6 = \frac{1}{64}$, kể cả $HHHHHH$.
3. $\frac{1}{6} \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{5}{216}$.
4. $0.2^2 \cdot 0.8^3 = 0.02048$. Mỗi dãy có 2 lần thành công đều có xác suất này, và có $\binom{5}{2} = 10$ dãy như vậy.
:::

::: answer chk:bdi-formula
1. $P(X = 3) = \frac{\binom{5}{3}}{32} = \frac{10}{32} = \frac{5}{16}$, và $P(X \ge 1) = 1 - \frac{1}{32} = \frac{31}{32}$.
2. $0.9^8 \approx 0.430$, và $0.9^8 + 8 \cdot 0.1 \cdot 0.9^7 \approx 0.430 + 0.383 = 0.813$.
3. $P(X = 0) = 0.6^3 = 0.216$, $P(X = 1) = 3 \cdot 0.4 \cdot 0.36 = 0.432$, $P(X = 2) = 3 \cdot 0.16 \cdot 0.6 = 0.288$ và $P(X = 3) = 0.064$. Tổng của chúng bằng 1.
4. $(q + p)^3 = q^3 + 3q^2 p + 3q p^2 + p^3$. Các số hạng là $\binom{3}{k} p^k q^{3-k}$ với $k = 0, 1, 2, 3$.
:::

::: answer chk:bdi-shape
1. Với $\operatorname{Bin}(15, 0.3)$, $m = 16 \cdot 0.3 = 4.8$, nên giá trị có khả năng nhất là 4. Với $\operatorname{Bin}(19, 0.25)$, $m = 20 \cdot 0.25 = 5$, nên 4 và 5 đều là giá trị có khả năng nhất.
2. $\frac{P(X = 8)}{P(X = 7)} = \frac{3}{8} \cdot \frac{0.7}{0.3} = \frac{7}{8}$. Số này nhỏ hơn 1, nên cột tại 7 cao hơn.
3. Nếu $Y$ có phân phối $\operatorname{Bin}(10, 0.3)$, thì $10 - Y$ có phân phối $\operatorname{Bin}(10, 0.7)$. Vậy $P(Y = 7) = \binom{10}{3} (0.7)^3 (0.3)^7 \approx 0.009$.
4. Ở đây $m = 5p$. Giá trị 0 là giá trị có khả năng nhất duy nhất khi $5p < 1$, tức là $p < \frac{1}{5}$. Với $p = \frac{1}{5}$, các giá trị 0 và 1 có khả năng như nhau.
:::

::: answer chk:bdi-mean
1. $E(X) = 50 \cdot 0.2 = 10$, $\operatorname{Var}(X) = 10 \cdot 0.8 = 8$, và $\sigma = \sqrt{8} \approx 2.83$.
2. $np = 6$ và $np(1 - p) = 4.2$, nên $1 - p = 0.7$. Khi đó $p = 0.3$ và $n = 20$.
3. Số mặt 6 có trung bình $180 \cdot \frac{1}{6} = 30$, phương sai $30 \cdot \frac{5}{6} = 25$, và $\sigma = 5$. Tỉ lệ có trung bình $\frac{1}{6}$ và độ lệch chuẩn $\frac{5}{180} = \frac{1}{36} \approx 0.028$.
4. $p(1 - p) = \frac{1}{4} - \left(p - \frac{1}{2}\right)^2$ lớn nhất khi $p = \frac{1}{2}$, và khi đó $\operatorname{Var}(X) = \frac{n}{4}$.
:::

::: answer chk:bdi-decide
1. Theo tính đối xứng, xác suất khoảng $2 \cdot 0.021 = 0.041$. Số này nhỏ hơn 0.05, nên nó cho một lý do để nghi ngờ đồng xu, nhưng ít hơn so với 16 mặt ngửa.
2. $P(X \ge 7) = \frac{120 + 45 + 10 + 1}{1024} = \frac{176}{1024} \approx 0.17$. Số này không nhỏ, nên không có lý do tốt để nghi ngờ đồng xu.
3. Mỗi giá trị riêng lẻ đều có xác suất nhỏ, kể cả trung bình: $P(X = 10) \approx 0.18$ trong 20 lần tung. Một $P(X = 16)$ nhỏ cho biết rất ít. Ta hỏi một kết quả cách trung bình ít nhất xa bằng kết quả ta đã thấy có khả năng đến mức nào.
4. $P(X \ge 4) = 1 - \sum_{k=0}^{3} \binom{20}{k} (0.05)^k (0.95)^{20-k} \approx 1 - 0.984 = 0.016$. Số này nhỏ, nên có lý do để nghi ngờ khẳng định 5%.
:::

## Bài tập

::: solution exr:bdi-which
(a) Có: $n = 10$ và $p = \frac{2}{6} = \frac{1}{3}$. (b) Không: các lá bài không được trả lại, nên các phép thử không độc lập. (c) Không: số lần ném không cố định. (d) Có: $n = 50$ và $p = 0.8$.
:::

::: solution exr:bdi-family
Số con trai có phân phối $\operatorname{Bin}(4, \frac{1}{2})$. Vậy $P(2 \text{ con trai}) = \frac{6}{16} = \frac{3}{8}$. Ba người con thuộc một giới và 1 người thuộc giới kia nghĩa là 3 con trai hoặc 1 con trai, với xác suất $\frac{4 + 4}{16} = \frac{1}{2}$. Trường hợp này có khả năng hơn.
:::

::: solution exr:bdi-shooter
$P(X = 3) = \binom{8}{3} (0.4)^3 (0.6)^5 = 56 \cdot 0.064 \cdot 0.07776 \approx 0.279$, và $P(X \ge 1) = 1 - 0.6^8 \approx 0.983$. Trung bình là $8 \cdot 0.4 = 3.2$, và độ lệch chuẩn là $\sqrt{8 \cdot 0.4 \cdot 0.6} = \sqrt{1.92} \approx 1.39$.
:::

::: solution exr:bdi-bulbs
Số bóng đèn hỏng có phân phối $\operatorname{Bin}(20, 0.03)$. $P(X = 0) = 0.97^{20} \approx 0.544$, và $P(X \le 1) = 0.97^{20} + 20 \cdot 0.03 \cdot 0.97^{19} \approx 0.544 + 0.336 = 0.880$. Số kỳ vọng là $20 \cdot 0.03 = 0.6$.
:::

::: solution exr:bdi-seven
Các xác suất là $\frac{1}{128}, \frac{7}{128}, \frac{21}{128}, \frac{35}{128}, \frac{35}{128}, \frac{21}{128}, \frac{7}{128}, \frac{1}{128}$ với $k = 0, \dots, 7$. Ở đây $m = 8 \cdot \frac{1}{2} = 4$ là một số tự nhiên, nên 3 và 4 là các giá trị có khả năng nhất, mỗi giá trị có xác suất $\frac{35}{128}$.
:::

::: solution exr:bdi-np
$np = 12$ và $np(1 - p) = 9$, nên $1 - p = \frac{3}{4}$. Khi đó $p = \frac{1}{4}$ và $n = 48$.
:::

::: solution exr:bdi-rolls
Ta cần $1 - \left(\frac{5}{6}\right)^n > 0.9$, tức là $\left(\frac{5}{6}\right)^n < 0.1$. Ta có $\left(\frac{5}{6}\right)^{12} \approx 0.112$ và $\left(\frac{5}{6}\right)^{13} \approx 0.093$. Vậy cần 13 lần gieo.
:::

::: solution exr:bdi-planes
Số hành khách đến có phân phối $\operatorname{Bin}(52, 0.9)$. Có quá nhiều người đến khi 51 hoặc 52 người đến:
$$ P(X \ge 51) = 52 \cdot 0.9^{51} \cdot 0.1 + 0.9^{52} \approx 0.0241 + 0.0042 = 0.028. $$
Số kỳ vọng là $52 \cdot 0.9 = 46.8$.
:::

::: solution exr:bdi-series
Hãy hình dung các đội chơi cả 7 trận, kể cả sau khi loạt trận đã được quyết định. Nếu A thắng 4 trận trước, thì B thắng nhiều nhất 3 trong 7 trận, nên A thắng ít nhất 4. Nếu A thắng ít nhất 4 trong 7 trận, thì B thắng nhiều nhất 3, nên B không thể đạt 4 trước. Vậy hai biến cố là một. Xác suất là $\sum_{k=4}^{7} \binom{7}{k} (0.6)^k (0.4)^{7-k} \approx 0.290 + 0.261 + 0.131 + 0.028 = 0.710$.
:::

::: solution exr:bdi-mirror
$P(Y = n - k) = \binom{n}{n-k} (1 - p)^{n-k} p^{k}$. Vì $\binom{n}{n-k} = \binom{n}{k}$ theo @thm:cmb-symmetry, số này bằng $\binom{n}{k} p^k (1 - p)^{n-k} = P(X = k)$.
:::

::: solution exr:bdi-guess
Số câu trả lời đúng có phân phối $\operatorname{Bin}(12, \frac{1}{3})$. Trung bình là 4, và độ lệch chuẩn là $\sqrt{12 \cdot \frac{1}{3} \cdot \frac{2}{3}} = \sqrt{\frac{8}{3}} \approx 1.63$. Tổng của 7 số hạng của công thức với $k = 6$ đến 12 cho $P(X \ge 6) \approx 0.178$.
:::

::: solution exr:bdi-which-p
Ở đây $m = 21p$. Theo @prop:bdi-mode, 5 là giá trị có khả năng nhất duy nhất khi $5 < 21p < 6$. Với $21p = 5$, các giá trị có khả năng nhất là 4 và 5, và với $21p = 6$, chúng là 5 và 6. Vậy 5 là một giá trị có khả năng nhất khi và chỉ khi $\frac{5}{21} \le p \le \frac{2}{7}$.
:::

::: solution exr:bdi-six-tosses
$P(X \ge 5) = \frac{6 + 1}{64} = \frac{7}{64}$, và tính cả phía bên kia là $\frac{14}{64} \approx 0.22$. Số này không nhỏ, nên ta không nghi ngờ đồng xu. Với 6 mặt ngửa, hoặc với 0 mặt ngửa, xác suất là $\frac{2}{64} \approx 0.031$, nhỏ hơn 0.05. Vậy chỉ 0 hoặc 6 mặt ngửa cho một lý do để nghi ngờ.
:::

::: hint exr:bdi-even
Khai triển $(q + p)^n$ và $(q - p)^n$ bằng @thm:bnt-binomial, rồi cộng lại.
:::

::: solution exr:bdi-even
Theo @thm:bnt-binomial, $(q + p)^n = \sum_k \binom{n}{k} p^k q^{n-k}$ và $(q - p)^n = \sum_k \binom{n}{k} (-1)^k p^k q^{n-k}$. Trong tổng của hai biểu thức, các số hạng với $k$ lẻ triệt tiêu nhau, và các số hạng với $k$ chẵn xuất hiện hai lần. Vậy $1 + (q - p)^n = 2 P(X \text{ là số chẵn})$. Với $n = 2$: $P(X \text{ là số chẵn}) = q^2 + p^2$, và $\frac{1 + (q - p)^2}{2} = \frac{(q + p)^2 + (q - p)^2}{2} = q^2 + p^2$.
:::

::: hint exr:bdi-mean-direct
Với trung bình, đưa thừa số $np$ ra ngoài tổng, và đặt $j = k - 1$.
:::

::: solution exr:bdi-mean-direct
Theo @prop:cmb-chair và @thm:bnt-binomial,
$$ \begin{aligned} E(X) &= \sum_{k=1}^{n} k \binom{n}{k} p^k q^{n-k} = np \sum_{k=1}^{n} \binom{n-1}{k-1} p^{k-1} q^{n-k} \\ &= np \sum_{j=0}^{n-1} \binom{n-1}{j} p^{j} q^{n-1-j} = np\,(p + q)^{n-1} = np. \end{aligned} $$
:::

::: hint exr:bdi-sum
$X + Y$ đếm số lần thành công trong cả $m + n$ phép thử. Với cách thứ hai, phân loại theo giá trị $j$ của $X$.
:::

::: solution exr:bdi-sum
$X + Y$ là số lần thành công trong $m + n$ phép thử Bernoulli, nên $P(X + Y = r) = \binom{m+n}{r} p^r q^{m+n-r}$. Mặt khác, $X + Y = r$ khi $X = j$ và $Y = r - j$ với một $j$ nào đó. Hai số đếm đến từ các phép thử khác nhau, nên các biến cố này độc lập, và
$$ P(X + Y = r) = \sum_{j} \binom{m}{j} p^j q^{m-j} \binom{n}{r-j} p^{r-j} q^{n-r+j} = p^r q^{m+n-r} \sum_{j} \binom{m}{j} \binom{n}{r-j}. $$
So sánh hai dạng với $0 < p < 1$, và chia cho $p^r q^{m+n-r}$. Ta được $\sum_j \binom{m}{j} \binom{n}{r-j} = \binom{m+n}{r}$, quy tắc của @exr:bnt-vandermonde.
:::

::: hint exr:bdi-points
Trong 4 ván nữa, hoặc A thắng ít nhất 2 ván hoặc B thắng ít nhất 3 ván. Hãy hình dung cả 4 ván đều được chơi, như trong @exr:bdi-series.
:::

::: solution exr:bdi-points
(a) Trong 4 ván, A thắng nhiều nhất 1 ván chỉ khi B thắng ít nhất 3 ván. Vậy sau 4 ván, một trong hai người đã thắng. (b) Như trong @exr:bdi-series, A được tiền cược khi và chỉ khi A thắng ít nhất 2 trong 4 ván. Điều này có xác suất $\frac{6 + 4 + 1}{16} = \frac{11}{16}$. Vậy A nhận $\frac{11}{16} \cdot 32 = 22$ đồng xu và B nhận 10. (c) Trò chơi kết thúc sau nhiều nhất $a + b - 1$ ván, và A thắng khi A thắng ít nhất $a$ ván trong số đó:
$$ P(\text{A thắng}) = \frac{1}{2^{a+b-1}} \sum_{k=a}^{a+b-1} \binom{a + b - 1}{k}. $$
:::

::: hint exr:bdi-how-many
Dùng (b) của @exr:rvr-chebyshev cho $\frac{X}{n}$, với $k\sigma = 0.1$, và dùng $p(1 - p) \le \frac{1}{4}$.
:::

::: solution exr:bdi-how-many
(a) $\frac{X}{n}$ có trung bình $p$ và phương sai $\sigma^2 = \frac{p(1 - p)}{n}$. Nếu $\sigma = 0$, xác suất bằng 0. Nếu không, lấy $k = \frac{0.1}{\sigma}$ trong (b) của @exr:rvr-chebyshev. Cận là $\frac{1}{k^2} = \frac{\sigma^2}{0.01} = \frac{p(1 - p)}{0.01\, n}$. Vì $p(1 - p) \le \frac{1}{4}$, cận này nhiều nhất là $\frac{25}{n}$. (b) $\frac{25}{n} \le 0.05$ khi $n \ge 500$. Vậy 500 lần tung là đủ với mỗi $p$. (c) Với $\varepsilon$ thay cho 0.1, các bước tương tự cho cận $\frac{1}{4 \varepsilon^2 n}$, cận này tiến tới 0 khi $n$ tăng.
:::
