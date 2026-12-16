---
title: "Đổi đơn vị và so sánh"
source: content/S22-statistics/05-z-scores/02-zsc-change.md
source_hash: "174ee616"
translator: agent
reviewed_by: ""
---

Một nhiệt độ có thể tính bằng độ C hoặc độ F, và một độ dài có thể tính bằng xentimét hoặc inch. Các giá trị của dãy thay đổi theo đơn vị. Ở đây ta chứng minh rằng các điểm z không thay đổi, hoặc nhiều nhất là đổi dấu. Sau đó ta dùng điểm z để so sánh các giá trị từ hai dãy khác nhau.

## Một phép đổi đơn vị tuyến tính

Phép đổi từ độ C $c$ sang độ F $f$ là $f = 1.8c + 32$. Phép đổi từ mét sang xentimét là $y = 100x$. Cả hai đều tuyến tính: $y = ax + b$ với các số $a \ne 0$ và $b$.

::: proposition prop:zsc-change (Điểm z sau một phép đổi đơn vị)
Cho $x_1, \dots, x_n$ là một dãy có trung bình $\bar{x}$ và độ lệch chuẩn $\sigma_x > 0$. Cho $a \ne 0$ và $b$ là các số, và đặt $y_i = a x_i + b$. Khi đó:

1. trung bình của các $y_i$ là $\bar{y} = a\bar{x} + b$, và độ lệch chuẩn của chúng là $\sigma_y = |a| \, \sigma_x$;
2. nếu $a > 0$, mỗi $y_i$ có cùng điểm z với $x_i$; nếu $a < 0$, điểm z của $y_i$ là số đối của điểm z của $x_i$.
:::

::: proof
1. Theo @prop:sig-add, @prop:sig-factor và @prop:sig-constant, $\sum (a x_i + b) = a \sum x_i + nb$. Chia cho $n$: $\bar{y} = a\bar{x} + b$. Vậy mỗi độ lệch là $y_i - \bar{y} = a x_i + b - a\bar{x} - b = a(x_i - \bar{x})$. Bình phương của nó là $a^2 (x_i - \bar{x})^2$. Theo @prop:sig-factor, trung bình của các bình phương này là $a^2 \sigma_x^2$. Độ lệch chuẩn là $\sqrt{a^2 \sigma_x^2} = |a| \, \sigma_x$.

2. Theo phần 1, $\sigma_y > 0$ và
$$ \frac{y_i - \bar{y}}{\sigma_y} = \frac{a(x_i - \bar{x})}{|a| \, \sigma_x} = \frac{a}{|a|} \cdot \frac{x_i - \bar{x}}{\sigma_x} . $$
Thừa số $\frac{a}{|a|}$ bằng 1 khi $a > 0$ và bằng $-1$ khi $a < 0$.
:::

::: example ex:zsc-temps (Một tuần với hai đơn vị)
Nhiệt độ cao nhất của một tuần giả định là 28, 29, 30, 31, 32, 33 và 34 độ C. Trung bình là 31. Các độ lệch bình phương có tổng $9 + 4 + 1 + 0 + 1 + 4 + 9 = 28$, nên $\sigma = \sqrt{28 / 7} = 2$. Ngày nóng nhất, 34 độ, có điểm z bằng $\frac{34 - 31}{2} = 1.5$.

Tính bằng độ F, dãy là $f = 1.8c + 32$: 82.4, 84.2, 86, 87.8, 89.6, 91.4, 93.2. Theo @prop:zsc-change, trung bình là $1.8 \cdot 31 + 32 = 87.8$ và độ lệch chuẩn là $1.8 \cdot 2 = 3.6$. Ngày nóng nhất lại có điểm z bằng $\frac{93.2 - 87.8}{3.6} = 1.5$.
:::

Một điểm z là một vị trí trong dãy, và một phép đổi đơn vị không dời một giá trị bên trong dãy của nó. Một phép đổi với $a < 0$ lật ngược dãy: giá trị lớn nhất trở thành nhỏ nhất. Một ví dụ là phép đổi từ “số phút cần dùng” sang “số phút tiết kiệm được”. Vì vậy các điểm z đổi dấu.

## So sánh các giá trị từ hai dãy

Hai giá trị từ hai dãy có thể có đơn vị khác nhau hoặc độ phân tán khác nhau. Các điểm z của chúng nằm trên cùng một thang, nên ta có thể so sánh chúng.

::: example ex:zsc-lan (Hai bài kiểm tra của Lan)
Trong @fig:zsc-opening, bài kiểm tra toán có trung bình 60 và độ lệch chuẩn 10, và bài kiểm tra tiếng Anh có trung bình 72 và độ lệch chuẩn 4. Lan được 70 điểm toán và 80 điểm tiếng Anh.

Các điểm z là $\frac{70 - 60}{10} = 1$ ở môn toán và $\frac{80 - 72}{4} = 2$ ở môn tiếng Anh. So với cả lớp, Lan làm bài tiếng Anh tốt hơn. Khoảng cách thô trên trung bình nhỏ hơn, 8 điểm so với 10 điểm, nhưng các điểm tiếng Anh gần nhau hơn nhiều.
:::

Một số kỳ thi báo cáo mỗi kết quả trên một thang mới có trung bình và độ lệch chuẩn cố định. Một lựa chọn phổ biến là trung bình 50 và độ lệch chuẩn 10, với điểm báo cáo là $50 + 10z$. Theo @prop:zsc-change, dãy mới có trung bình 50 và độ lệch chuẩn 10, và mỗi điểm z giữ nguyên. Trên thang này Lan được $50 + 10 \cdot 1 = 60$ ở môn toán và $50 + 10 \cdot 2 = 70$ ở môn tiếng Anh. Các điểm trên một thang như vậy so sánh trực tiếp được với nhau, vì chúng là điểm z tính theo một đơn vị mới.

::: pitfall pit:zsc-direction (Chiều nào là tốt hơn?)
Trong một cuộc đua, thời gian ngắn là tốt. Một vận động viên chạy có điểm z bằng $-2$ ở nội dung 100 mét là người chạy nhanh, và một vận động viên nhảy có điểm z bằng $2$ ở nội dung nhảy xa là người nhảy xa. Trước khi so sánh, hãy lật các dãy sao cho “tốt hơn” chỉ về cùng một chiều, hoặc so sánh độ lớn của các điểm z một cách cẩn thận.
:::

::: pitfall pit:zsc-shape (Điểm z bằng nhau, độ hiếm khác nhau)
Điểm z bằng 2 là hiếm trong một số dãy và phổ biến trong các dãy khác. Trong các thời gian chờ giả định của @ex:nor-waits, trung bình là 10 phút và độ lệch chuẩn là 8.15 phút. Các giá trị 26 và 33 có điểm z bằng 1.96 và 2.82. Vậy 2 trong 20 giá trị, tức 10%, có điểm z từ 1.96 trở lên. Trong một dãy chuẩn chỉ 2.5% nằm trên $z = 1.96$. Hai điểm z chỉ so sánh công bằng được khi hai dãy có hình dạng tương tự nhau.
:::

::: check chk:zsc-change
Một dãy độ dài có trung bình 2.5 m và độ lệch chuẩn 0.4 m. (a) Tìm trung bình và độ lệch chuẩn tính bằng xentimét. (b) Một độ dài có điểm z bằng 1.2 khi tính bằng mét. Điểm z của nó khi tính bằng xentimét là bao nhiêu?
:::
