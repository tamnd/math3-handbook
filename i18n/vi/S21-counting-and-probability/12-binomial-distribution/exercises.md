---
title: "Bài tập"
source: content/S21-counting-and-probability/12-binomial-distribution/exercises.md
source_hash: "651fb247"
translator: agent
reviewed_by: ""
---

::: exercise exr:bdi-which {level=1}
Trường hợp nào dưới đây là $n$ phép thử Bernoulli với một $n$ cố định? Cho biết $n$ và $p$ khi đúng là như vậy. (a) Gieo một con xúc xắc 10 lần, và một số lớn hơn 4 là thành công. (b) Chia năm lá bài từ một cỗ bài, và một lá bích là thành công. (c) Một cầu thủ ném phạt cho đến lần trượt đầu tiên. (d) Mỗi hạt trong 50 hạt giống lấy từ một túi hạt giống lớn nảy mầm với xác suất 0.8, một cách độc lập, và một hạt nảy mầm là thành công.
:::

::: exercise exr:bdi-family {level=1}
Một gia đình có 4 người con. Giả sử mỗi người con là con trai với xác suất $\frac{1}{2}$, một cách độc lập. Tìm xác suất có 2 con trai và 2 con gái. Tìm xác suất một giới có 3 người con và giới kia có 1 người. Trường hợp nào có khả năng hơn?
:::

::: exercise exr:bdi-shooter {level=1}
Một cầu thủ ghi bàn sau mỗi cú sút với xác suất 0.4, một cách độc lập, và sút 8 lần. Tìm xác suất ghi đúng 3 bàn và xác suất ghi ít nhất 1 bàn. Tìm trung bình và độ lệch chuẩn của số bàn thắng.
:::

::: exercise exr:bdi-bulbs {level=1}
Một nhà máy làm bóng đèn, và 3% số bóng đèn bị hỏng. Một hộp chứa 20 bóng đèn. Tìm xác suất không có bóng đèn nào trong hộp bị hỏng, và xác suất có nhiều nhất 1 bóng đèn bị hỏng. Tìm số bóng đèn hỏng kỳ vọng trong một hộp.
:::

::: exercise exr:bdi-seven {level=1}
Lập bảng của $\operatorname{Bin}(7, \frac{1}{2})$. Tìm các giá trị có khả năng nhất của nó bằng @prop:bdi-mode, và kiểm tra chúng trong bảng.
:::

::: exercise exr:bdi-np {level=1}
Một biến ngẫu nhiên có phân phối nhị thức với trung bình 12 và độ lệch chuẩn 3. Tìm $n$ và $p$.
:::

::: exercise exr:bdi-rolls {level=2}
Bạn phải gieo một con xúc xắc bao nhiêu lần để xác suất có ít nhất một mặt 6 lớn hơn 0.9?
:::

::: exercise exr:bdi-planes {level=2}
Một máy bay có 50 ghế. Hãng hàng không bán 52 vé, vì mỗi hành khách đến chuyến bay với xác suất 0.9, một cách độc lập. Tìm xác suất số hành khách đến nhiều hơn số ghế. Tìm số hành khách đến kỳ vọng.
:::

::: exercise exr:bdi-series {level=2}
Hai đội chơi một loạt trận, và đội đầu tiên thắng 4 trận thì thắng cả loạt. Đội A thắng mỗi trận với xác suất 0.6, một cách độc lập. Giải thích tại sao xác suất A thắng cả loạt bằng xác suất A thắng ít nhất 4 trong 7 trận, nếu cả 7 trận đều được chơi. Tìm xác suất này.
:::

::: exercise exr:bdi-mirror {level=2}
Cho $X$ có phân phối $\operatorname{Bin}(n, p)$, và $Y$ có phân phối $\operatorname{Bin}(n, 1 - p)$. Chứng minh bằng công thức của @thm:bdi-formula rằng $P(X = k) = P(Y = n - k)$ với mỗi $k$.
:::

::: exercise exr:bdi-guess {level=2}
Một bài kiểm tra có 12 câu hỏi, và mỗi câu hỏi có 3 lựa chọn. Một học sinh đoán mỗi câu trả lời. Tìm số câu trả lời đúng kỳ vọng và độ lệch chuẩn của nó. Tìm xác suất có ít nhất 6 câu trả lời đúng.
:::

