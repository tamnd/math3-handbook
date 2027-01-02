---
title: Các góc chính và định lý của Davis và Kahan
source: content/A17-matrix-analysis/06-spectral-perturbation/07-pert-davis-kahan.md
source_hash: "e4a3b407"
translator: agent
reviewed_by: ""
---

Một vectơ riêng chỉ được xác định sai khác một thừa số vô hướng, và với một trị riêng bội chỉ có không gian riêng của nó là được xác định. Vì vậy để so sánh các vectơ riêng của $A$ và của $A + H$, ta so sánh các không gian con, và ta đo khoảng cách của hai không gian con bằng các góc. Trong mục này $P$ và $Q$ là các [[orthogonal-projection|phép chiếu trực giao]] trên $\mathbb{C}^n$, tức là $P^* = P = P^2$, và ta viết
$$ P' = I - P , \qquad Q' = I - Q . $$
Khi đó $P'$ là phép chiếu trực giao lên phần bù trực giao của ảnh của $P$, và $PP' = P'P = 0$. Nếu ma trận $P_1$ cỡ $n \times k$ có các cột trực chuẩn sinh ra ảnh của $P$, thì $P = P_1P_1^*$.

## Các góc chính

Hai đường thẳng trong $\mathbb{C}^n$, sinh bởi các vectơ đơn vị $p$ và $q$, có góc $\theta \in [0, \pi/2]$ với $\cos\theta = |q^*p|$. Với hai không gian con có cùng số chiều $k$ thì có $k$ góc.

::: definition def:pert-angles (Các góc chính) {lean="none: Mathlib có các không gian tích trong, nhưng không có các góc chính giữa các không gian con"}
Cho $\mathcal{P}$ và $\mathcal{Q}$ là các không gian con của $\mathbb{C}^n$ có cùng số chiều $k \ge 1$. Cho các cột của các ma trận $P_1$ và $Q_1$ cỡ $n \times k$ là các cơ sở trực chuẩn của $\mathcal{P}$ và của $\mathcal{Q}$. Các giá trị kỳ dị của ma trận $Q_1^*P_1$ cỡ $k \times k$ nằm trong $[0, 1]$, và ta viết chúng là $\cos\theta_1 \ge \dots \ge \cos\theta_k$ với $0 \le \theta_1 \le \dots \le \theta_k \le \pi/2$. Ta gọi $\theta_1, \dots, \theta_k$ là *các góc chính* giữa $\mathcal{P}$ và $\mathcal{Q}$, và ta đặt $\Theta = \operatorname{diag}(\theta_1, \dots, \theta_k)$.
:::

Các giá trị kỳ dị nằm trong $[0, 1]$, vì $\lVert Q_1^*P_1 \rVert \le \lVert Q_1^* \rVert \, \lVert P_1 \rVert = 1$. Các góc không phụ thuộc vào cách chọn các cơ sở. Các cơ sở trực chuẩn khác có dạng $P_1W$ và $Q_1V$ với các ma trận unita $W$ và $V$ cỡ $k \times k$, và $(Q_1V)^*(P_1W) = V^*(Q_1^*P_1)W$ có cùng các giá trị kỳ dị. Các góc đối xứng theo $\mathcal{P}$ và $\mathcal{Q}$, vì $P_1^*Q_1 = (Q_1^*P_1)^*$ có cùng các giá trị kỳ dị. Với $k = 1$ ta được góc của hai đường thẳng. Góc $\theta_1$ bằng $0$ khi và chỉ khi hai không gian con có chung một vectơ khác không, và mọi góc đều bằng $0$ khi và chỉ khi $\mathcal{P} = \mathcal{Q}$.

::: example ex:pert-two-planes (Hai mặt phẳng trong không gian)
Trong $\mathbb{R}^3$ cho $\mathcal{P}$ là mặt phẳng $x_3 = 0$, với cơ sở $e_1, e_2$. Cho $\mathcal{Q}$ có cơ sở trực chuẩn $e_1$ và $w = (0, \cos\varphi, \sin\varphi)$ với một góc $0 \le \varphi \le \pi/2$. Khi đó
$$ Q_1^*P_1 = \begin{pmatrix} e_1^{\mathsf T}e_1 & e_1^{\mathsf T}e_2 \\ w^{\mathsf T}e_1 & w^{\mathsf T}e_2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & \cos\varphi \end{pmatrix} , $$
nên các góc chính là $\theta_1 = 0$ và $\theta_2 = \varphi$. Góc $0$ thuộc về đường thẳng chung đi qua $e_1$. Góc $\varphi$ là góc giữa $e_2$ và $w$, hai vectơ vuông góc với đường thẳng chung. @fig:pert-angles cho thấy hai mặt phẳng.
:::

