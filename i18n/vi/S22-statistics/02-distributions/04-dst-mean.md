---
title: "Trung bình và điểm cân bằng"
source: content/S22-statistics/02-distributions/04-dst-mean.md
source_hash: "3fd64391"
translator: agent
reviewed_by: ""
---

Ở S8 và S13, ta tìm trung bình của một dãy số liệu bằng cách cộng các giá trị rồi chia cho số các giá trị. Bây giờ ta viết điều này bằng ký hiệu $\Sigma$ của S20, để có thể chứng minh các tính chất của nó cho mọi dãy cùng một lúc.

## Trung bình viết bằng ký hiệu sigma

::: definition def:dst-mean (Trung bình cộng của dãy số liệu)
Cho $x_1, x_2, \ldots, x_n$ là một dãy $n$ số. **Trung bình cộng của dãy số liệu** là
$$ \bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i . $$
**Độ lệch** của giá trị $x_i$ so với trung bình là $x_i - \bar{x}$.
:::

Ta đọc $\bar{x}$ là “x gạch”. Chỉ số $i$ chạy qua các phần tử của dãy, nên $x_i$ là giá trị của phần tử $i$. Một độ lệch là dương với một giá trị lớn hơn trung bình và âm với một giá trị nhỏ hơn trung bình.

::: example ex:dst-small (Một dãy nhỏ)
Với dãy 1, 2, 4, 7, 11, ta có $n = 5$ và $\sum_i x_i = 25$, nên $\bar{x} = 5$. Các độ lệch là $-4, -3, -1, 2$ và $6$. Tổng của chúng là $-8 + 8 = 0$.
:::

Tổng các độ lệch trong ví dụ bằng 0. Đây không phải là tình cờ.

