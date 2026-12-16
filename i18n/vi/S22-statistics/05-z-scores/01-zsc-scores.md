---
title: "Điểm z của một giá trị"
source: content/S22-statistics/05-z-scores/01-zsc-scores.md
source_hash: "dc7497de"
translator: agent
reviewed_by: ""
---

Một giá trị của một dãy ít có ý nghĩa cho đến khi ta biết nó nằm ở đâu trong dãy. Nó ở gần giữa hay ở xa ngoài rìa? Trung bình cho ta điểm giữa, và độ lệch chuẩn cho ta khoảng cách thông thường đến điểm giữa đó. Vì vậy ta đo khoảng cách từ một giá trị đến trung bình, và đếm khoảng cách đó bằng độ lệch chuẩn.

## Khoảng cách đến trung bình tính bằng độ lệch chuẩn

::: definition def:zsc-score (Điểm z)
Cho $x_1, x_2, \dots, x_n$ là một dãy có trung bình $\bar{x}$ và độ lệch chuẩn $\sigma > 0$. **Điểm z** của một giá trị $x$ là
$$ z = \frac{x - \bar{x}}{\sigma} . $$
:::

Điểm z cho biết giá trị nằm cao hơn trung bình bao nhiêu độ lệch chuẩn. Một điểm z dương nằm trên trung bình, một điểm z âm nằm dưới trung bình, và điểm z bằng 0 là trung bình. Một số sách nói rằng $x$ cách trung bình “$z$ đơn vị chuẩn”.

Ta cũng có thể đi ngược lại. Nhân định nghĩa với $\sigma$ rồi cộng $\bar{x}$:
$$ x = \bar{x} + z\sigma . $$
Vậy giá trị có điểm z bằng $-1.5$ nằm dưới trung bình một độ lệch chuẩn rưỡi.

::: example ex:zsc-eight (Tám điểm số)
Tám học sinh có các điểm số giả định 45, 55, 55, 55, 60, 60, 70, 80. Hãy tìm các điểm z.

Tổng là 480, nên trung bình là $\bar{x} = 60$. Các độ lệch so với trung bình là $-15, -5, -5, -5, 0, 0, 10, 20$. Các bình phương của chúng có tổng $225 + 3 \cdot 25 + 0 + 0 + 100 + 400 = 800$. Vậy $\sigma^2 = \frac{800}{8} = 100$ và $\sigma = 10$.

Chia mỗi độ lệch cho 10. Các điểm z là $-1.5, -0.5, -0.5, -0.5, 0, 0, 1, 2$. @fig:zsc-scale cho thấy hai thang: thang điểm số, và bên dưới nó là thang điểm z.
:::

::: figure fig:zsc-scale {fig=s22-zsc-scale width=0.9}
Tám điểm số của @ex:zsc-eight trên thang điểm số. Trên thang điểm z bên dưới, trung bình 60 nằm tại 0, và mỗi bước 10 điểm, tức một độ lệch chuẩn, là một đơn vị.
:::

Với một dãy độ dài tính bằng xentimét, một điểm z là một độ dài chia cho một độ dài. Các đơn vị triệt tiêu nhau, nên điểm z không có đơn vị. Đây là lý do ta có thể so sánh điểm z của các dãy có đơn vị khác nhau, như ở @sec:zsc-change.

## Các điểm z của cả một dãy

Trong @ex:zsc-eight, các điểm z có tổng $-1.5 - 1.5 + 0 + 1 + 2 = 0$, và các bình phương của chúng có tổng $2.25 + 0.75 + 1 + 4 = 8$. Vậy trung bình của chúng là 0 và trung bình các bình phương của chúng là 1. Điều này đúng với mọi dãy.

::: proposition prop:zsc-mean-sd (Các điểm z có trung bình 0 và độ lệch chuẩn 1)
Cho $x_1, \dots, x_n$ là một dãy có trung bình $\bar{x}$ và độ lệch chuẩn $\sigma > 0$, và đặt $z_i = \frac{x_i - \bar{x}}{\sigma}$. Khi đó dãy $z_1, \dots, z_n$ có trung bình 0 và độ lệch chuẩn 1.
:::

::: proof
Trước hết, các độ lệch có tổng bằng 0. Theo @prop:sig-add và @prop:sig-constant,
$$ \sum_{i=1}^{n} (x_i - \bar{x}) = \sum_{i=1}^{n} x_i - n\bar{x} = n\bar{x} - n\bar{x} = 0 , $$
vì $\bar{x}$ là tổng chia cho $n$. Theo @prop:sig-factor, $\sum z_i = \frac{1}{\sigma} \sum (x_i - \bar{x}) = 0$, nên trung bình của các $z_i$ là 0.

Trung bình của các $z_i$ là 0, nên độ lệch của các $z_i$ so với trung bình của chúng chính là các $z_i$. Phương sai của chúng là trung bình các bình phương của chúng. Theo @prop:sig-factor,
$$ \frac{1}{n} \sum_{i=1}^{n} z_i^2 = \frac{1}{\sigma^2} \cdot \frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2 = \frac{\sigma^2}{\sigma^2} = 1 . $$
Độ lệch chuẩn là căn bậc hai của phương sai, tức là bằng 1.
:::

Vậy phép chuyển từ giá trị sang điểm z dời trung bình về 0 và kéo giãn hoặc nén thang đo sao cho độ lệch chuẩn trở thành 1. Hình dạng của dãy giữ nguyên: trong @fig:zsc-scale các chấm giữ nguyên thứ tự và khoảng cách tương đối của chúng. Ở Chương 4, cùng phép chuyển này đã biến mọi đường cong chuẩn thành đường cong chuẩn tắc (@thm:nor-any).

::: pitfall pit:zsc-zero-sd (Không có độ phân tán thì không có điểm z)
Khi mọi giá trị của một dãy bằng nhau, độ lệch chuẩn bằng 0 và định nghĩa phải chia cho 0. Một dãy như vậy không có điểm z. Mỗi giá trị đều là trung bình, và không có độ phân tán nào để đo khoảng cách.
:::

::: pitfall pit:zsc-negative (Điểm z âm không phải là kết quả kém)
Một điểm z âm chỉ nói “dưới trung bình”. Với một dãy thời gian chạy hoặc một dãy giá cả, một giá trị dưới trung bình có thể là giá trị tốt hơn. Hãy đọc dấu cùng với ý nghĩa của dãy.
:::

::: check chk:zsc-scores
Một dãy khối lượng có trung bình 52 kg và độ lệch chuẩn 4 kg. (a) Tìm điểm z của 58 kg và của 47 kg. (b) Khối lượng nào có điểm z bằng $-2.5$?
:::