::: figure fig:pert-angles {fig=a17-pert-angles width=0.8}
Các mặt phẳng $\mathcal{P}$ (mặt phẳng $x_3 = 0$) và $\mathcal{Q}$ của @ex:pert-two-planes với $\varphi = 40^\circ$. Chúng cắt nhau theo đường thẳng đi qua $e_1$, và đường thẳng này cho góc chính $\theta_1 = 0$. Các vectơ $e_2$ trong $\mathcal{P}$ và $w$ trong $\mathcal{Q}$ vuông góc với đường thẳng này, và góc giữa chúng là $\theta_2 = \varphi$.
:::

Kết quả sau liên hệ các góc với chuẩn của $P - Q$.

::: proposition prop:pert-angles (Các góc và các phép chiếu) {lean="none: Mathlib có các phép chiếu trực giao, nhưng không có các góc chính"}
Cho $P$ và $Q$ là các phép chiếu trực giao trên $\mathbb{C}^n$.

1. $\lVert P - Q \rVert = \max(\lVert Q'P \rVert, \lVert P'Q \rVert)$.
2. Cho $P$ và $Q$ cùng có hạng $k \ge 1$, và cho $\theta_1 \le \dots \le \theta_k$ là các góc chính giữa các ảnh của chúng. Khi đó các giá trị kỳ dị của $Q'P$ là $\sin\theta_k, \dots, \sin\theta_1$ và $n - k$ số 0, và các giá trị kỳ dị của $P'Q$ cũng vậy. Đặc biệt
$$ \lVert P - Q \rVert = \lVert Q'P \rVert = \sin\theta_k , $$ {#eq:pert-angles}
sin của góc chính lớn nhất.
:::

::: proof
1. Khai triển: $Q'P - QP' = P - QP - Q + QP = P - Q$. Cho $x \in \mathbb{C}^n$, và viết $u = Px$ và $w = P'x$, nên $x = u + w$ và $\lVert x \rVert^2 = \lVert u \rVert^2 + \lVert w \rVert^2$. Khi đó $(P - Q)x = Q'u - Qw$. Các vectơ $Q'u$ và $Qw$ trực giao, vì $(Qw)^*Q'u = w^*QQ'u = 0$. Vậy
$$ \lVert (P - Q)x \rVert^2 = \lVert Q'Pu \rVert^2 + \lVert QP'w \rVert^2 \le \lVert Q'P \rVert^2\lVert u \rVert^2 + \lVert QP' \rVert^2\lVert w \rVert^2 \le m^2\lVert x \rVert^2 , $$
trong đó $m = \max(\lVert Q'P \rVert, \lVert QP' \rVert)$. Vậy $\lVert P - Q \rVert \le m$. Ngược lại $Q'(P - Q) = Q'P$, vì $Q'Q = 0$, nên $\lVert Q'P \rVert \le \lVert Q' \rVert \, \lVert P - Q \rVert \le \lVert P - Q \rVert$. Tương tự, $(P - Q)P' = -QP'$ cho $\lVert QP' \rVert \le \lVert P - Q \rVert$. Vậy $\lVert P - Q \rVert = m$. Cuối cùng $\lVert QP' \rVert = \lVert (QP')^* \rVert = \lVert P'Q \rVert$.

2. Viết $P = P_1P_1^*$ và $Q = Q_1Q_1^*$ như trong @def:pert-angles, và đặt $C = Q_1^*P_1$. Ma trận $Q'$ là Hermite với $Q'^2 = Q'$, nên
$$ (Q'P)^*(Q'P) = PQ'P = P - PQP = P_1P_1^* - P_1C^*CP_1^* = P_1(I - C^*C)P_1^* . $$
Ma trận Hermite $C^*C$ có các trị riêng $\cos^2\theta_i$, nên $C^*C = W\operatorname{diag}(\cos^2\theta_1, \dots, \cos^2\theta_k)W^*$ với một ma trận unita $W$. Đặt $V = P_1W$. Nó có các cột trực chuẩn $v_1, \dots, v_k$, và
$$ PQ'P = V\operatorname{diag}(\sin^2\theta_1, \dots, \sin^2\theta_k)V^* . $$
Vậy $PQ'P\,v_i = \sin^2\theta_i \, v_i$, và $PQ'P$ đưa mỗi vectơ trực giao với $v_1, \dots, v_k$ về $0$. Do đó các trị riêng của $(Q'P)^*(Q'P)$ là các số $\sin^2\theta_i$ và $n - k$ số 0, và các giá trị kỳ dị của $Q'P$ là các căn bậc hai của chúng. Các góc đối xứng theo hai không gian con, nên cùng lập luận với $P$ và $Q$ đổi chỗ cho nhau cho khẳng định với $P'Q$. Giá trị kỳ dị lớn nhất của mỗi ma trận là $\sin\theta_k$, và phần 1 cho @eq:pert-angles.
:::

