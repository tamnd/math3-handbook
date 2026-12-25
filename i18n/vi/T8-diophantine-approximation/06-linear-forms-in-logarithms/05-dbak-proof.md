---
title: "Phần cuối của chứng minh"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/05-dbak-proof.md
source_hash: "43a68f91"
translator: agent
reviewed_by: ""
---

Sau $J_1$ bước, các hàm $\varphi_m$ có nhiều không điểm hơn số hệ số. Từ đó có suy ra được rằng mọi hệ số bằng không không? Với các tổng hàm mũ, một định thức cho câu trả lời.

::: lemma lem:dbak-exponential (Đa thức mũ có nhiều không điểm) {lean="none: not in the pinned Mathlib in this form"}
Cho $a_1, \dots, a_s$ là các số phức khác nhau và khác không, cho $D_1, \dots, D_s \geq 1$ là các số nguyên, và cho $P_i$ là một đa thức phức có bậc không quá $D_i - 1$. Giả sử
$$ u(l) = \sum_{i=1}^sP_i(l)a_i^l = 0 \qquad\text{với } l = 1, 2, \dots, D_1 + \dots + D_s . $$ {#eq:dbak-exponential}
Khi đó mọi $P_i$ bằng không.
:::

Hãy đọc @eq:dbak-exponential như một hệ phương trình tuyến tính cho các hệ số của các $P_i$. Hệ có số phương trình bằng số ẩn, và bổ đề nói rằng định thức của nó khác không. Với $D_1 = \dots = D_s = 1$, định thức này có các hàng $(a_1^l, \dots, a_s^l)$, và nó bằng
$$ \det(a_i^l) = a_1\cdots a_s\prod_{i<j}(a_j - a_i) . $$ {#eq:dbak-vandermonde}

::: proof
Giả sử không phải mọi $P_i$ đều bằng không. Bỏ đi các đa thức bằng không, và đặt $D_i = \deg P_i + 1$ cho các đa thức còn lại. Tổng $E = D_1 + \dots + D_s$ nhỏ đi hoặc không đổi, nên @eq:dbak-exponential vẫn đúng với $1 \leq l \leq E$. Ta tìm ra mâu thuẫn bằng quy nạp theo $E$. Nếu $E = 1$, thì $u(1) = P_1a_1$ với một hằng số $P_1 \neq 0$, và số này khác $0$.

Cho $E \geq 2$ và $v(l) = u(l + 1) - a_1u(l)$. Khi đó $v(l) = 0$ với $1 \leq l \leq E - 1$, và $v(l) = \sum_iQ_i(l)a_i^l$ với $Q_i(x) = a_iP_i(x + 1) - a_1P_i(x)$. Với $i \geq 2$, hệ số cao nhất của $Q_i$ là $a_i - a_1 \neq 0$ nhân với hệ số cao nhất của $P_i$, nên $Q_i \neq 0$ có cùng bậc với $P_i$. Đa thức $Q_1 = a_1(P_1(x + 1) - P_1(x))$ bằng không nếu $P_1$ là hằng số, còn nếu không thì nó có bậc $\deg P_1 - 1$. Vì $E \geq 2$, không phải mọi $Q_i$ đều bằng không. Tổng của các số $\deg Q_i + 1$ trên các $Q_i$ khác không là $E - 1$. Điều này mâu thuẫn với giả thiết quy nạp cho $E - 1$.
:::

## Định lý không có số 1

::: proof (của @thm:dbak-homogeneous)
*Phần 1: chỉ có các lôgarit.* Giả sử @eq:dbak-relation đúng. Cho $J_1 = 16n^2 + 8n$, và cho $N$ lớn. Theo @prop:dbak-extrapolation, ta có $\varphi_m(l) = 0$ với $1 \leq l \leq S_{J_1} = N^{2n+2}$ và $\lvert m\rvert \leq T_{J_1} = N^2/2^{J_1}$. Với $N$ lớn, ta còn có
$$ L + 1 \leq N^2, \qquad (L + 1)^{n+1} \leq S_{J_1}, \qquad L \leq T_{J_1} . $$ {#eq:dbak-end-sizes}
Bất đẳng thức cuối cần $N^{1/(4n)} \geq 2^{J_1}$.

*Các lớp.* Đặt hai vectơ $\lambda, \lambda'$ vào cùng một lớp nếu $\alpha_1^{\lambda_1}\cdots\alpha_n^{\lambda_n} = \alpha_1^{\lambda'_1}\cdots\alpha_n^{\lambda'_n}$. Với một lớp $C$, cho $a_C$ là số này. Với $\lambda \in C$, ta có $e^{\ell(\lambda)l} = a_C^l$, nên
$$ \varphi_m(l) = \sum_C\Bigl(\sum_{\lambda \in C}p(\lambda)\gamma(\lambda)^m\Bigr)a_C^l . $$
Các số $a_C$ khác nhau và khác $0$, và có nhiều nhất $(L + 1)^n$ lớp. @lem:dbak-exponential với các đa thức hằng cho
$$ \sum_{\lambda \in C}p(\lambda)\gamma(\lambda)^m = 0 \qquad\text{với mỗi lớp } C \text{ và mọi } \lvert m\rvert \leq T_{J_1} . $$ {#eq:dbak-class}

*Một lớp.* Làm sao $\lambda \neq \lambda'$ có thể ở trong cùng một lớp? Khi đó $\ell(\lambda - \lambda')$ là một bội của $2\pi i$. Ánh xạ $\ell \colon \mathbb{Z}^n \to \mathbb{C}$ là đơn ánh, vì các lôgarit độc lập. Vậy các vectơ $\mu \in \mathbb{Z}^n$ với $\ell(\mu) \in 2\pi i\mathbb{Z}$ tạo thành một nhóm đẳng cấu với một nhóm con của $\mathbb{Z}$. Nếu nhóm này là $0$, thì $C$ có một phần tử, và @eq:dbak-class với $m = 0$ cho $p(\lambda) = 0$.

Nếu không, cho $\tau \neq 0$ sinh ra nhóm này. Khi đó $C$ gồm các vectơ $\lambda^0 + t\tau$ với các số nguyên $t$. Có một tọa độ của $\tau$ khác $0$, và các tọa độ của những vectơ này nằm giữa $0$ và $L$, nên có nhiều nhất $L + 1$ giá trị của $t$. Theo @lem:dbak-exponents, có một chỉ số $r$ với $\gamma_r(\tau) \neq 0$. Các số
$$ x_t = \gamma_r(\lambda^0 + t\tau) = \gamma_r(\lambda^0) + t\,\gamma_r(\tau) $$
khác nhau. Lấy $m = ke_r$ với $k = 0, 1, \dots, L$ trong @eq:dbak-class. Các cấp này được phép dùng, vì $L \leq T_{J_1}$. Ta được $\sum_tp(\lambda^0 + t\tau)x_t^k = 0$ với $0 \leq k \leq L$. Điều này nói rằng $\sum_tp(\lambda^0 + t\tau)G(x_t) = 0$ với mỗi đa thức $G$ có bậc không quá $L$. Với một $t_0$, chọn $G$ có giá trị $1$ tại $x_{t_0}$ và $0$ tại các $x_t$ khác, gồm nhiều nhất $L$ số. Vậy $p(\lambda^0 + t_0\tau) = 0$.

Như vậy mọi $p(\lambda)$ bằng $0$. Điều này mâu thuẫn với @prop:dbak-auxiliary. Vậy $\log\alpha_1, \dots, \log\alpha_n$ độc lập tuyến tính trên $\overline{\mathbb{Q}}$.

*Phần 2: cùng với số 1.* Giả sử $1, \log\alpha_1, \dots, \log\alpha_n$ phụ thuộc tuyến tính trên $\overline{\mathbb{Q}}$. Theo phần 1, trong một hệ thức như vậy, hệ số của $1$ khác $0$. Các hệ số còn lại không cùng bằng $0$. Ta đánh số lại các $\alpha_i$ rồi chia:
$$ \beta_0 + \beta_1\log\alpha_1 + \dots + \beta_{n-1}\log\alpha_{n-1} = \log\alpha_n, \qquad \beta_0 \neq 0 . $$ {#eq:dbak-relation-one}
Lần này cho phép $n = 1$. Trường $K$ và số nguyên $D$ cũng tính đến cả $\beta_0$. Ta đi lại chứng minh và nói những gì thay đổi. Tham số $L$ như cũ, nhưng có thêm một chỉ số và một biến: $\lambda = (\lambda_0, \lambda_1, \dots, \lambda_n)$ với $0 \leq \lambda_i \leq L$ và $m = (m_0, m_1, \dots, m_{n-1})$. Các số $\ell(\lambda)$ và $\gamma_r(\lambda)$ như trong @eq:dbak-gamma, không có $\lambda_0$, và
$$ \Phi(z_0, \dots, z_{n-1}) = \sum_\lambda p(\lambda)z_0^{\lambda_0}\exp\Bigl(\lambda_n\beta_0z_0 + \sum_{r=1}^{n-1}\gamma_r(\lambda)z_r\log\alpha_r\Bigr) . $$ {#eq:dbak-phi-one}
Theo @eq:dbak-relation-one, $\ell(\lambda) = \lambda_n\beta_0 + \sum_r\gamma_r(\lambda)\log\alpha_r$. Vậy trên đường chéo, số hạng là $p(\lambda)z^{\lambda_0}e^{\ell(\lambda)z}$.

*Các hàm.* Đạo hàm cấp $k$ của $z^{\lambda_0}e^{\lambda_n\beta_0z}$ là $q_k(\lambda, z)e^{\lambda_n\beta_0z}$ với đa thức
$$ q_k(\lambda, z) = \sum_{j=0}^{\min(k, \lambda_0)}\binom kj\frac{\lambda_0!}{(\lambda_0 - j)!}z^{\lambda_0 - j}(\lambda_n\beta_0)^{k-j} . $$
Đạo hàm cấp $m$ của $\Phi$ trên đường chéo là $(\log\alpha_1)^{m_1}\cdots(\log\alpha_{n-1})^{m_{n-1}}\varphi_m(z)$ với
$$ \varphi_m(z) = \sum_\lambda p(\lambda)q_{m_0}(\lambda, z)\gamma_1(\lambda)^{m_1}\cdots\gamma_{n-1}(\lambda)^{m_{n-1}}e^{\ell(\lambda)z} , $$ {#eq:dbak-phi-m-one}
và quy tắc dây chuyền cho $\varphi_m' = \varphi_{m+e_0} + \sum_{r=1}^{n-1}\log\alpha_r \cdot \varphi_{m+e_r}$.

*Các ước lượng.* Ta có $\lvert q_k(\lambda, z)\rvert \leq (cL)^k\max(1, \lvert z\rvert)^L$, và $\max(1, \lvert z\rvert)^L \leq e^{L\lvert z\rvert}$. Với một số nguyên $l \geq 0$, số $D^kq_k(\lambda, l)$ là một số nguyên đại số của $K$, và các liên hợp của nó có cùng cận. Vậy @lem:dbak-values vẫn đúng, không cần thay đổi. Trong @prop:dbak-auxiliary, bây giờ có nhiều nhất $(N^2 + 1)^nN \leq 2^nN^{2n+1}$ phương trình. Số ẩn là $(L + 1)^{n+1} > N^{2n + 2 - (n+1)/(4n)} \geq N^{2n + 3/2}$, vì $n + 1 \leq 2n$. Số này đủ lớn cho bổ đề Siegel, với một số mũ không quá $1$. Các hệ số có thêm một thừa số không quá $N^L$, và $N^L \leq e^{LN}$. Vậy mệnh đề cho các số nguyên $p(\lambda)$ không cùng bằng không, như trước. @prop:dbak-extrapolation chỉ dùng hai kết quả này và công thức của $\varphi_m'$, nên nó đúng với cùng $S_J$ và $T_J$.

*Phần kết.* Lấy $m_0 = 0$ trong @eq:dbak-phi-m-one, nên $q_0(\lambda, z) = z^{\lambda_0}$. Các lớp được lập với $\lambda_1, \dots, \lambda_n$ như trước. Khi đó $\varphi_m(l)$ là một tổng trên các lớp, trong đó mỗi số hạng là một đa thức của $l$ có bậc không quá $L$ nhân với $a_C^l$. Đây là một đa thức mũ với $\sum D_i \leq (L + 1)^{n+1} \leq S_{J_1}$. Theo @lem:dbak-exponential, hệ số của mỗi lũy thừa $l^{\lambda_0}$ bằng $0$. Vậy @eq:dbak-class đúng với mỗi lớp và mỗi $\lambda_0$ cố định, với $\gamma^m$ ứng với $m_0 = 0$ và $\lvert m\rvert \leq T_{J_1}$. Phần còn lại như trong phần 1, trừ một điểm. Cho $\tau \in \mathbb{Z}^n$ sinh ra nhóm các vectơ với $\ell \in 2\pi i\mathbb{Z}$. Nếu $\tau = 0$, thì mỗi lớp có một phần tử, và mọi $p(\lambda)$ bằng $0$. Vậy cho $\tau \neq 0$. Ta cần $\gamma_r(\tau) \neq 0$ với một $r \geq 1$ nào đó. Giả sử mọi $\gamma_r(\tau)$ bằng $0$, hoặc $n = 1$. Khi đó $\ell(\tau) = \tau_n\beta_0 + \sum_r\gamma_r(\tau)\log\alpha_r = \tau_n\beta_0$. Nhưng $\ell(\tau) = 2\pi ik$ với một số nguyên $k$, và $k \neq 0$, vì $\ell$ là đơn ánh. Vậy $\pi = \tau_n\beta_0/(2ik)$ là số đại số. Điều này mâu thuẫn với định lý Lindemann (@thm:dliu-pi). Vậy có một $r$ như thế, mọi $p(\lambda)$ bằng $0$, và đây là mâu thuẫn cần tìm.
:::

::: corollary cor:dbak-products (Các dạng với hệ số đại số) {lean="none: rests on Baker's theorem"}
Cho $\alpha_1, \dots, \alpha_n$ là các số đại số khác không với các lôgarit cố định, và cho $\beta_1, \dots, \beta_n$ là các số đại số. Khi đó $\beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n$ bằng $0$ hoặc siêu việt.
:::

::: proof
Cho số đó là $\Lambda \neq 0$. Trong các $\log\alpha_i$, chọn một cơ sở của $\mathbb{Q}$-không gian vectơ mà chúng sinh ra, và viết $\Lambda$ thành một tổ hợp của cơ sở này với các hệ số đại số. Các hệ số này không cùng bằng $0$. Theo @thm:dbak-homogeneous, $\Lambda$ không bằng một số đại số $\beta \cdot 1$.
:::

Vậy $\pi + \sqrt2\log2$ siêu việt: lấy $\log1 = 2\pi i$ và $\log2$.

## Từ khác không đến một cận dưới

::: remark rem:dbak-first-bound (Cận đầu tiên của Baker)
Bây giờ cho $\Lambda = \beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n$ với các $\alpha_i$ cố định và các $\beta_i$ thay đổi, và giả sử $\Lambda$ khác $0$ nhưng rất nhỏ. Trong chứng minh, ta thay một $\log\alpha_n$ bằng tổng của các số hạng khác. Khi đó giá trị tại $l$ không phải là một số đại số, nhưng nó gần một số đại số. Trong mỗi bước, “bằng không” trở thành “rất nhỏ”, và nguyên lý môđun cực đại có thêm một số hạng sai số. Bây giờ $N$ là một lũy thừa của $\log B$, trong đó $B \geq 2$ là cận của các $\beta_i$. Để có mâu thuẫn cuối cùng, $\lvert\Lambda\rvert$ phải nhỏ hơn $e^{-N^k}$ với một số mũ $k$ chỉ phụ thuộc vào $n$. Vậy chứng minh cho một cận dưới tường minh.

Phát biểu của Baker năm 1966 như sau [@baker1966]. Cho $\log\alpha_1, \dots, \log\alpha_n$ và $2\pi i$ độc lập tuyến tính trên $\mathbb{Q}$, và cho $\kappa > n + 1$. Cho các $\beta_i$ là số đại số không cùng bằng $0$, với các bậc không quá $d$. Giả sử các hệ số của những đa thức tối tiểu nguyên bản của chúng có giá trị tuyệt đối không quá $B$. Khi đó
$$ \lvert\beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n\rvert > C\,e^{-(\log B)^\kappa} , $$ {#eq:dbak-first-bound}
trong đó $C > 0$ có thể tính được từ $n$, $\kappa$, $d$ và các $\log\alpha_i$. Trong bài báo thứ hai, điều kiện về $2\pi i$ không cần đến nữa, nhưng $\kappa > 2n + 1$ [@baker1967]. Chuyên khảo của Masser cũng ghi các điều kiện chính xác [@masser2021, Section 4]. @exr:dbak-two-logs làm trường hợp hai lôgarit với một $\kappa$ lớn hơn.
:::

Cận này yếu hơn mọi $B^{-C}$, vì $\kappa > 1$. Nhưng một nghiệm của một phương trình có số mũ chưa biết $B$ thường cho $\lvert\Lambda\rvert < e^{-\delta B}$ với một $\delta > 0$. Khi đó $\delta B < (\log B)^\kappa + \log\frac1C$, và $B$ bị chặn.

::: check chk:dbak-proof
1. Cho $n = 1$ và $\alpha = -1$ với $\log\alpha = i\pi$. Tìm nhóm các vectơ với $\ell \in 2\pi i\mathbb{Z}$ và phần tử sinh $\tau$ của nó.
2. Viết định thức @eq:dbak-vandermonde với $a_1 = 2$ và $a_2 = 3$, và kiểm tra công thức.
3. Trong phần 1 của chứng minh, ta dùng các không điểm tại nhiều điểm ở đâu, và dùng nhiều đạo hàm ở đâu?
:::
