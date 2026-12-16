---
title: "Một khoảng cho một trung bình"
source: content/S22-statistics/09-confidence-intervals/05-cfi-mean.md
source_hash: "fb813c9f"
translator: agent
reviewed_by: ""
---

Cùng ý tưởng đó cho một khoảng cho trung bình $\mu$ của tổng thể. Theo Chương 8, trung bình mẫu $\bar{x}$ có tâm $\mu$ và sai số chuẩn $\frac{\sigma}{\sqrt{n}}$, và với $n$ lớn, phân phối mẫu của nó gần với phân phối chuẩn.

## Các mẫu lớn

Theo @prop:cfi-level với $T = \bar{x}$ và $\operatorname{SE} = \frac{\sigma}{\sqrt{n}}$, khoảng $\bar{x} \pm z^{*}\frac{\sigma}{\sqrt{n}}$ chứa $\mu$ với xác suất $C$, khi phân phối mẫu của $\bar{x}$ là chuẩn. Ta không biết $\sigma$, nên ta dùng độ lệch chuẩn mẫu $s$ thay cho nó.

::: definition def:cfi-mean-interval (Khoảng cho một trung bình, mẫu lớn)
Với một mẫu ngẫu nhiên cỡ $n$ có trung bình $\bar{x}$ và độ lệch chuẩn mẫu $s$, khoảng tin cậy cho $\mu$ ở mức $C$ là
$$ \bar{x} - z^{*}\frac{s}{\sqrt{n}} \quad \text{đến} \quad \bar{x} + z^{*}\frac{s}{\sqrt{n}} . $$
:::

Mức tin cậy gần $C$ khi mẫu lớn, vì khi đó $s$ gần $\sigma$ và định lý giới hạn trung tâm áp dụng được. Một quy tắc thường dùng là $n \ge 30$, với $n$ lớn hơn nếu tổng thể bị lệch.

::: example ex:cfi-sleep (Số giờ ngủ)
Trong @ex:cfi-mean-margin, 64 học sinh có $\bar{x} = 7.1$ giờ và $s = 1.2$ giờ. Sai số chuẩn là 0.15 giờ. Khoảng 95% cho trung bình của tất cả học sinh là $7.1 \pm 0.294$, từ 6.81 đến 7.39 giờ.
:::

::: pitfall
Khoảng này nói về trung bình $\mu$, không nói về từng học sinh. Nó không nói rằng 95% học sinh ngủ từ 6.81 đến 7.39 giờ. Với $s = 1.2$, nhiều học sinh ngủ ít hơn 6 giờ hoặc nhiều hơn 8 giờ.
:::

## Các mẫu nhỏ và phân phối $t$ của Student

Với một mẫu nhỏ, $s$ có thể cách xa $\sigma$. Khi đó khoảng dùng $z^{*}$ quá ngắn, và nó chứa $\mu$ ít thường xuyên hơn mức được tuyên bố. Năm 1908, William Gosset, người viết dưới tên Student, tìm ra cách hiệu chỉnh cho các mẫu lấy từ một tổng thể chuẩn.

::: remark rem:cfi-t (Phân phối t của Student)
Giả sử $\bar{x}$ và $s$ đến từ một mẫu ngẫu nhiên cỡ $n$ lấy từ một tổng thể có phân phối chuẩn với trung bình $\mu$. Khi đó $t = \frac{\bar{x} - \mu}{s/\sqrt{n}}$ có một phân phối chỉ phụ thuộc vào $n$. Đó là **phân phối t** với $n - 1$ **bậc tự do**. Đường cong của nó là một hình chuông có tâm tại 0, thấp hơn đường cong chuẩn ở giữa và có đuôi dày hơn. Khi $n$ tăng, nó tiến gần đến đường cong chuẩn tắc. Ta dùng các sự kiện này mà không chứng minh.
:::

@fig:cfi-t so sánh các đường cong $t$ với đường cong chuẩn. Giá trị tới hạn $t^{*}$ ứng với mức $C$ là số sao cho diện tích dưới đường cong $t$ giữa $-t^{*}$ và $t^{*}$ bằng $C$. Bảng sau được tính từ công thức của đường cong $t$, bằng tích phân số và phương pháp chia đôi.

::: figure fig:cfi-t {fig=s22-cfi-t width=1}
Đường cong $t$ với 2 bậc tự do (nét liền, có màu), với 9 bậc tự do (nét đứt), và đường cong chuẩn tắc (màu đen). Càng ít bậc tự do, đuôi càng dày.
:::

| Bậc tự do | 4 | 9 | 19 | 29 | chuẩn |
| --- | --- | --- | --- | --- | --- |
| $t^{*}$ cho 90% | 2.132 | 1.833 | 1.729 | 1.699 | 1.645 |
| $t^{*}$ cho 95% | 2.776 | 2.262 | 2.093 | 2.045 | 1.960 |
| $t^{*}$ cho 99% | 4.604 | 3.250 | 2.861 | 2.756 | 2.576 |

Với một mẫu nhỏ từ một tổng thể gần chuẩn, khoảng là $\bar{x} \pm t^{*}\frac{s}{\sqrt{n}}$ với $n - 1$ bậc tự do. Với $n = 30$, giá trị 2.045 gần 1.960, nên các mẫu lớn có thể dùng $z^{*}$.

::: example ex:cfi-bread (Mười ổ bánh mì)
Một người làm bánh cân 10 ổ bánh mì của một ngày, tính bằng gam: 498, 503, 495, 507, 501, 492, 499, 505, 496, 504. Số liệu này là giả định. Trung bình là $\bar{x} = 500.0$ g, và độ lệch chuẩn mẫu là $s \approx 4.83$ g. Sai số chuẩn là $\frac{4.83}{\sqrt{10}} \approx 1.53$ g. Với 9 bậc tự do, $t^{*} = 2.262$, và khoảng 95% là $500.0 \pm 3.46$, từ 496.5 đến 503.5 g. Giá trị $z^{*} = 1.96$ sẽ cho khoảng ngắn hơn $500.0 \pm 2.99$, tức là khẳng định nhiều hơn những gì số liệu cho thấy.
:::

::: check chk:cfi-mean
1. Một mẫu cỡ 100 có $\bar{x} = 40$ và $s = 5$. Tìm khoảng tin cậy 95% cho $\mu$.
2. Một mẫu gồm 5 giá trị từ một tổng thể chuẩn có $\bar{x} = 12$ và $s = 2$. Tìm khoảng 95% với $t^{*}$.
3. Vì sao $t^{*}$ lớn hơn $z^{*}$ ở cùng một mức?
:::
