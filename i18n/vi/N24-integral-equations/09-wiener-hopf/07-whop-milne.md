---
title: "Mép của một ngôi sao"
source: content/N24-integral-equations/09-wiener-hopf/07-whop-milne.md
source_hash: "5fee3278"
translator: agent
reviewed_by: ""
---

Ánh sáng trong các lớp ngoài của một ngôi sao được hấp thụ rồi lại được phát ra nhiều lần. Ta xem mép của ngôi sao là phẳng, và ta đo độ sâu $x$ bên dưới mép bằng đơn vị là quãng đường tự do trung bình. Một hạt ánh sáng bay một quãng đường $t$ có mật độ $e^{-t}$, theo một hướng ngẫu nhiên, rồi bị hấp thụ. Nếu $\mu$ là côsin của góc giữa hướng này và trục $x$, thì $\mu$ có phân phối đều trên $(-1, 1)$, và độ sâu thay đổi một lượng $\mu t$. Mật độ của lượng thay đổi này là
$$ k(x) = \tfrac12 \int_0^1 e^{-|x|/\mu} \, \frac{d\mu}{\mu} = \tfrac12 E_1(|x|) , \qquad E_1(x) = \int_1^\infty e^{-xs} \, \frac{ds}{s} . $$ {#eq:whop-milne-kernel}
Gọi $J(x)$ là lượng ánh sáng mà một lớp mỏng ở độ sâu $x$ hấp thụ. Ở trạng thái cân bằng, lớp này phát ra đúng bằng lượng nó hấp thụ. Không có ánh sáng nào đi vào từ phía $x < 0$. Vậy
$$ J(x) = \tfrac12 \int_0^\infty E_1(|x - y|) \, J(y) \, dy , \qquad x > 0 . $$ {#eq:whop-milne}
Việc tìm các nghiệm của phương trình này là **bài toán Milne**. Milne đã viết về nhiệt độ trong các lớp ngoài của ngôi sao năm 1921 [@milne1921].

Không có gì bị mất ở bên trong ngôi sao, vì $\int k \, dx = \int_1^\infty \frac{ds}{s^2} = 1$. Biến đổi của $k$ là một trung bình của các biến đổi @eq:whop-two-transforms:
$$ \hat k(\omega) = \int_1^\infty \frac{ds}{s^2 + \omega^2} = \frac{\arctan \omega}{\omega} , \qquad \sigma(\omega) = 1 - \frac{\arctan \omega}{\omega} = \frac{\omega^2}{3} - \frac{\omega^4}{5} + \cdots $$ {#eq:whop-milne-symbol}
Vậy $\sigma$ có một không điểm kép tại $\omega = 0$, và @sec:whop-krein không áp dụng được. Trên cả đường thẳng, hằng số 1 và hàm $x$ thỏa mãn $u = k * u$. Ta dự đoán rằng trên nửa đường thẳng có một nghiệm gần giống $x + q$ khi $x$ lớn. Mép chọn hằng số $q$ nào?

## Chia bỏ không điểm

Ý tưởng là chia ký hiệu cho $\frac{\omega^2}{\omega^2 + 1}$, là hàm có cùng không điểm kép và cùng giới hạn tại $\infty$. Đặt
$$ \sigma_1(\omega) = \frac{\omega^2 + 1}{\omega^2} \, \sigma(\omega) . $$ {#eq:whop-regular-symbol}

::: lemma lem:whop-milne-symbol (Ký hiệu không còn không điểm) {lean="none: dựa trên thm:whop-factorization"}
1. Hàm $\sigma_1$ thuộc $\mathcal{W}$ và có giới hạn 1. Hàm này dương trên $\mathbb{R}$, $\sigma_1(0) = \frac13$, và số vòng quấn của nó là 0. Vậy $\sigma_1(\omega) = \tau_+(\omega) \, \tau_+(-\omega)$ với $\tau_+, \frac{1}{\tau_+} \in \mathcal{W}_+$, và $\tau_+(0) = \frac{1}{\sqrt3}$.
2. Có các số $0 < \delta < 1$ và $c_0 > 0$ sao cho $\sigma_1$ chỉnh hình và bị chặn khi $|\operatorname{Im} \omega| < \delta$, với $|\sigma_1| \ge c_0$ ở đó.
3. Cho $\frac{1}{\tau_+} = 1 + \hat\gamma$ với $\gamma \in L^1(0, \infty)$. Khi đó $\gamma$ là hàm thực và $\int_0^\infty (1 + x) |\gamma(x)| \, dx < \infty$. Có một hàm thực chẵn $\ell$ với $\int (1 + |x|) |\ell(x)| \, dx < \infty$ và $\hat\ell = \log \sigma_1$, và
$$ \int_0^\infty x \, \gamma(x) \, dx = -\sqrt3 \int_0^\infty x \, \ell(x) \, dx . $$ {#eq:whop-gamma-moment}
:::

::: proof
*Phần 1.* Từ @eq:whop-milne-symbol và $\int_1^\infty \frac{ds}{s^2} = 1$, ta được
$$ \frac{\sigma(\omega)}{\omega^2} = \int_1^\infty \frac{1}{\omega^2} \Big( \frac{1}{s^2} - \frac{1}{s^2 + \omega^2} \Big) \, ds = \int_1^\infty \frac{ds}{s^2 (s^2 + \omega^2)} . $$
Đây là biến đổi của $K_2(x) = \frac12 \int_1^\infty e^{-|x|s} \, \frac{ds}{s^3}$, một hàm dương với $\int K_2 \, dx = \int_1^\infty \frac{ds}{s^4} = \frac13$. Vậy $\sigma_1 = \sigma + \frac{\sigma}{\omega^2} = 1 - \hat k + \hat K_2$ thuộc $\mathcal{W}$. Khi $\omega \ne 0$, ta có $\hat k(\omega) < \hat k(0) = 1$, nên $\sigma_1 > 0$, và $\sigma_1(0) = \sigma(0) + \hat K_2(0) = \frac13$. Đường cong $\sigma_1(\mathbb{R})$ nằm trên nửa trục thực dương, nên nó không quay quanh 0. Phần còn lại là @thm:whop-factorization và @cor:whop-even.

*Phần 2.* Với $|\operatorname{Im} \omega| \le \frac12$ và $s \ge 1$, ta có $|s^2 + \omega^2| = |s + i\omega| \, |s - i\omega| \ge (s - \frac12)^2 \ge \frac{s^2}{4}$. Vậy các tích phân cho $\hat k$ và $\hat K_2$ hội tụ đều ở đó. Cả hai hàm bị chặn và chỉnh hình khi $|\operatorname{Im} \omega| < \frac12$. Theo định lý hội tụ bị trội, chúng tiến tới 0 khi $|\omega| \to \infty$ trong dải này. Vậy có một $R$ sao cho $|\sigma_1| \ge \frac12$ khi $|\operatorname{Re} \omega| \ge R$ trong dải. Trên đoạn $[-R, R]$, hàm liên tục $\sigma_1$ dương. Vậy trong một lân cận của đoạn này, $|\sigma_1|$ không nhỏ hơn một hằng số dương, và chỉ cần lấy $\delta$ nhỏ.

*Phần 3.* Đặt $L = \log \sigma_1$, một hàm trơn, thực và chẵn trên $\mathbb{R}$. Khi $|\omega|$ lớn, ta có $\hat k = O(|\omega|^{-1})$, và đạo hàm cấp một và cấp hai của $\hat k(\omega) = \frac{\arctan \omega}{\omega}$ là $O(\omega^{-2})$. Hàm $\hat K_2 = \frac{1 - \hat k}{\omega^2}$ và các đạo hàm của nó cũng là $O(\omega^{-2})$. Vậy $L = O(|\omega|^{-1})$, còn $L'$ và $L''$ là $O(\omega^{-2})$. Cả ba hàm thuộc $L^2(\mathbb{R})$. Gọi $\ell \in L^2$ là hàm với $\hat\ell = L$. Theo @prop:tdis-sobolev-integer, $(1 + x^2) \, \ell \in L^2$. Bất đẳng thức Cauchy-Schwarz cho $(1 + |x|) \, \ell \in L^1$, vì $\frac{1 + |x|}{1 + x^2} \in L^2$. Vì $L$ thực và chẵn, $\ell$ cũng thực và chẵn.

Gọi $\ell_+$ là phần của $\ell$ trên $(0, \infty)$ và $\ell_-$ là phần của $\ell$ trên $(-\infty, 0)$. Như trong Bước 2 của chứng minh @thm:whop-factorization, $\sigma_1 = e^{\hat\ell_-} e^{\hat\ell_+}$ là một phân tích Wiener-Hopf. Theo @prop:whop-unique-factors, $\tau_+ = e^{\hat\ell_+}$. Vậy
$$ 1 + \hat\gamma = e^{-\hat\ell_+} , \qquad \gamma = \sum_{n \ge 1} \frac{(-1)^n}{n!} \, \ell_+^{*n} , $$
trong đó $\ell_+^{*n}$ là tích chập của $n$ thừa số $\ell_+$. Nói riêng, $\gamma$ là hàm thực. Với các hàm trên $(0, \infty)$, đặt $\lVert f \rVert_* = \int_0^\infty (1 + x) |f| \, dx$. Vì $1 + x + y \le (1 + x)(1 + y)$, ta có $\lVert f * g \rVert_* \le \lVert f \rVert_* \lVert g \rVert_*$. Vậy $\lVert \gamma \rVert_* \le e^{\lVert \ell_+ \rVert_*} - 1 < \infty$. Do đó $\hat\gamma$ và $\hat\ell_+$ có đạo hàm tại 0, là $i \int x \gamma \, dx$ và $i \int x \ell_+ \, dx$ (@prop:ftr-derivative). Ta lấy đạo hàm của $1 + \hat\gamma = e^{-\hat\ell_+}$ tại 0 và dùng $e^{-\hat\ell_+(0)} = \frac{1}{\tau_+(0)} = \sqrt3$. Đây là @eq:whop-gamma-moment.
:::

## Nghiệm của phương trình Milne

Các hàm trong định lý tiếp theo tăng ra vô cực, nên chúng không có biến đổi trên đường thẳng thực. Nhưng $J(x) e^{-\eta x}$ khả tích với mỗi $\eta > 0$. Vậy $\hat J(\omega)$ tồn tại trong nửa mặt phẳng trên, và ta làm việc trong dải hẹp $0 < \operatorname{Im} \omega < \delta$.

::: theorem thm:whop-milne (Phương trình Milne) {lean="none: dựa trên lem:whop-milne-symbol"}
1. Với hàm $\gamma$ trong @lem:whop-milne-symbol, hàm
$$ J(x) = \frac{1}{\sqrt3} \Big( 1 + x + \int_0^x \gamma(t) \, (1 + x - t) \, dt \Big) $$ {#eq:whop-milne-solution}
là một nghiệm liên tục của @eq:whop-milne với $J(0) = \frac{1}{\sqrt3}$ và $|J(x)| \le c \, (1 + x)$.
2. Mỗi nghiệm đo được $u$ của @eq:whop-milne với $|u(x)| \le c \, (1 + x)$ là một bội của $J$.
3. Khi $x \to \infty$, ta có $J(x) = x + q + o(1)$ với
$$ q = \frac1\pi \int_0^{\pi/2} \Big( \frac{3}{\sin^2 x} - \frac{1}{1 - x \cot x} \Big) \, dx = \frac{6}{\pi^2} + \frac1\pi \int_0^{\pi/2} \Big( \frac{3}{x^2} - \frac{1}{1 - x \cot x} \Big) \, dx = 0.7104460\ldots $$ {#eq:whop-hopf-constant}
:::

Số $q$ là **hằng số Hopf**.

::: proof
Kế hoạch như sau: ta mở rộng phương trình sang $x < 0$, ở đó sai số là một hàm giảm theo hàm mũ. Trong dải, điều này cho một phương trình giữa một hàm của nửa mặt phẳng trên và một hàm của nửa mặt phẳng dưới. Để có tính duy nhất, định lý Liouville chỉ để lại một hằng số tự do. Để có sự tồn tại, ta đọc phương trình theo chiều ngược lại. Để tìm $q$, ta tính một giới hạn rồi tính một tích phân.

*Bước 1: phương trình trong dải.* Cho $u$ đo được với $|u| \le c(1 + x)$ trên $(0, \infty)$, và mở rộng $u$ bằng 0. Đặt $h = k * u - u$. Khi $x > 0$, ta có $|h(x)| \le C(1 + x)$. Khi $x < 0$, ta dùng $E_1(|x| + y) \le e^{-|x|} E_1(y)$, và bất đẳng thức này đúng vì $(|x| + y)s \ge |x| + ys$ khi $s \ge 1$. Vậy
$$ |h(x)| = \Big| \int_0^\infty k(x - y) \, u(y) \, dy \Big| \le \frac{e^{-|x|}}{2} \int_0^\infty E_1(y) \, c(1 + y) \, dy = C e^{-|x|} , \qquad x < 0 . $$ {#eq:whop-milne-tail}
Khi $0 < \operatorname{Im} \omega < 1$, các hàm $k$, $u$ và $h$ trở thành khả tích nếu ta nhân chúng với $e^{i\omega x}$. Vậy định lý tích chập cho $\hat h = \hat k \hat u - \hat u = -\sigma \hat u$, tức là
$$ \hat h(\omega) = -\frac{\omega^2}{\omega^2 + 1} \, \sigma_1(\omega) \, \hat u(\omega) , \qquad 0 < \operatorname{Im} \omega < \delta . $$ {#eq:whop-milne-strip}

*Bước 2: các nhân tử trong dải.* Đặt $\tau_-(\omega) = \tau_+(-\omega)$ khi $\operatorname{Im} \omega \le 0$ và $\tau_-(\omega) = \frac{\sigma_1(\omega)}{\tau_+(\omega)}$ khi $0 \le \operatorname{Im} \omega < \delta$. Hai công thức trùng nhau trên $\mathbb{R}$. Như trong chứng minh của @prop:whop-unique-factors, $\tau_-$ chỉnh hình khi $\operatorname{Im} \omega < \delta$. Theo phần 2 của bổ đề, $\tau_-$ và $\frac{1}{\tau_-}$ bị chặn ở đó. Phương trình $\sigma_1 = \tau_- \tau_+$ đúng trong cả dải.

*Bước 3: tính duy nhất.* Cho $u$ là một nghiệm như trong phần 2. Khi đó $h = 0$ với hầu khắp $x > 0$. Theo @eq:whop-milne-tail, $\hat h$ chỉnh hình khi $\operatorname{Im} \omega < 1$ và bị chặn khi $\operatorname{Im} \omega \le \delta$. Ta viết @eq:whop-milne-strip thành
$$ \frac{\omega^2 \, \tau_+(\omega) \, \hat u(\omega)}{\omega + i} = -\frac{(\omega - i) \, \hat h(\omega)}{\tau_-(\omega)} . $$
Vế trái chỉnh hình khi $\operatorname{Im} \omega > 0$, và vế phải chỉnh hình khi $\operatorname{Im} \omega < \delta$. Vậy chúng xác định một hàm nguyên $E$. Vế phải không vượt quá $C(1 + |\omega|)$. Khi $\operatorname{Im} \omega = \eta \ge \frac\delta2$, ta có $|\hat u(\omega)| \le c \big( \frac1\eta + \frac{1}{\eta^2} \big) \le C$ và $\big| \frac{\omega^2}{\omega + i} \big| \le |\omega|$, nên ở đó vế trái cũng không vượt quá $C(1 + |\omega|)$. Do đó $E(\omega) = a_0 + a_1 \omega$ (@prop:cif-polynomial-growth). Với $\omega = i\eta$ và $\eta \to \infty$, ta có $\hat u(i\eta) \to 0$, nên $\frac{E(i\eta)}{\eta} \to 0$ và $a_1 = 0$. Vì vậy
$$ \hat u(\omega) = a_0 \, \frac{\omega + i}{\omega^2 \, \tau_+(\omega)} \qquad (\operatorname{Im} \omega > 0) . $$
Biến đổi trên một đường thẳng $\operatorname{Im} \omega = \eta$ xác định $u(x) e^{-\eta x}$ (@cor:ftr-injective). Vậy các nghiệm tạo thành một không gian có số chiều không quá 1.

*Bước 4: sự tồn tại.* Hàm $1 + x$ trên $(0, \infty)$ có biến đổi $\frac i\omega - \frac{1}{\omega^2} = \frac{i(\omega + i)}{\omega^2}$ khi $\operatorname{Im} \omega > 0$. Hàm $J$ trong @eq:whop-milne-solution bằng $\frac{1}{\sqrt3}$ nhân với tổng của $1 + x$ và tích chập của hàm này với $\gamma$. Vậy
$$ \hat J(\omega) = \frac{i(\omega + i)}{\sqrt3 \, \omega^2 \, \tau_+(\omega)} , \qquad |J(x)| \le \frac{1 + \lVert \gamma \rVert_1}{\sqrt3} \, (1 + x) , \qquad J(0) = \frac{1}{\sqrt3} , $$
và $J$ liên tục. Đặt $h = k * J - J$. Theo @eq:whop-milne-strip và Bước 2,
$$ \hat h(\omega) = -\frac{i}{\sqrt3} \cdot \frac{\tau_-(\omega)}{\omega - i} =: G(\omega) , \qquad 0 < \operatorname{Im} \omega < \delta . $$
Trên đường thẳng thực, $G$ là biến đổi của một hàm $h_1$ bằng 0 trên $(0, \infty)$, vì $\frac{-i}{\omega - i}$ là biến đổi của $e^x$ trên $(-\infty, 0)$ và $\tau_- \in \mathcal{W}_-$. Hàm $h_1$ là tích chập của $e^x$ trên $(-\infty, 0)$ với một hàm khả tích, cộng với một bội của $e^x$, nên $h_1$ thuộc $L^2$. Theo Bước 1, hàm $h(x) e^{-\eta x}$ với $0 < \eta < \delta$ thuộc $L^1 \cap L^2$. Biến đổi của nó trên $\mathbb{R}$ là $G(\omega + i\eta)$. Ta có $|G(\omega + i\eta)| \le \frac{C}{1 + |\omega|}$, nên $G(\omega + i\eta) \to G(\omega)$ trong $L^2$ khi $\eta \to 0$. Theo định lý Plancherel, $h(x) e^{-\eta x} \to h_1(x)$ trong $L^2$. Vế trái cũng tiến tới $h(x)$ với mỗi $x$. Vậy $h = h_1$ hầu khắp nơi, và $h = 0$ hầu khắp nơi trên $(0, \infty)$. Vì $h$ liên tục ở đó, $J$ thỏa mãn @eq:whop-milne với mỗi $x > 0$.

*Bước 5: giới hạn.* Ta có $1 + \int_0^\infty \gamma \, dt = \frac{1}{\tau_+(0)} = \sqrt3$. Vậy @eq:whop-milne-solution nói rằng
$$ J(x) = 1 + x - \frac{1 + x}{\sqrt3} \int_x^\infty \gamma(t) \, dt - \frac{1}{\sqrt3} \int_0^x t \, \gamma(t) \, dt . $$
Số hạng thứ ba có giá trị tuyệt đối không vượt quá $\int_x^\infty (1 + t) |\gamma(t)| \, dt$, và tích phân này tiến tới 0. Vậy $J(x) = x + q + o(1)$, và theo @eq:whop-gamma-moment,
$$ q = 1 - \frac{1}{\sqrt3} \int_0^\infty t \, \gamma(t) \, dt = 1 + \int_0^\infty x \, \ell(x) \, dx . $$

*Bước 6: tích phân.* Ta dùng $\int_{-\infty}^\infty \frac{1 - \cos \omega x}{\omega^2} \, d\omega = \pi |x|$. Vì $x \ell(x)$ khả tích và $\ell$ chẵn, định lý Fubini cho
$$ \int_0^\infty x \, \ell \, dx = \tfrac12 \int_{-\infty}^\infty |x| \, \ell \, dx = \frac{1}{2\pi} \int_{-\infty}^\infty \frac{\hat\ell(0) - \hat\ell(\omega)}{\omega^2} \, d\omega = \frac1\pi \int_0^\infty \frac{L(0) - L(\omega)}{\omega^2} \, d\omega $$
với $L = \log \sigma_1$. Ta tích phân từng phần. Hàm $\frac{L(0) - L(\omega)}{\omega}$ bằng 0 tại $\omega = 0$ và tại $\infty$, nên
$$ q = 1 - \frac1\pi \int_0^\infty \frac{L'(\omega)}{\omega} \, d\omega . $$
Bây giờ đặt $\omega = \tan x$. Khi đó $\sigma_1 = \frac{1 - x \cot x}{\sin^2 x}$, và với $c = x \cot x$,
$$ \frac{L'(\omega)}{\omega} \, d\omega = \cot x \left( \frac{\frac{x}{\sin^2 x} - \cot x}{1 - c} - 2 \cot x \right) dx . $$
Ở đây $\cot x \big( \frac{x}{\sin^2 x} - \cot x \big) = \frac{c}{\sin^2 x} - \cot^2 x = 1 - \frac{1 - c}{\sin^2 x}$. Vậy vế phải là $\big( \frac{1}{1 - c} - \frac{3}{\sin^2 x} + 2 \big) \, dx$. Tích phân của 2 là $\pi$, và nó triệt tiêu số 1 trong công thức của $q$. Đây là công thức thứ nhất trong @eq:whop-hopf-constant. Công thức thứ hai suy ra từ $\int_0^{\pi/2} \big( \frac{1}{\sin^2 x} - \frac{1}{x^2} \big) \, dx = \big[ \frac1x - \cot x \big]_0^{\pi/2} = \frac2\pi$. Giá trị của $q$ được tính trong @alg:whop-hopf.
:::

Giá trị của $q$ trong tài liệu là 0.7104460896 [@deon2019].

## Các con số

Ta tính $q$ theo hai cách. Cách thứ nhất dùng công thức của định lý, còn cách thứ hai giải phương trình bằng phương pháp số. Với cách thứ hai, đặt $J(x) = x + v(x)$. Khi đó $v$ bị chặn, và
$$ v(x) = \tfrac12 E_3(x) + \tfrac12 \int_0^\infty E_1(|x - y|) \, v(y) \, dy , \qquad E_n(x) = \int_1^\infty e^{-xs} \, \frac{ds}{s^n} . $$ {#eq:whop-milne-bounded}

::: algorithm alg:whop-hopf (Hằng số Hopf theo hai cách)
*Cách thứ nhất: tích phân.* Đầu vào: không có. Đầu ra: $q$. Hàm dưới dấu tích phân của công thức thứ hai trong @eq:whop-hopf-constant là hàm trơn trên $[0, \frac\pi2]$, với giá trị $\frac15$ tại 0. Ở gần 0, chương trình dùng chuỗi lũy thừa $1 - x \cot x = \frac{x^2}{3} + \frac{x^4}{45} + \frac{2x^6}{945} + \cdots$, vì hiệu của hai số lớn làm mất các chữ số. Sau đó công thức Gauss với 40 điểm trên mỗi đoạn trong 4 đoạn cho 0.710446089599.

```go file=examples/N24/wienerhopf/milne.go region=hopf
f := func(x float64) float64 {
    if x < 0.05 { // 3/x^2 - 1/(1 - x cot x) by its power series
        q := x * x
        v := 1.0/15 + 2*q/315 + q*q/1575
        return 3 * v / (1 + q*v)
    }
    return 3/(x*x) - 1/(1-x/math.Tan(x))
}
return 6/(math.Pi*math.Pi) + integrate(f, 0, math.Pi/2, 4)/math.Pi
```

*Cách thứ hai: chính phương trình.* Chương trình giải @eq:whop-milne-bounded để tìm $v$. Đầu vào: vế phải $f = \frac12 E_3$, một độ dài $L$ và một số $n$. Đầu ra: các giá trị của $v$ tại các nút $x_i = L (i/n)^2$. Lấy $v$ tuyến tính giữa các nút và là hằng số khi $x > x_n = L$. Các tích phân của $E_1$ và của $s E_1$ trên một khoảng có công thức chính xác, và `moments` cho các tích phân này. Từ đó ta được một hệ tuyến tính cho $n + 1$ giá trị.

```go file=examples/N24/wienerhopf/milne.go region=bounded
x = make([]float64, n+1)
for i := range x {
    x[i] = L * float64(i*i) / float64(n*n)
}
a, b := make([][]float64, n+1), make([]float64, n+1)
for i := range a {
    a[i] = make([]float64, n+1)
    for j := 0; j < n; j++ {
        m0, m1 := moments(x[j]-x[i], x[j+1]-x[i])
        w := (m1 - (x[j]-x[i])*m0) / (x[j+1] - x[j])
        a[i][j] -= m0 - w
        a[i][j+1] -= w
    }
    a[i][n] -= E(2, L-x[i]) / 2
    a[i][i]++
    b[i] = f(x[i])
}
return x, layers.Solve(a, b)
```

Với $L = 20$, giá trị cuối $v(L)$ và giá trị đầu $v(0) = J(0)$ như sau. Các giá trị đúng là 0.710446 và $\frac{1}{\sqrt3} = 0.577350$.

| $n$ | 50 | 100 | 200 | 400 |
| --- | --- | --- | --- | --- |
| $v(L)$ | 0.709030 | 0.710084 | 0.710355 | 0.710423 |
| $v(0)$ | 0.576667 | 0.577176 | 0.577306 | 0.577339 |
:::

Phương trình @eq:whop-milne-bounded suy ra từ $\frac12 \int_0^\infty E_1(|x - y|) \, y \, dy = x + \frac12 E_3(x)$. Để thấy điều này, chú ý rằng $k * x = x$ trên cả đường thẳng. Tích phân trên $y < 0$ đóng góp $-\int_0^\infty k(x + t) \, t \, dt = -\frac12 E_3(x)$, và ở đây ta bỏ phần này đi.

Cũng có một công thức cho $J$ tại mỗi $x$. Với $H(\mu) = (1 + \mu) \big/ \tau_+(\frac i\mu)$, công thức này là
$$ J(x) = x + q - \frac{1}{2\sqrt3} \int_0^1 \frac{e^{-x/\mu}}{H(\mu)} \cdot \frac{d\mu}{\big( 1 - \frac\mu2 \log \frac{1 + \mu}{1 - \mu} \big)^2 + \big( \frac{\pi\mu}{2} \big)^2} . $$ {#eq:whop-hopf-formula}
Ta phát biểu công thức này mà không chứng minh; xem [@chevallier2007], các phương trình (113) và (114). Công thức này đến từ $\frac{1}{\tau_+}$ khi ta dời đường lấy tích phân để nó đi vòng quanh vết cắt $\{-is : s \ge 1\}$ của $\sigma$. Hàm `J` của gói dùng công thức này cho bảng tiếp theo và cho @fig:whop-milne.

::: figure fig:whop-milne {fig=n24-whop-milne width=0.85}
Nghiệm $J(x)$ của phương trình Milne, và đường thẳng $x + q$. Ngay từ độ sâu $x = 1$, chúng đã gần nhau. Đường thẳng bằng 0 tại $x = -q$, ở ngoài ngôi sao và cách mép 0.7104 quãng đường tự do trung bình. Tại mép, $J(0) = \frac{1}{\sqrt3}$ nhỏ hơn $q$ một chút.
:::

::: example ex:whop-atmosphere (Nhiệt độ của một khí quyển xám)
Một khí quyển là *xám* nếu sự hấp thụ không phụ thuộc vào bước sóng. Ở trạng thái cân bằng bức xạ, lượng ánh sáng mà một lớp phát ra tỉ lệ với $J(x)$. Nếu mỗi lớp phát ra như một vật đen có nhiệt độ $T$ của lớp ấy, thì lượng ánh sáng này tỉ lệ với $T^4$. Định luật Hopf là [@chevallier2007]
$$ T(x)^4 = \tfrac34 \, T_{\mathrm{eff}}^4 \, J(x) = \tfrac34 \, T_{\mathrm{eff}}^4 \, \big( x + q(x) \big) , \qquad q(x) = J(x) - x . $$
Ở đây $T_{\mathrm{eff}}$ là nhiệt độ của vật đen phát ra cùng tổng lượng ánh sáng.

| $x$ | 0 | 0.1 | 0.5 | 1 | 2 | 3 | 5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $J(x)$ | 0.5774 | 0.7279 | 1.1803 | 1.6985 | 2.7079 | 3.7098 | 5.7104 |
| $q(x)$ | 0.5774 | 0.6279 | 0.6803 | 0.6985 | 0.7079 | 0.7098 | 0.7104 |
| $T / T_{\mathrm{eff}}$ | 0.8112 | 0.8596 | 0.9700 | 1.0624 | 1.1938 | 1.2915 | 1.4386 |

Tại mép, $T = \big( \frac{\sqrt3}{4} \big)^{1/4} T_{\mathrm{eff}} = 0.8112 \, T_{\mathrm{eff}}$. Nhiệt độ bằng $T_{\mathrm{eff}}$ tại nơi $J(x) = \frac43$, ở độ sâu $x = 0.6454$. Nếu ta thay $q(x)$ bằng hằng số $\frac23$, như Eddington đã làm, thì độ sâu này là $\frac23$, và mép có nhiệt độ $2^{-1/4} \, T_{\mathrm{eff}} = 0.8409 \, T_{\mathrm{eff}}$. Các ngôi sao thật không xám, và định luật này chỉ là một xấp xỉ đầu tiên [@rutten2003].
:::

::: check chk:whop-milne
1. Vì sao $J = 1$ không phải là một nghiệm của @eq:whop-milne? Với $J = 1$, vế phải tại $x = 0$ bằng bao nhiêu?
2. Chỉ ra rằng phần 2 của @thm:whop-milne cũng đúng với các nghiệm thỏa mãn $|u(x)| \le c \, e^{\varepsilon x}$, nếu $0 < \varepsilon < \delta$. Điều gì thay đổi trong Bước 1 và Bước 3?
3. Thay nhân bằng $\frac12 e^{-|x|}$. Tìm $\sigma_1$, $\tau_+$, $\gamma$, $J$ và $q$ trong trường hợp này.
:::
