---
title: Lời giải
source: content/S22-statistics/02-distributions/solutions.md
source_hash: "08c77374"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dst-variables
1. Màu xe là định tính, số bàn thắng là một số đếm, và khối lượng là một số đo.
2. $\frac{6}{40} = 0.15$, $\frac{22}{40} = 0.55$ và $\frac{12}{40} = 0.30$. Tổng là $0.15 + 0.55 + 0.30 = 1$.
3. Chẳng hạn, các lớp giao nhau, nên một số giá trị bị đếm hai lần. Một câu hỏi cho phép mỗi người chọn nhiều hơn một câu trả lời cũng có tác dụng như vậy.
:::

::: answer chk:dst-density
1. Độ rộng là 15, nên chiều cao là $\frac{30}{15} = 2$ phần trăm trên một đơn vị.
2. Diện tích là $2 \cdot 7.5 = 15$, nên 15% dữ liệu.
3. Một nửa lớp từ 60 đến 100, nếu các giá trị của nó rải đều, cộng với toàn bộ lớp từ 100 đến 170: $0.5 \cdot 20.7 + 6.0 \approx 16.4$%. Phần trăm thật là $\frac{16}{116} \approx 13.8$%.
:::

::: answer chk:dst-shape
1. Phần lớn mọi người là học sinh với độ tuổi trong một khoảng hẹp, và một số ít giáo viên có độ tuổi rải từ khoảng 22 đến 65. Vậy phân phối có một đỉnh cao ở độ tuổi của học sinh và một đuôi dài bên phải. Nó lệch phải, với các giáo viên là một nhóm thứ hai thấp.
2. $h = 0.25 \cdot 2 + 0.75 \cdot 6 = 0.5 + 4.5 = 5$ phần trăm trên một đơn vị.
3. Chẳng hạn, điểm của một bài kiểm tra dễ, hoặc tuổi khi qua đời ở một nước giàu. Phần lớn các giá trị cao, và một vài giá trị thấp hơn nhiều.
:::

::: answer chk:dst-mean
1. Trung bình là $\frac{20}{4} = 5$. Các độ lệch là $-2$, $-2$, 0 và 4, và tổng của chúng bằng 0.
2. Theo @prop:dst-linear, điểm số trung bình là $2.5 \cdot 26 + 5 = 70$.
3. Theo @prop:dst-groups, trung bình là $\frac{12 \cdot 70 + 18 \cdot 60}{30} = \frac{840 + 1080}{30} = 64$.
:::

::: answer chk:dst-centre
1. $S(3) = 1 + 0 + 0 + 5 + 17 = 23$ và $S(7.2) = 5.2 + 4.2 + 4.2 + 0.8 + 12.8 = 27.2$. Trung vị 3 cho tổng nhỏ hơn.
2. Một giá trị tăng thêm $d = 50$, nên theo @prop:dst-move-one trung bình tăng thêm $\frac{50}{50} = 1$. Trung bình đúng là 13.
3. Trung bình là $\frac{9 \cdot 2000 + 20000}{10} = 3800$ và trung vị là 2000. Trung vị mô tả mức lương của một người điển hình: 9 trong 10 người kiếm 2000.
:::

## Bài tập

::: solution exr:dst-kinds
(a) Định tính. (b) Một số đếm. (c) Một số đo. (d) Định tính: mã số là tên gọi của một địa điểm, và trung bình của các mã bưu chính không có ý nghĩa.
:::

::: solution exr:dst-rel-freq
$\frac{4}{25} = 0.16$, $\frac{9}{25} = 0.36$, $\frac{8}{25} = 0.32$, $\frac{3}{25} = 0.12$ và $\frac{1}{25} = 0.04$. Tổng bằng 1.
:::

::: solution exr:dst-density-height
$\frac{20}{10} = 2$, $\frac{50}{20} = 2.5$ và $\frac{30}{30} = 1$ phần trăm trên một đơn vị. Cột trên lớp 10 đến 30 cao nhất.
:::

::: solution exr:dst-area-read
Độ rộng là 3, nên phần trăm là $3 \cdot 8 = 24$%.
:::

::: solution exr:dst-shape-name
(a) Lệch phải: phần lớn các hộ có thu nhập vừa phải, và một số ít có thu nhập cao hơn nhiều. (b) Lệch trái: phần lớn các điểm cao, và một số ít điểm thấp. (c) Thường có hai đỉnh, hoặc ít nhất là rộng ở phần trên, vì chiều cao của phụ nữ và của nam giới có trung tâm khác nhau.
:::

