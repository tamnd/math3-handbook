---
title: "Quy tắc hình thang cho hàm tuần hoàn"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/07-eums-trapezoid.md
source_hash: "df10ebdf"
translator: agent
reviewed_by: ""
---

## Khi mọi số hạng hiệu chỉnh bằng không

Cho $f$ trơn trên $\mathbb{R}$ với chu kỳ 1. Ta áp dụng quy tắc hình thang trên $[0, 1]$ với bước $\frac1n$. Vì $f(0) = f(1)$, quy tắc này là trung bình của $n$ giá trị. Trong @eq:eums-step, mỗi số hạng hiệu chỉnh chứa một hiệu $f^{(2j-1)}(1) - f^{(2j-1)}(0)$, và hiệu này bằng 0. Vậy sai số là $O(n^{-2m})$ với mọi $m$. Từ đó không suy ra được rằng sai số bằng 0. Công thức Euler-Maclaurin chỉ nói rằng sai số nhỏ hơn mọi lũy thừa của bước.

Nếu $f$ chỉnh hình trong một dải quanh trục thực, ta có thể tìm ra độ lớn thật sự. Công cụ là một hàm có các cực điểm tại các nút. Với $n \ge 1$, hàm $\frac{1}{e^{2\pi i n z} - 1}$ có các cực điểm đơn tại các điểm $\frac kn$, $k \in \mathbb{Z}$, và mỗi thặng dư là $\frac{1}{2\pi i n}$. Trong nửa mặt phẳng dưới, $|e^{2\pi i n z}| = e^{-2\pi n \operatorname{Im} z}$ lớn, và hàm này nhỏ. Trong nửa mặt phẳng trên, ta dùng đồng nhất thức
$$ \frac{1}{w - 1} = -1 - \frac{1}{w^{-1} - 1} , \qquad w \ne 0, 1 , $$ {#eq:eums-two-sides}
với $w = e^{2\pi i n z}$, và ở nửa này phân số cuối nhỏ. Số $-1$ đứng giữa cho ra tích phân.

::: theorem thm:eums-trapezoid-periodic (Quy tắc hình thang cho một hàm tuần hoàn) {lean="none: Mathlib chỉ có cận với đạo hàm cấp hai cho quy tắc này"}
Cho $a > 0$ và $M \ge 0$. Cho $f$ chỉnh hình trong dải $|\operatorname{Im} z| < a$, với $f(z + 1) = f(z)$ và $|f(z)| \le M$ trong dải đó. Khi đó với mỗi số nguyên $n \ge 1$
$$ \Big| \frac1n \sum_{k=0}^{n-1} f \Big( \frac kn \Big) - \int_0^1 f(x) \, dx \Big| \le \frac{2M}{e^{2\pi a n} - 1} . $$ {#eq:eums-trapezoid-periodic}
:::

::: proof
Cho $0 < b < a$, và gọi $R$ là hình chữ nhật có các cạnh đứng trên $\operatorname{Re} z = -\frac{1}{2n}$ và $\operatorname{Re} z = 1 - \frac{1}{2n}$, các cạnh ngang trên $\operatorname{Im} z = \pm b$. Có $n$ nút $\frac kn$ với $0 \le k \le n - 1$ nằm bên trong $R$, và không có nút nào nằm trên biên. Theo định lý thặng dư (@thm:res-residue-theorem),
$$ \frac1n \sum_{k=0}^{n-1} f \Big( \frac kn \Big) = \oint_{\partial R} \frac{f(z)}{e^{2\pi i n z} - 1} \, dz . $$
Hàm dưới dấu tích phân có chu kỳ 1, nên các tích phân trên hai cạnh đứng triệt tiêu lẫn nhau. Gọi $\ell_-$ và $\ell_+$ là cạnh dưới và cạnh trên, cả hai đi từ trái sang phải. Trên $\ell_+$ ta dùng @eq:eums-two-sides, và được
$$ \frac1n \sum_{k=0}^{n-1} f \Big( \frac kn \Big) = \int_{\ell_-} \frac{f(z)}{e^{2\pi i n z} - 1} \, dz + \int_{\ell_+} f(z) \, dz + \int_{\ell_+} \frac{f(z)}{e^{-2\pi i n z} - 1} \, dz . $$
Tích phân của $f$ trên $\ell_+$ là $\int_0^1 f(x) \, dx$, theo định lý Cauchy và tính tuần hoàn. Trong hai tích phân kia, giá trị tuyệt đối của mẫu số ít nhất bằng $e^{2\pi b n} - 1$, và các đường lấy tích phân có độ dài 1. Vậy hiệu có giá trị tuyệt đối không vượt quá $2M / (e^{2\pi b n} - 1)$. Cho $b \to a$.
:::

Số chữ số đúng tỉ lệ với $n$. Nếu $n$ tăng gấp đôi, cận xấp xỉ bằng bình phương của cận cũ. Theo biến $w = e^{2\pi i z}$, dải trở thành một hình vành khăn quanh đường tròn đơn vị, và các nút là các căn bậc $n$ của đơn vị. Đối với các hàm chỉnh hình trong một đĩa, N5 có một phát biểu tương tự trong @prop:cif-trapezoid-error.

::: example ex:eums-periodic-cosine (Một trường hợp nhanh và một trường hợp chậm)
Đặt $f(x) = \frac{1}{2 + \cos 2\pi x}$. Tích phân của nó trên $[0, 1]$ là $\frac{1}{\sqrt 3} = 0.5773502692$. Các cực điểm ở những chỗ có $\cos 2\pi z = -2$, tức là $z = \frac12 + k \pm i a$ với $k \in \mathbb{Z}$ và $a = \frac{\ln(2 + \sqrt 3)}{2\pi} = 0.2096$. Quy tắc cho giá trị lớn hơn tích phân những lượng sau đây.

| $n$ | Quy tắc | Quy tắc trừ tích phân |
| --- | --- | --- |
| 4 | $0.5833333333$ | $6.0 \cdot 10^{-3}$ |
| 8 | $0.5773809524$ | $3.1 \cdot 10^{-5}$ |
| 16 | $0.5773502700$ | $8.2 \cdot 10^{-10}$ |

Số $e^{-2\pi a}$ là $q = 2 - \sqrt 3 = 0.268$, và với $n$ chẵn, hiệu bằng $\frac{2}{\sqrt 3} \cdot \frac{q^n}{1 - q^n}$. Điều này suy ra từ chuỗi Fourier $f(x) = \frac{1}{\sqrt 3} \sum_k (-q)^{|k|} e^{2\pi i k x}$. Quy tắc với $n$ điểm không phân biệt được $e^{2\pi i k x}$ với 1 nếu $k$ là một bội của $n$, nên nó cộng các hệ số của tất cả các $k$ này. Dải kết thúc tại các cực điểm, ở gần đó $f$ không bị chặn. Vậy định lý áp dụng được với mỗi $a$ nhỏ hơn, và độ lớn chính xác $q^n$ cho thấy không thể lấy $a$ lớn hơn.
:::

@fig:eums-trapezoid so sánh hàm này với $e^x$ trên $[0, 1]$. Quy tắc cho $e^x$ có số hạng hiệu chỉnh $\frac{1}{12 n^2} (e - 1)$, và sai số của nó chỉ giảm 4 lần khi $n$ tăng gấp đôi.

::: figure fig:eums-trapezoid {fig=n23-eums-trapezoid width=0.8}
Sai số tuyệt đối của quy tắc hình thang với $n$ đoạn trên $[0, 1]$ cho $1/(2 + \cos 2\pi x)$ (chấm) và cho $e^x$ (vòng tròn). Trục sai số có thang lôgarit, và $n$ chạy từ 2 đến 24. Các điểm của hàm thứ nhất nằm gần một đường thẳng. Các sai số tại $n = 24$ là $2.2 \cdot 10^{-14}$ và $2.5 \cdot 10^{-4}$.
:::

## Quy tắc trên cả đường thẳng

Với một tích phân trên $\mathbb{R}$, không có đầu mút nào, và cũng không có số hạng hiệu chỉnh nào. Chứng minh vẫn như trước, nhưng hình chữ nhật trong @fig:eums-contour trở nên dài, và các cạnh đứng phải biến mất vì một lý do khác.

::: figure fig:eums-contour {fig=n23-eums-contour width=0.9}
Chu tuyến trong chứng minh của quy tắc hình thang. Hàm $f$ chỉnh hình ở giữa hai đường nét đứt $\operatorname{Im} z = \pm a$. Các cạnh ngang của hình chữ nhật nằm trên $\operatorname{Im} z = \pm b$ với $b < a$. Các cực điểm của $1/(e^{2\pi i z/h} - 1)$ là các nút $kh$, và mỗi cạnh đứng đi qua chính giữa hai nút.
:::

::: theorem thm:eums-trapezoid-line (Quy tắc hình thang trên đường thẳng) {lean="none: Mathlib chỉ có cận với đạo hàm cấp hai cho quy tắc này"}
Cho $a > 0$ và $M \ge 0$, và cho $f$ chỉnh hình trong dải $|\operatorname{Im} z| < a$. Giả sử với mỗi $b \in (0, a)$ ta có $f(x + iy) \to 0$ khi $|x| \to \infty$, đều với $|y| \le b$. Giả sử với mỗi số thực $b$ thỏa mãn $|b| < a$ ta có $\int_{-\infty}^{\infty} |f(x + ib)| \, dx \le M$. Khi đó với mỗi $h > 0$, các tổng $\sum_{k=-K}^{L} f(kh)$ có giới hạn khi $K, L \to \infty$, và
$$ \Big| h \sum_{k=-\infty}^{\infty} f(kh) - \int_{-\infty}^{\infty} f(x) \, dx \Big| \le \frac{2M}{e^{2\pi a / h} - 1} . $$ {#eq:eums-trapezoid-line}
:::

::: proof
Cho $0 < b < a$, và gọi $R$ là hình chữ nhật có các cạnh đứng trên $\operatorname{Re} z = -(K + \frac12) h$ và $\operatorname{Re} z = (L + \frac12) h$, các cạnh ngang trên $\operatorname{Im} z = \pm b$. Hàm $g(z) = \frac{1}{e^{2\pi i z/h} - 1}$ có thặng dư $\frac{h}{2\pi i}$ tại mỗi nút $kh$. Vậy
$$ h \sum_{k=-K}^{L} f(kh) = \oint_{\partial R} f(z) \, g(z) \, dz . $$
*Các cạnh đứng.* Trên các cạnh này, $e^{2\pi i z/h} = -e^{-2\pi \operatorname{Im} z / h}$ là số âm, nên $|g(z)| \le 1$. Độ dài của mỗi cạnh là $2b$, và $f \to 0$ đều. Vậy các tích phân này tiến tới 0 khi $K, L \to \infty$.

*Các cạnh ngang.* Trên cạnh dưới, $|g(z)| \le \frac{1}{e^{2\pi b/h} - 1}$. Trên cạnh trên, ta lại dùng @eq:eums-two-sides. Các tích phân trên toàn bộ hai đường thẳng hội tụ tuyệt đối theo giả thiết. Vậy giới hạn tồn tại, và
$$ h \sum_{k=-\infty}^{\infty} f(kh) = \int_{\operatorname{Im} z = -b} f(z) g(z) \, dz + \int_{\operatorname{Im} z = b} f(z) \, dz + \int_{\operatorname{Im} z = b} \frac{f(z)}{e^{-2\pi i z/h} - 1} \, dz . $$
Tích phân đầu và tích phân cuối có giá trị tuyệt đối không vượt quá $\frac{M}{e^{2\pi b/h} - 1}$. Tích phân ở giữa bằng $\int_{-\infty}^{\infty} f(x) \, dx$. Theo định lý Cauchy cho nửa trên của $R$, hiệu của hai tích phân này là giới hạn của các tích phân của $f$ trên hai đoạn đứng ngắn, và các tích phân đó tiến tới 0. Cho $b \to a$.
:::

::: remark rem:eums-line-hypotheses (Các giả thiết)
Cận của các tích phân đã bao hàm giả thiết thứ nhất, và nó làm cho tổng hội tụ tuyệt đối. Cho $|b| < a$ và $0 < \rho < a - |b|$. Giá trị $f(z)$ tại một điểm có $\operatorname{Im} z = b$ là trung bình của $f$ trên đĩa tâm $z$ bán kính $\rho$. Vậy $|f(z)|$ không vượt quá $\frac{1}{\pi \rho^2}$ nhân với tích phân của $|f|$ trên đĩa này, và tích phân của $|f|$ trên toàn dải không vượt quá $2aM$. Trong các ứng dụng, cả hai giả thiết đều dễ kiểm tra, nên ta giữ cả hai.
:::

::: example ex:eums-gauss-rule (Hàm Gauss)
Đặt $f(z) = e^{-z^2}$. Ta có $|f(x + ib)| = e^{b^2 - x^2}$, nên $\int |f(x + ib)| \, dx = \sqrt\pi \, e^{b^2}$, và có thể lấy mọi $a > 0$ với $M = \sqrt\pi \, e^{a^2}$. Cận xấp xỉ bằng $2 \sqrt\pi \, e^{a^2 - 2\pi a/h}$, và cách chọn tốt nhất là $a = \frac\pi h$. Khi đó
$$ \Big| h \sum_{k=-\infty}^{\infty} e^{-k^2 h^2} - \sqrt\pi \Big| \le \frac{2 \sqrt\pi \, e^{-\pi^2/h^2}}{1 - e^{-2\pi^2/h^2}} . $$ {#eq:eums-gauss-rule}
Với $h = 1$, tổng là $1.7726372048$, và $\sqrt\pi = 1.7724538509$. Quy tắc cho giá trị lớn hơn tích phân một lượng $1.83354 \cdot 10^{-4}$, và $2 \sqrt\pi \, e^{-\pi^2}$ cũng bằng $1.83354 \cdot 10^{-4}$. Bảy số hạng, với $|k| \le 3$, cho kết quả này đến bảy chữ số. Với $h = \frac12$, hiệu là $2.5 \cdot 10^{-17}$.
:::

Sự khớp nhau trong ví dụ có một lý do. Theo công thức tổng Poisson (@thm:psum-poisson) cho hàm $x \mapsto h f(hx)$, tổng $h \sum_k f(kh)$ bằng $\sum_k \hat f(k/h)$, trong đó $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi} dx$. Số hạng $k = 0$ là tích phân. Vậy sai số đến từ biến đổi Fourier tại $\pm\frac1h, \pm\frac2h, \dots$ Với hàm Gauss, $\hat f(\xi) = \sqrt\pi \, e^{-\pi^2 \xi^2}$, và hai số hạng với $k = \pm 1$ cho $2\sqrt\pi \, e^{-\pi^2/h^2}$. Một hàm chỉnh hình trong một dải rộng có biến đổi Fourier giảm nhanh, và đó là một cách thứ hai để hiểu định lý.

Đối với một hàm trên $\mathbb{R}$ giảm chậm, một phép đổi biến thường có ích. Với $x = \sinh u$, tích phân của $\frac{1}{1 + x^2}$ trở thành tích phân của $\frac{1}{\cosh u}$, một hàm giảm theo hàm mũ, và có thể dùng quy tắc với ít nút. Nhiều chương trình tính tích phân số dùng ý tưởng này [@trefethenweideman2014].

::: check chk:eums-trapezoid
1. Quy tắc với $n = 3$ cho giá trị nào đối với $f(x) = \cos^2 3\pi x$ trên $[0, 1]$? Vì sao kết quả này không mâu thuẫn với @thm:eums-trapezoid-periodic?
2. Với $f(x) = \frac{1}{\cosh x}$, tìm dải lớn nhất mà $f$ chỉnh hình trong đó. Bạn dự đoán sai số có độ lớn bao nhiêu với $h = \frac12$?
3. Giải thích vì sao các cạnh đứng trong @fig:eums-contour không được đi qua gần một nút.
:::
