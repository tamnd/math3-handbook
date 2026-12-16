---
title: "Hình dạng chuẩn"
source: content/S22-statistics/08-sampling-distributions/05-sdi-clt.md
source_hash: "81776c7e"
translator: agent
reviewed_by: ""
---

Mục 3 và Mục 4 đã cho tâm và độ phân tán của $\hat{p}$ và $\bar{x}$. Để tính xác suất, ta còn cần hình dạng. Trong mọi hình vẽ của ta, hình dạng đều gần với đường cong chuẩn của Chương 4, kể cả với một con xúc xắc. Đây không phải là tình cờ.

## Từ một tổng thể lệch đến một hình chuông

Tổng thể của một con xúc xắc là phẳng. Nhiều tổng thể thực tế bị lệch. Đây là một ví dụ giả định.

::: example ex:sdi-sport (Số giờ chơi thể thao)
Trong một trường giả định, học sinh chơi thể thao từ 0 đến 6 giờ một tuần, tính theo giờ nguyên, với các tỉ lệ $0.30, 0.25, 0.15, 0.10, 0.08, 0.07, 0.05$ cho 0, 1, ..., 6 giờ. Trung bình là $\mu = 0.25 + 0.30 + 0.30 + 0.32 + 0.35 + 0.30 = 1.82$ giờ, và độ lệch chuẩn là $\sigma \approx 1.81$ giờ. Phân phối có đỉnh tại 0 và một cái đuôi dài về bên phải.
:::

@fig:sdi-skewed cho thấy phân phối mẫu chính xác của $\bar{x}$ với $n = 1$, 4 và 16. Với $n = 4$, đuôi bên phải ngắn hơn. Với $n = 16$, các cột gần như bám theo đường cong chuẩn có tâm $\mu$ và độ lệch chuẩn $\frac{\sigma}{\sqrt{16}} \approx 0.45$. Điều này đúng một cách tổng quát, và nó là một trong những kết quả chính của xác suất.

::: figure fig:sdi-skewed {fig=s22-sdi-skewed width=1}
Phân phối mẫu chính xác của số giờ chơi thể thao trung bình trong ngôi trường giả định của @ex:sdi-sport. (a) $n = 1$, chính là tổng thể. (b) $n = 4$. (c) $n = 16$, với đường cong chuẩn có trung bình 1.82 và độ lệch chuẩn $\frac{1.81}{4} \approx 0.45$. Đường nét đứt đánh dấu $\mu = 1.82$.
:::

::: remark rem:sdi-clt (Định lý giới hạn trung tâm)
Lấy các mẫu ngẫu nhiên cỡ $n$ có hoàn lại từ một tổng thể có trung bình $\mu$ và độ lệch chuẩn $\sigma > 0$. Khi $n$ lớn, phân phối mẫu của $\bar{x}$ gần với phân phối chuẩn có trung bình $\mu$ và độ lệch chuẩn $\frac{\sigma}{\sqrt{n}}$. Cụ thể, với mọi $z$, xác suất $P\left(\frac{\bar{x} - \mu}{\sigma/\sqrt{n}} \le z\right)$ gần với $\Phi(z)$, và hiệu của chúng dần tới 0 khi $n$ tăng. Đây là **định lý giới hạn trung tâm**. Ta dùng nó mà không chứng minh, vì phép chứng minh cần nhiều công cụ hơn những gì cuốn sách này có.
:::

Định lý không nói gì về hình dạng của tổng thể. Chiều cao, thu nhập, số giờ chơi thể thao, hay các số 0 và 1, đều cho các trung bình mẫu có hình chuông, nếu mẫu đủ lớn. Với một tỉ lệ mẫu, tổng thể là một dãy các số 0 và 1, nên định lý áp dụng được cho $\hat{p}$ với tâm $p$ và độ lệch chuẩn $\sqrt{\frac{p(1 - p)}{n}}$.

## Xác suất từ đường cong chuẩn

Nhờ định lý giới hạn trung tâm, một xác suất về $\hat{p}$ hay $\bar{x}$ trở thành một diện tích dưới đường cong chuẩn. Ta đổi thống kê thành một điểm $z$ bằng cách trừ đi tâm của nó và chia cho sai số chuẩn của nó.