::: solution exr:dst-mean-sigma
$\sum x_i = 40$ và $\bar{x} = 8$. Các độ lệch là $-4$, $-1$, $-1$, 2 và 4, và $\sum (x_i - \bar{x}) = 0$, như @prop:dst-deviations khẳng định.
:::

::: solution exr:dst-weighted
$0.2 \cdot 85 + 0.5 \cdot 72 + 0.3 \cdot 64 = 17 + 36 + 19.2 = 72.2$.
:::

::: solution exr:dst-mean-median
Trung bình là $\frac{55}{5} = 11$ và trung vị là 2. Trung vị mô tả một giá trị điển hình. Trung bình lớn hơn bốn trong năm giá trị, do giá trị ngoại lai 47.
:::

::: solution exr:dst-unequal
(a) Các chiều cao là $\frac{6}{5} = 1.2$, $\frac{12}{10} = 1.2$, $\frac{14}{10} = 1.4$, $\frac{26}{20} = 1.3$, $\frac{26}{20} = 1.3$ và $\frac{16}{25} = 0.64$ phần trăm trên một năm tuổi. Các độ tuổi dày đặc nhất từ 15 đến 25 tuổi, dù các lớp từ 25 đến 65 chứa nhiều người hơn.

(b) Coi các độ tuổi rải đều trong mỗi lớp. Từ 20 đến 25, diện tích là $5 \cdot 1.4 = 7$, và từ 25 đến 30 là $5 \cdot 1.3 = 6.5$. Ước lượng là 13.5%.
:::

::: solution exr:dst-combine
Theo @prop:dst-groups, trung bình là $\frac{30 \cdot 165 + 20 \cdot 158}{50} = \frac{8110}{50} = 162.2$ cm. Số 161.5 là trung bình thông thường của hai trung bình. Nó gán cho hai nhóm trọng số bằng nhau, nhưng số bạn nam nhiều hơn số bạn nữ.
:::

::: solution exr:dst-missing
Tổng của năm giá trị là $5 \cdot 12 = 60$. Bốn giá trị đã biết có tổng 49, nên giá trị thứ năm là 11.
:::

::: solution exr:dst-dev-zero
(a) Các độ lệch có tổng bằng 0, nên $-3 + 1 + d + 4 - 1 = 0$ và $d = -1$.

(b) Mỗi giá trị bằng trung bình cộng với độ lệch của nó: 7, 11, 9, 14 và 9.
:::

::: solution exr:dst-median-min
(a) $S(0) = 1 + 3 + 8 + 10 = 22$, $S(3) = 2 + 0 + 5 + 7 = 14$, $S(5) = 4 + 2 + 3 + 5 = 14$ và $S(8) = 7 + 5 + 0 + 2 = 14$.

(b) Dãy có bốn giá trị, nên theo @prop:dst-median-min tổng nhỏ nhất đúng khi $3 \leq c \leq 8$. Giá trị nhỏ nhất của nó là 14. Trung vị 5.5 là một trong các số này.
:::

::: solution exr:dst-geyser-mean
Các giá trị giữa là 42.5, 47.5, ..., 107.5. Ước lượng là $\frac{1 \cdot 42.5 + 15 \cdot 47.5 + \cdots + 1 \cdot 107.5}{299} = \frac{21747.5}{299} \approx 72.7$ phút. Nó lớn hơn trung bình thật 0.4 phút.
:::

::: solution exr:dst-move-one
(a) Giá trị đó thay đổi $d = 38 - 83 = -45$, nên trung bình thay đổi $\frac{-45}{20} = -2.25$. Trung bình đúng là 61.75.

(b) Có thể. Trung vị là trung bình của giá trị thứ 10 và thứ 11. Nếu các giá trị gần chính giữa cách xa nhau, việc thay đổi một giá trị có thể làm trung vị dịch chuyển hơn 2.25. Nhưng trung vị không thể dịch vượt qua các giá trị kề chính giữa, dù lỗi lớn đến đâu. Trung bình không có giới hạn như vậy.
:::

