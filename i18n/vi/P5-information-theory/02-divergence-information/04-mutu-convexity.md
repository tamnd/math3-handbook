---
title: "Tính lồi"
source: content/P5-information-theory/02-divergence-information/04-mutu-convexity.md
source_hash: "167caecf"
translator: agent
reviewed_by: ""
---

Hai bình chứa các đồng xu thuộc các loại khác nhau. Ta lấy một đồng xu từ bình thứ nhất với xác suất $\lambda$, còn trong trường hợp ngược lại thì lấy từ bình thứ hai, và ta không nhìn xem đó là bình nào. Bây giờ việc phân biệt đồng xu thật với một niềm tin về đồng xu ấy dễ hơn hay khó hơn? Việc trộn che giấu một điều gì đó, nên việc phân biệt phải khó hơn.

Với các phân phối $p_1, p_2$ và $\lambda \in [0, 1]$, hỗn hợp $\lambda p_1 + (1 - \lambda) p_2$ lại là một phân phối. Chẳng hạn, cho $(p_1, q_1)$ là các đồng xu $0.5$ và $0.9$, và cho $(p_2, q_2)$ là các đồng xu $0.9$ và $0.5$. Cả hai độ phân kỳ đều dương, bằng $0.737$ và $0.531$. Với $\lambda = \frac12$, cả hai hỗn hợp đều là đồng xu $0.7$, và độ phân kỳ bằng $0$.

