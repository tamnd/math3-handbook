---
title: "Mô hình tuyến tính"
source: content/S14-linear-functions/10-cheaper-plan/01-mdl-model.md
source_hash: "5dc9f3f5"
translator: agent
reviewed_by: ""
---

Một bể nước chứa 600 lít. Một vòi ở đáy bể xả ra 25 lít mỗi phút. Sau $t$ phút trong bể còn bao nhiêu nước? Lượng nước bắt đầu từ 600 và giảm 25 mỗi phút, nên sau $t$ phút nó là $V = 600 - 25t$. Đây là một [[linear-function|hàm số bậc nhất]] của $t$, với hệ số góc $-25$ và giá trị ban đầu 600.

Quy tắc này cần nhiều hơn công thức của nó. Bể cạn khi $600 - 25t = 0$, tức là tại $t = 24$. Sau đó công thức cho các thể tích âm, nhưng bể vẫn cạn. Vậy quy tắc chỉ đúng với các thời điểm từ 0 đến 24 phút. @fig:mdl-tank cho thấy quy tắc này là một khúc của một đường thẳng.

::: figure fig:mdl-tank {fig=s14-mdl-tank width=0.6}
Lượng nước trong bể, $V = 600 - 25t$, với $t$ từ 0 đến 24 phút. Mô hình là khúc nét liền của đường thẳng từ $(0, 600)$ đến $(24, 0)$. Phần nét đứt của đường thẳng, với các thể tích âm, không thuộc về câu chuyện.
:::

## Một mô hình bằng một đường thẳng

Trong S11, một [[model|mô hình]] biến một bài toán có lời văn thành một phương trình. Ở đây, một câu chuyện trở thành một hàm số.

::: definition def:mdl-linear (Mô hình tuyến tính) {lean="none: the school name for a linear function x to m times x plus b together with the meaning of x and y in a story and the inputs that make sense"}
Một **mô hình tuyến tính** của một câu chuyện là một hàm số bậc nhất $y = mx + b$ cho hai đại lượng của câu chuyện, cùng với ba điều. Điều thứ nhất là ý nghĩa của $x$ và $y$, cùng với đơn vị của chúng. Điều thứ hai là ý nghĩa của tỉ suất $m$ và giá trị ban đầu $b$. Điều thứ ba là tập các đầu vào $x$ mà với chúng hàm số mô tả câu chuyện.
:::

Một mô hình tuyến tính khớp với một câu chuyện trong đó một đại lượng thay đổi theo một [[rate|tỉ suất]] không đổi. Tỉ suất $m$ là lượng thay đổi của $y$ với mỗi đơn vị của $x$, như trong Chương 2. Giá trị ban đầu $b$ là giá trị của $y$ tại $x = 0$, tức [[y-intercept|tung độ gốc]] của Chương 3.

::: example ex:mdl-tank (Bể nước)
Mô hình của bể nước là $V = -25t + 600$. Ở đây $t$ là thời gian tính bằng phút, và $V$ là thể tích nước tính bằng lít. Tỉ suất $-25$ nói rằng bể mất 25 lít mỗi phút. Giá trị ban đầu 600 là thể tích lúc bắt đầu. Mô hình đúng với $0 \leq t \leq 24$.
:::

::: example ex:mdl-parking (Một phản ví dụ: gửi xe theo giờ)
Một bãi gửi xe thu 3 cho mỗi giờ hoặc phần lẻ của một giờ. Gửi xe 20 phút tốn 3, và gửi xe 1 giờ 20 phút tốn 6. Chi phí nhảy lên tại mỗi giờ tròn và giữ nguyên ở giữa, nên đồ thị của nó là một bậc thang, không phải một đường thẳng. Không có mô hình tuyến tính nào khớp với câu chuyện này. Một mô hình tuyến tính với tỉ suất 3 cho mỗi giờ cho 4 với 1 giờ 20 phút, nhưng bãi gửi xe thu 6.
:::

## Tổng và hiệu của các mô hình

Nhiều chi phí được tạo thành từ nhiều phần. Một gia đình trả tiền cho một phòng tập và một bể bơi, và tổng chi phí là tổng của hai chi phí. Mệnh đề sau nói rằng tổng này lại là một mô hình tuyến tính.

