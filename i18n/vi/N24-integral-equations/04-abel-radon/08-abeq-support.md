---
title: "Các đường thẳng không cắt một hình tròn"
source: content/N24-integral-equations/04-abel-radon/08-abeq-support.md
source_hash: "6631ff36"
translator: agent
reviewed_by: ""
---

Một vật hấp thụ mạnh, chẳng hạn một mảnh kim loại, che khuất mọi thứ trên các đường thẳng đi qua nó. Ta còn có thể tìm mật độ ở xung quanh vật đó từ các đường thẳng không cắt nó hay không? Theo @ex:abeq-interior, bài toán đối lại không giải được: các đường thẳng cắt một hình tròn không xác định hàm ở trong hình tròn. Với các đường thẳng không cắt một hình tròn, câu trả lời là “có”. Ý tưởng là khai triển $f$ thành một chuỗi Fourier theo góc. Khi đó mỗi hệ số thỏa mãn một phương trình loại Abel của chính nó.

Với một hàm Borel bị chặn $f$ có $f(x) = 0$ khi $|x| \ge b$ và với $l \in \mathbb{Z}$, đặt
$$ f_l(r) = \frac{1}{2\pi} \int_0^{2\pi} f(r \cos \vartheta, r \sin \vartheta) \, e^{-il\vartheta} \, d\vartheta , \qquad g_l(p) = \frac{1}{2\pi} \int_0^{2\pi} Rf(\varphi, p) \, e^{-il\varphi} \, d\varphi . $$ {#eq:abeq-angle-coefficients}
Ta cũng cần các đa thức Chebyshev $T_n$, với $T_n(\cos \psi) = \cos n\psi$ (@def:sw-chebyshev-polynomial). Vậy $T_0 = 1$, $T_1(x) = x$ và $T_2(x) = 2x^2 - 1$. Theo $T_{n + 1}(x) = 2x \, T_n(x) - T_{n - 1}(x)$, mỗi $T_n$ là một đa thức, nên $T_n$ cũng có giá trị với $|x| > 1$.

::: theorem thm:abeq-cormack (Công thức Cormack) {lean="none: Mathlib không có biến đổi Radon"}
Cho $f$ là một hàm Borel bị chặn trên $\mathbb{R}^2$ với $f(x) = 0$ khi $|x| \ge b$. Với $l \in \mathbb{Z}$ và $0 \le p < b$,
$$ g_l(p) = 2 \int_p^b f_l(r) \, T_{|l|} \Big( \frac pr \Big) \frac{r}{\sqrt{r^2 - p^2}} \, dr , $$ {#eq:abeq-cormack}
và $g_l(-p) = (-1)^l g_l(p)$. Với $|p| \ge b$, ta có $g_l(p) = 0$.
:::

Đây là **công thức Cormack**. Với $l = 0$, công thức này là @eq:abeq-radial-transform cho trung bình của $f$ trên các đường tròn.

::: proof
Ta viết các điểm của mặt phẳng dưới dạng số phức. Điểm $t$ của đường thẳng là $e^{i\varphi}(p + it)$. Với $t \ne 0$, đặt $p + it = r e^{i\psi}$ với $r = \sqrt{p^2 + t^2}$ và $|\psi| \le \frac\pi2$. Khi đó $\cos \psi = \frac pr$, và $\psi$ đổi dấu cùng với $t$. Với $t$ cố định, hàm $f(e^{i\varphi} r e^{i\psi})$ của $\varphi$ là $f(r e^{i\vartheta})$ với $\vartheta = \varphi + \psi$. Vậy
$$ \frac{1}{2\pi} \int_0^{2\pi} f \big( e^{i\varphi}(p + it) \big) \, e^{-il\varphi} \, d\varphi = e^{il\psi} f_l(r) . $$
Hàm $f$ bị chặn, và chỉ các $t$ với $|t| \le b$ là đáng kể. Vậy định lý Fubini cho phép ta lấy tích phân theo $t$ trước hoặc sau, và
$$ g_l(p) = \int_{-\infty}^\infty f_l \big( \sqrt{p^2 + t^2} \big) \, e^{il\psi(t)} \, dt = 2 \int_0^\infty f_l \big( \sqrt{p^2 + t^2} \big) \cos(l\psi(t)) \, dt . $$
Ở đây $\cos(l\psi) = \cos(|l|\psi) = T_{|l|}(\frac pr)$. Phép thế $r = \sqrt{p^2 + t^2}$ cho @eq:abeq-cormack.

Theo @eq:abeq-even, $Rf(\varphi, -p) = Rf(\varphi + \pi, p)$. Thay $\varphi$ bằng $\varphi - \pi$ trong tích phân của $g_l(-p)$. Thừa số $e^{il\pi} = (-1)^l$ được đưa ra ngoài. Một đường thẳng với $|p| \ge b$ không gặp điểm nào có $|x| < b$.
:::

::: example ex:abeq-off-center (Một hình tròn không nằm ở tâm)
Cho $f = 1$ trên hình tròn tâm $(c, 0)$ bán kính $\rho < c$, và bằng 0 ở ngoài, với $c = 0.5$ và $\rho = 0.3$. Đường tròn $|x| = r$ cắt hình tròn này nếu $|r - c| < \rho$, tại các điểm có $|\vartheta| < \beta$, trong đó $\cos \beta = \frac{r^2 + c^2 - \rho^2}{2rc}$. Vậy $f_l(r) = \frac{\sin l\beta}{l\pi}$ với $l \ne 0$. Mặt khác, tâm $(c, 0)$ ở khoảng cách $|p - c \cos \varphi|$ đến đường thẳng, nên
$$ Rf(\varphi, p) = 2 \sqrt{\rho^2 - (p - c \cos \varphi)^2} $$
nếu số dưới dấu căn dương, và bằng 0 trong trường hợp còn lại. Hai vế của @eq:abeq-cormack là hai tích phân khác nhau, một tích phân theo $r$ và một tích phân theo $\varphi$. Chương trình tính cả hai, và chúng trùng nhau ở mọi chữ số trong bảng.

| $p$ | 0.1 | 0.3 | 0.5 | 0.7 |
| --- | --- | --- | --- | --- |
| $g_1(p)$ | 0.0442 | 0.1661 | 0.1586 | 0.0696 |
| $g_2(p)$ | -0.1385 | 0.0055 | 0.0810 | 0.0590 |

Hình tròn này có $r \ge 0.2$, nên $f_1(0.1) = f_2(0.1) = 0$. Nhưng $g_1(0.1)$ và $g_2(0.1)$ khác 0. Đường thẳng ở khoảng cách $0.1$ đến 0 gặp cả các điểm nằm xa điểm 0 hơn.
:::

::: theorem thm:abeq-support (Định lý về giá cho biến đổi Radon) {lean="none: Mathlib không có biến đổi Radon"}
Cho $f$ là một hàm liên tục trên $\mathbb{R}^2$ có giá compact, và cho $a \ge 0$. Nếu $Rf(\varphi, p) = 0$ với mọi $\varphi$ và mọi $p$ có $|p| > a$, thì $f(x) = 0$ với mọi $x$ có $|x| > a$.
:::

Đây là **định lý về giá cho biến đổi Radon** trong mặt phẳng. Các đường thẳng có $|p| > a$ là các đường thẳng không cắt hình tròn đóng $|x| \le a$ (@fig:abeq-hole). Với hình tròn mở, ta còn có các đường thẳng có $|p| = a$. Điều đó không tạo ra khác biệt, vì $Rf$ liên tục.

::: figure fig:abeq-hole {fig=n24-abeq-hole width=0.62}
Một hình tròn và các đường thẳng không cắt nó. Hàm $f$ khác 0 trong miền sáng và chưa biết trong hình tròn tối. Các đường thẳng không cắt hình tròn xác định $f$ ở ngoài hình tròn.
:::

::: proof
Kế hoạch gồm ba bước. Thứ nhất, mỗi $g_l$ bằng 0 với $p > a$, nên @eq:abeq-cormack là một phương trình đối với $f_l$ có vế phải 0. Thứ hai, theo các biến của @eq:abeq-outside, đây là phương trình Abel với nhân tổng quát, và phương trình này chỉ có nghiệm 0. Thứ ba, một hàm liên tục trên một đường tròn bằng 0 nếu mọi hệ số Fourier của nó bằng 0.

*Phần 1.* Cho $f(x) = 0$ với $|x| \ge b$. Nếu $b \le a$, thì không có gì phải chứng minh. Vậy cho $b > a$, và chọn $a'$ với $a < a' < b$. Ta chỉ ra rằng $f(x) = 0$ với $a' \le |x| \le b$. Vì $a'$ tùy ý, đây chính là định lý.

Cho $l \in \mathbb{Z}$. Theo @eq:abeq-angle-coefficients, $g_l(p) = 0$ với $p > a$. Hàm $f_l$ liên tục, vì $f$ liên tục đều.

*Phần 2.* Đặt $s = b^2 - r^2$, $t = b^2 - p^2$, $T = b^2 - a'^2$ và $u(s) = f_l(\sqrt{b^2 - s})$. Với $a' \le p \le b$, công thức @eq:abeq-cormack trở thành
$$ \int_0^t \frac{k(t, s)}{\sqrt{t - s}} \, u(s) \, ds = 0 , \qquad k(t, s) = T_{|l|} \left( \sqrt{\frac{b^2 - t}{b^2 - s}} \right) , \qquad 0 < t < T . $$ {#eq:abeq-support-kernel}
Với $0 \le s \le t \le T$, các số $b^2 - t$ và $b^2 - s$ nằm giữa $a'^2$ và $b^2$. Vậy thương dưới dấu căn nằm giữa $\frac{a'^2}{b^2} > 0$ và 1. Do đó $k$ và $\partial_1 k$ liên tục trên tam giác đóng. Trên đường chéo, $k(t, t) = T_{|l|}(1) = 1$. Theo phần 2 của @thm:abeq-general với $\alpha = \frac12$, phương trình chỉ có một nghiệm trong $L^1(0, T)$. Nghiệm đó là $u = 0$. Vậy $f_l(r) = 0$ với hầu khắp $r \in [a', b]$, và với mọi $r$ như vậy, vì $f_l$ liên tục.

*Phần 3.* Cố định $r \in [a', b]$. Hàm $\vartheta \mapsto f(r \cos \vartheta, r \sin \vartheta)$ liên tục và có chu kỳ $2\pi$, và mọi hệ số Fourier $f_l(r)$ của hàm này bằng 0. Vậy mọi trung bình Fejér của hàm này bằng 0. Các trung bình này hội tụ đến hàm (@thm:fejr-fejer), nên hàm bằng 0.
:::

Đây là chỗ cần đến @thm:abeq-general. Nhân có thừa số $T_{|l|}(\frac pr)$, và thừa số này không phải là hằng số với $l \ne 0$. Ta không dùng một công thức nào cho nghiệm, mà chỉ dùng tính duy nhất của nghiệm.

Cormack tìm ra một kết quả như vậy trong công trình của ông về tia X và gọi đó là định lý về lỗ [@cormack1979]. Các đường thẳng không cắt một cái lỗ xác định mật độ ở xung quanh lỗ.

## Hai lời cảnh báo

Lời cảnh báo thứ nhất liên quan đến giá compact.

::: example ex:abeq-power-counterexample (Hàm $z^{-k}$)
Đặt $z = x_1 + i x_2$ và cho $k \ge 2$ là một số nguyên. Trên một đường thẳng có $p \ne 0$, hàm $z^{-k}$ là $e^{-ik\varphi} (p + it)^{-k}$. Một nguyên hàm theo $t$ là $e^{-ik\varphi} \frac{i}{k - 1} (p + it)^{1 - k}$, và nguyên hàm này tiến tới 0 khi $t \to \pm\infty$. Vậy tích phân của $z^{-k}$ bằng 0 trên mỗi đường thẳng không đi qua 0.

Hàm này có một điểm kỳ dị tại 0, nhưng ta có thể thay đổi hàm ở đó. Với $a > 0$, đặt
$$ f(z) = z^{-k} \quad \text{với } |z| \ge a , \qquad f(z) = \frac{\bar z^k}{a^{2k}} \quad \text{với } |z| < a . $$ {#eq:abeq-power-counterexample}
Trên $|z| = a$, ta có $\bar z = \frac{a^2}{z}$, nên $f$ liên tục. Tích phân của $f$ bằng 0 trên mỗi đường thẳng không cắt hình tròn đóng $|z| \le a$, nhưng $f(z) \ne 0$ với mọi $z \ne 0$. Vậy @thm:abeq-support sai nếu không có một điều kiện về sự giảm của $f$. Sự giảm $|f(z)| \le |z|^{-k}$ không đủ, dù $k$ lớn đến đâu.

Các tích phân của $z^{-2}$ tiến tới 0 nhanh đến mức nào? Trên phần $|t| \le L$ của một đường thẳng, tích phân có độ lớn $\frac{2L}{p^2 + L^2}$. Bảng cho các giá trị đối với ba đường thẳng.

| đường thẳng $(\varphi, p)$ | $(0, 1)$ | $(\frac\pi6, \frac12)$ | $(\frac\pi2, \frac14)$ |
| --- | --- | --- | --- |
| $L = 10$ | 0.1980 | 0.0998 - 0.1728 i | -0.1999 |
| độ lớn với $L = 100$ | 0.0200 | 0.0200 | 0.0200 |
:::

Nếu $|x|^k f(x)$ bị chặn với mọi $k$, thì định lý lại đúng. Sigurdur Helgason chứng minh điều này năm 1965 [@helgason1965]. Ta không chứng minh kết quả đó ở đây.

Lời cảnh báo thứ hai liên quan đến sai số trong dữ kiện. Với $f$ trơn có giá compact, phương trình có nghiệm
$$ f_l(r) = - \frac1\pi \int_r^\infty g_l'(p) \, T_{|l|} \Big( \frac pr \Big) \frac{dp}{\sqrt{p^2 - r^2}} , \qquad r > 0 , $$ {#eq:abeq-cormack-inverse}
mà Cormack công bố năm 1963 [@cormack1963; @natterer2001]. Công thức này một lần nữa cho thấy $f_l(r)$ chỉ cần các đường thẳng có $p \ge r$. Ta không dùng và không chứng minh công thức này. Nhưng hãy nhìn vào đa thức: trong @eq:abeq-cormack, đối số $\frac pr$ của đa thức không vượt quá 1, còn ở đây đối số ít nhất là 1. Với $p = 2r$, ta có $T_{10}(2) = 262087$ và $T_{20}(2) \approx 1.4 \cdot 10^{11}$. Vậy một sai số trong dữ kiện ở phía ngoài, nếu dao động nhanh theo góc, sẽ trở nên rất lớn trên đường đi vào trong. Dữ kiện ở xung quanh lỗ xác định hàm ở đó, nhưng không theo một cách ổn định.

::: check chk:abeq-support
1. Cho $f(x) = x_1 e^{-\pi |x|^2}$. Khi đó $f_1(r) = \frac r2 e^{-\pi r^2}$ và $Rf(\varphi, p) = p \cos \varphi \, e^{-\pi p^2}$. Kiểm tra @eq:abeq-cormack-inverse với $l = 1$ bằng phép thế $p^2 = r^2 + q^2$. Hàm này không có giá compact, nhưng công thức cũng đúng với nó.
2. Có hàm Borel bị chặn nào có giá compact và thỏa mãn $Rf(\varphi, p) = p$ với $|p| \le 1$ và mọi $\varphi$ không?
3. Hàm $z^{-2}$ có $f_{-2}(r) = r^{-2}$, và mọi $f_l$ khác bằng 0. Bằng phép thế $r = \frac{p}{\cos \psi}$, chỉ ra rằng tích phân trong @eq:abeq-cormack, lấy đến $\infty$, bằng 0 với $l = -2$.
:::