::: proposition prop:dst-deviations (Các độ lệch có tổng bằng 0)
Với mọi dãy $x_1, \ldots, x_n$,
$$ \sum_{i=1}^{n} (x_i - \bar{x}) = 0 . $$ {#eq:dst-deviations}
Hơn nữa, $\bar{x}$ là số $c$ duy nhất thỏa mãn $\sum_{i=1}^{n} (x_i - c) = 0$.
:::

::: proof
Với mọi số $c$, các quy tắc của S20 cho hiệu của các tổng (@prop:sig-add) và cho số hạng hằng (@prop:sig-constant) cho
$$ \sum_{i=1}^{n} (x_i - c) = \sum_{i=1}^{n} x_i - nc = n\bar{x} - nc = n(\bar{x} - c) . $$
Vì $n \geq 1$, biểu thức này bằng 0 đúng khi $c = \bar{x}$. Cả hai khẳng định được suy ra.
:::

Đây là tính chất ở S8 rằng phần vượt trên trung bình bằng phần thiếu dưới trung bình (@prop:fsh-balance), giờ đây có chứng minh cho mọi dãy. Nó có một hình ảnh từ vật lý. Đặt các quả nặng bằng nhau lên một thanh nhẹ tại các vị trí $x_1, \ldots, x_n$. Thanh cân bằng trên một điểm tựa tại $c$ đúng khi tác dụng làm quay ở hai bên triệt tiêu nhau, tức là khi $\sum_i (x_i - c) = 0$. Vậy trung bình là điểm cân bằng, như @fig:dst-balance cho thấy.

::: figure fig:dst-balance {fig=s22-dst-balance width=1}
Dãy 1, 2, 4, 7, 11 dưới dạng các quả nặng trên một thanh. Thanh cân bằng tại trung bình 5, vì các độ lệch có tổng bằng 0.
:::

Hình ảnh này cũng giải thích vì sao một giá trị ở xa làm trung bình dịch chuyển nhiều như vậy. Một quả nặng ở xa điểm tựa có tác dụng làm quay lớn, và điểm tựa phải dịch về phía nó để thanh cân bằng.

## Đổi đơn vị

Dữ liệu thường phải được đổi sang đơn vị mới, hoặc phải cộng một lượng cố định vào mỗi giá trị. Trung bình thay đổi theo.

::: proposition prop:dst-linear (Trung bình của a + bx)
Cho $a$ và $b$ là các số, và đặt $y_i = a + b x_i$ với $i = 1, \ldots, n$. Khi đó $\bar{y} = a + b \bar{x}$.
:::

::: proof
Theo các quy tắc cho tổng của hai tổng, cho số hạng hằng và cho thừa số chung (@prop:sig-add, @prop:sig-constant, @prop:sig-factor),
$$ \bar{y} = \frac{1}{n} \sum_{i=1}^{n} (a + b x_i) = \frac{1}{n} \Big( na + b \sum_{i=1}^{n} x_i \Big) = a + b \bar{x} . $$
:::

Chẳng hạn, thời gian chờ trung bình của mạch nước phun là 72.3 phút, tức là $72.3 \div 60 \approx 1.21$ giờ. Nếu một xe buýt du lịch đến nơi 10 phút sau một lần phun, thời gian chờ trung bình của nó cho lần phun kế tiếp là $72.3 - 10 = 62.3$ phút. Chương 3 đặt cùng câu hỏi này cho độ phân tán, và câu trả lời ở đó khác.

## Trung bình có trọng số

Một bảng tần số cho mỗi giá trị cùng với tần số của nó. Ở S13 ta tìm trung bình bằng tổng các tích của giá trị với tần số, chia cho $n$ (@prop:mid-table). Đây là một trường hợp đặc biệt của một ý tưởng tổng quát hơn.

::: definition def:dst-weighted (Trung bình có trọng số)
Cho $v_1, \ldots, v_k$ là các số, và $w_1, \ldots, w_k$ là các số không âm có tổng dương. **Trung bình có trọng số** của các $v_j$ với các trọng số $w_j$ là
$$ \frac{\sum_{j=1}^{k} w_j v_j}{\sum_{j=1}^{k} w_j} . $$
:::

Với các trọng số bằng nhau, trung bình có trọng số là trung bình thông thường của $v_1, \ldots, v_k$. Một giá trị có trọng số lớn hơn kéo trung bình có trọng số về phía nó. Các trọng số không nhất thiết có tổng bằng 1. Nhưng khi tổng bằng 1, mẫu số bằng 1, và trung bình có trọng số là $\sum_j w_j v_j$.

::: proposition prop:dst-groups (Trung bình của một dãy từ trung bình của các nhóm)
Một dãy $n$ phần tử được chia thành các nhóm $1, \ldots, k$ không giao nhau và cùng nhau chứa mọi phần tử. Nhóm $j$ có $n_j$ phần tử và trung bình $\bar{x}_j$. Khi đó trung bình của cả dãy là trung bình có trọng số của các trung bình nhóm với trọng số là cỡ nhóm:
$$ \bar{x} = \frac{\sum_{j=1}^{k} n_j \bar{x}_j}{n} = \sum_{j=1}^{k} \frac{n_j}{n}\, \bar{x}_j . $$
:::

::: proof
Tổng các giá trị trong nhóm $j$ là $n_j \bar{x}_j$, theo định nghĩa của $\bar{x}_j$. Mỗi phần tử nằm trong đúng một nhóm, nên tổng của cả $n$ giá trị là $\sum_j n_j \bar{x}_j$, và các cỡ nhóm có tổng bằng $n$. Chia cho $n$.
:::

Khi mỗi nhóm chỉ chứa các phần tử có cùng giá trị $v_j$, trung bình nhóm là $v_j$, và ta được trung bình tính từ một bảng tần số. Với các tần số tương đối $p_j = \frac{n_j}{n}$, nó được viết là $\bar{x} = \sum_j p_j v_j$.

::: example ex:dst-geyser-groups (Hai nhóm thời gian chờ)
Trong 298 lần chờ sau một lần phun, 104 lần có trung bình 55.6 phút và 194 lần có trung bình 81.2 phút. Theo @prop:dst-groups, trung bình của cả 298 lần là
$$ \frac{104 \cdot 55.6 + 194 \cdot 81.2}{298} \approx 72.3 \text{ phút}. $$
Trung bình thông thường của hai trung bình nhóm, $\frac{55.6 + 81.2}{2} = 68.4$, là sai, vì nhóm thứ hai lớn gần gấp đôi.
:::

Cùng ý tưởng này giúp ước lượng trung bình từ một bảng ghép nhóm, khi các giá trị riêng lẻ đã mất. Lấy giá trị giữa của mỗi lớp làm giá trị của mọi phần tử trong lớp. Với các lớp 10 phút trong @ex:dst-geyser-table, các giá trị giữa là 45, 55, ..., 105, và ước lượng là $\frac{16 \cdot 45 + 60 \cdot 55 + \cdots + 1 \cdot 105}{299} = \frac{21735}{299} \approx 72.7$ phút. Trung bình thật là 72.3. Sai số đến từ những giá trị không nằm ở giữa lớp của chúng.

::: pitfall pit:dst-mean-of-means (Trung bình của các trung bình)
Trung bình của các trung bình nhóm chỉ là trung bình của dãy khi các nhóm có cùng cỡ. Một trường có một lớp 10 học sinh và một lớp 30 học sinh không thể tìm điểm trung bình của trường bằng trung bình thông thường của hai điểm trung bình lớp. Hãy gán cho điểm trung bình của mỗi lớp trọng số bằng sĩ số của lớp đó.
:::

::: check chk:dst-mean
1. Tìm trung bình và các độ lệch của dãy 3, 3, 5, 9, và kiểm tra rằng các độ lệch có tổng bằng 0.
2. Một bài kiểm tra được chấm trên thang 40, và điểm trung bình là 26. Giáo viên đổi mỗi điểm $x$ thành điểm số $y = 2.5x + 5$. Điểm số trung bình là bao nhiêu?
3. Một lớp 12 học sinh có điểm trung bình 70, và một lớp 18 học sinh có điểm trung bình 60. Tìm điểm trung bình của cả 30 học sinh.
:::