::: exercise exr:bdi-which-p {level=2}
Cho $X$ có phân phối $\operatorname{Bin}(20, p)$. Với những giá trị nào của $p$ thì 5 là một giá trị có khả năng nhất của $X$?
:::

::: exercise exr:bdi-six-tosses {level=2}
Một đồng xu cho 5 mặt ngửa trong 6 lần tung. Tìm xác suất của một kết quả cách 3 ít nhất xa bằng vậy theo một trong hai chiều, với một đồng xu cân đối. Bạn có nghi ngờ đồng xu không? Bao nhiêu mặt ngửa trong 6 lần tung sẽ làm bạn nghi ngờ nó?
:::

::: exercise exr:bdi-even {level=3}
Cho $X$ có phân phối $\operatorname{Bin}(n, p)$, và $q = 1 - p$. Chứng minh rằng
$$ P(X \text{ là số chẵn}) = \frac{1 + (q - p)^n}{2}. $$
Kiểm tra quy tắc với $n = 2$.
:::

::: exercise exr:bdi-mean-direct {level=3}
Dùng quy tắc $k \binom{n}{k} = n \binom{n-1}{k-1}$ của @prop:cmb-chair và @thm:bnt-binomial để chứng minh $E(X) = np$ cho phân phối $\operatorname{Bin}(n, p)$ từ định nghĩa của giá trị kỳ vọng.
:::

::: exercise exr:bdi-sum {level=3}
Cho $X$ là số lần thành công trong $m$ phép thử đầu tiên của $m + n$ phép thử Bernoulli, và $Y$ là số lần thành công trong $n$ phép thử cuối cùng của chúng. Giải thích tại sao $X + Y$ có phân phối $\operatorname{Bin}(m + n, p)$. So sánh hai cách tìm $P(X + Y = k)$, và suy ra quy tắc của @exr:bnt-vandermonde.
:::

::: exercise exr:bdi-points {level=4}
Hai người chơi một trò chơi gồm nhiều ván, và mỗi người thắng mỗi ván với xác suất $\frac{1}{2}$. Người đầu tiên thắng một số ván cố định thì được tiền cược. Trò chơi dừng lại khi người chơi A cần thắng thêm 2 ván và người chơi B cần thắng thêm 3 ván. (a) Giải thích tại sao trò chơi kết thúc sau nhiều nhất 4 ván nữa. (b) Tìm xác suất A thắng, và chia tiền cược 32 đồng xu một cách công bằng. (c) Tìm một công thức cho xác suất A thắng khi A cần thắng thêm $a$ ván và B cần thắng thêm $b$ ván.
:::

::: exercise exr:bdi-how-many {level=4}
Cho $X$ là số mặt ngửa trong $n$ lần tung một đồng xu có xác suất ra mặt ngửa là $p$. (a) Dùng @exr:rvr-chebyshev để chứng minh rằng
$$ P\left(\left|\frac{X}{n} - p\right| \ge 0.1\right) \le \frac{p(1 - p)}{0.01\, n} \le \frac{25}{n}. $$
(b) Bao nhiêu lần tung làm xác suất này nhiều nhất là 0.05, với mỗi $p$? (c) Giải thích tại sao, với mỗi $\varepsilon > 0$, xác suất để $\frac{X}{n}$ khác $p$ ít nhất $\varepsilon$ tiến tới 0 khi $n$ tăng.
:::

## Cùng trao đổi

1. Một dự báo nói “70% khả năng có mưa” cho mỗi ngày trong 10 ngày tới. Số ngày mưa có phải là một biến ngẫu nhiên nhị thức không? Thảo luận ba điều kiện của @sec:bdi-trials.
2. Số mặt ngửa có khả năng nhất trong 100 lần tung chỉ có xác suất 0.08. Làm sao một giá trị có thể là giá trị có khả năng nhất mà vẫn ít có khả năng xảy ra?
3. Sau 16 mặt ngửa trong 20 lần tung, một người bạn nói “xác suất để đồng xu cân đối là 0.012”. Câu này sai ở đâu?
4. Dự án. Mỗi học sinh tung một đồng xu 20 lần và ghi lại số mặt ngửa. Thu thập các số của cả lớp vào một biểu đồ cột, và so sánh nó với @fig:bdi-tail. Tìm trung bình và độ lệch chuẩn của các số đó, và so sánh chúng với 10 và $\sqrt{5} \approx 2.24$. Phần nào của các số nằm trong khoảng từ 8 đến 12? Phân phối nhị thức cho khoảng 0.74.
