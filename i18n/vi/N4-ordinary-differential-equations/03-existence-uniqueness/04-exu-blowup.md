---
title: Rời khỏi mọi tập compact
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/04-exu-blowup.md
source_hash: "75428fb3"
translator: agent
reviewed_by: ""
---

Một khoảng cực đại $(\omega_-, \omega_+)$ có thể kết thúc vì hai lý do. Nghiệm có thể tiến ra vô cùng, như $1/(1 - t)$ tại $t = 1$. Hoặc đồ thị có thể chạm vào biên của $U$, như một nghiệm của $y' = -t/y$ trên nửa mặt phẳng $y > 0$ khi nó tới $y = 0$. Mục này chứng minh rằng không có lý do thứ ba. Một nghiệm cực đại không thể dừng lại ở giữa $U$: đồ thị của nó rời khỏi mọi tập compact của $U$, và không quay trở lại.

## Định lý

Với một tập compact $K \subseteq U$ và $\delta > 0$, cho $K_\delta$ là tập các điểm $(s, \mathbf{y})$ với $|s - t| \le \delta$ và $\lVert \mathbf{y} - \mathbf{x} \rVert \le \delta$ với một $(t, \mathbf{x}) \in K$ nào đó. Hàm $(t, \mathbf{x}) \mapsto \max(|t|, \lVert \mathbf{x} \rVert)$ là một chuẩn trên $\mathbb{R} \times \mathbb{R}^n$, và $K_\delta$ là tập các điểm có khoảng cách tới $K$ không vượt quá $\delta$ theo chuẩn này. Phần bù của $U$ đóng và rời với $K$, nên khoảng cách từ nó tới $K$ là dương (@cor:mcont-nearest-point). Vậy $K_\delta \subseteq U$ với một $\delta > 0$ đủ nhỏ. Tập $K_\delta$ đóng và bị chặn, nên nó compact.

::: theorem thm:exu-blowup (Một nghiệm cực đại rời khỏi mọi tập compact)
Cho $\mathbf{f}$ liên tục và Lipschitz địa phương theo $\mathbf{x}$ trên $U$, và cho $\mathbf{x}$ là một nghiệm cực đại trên $(\omega_-, \omega_+)$. Khi đó với mỗi tập compact $K \subseteq U$, có một $t_K < \omega_+$ sao cho $(t, \mathbf{x}(t)) \notin K$ với mọi $t \in (t_K, \omega_+)$. Điều tương tự đúng tại $\omega_-$.
:::

::: proof
Nếu $\omega_+ = \infty$, lấy $t_K$ lớn hơn mọi thời điểm của các điểm của $K$. Giả sử $\omega_+ < \infty$. Chọn $\delta > 0$ với $K_\delta \subseteq U$, cho $M > 0$ là một cận của $\lVert \mathbf{f} \rVert$ trên $K_\delta$, và đặt $h = \min(\delta, \delta/M)$.

Với mỗi điểm $(s, \boldsymbol{\xi}) \in K$, hộp $[s - \delta, s + \delta] \times \bar B(\boldsymbol{\xi}, \delta)$ nằm trong $K_\delta$. Vậy @thm:exu-picard-lindelof, với $a = r = \delta$ và cận $M$, cho một nghiệm đi qua $(s, \boldsymbol{\xi})$ trên $[s - h, s + h]$. Độ dài $h$ là như nhau với mọi điểm của $K$.

Giả sử khẳng định sai. Khi đó có những thời điểm $t$ gần $\omega_+$ tùy ý với $(t, \mathbf{x}(t)) \in K$. Lấy một thời điểm như vậy với $t > \omega_+ - h$. Nghiệm $\mathbf{y}$ đi qua $(t, \mathbf{x}(t))$ trên $[t - h, t + h]$ trùng với $\mathbf{x}$ tại $t$. Theo @lem:exu-gluing, chúng dán thành một nghiệm trên $(\omega_-, \omega_+) \cup [t, t + h]$, và $t + h > \omega_+$. Điều này mâu thuẫn với tính cực đại của $\mathbf{x}$. Đầu mút $\omega_-$ cũng vậy, với các nghiệm trên $[s - h, s]$.
:::

Chứng minh cho thấy nhiều hơn khẳng định: một nghiệm nằm trong $K$ tại thời điểm $t$ thì sống ít nhất tới $t + h$, với một $h$ chỉ phụ thuộc vào $K$. @fig:exu-maximal cho thấy hai cách để rời đi. Trong hình (a), miền là một nửa mặt phẳng và đồ thị chạm vào biên của nó. Trong hình (b), miền là toàn mặt phẳng và nghiệm tiến ra vô cùng.

