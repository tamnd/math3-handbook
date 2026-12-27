---
title: "Nhiệt trong một thanh, và thời gian lớn"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/08-lopc-heat.md
source_hash: "893a2795"
translator: agent
reviewed_by: ""
---

## Một đầu nóng

Một thanh dài có nhiệt độ 0. Tại thời điểm 0, đầu $x = 0$ của thanh được đưa lên nhiệt độ 1 và được giữ ở đó. Nhiệt độ $u(x, t)$ ở khoảng cách $x$ sau thời gian $t$ là bao nhiêu? Với các đơn vị thích hợp, bài toán là
$$ u_t = u_{xx} \quad (x > 0 , \ t > 0) , \qquad u(x, 0) = 0 , \qquad u(0, t) = 1 . $$ {#eq:lopc-heat-problem}
Ta lấy biến đổi theo $t$ và chưa hỏi việc này có được phép không. Với $U(x, s) = \mathcal{L}\{u(x, \cdot)\}(s)$, phương trình trở thành $s U = U_{xx}$, và điều kiện ở đầu thanh trở thành $U(0, s) = \frac1s$. Nghiệm vẫn bị chặn khi $x$ lớn là $U = \frac1s e^{-x\sqrt s}$. Hàm nào có biến đổi này? Câu trả lời chứa hàm sai số bù (@def:gmfn-erf).

::: proposition prop:lopc-heat (Hai biến đổi từ phương trình nhiệt) {lean="none: Mathlib không có biến đổi nào của hàm sai số bù"}
Cho $x > 0$, và cho $\sqrt s$ là căn chính. Với $\operatorname{Re} s > 0$,
$$ \int_0^\infty e^{-st} \, \frac{x}{2\sqrt\pi \, t^{3/2}} \, e^{-x^2/(4t)} \, dt = e^{-x\sqrt s} , \qquad \int_0^\infty e^{-st} \operatorname{erfc}\Big( \frac{x}{2\sqrt t} \Big) \, dt = \frac{e^{-x\sqrt s}}{s} . $$ {#eq:lopc-heat}
:::

::: proof
*Một tích phân.* Với $b > 0$, đặt $K(b) = \int_0^\infty e^{-v^2 - b^2/v^2} \, dv$. Vì $v^2 + \frac{b^2}{v^2} = \big( v - \frac bv \big)^2 + 2b$,
$$ e^{2b} K(b) = \int_0^\infty e^{-(v - b/v)^2} \, dv = \int_0^\infty e^{-(v - b/v)^2} \, \frac{b}{v^2} \, dv , $$
trong đó dạng thứ hai có được từ phép thế $v \to \frac bv$. Ta lấy trung bình cộng của hai dạng. Hàm $w = v - \frac bv$ tăng từ $-\infty$ đến $\infty$, với $dw = \big( 1 + \frac{b}{v^2} \big) dv$. Vậy $e^{2b} K(b) = \frac12 \int_{-\infty}^\infty e^{-w^2} \, dw$, và theo @thm:gaussian-integral,
$$ K(b) = \frac{\sqrt\pi}{2} \, e^{-2b} . $$ {#eq:lopc-glasser}

*Công thức thứ nhất.* Đặt $h(t) = \frac{x}{2\sqrt\pi} t^{-3/2} e^{-x^2/(4t)}$ với $t > 0$. Ta đặt $v = \frac{x}{2\sqrt t}$, nên $t = \frac{x^2}{4v^2}$ và $h(t) \, dt$ trở thành $\frac{2}{\sqrt\pi} e^{-v^2} \, dv$ với hướng đảo ngược. Với $s > 0$,
$$ \int_0^\infty e^{-st} h(t) \, dt = \frac{2}{\sqrt\pi} \int_0^\infty e^{-v^2 - s x^2/(4v^2)} \, dv = \frac{2}{\sqrt\pi} \, K\Big( \frac{x\sqrt s}{2} \Big) = e^{-x\sqrt s} . $$
Hàm $h$ khả tích trên $(0, \infty)$, với tích phân bằng 1. Vậy biến đổi của $h$ chỉnh hình với $\operatorname{Re} s > 0$, và $e^{-x\sqrt s}$ cũng chỉnh hình ở đó. Theo định lý đồng nhất (@thm:cif-identity), công thức đúng với $\operatorname{Re} s > 0$.

*Công thức thứ hai.* Cùng phép thế ấy trên $(0, t]$ cho
$$ \int_0^t h(w) \, dw = \frac{2}{\sqrt\pi} \int_{x/(2\sqrt t)}^\infty e^{-v^2} \, dv = \operatorname{erfc}\Big( \frac{x}{2\sqrt t} \Big) . $$ {#eq:lopc-heat-primitive}
Theo quy tắc cho nguyên hàm, biến đổi của hàm này là $\frac1s e^{-x\sqrt s}$.
:::

::: example ex:lopc-heat (Nhiệt độ)
Đặt $u(x, t) = \operatorname{erfc}\big( \frac{x}{2\sqrt t} \big)$. Con đường đến hàm này chỉ là hình thức, nên ta kiểm tra trực tiếp. Theo @eq:lopc-heat-primitive, $u_t = \frac{x}{2\sqrt\pi} t^{-3/2} e^{-x^2/(4t)}$. Ngoài ra, $u_x = -\frac{1}{\sqrt{\pi t}} e^{-x^2/(4t)}$, và đạo hàm của hàm này theo $x$ là cùng một hàm với $u_t$. Vậy $u_t = u_{xx}$ với $x, t > 0$. Với $x > 0$ cố định, ta có $u \to 0$ khi $t \to 0+$, và với $t > 0$ cố định, ta có $u \to 1$ khi $x \to 0+$. Tại góc $x = t = 0$ không có giới hạn, vì $u$ chỉ phụ thuộc $\frac{x}{\sqrt t}$.

Tại $x = 1$ và $t = 1$, nhiệt độ là $\operatorname{erfc}\big( \frac12 \big) = 0.4795001222$. Ở khoảng cách 2, cùng nhiệt độ ấy đến vào thời điểm 4. @fig:lopc-heat cho thấy $u$ tại bốn thời điểm.
:::

::: figure fig:lopc-heat {fig=n23-lopc-heat width=0.85}
Nhiệt độ $u(x, t) = \operatorname{erfc}\big( \frac{x}{2\sqrt t} \big)$ trên nửa đường thẳng, với $0 \le x \le 6$, tại các thời điểm $t = 0.1$, $0.5$, $2$ và $8$. Cả bốn đường cong bắt đầu ở giá trị 1. Mỗi đường có hệ số góc $-\frac{1}{\sqrt{\pi t}}$ ở đó. Các dấu chấm là các điểm có nhiệt độ $\operatorname{erfc}(\frac12)$, tại $x = \sqrt t$.
:::

Ta khẳng định rằng $u$ là một nghiệm, chứ không khẳng định rằng đó là nghiệm duy nhất. Phương pháp hình thức tìm được một nghiệm bị chặn vì phương pháp ấy giả thiết rằng $U$ tồn tại và vẫn bị chặn theo $x$. Nếu không có điều kiện về độ tăng thì còn những nghiệm khác. Đặt $w = \partial_x v$, trong đó $v$ là nghiệm Tychonoff trên cả đường thẳng (@exr:fpde-tychonoff). Khi đó $w$ thỏa mãn phương trình nhiệt, và $w(x, 0) = 0$, $w(0, t) = 0$, vì $v$ là hàm chẵn theo $x$. Nhưng $w$ không đồng nhất bằng 0, và $u + w$ cũng thỏa mãn @eq:lopc-heat-problem.

## Thời gian lớn

Thường thì ta biết $F$ mà không biết $f$, và ta muốn biết $f(t)$ khi $t$ lớn. Các cực điểm có phần thực lớn nhất cho câu trả lời đối với một hàm $F$ hữu tỉ. Nếu $F$ có một điểm rẽ nhánh tại 0 và không có điểm kỳ dị nào khác ở ngoài nửa trục âm, thì dáng điệu của $F$ tại 0 quyết định. Đây là lời hứa của @sec:asxp-loop. Ta uốn đường thẳng Bromwich thành vòng $H_{r,\eta}$ của mục ấy.

::: theorem thm:lopc-large-time (Thời gian lớn) {lean="none: Mathlib không có định lý tiệm cận nào cho các biến đổi Laplace ngược"}
Cho $f$ khả tích địa phương trên $[0, \infty)$, và giả sử biến đổi $F$ của $f$ hội tụ tại một điểm nào đó. Giả sử $F$ có một thác triển chỉnh hình, vẫn gọi là $F$, lên $|\operatorname{Arg} s| < \pi$. Cho $0 < \eta < \frac\pi2$, và giả sử rằng

1. Ta có $F(s) \to 0$ khi $|s| \to \infty$, đều với $|\operatorname{Arg} s| \le \pi - \eta$;
2. Ta có $F(s) \sim \sum_{n \ge 0} a_n s^{\lambda_n - 1}$ khi $s \to 0$, đều với $|\operatorname{Arg} s| \le \pi - \eta$, trong đó $\lambda_0 < \lambda_1 < \cdots$ là các số thực và $\lambda_n \to \infty$.

Khi đó $f$ trùng hầu khắp nơi trên $(0, \infty)$ với hàm liên tục
$$ J(t) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{ts} F(s) \, ds \qquad (t > 0) , $$ {#eq:lopc-loop}
trong đó $r > 0$ là tùy ý, và
$$ J(t) \sim \sum_{n=0}^\infty \frac{a_n}{\Gamma(1 - \lambda_n)} \, t^{-\lambda_n} \qquad (t \to \infty) . $$ {#eq:lopc-large-time}
Các số hạng có $\lambda_n \in \{1, 2, 3, \dots\}$ bằng 0.
:::

Định lý nghịch đảo của @sec:lopc-inversion không áp dụng được cho $f$, vì $f$ không nhất thiết có biến phân bị chặn, và $F$ không nhất thiết khả tích trên một đường thẳng. Ta áp dụng định lý ấy cho nguyên hàm cấp hai của $f$, có biến đổi $\frac{F(s)}{s^2}$ đủ nhỏ. Sau đó ta lấy đạo hàm hai lần.

::: proof
Đặt $\varphi(t) = \int_0^t \int_0^w f(u) \, du \, dw$. Biến đổi của $f$ hội tụ tại một số thực $s_0 > 0$ nào đó. Theo @eq:lopc-primitive-bound, hàm $f_1(t) = \int_0^t f$ là $O(e^{s_0 t})$, và $\varphi$ cũng vậy. Ta dùng quy tắc cho nguyên hàm hai lần. Với $\operatorname{Re} s > s_0$, biến đổi của $\varphi$ hội tụ tuyệt đối, và bằng $\frac{F(s)}{s^2}$. Cố định $c > s_0$ và $t > 0$. Hàm $\varphi$ có đạo hàm liên tục $f_1$, nên có biến phân bị chặn ở gần $t$. Theo @thm:lopc-bromwich,
$$ \varphi(t) = \lim_{R \to \infty} \frac{1}{2\pi i} \int_{c - iR}^{c + iR} e^{ts} \, \frac{F(s)}{s^2} \, ds . $$

*Từ đường thẳng đến vòng.* Lấy $r < c$. Ta so sánh phần của đường thẳng nằm trong $|s| \le R$ với phần của $H_{r,\eta}$ nằm trong $|s| \le R$. Các đầu mút được nối bằng hai cung của đường tròn $|s| = R$. Miền ở giữa nằm trong mặt phẳng có vết cắt, ở đó $e^{ts} F(s) s^{-2}$ chỉnh hình, nên định lý Cauchy áp dụng được. Trên các cung, $\operatorname{Re} s \le c$, nên $|e^{ts}| \le e^{ct}$, và $|F(s)| \le 1$ với $R$ lớn theo giả thiết 1. Vậy các cung đóng góp không quá $2\pi R \cdot \frac{e^{ct}}{R^2}$, và đại lượng này tiến tới 0. Phần của đường thẳng bị cắt bỏ ở giữa $|s| = R$ và $|{\operatorname{Im} s}| = R$ có độ dài bị chặn, và đóng góp $O(R^{-2})$. Do đó
$$ \varphi(t) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{ts} \, \frac{F(s)}{s^2} \, ds \qquad (t > 0) . $$ {#eq:lopc-second-primitive}

*Hai lần lấy đạo hàm.* Trên vòng, $|s| \ge r$, và $F$ bị chặn bởi một hằng số $B$, vì $F$ liên tục và tiến tới 0 tại vô cực. Trên hai tia, $|e^{ts}| = e^{-t|s|\cos\eta}$. Cho $t \ge t_1 > 0$. Các đạo hàm theo $t$ của hàm dưới dấu tích phân đến cấp 2 không vượt quá $B (1 + r^{-2}) \, e^{-t_1 |s| \cos\eta}$ về môđun trên các tia, và bị chặn trên cung khi $t$ bị chặn. Vậy ta có thể lấy đạo hàm hai lần dưới dấu tích phân (@thm:mct-parameter-derivative), và kết quả liên tục. Điều này cho $\varphi'' = J$ trên $(0, \infty)$, với $J$ lấy từ @eq:lopc-loop.

*Hàm $f$.* Ta có $\varphi' = f_1$, và đạo hàm của $f_1$ là $f$ hầu khắp nơi (@thm:ldiff-ftc). Vậy $f = J$ hầu khắp nơi.

*Khai triển.* Theo giả thiết 1, $F$ bị chặn với $|s| \ge 1$ trong hình quạt đóng. Vậy @thm:asxp-loop áp dụng được cho $F$ với $c = 0$. Định lý ấy nói rằng $J(t)$ không phụ thuộc $r$, và cho @eq:lopc-large-time.
:::

::: example ex:lopc-large-time (Biến đổi ngược của $\frac{1}{s + \sqrt s}$)
Cho $F(s) = \frac{1}{s + \sqrt s} = \frac{1}{\sqrt s (1 + \sqrt s)}$. Trong mặt phẳng có vết cắt, $\operatorname{Re} \sqrt s > 0$, nên $|1 + \sqrt s| \ge 1$, và $F$ chỉnh hình với $|F(s)| \le |s|^{-1/2}$. Với $|s| < 1$,
$$ F(s) = \sum_{n=0}^\infty (-1)^n s^{(n - 1)/2} , \qquad \lambda_n = \frac{n + 1}{2} , \quad a_n = (-1)^n . $$
Số hạng dư sau $n$ số hạng là $\frac{(-1)^n s^{(n-1)/2}}{1 + \sqrt s}$, nên khai triển là đều. Các số hạng với $n$ lẻ cho 0. Với $\Gamma(\frac12) = \sqrt\pi$, $\Gamma(-\frac12) = -2\sqrt\pi$ và $\Gamma(-\frac32) = \frac43 \sqrt\pi$, biến đổi ngược $f$ thỏa mãn
$$ f(t) = \frac{1}{\sqrt{\pi t}} - \frac{1}{2\sqrt\pi \, t^{3/2}} + \frac{3}{4\sqrt\pi \, t^{5/2}} + O(t^{-7/2}) \qquad (t \to \infty) . $$

Hàm $F$ có phải là một biến đổi không, và là biến đổi của hàm nào? Đặt $f(t) = e^t \operatorname{erfc}(\sqrt t)$. Khi đó $f' = f - \frac{1}{\sqrt{\pi t}}$ và $f(0) = 1$, và $f$ bị chặn, vì $e^{y^2} \operatorname{erfc}(y) = \frac{2}{\sqrt\pi} \int_0^\infty e^{-w^2 - 2yw} \, dw \le 1$ với $y \ge 0$. Vậy $s F - 1 = F - s^{-1/2}$ với $s > 1$, theo @eq:lopc-derivative-rule và $\int_0^\infty t^{-1/2} e^{-st} \, dt = \sqrt{\pi/s}$. Điều này cho $F = \frac{1 - s^{-1/2}}{s - 1} = \frac{1}{s + \sqrt s}$, và theo định lý đồng nhất, công thức đúng với $\operatorname{Re} s > 0$.

| $t$ | một số hạng | hai số hạng | ba số hạng | $f(t)$ |
| --- | --- | --- | --- | --- |
| 10 | 0.178412 | 0.169492 | 0.170830 | 0.170578 |
| 100 | 0.0564190 | 0.0561369 | 0.0561411 | 0.0561410 |
:::

::: pitfall pit:lopc-other-singularities (Một điểm kỳ dị trên trục ảo)
Dáng điệu của $F$ tại 0 chỉ đủ khi không có điểm kỳ dị nào khác trong mặt phẳng có vết cắt. Hàm $F(s) = \frac{1}{\sqrt s \, (s^2 + 1)}$ là $s^{-1/2} + O(s^{3/2})$ tại 0, và điều này gợi ý rằng $f(t) \sim \frac{1}{\sqrt{\pi t}}$. Nhưng các cực điểm tại $\pm i$ cho thêm số hạng $2 \operatorname{Re} \frac{e^{it}}{2i\sqrt i} = \sin\big( t - \frac\pi4 \big)$, và số hạng này không tắt dần. Với $t$ lớn, đó là số hạng chính.
:::

::: check chk:lopc-heat
1. Vào thời điểm nào nhiệt độ tại $x = 3$ đạt $\operatorname{erfc}(1) = 0.157299$?
2. Cho $F(s) = \frac{1}{1 + \sqrt s}$. Tìm số hạng chính của biến đổi ngược của $F$ khi $t$ lớn.
3. Giả thiết nào của @thm:lopc-large-time không đúng đối với $F(s) = e^{\sqrt s}$? Hàm $F$ có phải là một biến đổi không?
:::
