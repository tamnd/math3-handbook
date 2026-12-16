---
title: "Bài tập"
source: content/S21-counting-and-probability/10-bayes-rule/exercises.md
source_hash: "8ac2c332"
translator: agent
reviewed_by: ""
---

::: exercise exr:bay-table {level=1}
Một bệnh có tỉ lệ nền 2%. Một xét nghiệm cho bệnh này có độ nhạy 95% và độ đặc hiệu 90%. Lập bảng của 10 000 người, và tìm $P(I \mid T)$ và $P(I \mid T^{c})$.
:::

::: exercise exr:bay-formula {level=1}
$P(A) = 0.3$, $P(B \mid A) = 0.6$ và $P(B \mid A^{c}) = 0.2$. Tìm $P(B)$, $P(A \mid B)$ và $P(A \mid B^{c})$.
:::

::: exercise exr:bay-words {level=1}
Một bản báo cáo viết: “Xét nghiệm sàng lọc phát hiện được 85% số ca ung thư. Trong những người không bị ung thư, 92% nhận được kết quả bình thường. Khoảng 3 trong 1000 người được sàng lọc bị ung thư.” Hãy gọi tên độ nhạy, độ đặc hiệu và tỉ lệ nền. Sau đó tìm xác suất bị ung thư sau một kết quả dương tính.
:::

::: exercise exr:bay-odds-convert {level=1}
Đổi các xác suất $\frac{1}{2}$, $\frac{3}{4}$ và $0.01$ thành tỉ số cược. Đổi các tỉ số cược 1 so với 4 và 5 so với 2 thành xác suất.
:::

::: exercise exr:bay-bags {level=1}
Túi A có 3 viên bi đỏ và 2 viên bi xanh, và túi B có 1 viên bi đỏ và 4 viên bi xanh. Một đồng xu cân đối chọn túi, và một viên bi được lấy ngẫu nhiên từ túi đó. Viên bi màu đỏ. Tìm xác suất nó được lấy từ túi A.
:::

::: exercise exr:bay-forecast {level=1}
Ở một thị trấn, trời mưa vào 20% số ngày. Bản dự báo thời tiết nói “mưa” vào 90% số ngày có mưa và vào 10% số ngày không mưa. Hôm nay bản dự báo nói “mưa”. Tìm xác suất trời mưa.
:::

::: exercise exr:bay-machines {level=2}
Ba máy làm ra 25%, 35% và 40% số đinh vít trong một nhà máy. Trong số đinh vít của chúng, 5%, 4% và 2% bị lỗi. Một chiếc đinh vít bị lỗi. Tìm xác suất mỗi máy đã làm ra nó.
:::

::: exercise exr:bay-clinic {level=2}
Dùng xét nghiệm có độ nhạy 90% và độ đặc hiệu 95%. (a) Trong một nhóm có tỉ lệ nền 1%, bao nhiêu người trong 10 000 người có kết quả âm tính nhưng có bệnh? (b) Ở một phòng khám, tỉ lệ nền là 30%. Tìm $P(I \mid T)$ và $P(I \mid T^{c})$ ở đó.
:::

::: exercise exr:bay-rare {level=2}
Một bệnh xảy ra ở 1 người trong 10 000 người. Một xét nghiệm có độ nhạy 99% và độ đặc hiệu 99%. Chứng minh rằng xác suất có bệnh sau một kết quả dương tính bằng đúng $\frac{1}{102}$.
:::

::: exercise exr:bay-taxi {level=2}
Ở một thành phố, 85% số xe taxi màu xanh lá và 15% màu xanh dương. Một chiếc taxi đâm vào một ô tô vào ban đêm. Một nhân chứng nói rằng chiếc taxi màu xanh dương. Trong các lần kiểm tra vào ban đêm, nhân chứng gọi đúng màu trong 80% số lần. Tìm xác suất chiếc taxi màu xanh dương.
:::

::: exercise exr:bay-what-specificity {level=2}
Tỉ lệ nền là 1%. (a) Chứng minh rằng với độ đặc hiệu 95%, không có độ nhạy nào cho $P(I \mid T) \ge \frac{1}{2}$. (b) Với độ nhạy 90%, độ đặc hiệu nào cho $P(I \mid T) \ge \frac{1}{2}$?
:::

::: exercise exr:bay-plus-minus {level=2}
Một xét nghiệm có độ nhạy 80% và độ đặc hiệu 90%, và tỉ lệ nền là 5%. Một người có kết quả thứ nhất dương tính và kết quả thứ hai âm tính, và hai kết quả là độc lập đối với mỗi người có bệnh và đối với mỗi người khỏe mạnh. Dùng tỉ số cược để tìm xác suất có bệnh.
:::

