---
title: Lời giải
source: content/S13-data-and-chance/06-samples/solutions.md
source_hash: "c87c082f"
translator: agent
reviewed_by: ""
---

::: answer chk:smp-population
1. Tổng thể là 5000 bóng đèn làm ra trong ngày hôm đó. Mẫu là 50 bóng đèn được kiểm tra.
2. Một bóng đèn đã cháy thì không bán được. Nếu nhà máy kiểm tra mọi bóng đèn, sẽ không còn bóng nào để bán.
3. Ước lượng là $\dfrac{12}{50} \times 800 = 192$ học sinh.
4. Trường có ít nhất 12 và nhiều nhất $800 - 50 + 12 = 762$ học sinh đeo kính.
:::

::: answer chk:smp-bias
1. Có. Những học sinh ở bến xe buýt đều đi xe buýt, nên mẫu cho quá nhiều học sinh đi xe buýt.
2. Chỉ những độc giả tự chọn trả lời mới có trong mẫu. Đó là những độc giả vào trang web và quan tâm đến nó, và nhiều người trong số họ thích nó. Vì vậy câu trả lời có khả năng quá cao.
3. Số trung bình cộng là $(20 \times 8 + 30 \times 9) \div 50 = 430 \div 50 = 8.6$ giờ.
4. Thêm nhiều học sinh ở thư viện là thêm nhiều học sinh cùng một kiểu. Cách chọn vẫn bị lệch, nên ước lượng vẫn quá cao.
:::

::: answer chk:smp-random
1. Viết 30 tên lên 30 tấm thẻ giống nhau, bỏ vào một cái hộp và trộn kỹ. Bốc 5 thẻ mà không nhìn.
2. Hàng thứ ba cho 341, 776, 519, 602 và 088. Bỏ qua 776 và 602, vì chúng quá lớn. Mẫu là các học sinh 341, 519 và 088.
3. Ước lượng là $\dfrac{9}{50} \times 1200 = 216$ học sinh chơi cờ vua.
4. Không. Hai học sinh đứng cạnh nhau trong danh sách cách nhau 1 vị trí, còn các tên Leo chọn cách nhau 10 vị trí. Vì vậy một số nhóm học sinh không bao giờ được chọn cùng nhau, và đó không phải một mẫu ngẫu nhiên theo định nghĩa của chúng ta.
:::

::: answer chk:smp-vary
1. Không. Các mẫu ngẫu nhiên khác nhau có những phần tử khác nhau, nên số trung bình cộng của chúng khác nhau. Đây là sự dao động của mẫu.
2. Số trung bình cộng của các mẫu gồm 4 học sinh trải trên $145 - 30 = 115$ phút, và của các mẫu gồm 16 học sinh trải trên $85 - 50 = 35$ phút.
3. Số trung bình cộng nhỏ nhất là $(1 + 2) \div 2 = 1.5$, và lớn nhất là $(4 + 5) \div 2 = 4.5$.
4. Không. Một mẫu gồm cả 600 học sinh là một cuộc điều tra toàn bộ, và theo phần 3 của @prop:smp-narrow, số trung bình cộng của nó là số trung bình cộng của tổng thể.
:::

::: solution exr:smp-name
1. Tổng thể là 500 bệnh nhân của phòng khám, và mẫu là 20 bệnh nhân được xét nghiệm.
2. Tổng thể là tất cả khách hàng của cửa hàng, và mẫu là 100 khách hàng được hỏi.
3. Tổng thể là 32 bài văn của lớp, và mẫu là 5 bài văn được đọc.
:::

::: solution exr:smp-census
1. Điều tra toàn bộ. Lớp nhỏ, và đo 28 học sinh chỉ mất vài phút.
2. Một mẫu. Kiểm tra một viên pin cho đến khi hết điện là dùng hết nó, nên điều tra toàn bộ sẽ không còn gì để bán.
3. Một mẫu. Hỏi 90 triệu người mất quá nhiều thời gian và tốn quá nhiều tiền.
:::

::: solution exr:smp-scale
Ước lượng là $\dfrac{14}{60} \times 900 = 210$ học sinh.
:::

::: solution exr:smp-bounds
Theo @prop:smp-sure, trường có ít nhất 14 và nhiều nhất $900 - 60 + 14 = 854$ học sinh nuôi mèo. Ước lượng 210 nằm giữa các giới hạn này, đúng như @prop:smp-estimate cho biết.
:::

::: solution exr:smp-which-biased
1. Bị lệch. Các thành viên câu lạc bộ bóng đá có khả năng chọn bóng đá.
2. Không bị lệch. Đây là một mẫu ngẫu nhiên.
3. Bị lệch. Những học sinh ở bể bơi sau giờ học có khả năng chọn bơi lội.
:::

::: solution exr:smp-digits-two
Hàng thứ hai cho 004, 858, 127, 940, 573, 699 và 238. Bỏ qua 858, 940 và 699, vì chúng quá lớn. Mẫu là các học sinh 004, 127, 573 và 238.
:::