::: example ex:sdi-poll-tail (Một cuộc thăm dò 1000 người)
Ở một thị trấn, đúng một nửa số cử tri ủng hộ một công viên mới. Một cuộc thăm dò hỏi ngẫu nhiên 1000 cử tri. Xác suất để $\hat{p} \ge 0.52$ là bao nhiêu? Ở đây $\operatorname{SE}(\hat{p}) \approx 0.0158$, nên 0.52 có điểm $z$ là $\frac{0.52 - 0.5}{0.0158} \approx 1.265$. Đường cong chuẩn cho $1 - \Phi(1.265) \approx 0.103$. Xác suất nhị thức chính xác để có 520 người trở lên là khoảng 0.109.
:::

Vậy một cuộc thăm dò có thể cho thấy 52% ủng hộ khi giá trị thật là 50%, khoảng một lần trong mười. @fig:sdi-poll cho thấy các cột của phân phối chính xác và đường cong chuẩn. Rất khó phân biệt chúng.

::: figure fig:sdi-poll {fig=s22-sdi-poll width=1}
Phân phối mẫu của $\hat{p}$ cho một cuộc thăm dò 1000 cử tri với $p = 0.5$, cùng đường cong chuẩn. Các cột sẫm màu hơn là các mẫu có $\hat{p} \ge 0.52$. Tổng xác suất của chúng vào khoảng 0.109, và diện tích dưới đường cong chuẩn ở bên phải 0.52 vào khoảng 0.103.
:::

::: proposition prop:sdi-95 (Quy tắc 95% cho một thống kê)
Nếu một thống kê có phân phối mẫu chuẩn với tâm $c$ và sai số chuẩn $\operatorname{SE}$, thì xác suất để nó nằm giữa $c - 1.96\operatorname{SE}$ và $c + 1.96\operatorname{SE}$ là 0.95.
:::

::: proof
Thống kê $T$ nằm trong khoảng đó đúng khi điểm $z$ của nó, $\frac{T - c}{\operatorname{SE}}$, nằm giữa $-1.96$ và 1.96. Với phân phối chuẩn, xác suất này là $\Phi(1.96) - \Phi(-1.96) = 0.95$, như ở Chương 4.
:::

Với cuộc thăm dò 1000 cử tri, $1.96 \operatorname{SE} \approx 0.031$. Vậy trong khoảng 95% tất cả các cuộc thăm dò như vậy, $\hat{p}$ cách $p$ không quá 3.1 điểm phần trăm. Xác suất nhị thức chính xác là khoảng 0.946. Sự kiện này là nền tảng của các khoảng tin cậy ở Chương 9.

## Khi nào $n$ đủ lớn?

Với tỉ lệ mẫu, một quy tắc thường dùng là đường cong chuẩn là một xấp xỉ tốt khi $np \ge 10$ và $n(1 - p) \ge 10$ [@diez2019]. Như vậy, ta chờ đợi ít nhất 10 lần thành công và ít nhất 10 lần thất bại. Với một trung bình mẫu, tổng thể càng lệch thì $n$ phải càng lớn. Với một tổng thể đối xứng như một con xúc xắc, $n = 5$ thường là đủ, như @fig:sdi-dice cho thấy.

::: pitfall
Một biến cố hiếm cần một mẫu lớn. Với $p = 0.05$ và $n = 20$, số lần thành công $X$ nhận các giá trị $0, 1, 2, 3, 4$ với các xác suất khoảng $0.358, 0.377, 0.189, 0.060, 0.013$. Phân phối này khác xa một hình chuông. Đường cong chuẩn có trung bình 1 và độ lệch chuẩn $\sqrt{20 \cdot 0.05 \cdot 0.95} \approx 0.97$ cho xác suất khoảng 0.15 cho các giá trị nhỏ hơn 0, vốn không thể xảy ra. Ở đây $np = 1$, thấp hơn 10 rất nhiều.
:::

::: check chk:sdi-clt
1. Một tổng thể có $\mu = 60$ và $\sigma = 12$. Với các mẫu cỡ $n = 36$, hãy dùng đường cong chuẩn để tìm xác suất để $\bar{x}$ lớn hơn 63. Dùng $\Phi(1.5) \approx 0.933$.
2. Đường cong chuẩn có phải là một xấp xỉ tốt cho $\hat{p}$ với $n = 50$ và $p = 0.1$ không? Hãy dùng quy tắc kinh nghiệm.
3. Với một cuộc thăm dò 1000 cử tri và $p = 0.5$, trong khoảng 95% tất cả các mẫu, $\hat{p}$ nằm giữa hai giá trị nào?
:::
