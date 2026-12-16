---
title: "Trung bình hay trung vị?"
source: content/S22-statistics/02-distributions/05-dst-centre.md
source_hash: "10a39361"
translator: agent
reviewed_by: ""
---

Số đo ozone ở New York năm 1973 có trung bình 42.1 ppb và [[data-median|trung vị]] 31.5 ppb [@chambers1983]. Cả hai con số đều tự nhận là mô tả trung tâm, nhưng chúng chênh nhau một phần ba. Một báo cáo nên đưa ra con số nào? Câu trả lời phụ thuộc vào hình dạng của phân phối và vào câu hỏi mà con số phải trả lời. Trong mục này ta xem mỗi con số làm tốt nhất điều gì.

## Trung vị làm cho cái gì nhỏ nhất

Trung bình là điểm cân bằng. Trung vị có tính chất riêng của nó: nó là con số gần dữ liệu nhất, theo tổng các khoảng cách.

::: proposition prop:dst-median-min (Trung vị làm tổng các khoảng cách nhỏ nhất)
Cho $x_1 \leq x_2 \leq \cdots \leq x_n$ là một dãy đã sắp thứ tự, và đặt
$$ S(c) = \sum_{i=1}^{n} |x_i - c| $$
với mỗi số $c$. Nếu $n$ lẻ, $S(c)$ nhỏ nhất đúng tại trung vị $c = x_{(n+1)/2}$. Nếu $n$ chẵn, $S(c)$ nhỏ nhất đúng tại các số $c$ từ $x_{n/2}$ đến $x_{n/2+1}$, và trung vị là một trong số đó.
:::

::: proof
Trước hết lấy hai số $a \leq b$ và một số $c$ bất kỳ. Nếu $a \leq c \leq b$, thì $|a - c| + |b - c| = (c - a) + (b - c) = b - a$. Nếu $c < a$, thì $|a - c| + |b - c| = (b - a) + 2(a - c) > b - a$. Nếu $c > b$, thì tương tự tổng là $(b - a) + 2(c - b) > b - a$. Vậy tổng hai khoảng cách ít nhất là $b - a$, và dấu bằng xảy ra đúng khi $c$ nằm từ $a$ đến $b$.

Bây giờ ghép cặp các giá trị từ ngoài vào trong: $x_1$ với $x_n$, $x_2$ với $x_{n-1}$, và cứ thế. Nếu $n$ chẵn, có $\frac{n}{2}$ cặp, và theo bước đầu tiên
$$ S(c) \geq (x_n - x_1) + (x_{n-1} - x_2) + \cdots + (x_{n/2+1} - x_{n/2}) . $$
Vế phải không phụ thuộc vào $c$. Dấu bằng xảy ra đúng khi $c$ nằm trong mỗi khoảng từ $x_i$ đến $x_{n+1-i}$. Các khoảng này lồng nhau, nên điều đó có nghĩa là $c$ nằm trong khoảng trong cùng, từ $x_{n/2}$ đến $x_{n/2+1}$. Trung vị, là trung bình của hai giá trị này, nằm trong khoảng đó.

Nếu $n$ lẻ, giá trị chính giữa $m = x_{(n+1)/2}$ không có cặp. Khi đó $S(c)$ là tổng trên $\frac{n-1}{2}$ cặp cộng với $|m - c|$. Tổng trên các cặp nhỏ nhất với mọi $c$ trong khoảng trong cùng, khoảng này chứa $m$, và $|m - c| \geq 0$ chỉ nhỏ nhất tại $c = m$. Vậy $S(c)$ nhỏ nhất đúng tại $c = m$.
:::

@fig:dst-absdev cho thấy $S(c)$ với dãy 1, 2, 4, 7, 11. Đồ thị gồm các đoạn thẳng với các góc gãy tại các số liệu. Điểm thấp nhất của nó ở trung vị 4, với $S(4) = 15$. Tại trung bình 5, tổng là 16. Chương 3 cho thấy trung bình làm cho một tổng khác nhỏ nhất: tổng bình phương các độ lệch.

::: figure fig:dst-absdev {fig=s22-dst-absdev width=0.85}
Tổng $S(c)$ các khoảng cách từ dãy 1, 2, 4, 7, 11 đến số $c$. Nó nhỏ nhất tại trung vị 4.
:::