::: solution exr:smp-mean-est
Tổng là $12 + 5 + 20 + 8 + 15 + 10 + 25 + 9 = 104$, và số trung bình cộng của mẫu là $104 \div 8 = 13$ phút. Ước lượng thời gian trung bình của cả trường là khoảng 13 phút.
:::

::: solution exr:smp-parts-mean
Theo @prop:smp-parts, số trung bình cộng là $(240 \times 145 + 160 \times 158) \div 400 = (34800 + 25280) \div 400 = 60080 \div 400 = 150.2$ cm. Nó nằm giữa 145 và 158, và gần 145 hơn, vì khối 6 và khối 7 có nhiều học sinh hơn.
:::

::: solution exr:smp-direction
1. Quá cao. Những người ở nhà thi đấu chơi thể thao nhiều hơn phần lớn mọi người.
2. Quá thấp. Nhiều người lớn đi làm không ở nhà vào 11 giờ sáng một ngày trong tuần, nên những người trả lời làm việc ít giờ hơn phần lớn mọi người.
3. Quá cao. Những học sinh ăn bữa trưa mỗi ngày có khả năng thích nó.
:::

::: solution exr:smp-website
Không. Các độc giả tự chọn bỏ phiếu, và họ là độc giả của trang web này, không phải tất cả người dân thị trấn. Những người muốn có bể bơi có khả năng chịu khó bỏ phiếu hơn. Mẫu bị lệch, và 90% có khả năng quá cao. 1000 phiếu không giúp được gì, vì một mẫu bị lệch lớn hơn vẫn bị lệch.
:::

::: solution exr:smp-plan
Bước 1. Lấy danh sách 450 học sinh và đánh số từ 001 đến 450.

Bước 2. Bắt đầu ở bất kỳ chỗ nào trong một bảng chữ số ngẫu nhiên và đọc mỗi lần ba chữ số.

Bước 3. Giữ một số khi nó nằm từ 001 đến 450 và chưa xuất hiện trước đó. Bỏ qua 000, các số lớn hơn 450 và các số lặp lại.

Bước 4. Dừng lại khi đã giữ được 30 số. Những học sinh mang các số này là mẫu.
:::

::: solution exr:smp-two-estimates
Mẫu thứ nhất cho $\dfrac{8}{50} \times 1000 = 160$, và mẫu thứ hai cho $\dfrac{13}{50} \times 1000 = 260$. Không mẫu nào sai cả. Chúng khác nhau do sự dao động của mẫu. Gộp lại, hai mẫu có 21 học sinh thuận tay trái trong 100 học sinh, nên một ước lượng tốt hơn là $\dfrac{21}{100} \times 1000 = 210$. Nếu một học sinh có mặt trong cả hai mẫu, bạn ấy bị đếm hai lần, nhưng ước lượng vẫn hợp lý.
:::

::: solution exr:smp-narrow-small
Các giá trị đã được sắp xếp theo thứ tự, và tổng của chúng là 40.

| $n$ | $L_n$ | $H_n$ |
|---|---|---|
| 1 | 4 | 13 |
| 2 | $(4 + 6) \div 2 = 5$ | $(10 + 13) \div 2 = 11.5$ |
| 3 | $17 \div 3 \approx 5.67$ | $30 \div 3 = 10$ |
| 4 | $27 \div 4 = 6.75$ | $36 \div 4 = 9$ |
| 5 | 8 | 8 |

Mỗi $L_n$ không lớn hơn số tiếp theo, và mỗi $H_n$ không nhỏ hơn số tiếp theo. Vậy các khoảng hẹp dần, và với $n = 5$, cả hai đầu mút đều bằng số trung bình cộng của tổng thể, 8.
:::

::: solution exr:smp-all-pairs
1. Các mẫu gồm 2 phần tử là 2, 4 có số trung bình cộng 3; 2, 6 có 4; 2, 8 có 5; 4, 6 có 5; 4, 8 có 6; và 6, 8 có 7. Số trung bình cộng của 6 số trung bình cộng này là $30 \div 6 = 5$, bằng số trung bình cộng của tổng thể.
2. Các mẫu gồm 3 phần tử là 2, 4, 6 có số trung bình cộng 4; 2, 4, 8 có $14 \div 3 \approx 4.67$; 2, 6, 8 có $16 \div 3 \approx 5.33$; và 4, 6, 8 có 6.
3. Số trung bình cộng của các mẫu gồm 2 phần tử đi từ 3 đến 7, khoảng biến thiên là 4. Số trung bình cộng của các mẫu gồm 3 phần tử đi từ 4 đến 6, khoảng biến thiên là 2. Số trung bình cộng của các mẫu gồm 3 phần tử dao động ít hơn.
:::