Với hai đường thẳng tạo góc $30^\circ$ trong mặt phẳng, $\lVert P - Q \rVert = \sin 30^\circ = \frac12$. Nếu các hạng khác nhau, hai số hạng trong phần 1 có thể khác nhau. Với $P = e_1e_1^*$ và $Q = I$ trên $\mathbb{C}^2$ ta được $Q'P = 0$, nhưng $P'Q = e_2e_2^*$, và $\lVert P - Q \rVert = 1$.

Phần 2 đặt tên cho các số $\lVert Q'P \rVert_\Phi$. Với các phép chiếu cùng hạng, các giá trị kỳ dị của $Q'P$ là sin của các góc chính. Vậy $\lVert Q'P \rVert_\Phi = \Phi(\sin\theta_k, \dots, \sin\theta_1, 0, \dots, 0)$, và ta viết $\lVert \sin\Theta \rVert_\Phi$ cho số này. Trong chuẩn toán tử nó là $\sin\theta_k$, và trong chuẩn Frobenius nó là $(\sum_i \sin^2\theta_i)^{1/2}$.

## Định lý của Davis và Kahan

Cho $A \in H_n$ có các vectơ riêng trực chuẩn $u_1, \dots, u_n$ với $Au_i = \lambda_iu_i$. Với một tập $S$ các số thực, phép chiếu $\sum_{\lambda_i \in S} u_iu_i^*$ là phép chiếu trực giao lên tổng các không gian riêng của $A$ ứng với các trị riêng trong $S$. Vậy nó không phụ thuộc vào cách chọn các vectơ riêng. Ta gọi nó là phép chiếu của $A$ ứng với các trị riêng trong $S$. Nó giao hoán với $A$, vì cả hai tích đều bằng $\sum_{\lambda_i \in S} \lambda_iu_iu_i^*$.