## Sức kéo của một đuôi dài

Hai tính chất này giải thích hai con số phản ứng thế nào với các giá trị ở xa. Hãy dịch giá trị lớn nhất của một dãy ra xa về bên phải. Theo @prop:mid-outlier của S13, trung vị không dịch chuyển, còn trung bình dịch chuyển $\frac{d}{n}$ khi giá trị đó dịch chuyển $d$. Điều tương tự đúng với trung bình khi một giá trị bất kỳ dịch chuyển.

::: proposition prop:dst-move-one (Dịch chuyển một giá trị)
Nếu một giá trị của một dãy $n$ giá trị tăng thêm $d$ và các giá trị khác giữ nguyên, thì trung bình tăng thêm $\frac{d}{n}$.
:::

::: proof
Tổng các giá trị tăng thêm $d$, và số các giá trị vẫn là $n$. Vậy trung bình, bằng tổng chia cho $n$, tăng thêm $\frac{d}{n}$.
:::

Vậy một giá trị có thể kéo trung bình đi xa bao nhiêu tùy ý, nếu nó dịch chuyển đủ xa. Trung vị của một dãy $n \geq 3$ giá trị không thể bị một giá trị đẩy vượt qua các giá trị lân cận của nó. Ta đặt tên cho tính chất này.

::: definition def:dst-resistant (Bền vững)
Một thống kê là **bền vững** khi một vài giá trị cực đoan của dữ liệu không thể làm nó thay đổi nhiều, dù chúng nằm xa phần còn lại đến đâu.
:::

Trung vị và các tứ phân vị là bền vững. Trung bình thì không. Trong một phân phối lệch phải, đuôi dài kéo trung bình về phía nó, và trung bình thường lớn hơn trung vị. @fig:dst-skew cho thấy điều này với ozone. Trong một phân phối lệch trái, trung bình thường nhỏ hơn trung vị. Trong một phân phối đối xứng, hai số này bằng nhau (@prop:mid-symmetric).

::: figure fig:dst-skew {fig=s22-dst-skew width=1}
Số đo ozone của 116 ngày ở New York năm 1973 theo thang mật độ [@chambers1983]. Phân phối lệch phải, và trung bình nằm bên phải trung vị.
:::

::: pitfall pit:dst-skew-rule (Quy tắc về độ lệch không phải là định lý)
“Lệch phải, nên trung bình lớn hơn trung vị” là một quy tắc thường đúng, không phải một định lý. Lấy dãy 0, 0, 0, 0, 1, 1, 1, 1, 1, 3. Đuôi dài của nó ở bên phải, tại 3. Nhưng trung vị của nó là 1 và trung bình của nó là 0.8. Một quy tắc kinh nghiệm thường sai nhất với các số đếm có ít giá trị, khi nhiều giá trị bằng trung vị [@vonhippel2005].
:::

## Nên báo cáo con số nào

Hãy chọn con số trả lời đúng câu hỏi. Với một dãy lệch, trung vị trả lời câu hỏi “một giá trị điển hình là gì?”. Một nửa số giá trị nằm tại hoặc dưới nó và một nửa nằm tại hoặc trên nó, bất kể cái đuôi ra sao. Đó là lý do các báo cáo về thu nhập và về giá nhà đưa ra trung vị. Trung bình trả lời các câu hỏi về tổng, vì tổng của dãy là $n \bar{x}$. Một thành phố phải trả tiền nước cho mọi ngôi nhà của mình cần lượng dùng trung bình, không phải lượng dùng trung vị. Khi hai con số chênh nhau nhiều, hãy đưa ra cả hai, và đưa ra biểu đồ tần số ghép nhóm nếu có thể.

::: check chk:dst-centre
1. Với dãy 2, 3, 3, 8, 20, hãy tính $S(c)$ tại $c = 3$ và tại $c = 7.2$, là trung bình.
2. Một dãy 50 giá trị có trung bình 12. Giá trị lớn nhất, 40, là một lỗi và đúng ra phải là 90. Trung bình đúng là bao nhiêu?
3. Một công ty có 9 nhân viên mỗi người kiếm 2000 một tháng và một người chủ kiếm 20 000. Hãy cho biết trung bình và trung vị, và nói con số nào mô tả mức lương của một người điển hình trong công ty.
:::
