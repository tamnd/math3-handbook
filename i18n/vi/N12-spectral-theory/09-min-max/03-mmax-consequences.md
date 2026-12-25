---
title: "Các hệ quả"
source: content/N12-spectral-theory/09-min-max/03-mmax-consequences.md
source_hash: "42387df8"
translator: agent
reviewed_by: ""
---

Cho $A$ và $A'$ là các toán tử tự liên hợp bị chặn dưới trong $\mathcal{H}$, với các dạng $q$ và $q'$. Ta viết $A \le A'$ theo nghĩa của dạng nếu $Q(A') \subset Q(A)$ và $q(u) \le q'(u)$ với mọi $u \in Q(A')$. Miền xác định rộng hơn của dạng có nghĩa là có ít ràng buộc hơn, và nguyên lý min-max biến điều này thành các bất đẳng thức giữa các trị riêng.

::: corollary cor:mmax-monotone (Tính đơn điệu)
1. Nếu $A \le A'$ theo nghĩa của dạng thì $\mu_k(A) \le \mu_k(A')$ với mọi $k$. Chỉ cần $q \le q'$ trên một lõi của dạng $q'$ nằm trong $Q(A)$.
2. Nếu $U \subset V$ là các tập mở trong $\mathbb{R}^n$ thì $\mu_k(-\Delta_V) \le \mu_k(-\Delta_U)$ với mọi $k$.
:::

Chứng minh là @exr:mmax-monotone; với phần 2, phép mở rộng bằng $0$ đưa $Q_U$ vào $Q_V$ với $q_V = q_U$ (@prop:qfrm-domain-inclusion). Vậy một miền lớn hơn dao động với tần số thấp hơn, ở mọi dạng dao động. Với hình chữ nhật $(0, a) \times (0, 1)$, @ex:qfrm-box cho các trị riêng $\pi^2 (j^2 / a^2 + k^2)$, và chúng giảm khi $a$ tăng (@fig:mmax-monotone).

::: figure fig:mmax-monotone {fig=n12-mmax-monotone width=0.95}
(a) Các hình chữ nhật $(0, a) \times (0, 1)$ với $a = 1, 1.5, 2, 3$, hình trước nằm bên trong hình sau. (b) Ba trị riêng Dirichlet đầu tiên $\mu_1, \mu_2, \mu_3$ của hình chữ nhật theo $a \in [1, 3]$, chia cho $\pi^2$. Chúng giảm. Tại $a = 1$, $\mu_2 = \mu_3$; tại $a = \sqrt{8/3}$ đường cong của $\mu_3$ có một điểm gãy, ở đó dạng dao động $(j, k) = (1, 2)$ nhường chỗ cho $(3, 1)$.
:::

Đếm các trị riêng ở dưới một mức thường dễ hơn tìm chúng.

::: definition def:mmax-counting-function (Hàm đếm)
**Hàm đếm trị riêng** của $A$ là $N(\lambda, A) = \dim \operatorname{ran} E((-\infty, \lambda))$ với $\lambda \in \mathbb{R}$, một số trong $\{0, 1, 2, \ldots\} \cup \{\infty\}$.
:::

Với $\lambda \le \Sigma$, $N(\lambda, A)$ là số các trị riêng nhỏ hơn $\lambda$, kể cả bội, và với $\lambda > \Sigma$ nó là $\infty$ (phần 2 của @prop:essp-characterization). Theo @thm:mmax-min-max,
$$ N(\lambda, A) = \# \{ k \ge 1 : \mu_k(A) < \lambda \} , $$ {#eq:mmax-counting-mu}
và $N(\cdot, A)$ là một hàm bậc thang tăng, liên tục bên trái.

::: lemma lem:mmax-glazman (Bổ đề Glazman)
$N(\lambda, A)$ là cận trên đúng của các số chiều của những không gian con $L \subset Q(A)$ mà $q(u) < \lambda \lVert u \rVert^2$ với mọi $u \in L$, $u \ne 0$.
:::