::: theorem thm:pert-davis-kahan (Davis và Kahan) {lean="none: Mathlib không có chuẩn bất biến unita và không có phép chiếu phổ của một ma trận"}
Cho $A \in H_n$ và $H \in H_n$, và cho $\hat A = A + H$. Cho $a \le b$ và $\delta > 0$. Gọi $P$ là phép chiếu của $A$ ứng với các trị riêng trong $[a, b]$, và gọi $Q'$ là phép chiếu của $\hat A$ ứng với các trị riêng nằm ngoài $(a - \delta, b + \delta)$. Khi đó với mỗi hàm cỡ đối xứng $\Phi$,
$$ \delta \, \lVert Q'P \rVert_\Phi \le \lVert Q'HP \rVert_\Phi \le \lVert H \rVert_\Phi . $$ {#eq:pert-davis-kahan}
:::

::: proof
Đặt $c = (a + b)/2$ và $r = (b - a)/2$. Cho $\hat A$ có các vectơ riêng trực chuẩn $v_j$ với $\hat Av_j = \mu_jv_j$, sao cho $Q' = \sum_{j \in J} v_jv_j^*$, trong đó $J$ là tập các $j$ với $\mu_j \notin (a - \delta, b + \delta)$. Định nghĩa hai ma trận Hermite:
$$ \hat A_c = \sum_{j \in J} (\mu_j - c) \, v_jv_j^* + \sum_{j \notin J} (r + \delta) \, v_jv_j^* , \qquad A_c = P(A - cI) = \sum_{\lambda_i \in [a, b]} (\lambda_i - c) \, u_iu_i^* . $$
Các trị riêng của $\hat A_c$ là các số $\mu_j - c$ với $j \in J$, thỏa mãn $|\mu_j - c| \ge r + \delta$, và số $r + \delta$. Vậy $\hat A_c$ khả nghịch, và $\lVert \hat A_c^{-1} \rVert \le 1/(r + \delta)$. Các trị riêng của $A_c$ là các số $\lambda_i - c \in [-r, r]$ và các số 0, nên $\lVert A_c \rVert \le r$. Cả hai tổng cho thấy $\hat A_cQ' = Q'(\hat A - cI)$, và $PA_c = A_c = (A - cI)P$.

Đặt $X = Q'P$. Khi đó
$$ \hat A_cX - XA_c = Q'(\hat A - cI)P - Q'(A - cI)P = Q'(\hat A - A)P = Q'HP . $$
Vậy $X$ là nghiệm của một phương trình Sylvester, và @thm:pert-sylvester, áp dụng cho $\hat A_c$, $A_c$, $r$ và $\delta$, cho $\delta\lVert X \rVert_\Phi \le \lVert Q'HP \rVert_\Phi$. Cuối cùng $\lVert Q' \rVert \le 1$ và $\lVert P \rVert \le 1$, nên @prop:uinv-ideal cho $\lVert Q'HP \rVert_\Phi \le \lVert H \rVert_\Phi$.
:::

Ta gọi @thm:pert-davis-kahan là định lý của Davis và Kahan. Nó nói rằng các vectơ riêng của $A$ ứng với các trị riêng trong $[a, b]$ gần như trực giao với các vectơ riêng của $\hat A$ có trị riêng ở xa $[a, b]$. Vị trí các trị riêng là vị trí trong @fig:pert-gap, với $A_c$ thay cho $B$ và $\hat A_c$ thay cho $A$. Thường thì $\hat A$ có số trị riêng trong $(a - \delta, b + \delta)$ bằng số trị riêng của $A$ trong $[a, b]$. Khi đó $Q = I - Q'$ có cùng hạng với $P$, và theo phần 2 của @prop:pert-angles định lý nói rằng
$$ \lVert \sin\Theta \rVert_\Phi \le \frac{\lVert H \rVert_\Phi}{\delta} $$
với các góc chính giữa ảnh của $P$ và ảnh của $Q$.

Chứng minh cần các vị trí của @fig:pert-gap. Giả sử ta chỉ biết rằng các trị riêng của $A$ trong một tập $S$ và các trị riêng của $\hat A$ trong một tập $T$ có độ tách $\delta$. Gọi $P$ và $Q'$ là phép chiếu của $A$ ứng với $S$ và phép chiếu của $\hat A$ ứng với $T$. Cho các cột của $P_1$ và $Q'_1$ là các vectơ riêng trực chuẩn ứng với các trị riêng này, sao cho $AP_1 = P_1\Lambda_1$ và $\hat AQ'_1 = Q'_1M_1$ với các ma trận đường chéo thực $\Lambda_1$ và $M_1$. Khi đó $Q_1'^*\hat A = M_1Q_1'^*$, và $X = Q_1'^*P_1$ thỏa mãn
$$ M_1X - X\Lambda_1 = Q_1'^*\hat AP_1 - Q_1'^*AP_1 = Q_1'^*HP_1 . $$
Theo @prop:pert-sylvester-frobenius, $\delta\lVert X \rVert_F \le \lVert Q_1'^*HP_1 \rVert_F \le \lVert H \rVert_F$. Ma trận $Q'P = Q'_1XP_1^*$ có $(Q'P)^*(Q'P) = P_1X^*XP_1^*$, và lập luận của phần 2 của @prop:pert-angles cho thấy các trị riêng khác không của nó là các trị riêng khác không của $X^*X$. Vậy $\lVert Q'P \rVert_F = \lVert X \rVert_F$, và $\delta\lVert Q'P \rVert_F \le \lVert H \rVert_F$ mà không cần khoảng.

## Một vectơ riêng

::: corollary cor:pert-vector (Góc của một vectơ riêng) {lean="none: Mathlib không có phép chiếu phổ của một ma trận"}
Cho $n \ge 2$. Cho $A, H \in H_n$ và $\hat A = A + H$, với các trị riêng $\lambda_1 \ge \dots \ge \lambda_n$ của $A$ và $\hat\lambda_1 \ge \dots \ge \hat\lambda_n$ của $\hat A$. Cho $\lambda_i$ là một trị riêng đơn có khoảng cách $\delta > 0$ đến các trị riêng khác của $A$. Cho $\lVert H \rVert < \delta/2$. Khi đó $\hat\lambda_i$ là một trị riêng đơn của $\hat A$, và các vectơ riêng đơn vị $u$ của $\lambda_i$ và $\hat u$ của $\hat\lambda_i$ tạo góc $\theta$, với $\cos\theta = |\hat u^*u|$, thỏa mãn
$$ \sin\theta \le \frac{\lVert H \rVert}{\delta - \lVert H \rVert} \le \frac{2\lVert H \rVert}{\delta} . $$ {#eq:pert-vector}
Nếu $\lVert H \rVert \ge \delta/2$, thì $\sin\theta \le 1 \le 2\lVert H \rVert/\delta$ đúng với mọi vectơ đơn vị $u$ và $\hat u$.
:::

::: proof
Đặt $\delta' = \delta - \lVert H \rVert$. Khi đó $\delta' > \delta/2 > \lVert H \rVert$. Theo các bất đẳng thức Weyl (@cor:man-weyl), $|\hat\lambda_j - \lambda_j| \le \lVert H \rVert$ với mỗi $j$. Vậy $|\hat\lambda_i - \lambda_i| \le \lVert H \rVert < \delta'$. Với $j \ne i$,
$$ |\hat\lambda_j - \lambda_i| \ge |\lambda_j - \lambda_i| - |\hat\lambda_j - \lambda_j| \ge \delta - \lVert H \rVert = \delta' . $$
Vậy $\hat\lambda_i$ là trị riêng duy nhất của $\hat A$ trong $(\lambda_i - \delta', \lambda_i + \delta')$, và nó là trị riêng đơn. Vectơ riêng đơn vị $\hat u$ của nó được xác định sai khác một thừa số có môđun $1$, và thừa số này không làm thay đổi $\theta$. Áp dụng @thm:pert-davis-kahan trong chuẩn toán tử với $a = b = \lambda_i$ và $\delta'$ thay cho $\delta$. Khi đó $P = uu^*$ và $Q' = I - \hat u\hat u^*$, và định lý cho $\delta'\lVert Q'P \rVert \le \lVert H \rVert$. Theo phần 2 của @prop:pert-angles với $k = 1$, $\lVert Q'P \rVert = \sin\theta$. Điều này cho bất đẳng thức thứ nhất, và $\delta' > \delta/2$ cho bất đẳng thức thứ hai.
:::

::: example ex:pert-rotate-vector (Một trường hợp chặt)
Cho $A = \operatorname{diag}(1, 0)$ và $H = \begin{pmatrix} 0 & \varepsilon \\ \varepsilon & 0 \end{pmatrix}$ với $0 < \varepsilon < \frac12$. Ở đây $\delta = 1$ và $\lVert H \rVert = \varepsilon$. Viết $\hat A = \frac12 I + K$ với $K = \begin{pmatrix} 1/2 & \varepsilon \\ \varepsilon & -1/2 \end{pmatrix}$. Đặt $\rho = \sqrt{1/4 + \varepsilon^2}$ và chọn $\theta$ với $\tan 2\theta = 2\varepsilon$ và $0 < 2\theta < \pi/2$. Khi đó $K = \rho\begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$, và các công thức nhân đôi cho thấy $K(\cos\theta, \sin\theta)^{\mathsf T} = \rho(\cos\theta, \sin\theta)^{\mathsf T}$. Vậy vectơ riêng của trị riêng lớn nhất quay khỏi $e_1$ một góc $\theta = \frac12\arctan 2\varepsilon$. Hệ quả cho $\sin\theta \le \varepsilon/(1 - \varepsilon)$. Vì $\arctan x \le x$ với $x \ge 0$, ta có $\sin\theta \le \theta \le \varepsilon$. Với $\varepsilon$ nhỏ, cả $\sin\theta$ và cận đều xấp xỉ $\varepsilon$, nên không thể cải thiện cận bằng một thừa số hằng.
:::

::: check chk:pert-davis-kahan
1. Tìm các góc chính giữa đường thẳng sinh bởi $(1, 1, 0)$ và đường thẳng sinh bởi $(1, 0, 0)$.
2. Cho $P = e_1e_1^*$ và $Q = e_2e_2^*$ trên $\mathbb{C}^2$. Tìm $\lVert P - Q \rVert$ và góc chính.
3. Trong @cor:pert-vector, cho $A = \operatorname{diag}(3, 1, 0)$ và $i = 1$. $\delta$ bằng bao nhiêu, và bạn được cận nào cho $\sin\theta$ nếu $\lVert H \rVert = 0.1$?
:::