::: figure fig:exu-maximal {fig=n4-exu-maximal panels=2 cols=2 width=1.0}
(a) Nghiệm cực đại $y = \sqrt{4 - t^2}$ của $y' = -t/y$ trên nửa mặt phẳng $y > 0$, với $y(0) = 2$. Khoảng cực đại của nó là $(-2, 2)$. Nó rời hình chữ nhật compact $K$ (nét đứt) và chạm vào biên $y = 0$ của miền, nơi vế phải không xác định. (b) Nghiệm cực đại $y = \tan t$ của $y' = 1 + y^2$ với $y(0) = 0$, trên $(-\pi/2, \pi/2)$. Nó rời mỗi tập compact của mặt phẳng bằng cách tiến ra vô cùng, với các tiệm cận $t = \pm\pi/2$ (nét đứt).
:::

## Bùng nổ trên một dải

Khi $U$ là một dải $J \times \mathbb{R}^n$, biên duy nhất mà một nghiệm có thể tới trong thời gian hữu hạn là ở vô cùng.

::: corollary cor:exu-blowup-strip (Bùng nổ trên một dải)
Cho $U = (\alpha, \beta) \times \mathbb{R}^n$ với $-\infty \le \alpha < \beta \le \infty$, và cho $\mathbf{x}$ là một nghiệm cực đại trên $(\omega_-, \omega_+)$. Nếu $\omega_+ < \beta$ thì $\lVert \mathbf{x}(t) \rVert \to \infty$ khi $t \to \omega_+$. Nếu $\omega_- > \alpha$ thì $\lVert \mathbf{x}(t) \rVert \to \infty$ khi $t \to \omega_-$.
:::

::: proof
Cho $\omega_+ < \beta$, cho $t_0 \in (\omega_-, \omega_+)$, và cho $R > 0$. Tập $K = [t_0, \omega_+] \times \bar B(\mathbf{0}, R)$ compact, và nó nằm trong $U$ vì $\alpha < t_0$ và $\omega_+ < \beta$. Theo @thm:exu-blowup, $(t, \mathbf{x}(t)) \notin K$ với $t$ gần $\omega_+$. Với các $t$ này, thời điểm nằm trong $[t_0, \omega_+]$, nên $\lVert \mathbf{x}(t) \rVert > R$.
:::

Vậy nghiệm không chỉ trở nên không bị chặn: chuẩn của nó dần tới vô cùng. Khi $\omega_+ < \infty$ và $\lVert \mathbf{x}(t) \rVert \to \infty$ khi $t \to \omega_+$, ta nói rằng nghiệm bùng nổ trong thời gian hữu hạn, và ta gọi đây là một sự **bùng nổ trong thời gian hữu hạn**. Với $y' = y^2$ và $y(0) = c > 0$, thời điểm bùng nổ là $1/c$. Một giá trị ban đầu lớn hơn bùng nổ sớm hơn, như @fig:exu-opening cho thấy.

::: example ex:exu-cubic-damping (Một sự bùng nổ trong quá khứ)
Phương trình $x' = -x^3$ trên $U = \mathbb{R}^2$ có các nghiệm $x = x_0/\sqrt{1 + 2x_0^2 t}$ với $x(0) = x_0 \ne 0$. Khoảng cực đại là $(-1/(2x_0^2), \infty)$. Xuôi theo thời gian, nghiệm suy giảm về $0$, còn ngược thời gian thì nó bùng nổ tại $t = -1/(2x_0^2)$. Đường pha của Chương 1 chỉ thấy sự suy giảm: nó cho thấy các mũi tên hướng về $0$, chứ không cho thấy thời gian mà một nghiệm cần.
:::

::: example ex:exu-riccati-blowup (Ví dụ xuyên suốt bùng nổ)
Ta chứng minh khẳng định của Chương 1 rằng các nghiệm của $y' = y^2 - t$ rời khỏi phễu ngược qua $\beta(t) = \sqrt{t + 1}$ tiến ra vô cùng trong thời gian hữu hạn.

Trước hết, một nghiệm tới một điểm $(t_1, b)$ với $b \ge 1$ và $b^2 \ge 2t_1 + 4$ thì bùng nổ trước $t_1 + 2/b$. Khi $y \ge b$ và $t_1 \le t \le t_1 + 2/b$, ta có $t \le t_1 + 2 \le b^2/2 \le y^2/2$, nên $y' \ge y^2/2 > 0$. Vậy $y$ tăng và ở trên $b$ trên khoảng này, và $(1/y)' = -y'/y^2 \le -\tfrac12$. Khi đó $1/y(t) \le 1/b - (t - t_1)/2$, và vế phải bằng $0$ tại $t_1 + 2/b$. Một nghiệm dương không thể tới thời điểm này, nên $\omega_+ \le t_1 + 2/b$, và theo @cor:exu-blowup-strip, $y \to \infty$.

