---
title: "Ký hiệu hữu tỉ"
source: content/N24-integral-equations/09-wiener-hopf/05-whop-rational.md
source_hash: "3a61b2ae"
translator: agent
reviewed_by: ""
---

Nếu ký hiệu là hữu tỉ, ta tìm các nhân tử từ các không điểm và các cực điểm của nó, và nhân giải là một tổng các hàm mũ. Trường hợp đầu tiên là nhân trong @sec:whop-opening.

## Nhân mũ

Theo @eq:whop-two-transforms, ký hiệu của $k(x) = \lambda e^{-|x|}$ là
$$ \sigma(\omega) = 1 - \frac{2\lambda}{\omega^2 + 1} = \frac{\omega^2 + 1 - 2\lambda}{\omega^2 + 1} . $$ {#eq:whop-exponential-symbol}

::: proposition prop:whop-exponential (Nhân mũ) {lean="none: dựa trên thm:whop-krein"}
Cho $\lambda < \frac12$ là số thực và $b = \sqrt{1 - 2\lambda}$. Khi đó $\sigma_+ = \frac{\omega + ib}{\omega + i}$, $\sigma_- = \frac{\omega - ib}{\omega - i}$, và $\gamma_+(x) = \gamma_-(x) = (1 - b)e^{-bx}$. Với $1 \le p \le \infty$ và $g \in L^p(0, \infty)$, phương trình
$$ u(x) = g(x) + \lambda \int_0^\infty e^{-|x - y|} \, u(y) \, dy $$
có đúng một nghiệm $u \in L^p(0, \infty)$. Nghiệm này là $u(x) = g(x) + \int_0^\infty r(x, y) \, g(y) \, dy$ với
$$ r(x, y) = \frac{1 - b^2}{2b} \, e^{-b|x - y|} - \frac{(1 - b)^2}{2b} \, e^{-b(x + y)} . $$ {#eq:whop-exponential-resolvent}
Với $g = 1$, nghiệm là $u(x) = \frac{1}{b^2} - \big( \frac{1}{b^2} - \frac1b \big) e^{-bx}$.
:::

::: proof
Các không điểm của $\sigma$ là $\pm ib$, và các cực điểm là $\pm i$. Vậy hai phân thức trên là các nhân tử (@prop:whop-unique-factors), và $\kappa = 0$. Từ
$$ \frac{1}{\sigma_+} = 1 + \frac{i(1 - b)}{\omega + ib} $$
và @eq:whop-two-transforms, ta được $\gamma_+$, và $\gamma_- = \gamma_+$ vì $k$ chẵn. Đặt $m = \min(x, y)$. Khi đó $x + y - 2m = |x - y|$, và @cor:whop-resolvent cho
$$ r(x, y) = (1 - b)e^{-b|x-y|} + (1 - b)^2 \int_0^m e^{-b(x + y - 2z)} \, dz , $$
trong đó số hạng thứ hai là
$$ \frac{(1 - b)^2}{2b} \big( e^{-b|x-y|} - e^{-b(x+y)} \big) . $$
Vì $(1 - b) + \frac{(1-b)^2}{2b} = \frac{(1 - b)(1 + b)}{2b}$, đây là @eq:whop-exponential-resolvent. Với $g = 1$, ta dùng @prop:whop-constant với $\sigma_-(0) = b$: $u(x) = \frac1b \big( 1 + \frac{1 - b}{b} (1 - e^{-bx}) \big)$.
:::

Số hạng thứ nhất của @eq:whop-exponential-resolvent là nhân giải của cả đường thẳng. Số hạng thứ hai là phần hiệu chỉnh do có mép. Nó phụ thuộc vào $x + y$, là khoảng cách từ $x$ đến ảnh đối xứng $-y$ của $y$. Nếu $x$ và $y$ ở xa mép, thì số hạng này nhỏ.

::: example ex:whop-three-eighths (Trở lại phương trình ở phần mở đầu)
Với $\lambda = \frac38$, ta có $b = \frac12$ và
$$ r(x, y) = \tfrac34 \, e^{-|x-y|/2} - \tfrac14 \, e^{-(x+y)/2} . $$
Vậy $g = 1$ cho $u(x) = 1 + \frac34 \big( 4 - 2e^{-x/2} \big) - \frac14 \cdot 2 e^{-x/2} = 4 - 2e^{-x/2}$. Đối với hạt, $r(x, y)$ là mật độ của các lần đến sau: khi xuất phát từ $x$, số trung bình các lần đến sau vào một tập $A \subseteq (0, \infty)$ là $\int_A r(x, y) \, dy$.
:::

## Các không điểm phức

::: example ex:whop-cosine (Một nhân có côsin)
Cho $k(x) = \frac34 e^{-|x|} \cos x$. Hàm này bằng $\frac34$ nhân với trung bình cộng của hai hàm mũ có các số mũ $-(1 \pm i)|x|$, và
$$ \sigma(\omega) = \frac{\omega^4 - \frac32 \omega^2 + 1}{\omega^4 + 4} . $$
Các cực điểm là $\pm 1 \pm i$, với cả bốn cách chọn dấu. Các không điểm thỏa mãn $\omega^2 = \frac34 \pm \frac{\sqrt7}{4} i$, nên chúng là $\pm\alpha \pm i\beta$ với $\alpha = \sqrt{7/8}$ và $\beta = \frac{1}{2\sqrt2}$ (@fig:whop-planes). Trong mỗi nửa mặt phẳng có hai không điểm và hai cực điểm, nên $\kappa = 0$. Các điểm ở nửa dưới cho
$$ \sigma_+(\omega) = \frac{(\omega + i\beta)^2 - \alpha^2}{(\omega + i)^2 - 1} = \frac{\omega^2 + \frac{i}{\sqrt2} \omega - 1}{\omega^2 + 2i\omega - 2} . $$
Cho $g = 1$. Ta có $\sigma(0) = \frac14$, nên $u(0) = 2$ và $u(\infty) = 4$ theo @prop:whop-constant. Các cực điểm của $\frac{1}{\sigma_+}$ là $\pm\alpha - i\beta$, nên
$$ u(x) = 4 - e^{-\beta x} (2\cos \alpha x + B \sin \alpha x) $$ {#eq:whop-cosine-solution}
với một hằng số $B$. Theo @eq:whop-constant, $u'(0) = 2\gamma_+(0)$. Khi $|\omega|$ lớn, ta có $\frac{1}{\sigma_+} - 1 \approx \frac{i(2 - 1/\sqrt2)}{\omega}$, và $\hat\gamma_+(\omega) \approx \frac{i \gamma_+(0)}{\omega}$ sau một lần tích phân từng phần. Vậy $\gamma_+(0) = 2 - \frac{1}{\sqrt2}$, và $2\beta - \alpha B = u'(0) = 4 - \sqrt2$ cho
$$ B = \frac{1}{\alpha} \Big( \frac{1}{\sqrt2} + \sqrt2 - 4 \Big) \approx -2.0084 . $$

| $x$ | 0 | 1 | 2 | 3 | 4 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $u(x)$ | 2 | 4.3016 | 5.2375 | 4.8827 | 4.1256 | 3.6625 |

Tại $x = 0$ và tại $\infty$, nghiệm có các giá trị giống như với nhân $\frac38 e^{-|x|}$. Nhưng bây giờ nghiệm vượt lên trên giới hạn của nó và dao động quanh giới hạn này. Các phần thực $\pm\alpha$ của các không điểm cho tần số, và phần ảo $\beta$ cho tốc độ giảm.
:::

Với $k(x) = \lambda e^{-|x|} \cos x$, tử số của ký hiệu là $\omega^4 - 2\lambda\omega^2 + 4 - 4\lambda$. Xem như một đa thức theo $\omega^2$, tử số này có một nghiệm $\ge 0$ khi và chỉ khi $\lambda \ge 2\sqrt2 - 2 \approx 0.8284$. Vậy khi $\lambda$ nhỏ hơn giá trị này, phương trình có nghiệm duy nhất. Tại giá trị này, hai cặp không điểm gặp nhau trên đường thẳng thực.

## Một không điểm trên đường thẳng thực

Với $\lambda \ge \frac12$, ký hiệu @eq:whop-exponential-symbol có các không điểm thực $\pm\beta$ với $\beta = \sqrt{2\lambda - 1}$. Định lý Krein không nói gì về trường hợp này.

::: proposition prop:whop-critical (Không có chỉ số khi có không điểm thực) {lean="none: dựa trên thm:whop-krein"}
Cho $\lambda \ge \frac12$, $k(x) = \lambda e^{-|x|}$ và $1 \le p \le \infty$. Khi đó $W_\sigma$ không phải là một toán tử Fredholm trên $L^p(0, \infty)$.
:::

::: proof
Với $0 < \varepsilon < 1$, đặt
$$ \sigma_\varepsilon^+(\omega) = \frac{(\omega - \beta - i\varepsilon)(\omega + \beta - i\varepsilon)}{\omega^2 + 1} , \qquad \sigma_\varepsilon^-(\omega) = \frac{(\omega - \beta + i\varepsilon)(\omega + \beta + i\varepsilon)}{\omega^2 + 1} . $$
Cả hai hàm thuộc $\mathcal{W}$, có giới hạn 1 và không có không điểm thực. Trong nửa mặt phẳng trên có một cực điểm. Hàm $\sigma_\varepsilon^+$ có hai không điểm ở đó, còn $\sigma_\varepsilon^-$ không có không điểm nào ở đó. Vậy số vòng quấn của chúng là 1 và $-1$, và các toán tử có chỉ số $-1$ và 1 theo @thm:whop-krein. Mặt khác,
$$ \sigma_\varepsilon^\pm(\omega) - \sigma(\omega) = \frac{\mp 2i\varepsilon\omega - \varepsilon^2}{\omega^2 + 1} . $$
Các hàm $\frac{1}{\omega^2 + 1}$ và $\frac{\omega}{\omega^2 + 1}$ thuộc $\mathcal{W}$, nên chuẩn của hiệu này trong $\mathcal{W}$ không vượt quá $c\varepsilon$. Do đó trong mỗi lân cận của $W_\sigma$ có các toán tử Fredholm với chỉ số 1 và có các toán tử Fredholm khác với chỉ số $-1$. Nếu $W_\sigma$ là một toán tử Fredholm, thì chỉ số phải là hằng số ở gần nó (@prop:fred-open).
:::

Khi $\lambda$ tăng qua $\frac12$, toán tử chuyển từ một song ánh sang một toán tử không có chỉ số. Với $p = \infty$ và $\lambda > \frac12$, phương trình thuần nhất có nghiệm @eq:whop-opening-wave. Với $p = 2$, ảnh của toán tử không đóng (@exr:whop-closed-range).

## Phương trình vi phân tương ứng

Trong @sec:whop-opening, ta đã giải phương trình bằng một phương trình vi phân. Cho $g$ bị chặn và có hai đạo hàm liên tục, và cho $u$ là một nghiệm bị chặn. Cùng các bước ấy cho
$$ -u'' + b^2 u = g - g'' , \qquad u'(0) - g'(0) = u(0) - g(0) . $$ {#eq:whop-boundary-problem}
Phương trình vi phân này là $(\omega^2 + b^2) \hat u = (\omega^2 + 1) \hat g$ với $\omega$ được thay bằng $i \frac{d}{dx}$. Vậy tử số của ký hiệu tác động lên $u$, và mẫu số tác động lên $g$.

Điều này đúng với mỗi ký hiệu hữu tỉ $\sigma = \frac{P}{Q}$. Phương trình $W_\sigma u = g$ là một phương trình vi phân $P\big( i\frac{d}{dx} \big) u = Q\big( i\frac{d}{dx} \big) g$ với các điều kiện biên tại 0. Phép đếm rất đơn giản:

- Phương trình vi phân không có $g$ có các nghiệm $e^{-i\omega x}$ ứng với các không điểm $\omega$ của $P$. Các nghiệm bị chặn ứng với các không điểm trong nửa mặt phẳng dưới. Một không điểm cấp $m$ cho $m$ nghiệm, với các thừa số $1, x, \dots, x^{m-1}$.
- Hàm $v = u - g$ bằng $\int_0^\infty k(x - y) u(y) \, dy$. Ta có thể dùng công thức này cả khi $x < 0$. Ở đó $Q\big( i\frac{d}{dx} \big) v = 0$, và chỉ các cực điểm trong nửa mặt phẳng trên xuất hiện, vì $v$ bị chặn khi $x \to -\infty$. Tại $x = 0$, hàm $v$ và các đạo hàm có cấp nhỏ hơn bậc của $Q$ được nối tiếp không có bước nhảy, sai khác các số hạng đến từ $u(0)$ và các đạo hàm của $u$ tại đó. Vậy số điều kiện biên bằng bậc của $Q$ trừ đi số cực điểm trong nửa mặt phẳng trên. Đây là số cực điểm trong nửa mặt phẳng dưới.

Số hằng số tự do trừ đi số điều kiện bằng số không điểm trừ đi số cực điểm của $\sigma$, trong đó ta chỉ đếm các điểm trong nửa mặt phẳng dưới. Một ký hiệu có giới hạn 1 có số không điểm bằng số cực điểm, nên số này là $-\kappa$. Phương trình tích phân che giấu phép đếm này, còn số vòng quấn làm nó hiện ra.

::: check chk:whop-rational
1. Tìm $b$, nhân giải và nghiệm với $g = 1$ nếu $\lambda = -4$.
2. Viết phương trình ứng với $\sigma(\omega) = \frac{\omega + i}{\omega - i}$ thành một phương trình vi phân. Phương trình này có bao nhiêu điều kiện biên?
3. Cho $\lambda \to \frac12$ với $\lambda < \frac12$. Giới hạn của $r(x, y)$ trong @eq:whop-exponential-resolvent là gì?
:::
