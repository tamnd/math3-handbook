---
title: "Lớp kép"
source: content/N24-integral-equations/05-boundary-integral-equations/03-layr-double.md
source_hash: "b859c86b"
translator: agent
reviewed_by: ""
---

Trong @sec:layr-opening, nghiệm là một tích phân của các lưỡng cực trên biên. Bây giờ ta đặt tên cho hàm này và tính các giới hạn của hàm tại đường cong.

Cho $\varphi \in C(\Gamma)$. **Thế vị lớp kép** (double layer potential) của $\varphi$ là hàm
$$ D\varphi(x) = \int_\Gamma \frac{\partial \Phi(x - y)}{\partial n(y)} \, \varphi(y) \, ds(y) = \int_\Gamma \frac{(x - y) \cdot n(y)}{2\pi |x - y|^2} \, \varphi(y) \, ds(y) , \qquad x \notin \Gamma . $$ {#eq:layr-double}
Ta gọi $\varphi$ là mật độ của thế vị này. Tên gọi “lớp kép” đến từ hai lớp điện tích trái dấu cách nhau một khoảng nhỏ.

Với $y$ cố định, nhân điều hòa theo $x \ne y$. Trên một hình tròn cách $\Gamma$ một khoảng dương, mọi đạo hàm của nhân theo $x$ đều bị chặn, đều theo $y \in \Gamma$. Vậy ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative), và $D\varphi$ điều hòa trong $\Omega$ và trong $\Omega'$. Ở xa đường cong, hàm này nhỏ. Nhân không vượt quá $\frac{1}{2\pi |x - y|}$, và các đạo hàm của nhân theo $x$ có cỡ $|x - y|^{-2}$, nên
$$ |D\varphi(x)| \le \frac{A}{|x|} , \qquad |\nabla D\varphi(x)| \le \frac{A}{|x|^2} \qquad \text{với các giá trị lớn của } |x| , $$ {#eq:layr-double-decay}
trong đó số $A$ phụ thuộc vào $\varphi$.

## Nhân trên đường cong

Nếu $x$ nằm trên $\Gamma$, thì cả tử số và mẫu số của nhân đều tiến tới 0 khi $y \to x$. Với một đường cong lớp $C^2$, thương của chúng có giới hạn.

::: lemma lem:layr-kernel (Nhân liên tục) {lean="none: thư viện không có đường cong kín lớp C^2 cùng với pháp tuyến và không có thế vị của các lớp"}
Với $x, y \in \Gamma$, đặt
$$ k(x, y) = \frac{(x - y) \cdot n(y)}{2\pi |x - y|^2} \quad (x \ne y) , \qquad k(x, x) = - \frac{\kappa(x)}{4\pi} . $$ {#eq:layr-kernel}
Khi đó $k$ liên tục trên $\Gamma \times \Gamma$.
:::

::: proof
Mỗi cặp điểm của $\Gamma$ có các tham số $t$ và $\tau$ với $|t - \tau| \le \pi$. Công thức Taylor với phần dư dạng tích phân nói rằng
$$ \gamma(t) = \gamma(\tau) + (t - \tau) \, \gamma'(\tau) + (t - \tau)^2 R(t, \tau) , \qquad R(t, \tau) = \int_0^1 (1 - \sigma) \, \gamma''(\tau + \sigma (t - \tau)) \, d\sigma . $$
Ta cũng viết $\gamma(t) - \gamma(\tau) = (t - \tau) \, B(t, \tau)$ với $B(t, \tau) = \int_0^1 \gamma'(\tau + \sigma(t - \tau)) \, d\sigma$. Các hàm $R$ và $B$ liên tục theo cả hai biến đồng thời, vì $\gamma''$ và $\gamma'$ liên tục đều. Theo phần 1 của @lem:layr-tube, $B(t, \tau) \ne 0$ với $|t - \tau| \le \pi$.

Tích vô hướng của $\gamma'(\tau)$ với $n(\tau)$ bằng 0. Vậy với $0 < |t - \tau| \le \pi$, thừa số $(t - \tau)^2$ được giản ước, và
$$ k(\gamma(t), \gamma(\tau)) = \frac{R(t, \tau) \cdot n(\tau)}{2\pi \, |B(t, \tau)|^2} . $$ {#eq:layr-kernel-smooth}
Vế phải liên tục với $|t - \tau| \le \pi$, kể cả tại $t = \tau$. Ở đó $R = \frac12 \gamma''(t)$ và $B = \gamma'(t)$, nên theo @eq:layr-curvature, giá trị của vế phải là
$$ \frac{\gamma''(t) \cdot n(t)}{4\pi |\gamma'(t)|^2} = - \frac{\kappa(t)}{4\pi} . $$
:::

Chứng minh cần đạo hàm cấp hai của $\gamma$ và không cần đạo hàm cấp ba. Chứng minh cũng cho nhiều hơn một giới hạn dọc theo đường chéo: $x$ và $y$ có thể di chuyển cùng một lúc. Trong chương trình, đường chéo của ma trận là giá trị $-\frac{\kappa}{4\pi}$, chứ không phải là giá trị lấy từ một điểm bên cạnh.

Gọi $K$ là toán tử có nhân này,
$$ (K\varphi)(x) = \int_\Gamma k(x, y) \, \varphi(y) \, ds(y) , \qquad x \in \Gamma . $$ {#eq:layr-operator}
Theo phần 1 của @lem:layr-tube, các điểm của $\Gamma$ cách $x$ một khoảng nhỏ hơn $\rho$ tạo thành một tập có độ dài không vượt quá một hằng số nhân với $\rho$. Vậy $\Gamma$ với độ dài $ds$ là một trong các không gian của @sec:fdet-alternative, với $d = 1$ trong @eq:fdet-balls. Theo @thm:fdet-weak-compact, $K$ là một toán tử compact trên $C(\Gamma)$ và trên $L^2(\Gamma)$. Trường hợp giữa của @lem:layr-gauss là
$$ K 1 = - \tfrac12 . $$ {#eq:layr-operator-one}

## Bước nhảy

Ba số $-1$, $-\frac12$ và $0$ của bổ đề Gauss cho thấy ta có thể chờ đợi điều gì. Thế vị $D1$ có bước nhảy tại $\Gamma$, và giá trị trên $\Gamma$ là trung bình của hai giới hạn. Định lý tiếp theo nói điều tương tự cho mỗi mật độ liên tục. Ý tưởng của định lý là trừ khỏi $\varphi$ giá trị của nó tại điểm gần nhất của $\Gamma$. Phần còn lại của mật độ nhỏ ở những chỗ nhân lớn.

::: theorem thm:layr-double-jump (Bước nhảy của thế vị lớp kép) {lean="none: thư viện không có thế vị của các lớp và không có các hệ thức bước nhảy"}
Cho $\varphi \in C(\Gamma)$. Hàm $D\varphi$ trên $\Omega$ có một mở rộng liên tục lên $\Omega \cup \Gamma$, và hàm $D\varphi$ trên $\Omega'$ có một mở rộng liên tục lên $\Omega' \cup \Gamma$. Các giá trị biên từ phía trong và từ phía ngoài là
$$ (D\varphi)^{\mathrm{in}} = K\varphi - \tfrac12 \varphi , \qquad (D\varphi)^{\mathrm{ex}} = K\varphi + \tfrac12 \varphi . $$ {#eq:layr-double-jump}
:::

::: proof
Kế hoạch như sau. Ta chặn tích phân của môđun của nhân bằng cùng một số với mọi $x$ ở gần $\Gamma$. Sau đó, với mật độ $\varphi - \varphi(x_0)$, ta so sánh điểm $x$ với điểm $x_0$ của $\Gamma$ gần $x$ nhất. Cuối cùng, bổ đề Gauss cho phần ứng với hằng số $\varphi(x_0)$.

*Bước 1: một cận đều.* Cho $x \notin \Gamma$, gọi $x_0 \in \Gamma$ là một điểm có khoảng cách nhỏ nhất đến $x$, và đặt $\delta = |x - x_0|$. Với $y \in \Gamma$, đặt $r = |x_0 - y|$. Theo phần 2 của @lem:layr-tube,
$$ |(x - y) \cdot n(y)| \le |x - x_0| + |(x_0 - y) \cdot n(y)| \le \delta + C r^2 . $$
Ta có $|x - y| \ge \delta$, và $|x - y| \ge \frac r2$ theo @eq:layr-near. Vậy $5 |x - y|^2 \ge \delta^2 + r^2$, và vì $5 < 2\pi$,
$$ \Big| \frac{\partial \Phi(x - y)}{\partial n(y)} \Big| \le \frac{\delta + C r^2}{\delta^2 + r^2} \le \frac{\delta}{\delta^2 + r^2} + C . $$ {#eq:layr-kernel-bound}
Gọi $t_0$ và $\tau$ là các tham số của $x_0$ và $y$ với $|\tau - t_0| \le \pi$. Theo phần 1 của @lem:layr-tube, $r \ge \frac1C |\tau - t_0|$, và $|\gamma'| \le C$. Do đó
$$ \int_\Gamma \frac{\delta}{\delta^2 + r^2} \, ds(y) \le C \int_{-\infty}^\infty \frac{\delta}{\delta^2 + \tau^2/C^2} \, d\tau = \pi C^2 . $$
Với $M = \pi C^2 + C |\Gamma|$, ta được
$$ \int_\Gamma \Big| \frac{\partial \Phi(x - y)}{\partial n(y)} \Big| \, ds(y) \le M \qquad \text{với mọi } x \in \mathbb{R}^2 . $$ {#eq:layr-kernel-integral}
Với $x \in \Gamma$, bất đẳng thức này đúng vì khi đó môđun của nhân không vượt quá $C$.

*Bước 2: so sánh.* Với $x \notin \Gamma$, cùng với $x_0$ và $\delta$ như ở bước 1, đặt
$$ w(x) = \int_\Gamma \frac{\partial \Phi(x - y)}{\partial n(y)} \, \big( \varphi(y) - \varphi(x_0) \big) \, ds(y) , \qquad w_0(x_0) = \int_\Gamma k(x_0, y) \, \big( \varphi(y) - \varphi(x_0) \big) \, ds(y) . $$
Ta chỉ ra rằng $w(x) - w_0(x_0)$ tiến tới 0 khi $\delta \to 0$, đều theo $x$. Cho $\varepsilon > 0$. Vì $\varphi$ liên tục đều, có $\eta > 0$ sao cho $|\varphi(y) - \varphi(x_0)| \le \varepsilon$ khi $|y - x_0| < \eta$. Theo @eq:layr-kernel-integral, phần này của $\Gamma$ đóng góp nhiều nhất $M \varepsilon$ vào mỗi tích phân trong hai tích phân. Bây giờ cho $|y - x_0| \ge \eta$. Khi đó $|x - y| \ge \frac\eta2$ theo @eq:layr-near. Hàm $\frac{(x - y) \cdot n(y)}{2\pi |x - y|^2}$ liên tục đều trên tập mọi $(x, y)$ với $y \in \Gamma$, $|x - y| \ge \frac\eta2$ và $x$ thuộc một hình tròn lớn cố định. Vậy các giá trị của hàm này tại $(x, y)$ và $(x_0, y)$ sai khác nhau không quá $\varepsilon$ nếu $\delta$ nhỏ. Phần này đóng góp nhiều nhất $2 \max |\varphi| \, |\Gamma| \, \varepsilon$ vào hiệu. Kết hợp lại, ta được $|w(x) - w_0(x_0)| \le (2M + 2 \max|\varphi| \, |\Gamma|) \, \varepsilon$ với mọi $x$ có $\delta$ nhỏ.

*Bước 3: hằng số.* Theo @eq:layr-operator-one, $w_0(x_0) = (K\varphi)(x_0) + \frac12 \varphi(x_0)$. Với $x \in \Omega$, tích phân của nhân bằng $-1$, nên $D\varphi(x) = w(x) - \varphi(x_0)$. Với $x \in \Omega'$, tích phân này bằng 0, nên $D\varphi(x) = w(x)$. Do đó, khi $\delta \to 0$, ta có giới hạn đều
$$ D\varphi(x) - \big( K\varphi - \tfrac12 \varphi \big)(x_0) \to 0 \quad (x \in \Omega) , \qquad D\varphi(x) - \big( K\varphi + \tfrac12 \varphi \big)(x_0) \to 0 \quad (x \in \Omega') . $$
Cho $x$ tiến tới một điểm $z \in \Gamma$ theo một cách bất kỳ. Khi đó $\delta \to 0$ và $x_0 \to z$. Các hàm $K\varphi \pm \frac12 \varphi$ liên tục trên $\Gamma$. Vậy $D\varphi(x)$ tiến tới giá trị tại $z$ của hàm tương ứng, và các hàm được mở rộng là liên tục.
:::

Vậy giới hạn từ phía ngoài trừ giới hạn từ phía trong bằng $\varphi$, và trung bình của hai giới hạn là $K\varphi$ (@fig:layr-double). Các giới hạn này tồn tại dù $x$ tiến tới đường cong theo cách nào. Ta không nói gì về đạo hàm theo pháp tuyến của $D\varphi$. Đạo hàm ấy chỉ tồn tại với các mật độ tốt hơn, và ta không cần đến nó.

::: figure fig:layr-double {fig=n24-layr-double width=0.8}
Thế vị lớp kép trên elip của @sec:layr-opening với mật độ $\varphi(x) = 1 + \frac14 x_1$, trên đường thẳng $x_2 = 0$. Hàm này có bước nhảy $\varphi = \frac12$ tại $x_1 = -2$ và bước nhảy $\varphi = \frac32$ tại $x_1 = 2$. Hai chấm nằm giữa các giới hạn là các giá trị của $K\varphi$.
:::

::: example ex:layr-disc-kernel (Hình tròn)
Cho $\Gamma$ là đường tròn bán kính $r$ quanh 0, nên $n(y) = \frac yr$. Với $x, y \in \Gamma$, ta có $(x - y) \cdot y = x \cdot y - r^2$ và $|x - y|^2 = 2(r^2 - x \cdot y)$. Vậy nhân là hằng số
$$ k(x, y) = - \frac{1}{4\pi r} , $$ {#eq:layr-disc-kernel}
và điều này phù hợp với $\kappa = \frac1r$ trên đường chéo. Toán tử lấy trung bình của mật độ: $K\varphi = - \frac12 \bar\varphi$ với $\bar\varphi = \frac{1}{2\pi r} \int_\Gamma \varphi \, ds$. Theo định lý, các giá trị của $D\varphi$ tại đường tròn là $-\frac12 (\varphi + \bar\varphi)$ từ phía trong và $\frac12 (\varphi - \bar\varphi)$ từ phía ngoài. Với $\varphi = 1$, đó là các số $-1$ và 0 của bổ đề Gauss.
:::

::: check chk:layr-double
1. Tại một điểm của $\Gamma$, thế vị $D\varphi$ có giới hạn 1 từ phía trong và giới hạn 3 từ phía ngoài. Các số $\varphi$ và $K\varphi$ tại điểm đó là bao nhiêu?
2. Một phần của $\Gamma$ là một đoạn thẳng. Số $k(x, y)$ bằng bao nhiêu nếu cả $x$ và $y$ đều nằm trên đoạn này?
3. Ở bước 2 của chứng minh, vì sao ta trừ $\varphi(x_0)$ mà không trừ $\varphi(y_0)$ với một điểm $y_0$ cố định?
:::