::: exercise exr:bay-four-doors {level=2}
Một trò chơi có bốn cánh cửa, với một chiếc ô tô sau một cửa và những con dê sau các cửa còn lại. Bạn chọn cửa 1. Người dẫn chương trình biết ô tô ở đâu, và anh ấy mở hai trong các cửa còn lại, luôn là cửa có dê phía sau. Sau đó anh ấy cho bạn đổi sang cánh cửa đóng còn lại. Tìm xác suất bạn thắng ô tô nếu bạn đổi.
:::

::: exercise exr:bay-raise {level=3}
Cho $A_1, \dots, A_k$ là một phân hoạch với $P(A_i) > 0$ với mọi $i$, và cho $P(B) > 0$. (a) Chứng minh rằng $k$ đáp số của @thm:bay-general có tổng bằng 1. (b) Chứng minh rằng $P(A_j \mid B) > P(A_j)$ đúng khi và chỉ khi $P(B \mid A_j) > P(B)$.
:::

::: exercise exr:bay-order {level=3}
Hai xét nghiệm có tỉ số khả năng $L_1$ và $L_2$ cho một kết quả dương tính, và các kết quả của chúng là độc lập đối với mỗi người có bệnh và đối với mỗi người khỏe mạnh. Chứng minh rằng hai kết quả dương tính cho cùng một xác suất có bệnh theo thứ tự nào cũng vậy. Sau đó chứng minh rằng cặp kết quả có tỉ số khả năng $L_1 L_2$.
:::

::: exercise exr:bay-random-host {level=3}
Trong trò chơi ba cánh cửa, người dẫn chương trình không biết ô tô ở đâu. Bạn chọn cửa 1, và anh ấy mở cửa 2 hoặc cửa 3 một cách ngẫu nhiên. Gọi $G$ là biến cố “anh ấy mở cửa 3 và có một con dê sau cửa đó”. Tìm $P(G \mid C_i)$ với $i = 1, 2, 3$, và chứng minh rằng $P(C_1 \mid G) = P(C_2 \mid G) = \frac{1}{2}$.
:::

::: exercise exr:bay-blood {level=3}
Trong @pit:cnd-prosecutor, một thành phố có 200 000 người, và đúng một người trong số họ đã để lại vết máu. Mỗi người khác có nhóm máu đó với xác suất $\frac{1}{1000}$, một cách độc lập. Cảnh sát chọn một người đàn ông chỉ vì ông có nhóm máu đó. Giải thích tại sao xác suất ông đã để lại vết máu là khoảng $\frac{1}{201}$.
:::

::: exercise exr:bay-many-tests {level=4}
Dùng xét nghiệm có độ nhạy 90% và độ đặc hiệu 95%, và tỉ lệ nền 1%. Các kết quả là độc lập đối với mỗi người có bệnh và đối với mỗi người khỏe mạnh. (a) Tìm số nhỏ nhất các kết quả dương tính làm cho xác suất có bệnh ít nhất là 0.999. (b) Cho một xét nghiệm có tỉ số khả năng $L > 1$ cho một kết quả dương tính. Chứng minh rằng sau $n$ kết quả dương tính, xác suất có bệnh dần tới 1 khi $n$ tăng. (c) Một người có $k$ kết quả dương tính và $m$ kết quả âm tính. Viết tỉ số cược có bệnh theo hai tỉ số khả năng.
:::

## Cùng trao đổi

1. Một thành phố dự định xét nghiệm mọi người lớn cho một bệnh hiếm. Một bác sĩ nói rằng tốt hơn là chỉ xét nghiệm những người có dấu hiệu của bệnh. Dùng tỉ lệ nền để giải thích quan điểm của bác sĩ. Việc sàng lọc mọi người vẫn có thể mang lại điều gì?
2. Một quảng cáo nói: “Xét nghiệm của chúng tôi chính xác 99%.” Bạn phải hỏi điều gì trước khi tin rằng một kết quả dương tính có nghĩa là 99%?
3. Ở một phiên tòa, một chuyên gia nói rằng khả năng máu trùng khớp do ngẫu nhiên là 1 trên một triệu. Tòa còn cần biết điều gì nữa trước khi có thể nói khả năng bị cáo có tội là bao nhiêu?
4. Dự án. Chơi trò chơi ba cánh cửa 30 lần với một người bạn làm người dẫn chương trình, dùng ba lá bài làm các cánh cửa. Trong 15 ván, giữ lựa chọn đầu tiên của bạn, và trong 15 ván, đổi. Đếm số lần thắng. Gộp kết quả của bạn với kết quả của cả lớp, và so sánh các tỉ lệ với $\frac{1}{3}$ và $\frac{2}{3}$.
