---
title: Một thị trấn mười nghìn người
source: content/C23-mathematical-biology/04-sir-model/01-sirm-opening.md
source_hash: "b7d1d555"
translator: agent
reviewed_by: ""
---

Một bệnh lây nhiễm đến một thị trấn 10 000 người. Vào ngày 0 có một người ốm, và chưa ai có miễn dịch. Một người ốm có khả năng lây nhiễm trong trung bình một tuần, và trong thời gian đó gặp đủ người để lây cho 2 người khác, nếu tất cả họ đều có thể mắc bệnh. Sau khi khỏi bệnh, một người có miễn dịch vĩnh viễn. Thị trấn và bệnh của nó là do ta đặt ra. Có bao nhiêu người bị nhiễm trước khi dịch bệnh kết thúc?

## Một phỏng đoán đầu tiên

Khi mọi người đều dễ nhiễm, một ca bệnh tạo ra 2 ca mới. Khi chỉ còn tỉ phần $s$ của thị trấn có thể mắc bệnh, một ca bệnh tạo ra trung bình $2 s$ ca mới. Vậy số người ốm tăng khi $s > 1/2$ và giảm khi $s < 1/2$. Một phỏng đoán đầu tiên nói rằng dịch bệnh kết thúc khi một nửa thị trấn đã bị nhiễm, tức là sau 5 000 ca.

## Mô hình nói gì

Mô hình của chương này theo dõi ba tỉ phần của thị trấn. Tỉ phần $s(t)$ còn có thể bị nhiễm, tỉ phần $i(t)$ đang ốm và đang lây nhiễm, và tỉ phần $r(t)$ đã hồi phục. Với các tốc độ $\beta = 2/7$ và $\gamma = 1/7$ mỗi ngày, mô hình là
$$ s' = - \beta s i , \qquad i' = \beta s i - \gamma i , \qquad r' = \gamma i , $$
với $s(0) = 0.9999$, $i(0) = 0.0001$ và $r(0) = 0$. Ở đây $1/\gamma = 7$ ngày là thời gian trung bình của bệnh, và $R_0 = \beta/\gamma = 2$ là số ca mà một ca bệnh tạo ra trong một thị trấn chưa có miễn dịch, tức là [[basic-reproduction-number|số sinh sản cơ bản]]. @sec:sirm-final-size cho lý do của các phương trình này. Các số dưới đây lấy từ một nghiệm số bằng phương pháp Runge-Kutta.

| Ngày | 0 | 20 | 40 | 60 | 80 | 100 | 120 | 150 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s$ | 0.9999 | 0.9966 | 0.9444 | 0.5818 | 0.2781 | 0.2165 | 0.2056 | 0.2033 |
| $i$ | 0.0001 | 0.0017 | 0.0270 | 0.1474 | 0.0820 | 0.0184 | 0.0035 | 0.0003 |

@fig:sirm-town cho thấy ba tỉ phần. Trong một thời gian dài, gần như không có gì xảy ra. Sau đó, trong khoảng bảy tuần, phần lớn thị trấn bị ốm. Tỉ phần $s$ dần tới $s_\infty = 0.20315$, nên cuối cùng khoảng 7 968 người bị nhiễm. @thm:sirm-final-size chỉ ra rằng $s_\infty$ là nghiệm của một phương trình không chứa thời gian. Vào ngày 63.5, số người ốm đạt đỉnh, khoảng 1 535 người ốm cùng một lúc.

::: figure fig:sirm-town {fig=c23-sirm-town width=0.7}
Thị trấn đặt ra với $R_0 = 2$ và $1/\gamma = 7$ ngày. Các tỉ phần $s$ (dễ nhiễm), $i$ (đang ốm) và $r$ (đã hồi phục) theo thời gian tính bằng ngày. Đường nét đứt là $s = 1/2$. Đường cong $i$ đạt đỉnh tại thời điểm $s$ cắt qua đường này.
:::

## Vì sao dịch bệnh vượt qua một nửa

Phỏng đoán đầu tiên đúng về điểm đổi chiều. Tại đỉnh của $i$ ta có $i' = 0$, nên $\beta s = \gamma$ và $s = 1/2$. Vào lúc đó, một nửa thị trấn đã bị nhiễm. Nhưng dịch bệnh không dừng ở đó. Khoảng 1 535 người đang ốm vào ngày 63.5, và mỗi người trong số họ vẫn lây cho trung bình một người trong khi $s$ còn gần $1/2$. Số người ốm giảm chậm, và cho tới khi nó về 0, sự lây nhiễm còn tiếp diễn. Sau đỉnh, $s$ giảm từ $0.5$ xuống $0.2032$, nên khoảng 2 968 người nữa bị nhiễm. Phần vượt quá ngưỡng này là sự vượt ngưỡng, mà @sec:sirm-final-size định nghĩa.

Mức $s = 1/2$ còn có một ý nghĩa thứ hai. Giả sử rằng trước ngày 0, một nửa thị trấn đã được tạo miễn dịch. Khi đó một ca bệnh tạo ra trung bình $2 \cdot 1/2 = 1$ ca mới, và bệnh không thể tăng lên. @sec:sirm-heterogeneity gọi số $1 - 1/R_0$ là ngưỡng miễn dịch cộng đồng. Một dịch bệnh vượt qua ngưỡng này và kết thúc cao hơn nó nhiều, tại $1 - s_\infty = 0.797$.

Chương này trả lời các câu hỏi mà thị trấn đặt ra.

- Quy mô cuối cùng chỉ là một tính chất của số $R_0$, hay nó phụ thuộc vào phân phối của thời gian mắc bệnh? @sec:sirm-final-size và @sec:sirm-kermack-mckendrick chỉ ra rằng nó chỉ phụ thuộc vào con số đó.
- Tốc độ tăng trưởng lúc đầu có thể đo được trong các tuần đầu tiên. Nó cho $R_0$ như thế nào? @sec:sirm-growth-rate chỉ ra rằng câu trả lời phụ thuộc vào phân phối của thời gian giữa hai ca bệnh.
- Điều gì xảy ra khi các lần sinh đem tới những người dễ nhiễm mới? @sec:sirm-endemic chỉ ra rằng khi đó bệnh ổn định ở một mức cố định.
- Các nhóm có kiểu tiếp xúc khác nhau, hoặc những người có nguy cơ khác nhau, làm đổi các câu trả lời như thế nào? @sec:sirm-next-generation, @sec:sirm-groups và @sec:sirm-heterogeneity chỉ ra điều này.

::: pitfall pit:sirm-turn-not-end (Điểm đổi chiều không phải là điểm kết thúc)
Mức $s = 1/R_0$ là điểm mà tại đó số người ốm ngừng tăng. Nó không phải là điểm mà tại đó sự lây nhiễm dừng lại. Một can thiệp giữ bệnh ở gần mức này rồi chấm dứt sẽ để một sự vượt ngưỡng mới xảy ra tiếp theo.
:::

::: check chk:sirm-opening
1. Lấy thị trấn với $R_0 = 3$. Tại giá trị nào của $s$ thì $i$ đạt đỉnh?
2. Trong bảng, $s$ giảm $0.3626$ từ ngày 40 đến ngày 60. Dùng $s' = -\beta s i$ để giải thích vì sao lúc đó nó giảm nhanh hơn nhiều so với từ ngày 0 đến ngày 20.
3. Trong thị trấn, tỉ phần nào của mọi ca lây nhiễm xảy ra sau đỉnh?
:::
