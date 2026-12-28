---
title: "Phép nghịch đảo trên một đường thẳng"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/04-lopc-inversion.md
source_hash: "863722ee"
translator: agent
reviewed_by: ""
---

## Từ tích phân Fourier đến một đường thẳng trong mặt phẳng

Trên một đường thẳng đứng $s = c + iy$, biến đổi Laplace là một tích phân Fourier:
$$ F(c + iy) = \int_0^\infty \big( e^{-ct} f(t) \big) e^{-iyt} \, dt . $$ {#eq:lopc-on-a-line}
Vậy phép nghịch đảo của biến đổi Fourier trả lại $e^{-ct} f(t)$, rồi trả lại $f(t)$. Theo biến $s$, kết quả là một tích phân trên đường thẳng $\operatorname{Re} s = c$. Ta mở rộng $f$ bằng cách đặt $f(t) = 0$ với $t < 0$.

::: theorem thm:lopc-bromwich (Tích phân nghịch đảo) {lean="none: Mathlib có phép nghịch đảo của biến đổi Mellin cho một biến đổi khả tích, và không có dạng nào cho các hàm có biến phân bị chặn"}
Cho $f$ khả tích địa phương trên $[0, \infty)$, cho $c \in \mathbb{R}$ với $\int_0^\infty |f(t)| \, e^{-ct} \, dt < \infty$, và đặt $f(t) = 0$ với $t < 0$. Cho $t \in \mathbb{R}$, và giả sử $f$ có [[bounded-variation|biến phân bị chặn]] trên một khoảng $[t - a, t + a]$ nào đó với $a > 0$. Khi đó
$$ \lim_{T \to \infty} \frac{1}{2\pi i} \int_{c - iT}^{c + iT} e^{st} F(s) \, ds = \frac{f(t+) + f(t-)}{2} . $$ {#eq:lopc-bromwich}
:::

Giới hạn ở vế trái là **tích phân Bromwich**. Với $t < 0$, giới hạn này bằng 0, và với $t = 0$, giới hạn này bằng $\frac12 f(0+)$, nếu $f$ có biến phân bị chặn trên một khoảng $[0, a]$ nào đó. Đường thẳng phải nằm trong nửa mặt phẳng hội tụ tuyệt đối, và mọi đường thẳng như vậy cho cùng một giới hạn.

Chứng minh viết tích phân trên $[c - iT, c + iT]$ thành một trung bình của $f$ với nhân $\frac{\sin Tv}{\pi v}$. Phần ở xa $v = 0$ tiến tới 0 theo [[riemann-lebesgue-lemma|bổ đề Riemann-Lebesgue]]. Ở gần $v = 0$, ta cần biến phân bị chặn.

::: proof
*Nhân.* Đặt $g(u) = e^{-cu} f(u)$, nên $g \in L^1(\mathbb{R})$ và $g = 0$ trên $(-\infty, 0)$. Hàm $e^{(c + iy)(t - u)} f(u)$ khả tích trên miền $|y| \le T$ và $u \ge 0$. Vậy ta có thể đổi thứ tự lấy tích phân (@thm:fub-fubini). Gọi $I_T(t)$ là biểu thức dưới dấu giới hạn trong @eq:lopc-bromwich. Khi đó
$$ I_T(t) = \frac{e^{ct}}{2\pi} \int_{\mathbb{R}} g(u) \int_{-T}^{T} e^{iy(t - u)} \, dy \, du = \frac{e^{ct}}{\pi} \int_{\mathbb{R}} g(t + v) \, \frac{\sin Tv}{v} \, dv . $$ {#eq:lopc-kernel}
Với $v = 0$, thương này được hiểu là $T$. Ta khẳng định rằng
$$ \frac1\pi \int_0^\infty g(t + v) \, \frac{\sin Tv}{v} \, dv \to \frac12 g(t+) \qquad (T \to \infty) . $$ {#eq:lopc-half-line}
Cùng khẳng định ấy cho hàm $g(t - v)$ cho ta nửa còn lại của tích phân. Kết hợp lại, ta được $e^{ct} \cdot \frac12 (g(t+) + g(t-))$, và đây chính là @eq:lopc-bromwich.

*Ở xa 0.* Với mỗi $\eta > 0$, hàm $\frac{g(t + v)}{v}$ khả tích trên $v \ge \eta$. Tích phân của tích hàm này với $\sin Tv$ là một tổ hợp của hai giá trị của biến đổi Fourier của nó, tại $\pm \frac{T}{2\pi}$. Tích phân ấy tiến tới 0 theo @thm:ftr-riemann-lebesgue. Vậy với mỗi $\eta > 0$, chỉ phần $0 < v < \eta$ là quan trọng.

*Đưa về một hàm đơn điệu.* Trên $[t, t + a]$, hàm $g$ có biến phân bị chặn, vì $f$ có biến phân bị chặn và $e^{-cu}$ trơn, và tích của hai hàm có biến phân bị chặn cũng có biến phân bị chặn (@exr:bv-algebra). Theo phân tích Jordan (@thm:bv-jordan), phần thực và phần ảo của $g(t + v)$ trên $[0, a]$ là hiệu của hai hàm tăng. Vậy chỉ cần chứng minh @eq:lopc-half-line cho một hàm thực tăng $h$ trên $[0, a]$ thay cho $g(t + v)$, với tích phân lấy trên $[0, a]$. Việc thay đổi $h$ tại điểm 0 không làm thay đổi tích phân nào, nên ta có thể giả thiết $h(0) = h(0+)$.

*Ở gần 0.* Đặt $B = \sup \big| \int_0^x \frac{\sin w}{w} \, dw \big|$, lấy trên $x \ge 0$. Số này hữu hạn, vì tích phân hội tụ khi $x \to \infty$. Theo @prop:ftr-dirichlet-integral với $x = 0$, giới hạn là $\frac\pi2$. Ta viết $h = h(0) + k$ với $k$ tăng, $k(0) = 0$ và $k(v) \to 0$ khi $v \to 0$. Trước hết
$$ \frac{h(0)}{\pi} \int_0^a \frac{\sin Tv}{v} \, dv = \frac{h(0)}{\pi} \int_0^{Ta} \frac{\sin w}{w} \, dw \to \frac{h(0)}{2} . $$
Cho $\varepsilon > 0$, và lấy $\eta \in (0, a]$ sao cho $k(\eta) \le \varepsilon$. Theo định lý giá trị trung bình thứ hai (@prop:bv-second-mean-value), có một $\xi \in [0, \eta]$ sao cho
$$ \int_0^\eta k(v) \, \frac{\sin Tv}{v} \, dv = k(\eta) \int_\xi^\eta \frac{\sin Tv}{v} \, dv = k(\eta) \int_{T\xi}^{T\eta} \frac{\sin w}{w} \, dw . $$
Môđun của biểu thức này không vượt quá $2B\varepsilon$ với mọi $T$. Tích phân của $k(v) \frac{\sin Tv}{v}$ trên $[\eta, a]$ tiến tới 0 khi $T \to \infty$, theo bước thứ hai. Vậy giới hạn trên của $\big| \int_0^a k(v) \frac{\sin Tv}{v} \, dv \big|$ không vượt quá $2B\varepsilon$, với mỗi $\varepsilon > 0$. Điều này chứng minh @eq:lopc-half-line.
:::

Giả thiết về biến phân bị chặn là địa phương, còn giả thiết về độ lớn của $f$ là toàn cục. Nếu $F$ khả tích tuyệt đối trên đường thẳng thì không cần giả thiết địa phương nào. Theo phép nghịch đảo Fourier (@thm:ftr-inversion, với $y = 2\pi\xi$),
$$ f(t) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} e^{st} F(s) \, ds $$ {#eq:lopc-absolute-inversion}
với hầu hết mọi $t$, và tại mỗi $t$ mà ở đó $f$ liên tục.

## Tại một bước nhảy

Định lý cho giá trị trung bình tại một bước nhảy. Các tích phân với $T$ hữu hạn có dáng điệu ra sao ở gần một bước nhảy? Lấy $f(t) = e^{-t}$ với $t \ge 0$ và $c = 0$. Khi đó $F(s) = \frac{1}{s + 1}$, và
$$ I_T(t) = \frac{1}{2\pi} \int_{-T}^T \frac{e^{iyt}}{1 + iy} \, dy = \frac1\pi \int_0^T \frac{\cos yt + y \sin yt}{1 + y^2} \, dy . $$ {#eq:lopc-gibbs-integral}
Ta xét khoảng cách $t = \frac xT$ đến bước nhảy, với $x$ cố định. Trong phần thứ nhất của tích phân, $\cos \frac{yx}{T} \to 1$, và theo định lý hội tụ bị trội, phần này tiến tới $\frac1\pi \cdot \frac\pi2 = \frac12$. Trong phần thứ hai, ta đặt $y = Tw$. Phần này trở thành $\frac1\pi \int_0^1 \frac{T^2 w}{1 + T^2 w^2} \sin xw \, dw$. Hàm dưới dấu tích phân có môđun không vượt quá $\frac{|\sin xw|}{w}$, nên ta lại có thể lấy giới hạn:
$$ I_T\Big( \frac xT \Big) \to \frac12 + \frac1\pi \int_0^x \frac{\sin w}{w} \, dw \qquad (T \to \infty) . $$ {#eq:lopc-gibbs}
Vế phải lớn nhất tại $x = \pi$, và ở đó bằng $1.0894899$ với bảy chữ số. Bước nhảy có độ cao 1. Vậy tích phân vượt quá giá trị đúng khoảng 9 phần trăm của bước nhảy, ở khoảng cách $\frac\pi T$, và điều này không khá hơn khi $T$ tăng. Đây là hiện tượng Gibbs của chuỗi Fourier (@thm:fejr-gibbs), với cùng một con số. @fig:lopc-gibbs cho thấy hiện tượng này.

::: figure fig:lopc-gibbs {fig=n23-lopc-gibbs width=0.95}
Tích phân $I_T(t)$ của @eq:lopc-gibbs-integral với $T = 10$, $20$ và $80$, và hàm $f$ (màu xám), bằng 0 với $t < 0$ và bằng $e^{-t}$ với $t \ge 0$. Mọi đường cong có giá trị gần $\frac12$ tại $t = 0$. Các điểm cao nhất tiến gần đến bước nhảy khi $T$ tăng. Độ cao của các điểm này tiến tới $1.0895$, đường nét đứt, chứ không tiến tới 1.
:::

## Thặng dư

Nếu $F$ có một thác triển sang bên trái đường thẳng, ta có thể khép kín đường đi ở phía đó. Với $t > 0$, thừa số $e^{st}$ nhỏ trong nửa mặt phẳng bên trái.

::: proposition prop:lopc-residues (Nghịch đảo bằng thặng dư) {lean="none: Mathlib không có định lý thặng dư cho đường lấy tích phân này"}
Cho $f$, $c$ và $t$ như trong @thm:lopc-bromwich, với $t > 0$. Giả sử $F$ có một thác triển phân hình, vẫn gọi là $F$, lên một tập mở chứa nửa mặt phẳng $\operatorname{Re} s \le c$. Giả sử có các bán kính $R_k \to \infty$ sao cho $F$ không có cực điểm nào trên nửa đường tròn $C_k = \{ s : |s - c| = R_k , \ \operatorname{Re} s \le c \}$ và
$$ \max_{s \in C_k} |F(s)| \to 0 \qquad (k \to \infty) . $$
Khi đó
$$ \frac{f(t+) + f(t-)}{2} = \lim_{k \to \infty} \sum_{|a - c| < R_k} \operatorname{Res}\big( e^{st} F(s) , a \big) , $$ {#eq:lopc-residues}
trong đó $a$ chạy trên các cực điểm của $F$ có $\operatorname{Re} a < c$.
:::

::: proof
Biến đổi hội tụ tuyệt đối trên đường thẳng $\operatorname{Re} s = c$, nên $F$ hữu hạn và không có cực điểm nào trên đường này. Đoạn thẳng từ $c - iR_k$ đến $c + iR_k$ và cung $C_k$ tạo thành một đường cong đóng có hướng dương. Có hữu hạn cực điểm ở bên trong. Theo định lý thặng dư (@thm:res-residue-theorem),
$$ \frac{1}{2\pi i} \int_{c - iR_k}^{c + iR_k} e^{st} F(s) \, ds + \frac{1}{2\pi i} \int_{C_k} e^{st} F(s) \, ds = \sum_{|a - c| < R_k} \operatorname{Res}\big( e^{st} F(s) , a \big) . $$
Trên $C_k$, ta đặt $s = c + iz$. Khi đó $z$ chạy trên nửa đường tròn $|z| = R_k$, $\operatorname{Im} z \ge 0$, và $e^{st} = e^{ct} e^{itz}$. Theo [[jordan-lemma|bổ đề Jordan]] (@thm:res-jordan-lemma),
$$ \Big| \int_{C_k} e^{st} F(s) \, ds \Big| \le e^{ct} \, \frac\pi t \, \max_{C_k} |F| \to 0 . $$
Tích phân thứ nhất tiến tới vế trái của @eq:lopc-residues, theo @thm:lopc-bromwich.
:::

Đối với một hàm hữu tỉ $F = \frac PQ$ có $\deg P < \deg Q$, mọi dãy bán kính lớn đều dùng được. @fig:lopc-bromwich cho thấy một ví dụ ở bên trái. Ở đó
$$ f(t) = \operatorname{Res}_{s = -1} + 2 \operatorname{Re} \operatorname{Res}_{s = 2i} = -\frac{e^{-t}}{5} + \operatorname{Re} \frac{e^{2it}}{1 + 2i} = \frac{-e^{-t} + \cos 2t + 2 \sin 2t}{5} . $$
Một cực điểm đơn tại $a = \alpha + i\beta$ cho một số hạng có độ lớn $e^{\alpha t}$ và tần số $\beta$. Một cực điểm cấp $m$ cho thêm một thừa số đa thức có bậc không vượt quá $m - 1$. Vậy các cực điểm có phần thực lớn nhất quyết định $f(t)$ khi $t$ lớn.

::: figure fig:lopc-bromwich {fig=n23-lopc-bromwich width=0.9}
Trái: đường thẳng $\operatorname{Re} s = c$ và hai cung $C_1$ và $C_2$ đối với $F(s) = \frac{s}{(s + 1)(s^2 + 4)}$. Các cực điểm của hàm này là $-1$ và $\pm 2i$ (các dấu chéo). Phải: biến đổi $\frac{1}{\sqrt{s^2 + 1}}$ của $J_0$ không có cực điểm mà có một vết cắt từ $-i$ đến $i$. Đường thẳng có thể được dời về vòng $\gamma$ quanh vết cắt.
:::

## Một vết cắt thay cho các cực điểm

::: example ex:lopc-bessel-loop (Tìm $J_0$ từ biến đổi của nó)
Cho $F(s) = \frac{1}{\sqrt{s^2 + 1}}$ với $\operatorname{Re} s > 0$, như trong @ex:lopc-bessel. Thác triển của hàm này sang bên trái là gì? Hàm
$$ r(s) = s \sqrt{1 + s^{-2}} $$
với căn chính chỉnh hình bên ngoài đoạn $[-i, i]$, vì $1 + s^{-2} \in (-\infty, 0]$ khi và chỉ khi $-1 \le s^2 < 0$. Hàm này thỏa mãn $r(s)^2 = s^2 + 1$, dương với $s > 0$, và là hàm lẻ. Vậy $r(s) = \sqrt{s^2 + 1}$ với $\operatorname{Re} s > 0$, và $F = \frac1r$ chỉnh hình trên $\mathbb{C} \setminus [-i, i]$, với $s F(s) \to 1$ khi $|s| \to \infty$.

Cho $t > 0$, $c > 0$, và cho $\gamma$ là một vòng đi một lần quanh vết cắt theo chiều dương và nằm bên trái đường thẳng. Với $R$ lớn, đoạn thẳng từ $c - iR$ đến $c + iR$, được khép kín bằng cung $|s - c| = R$ ở bên trái, có thể được biến dạng thành $\gamma$ ở bên ngoài vết cắt. Trong giới hạn, cung cho 0, theo bổ đề Jordan như trong chứng minh trên. Hàm $J_0$ trơn, nên theo @thm:lopc-bromwich,
$$ J_0(t) = \frac{1}{2\pi i} \oint_\gamma \frac{e^{st}}{r(s)} \, ds . $$ {#eq:lopc-bessel-loop}
Bây giờ cho $\gamma$ co lại về vết cắt. Ở bên phải vết cắt, $r(iy) = \sqrt{1 - y^2}$ với $-1 < y < 1$. Ở bên trái, giá trị là $-\sqrt{1 - y^2}$, vì $r$ là hàm lẻ. Vòng đi lên ở bên phải và đi xuống ở bên trái, nên hai bên đóng góp như nhau. Hai đường tròn nhỏ bán kính $\varepsilon$ quanh $\pm i$ đóng góp $O(\sqrt\varepsilon)$, vì ở đó $|r(s)| \ge \sqrt{\varepsilon}$ với $\varepsilon \le 1$. Trong giới hạn,
$$ J_0(t) = \frac1\pi \int_{-1}^1 \frac{e^{iyt}}{\sqrt{1 - y^2}} \, dy = \frac1\pi \int_0^\pi \cos(t \cos\theta) \, d\theta . $$ {#eq:lopc-bessel-integral}
Đây là tích phân Bessel, mà Chương 9 tìm ra từ một đường tròn quanh 0. Ở đây tích phân này là bước nhảy của biến đổi qua vết cắt của nó.
:::

::: check chk:lopc-inversion
1. Cho $f(t) = 1$ với $0 \le t < 1$ và $f(t) = 0$ với $t \ge 1$, và cho $c = 1$. Giới hạn trong @eq:lopc-bromwich tại $t = -1$, $0$, $\frac12$ và $1$ bằng bao nhiêu?
2. Dùng thặng dư để tìm hàm có biến đổi $\frac{1}{s^2 (s + 1)}$.
3. Vì sao ta không thể khép kín đường đi về bên trái với $t < 0$? Ta được gì nếu khép kín về bên phải?
:::
