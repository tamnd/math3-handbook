---
title: "Biến đổi Mellin"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/02-melh-transform.md
source_hash: "ed153cc9"
translator: agent
reviewed_by: ""
---

## Định nghĩa và dải

Một hàm $f \colon (0, \infty) \to \mathbb{C}$ là *khả tích địa phương* nếu $f$ đo được và khả tích trên mỗi khoảng $[\alpha, \beta]$ với $0 < \alpha < \beta < \infty$. Không có đòi hỏi gì ở gần 0 hay ở gần $\infty$.

::: definition def:melh-transform (Biến đổi Mellin) {lean="none: Mathlib có biến đổi này và sự hội tụ của biến đổi; mối liên kết sẽ có cùng với tệp Lean của tập này"}
Cho $f$ khả tích địa phương trên $(0, \infty)$. **Biến đổi Mellin** của $f$ là
$$ f^*(s) = \int_0^\infty f(x) \, x^{s-1} \, dx $$ {#eq:melh-transform}
tại mỗi $s \in \mathbb{C}$ mà tích phân hội tụ tuyệt đối. Nếu mọi điểm của một dải mở $a < \operatorname{Re} s < b$ đều như vậy, với $-\infty \le a < b \le \infty$, thì dải lớn nhất có tính chất này là **dải cơ bản** (fundamental strip) của $f$.
:::

Ở đây dấu sao là một phần của tên gọi của biến đổi. Dấu sao không phải là ký hiệu của liên hợp phức, cũng không phải là ký hiệu của toán tử liên hợp. Vì $|x^{s-1}| = x^{\operatorname{Re} s - 1}$, sự hội tụ tuyệt đối chỉ phụ thuộc $\sigma = \operatorname{Re} s$. Với $\sigma_1 \le \sigma \le \sigma_2$ ta có
$$ x^{\sigma - 1} \le x^{\sigma_1 - 1} + x^{\sigma_2 - 1} , $$ {#eq:melh-convex}
vì số hạng thứ nhất lớn hơn hoặc bằng vế trái với $x \le 1$, còn số hạng thứ hai lớn hơn hoặc bằng vế trái với $x \ge 1$. Vậy tập các $\sigma$ tốt là một khoảng, và cụm từ “dải lớn nhất” có nghĩa. Các đầu mút của khoảng này có thể tốt hoặc không; chúng không thuộc dải.

::: proposition prop:melh-strip (Sự hội tụ và tính chỉnh hình) {lean="none: Mathlib có tính chỉnh hình của biến đổi Mellin; mối liên kết sẽ có cùng với tệp Lean của tập này"}
Cho $f$ khả tích địa phương trên $(0, \infty)$.

1. Cho $a < b$ là các số thực sao cho $f(x) = O(x^{-a})$ khi $x \to 0+$ và $f(x) = O(x^{-b})$ khi $x \to \infty$. Khi đó tích phân @eq:melh-transform hội tụ tuyệt đối với $a < \operatorname{Re} s < b$.
2. Trên dải cơ bản, $f^*$ chỉnh hình, với $(f^*)'(s) = \int_0^\infty f(x) \ln x \; x^{s-1} \, dx$. Trên mỗi dải đóng $\sigma_1 \le \operatorname{Re} s \le \sigma_2$ nằm trong dải cơ bản, $f^*$ bị chặn.
:::

::: proof
*Phần 1.* Đặt $\sigma = \operatorname{Re} s$. Có $0 < \alpha < \beta$ và $C$ sao cho $|f(x)| \le C x^{-a}$ với $x \le \alpha$ và $|f(x)| \le C x^{-b}$ với $x \ge \beta$. Tích phân của $x^{\sigma - a - 1}$ trên $(0, \alpha)$ và tích phân của $x^{\sigma - b - 1}$ trên $(\beta, \infty)$ hữu hạn, vì $\sigma > a$ và $\sigma < b$. Trên $[\alpha, \beta]$, hàm $f$ khả tích và $x^{\sigma - 1}$ bị chặn.

*Phần 2.* Với $\sigma_1 \le \operatorname{Re} s \le \sigma_2$, hàm dưới dấu tích phân không vượt quá $|f(x)| (x^{\sigma_1 - 1} + x^{\sigma_2 - 1})$ về môđun, theo @eq:melh-convex. Hàm này khả tích và không phụ thuộc $s$. Tích phân của hàm này là một cận cho $f^*$, và theo @lem:gmfn-parameter, $f^*$ chỉnh hình và ta có thể lấy đạo hàm dưới dấu tích phân.
:::

Vậy dáng điệu ở gần 0 quyết định đầu bên trái của dải, còn dáng điệu ở gần $\infty$ quyết định đầu bên phải. Một hàm nhỏ ở gần $\infty$ có dải kéo xa về bên phải. @fig:melh-strips cho thấy sáu dải.

::: figure fig:melh-strips {fig=n23-melh-strips width=0.85}
Dải cơ bản của sáu hàm, vẽ thành các khoảng của $\operatorname{Re} s$. Một vòng tròn rỗng là một đầu mút không thuộc dải, còn một mũi tên có nghĩa là dải không có đầu mút ở phía ấy. Lũy thừa của $x$ tại 0 cho đầu bên trái, và lũy thừa tại $\infty$ cho đầu bên phải.
:::

Một lũy thừa $x^\lambda$ không có biến đổi Mellin: ở gần 0 tích phân cần $\operatorname{Re} s > -\lambda$, còn ở gần $\infty$ tích phân cần $\operatorname{Re} s < -\lambda$.

## Các quy tắc và một bảng

Cho $f$ và $g$ có các biến đổi $f^*$ và $g^*$. Các quy tắc trong bảng có được từ một phép thế hoặc từ một phép tích phân từng phần.

| Hàm | Biến đổi | Điều kiện |
| --- | --- | --- |
| $f(\lambda x)$ | $\lambda^{-s} f^*(s)$ | $\lambda > 0$ |
| $x^c f(x)$ | $f^*(s + c)$ | $c \in \mathbb{C}$ |
| $f(x^p)$ | $\frac{1}{\lvert p \rvert} f^*\big( \frac sp \big)$ | $p$ thực, $p \ne 0$ |
| $f(x) \ln x$ | $(f^*)'(s)$ | $s$ thuộc dải cơ bản |
| $x f'(x)$ | $-s f^*(s)$ | xem bên dưới |
| $\int_0^\infty f(y) \, g\big( \frac xy \big) \, \frac{dy}{y}$ | $f^*(s) \, g^*(s)$ | $s$ tốt đối với $f$ và đối với $g$ |

Mỗi dòng đúng tại các điểm $s$ mà biến đổi ở vế phải của dòng ấy hội tụ tuyệt đối. Về dòng thứ nhất và dòng thứ ba, xem @exr:melh-rules. Với $p = -1$, dòng thứ ba nói rằng $f(\frac1x)$ có biến đổi $f^*(-s)$. Vậy $0$ và $\infty$ đổi chỗ cho nhau, và mỗi phát biểu về một đầu cho một phát biểu về đầu kia.

*Quy tắc cho* $x f'(x)$. Cho $f$ khả vi liên tục, và giả sử các biến đổi của $f$ và của $x f'(x)$ hội tụ tuyệt đối tại $s$. Đạo hàm của $f(x) x^s$ là $(x f'(x) + s f(x)) x^{s-1}$, và hàm này khả tích. Vậy $f(x) x^s$ có giới hạn khi $x \to 0+$ và khi $x \to \infty$. Cả hai giới hạn bằng 0, vì nếu trái lại thì $|f(x) x^{s-1}|$ sẽ không nhỏ hơn $\frac{\varepsilon}{x}$ ở gần đầu tương ứng, và tích phân của hàm ấy sẽ là vô hạn. Do đó $\int_0^\infty (x f' + s f) x^{s-1} \, dx = 0$.

*Quy tắc cho tích.* Đặt $\sigma = \operatorname{Re} s$. Với $x = yz$ trong tích phân bên trong, @thm:fub-tonelli cho
$$ \int_0^\infty \int_0^\infty |f(y)| \, \Big| g \Big( \frac xy \Big) \Big| \, x^{\sigma - 1} \, dx \, \frac{dy}{y} = \int_0^\infty |f(y)| \, y^{\sigma - 1} \, dy \int_0^\infty |g(z)| \, z^{\sigma - 1} \, dz < \infty . $$
Vậy tích phân theo $y$ hội tụ tuyệt đối với hầu hết mọi $x$. Theo @thm:fub-fubini, cũng phép tính ấy khi bỏ các dấu môđun cho $f^*(s) g^*(s)$.

Các biến đổi đầu tiên cần biết là như sau.

| $f(x)$ | $f^*(s)$ | Dải cơ bản |
| --- | --- | --- |
| $e^{-x}$ | $\Gamma(s)$ | $\operatorname{Re} s > 0$ |
| $\frac{1}{1 + x}$ | $\frac{\pi}{\sin \pi s}$ | $0 < \operatorname{Re} s < 1$ |
| $\frac{1}{1 + x^2}$ | $\frac{\pi}{2 \sin (\pi s/2)}$ | $0 < \operatorname{Re} s < 2$ |
| $\frac{1}{e^x - 1}$ | $\Gamma(s) \zeta(s)$ | $\operatorname{Re} s > 1$ |

Hai biến đổi đầu là @exr:melh-two. Biến đổi thứ ba có được từ biến đổi thứ hai với $p = 2$. Đối với biến đổi cuối cùng, ta viết $\frac{1}{e^x - 1} = \sum_{n \ge 1} e^{-nx}$ và lấy tích phân theo từng số hạng, như trong @sec:melh-opening.

::: pitfall pit:melh-strip (Một biến đổi là một hàm cùng với một dải)
Cho $f(x) = \frac{1}{1 + x}$ và $g(x) = -\frac{x}{1 + x}$. Quy tắc cho $x^c f(x)$ với $c = 1$ cho ta $g^*(s) = -f^*(s + 1) = -\frac{\pi}{\sin \pi(s + 1)} = \frac{\pi}{\sin \pi s}$. Vậy $f$ và $g$ có cùng một công thức, nhưng công thức này đúng cho $f$ trong $0 < \operatorname{Re} s < 1$ và đúng cho $g$ trong $-1 < \operatorname{Re} s < 0$. Không có dải nào chung cho cả hai. Từ công thức mà không có dải của công thức, ta không thể tìm ra hàm.
:::

Ở đây $g = f - 1$. Ta có thể nói rằng hằng số $1$ “có biến đổi 0”, vì các tích phân của hằng số này trên $(0, 1)$ và $(1, \infty)$ là $\frac1s$ và $-\frac1s$ trong những nửa mặt phẳng khác nhau. Ta không dùng cách nói này.

## Một biến đổi Fourier theo lôgarit

Với $x = e^{-u}$, $dx = -x \, du$, một phép nhân trên $x$ trở thành một phép tịnh tiến trên $u$. Với $s = c + it$ ta được
$$ f^*(c + it) = \int_{-\infty}^\infty f(e^{-u}) \, e^{-cu} \, e^{-itu} \, du = \hat h_c \Big( \frac{t}{2\pi} \Big) , \qquad h_c(u) = f(e^{-u}) \, e^{-cu} . $$ {#eq:melh-fourier}
Vậy trên mỗi đường thẳng đứng, biến đổi Mellin là một [[fourier-transform|biến đổi Fourier]]. Thừa số $e^{-cu}$ là cái giá phải trả cho một hàm không nhỏ ở cả hai đầu, và dải gồm các $c$ mà $h_c$ khả tích, không kể hai mép của dải. Theo biến $u$, biến đổi là $\int_{-\infty}^\infty e^{-su} f(e^{-u}) \, du$, tức là tích phân Laplace trên cả đường thẳng thay cho $[0, \infty)$.

Theo bổ đề Riemann-Lebesgue (@thm:ftr-riemann-lebesgue), $f^*(c + it) \to 0$ khi $|t| \to \infty$, với mỗi $c$ trong dải.

::: check chk:melh-transform
1. Tìm dải cơ bản của $\frac{x^2}{1 + x^5}$ và của $e^{-1/x}$.
2. Biến đổi Mellin của $e^{-1/x}$ là gì?
3. Tính biến đổi của $x e^{-x}$ theo hai cách: bằng quy tắc cho $x^c f(x)$ và bằng quy tắc cho $x f'(x)$.
:::
