---
title: Hội tụ về các trị riêng ở biên
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/05-arn-convergence.md
source_hash: "cb2b8fb2"
translator: agent
reviewed_by: ""
---

Cách nhìn bằng đa thức của @thm:arn-minimal giải thích vì sao giá trị Ritz lớn nhất và nhỏ nhất hội tụ trước. Trong mục này $A$ đối xứng với các trị riêng $\lambda_1 > \lambda_2 \ge \dots \ge \lambda_n$ và các vectơ riêng trực chuẩn $u_1, \dots, u_n$. Vectơ ban đầu là một vectơ đơn vị $v_1 = \sum_i c_i u_i$ với $c_1 \ne 0$, và $\phi_1$ là góc giữa $v_1$ và $u_1$, sao cho
$$ \tan^{2} \phi_1 = \frac{\sum_{i \ge 2} c_i^{2}}{c_1^{2}} . $$
Ta sắp các giá trị Ritz của bước $k$ là $\theta_1 \ge \theta_2 \ge \dots \ge \theta_k$.

## Cận của Kaniel và Paige

Giá trị Ritz lớn nhất là trị riêng lớn nhất của $T_k$. Theo định lý Courant-Fischer (@thm:man-courant-fischer) với một chiều, nó là giá trị lớn nhất của thương Rayleigh $s^{\mathsf T} T_k s / s^{\mathsf T} s$. Với $y = V_k s$, thương này bằng $y^{\mathsf T} A y / y^{\mathsf T} y$, và $y$ chạy khắp $\mathcal{K}_k$. Vậy
$$ \theta_1 = \max_{y \in \mathcal{K}_k, \, y \ne 0} \frac{y^{\mathsf T} A y}{y^{\mathsf T} y} = \max_{\deg p \le k - 1} \frac{v_1^{\mathsf T} p(A) A \, p(A) v_1}{v_1^{\mathsf T} p(A)^{2} v_1} . $$ {#eq:arn-theta-max}
Mỗi đa thức $p$ cho một cận dưới của $\theta_1$. Phương pháp lũy thừa dùng $p(t) = t^{k - 1}$. Một đa thức Chebyshev làm tốt hơn nhiều.

::: theorem thm:arn-kaniel-paige (Kaniel và Paige) {lean="none: the proof needs the Courant-Fischer characterization of the largest Ritz value over the Krylov space, and Mathlib has no minimax characterization of the eigenvalues"}
Cho $\lambda_2 > \lambda_n$. Sau $k$ bước Lanczos không đổ vỡ,
$$ 0 \le \lambda_1 - \theta_1 \le (\lambda_1 - \lambda_n) \left( \frac{\tan \phi_1}{C_{k - 1}(1 + 2 \gamma)} \right)^{2} , \qquad \gamma = \frac{\lambda_1 - \lambda_2}{\lambda_2 - \lambda_n} , $$ {#eq:arn-kaniel-paige}
trong đó $C_{k - 1} = T_{k - 1}$ là đa thức Chebyshev bậc $k - 1$ (@def:bap-chebyshev-t), được đổi tên vì $T_k$ là ma trận Lanczos.
:::

::: proof
Các giá trị Ritz nằm trong $[\lambda_n, \lambda_1]$, nên $\lambda_1 - \theta_1 \ge 0$. Cho $p$ là một đa thức bậc nhiều nhất $k - 1$ với $p(\lambda_1) \ne 0$, và $y = p(A) v_1$. Khi đó $y^{\mathsf T} y = \sum_i c_i^{2} p(\lambda_i)^{2}$ và $y^{\mathsf T} A y = \sum_i c_i^{2} p(\lambda_i)^{2} \lambda_i$, nên
$$ \lambda_1 - \frac{y^{\mathsf T} A y}{y^{\mathsf T} y} = \frac{\sum_{i \ge 2} c_i^{2} p(\lambda_i)^{2} (\lambda_1 - \lambda_i)}{\sum_{i} c_i^{2} p(\lambda_i)^{2}} \le (\lambda_1 - \lambda_n) \frac{\sum_{i \ge 2} c_i^{2} p(\lambda_i)^{2}}{c_1^{2} p(\lambda_1)^{2}} \le (\lambda_1 - \lambda_n) \tan^{2} \phi_1 \max_{i \ge 2} \frac{p(\lambda_i)^{2}}{p(\lambda_1)^{2}} . $$
Theo @eq:arn-theta-max, vế trái ít nhất bằng $\lambda_1 - \theta_1$. Giờ lấy
$$ p(t) = C_{k - 1} \Bigl( 1 + 2 \, \frac{t - \lambda_2}{\lambda_2 - \lambda_n} \Bigr) . $$
Ánh xạ $t \mapsto 1 + 2 (t - \lambda_2)/(\lambda_2 - \lambda_n)$ biến $[\lambda_n, \lambda_2]$ lên $[-1, 1]$, nơi $\lvert C_{k - 1} \rvert \le 1$. Vậy $\lvert p(\lambda_i) \rvert \le 1$ với $i \ge 2$, và $p(\lambda_1) = C_{k - 1}(1 + 2 \gamma) \ge 1$, nói riêng là khác không.
:::

Cận này có một dạng đơn giản hơn. Theo @eq:bap-chebyshev-outside, $C_m(x) \ge \frac{1}{2} \bigl( x + \sqrt{x^{2} - 1} \bigr)^{m}$ với $x \ge 1$. Với $x = 1 + 2 \gamma$ ta được $x^{2} - 1 = 4 \gamma (1 + \gamma)$ và
$$ x + \sqrt{x^{2} - 1} = 1 + 2 \gamma + 2 \sqrt{\gamma (1 + \gamma)} = \bigl( \sqrt{\gamma} + \sqrt{1 + \gamma} \bigr)^{2} . $$
Vậy
$$ \lambda_1 - \theta_1 \le 4 (\lambda_1 - \lambda_n) \tan^{2} \phi_1 \, \bigl( \sqrt{\gamma} + \sqrt{1 + \gamma} \bigr)^{-4(k - 1)} . $$ {#eq:arn-kp-rate}
Sai số giảm ít nhất theo thừa số $\rho = (\sqrt{\gamma} + \sqrt{1 + \gamma})^{-4}$ mỗi bước, và thừa số này gần $1 - 4 \sqrt{\gamma}$ khi $\gamma$ nhỏ. Phương pháp lũy thừa là lựa chọn $p(t) = t^{k - 1}$. Với $A$ xác định dương, cùng phép tính cho nó thừa số $(\lambda_2 / \lambda_1)^{2}$ mỗi bước. Với một khoảng cách nhỏ, $1 - \lambda_2 / \lambda_1$ đi vào phương pháp lũy thừa, còn căn bậc hai của nó đi vào Lanczos. Phương pháp gradient liên hợp có cùng lợi thế này so với phương pháp giảm nhanh nhất.

## Một ví dụ

Cho $A = \operatorname{diag}(1, 2, \dots, 100)$ và cho $v_1$ có các phần tử bằng nhau. Khi đó $\gamma = 1/98$, $\tan^{2} \phi_1 = 99$, thừa số Lanczos là $\rho = 0.668$, và phương pháp lũy thừa có thừa số $0.99^{2} = 0.9801$. Sau 30 phép nhân, phương pháp lũy thừa thấp hơn $\lambda_1 = 100$ một lượng 1.22. @fig:arn-kaniel-paige so sánh sai số Lanczos với cận @eq:arn-kaniel-paige. Tại $k = 30$, sai số là $6.4 \cdot 10^{-4}$ và cận là 0.33, trong đó $C_{29}(1 + 2/98) = 173.44$. Tại $k = 40$, sai số là $7.2 \cdot 10^{-7}$ và cận là $5.8 \cdot 10^{-3}$.

::: figure fig:arn-kaniel-paige {fig=c3-arn-kaniel-paige width=0.85}
Sai số $\lambda_1 - \theta_1$ của giá trị Ritz lớn nhất của $k$ bước Lanczos với $A = \operatorname{diag}(1, \dots, 100)$ và $v_1$ có các phần tử bằng nhau (các chấm), so với cận @eq:arn-kaniel-paige với $\gamma = 1/98$ và $\tan^{2} \phi_1 = 99$ (đường cong), trên thang lôgarit. Giữa $k = 20$ và $k = 40$, sai số giảm theo thừa số 0.57 mỗi bước và cận giảm theo 0.67.
:::

Sai số giảm nhanh hơn cận, và tốc độ của nó tốt dần theo $k$. Khi $\theta_2$ tiến tới $\lambda_2$, đa thức Lanczos đặt một nghiệm ở đó, và phần còn lại của phổ khi đó có một khoảng cách tương đối lớn hơn. Chương 12 gặp cùng hiệu ứng này với phương pháp gradient liên hợp.

## Vì sao các đầu phổ đến trước

Cận phụ thuộc vào khoảng cách $\lambda_1 - \lambda_2$ so với độ trải $\lambda_2 - \lambda_n$ của phần còn lại. Với ma trận của @fig:arn-opening, $\gamma = 3.6 \cdot 10^{-4}$ và $\rho = 0.927$, nên giá trị Ritz cần nhiều bước để tách $\lambda_1$ khỏi $\lambda_2$. Nó tới cụm trị riêng gần 8 sớm hơn nhiều, và sai số 0.0126 của nó sau 30 bước là nhỏ so với độ rộng 8 của phổ.

Với các giá trị Ritz khác, Saad [@saad1980] đã chứng minh một cận cùng dạng. Với $\lambda_j$, đa thức là $(t - \theta_1) \cdots (t - \theta_{j - 1})$ nhân với một đa thức Chebyshev bậc $k - j$, và khoảng cách là $\gamma_j = (\lambda_j - \lambda_{j + 1})/(\lambda_{j + 1} - \lambda_n)$. Với một trị riêng ở giữa phổ, $j$ lớn và có các trị riêng gần ở cả hai phía, nên cận cho biết rất ít. Một đa thức lớn tại một điểm và nhỏ ở cả hai phía của điểm đó phải có bậc cao. Các trị riêng nhỏ nhất là các trị riêng lớn nhất của $-A$, và chúng tuân theo cùng cận với $\gamma = (\lambda_{n - 1} - \lambda_n)/(\lambda_1 - \lambda_{n - 1})$.

::: check chk:arn-convergence
1. Với $A = \operatorname{diag}(1, \dots, 100)$, $\gamma$ và tốc độ $\rho$ của @eq:arn-kp-rate cho trị riêng nhỏ nhất bằng bao nhiêu?
2. Vì sao $\theta_1 \ge v_1^{\mathsf T} A v_1$ sau mọi bước?
3. Nếu $v_1 \perp u_1$, $\theta_1$ tiến tới trị riêng nào trong số học chính xác?
:::