Bây giờ giả sử một nghiệm cắt $\beta$ đi lên tại một thời điểm $t_0$. Theo @prop:foe-fences, nó ở trên $\beta$, nên $y \ge \sqrt{t + 1}$ và $y' = y^2 - t \ge 1$ với $t \ge t_0$. Nếu $\omega_+ < \infty$ thì ta xong theo @cor:exu-blowup-strip. Trong trường hợp còn lại, $y(t) \ge t - t_0$ với mọi $t \ge t_0$, và với $t$ lớn, điều này cho $y(t) \ge 1$ và $y(t)^2 \ge (t - t_0)^2 \ge 2t + 4$. Theo phần đầu, nghiệm bùng nổ, nên $\omega_+ < \infty$ trong cả hai trường hợp.
:::

## Sự tồn tại toàn cục

Định lý biến câu hỏi về sự tồn tại toàn cục thành một câu hỏi về các cận. Một nghiệm vẫn bị chặn trên một dải thì không thể rời khỏi các tập compact, nên nó tồn tại chừng nào dải còn tồn tại. Cận đơn giản nhất là một điều kiện tăng trưởng của $\mathbf{f}$.

::: proposition prop:exu-linear-growth (Các trường tăng trưởng tuyến tính)
Cho $\mathbf{f}$ liên tục và Lipschitz địa phương theo $\mathbf{x}$ trên $U = (\alpha, \beta) \times \mathbb{R}^n$, và giả sử có các hàm liên tục $a, b \ge 0$ trên $(\alpha, \beta)$ với
$$ \lVert \mathbf{f}(t, \mathbf{x}) \rVert \le a(t) + b(t) \lVert \mathbf{x} \rVert \qquad \text{với mọi } (t, \mathbf{x}) \in U . $$ {#eq:exu-linear-growth}
Khi đó mọi nghiệm cực đại tồn tại trên toàn bộ $(\alpha, \beta)$.
:::

::: proof
Cho $\mathbf{x}$ là một nghiệm cực đại trên $(\omega_-, \omega_+)$ với $\mathbf{x}(t_0) = \mathbf{x}_0$, và giả sử $\omega_+ < \beta$. Trên đoạn compact $[t_0, \omega_+]$, các hàm $a$ và $b$ có giá trị lớn nhất $A$ và $B$. Với $t_0 \le t < \omega_+$, phương trình tích phân cho
$$ \lVert \mathbf{x}(t) \rVert \le \lVert \mathbf{x}_0 \rVert + \int_{t_0}^t \big( A + B \lVert \mathbf{x}(s) \rVert \big) \, ds \le \lVert \mathbf{x}_0 \rVert + A(\omega_+ - t_0) + B \int_{t_0}^t \lVert \mathbf{x}(s) \rVert \, ds . $$
Với mỗi $c \in (t_0, \omega_+)$, bất đẳng thức Grönwall trên $[t_0, c]$ cho $\lVert \mathbf{x}(t) \rVert \le \big( \lVert \mathbf{x}_0 \rVert + A(\omega_+ - t_0) \big) e^{B(\omega_+ - t_0)}$. Cận này không phụ thuộc vào $c$, nên $\mathbf{x}$ bị chặn trên $[t_0, \omega_+)$. Điều này mâu thuẫn với @cor:exu-blowup-strip. Đầu mút $\omega_-$ cũng vậy.
:::

Các hệ tuyến tính $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ thỏa @eq:exu-linear-growth với $a = \lVert \mathbf{b} \rVert$ và $b = \lVert A \rVert$, nên các nghiệm của chúng tồn tại trên toàn bộ khoảng của các hệ số. Mỗi trường có đạo hàm $D_{\mathbf{x}}\mathbf{f}$ bị chặn cũng vậy, chẳng hạn con lắc, vì khi đó $\lVert \mathbf{f}(t, \mathbf{x}) \rVert \le \lVert \mathbf{f}(t, \mathbf{0}) \rVert + L \lVert \mathbf{x} \rVert$. Một sự tăng trưởng nhanh hơn tuyến tính có thể bùng nổ hoặc không: $x' = x^2$ bùng nổ còn $x' = -x^3$ thì không, xuôi theo thời gian. Các cận đến từ chính phương trình, như một năng lượng bảo toàn, thường tốt hơn các cận của $\mathbf{f}$. @sec:exu-time-change đưa ra một ví dụ.

::: check chk:exu-blowup
1. Mỗi nghiệm của $x' = x \cos x + \sin t$ có tồn tại trên toàn bộ $\mathbb{R}$ không?
2. Tìm khoảng cực đại của nghiệm của $y' = y^3$ với $y(0) = 1$, và giới hạn của $y$ tại đầu mút phải của nó.
3. Một nghiệm cực đại trên dải $\mathbb{R} \times \mathbb{R}^n$ bị chặn trên $[0, \omega_+)$. Bạn có thể nói gì về $\omega_+$?
:::
