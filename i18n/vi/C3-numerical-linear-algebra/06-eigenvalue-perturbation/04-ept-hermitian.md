---
title: Ma trận Hermite
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/04-ept-hermitian.md
source_hash: "eeab6a95"
translator: agent
reviewed_by: ""
---

Với các ma trận [[self-adjoint-operator|Hermite]], các cận là sắc. Sắp các trị riêng như trong A2, $\lambda_1(A) \ge \lambda_2(A) \ge \dots \ge \lambda_n(A)$.

## Định lý Weyl

Định lý Weyl (@cor:man-weyl), một hệ quả của định lý Courant-Fischer (@thm:man-courant-fischer), nói rằng với $A$ và $E$ Hermite,
$$ \lvert \lambda_k(A + E) - \lambda_k(A) \rvert \le \lVert E \rVert \quad \text{for every } k . $$ {#eq:ept-weyl}
Đây là cận Bauer-Fike với $\kappa(V) = 1$, và nó cho biết thêm rằng cách ghép cặp là theo thứ tự đã sắp (@fig:ept-weyl).

::: figure fig:ept-weyl {fig=c3-ept-weyl width=0.9}
Các trị riêng 1, 2.2, 3, 4.5, 6 và 7 của một ma trận đối xứng $A$ (ở trên), và các trị riêng của $A + E$ với một ma trận đối xứng ngẫu nhiên $E$ có $\lVert E \rVert = 0.3$ (ở dưới), trong các khoảng Weyl $\lambda_k(A) \pm 0.3$ (các thanh xám). Độ dịch chuyển lớn nhất là $0.21$. Căn của tổng bình phương các độ dịch chuyển là $0.27$, nhỏ hơn $\lVert E \rVert_F = 0.49$.
:::

## Định lý Hoffman-Wielandt

Các độ dịch chuyển không thể cùng lớn bằng $\lVert E \rVert$ trừ khi $E$ lớn theo chuẩn Frobenius.

::: theorem thm:ept-hoffman-wielandt (Hoffman và Wielandt) {lean="none: chứng minh ghép cặp các giá trị riêng theo thứ tự giảm dần qua các ma trận ngẫu nhiên kép, và Mathlib không có cận như vậy cho giá trị riêng của ma trận Hermite"}
Cho $A$ và $A + E$ Hermite. Khi đó
$$ \sum_{k = 1}^{n} \bigl( \lambda_k(A + E) - \lambda_k(A) \bigr)^{2} \le \lVert E \rVert_F^{2} . $$ {#eq:ept-hw}
:::

Một ma trận thực là ngẫu nhiên kép khi các phần tử của nó không âm và mỗi hàng, mỗi cột có tổng bằng 1. Chứng minh dùng định lý Birkhoff: mọi ma trận ngẫu nhiên kép là một tổ hợp lồi của các [[permutation-matrix|ma trận hoán vị]] [@birkhoff1946].

::: proof
Viết $\lambda_i = \lambda_i(A)$ và $\mu_j = \lambda_j(A + E)$, và chéo hóa $A = U \Lambda U^{*}$ và $A + E = V M V^{*}$ với $U$, $V$ unita. Đặt $W = U^{*} V$, là một ma trận unita. Vì chuẩn Frobenius bất biến unita,
$$ \lVert E \rVert_F^{2} = \lVert U^{*} (V M V^{*} - U \Lambda U^{*}) V \rVert_F^{2} = \lVert W M - \Lambda W \rVert_F^{2} = \sum_{i, j} \lvert w_{ij} \rvert^{2} (\mu_j - \lambda_i)^{2} . $$
Ma trận $S = (\lvert w_{ij} \rvert^{2})$ là ngẫu nhiên kép, và vế phải là một hàm tuyến tính $f(S)$. Theo định lý Birkhoff, $f(S) \ge \min f(P)$ trên các ma trận hoán vị $P$. Ma trận có các số một tại $(i, \pi(i))$ cho $f = \sum_i (\mu_{\pi(i)} - \lambda_i)^{2}$. Do đó
$$ \lVert E \rVert_F^{2} \ge \min_\pi \sum_i (\mu_{\pi(i)} - \lambda_i)^{2} = \sum_i \mu_i^{2} + \sum_i \lambda_i^{2} - 2 \max_\pi \sum_i \lambda_i \mu_{\pi(i)} . $$
Còn phải chứng tỏ rằng phép đồng nhất làm cực đại $\sum_i \lambda_i \mu_{\pi(i)}$. Nếu $i < j$ nhưng $\pi(i) > \pi(j)$, đổi chỗ hai giá trị làm tổng thay đổi một lượng $(\lambda_i - \lambda_j)(\mu_{\pi(j)} - \mu_{\pi(i)}) \ge 0$. Các lần đổi chỗ lặp lại đi tới phép đồng nhất mà không làm tổng giảm.
:::

Cùng chứng minh đó, với $\lvert \mu_j - \lambda_i \rvert^{2}$ và hoán vị tốt nhất, cho định lý gốc với $A$ và $A + E$ chuẩn tắc [@hoffman1953]. Với các ma trận không chuẩn tắc, nó không còn đúng (@exr:ept-nonnormal).

Nó cũng cho trường hợp Frobenius của định lý Mirsky (@thm:svdc-mirsky). Ma trận $J(A)$ của @prop:svdc-jordan-wielandt có các trị riêng $\pm \sigma_i(A)$ và các số không, và $\lVert J(E) \rVert_F^{2} = 2 \lVert E \rVert_F^{2}$.

## Cận theo phần dư

Trong thực hành, ta biết một cặp riêng xấp xỉ $(\theta, x)$, với $\lVert x \rVert = 1$, và phần dư của nó $r = A x - \theta x$. Giá trị $\theta$ tốt nhất với một $x$ cho trước là [[rayleigh-quotient|thương Rayleigh]] $\theta = x^{*} A x$, giá trị làm $r$ trực giao với $x$.

::: proposition prop:ept-residual (Cận theo phần dư) {lean="none: chứng minh khai triển x trong một cơ sở riêng unita của một ma trận chuẩn tắc và dùng chuẩn 2 của giải thức, và Mathlib không có cận phần dư như vậy"}
Cho $A$ chuẩn tắc, $\lVert x \rVert = 1$, $\theta \in \mathbb{C}$ và $r = A x - \theta x$. Khi đó $A$ có một trị riêng $\lambda$ với $\lvert \lambda - \theta \rvert \le \lVert r \rVert$.
:::

::: proof
$E = -r x^{*}$ có chuẩn $\lVert r \rVert$ và $(A + E) x = \theta x$. Áp dụng định lý Bauer-Fike với $\kappa(V) = 1$.
:::

Với một ma trận không chuẩn tắc, ma trận gần đó vẫn tồn tại, nhưng trị riêng của nó có thể nằm xa các trị riêng của $A$ (@exr:ept-nonnormal). Với một ma trận Hermite, cận được cải thiện thành $\lVert r \rVert^{2}$ chia cho một khoảng cách.

::: proposition prop:ept-kato-temple (Kato và Temple) {lean="none: cận cần khai triển x trong một cơ sở riêng của A cùng với giá trị riêng duy nhất trong một khoảng, và Mathlib không có cận phần dư như vậy cho ma trận Hermite"}
Cho $A$ Hermite, $\lVert x \rVert = 1$, $\theta = x^{*} A x$ và $r = A x - \theta x$. Cho $\alpha < \theta < \beta$, và cho $\lambda$ là trị riêng duy nhất của $A$ trong khoảng $(\alpha, \beta)$. Khi đó
$$ \theta - \frac{\lVert r \rVert^{2}}{\beta - \theta} \le \lambda \le \theta + \frac{\lVert r \rVert^{2}}{\theta - \alpha} . $$ {#eq:ept-kato-temple}
:::

::: proof
Mỗi trị riêng $\lambda_i$ của $A$ hoặc là $\lambda$, hoặc nhiều nhất là $\alpha$, hoặc ít nhất là $\beta$, nên $(\lambda_i - \lambda)(\lambda_i - \beta) \ge 0$. Vậy $x^{*} (A - \lambda I)(A - \beta I) x \ge 0$. Đây là tích trong của $(A - \lambda I) x = r + (\theta - \lambda) x$ với $(A - \beta I) x = r + (\theta - \beta) x$. Vì $r^{*} x = 0$, nó bằng $\lVert r \rVert^{2} + (\theta - \lambda)(\theta - \beta)$. Vậy $(\theta - \lambda)(\beta - \theta) \le \lVert r \rVert^{2}$, đây là bất đẳng thức bên trái. Bất đẳng thức bên phải suy ra theo cùng cách từ $(A - \lambda I)(A - \alpha I)$.
:::

Cận này là sắc: với $A = \operatorname{diag}(1, 3)$ và $x = (\cos \varphi, \sin \varphi)$, vế trái của @eq:ept-kato-temple với $\beta = 3$ đúng bằng 1 (@exr:ept-kato-temple-2x2). Với $\varphi = 0.1$, sai số $\theta - 1 = 0.0199$ là nhỏ so với $\lVert r \rVert = 0.199$, và cận Kato-Temple nhận ra điều này. Chương 10 dùng cận theo phần dư cho các giá trị Ritz của nó (@prop:arn-residual).

::: check chk:ept-hermitian
1. Cho $A = \operatorname{diag}(1, 2)$ và $E$ có cả bốn phần tử bằng $0.1$. Kiểm tra @eq:ept-weyl và @eq:ept-hw.
2. Vì sao ma trận $(\lvert w_{ij} \rvert^{2})$ là ngẫu nhiên kép khi $W$ unita?
3. Một $x$ đơn vị có $\theta = 2$ và $\lVert r \rVert = 0.01$, và $A$ không có trị riêng nào khác trong $(1, 3)$. @prop:ept-kato-temple cho kết quả gì?
:::
