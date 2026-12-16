---
title: "Mẫu dao động"
source: content/S22-statistics/08-sampling-distributions/02-sdi-simulation.md
source_hash: "e58ce04c"
translator: agent
reviewed_by: ""
---

Một tỉ lệ mẫu thay đổi bao nhiêu từ mẫu này sang mẫu khác? Ta có thể tìm ra bằng thực nghiệm. Ta không thể hỏi cùng một trường hết lần này đến lần khác, nhưng ta có thể để sự ngẫu nhiên làm việc đó thay ta, bằng đồng xu, con xúc xắc hay máy tính. Trong mục này, ta mô phỏng nhiều mẫu và xem tất cả các kết quả của chúng cùng một lúc.

## Một thí nghiệm với đồng xu

Một đồng xu cân đối ra mặt ngửa với xác suất $\frac12$. Vậy một lần tung đồng xu là một lần rút ngẫu nhiên từ một tổng thể mà một nửa số phần tử có tính chất “ngửa”. Hãy tung một đồng xu 10 lần và ghi lại tỉ lệ mặt ngửa. Đó là $\hat{p}$ của một mẫu với $n = 10$ và $p = 0.5$.

::: example ex:sdi-coins (Một lớp tung đồng xu)
Mỗi bạn trong 30 học sinh tung một đồng xu 10 lần và báo lại $\hat{p}$. Kết quả là những số như 0.4, 0.5, 0.7 và 0.5. Ít bạn nhận được đúng 0.5. Theo phân phối nhị thức, xác suất có 5 lần ngửa trong 10 lần tung là $\binom{10}{5} \cdot \frac{1}{2^{10}} = \frac{252}{1024} \approx 0.246$. Vậy trong một lớp 30 người, ta chờ đợi khoảng 7 bạn có $\hat{p} = 0.5$. Xác suất có từ 3 đến 7 lần ngửa là $\frac{120 + 210 + 252 + 210 + 120}{1024} = \frac{912}{1024} \approx 0.891$, nên phần lớn các kết quả nằm giữa 0.3 và 0.7.
:::

Với một con xúc xắc, một lần rút với xác suất $\frac16$ là biến cố “ra mặt sáu”, và một lần rút với xác suất $\frac12$ là biến cố “ra một số chẵn”. Hai con xúc xắc cho các xác suất $\frac{k}{36}$.

## Một mô phỏng bằng bảng tính

Với các giá trị khác của $p$ và với các mẫu lớn, một bảng tính nhanh hơn. Hàm `RAND()` cho một số ngẫu nhiên giữa 0 và 1, và mỗi số đều có khả năng như mọi số khác. Vậy `RAND() < 0.4` đúng với xác suất 0.4. Để mô phỏng ngôi trường trong ví dụ mở đầu:

1. Trong các ô A1 đến Y1, viết `=IF(RAND()<0.4,1,0)`. Mỗi ô là một học sinh của mẫu: 1 cho một học sinh đi bộ và 0 cho các học sinh khác.
2. Trong ô Z1, viết `=AVERAGE(A1:Y1)`. Đó là $\hat{p}$ của một mẫu gồm 25 học sinh.
3. Sao chép hàng đầu tiên xuống đến hàng 1000. Bây giờ bạn có 1000 mẫu.
4. Vẽ một biểu đồ tần số ghép nhóm của cột Z, và tính trung bình và độ lệch chuẩn của cột đó.

Khi bảng tính tính lại, mọi số ngẫu nhiên đều thay đổi, và biểu đồ thay đổi một chút. Tâm, độ phân tán và hình dạng của nó gần như giữ nguyên.

@fig:sdi-simulate cho thấy kết quả của một mô phỏng như vậy, với các mẫu cỡ 25 và các mẫu cỡ 100. Với các mẫu cỡ 25, trung bình của 1000 giá trị $\hat{p}$ là 0.396 và độ lệch chuẩn của chúng là 0.095. Với các mẫu cỡ 100, trung bình là 0.400 và độ lệch chuẩn là 0.049. Có ba điều nổi bật.