::: solution exr:smp-station
Những người ở nhà ga có khả năng đi tàu hỏa nhiều hơn những người lao động khác của thị trấn. Mẫu bị lệch, nên ước lượng 15000 có khả năng quá cao. Ngoài ra, một số người ở nhà ga có thể không phải người lao động của thị trấn.
:::

::: solution exr:smp-median
Tổng là $0 + 20 + 30 + 45 + 60 + 60 + 90 + 120 + 240 = 665$, nên số trung bình cộng là $665 \div 9 \approx 73.9$ phút. Số trung vị là giá trị thứ năm, 60 phút. Nếu 240 đổi thành 120, số trung bình cộng sẽ giảm xuống $545 \div 9 \approx 60.6$, nhưng số trung vị vẫn là 60. Số trung vị ít bị giá trị 240 làm thay đổi hơn.
:::

::: solution exr:smp-size
Bạn ấy nên hỏi 50 học sinh. Số trung bình cộng của các mẫu ngẫu nhiên lớn hơn dao động ít hơn, như trong @fig:smp-means, nên ước lượng của bạn ấy có khả năng gần sự thật hơn. Mẫu lớn hơn khiến bạn ấy tốn nhiều thời gian hơn, gấp năm lần số câu hỏi phải hỏi và số câu trả lời phải đếm.
:::

::: hint exr:smp-three-parts
Tìm tổng các giá trị của mỗi phần. Để có giới hạn, hãy thay mỗi số $m_1$, $m_2$ và $m_3$ bằng số nhỏ nhất trong chúng, rồi bằng số lớn nhất, như trong chứng minh của @prop:smp-parts.
:::

::: solution exr:smp-three-parts
Tổng của ba phần là $N_1 \times m_1$, $N_2 \times m_2$ và $N_3 \times m_3$, và tổng thể có $N_1 + N_2 + N_3$ phần tử. Vậy số trung bình cộng của nó là
$$
m = \frac{N_1 \times m_1 + N_2 \times m_2 + N_3 \times m_3}{N_1 + N_2 + N_3}.
$$
Gọi $s$ là số nhỏ nhất và $l$ là số lớn nhất trong các số $m_1$, $m_2$ và $m_3$. Mỗi $N_i \times m_i$ không nhỏ hơn $N_i \times s$ và không lớn hơn $N_i \times l$. Cộng lại, tử số của phân số không nhỏ hơn $(N_1 + N_2 + N_3) \times s$ và không lớn hơn $(N_1 + N_2 + N_3) \times l$. Chia cho $N_1 + N_2 + N_3$ ta được $s \leq m \leq l$.
:::

::: hint exr:smp-estimate-edge
Hãy xem các hiệu $\dfrac{a}{n} \times N - a$ và $(N - n + a) - \dfrac{a}{n} \times N$ trong chứng minh của @prop:smp-estimate. Khi nào một tích bằng 0?
:::

::: solution exr:smp-estimate-edge
Thứ nhất, $\dfrac{a}{n} \times N - a = \dfrac{a}{n} \times (N - n)$. Hiệu này bằng 0 khi $a = 0$ hoặc $N = n$, và chỉ khi đó. Vậy ước lượng bằng $a$ khi không có phần tử nào của mẫu có tính chất đó, hoặc khi mẫu là cả tổng thể.

Thứ hai, theo chứng minh của @prop:smp-estimate, $(N - n + a) - \dfrac{a}{n} \times N = (N - n) \times \left(1 - \dfrac{a}{n}\right)$. Hiệu này bằng 0 khi $N = n$ hoặc $a = n$, và chỉ khi đó. Vậy ước lượng bằng $N - n + a$ khi mọi phần tử của mẫu đều có tính chất đó, hoặc khi mẫu là cả tổng thể.
:::

::: hint exr:smp-pairs
Hãy đếm số mẫu gồm 2 phần tử. Sau đó đếm xem mỗi giá trị xuất hiện trong bao nhiêu mẫu, và cộng tất cả các số trung bình cộng của mẫu.
:::

::: solution exr:smp-pairs
Gọi các giá trị là $x_1, \dots, x_N$ với $N \geq 2$. Một mẫu gồm 2 phần tử là một cách chọn 2 trong $N$ phần tử, nên có $N \times (N - 1) \div 2$ mẫu. Mỗi phần tử được ghép cặp với mỗi phần tử trong $N - 1$ phần tử còn lại, nên nó xuất hiện trong $N - 1$ mẫu. Mẫu gồm $x_i$ và $x_j$ có số trung bình cộng $(x_i + x_j) \div 2$. Cộng số trung bình cộng của mọi mẫu, mỗi giá trị xuất hiện $N - 1$ lần, nên tổng các số trung bình cộng là $(N - 1) \times S \div 2$. Chia cho số mẫu ta được
$$
\frac{(N - 1) \times S \div 2}{N \times (N - 1) \div 2} = \frac{S}{N}.
$$
:::