::: proposition prop:mdl-sum (Tổng và hiệu của các mô hình tuyến tính)
Với mọi số $x$,
$$(m_1 x + b_1) + (m_2 x + b_2) = (m_1 + m_2)x + (b_1 + b_2)$$
và
$$(m_1 x + b_1) - (m_2 x + b_2) = (m_1 - m_2)x + (b_1 - b_2).$$
Vậy tổng và hiệu của hai mô hình tuyến tính có cùng một đầu vào là các mô hình tuyến tính. Các tỉ suất được cộng hoặc trừ, và các giá trị ban đầu cũng vậy.
:::

::: proof
Bỏ dấu ngoặc và gom các hạng tử chứa $x$ và các số lại, như trong S11: $m_1 x + m_2 x = (m_1 + m_2)x$ và $b_1 + b_2$ giữ nguyên. Với hiệu, dấu trừ đổi dấu của $m_2 x$ và $b_2$, nên ta được $m_1 x - m_2 x = (m_1 - m_2)x$ và $b_1 - b_2$.
:::

Ví dụ, một phòng tập tốn 40 để đăng ký và 15 mỗi tháng, và một bể bơi tốn 20 để đăng ký và 10 mỗi tháng. Sau $x$ tháng, gia đình đã trả $(15x + 40) + (10x + 20) = 25x + 60$. Gộp lại, họ trả 25 mỗi tháng, sau một khoản ban đầu là 60.

## Một mô hình từ hai dữ kiện

Thường thì một câu chuyện không cho tỉ suất. Nó cho hai dữ kiện, tức hai điểm của đường thẳng. Khi đó ta tìm mô hình bằng phương pháp của Chương 4.

::: example ex:mdl-print (Áp phích)
Một cửa hàng in áp phích. Một đơn hàng 20 áp phích tốn 110, và một đơn hàng 50 áp phích tốn 230. Cửa hàng dùng một khoản phí cố định cho mỗi đơn hàng và một giá cho mỗi áp phích. Hãy viết một mô hình tuyến tính cho chi phí.

Bước 1. Đặt tên các đại lượng. Gọi $x$ là số áp phích và $y$ là chi phí của đơn hàng. Các dữ kiện là các điểm $(20, 110)$ và $(50, 230)$.

Bước 2. Tìm tỉ suất. Hệ số góc là $\frac{230 - 110}{50 - 20} = \frac{120}{30} = 4$. Vậy mỗi áp phích tốn 4.

Bước 3. Tìm giá trị ban đầu. Từ $110 = 4 \times 20 + b$ ta được $b = 30$. Phí cố định cho một đơn hàng là 30.

Bước 4. Viết mô hình và các đầu vào của nó. Mô hình là $y = 4x + 30$, với các số tự nhiên $x \geq 1$. Kiểm tra: $4 \times 50 + 30 = 230$.
:::

::: pitfall pit:mdl-swap (Tỉ suất và giá trị ban đầu bị đổi chỗ)
Một chiếc taxi thu 4 lúc bắt đầu và 3 cho mỗi ki-lô-mét. Nam viết $y = 4x + 3$. Khi đó theo mô hình của bạn ấy, một chuyến đi 10 km tốn 43, nhưng taxi thu $4 + 3 \times 10 = 34$. Số đi cùng với $x$ là tỉ suất, tức số tiền cho mỗi ki-lô-mét. Mô hình đúng là $y = 3x + 4$. Hãy thử một mô hình với một đầu vào mà bạn tính được bằng tay.
:::

::: check chk:mdl-model
1. Một tiệm cho thuê xe đạp thu 8 lúc bắt đầu và 3 cho mỗi giờ. Hãy viết một mô hình tuyến tính cho chi phí, và nói hệ số góc và giá trị ban đầu có nghĩa gì. Thuê 5 giờ tốn bao nhiêu?
2. Một bể bơi đang chứa 1200 lít nước, và một máy bơm thêm 150 lít mỗi phút. Bể đầy khi có 3000 lít. Hãy viết một mô hình cho lượng nước trong bể, và cho biết các thời điểm mà với chúng mô hình đúng.
3. Một tạp chí tốn 50 cho 3 tháng và 100 cho 8 tháng, với một khoản phí cố định và một giá cho mỗi tháng. Hãy tìm một mô hình tuyến tính cho chi phí.
4. Một chiếc taxi thu 5 cho mỗi ki-lô-mét hoặc phần lẻ của một ki-lô-mét. Có mô hình tuyến tính nào cho tiền cước không? Hãy giải thích.
:::