1. Tâm. Cả hai biểu đồ đều có tâm gần giá trị thật 0.4.
2. Độ phân tán. Biểu đồ với $n = 100$ rộng khoảng một nửa biểu đồ với $n = 25$. Mẫu lớn gấp bốn lần, và độ phân tán nhỏ đi một nửa.
3. Hình dạng. Cả hai biểu đồ đều có hình chuông, và hình dạng đều đặn hơn với $n = 100$.

::: figure fig:sdi-simulate {fig=s22-sdi-simulate width=1}
Biểu đồ tần số ghép nhóm của các tỉ lệ mẫu của 1000 mẫu mô phỏng từ một tổng thể với $p = 0.4$: (a) các mẫu cỡ 25, (b) các mẫu cỡ 100. Mỗi cột phủ một khoảng có độ rộng 0.04.
:::

## Phân phối mẫu

::: definition def:sdi-sampling-distribution (Phân phối mẫu)
Cố định một tổng thể, một cỡ $n$ và một cách lấy mẫu ngẫu nhiên. Khi đó, một thống kê được tính từ mẫu là một biến ngẫu nhiên. Phân phối xác suất của nó là **phân phối mẫu** của thống kê đó.
:::

Biểu đồ của một mô phỏng với nhiều mẫu gần với phân phối mẫu, cũng như tần số tương đối của một biến cố gần với xác suất của nó sau nhiều phép thử. Với tỉ lệ mẫu, ta không cần mô phỏng gì cả, vì ta biết chính xác phân phối: $\hat{p} = \frac{X}{n}$, và $X$ có phân phối nhị thức. Vậy $\hat{p}$ nhận giá trị $\frac{k}{n}$ với xác suất $\binom{n}{k}p^k(1 - p)^{n - k}$. Mô phỏng giúp ta nhìn thấy phân phối này, và nó cũng dùng được cho những thống kê mà phân phối khó tính.

::: example ex:sdi-small-exact (Một phân phối mẫu tính bằng tay)
Cho $p = 0.4$ và $n = 3$. Khi đó $\hat{p}$ nhận các giá trị $0, \frac13, \frac23, 1$ với các xác suất
$$ 0.6^3 = 0.216, \quad 3 \cdot 0.4 \cdot 0.6^2 = 0.432, \quad 3 \cdot 0.4^2 \cdot 0.6 = 0.288, \quad 0.4^3 = 0.064 . $$
Tổng của chúng bằng 1. Giá trị kỳ vọng của $\hat{p}$ là $\frac{0.432 + 2 \cdot 0.288 + 3 \cdot 0.064}{3} = \frac{1.2}{3} = 0.4$, chính là $p$. Không mẫu cỡ 3 nào có thể cho $\hat{p} = 0.4$, nhưng tính trung bình thì $\hat{p}$ đúng hoàn toàn.
:::

::: pitfall
Phân phối mẫu không phải là phân phối của số liệu trong một mẫu. Số liệu của một mẫu gồm 25 học sinh là một dãy 25 số 0 và 1. Phân phối mẫu nói về các giá trị của $\hat{p}$ trên tất cả các mẫu có thể có. Mỗi lần, hãy hỏi “phân phối của cái gì?”
:::

::: check chk:sdi-simulation
1. Trong một mô phỏng các mẫu cỡ 25 từ một tổng thể với $p = 0.4$, kết quả nào đáng ngạc nhiên hơn: $\hat{p} = 0.44$ hay $\hat{p} = 0.76$? Hãy dùng @fig:sdi-simulate.
2. Viết công thức cho một ô của bảng tính mô phỏng một lần gieo xúc xắc, với 1 cho mặt sáu và 0 cho các kết quả khác.
3. Cho $p = 0.5$ và $n = 2$. Hãy cho phân phối mẫu của $\hat{p}$.
:::
