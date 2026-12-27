---
title: "Phân tích thành nhân tử"
source: content/N24-integral-equations/09-wiener-hopf/03-whop-factorization.md
source_hash: "e5c1990b"
translator: agent
reviewed_by: ""
---

Trên cả đường thẳng, ta chia cho $\sigma$. Cách này cho điều gì trên nửa đường thẳng? Cho $u \in L^1(0, \infty)$ là nghiệm của $W_\sigma u = g$, và mở rộng $u$ và $g$ bằng 0. Khi đó $u - k * u = g$ chỉ đúng với $x > 0$. Với $x < 0$, vế trái là một hàm $f_-$ nào đó mà ta không biết. Các biến đổi thỏa mãn
$$ \sigma(\omega) \, \hat u(\omega) = \hat g(\omega) + \hat f_-(\omega) . $$ {#eq:whop-half-line-transform}
Đây là một phương trình cho hai hàm ẩn. Nhưng $\hat u$ chỉnh hình trong nửa mặt phẳng trên, còn $\hat f_-$ chỉnh hình trong nửa mặt phẳng dưới. Giả sử $\sigma = \sigma_- \sigma_+$, trong đó $\sigma_+$ và $\frac{1}{\sigma_+}$ thuộc về nửa mặt phẳng trên, còn $\sigma_-$ và $\frac{1}{\sigma_-}$ thuộc về nửa mặt phẳng dưới. Khi đó
$$ \sigma_+ \hat u = \frac{\hat g}{\sigma_-} + \frac{\hat f_-}{\sigma_-} . $$
Vế trái là biến đổi của một hàm trên $(0, \infty)$, và số hạng cuối là biến đổi của một hàm trên $(-\infty, 0)$. Vậy ta tách tại $x = 0$ hàm có biến đổi là $\frac{\hat g}{\sigma_-}$. Phần trên $(0, \infty)$ có biến đổi $\sigma_+ \hat u$, và hàm ẩn $f_-$ không còn nữa. Mục này tìm các nhân tử.

## Các hàm của hai nửa mặt phẳng

Gọi $\mathcal{W}_+$ là tập mọi $\alpha + \hat f \in \mathcal{W}$ với $f = 0$ trên $(-\infty, 0)$, và gọi $\mathcal{W}_-$ là tập các phần tử với $f = 0$ trên $(0, \infty)$. Cả hai đều là đại số con đóng của $\mathcal{W}$ với đơn vị 1, vì tích chập của hai hàm trên $(0, \infty)$ là một hàm trên $(0, \infty)$. Chỉ các hằng số thuộc cả hai tập.

Với $\tau = \alpha + \hat f \in \mathcal{W}_+$, tích phân $\int_0^\infty f(x) e^{i\omega x} \, dx$ tồn tại khi $\operatorname{Im} \omega \ge 0$. Đó là biến đổi Laplace của $f$ tại $z = -i\omega$. Theo @lem:volt-half-plane, hàm $\tau$ liên tục với $\operatorname{Im} \omega \ge 0$ và chỉnh hình với $\operatorname{Im} \omega > 0$. Hàm này thỏa mãn $|\tau| \le \lVert \tau \rVert$, và $\tau(\omega) \to \alpha$ khi $|\omega| \to \infty$ trong nửa mặt phẳng này. Một hàm $\tau \in \mathcal{W}_-$ có các tính chất tương tự với $\operatorname{Im} \omega \le 0$. Ta dùng cùng một chữ cho hàm trên nửa mặt phẳng.

::: definition def:whop-factorization (Phân tích Wiener-Hopf) {lean="none: dựa trên def:whop-operator"}
Cho $\sigma = 1 - \hat k$ với $k \in L^1(\mathbb{R})$. Một **phân tích Wiener-Hopf** của $\sigma$ là một đẳng thức
$$ \sigma(\omega) = \sigma_-(\omega) \, \sigma_+(\omega) \qquad (\omega \in \mathbb{R}) $$ {#eq:whop-factorization}
với $\sigma_+, \frac{1}{\sigma_+} \in \mathcal{W}_+$ và $\sigma_-, \frac{1}{\sigma_-} \in \mathcal{W}_-$, trong đó $\sigma_+$ và $\sigma_-$ có giới hạn 1 tại $\infty$.
:::

Vậy $\sigma_+$ không có không điểm nào với $\operatorname{Im} \omega \ge 0$, và $\sigma_-$ không có không điểm nào với $\operatorname{Im} \omega \le 0$. Nếu hai nhân tử là hữu tỉ, thì các không điểm và cực điểm của $\sigma_+$ nằm trong nửa mặt phẳng *dưới*, còn các không điểm và cực điểm của $\sigma_-$ nằm trong nửa mặt phẳng *trên* (@fig:whop-planes).

Với $\lambda = \frac38$, ta đọc các nhân tử từ ký hiệu:
$$ \sigma(\omega) = \frac{\omega^2 + \frac14}{\omega^2 + 1} = \frac{\omega - \frac i2}{\omega - i} \cdot \frac{\omega + \frac i2}{\omega + i} = \sigma_-(\omega) \, \sigma_+(\omega) . $$ {#eq:whop-opening-factors}
Theo @eq:whop-two-transforms, $\sigma_+ = 1 - \frac{i/2}{\omega + i}$ bằng 1 trừ đi biến đổi của hàm $\frac12 e^{-x}$ trên $(0, \infty)$. Tương tự, $\frac{1}{\sigma_+} = 1 + \frac{i/2}{\omega + i/2}$ bằng 1 cộng với biến đổi của $\frac12 e^{-x/2}$.

::: figure fig:whop-planes {fig=n24-whop-planes width=0.95}
Các không điểm (vòng tròn) và cực điểm (dấu chéo) của hai ký hiệu. Nhân tử $\sigma_+$ nhận các điểm trong nửa mặt phẳng dưới, còn $\sigma_-$ nhận các điểm trong nửa mặt phẳng trên. Bên trái: ký hiệu @eq:whop-opening-factors ứng với $k(x) = \frac38 e^{-|x|}$. Bên phải: ký hiệu ứng với $k(x) = \frac34 e^{-|x|} \cos x$ trong @ex:whop-cosine.
:::

::: proposition prop:whop-unique-factors (Tính duy nhất của các nhân tử) {lean="none: dựa trên def:whop-factorization"}
Cho $\sigma = \sigma_- \sigma_+$ là một phân tích Wiener-Hopf. Cho $\tau_+$ là một hàm liên tục không có không điểm với $\operatorname{Im} \omega \ge 0$, chỉnh hình với $\operatorname{Im} \omega > 0$, và có giới hạn 1 khi $|\omega| \to \infty$. Cho $\tau_-$ có các tính chất tương tự với $\operatorname{Im} \omega \le 0$ và $\operatorname{Im} \omega < 0$. Nếu $\sigma = \tau_- \tau_+$ trên $\mathbb{R}$, thì $\tau_+ = \sigma_+$ và $\tau_- = \sigma_-$. Nói riêng, $\sigma$ có nhiều nhất một phân tích Wiener-Hopf.
:::

::: proof
Với $\omega$ thực, ta có $\frac{\tau_+}{\sigma_+} = \frac{\sigma_-}{\tau_-}$. Gọi $F$ là hàm bằng vế trái với $\operatorname{Im} \omega \ge 0$ và bằng vế phải với $\operatorname{Im} \omega \le 0$. Khi đó $F$ liên tục trên $\mathbb{C}$ và chỉnh hình ở ngoài đường thẳng thực, và $F(\omega) \to 1$ khi $|\omega| \to \infty$.

Ta chỉ ra rằng $F$ là hàm nguyên. Theo định lý Morera (@thm:cif-morera), chỉ cần chỉ ra rằng tích phân trên biên của mỗi tam giác $T$ bằng 0. Đường thẳng thực cắt $T$ thành nhiều nhất hai đa giác lồi. Gọi $Q$ là đa giác ở phía trên. Với $\varepsilon > 0$, tích phân của $F$ trên biên của $Q + i\varepsilon$ bằng 0 theo định lý Cauchy. Khi $\varepsilon \to 0$, tích phân này tiến tới tích phân trên biên của $Q$, vì $F$ liên tục đều trên các tập compact. Đa giác ở phía dưới được xét tương tự.

Vậy $F$ là hàm nguyên và bị chặn. Theo định lý Liouville (@thm:cif-liouville), $F$ là hằng số. Hằng số này là giới hạn 1.
:::

Mệnh đề đòi hỏi ở $\tau_+$ và $\tau_-$ ít hơn so với định nghĩa. Vì vậy ta có thể tìm các nhân tử bằng bất kỳ phương pháp nào. Nếu các hàm tìm được có những tính chất này, thì chúng là các nhân tử đúng.

::: corollary cor:whop-even (Nhân chẵn) {lean="none: dựa trên prop:whop-unique-factors"}
Cho $k$ là hàm chẵn, và giả sử $\sigma$ có một phân tích Wiener-Hopf. Khi đó $\sigma_-(\omega) = \sigma_+(-\omega)$, và $\sigma_+(0)^2 = \sigma(0)$. Nếu $k$ còn là hàm thực, thì $\sigma_+(0) = \sqrt{\sigma(0)} > 0$.
:::

::: proof
Vì $\sigma(-\omega) = \sigma(\omega)$, các hàm $\tau_+(\omega) = \sigma_-(-\omega)$ và $\tau_-(\omega) = \sigma_+(-\omega)$ cho một phân tích khác. Theo tính duy nhất, chúng là $\sigma_+$ và $\sigma_-$. Nếu $k$ là hàm thực, thì $\sigma(\omega)$ là số thực với $\omega$ thực. Khi đó các liên hợp phức của $\sigma_-(\bar\omega)$ và $\sigma_+(\bar\omega)$ lại là các nhân tử. Vậy $\sigma_-(\omega) = \overline{\sigma_+(\bar\omega)}$, và cùng với phần đầu, ta được $\sigma_+(-\omega) = \overline{\sigma_+(\bar\omega)}$. Với $\omega = -i\eta$ và $\eta \ge 0$, đẳng thức này nói rằng $\sigma_+(i\eta)$ là số thực. Số này không bao giờ bằng 0, và tiến tới 1 khi $\eta \to \infty$, nên nó dương.
:::

## Số vòng quấn

Không phải lúc nào cũng có một phân tích thành nhân tử. Nhân $k$ có thể có ký hiệu $\frac{\omega - i}{\omega + i}$. Hàm này có một không điểm trong nửa mặt phẳng trên và một cực điểm trong nửa mặt phẳng dưới. Cả nhân tử $\sigma_+$ lẫn nhân tử $\sigma_-$ đều không thể nhận không điểm mà để lại cực điểm. Ta thường cần đến hàm này, nên ta đặt cho nó một chữ:
$$ t(\omega) = \frac{\omega - i}{\omega + i} , \qquad \omega = i \, \frac{1 + t}{1 - t} . $$ {#eq:whop-cayley}
Hàm này biến nửa mặt phẳng trên thành hình tròn $|t| < 1$, biến nửa mặt phẳng dưới thành phía ngoài đường tròn kể cả điểm $\infty$, và biến đường thẳng thực thành đường tròn đơn vị bỏ đi điểm 1. Với $t = e^{i\theta}$, ta có $\omega = -\cot \frac\theta2$. Vậy khi $\omega$ đi từ $-\infty$ đến $\infty$, điểm $t$ chạy một vòng trên đường tròn theo chiều dương, từ 1 đến 1.

Giả sử $\sigma = 1 - \hat k$ không có không điểm trên $\mathbb{R}$. Hàm $G(t) = \sigma(\omega)$ với $G(1) = 1$ liên tục và không có không điểm trên đường tròn đơn vị. Chỉ số của hàm này theo nghĩa của @def:rhpr-index là một số nguyên.

::: definition def:whop-index (Số vòng quấn của ký hiệu) {lean="none: dựa trên def:rhpr-index"}
Số nguyên $\kappa = \operatorname{wind} G$ là *số vòng quấn* của ký hiệu $\sigma$. Số này cho biết đường cong kín $\sigma(\omega)$ quay quanh 0 bao nhiêu lần khi $\omega$ đi từ $-\infty$ đến $\infty$, từ điểm 1 trở về điểm 1.
:::

Ta cần ba kết quả từ @prop:rhpr-index. Số vòng quấn của một tích là tổng các số vòng quấn. Nếu $|\tau(\omega) - \sigma(\omega)| < |\sigma(\omega)|$ với mọi $\omega$ và cả tại $\infty$, thì $\tau$ và $\sigma$ có cùng số vòng quấn. Với $\sigma$ hữu tỉ, $\kappa$ là số không điểm trừ đi số cực điểm trong nửa mặt phẳng trên. Vậy hàm $t(\omega)$ có số vòng quấn 1, và $t^n$ có số vòng quấn $n$. @fig:whop-symbols cho thấy bốn ký hiệu.

::: figure fig:whop-symbols {fig=n24-whop-symbols width=0.95}
Bốn đường cong kín $\sigma(\mathbb{R})$. Mỗi đường bắt đầu và kết thúc tại điểm 1. Các mũi tên chỉ chiều đi khi $\omega$ tăng, và dấu thập nhỏ là điểm 0. Từ trái sang phải: $\frac{\omega + i/2}{\omega + i}$ với $\kappa = 0$, $\frac{\omega - i}{\omega + i}$ với $\kappa = 1$, $\frac{\omega + 2i}{\omega - i}$ với $\kappa = -1$, và $\frac17 (5t^2 + 2t)$ với $\kappa = 2$.
:::

## Định lý phân tích thành nhân tử

Một ký hiệu hữu tỉ với $\kappa = 0$ được phân tích bằng cách phân loại các không điểm và cực điểm của nó. Với ký hiệu tổng quát, ta cần một phép xấp xỉ bằng các ký hiệu hữu tỉ.

::: lemma lem:whop-approximation (Các biến đổi hữu tỉ) {lean="none: dựa trên eq:whop-transform"}
Với $f \in L^1(\mathbb{R})$ và $\varepsilon > 0$, có một hàm $f_1 \in L^1(\mathbb{R})$ với $\lVert f - f_1 \rVert_1 < \varepsilon$ sao cho $\hat f_1$ là một hàm hữu tỉ. Có thể chọn $f_1$ là một tổng hữu hạn các hàm $c \, e^{-nx}$ trên $(0, \infty)$ và các hàm $c \, e^{nx}$ trên $(-\infty, 0)$, với $n = 1, 2, \dots$
:::

::: proof
Chỉ cần làm việc này trên $(0, \infty)$. Các hàm liên tục có giá compact tạo thành một tập trù mật (@thm:lsp-dense), nên ta có thể giả sử rằng $f$ liên tục trên $[0, \infty)$ và bằng 0 khi $x$ lớn. Đặt $F(s) = \frac1s f(-\log s)$ với $0 < s \le 1$ và $F(0) = 0$. Khi đó $F$ liên tục trên $[0, 1]$, và $f(x) = e^{-x} F(e^{-x})$. Theo @thm:sw-weierstrass, có một đa thức $P$ với $|F - P| < \varepsilon$ trên $[0, 1]$. Hàm $f_1(x) = e^{-x} P(e^{-x})$ thỏa mãn $|f(x) - f_1(x)| < \varepsilon e^{-x}$, nên $\lVert f - f_1 \rVert_1 < \varepsilon$. Hàm này là một tổng các số hạng $c \, e^{-nx}$ với $n \ge 1$, và theo @eq:whop-two-transforms, biến đổi của nó là hữu tỉ.
:::

::: theorem thm:whop-factorization (Phân tích Wiener-Hopf) {lean="none: dựa trên def:whop-factorization"}
Giả sử $\sigma = 1 - \hat k$ với $k \in L^1(\mathbb{R})$ không có không điểm trên $\mathbb{R}$, và gọi $\kappa$ là số vòng quấn của $\sigma$.

1. Hàm $\sigma$ có một phân tích Wiener-Hopf khi và chỉ khi $\kappa = 0$.
2. Với mỗi $\kappa$, có đúng một cặp hàm $\sigma_-$ và $\sigma_+$ như trong @def:whop-factorization sao cho
$$ \sigma(\omega) = \sigma_-(\omega) \left( \frac{\omega - i}{\omega + i} \right)^{\!\kappa} \sigma_+(\omega) . $$ {#eq:whop-general-factorization}
:::

::: proof
Kế hoạch cho $\kappa = 0$ như sau. Ta viết $\sigma = r(1 + s)$ với một hàm hữu tỉ $r$ và một hàm nhỏ $s$. Lôgarit của $1 + s$ là một chuỗi, và ta tách nó tại $x = 0$. Các nhân tử của $r$ được đọc từ các không điểm và cực điểm của $r$, và $\kappa = 0$ làm cho các số đếm khớp nhau.

*Bước 1: hàm hữu tỉ.* Theo @thm:whop-wiener, $\frac1\sigma \in \mathcal{W}$. Đặt $M = \big\lVert \frac1\sigma \big\rVert$. Theo @lem:whop-approximation, có một hàm $k_1$ có biến đổi hữu tỉ sao cho $\lVert k - k_1 \rVert_1 \le \frac{1}{3M}$. Đặt $r = 1 - \hat k_1$ và $q = \frac{\sigma - r}{\sigma}$. Khi đó $q \in \mathcal{W}$ và $\lVert q \rVert \le M \cdot \frac{1}{3M} = \frac13$. Vì $r = \sigma(1 - q)$ và $|q(\omega)| \le \frac13$, hàm $r$ không có không điểm trên $\mathbb{R}$. Chuỗi $\frac{1}{1 - q} = 1 + q + q^2 + \cdots$ hội tụ trong $\mathcal{W}$. Vậy
$$ \sigma = r (1 + s) , \qquad s = q + q^2 + \cdots , \qquad \lVert s \rVert \le \tfrac13 + \tfrac19 + \cdots = \tfrac12 . $$
Các giá trị của $1 + s$ thuộc hình tròn tâm 1 bán kính $\frac12$, nên số vòng quấn của $1 + s$ bằng 0. Do đó $r$ có số vòng quấn $\kappa$. Cả ba hàm $\sigma$, $r$ và $1 + s$ đều có giới hạn 1 tại $\infty$.

*Bước 2: các nhân tử của $1 + s$.* Chuỗi
$$ \ell = s - \tfrac12 s^2 + \tfrac13 s^3 - \cdots $$
hội tụ trong $\mathcal{W}$, và $e^{\ell(\omega)} = 1 + s(\omega)$ với mỗi $\omega$. Giới hạn của $\ell$ tại $\infty$ là 0. Vậy $\ell = \hat f$ với $f \in L^1(\mathbb{R})$. Đặt $f_+ = f$ trên $(0, \infty)$ và $f_+ = 0$ ở các điểm còn lại, và đặt $f_- = f - f_+$. Chuỗi hàm mũ của $\hat f_+$ hội tụ trong đại số đóng $\mathcal{W}_+$, nên $e^{\hat f_+}$ và nghịch đảo $e^{-\hat f_+}$ của nó thuộc $\mathcal{W}_+$. Chúng có giới hạn 1. Tương tự, $e^{\hat f_-}$ và nghịch đảo của nó thuộc $\mathcal{W}_-$. Vậy $1 + s = e^{\hat f_-} e^{\hat f_+}$ là một phân tích Wiener-Hopf.

*Bước 3: các nhân tử của $r$ khi $\kappa = 0$.* Hàm hữu tỉ $r$ có giới hạn 1, nên số không điểm bằng số cực điểm, mỗi điểm được đếm theo cấp của nó. Không có điểm nào trong số này là số thực. Trong nửa mặt phẳng trên, số không điểm trừ đi số cực điểm là $\kappa = 0$. Vậy hai số đếm bằng nhau trong nửa mặt phẳng trên, và do đó cũng bằng nhau trong nửa mặt phẳng dưới. Ghép mỗi không điểm $a$ trong nửa mặt phẳng dưới với một cực điểm $b$ trong nửa mặt phẳng dưới, và gọi $r_+$ là tích của các phân thức
$$ \frac{\omega - a}{\omega - b} = 1 + \frac{b - a}{\omega - b} . $$
Theo @eq:whop-two-transforms, mỗi phân thức thuộc $\mathcal{W}_+$, và nghịch đảo của phân thức đó cũng vậy, vì $a$ và $b$ có vai trò như nhau. Các cặp trong nửa mặt phẳng trên cho $r_-$ với $r_-, \frac{1}{r_-} \in \mathcal{W}_-$. Khi đó $r = r_- r_+$, và
$$ \sigma_- = r_- \, e^{\hat f_-} , \qquad \sigma_+ = r_+ \, e^{\hat f_+} $$
cho một phân tích Wiener-Hopf của $\sigma$.

*Bước 4: các giá trị $\kappa$ khác.* Hàm $t^{-\kappa} \sigma$ thuộc $\mathcal{W}$, có giới hạn 1, không có không điểm, và có số vòng quấn 0. Phân tích của hàm này chính là @eq:whop-general-factorization. Các nhân tử là duy nhất theo @prop:whop-unique-factors.

*Bước 5: chiều ngược lại trong phần 1.* Cho $\sigma = \sigma_- \sigma_+$ là một phân tích Wiener-Hopf. Xét như một hàm của $t$, $\sigma_+$ liên tục và không có không điểm trên hình tròn đóng $|t| \le 1$. Gọi hàm này là $G_+(t)$. Các hàm $G_+(\varrho t)$ với $0 \le \varrho \le 1$ nối $G_+$ với một hằng số, nên $\operatorname{wind} G_+ = 0$ theo phần 3 của @prop:rhpr-index. Với $\sigma_-$, các hàm $G_-(t/\varrho)$ có vai trò tương tự. Vậy $\kappa = 0$.
:::

## Lôgarit và phép tách

Chứng minh chỉ dùng lôgarit cho phần nhỏ $1 + s$. Khi tính toán, ta lấy lôgarit của cả ký hiệu.

::: example ex:whop-split (Phép tách khi λ = 3/8)
Vì $\log \frac{\omega^2 + 1/4}{\omega^2 + 1} = -\int_{1/2}^1 \frac{2a}{\omega^2 + a^2} \, da$, hàm $\log \sigma$ là biến đổi của
$$ \ell(x) = -\int_{1/2}^1 e^{-a|x|} \, da = \frac{e^{-|x|} - e^{-|x|/2}}{|x|} , \qquad \ell(0) = -\tfrac12 . $$
Phần của $\ell$ trên $(0, \infty)$ có biến đổi $-\int_{1/2}^1 \frac{i}{\omega + ia} \, da = \log \frac{\omega + i/2}{\omega + i}$. Đây là $\log \sigma_+$ (@fig:whop-split).
:::

::: figure fig:whop-split {fig=n24-whop-split width=0.95}
Hàm $\ell$ của @ex:whop-split với $\hat\ell = \log \sigma$, được cắt tại $x = 0$. Phần bên phải có biến đổi $\log \sigma_+$, và phần bên trái có biến đổi $\log \sigma_-$.
:::

Trên đường tròn đơn vị, phép tách này là phép tách một chuỗi Fourier, và một phép biến đổi Fourier nhanh làm được việc đó. Gọi $\kappa$ là số vòng quấn của $\sigma$, và đặt $G(t) = \sigma(\omega)$. Theo phần 5 của @prop:rhpr-index, $t^{-\kappa} G(t) = e^{h(t)}$ với một hàm liên tục $h$ trên đường tròn, và ta chọn $h(1) = 0$. Gọi $c_n$ là các hệ số Fourier của $h$, và giả sử $\sum |c_n| < \infty$. Điều kiện này đúng, chẳng hạn, nếu $G$ khả vi liên tục. Khi đó
$$ \sigma_+ = \exp \Big( \sum_{n \ge 1} c_n (t^n - 1) \Big) , \qquad \sigma_- = \exp \Big( \sum_{n \le -1} c_n (t^n - 1) \Big) . $$ {#eq:whop-fourier-factors}
Thật vậy, tổng của hai số mũ là $h(t) - h(1) = h(t)$. Chuỗi thứ nhất hội tụ đều với $|t| \le 1$ và chỉnh hình ở phía trong đường tròn. Chuỗi thứ hai có các tính chất tương tự với $|t| \ge 1$. Cả hai đều bằng 0 tại $t = 1$, tức là tại $\omega = \infty$. Vậy ta áp dụng được @prop:whop-unique-factors.

::: algorithm alg:whop-factors (Tính các nhân tử bằng một phép biến đổi Fourier nhanh)
Đầu vào: ký hiệu $\sigma$ cho dưới dạng một hàm, số $n$ các điểm trên đường tròn, là một lũy thừa của 2, và một điểm $\omega$ với $\operatorname{Im} \omega \ge 0$. Đầu ra: $\kappa$ và $\sigma_+(\omega)$. Hàm `Factor` của gói `examples/N24/wienerhopf` lấy giá trị của $G$ tại $n$ điểm. Chương trình của @alg:rhpr-canonical tìm $\kappa$ và các hệ số `f.x.C` của $h$. Sau đó phương thức `Plus` tính tổng của chuỗi thứ nhất trong @eq:whop-fourier-factors.

```go file=examples/N24/wienerhopf/wienerhopf.go region=plus
t := (w - 1i) / (w + 1i)
return cmplx.Exp(rhp.Plus(f.x.C, t) - rhp.Plus(f.x.C, 1))
```
:::

Với $\lambda = \frac38$, ta có thể kiểm tra chương trình bằng tay. Từ @eq:whop-cayley,
$$ G(t) = \frac{(3 + t)(3t + 1)}{16 \, t} = \tfrac{9}{16} \big( 1 + \tfrac t3 \big) \big( 1 + \tfrac{1}{3t} \big) , \qquad c_n = c_{-n} = \frac{(-1)^{n+1}}{n \, 3^n} \quad (n \ge 1) . $$
Vậy $\sigma_+ = \frac{1 + t/3}{1 + 1/3} = \frac{3 + t}{4}$, và đây là $\frac{\omega + i/2}{\omega + i}$. Các hệ số giảm nhanh, nên một số ít điểm là đủ. Với một ký hiệu không trơn tại $\omega = \infty$ khi xét như một hàm của $t$, cần nhiều điểm hơn.

::: check chk:whop-factorization
1. Tìm $\kappa$ và các nhân tử của $\sigma(\omega) = \frac{(\omega - 3i)(\omega + 2i)}{\omega^2 + 1}$.
2. Tìm $\kappa$ và các hàm $\sigma_-$ và $\sigma_+$ trong @eq:whop-general-factorization với $\sigma(\omega) = \frac{\omega + 2i}{\omega - i}$.
3. Cho $k = 0$ trên $(-\infty, 0)$, và giả sử $\sigma$ không có không điểm trên $\mathbb{R}$ và $\kappa = 0$. Chỉ ra rằng $\sigma_- = 1$.
:::