::: hint exr:dst-between-proof
Hãy viết trung bình của hai nhóm dưới dạng một trung bình có trọng số với trọng số $a = \frac{n_A}{n_A + n_B}$.
:::

::: solution exr:dst-between-proof
Giả sử các nhóm có $n_A \geq 1$ và $n_B \geq 1$ phần tử, và đặt $a = \frac{n_A}{n_A + n_B}$, nên $0 < a < 1$. Theo @prop:dst-groups, trung bình là $\bar{x} = a \bar{x}_A + (1 - a) \bar{x}_B$. Khi đó $\bar{x} - \bar{x}_A = (1 - a)(\bar{x}_B - \bar{x}_A) \geq 0$ và $\bar{x}_B - \bar{x} = a(\bar{x}_B - \bar{x}_A) \geq 0$. Vậy $\bar{x}_A \leq \bar{x} \leq \bar{x}_B$. Vì $1 - a > 0$, đẳng thức $\bar{x} = \bar{x}_A$ xảy ra đúng khi $\bar{x}_A = \bar{x}_B$.
:::

::: hint exr:dst-skew-counter
Hãy lấy đối xứng dãy trong @pit:dst-skew-rule: thay mỗi giá trị $x$ bằng $3 - x$.
:::

::: solution exr:dst-skew-counter
Lấy dãy 0, 2, 2, 2, 2, 2, 3, 3, 3, 3. Đuôi dài của nó ở bên trái, tại 0. Trung vị của nó là trung bình của giá trị thứ 5 và thứ 6, bằng 2. Trung bình của nó là $\frac{0 + 10 + 12}{10} = 2.2$, lớn hơn. @prop:mid-symmetric chỉ nói về dữ liệu đối xứng, và dãy này không đối xứng, nên không có mâu thuẫn.
:::

::: hint exr:dst-resistant-proof
Hãy đếm xem có bao nhiêu giá trị của dãy mới không lớn hơn $x_{k+2}$, và bao nhiêu giá trị không nhỏ hơn $x_k$.
:::

::: solution exr:dst-resistant-proof
Trong dãy cũ, $k + 2$ giá trị $x_1, \ldots, x_{k+2}$ không lớn hơn $x_{k+2}$. Sự thay đổi chỉ ảnh hưởng đến một giá trị, nên ít nhất $k + 1$ giá trị của dãy mới không lớn hơn $x_{k+2}$. Do đó giá trị nhỏ thứ $k+1$ của dãy mới, tức là trung vị của nó, không lớn hơn $x_{k+2}$.

Tương tự, $k + 2$ giá trị $x_k, \ldots, x_{2k+1}$ của dãy cũ không nhỏ hơn $x_k$, nên ít nhất $k + 1$ giá trị của dãy mới không nhỏ hơn $x_k$. Dãy mới có $2k + 1$ giá trị, nên giá trị nhỏ thứ $k+1$ của nó cũng là giá trị lớn thứ $k+1$ của nó. Do đó trung vị mới không nhỏ hơn $x_k$.
:::

::: hint exr:dst-hippel
Hãy tìm giá trị thứ 500 và thứ 501 từ các tổng cộng dồn. Sau đó so sánh phần trăm nằm dưới trung vị và nằm trên trung vị.
:::

::: solution exr:dst-hippel
(a) Biểu đồ có đỉnh ở 1 và 2 và một đuôi bên phải, đến 6. Nó lệch phải.

(b) Trung bình là $\frac{0 \cdot 138 + 1 \cdot 302 + 2 \cdot 298 + 3 \cdot 174 + 4 \cdot 67 + 5 \cdot 18 + 6 \cdot 3}{1000} = \frac{1796}{1000} = 1.796$. Các tổng cộng dồn là 138, 440 và 738, nên giá trị thứ 500 và thứ 501 đều bằng 2, và trung vị là 2.

(c) Không. Đuôi ở bên phải, nhưng trung bình nhỏ hơn trung vị. Trung vị là 2, và 29.8% số hộ có đúng 2 con. Dưới trung vị có 44.0% số hộ, và trên nó chỉ có 26.2%. Các độ lệch có tổng bằng 0, nên nhiều giá trị 0 và 1 kéo trung bình xuống dưới 2, và đuôi ngắn bên phải không kéo nó lên lại được. Các số đếm có ít giá trị thường có nhiều giá trị bằng trung vị, và khi đó quy tắc có thể sai.
:::
