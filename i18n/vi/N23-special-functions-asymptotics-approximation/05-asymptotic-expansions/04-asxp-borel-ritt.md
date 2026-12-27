---
title: "Mọi chuỗi đều là một khai triển"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/04-asxp-borel-ritt.md
source_hash: "c1464b6f"
translator: agent
reviewed_by: ""
---

## Định lý

Các hệ số $(-1)^n n!$ của $S$ tăng nhanh. Chúng có thể tăng như $n^{n^2}$ không? Có cần điều kiện nào đối với các số $a_n$ để $\sum a_n z^n$ là khai triển tiệm cận của một hàm nào đó không? Không cần điều kiện nào, ngay cả đối với hàm chỉnh hình.

::: theorem thm:asxp-borel-ritt (Định lý Borel-Ritt) {lean="none: Mathlib không có khai triển tiệm cận"}
Cho $a_0, a_1, a_2, \dots$ là các số phức tùy ý. Khi đó có một hàm $F$, chỉnh hình với $0 < |z| < 1$ và $|\arg z| < \pi$, sao cho
$$ F(z) \sim \sum_{n=0}^{\infty} a_n z^n \qquad (z \to 0) , $$
đều với $|\arg z| < \pi$. Một hàm như vậy, với lũy thừa chính, là
$$ F(z) = \sum_{n=0}^{\infty} a_n z^n \big( 1 - e^{-b_n z^{-1/3}} \big) , \qquad b_n = \frac{1}{1 + |a_n|} . $$ {#eq:asxp-ritt}
:::

Đây là **định lý Borel-Ritt**. Ý tưởng là nhân mỗi số hạng với một thừa số làm được hai việc. Với $n$ cố định và $z \to 0$, thừa số gần 1 đến mức không lũy thừa nào của $z$ nhận ra sự khác biệt. Với $z$ cố định và $n \to \infty$, thừa số nhỏ đến mức chuỗi hội tụ, vì $b_n$ nhỏ khi $a_n$ lớn. @fig:asxp-ritt cho thấy ba thừa số.

::: figure fig:asxp-ritt {fig=n23-asxp-ritt width=0.75}
Các thừa số $1 - e^{-b x^{-1/3}}$ với $0 < x < 1$ ứng với $b = \frac12$, $\frac17$ và $\frac1{121}$ (từ trên xuống dưới). Đối với $a_n = (-1)^n n!$, đây là các số $b_n$ với $n = 1$, 3 và 5. Mỗi thừa số tiến tới 1 khi $x \to 0$, và $b$ càng nhỏ thì điều này xảy ra càng gần 0.
:::

::: proof
Cho $z$ thuộc miền đã nêu, và đặt $u = z^{-1/3}$. Khi đó $|\operatorname{Arg} u| < \frac\pi3$, nên $\operatorname{Re} u \ge \frac12 |u| = \frac12 |z|^{-1/3} > 0$. Ta dùng hai cận với $w \in \mathbb{C}$ thỏa mãn $\operatorname{Re} w \ge 0$:
$$ |1 - e^{-w}| \le |w| , \qquad |1 - e^{-w}| \le 2 . $$ {#eq:asxp-ritt-factor}
Cận thứ nhất suy ra từ $1 - e^{-w} = w \int_0^1 e^{-sw} \, ds$.

*Hàm $F$ chỉnh hình.* Theo cận thứ nhất, số hạng thứ $n$ có môđun không vượt quá $|a_n| |z|^n \, b_n |z|^{-1/3} \le |z|^{n - 1/3}$. Trên một tập con compact của miền, ta có $0 < r_1 \le |z| \le r_2 < 1$, nên chuỗi hội tụ đều trên tập đó. Theo @thm:cif-weierstrass, tổng là hàm chỉnh hình.

*Khai triển.* Cố định $N \ge 0$ và cho $|z| \le \frac12$. Khi đó
$$ F(z) - \sum_{n=0}^{N-1} a_n z^n = - \sum_{n=0}^{N-1} a_n z^n e^{-b_n u} + a_N z^N \big( 1 - e^{-b_N u} \big) + \sum_{n=N+1}^{\infty} a_n z^n \big( 1 - e^{-b_n u} \big) . $$
Ta chặn từng phần trong ba phần. Trong tổng đầu, gọi $b$ là số nhỏ nhất trong các số $b_0, \dots, b_{N-1}$. Tổng này có môđun không vượt quá $e^{-b |u| / 2} \sum_{n<N} |a_n|$. Vì $|z| = |u|^{-3}$, thương của cận này với $|z|^N$ không vượt quá một hằng số nhân với $|u|^{3N} e^{-b |u|/2}$, và đây là một hàm bị chặn theo $|u| > 0$. Vậy phần thứ nhất là $O(z^N)$. Phần thứ hai không vượt quá $2 |a_N| |z|^N$. Phần thứ ba không vượt quá
$$ \sum_{n=N+1}^{\infty} |z|^{n - 1/3} = \frac{|z|^{N + 2/3}}{1 - |z|} \le 2 |z|^{N} . $$
Không hằng số nào phụ thuộc vào $\arg z$, nên khai triển đúng đều với $|\arg z| < \pi$.
:::

Có một lý do để chọn lũy thừa $\frac13$. Ta cần $\operatorname{Re} z^{-\kappa} \ge c |z|^{-\kappa}$ với một $c > 0$ trong toàn bộ hình quạt, nên $\kappa \pi$ phải nhỏ hơn $\frac\pi2$. Mọi $\kappa < \frac12$ đều dùng được. Đối với một hình quạt $|\arg z| < \theta$ có độ mở bất kỳ, kể cả trên mặt Riemann của lôgarit, cùng chứng minh đó dùng được với $0 < \kappa \le 1$ và $\kappa < \frac{\pi}{2\theta}$. Theo @prop:asxp-convergent, không hàm nào như vậy chỉnh hình trong toàn bộ một lân cận của 0 bỏ đi điểm 0, trừ khi $\sum a_n z^n$ hội tụ ở đó.

## Điều mà định lý không cho

Hàm $F$ là một trong nhiều hàm. Ta có thể cộng $e^{-z^{-1/3}}$ hoặc một bội bất kỳ của hàm này vào $F$, mà khai triển vẫn như cũ. Nếu chuỗi sinh ra từ một hàm mà ta biết thì nói chung $F$ là một hàm khác.

::: example ex:asxp-ritt (Hai hàm có cùng một khai triển)
Cho $a_n = (-1)^n n!$, nên $b_n = \frac{1}{1 + n!}$. Hàm $F$ của @eq:asxp-ritt và tích phân $S$ có cùng khai triển khi $x \to 0+$.

| $x$ | $F(x)$ | $S(x)$ |
| --- | --- | --- |
| $10^{-1}$ | $0.602348659$ | $0.915633339$ |
| $10^{-2}$ | $0.892940972$ | $0.990194229$ |
| $10^{-3}$ | $0.992270715$ | $0.999001994$ |
| $10^{-4}$ | $0.999879047$ | $0.999900020$ |
| $10^{-6}$ | $0.999999000$ | $0.999999000$ |

Tại $x = 10^{-6}$, hai hàm chỉ khác nhau $1.9 \cdot 10^{-22}$. Tại $x = 0.1$, hai hàm có rất ít điểm chung. Hàm mũ $e^{-b_n x^{-1/3}}$ nhỏ hơn mọi bậc của thang, nhưng với các $x$ này nó không nhỏ.
:::

::: pitfall pit:asxp-constants (Khai triển không nói gì tại một điểm riêng lẻ)
Các hằng số trong $O(z^N)$ là một phần của thông tin. Nếu bạn chỉ biết các hệ số, bạn không biết gì về giá trị của hàm tại $x = 0.1$. Mọi khai triển có ích đều cần một cận cho sai số, như trong @eq:asxp-euler-remainder, hoặc một cách thứ hai để kiểm tra kết quả.
:::

Vậy các hệ số không xác định hàm. Có điều kiện nào về độ lớn của các sai số xác định được hàm không? Đối với $S$, sai số sau $N$ số hạng không vượt quá $N! \, |x|^N$ trên nửa đường thẳng. Nếu một cận dạng $C A^N N! \, |z|^N$ đúng trong một hình quạt rộng hơn một nửa mặt phẳng thì hàm là duy nhất. Đây là một định lý của Watson. @exr:asxp-watson-unique chứng minh định lý này.

Đối với hàm thực, định lý có một dạng cổ điển: mỗi dãy số là dãy các đạo hàm tại 0 của một hàm trơn trên $\mathbb{R}$. Đây là định lý Borel, và @exr:asxp-borel suy ra định lý này từ @thm:asxp-borel-ritt.

::: check chk:asxp-borel-ritt
1. Cho mọi $a_n = 0$. Hàm $F$ trong @eq:asxp-ritt là hàm nào? Nêu một hàm $G \ne 0$ có cùng khai triển, đều với $|\arg z| < \pi$.
2. Cho $a_n = 1$ với mọi $n$, nên $\sum a_n z^n = \frac{1}{1 - z}$ với $|z| < 1$. Tính $F$. Hàm này bằng $\frac{1}{1 - z}$ nhân với thừa số nào?
3. Vì sao chứng minh không dùng được với $z^{-1/2}$ thay cho $z^{-1/3}$?
:::