::: proof
Gọi cận trên đúng này là $d$. Nếu $L$ là một không gian con như thế và $\dim L > N(\lambda, A)$ thì, như trong chứng minh của @thm:mmax-min-max, ánh xạ $u \mapsto E((-\infty, \lambda)) u$ trên $L$ có hạt nhân khác không, và một $u \ne 0$ trong hạt nhân ấy có $q(u) \ge \lambda \lVert u \rVert^2$ theo @eq:mmax-form-measure. Vậy $d \le N(\lambda, A)$. Ngược lại, cho $L$ là một không gian con hữu hạn chiều của $\operatorname{ran} E((-\infty, \lambda))$. Với $u \in L$, độ đo $\mu_u$ tập trung trên $[m, \lambda)$, nên $u \in D(A)$, và với $u \ne 0$
$$ \lambda \lVert u \rVert^2 - q(u) = \int_{[m, \lambda)} (\lambda - t) \, d\mu_u(t) > 0 , $$
vì hàm dưới dấu tích phân dương và $\mu_u \ne 0$. Vậy $d \ge \dim L$, và $d \ge N(\lambda, A)$, kể cả khi $N(\lambda, A) = \infty$.
:::

Đây là **bổ đề Glazman**: $A$ có ít nhất $n$ trị riêng ở dưới $\lambda \le \Sigma$ ngay khi dạng nhỏ hơn $\lambda$ trên không gian sinh bởi $n$ hàm độc lập tuyến tính trong $Q(A)$. Nếu $A \le A'$ theo nghĩa của dạng thì $N(\lambda, A') \le N(\lambda, A)$, và với $U \subset V$, $N(\lambda, -\Delta_U) \le N(\lambda, -\Delta_V)$.

::: example ex:mmax-square-second (Trị riêng thứ hai của hình vuông)
Cho $R = (0, 1)^2$, $f(t) = t(1 - t)$ và $g(t) = t(1 - t)(2t - 1)$. Với $s = t - \frac12$, $f$ chẵn và $g$ lẻ theo $s$, và
$$ \int_0^1 f^2 = \frac{1}{30} , \quad \int_0^1 f'^2 = \frac13 , \quad \int_0^1 g^2 = \frac{1}{210} , \quad \int_0^1 g'^2 = \frac15 . $$
Như trong @ex:qfrm-box, $\varphi_1(x, y) = f(x) f(y)$ và $\varphi_2(x, y) = g(x) f(y)$ thuộc $Q_R$. Vì $fg$ và $f'g'$ lẻ theo $s$ nên các hàm $\varphi_1$, $\varphi_2$ trực giao cả trong $L^2(R)$ lẫn đối với $q_R$. Vậy trên $u = \alpha \varphi_1 + \beta \varphi_2$
$$ \frac{q_R(u)}{\lVert u \rVert^2} = \frac{|\alpha|^2 q_R(\varphi_1) + |\beta|^2 q_R(\varphi_2)}{|\alpha|^2 \lVert \varphi_1 \rVert^2 + |\beta|^2 \lVert \varphi_2 \rVert^2} \le \max \Big( \frac{2 \cdot \frac13}{\frac1{30}} , \ \frac{\frac15}{\frac1{210}} + \frac{\frac13}{\frac1{30}} \Big) = \max(20, 52) . $$
Vậy $\mu_1(-\Delta_R) \le 20$ và $\mu_2(-\Delta_R) \le 52$, trong khi các giá trị đúng là $2\pi^2 \approx 19.74$ và $5\pi^2 \approx 49.35$. Cận thứ hai không cần biết gì về hàm riêng thứ nhất.
:::

::: check chk:mmax-consequences
1. Tìm $N(\lambda, A)$ với $A$ là toán tử Laplace Dirichlet của $(0, 1)$, có các trị riêng $\pi^2 k^2$, và tính $N(100, A)$.
2. Cho $A \le A'$ theo nghĩa của dạng. Chứng minh $N(\lambda, A') \le N(\lambda, A)$ từ bổ đề Glazman, không dùng nguyên lý min-max.
:::