::: theorem thm:mutu-jointly-convex (Độ phân kỳ lồi theo cặp phân phối) {lean="none: chưa có trong Mathlib ở dạng này"}
Cho $p_1, p_2, q_1, q_2$ là các phân phối trên $\mathcal{X}$ và $\lambda \in [0, 1]$. Khi đó
$$ D(\lambda p_1 + (1 - \lambda) p_2 \,\Vert\, \lambda q_1 + (1 - \lambda) q_2) \le \lambda D(p_1 \,\Vert\, q_1) + (1 - \lambda) D(p_2 \,\Vert\, q_2) , $$ {#eq:mutu-jointly-convex}
trong đó $0 \cdot \infty$ bằng $0$. Nếu vế phải hữu hạn, thì vế trái cũng hữu hạn.
:::

::: proof
Với $\lambda = 0$ và $\lambda = 1$, hai vế bằng nhau. Cho $0 < \lambda < 1$ và cố định $x$. Theo @lem:mutu-log-sum cho các số $\lambda p_1(x)$, $(1 - \lambda) p_2(x)$ và $\lambda q_1(x)$, $(1 - \lambda) q_2(x)$, số hạng của vế trái ứng với $x$ không vượt quá
$$ \lambda p_1(x) \log \frac{\lambda p_1(x)}{\lambda q_1(x)} + (1 - \lambda) p_2(x) \log \frac{(1 - \lambda) p_2(x)}{(1 - \lambda) q_2(x)} . $$
Các thừa số $\lambda$ và $1 - \lambda$ trong các thương triệt tiêu. Lấy tổng theo mọi $x$.
:::

Với $q_1 = q_2 = q$, định lý nói rằng $D(p \,\Vert\, q)$ lồi theo $p$. Với phân phối đều $u$ trên $m$ chữ cái, độ phân kỳ này là $\log m - H(p)$. Vậy $H$ là hàm lõm. Đây là chứng minh thứ hai cho một kết quả của Chương 1.

## Thông tin là một hàm của phân phối và của kênh

Thông tin tương hỗ của đầu vào và đầu ra của một kênh phụ thuộc vào hai thứ. Bên gửi chọn phân phối $p$ của đầu vào, còn kênh $W$ do tự nhiên quyết định. Theo @prop:mutu-forms ta có thể viết
$$ I(p, W) = H(pW) - \sum_{x \in \mathcal{X}} p(x) H(W_x) $$ {#eq:mutu-ipw}
cho thông tin giữa đầu vào và đầu ra.

::: theorem thm:mutu-concave-convex (Lõm theo phân phối, lồi theo kênh) {lean="none: chưa có trong Mathlib"}
1. Với một kênh $W$ cố định, hàm $p \mapsto I(p, W)$ lõm trên tập các phân phối trên $\mathcal{X}$.
2. Với một phân phối $p$ cố định, hàm $W \mapsto I(p, W)$ lồi trên tập các kênh từ $\mathcal{X}$ đến $\mathcal{Y}$. Hỗn hợp của $W$ và $V$ là kênh với các phân phối $\lambda W_x + (1 - \lambda) V_x$.
:::

::: proof
1. Ánh xạ $p \mapsto pW$ bảo toàn các hỗn hợp: $(\lambda p + (1 - \lambda) r)W = \lambda pW + (1 - \lambda) rW$. Entropy là hàm lõm, như ta vừa thấy ở trên, nên $p \mapsto H(pW)$ là hàm lõm. Tổng trong @eq:mutu-ipw là tuyến tính theo $p$. Một hàm lõm trừ đi một hàm tuyến tính là hàm lõm.

2. Đặt $M = \lambda W + (1 - \lambda) V$. Phân phối đồng thời của đầu vào và đầu ra với kênh $M$ là $p(x) M_x(y)$, và đó là hỗn hợp của các phân phối đồng thời với $W$ và với $V$. Tích của các phân phối biên là $p(x) (pM)(y)$. Vì $pM = \lambda pW + (1 - \lambda) pV$, nên tích này cũng là hỗn hợp của hai tích. Vậy @thm:mutu-jointly-convex cho $I(p, M) \le \lambda I(p, W) + (1 - \lambda) I(p, V)$.
:::

::: example ex:mutu-mixtures (Hai hỗn hợp)
Ta lấy các kênh đối xứng nhị phân và dùng @eq:mutu-noisy-bit.

Một bit đầu vào cân đối và nhiễu $0.1$ cho $0.531$ bit, còn nhiễu $0.3$ cho $0.119$ bit. Trung bình là $0.325$. Hỗn hợp với $\lambda = \frac12$ là kênh với nhiễu $0.2$, và kênh này cho $0.278$ bit. Phần chênh lệch là giá trị của việc biết kênh nào đã được dùng.

Bây giờ cố định nhiễu $0.1$. Hai phân phối với xác suất $0.1$ và $0.9$ đều cho $0.211$ bit. Hỗn hợp của chúng là bit cân đối, và bit này cho $0.531$ bit.
:::

Hai phần của định lý có công dụng khác nhau. Một bên gửi tìm giá trị lớn nhất theo $p$, và một hàm lõm không có đỉnh giả. Chương 7 tìm giá trị lớn nhất này. Một người chỉ được giữ một bản sao thô của dữ liệu thì tìm giá trị nhỏ nhất theo $W$, và khi đó tính lồi giúp ích. Chương 11 trở lại với bài toán này.

## Thay đổi nhỏ chỉ làm thông tin thay đổi ít

::: proposition prop:mutu-continuous (Thông tin tương hỗ là hàm liên tục) {lean="none: chưa có trong Mathlib"}
Cho $p_k \to p$ là các phân phối trên $\mathcal{X}$ và $W^{(k)} \to W$ là các kênh từ $\mathcal{X}$ đến $\mathcal{Y}$, với sự hội tụ tại mỗi $x$ và $y$. Khi đó $I(p_k, W^{(k)}) \to I(p, W)$.
:::

::: proof
Hàm $\varphi(t) = t \log \frac1t$ với $\varphi(0) = 0$ liên tục trên $[0, 1]$. Chỉ điểm $0$ là cần chứng minh. Với $t > 0$ ta có $\ln \frac1{\sqrt t} \le \frac1{\sqrt t}$, nên $0 \le \varphi(t) \le \frac{2 \sqrt t}{\ln 2}$, và cận này tiến tới $0$.

Vậy entropy $H(r) = \sum_y \varphi(r(y))$ là một hàm liên tục của phân phối $r$ trên một tập hữu hạn. Các số $(p_k W^{(k)})(y)$ là các tổng hữu hạn của các tích, và chúng hội tụ về $(pW)(y)$. Do đó cả hai phần của @eq:mutu-ipw hội tụ.
:::

Kết quả này bao gồm cả các phân phối có những giá trị bằng không. Độ phân kỳ thì không tốt như vậy. Với $k \ge 2$, đặt $q_k = (\frac1k, 1 - \frac1k)$, và đặt $p = (\frac12, \frac12)$. Khi đó mọi số $D(p \,\Vert\, q_k)$ đều hữu hạn. Các số này tiến tới $\infty$, vì giới hạn của $q_k$ có một giá trị bằng không. Còn $p_k = (\frac1k, 1 - \frac1k)$ với $q = (0, 1)$ thì có $D(p_k \,\Vert\, q) = \infty$ với mỗi $k$, trong khi hai giới hạn bằng nhau. Thông tin tránh được hiện tượng này, vì không bao giờ phải so sánh một phân phối đồng thời với một tích bằng $0$ tại nơi phân phối đồng thời dương.

::: check chk:mutu-convexity
1. Cho $p_1, p_2$ là các phân phối, $\lambda \in (0, 1)$, và $p = \lambda p_1 + (1 - \lambda) p_2$. Dùng @eq:mutu-mean-divergence, chỉ ra rằng $\lambda D(p_1 \,\Vert\, p) + (1 - \lambda) D(p_2 \,\Vert\, p) \le h(\lambda)$.
2. Các kênh $W$ và $V$ gửi một bit $x$ lần lượt thành $x$ và thành $1 - x$. Tìm $I(p, W)$, $I(p, V)$ và $I(p, \frac12 W + \frac12 V)$ với một đầu vào cân đối.
:::
