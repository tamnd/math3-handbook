---
title: "Hình dạng của một phân phối"
source: content/S22-statistics/02-distributions/03-dst-shape.md
source_hash: "85e3e598"
translator: agent
reviewed_by: ""
---

Một biểu đồ tần số ghép nhóm cho thấy một hình dạng, và ta mô tả nó bằng lời. Ở S13 ta gọi dữ liệu là [[symmetric-data|đối xứng]] khi hình của nó là ảnh qua gương của chính nó, và [[skewed-data|lệch]] khi nó có một cái đuôi dài về một phía (@def:dph-symmetric). Ta cũng đã gặp [[outlier|giá trị ngoại lai]], một giá trị nằm xa phần còn lại. Hình dạng của dữ liệu thật hiếm khi chính xác, nên những từ này mô tả khuôn mẫu chính chứ không mô tả từng cột.

## Đỉnh và đuôi

Điều đầu tiên cần chú ý ở một biểu đồ tần số ghép nhóm là số đỉnh của nó. Một đỉnh là một cột, hoặc một nhóm cột, cao hơn các cột lân cận ở cả hai bên.

::: definition def:dst-peaks (Một đỉnh và hai đỉnh)
Một phân phối là **một đỉnh** khi biểu đồ tần số ghép nhóm của nó có một đỉnh rõ ràng, và **hai đỉnh** khi nó có hai đỉnh rõ ràng với một chỗ trũng ở giữa.
:::

Từ “rõ ràng” rất quan trọng. Một biểu đồ với các lớp hẹp có nhiều chỗ lên xuống nhỏ do ngẫu nhiên. Ta chỉ đếm những đỉnh vẫn còn khi ta thay đổi các lớp một chút. @fig:dst-shapes cho thấy ba hình dạng thường gặp. Dữ liệu ozone ở mục trước là một đỉnh và lệch phải. Thời gian chờ của mạch nước phun có hai đỉnh.

::: figure fig:dst-shapes {fig=s22-dst-shapes width=1}
Ba hình dạng, với dữ liệu giả định. (a) Một đỉnh và đối xứng. (b) Một đỉnh và lệch phải, với một đuôi dài bên phải. (c) Hai đỉnh.
:::

Khi mô tả một phân phối, ta nêu bốn điều. Thứ nhất, trung tâm: một giá trị điển hình. Thứ hai, độ phân tán: các giá trị nằm cách trung tâm bao xa. Thứ ba, hình dạng: các đỉnh, tính đối xứng hoặc độ lệch, và các đuôi. Thứ tư, các giá trị ngoại lai, và các khoảng trống nếu có. Chương này bàn về trung tâm, và Chương 3 bàn về độ phân tán.

## Hai đỉnh thường là hai nhóm

Một biểu đồ hai đỉnh thường có nghĩa là dãy số liệu trộn lẫn hai nhóm, mỗi nhóm có phân phối một đỉnh của riêng nó. Với mạch nước phun, độ dài của lần phun trước mỗi lần chờ cũng được ghi lại [@azzalini1990]. Hãy chia 298 lần chờ đứng sau một lần phun theo độ dài của lần phun đó. Sau 104 lần phun ngắn hơn 3 phút, thời gian chờ trung bình là 55.6 phút. Sau 194 lần phun còn lại, nó là 81.2 phút. @fig:dst-mixture cho thấy mỗi nhóm tạo ra một trong hai đỉnh.

::: figure fig:dst-mixture {fig=s22-dst-mixture width=1}
298 lần chờ của mạch nước phun đứng sau một lần phun, được chia theo độ dài của lần phun đó [@azzalini1990]. Mỗi cột được cắt thành phần các lần chờ sau một lần phun ngắn (nhạt) và phần sau một lần phun dài (đậm).
:::

Hình này là một tổng: mỗi cột của cả dãy là tổng các cột của hai nhóm. Mệnh đề sau cho biết các biểu đồ của các nhóm kết hợp với nhau như thế nào.

::: proposition prop:dst-mixture (Biểu đồ tần số ghép nhóm của hai nhóm)
Một dãy số liệu được chia thành một nhóm $A$ chiếm phần $a$ các phần tử và một nhóm $B$ chiếm phần $1 - a$. Dùng cùng các lớp cho $A$, $B$ và cả dãy, tất cả theo thang mật độ. Khi đó với mỗi lớp, chiều cao $h$ của cả dãy, và các chiều cao $h_A$ và $h_B$ của các nhóm, thỏa mãn
$$ h = a\, h_A + (1 - a)\, h_B . $$
:::

::: proof
Giả sử dãy có $n$ phần tử, nên $A$ có $an$ và $B$ có $(1 - a)n$ phần tử. Lấy một lớp có độ rộng $w$, và giả sử $A$ có $f_A$ phần tử trong lớp còn $B$ có $f_B$. Khi đó $h_A = \frac{f_A}{an\,w}$ và $h_B = \frac{f_B}{(1 - a)n\,w}$. Cả dãy có $f_A + f_B$ phần tử trong lớp, nên
$$ h = \frac{f_A + f_B}{n\,w} = a \cdot \frac{f_A}{an\,w} + (1 - a) \cdot \frac{f_B}{(1 - a)n\,w} = a\, h_A + (1 - a)\, h_B . $$
:::

Trong @fig:dst-mixture, phần nhạt của mỗi cột là $a h_A$, và phần đậm là $(1 - a) h_B$. Khi trung tâm của hai nhóm cách xa nhau, tổng có hai đỉnh. Khi trung tâm của chúng gần nhau, các đỉnh nhập lại thành một, và tự biểu đồ không thể cho thấy có hai nhóm.

::: pitfall pit:dst-one-number (Một con số cho một dãy hai đỉnh)
Với một dãy hai đỉnh, không có con số duy nhất nào là điển hình. Trung bình của các thời gian chờ, 72.3 phút, rơi vào một lớp chứa ít lần chờ hơn lớp lân cận bên phải. Hãy báo cáo hai nhóm, hoặc hai đỉnh, và nói điều gì phân tách chúng nếu bạn biết.
:::

## Độ lệch và giá trị ngoại lai

Nhiều biến có một cận dưới và không có cận trên: thu nhập, thời gian chờ, quy mô của các thị trấn, lượng một chất khí trong không khí. Phân phối của chúng thường lệch phải. Phần lớn các giá trị nhỏ, và một vài giá trị lớn hơn nhiều. Một đuôi dài không giống một giá trị ngoại lai. Một đuôi là một phần mỏng nhưng liền mạch của phân phối. Một giá trị ngoại lai đứng tách riêng, với một khoảng trống giữa nó và phần còn lại. Trước khi gọi một giá trị là ngoại lai, ta nên kiểm tra nó. Nó có thể là một lỗi trong dữ liệu, hoặc một phần tử thật khác với các phần tử khác theo một cách quan trọng.

::: check chk:dst-shape
1. Hãy mô tả hình dạng của phân phối tuổi của tất cả mọi người ở một trường tiểu học, cả học sinh lẫn giáo viên.
2. Trong @prop:dst-mixture, lấy $a = 0.25$, $h_A = 2$ và $h_B = 6$ phần trăm trên một đơn vị cho một lớp. Tìm $h$.
3. Hãy nêu một biến có phân phối nhiều khả năng lệch trái.
:::
