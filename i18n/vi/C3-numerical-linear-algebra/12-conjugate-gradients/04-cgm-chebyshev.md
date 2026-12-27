---
title: Bài toán min-max Chebyshev
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/04-cgm-chebyshev.md
source_hash: "b9f7d5d8"
translator: agent
reviewed_by: ""
---

Cho $0 < a < b$ và giả sử các trị riêng của $A$ nằm trong $[a, b]$. Theo @eq:cgm-minmax,
$$ \frac{\lVert e_k \rVert_A}{\lVert e_0 \rVert_A} \le E_k(a, b) = \min_{p \in \mathcal{P}_k^0} \max_{a \le x \le b} \lvert p(x) \rvert . $$ {#eq:cgm-ek}
Chương 9 đã dựng một ứng viên tốt cho bài toán này, đa thức Chebyshev co giãn của @eq:cit-chebyshev-p. Chương 9 đã phát biểu rằng nó là tốt nhất và để phần chứng minh cho @exr:cit-chebyshev-optimal; ở đây ta chứng minh điều đó, cùng với tính duy nhất.

## Cột mốc

Cho $T_k$ là đa thức Chebyshev bậc $k$ (@def:bap-chebyshev-t), nên $T_k(\cos t) = \cos k t$. Đặt
$$ \kappa = \frac{b}{a} , \qquad \gamma = \frac{b + a}{b - a} = \frac{\kappa + 1}{\kappa - 1} , \qquad s(x) = \frac{b + a - 2x}{b - a} . $$
Ánh xạ $s$ biến $[a, b]$ lên $[-1, 1]$, đảo ngược thứ tự, và biến 0 thành $\gamma > 1$. Trong mục này $b$ là đầu mút của khoảng, không phải vế phải. C1 và Chương 9 viết $\sigma$ cho cái mà ta gọi là $\gamma$. Đa thức co giãn là
$$ p^{*}_k(x) = \frac{T_k(s(x))}{T_k(\gamma)} . $$ {#eq:cgm-pstar}
@fig:cgm-chebyshev-scaled vẽ nó với $k = 3$ và $k = 6$.

::: figure fig:cgm-chebyshev-scaled {fig=c3-cgm-chebyshev-scaled width=0.85}
Các đa thức co giãn $p^{*}_3$ và $p^{*}_6$ với $[a, b] = [1, 10]$. Cả hai đi qua $(0, 1)$ và dao động giữa $\pm M$ trên $[1, 10]$, với $M = 1/T_k(\gamma) = 0.2750$ khi $k = 3$ và $0.0393$ khi $k = 6$.
:::

Với $x \ge 1$, đa thức $T_k$ có một dạng đóng.

::: proposition prop:cgm-cosh-form (Đa thức Chebyshev bên ngoài khoảng)
Với $\lvert x \rvert \ge 1$,
$$ T_k(x) = \tfrac12 \Bigl( \bigl( x + \sqrt{x^{2} - 1} \bigr)^{k} + \bigl( x - \sqrt{x^{2} - 1} \bigr)^{k} \Bigr) , $$ {#eq:cgm-cosh}
và với $x \ge 1$ biểu thức này bằng $\cosh(k \operatorname{arccosh} x)$, như trong C1 (@eq:bap-chebyshev-outside).
:::

::: proof
Đặt $w_{\pm} = x \pm \sqrt{x^{2} - 1}$, các nghiệm của $w^{2} - 2 x w + 1 = 0$. Do đó $w_{\pm}^{k + 1} = 2 x w_{\pm}^{k} - w_{\pm}^{k - 1}$, và vế phải của @eq:cgm-cosh thỏa mãn hệ thức truy hồi $T_{k + 1} = 2 x T_k - T_{k - 1}$. Nó bằng 1 khi $k = 0$ và bằng $x$ khi $k = 1$, giống như $T_0$ và $T_1$. Với $x = \cosh t$ và $t \ge 0$, ta có $w_{\pm} = e^{\pm t}$ và vế phải là $\cosh k t$.
:::

::: lean prop:cgm-cosh-form
:::

::: theorem thm:cgm-chebyshev-minmax (Định lý min-max Chebyshev)
Cho $0 < a < b$, $\kappa = b/a$ và $\sigma = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. Khi đó
$$ E_k(a, b) = \frac{1}{T_k(\gamma)} = \frac{2}{\sigma^{k} + \sigma^{-k}} , $$ {#eq:cgm-minmax-value}
và $p^{*}_k$ của @eq:cgm-pstar là đa thức duy nhất của $\mathcal{P}_k^0$ tại đó giá trị nhỏ nhất đạt được.
:::

::: lean thm:cgm-chebyshev-minmax
:::

Chứng minh gồm bốn bước. Đặt $M = 1/T_k(\gamma)$.

::: proof
Bước 1: tính xen kẽ. $p^{*}_k(0) = 1$ và $\lvert T_k \rvert \le 1$ trên $[-1, 1]$, nên $p^{*}_k \in \mathcal{P}_k^0$ và $\lvert p^{*}_k \rvert \le M$ trên $[a, b]$. Tại $k + 1$ điểm
$$ x_j = \tfrac{b + a}{2} - \tfrac{b - a}{2} \cos \tfrac{j \pi}{k} , \qquad j = 0, 1, \dots, k , $$
ta có $s(x_j) = \cos(j \pi / k)$, nên $p^{*}_k(x_j) = (-1)^j M$. Giá trị lớn nhất đạt được với dấu xen kẽ, từ $x_0 = a$ đến $x_k = b$.

Bước 2: không đa thức nào tốt hơn. Cho $p \in \mathcal{P}_k^0$ với $\lvert p \rvert < M$ trên $[a, b]$, và $d = p^{*}_k - p$. Khi đó $(-1)^j d(x_j) = M - (-1)^j p(x_j) > 0$, nên $d$ đổi dấu giữa $x_{j - 1}$ và $x_j$ và có $k$ không điểm trong $(a, b)$. Ngoài ra $d(0) = 1 - 1 = 0$, và $0 < a$. Vậy $d$ có $k + 1$ không điểm và bậc không quá $k$, nên $d = 0$, mâu thuẫn với $d(x_0) > 0$. Do đó $E_k(a, b) = M$.

Bước 3: công thức. Theo @prop:cgm-cosh-form, $T_k(\gamma) = \tfrac12 \bigl( (\gamma + \sqrt{\gamma^{2} - 1})^{k} + (\gamma - \sqrt{\gamma^{2} - 1})^{k} \bigr)$.

Bước 4: giá trị tại $\gamma$. Từ $\gamma = (\kappa + 1)/(\kappa - 1)$ ta có $\gamma^{2} - 1 = 4 \kappa / (\kappa - 1)^{2}$, nên
$$ \gamma + \sqrt{\gamma^{2} - 1} = \frac{\kappa + 2 \sqrt{\kappa} + 1}{\kappa - 1} = \frac{\sqrt{\kappa} + 1}{\sqrt{\kappa} - 1} = \frac{1}{\sigma} . $$
Hai nghiệm $w_{\pm}$ có tích bằng 1, nên $\gamma - \sqrt{\gamma^{2} - 1} = \sigma$, và $T_k(\gamma) = (\sigma^{-k} + \sigma^{k})/2$.

Tính duy nhất. Cho $p \in \mathcal{P}_k^0$ với $\lvert p \rvert \le M$ trên $[a, b]$, và đặt $P(y) = T_k(\gamma) \, p(x)$ với $y = s(x)$. Khi đó $P$ có bậc không quá $k$, $\lvert P \rvert \le 1$ trên $[-1, 1]$, và $P(\gamma) = T_k(\gamma)$. Nội suy tại các điểm $y_j = \cos(j \pi / k)$ bằng các đa thức cơ sở Lagrange $\ell_j$:
$$ P(y) = \sum_{j = 0}^{k} P(y_j) \ell_j(y) , \qquad T_k(y) = \sum_{j = 0}^{k} (-1)^j \ell_j(y) . $$
Với $y > 1$, dấu của $\ell_j(y) = \prod_{i \ne j} (y - y_i)/(y_j - y_i)$ là $(-1)^j$, vì $y_i > y_j$ với $j$ chỉ số $i < j$. Vậy $P(y) \le \sum_j \lvert \ell_j(y) \rvert = T_k(y)$, và đẳng thức chỉ xảy ra khi $P(y_j) = (-1)^j$ với mọi $j$. Tại $y = \gamma$ đẳng thức xảy ra, nên $P$ và $T_k$ trùng nhau tại $k + 1$ điểm, $P = T_k$, và $p = p^{*}_k$.
:::

@fig:cgm-equioscillation minh họa bước 2 với $k = 3$. Một đa thức cạnh tranh có giá trị tuyệt đối nhỏ hơn tại $k$ điểm xen kẽ đầu tiên phải cắt $p^{*}_3$ giữa các điểm đó. Khi đó hiệu không còn không điểm nào nữa, và đa thức cạnh tranh không thể giữ được giá trị nhỏ tại $b$.

::: figure fig:cgm-equioscillation {fig=c3-cgm-equioscillation width=0.85}
Đa thức co giãn $p = p^{*}_3$ trên $[1, 10]$ chạm $\pm M$ tại các điểm 1, 3.25, 7.75 và 10 với dấu xen kẽ. Đa thức cạnh tranh $q = p - x(x - 2)(x - 7)/1000$ cũng có $q(0) = 1$. Nó có độ lớn nhỏ hơn $M$ tại ba điểm đầu, cắt $p$ tại 2 và 7, và có độ lớn vượt quá $M$ tại 10.
:::

Bất đẳng thức $P(y) \le T_k(y)$ với $y \ge 1$ là trường hợp đạo hàm cấp không của một định lý trong Mathlib về đạo hàm của các đa thức bị chặn. @exr:cgm-lean suy ra nó trong Lean.

## Cận cho CG

::: corollary cor:cgm-kappa-bound (Cận Chebyshev cho CG) {lean="none: cận cần tính tối ưu của CG trên các đa thức trong chuẩn A và một cơ sở riêng trực chuẩn, và phép lặp CG không được mô hình hóa trong Lean; giá trị của bài toán Chebyshev là thm:cgm-chebyshev-minmax"}
Cho $A$ đối xứng xác định dương với các trị riêng biên $\lambda_1$ và $\lambda_n$, $\kappa = \lambda_n / \lambda_1 > 1$, và $\sigma$ như trong @eq:cgm-sigma. Khi đó
$$ \lVert e_k \rVert_A \le \frac{2}{\sigma^{k} + \sigma^{-k}} \lVert e_0 \rVert_A \le 2 \sigma^{k} \lVert e_0 \rVert_A . $$ {#eq:cgm-bound}
:::

::: proof
Áp dụng @eq:cgm-ek với $[a, b] = [\lambda_1, \lambda_n]$ và @thm:cgm-chebyshev-minmax. Bất đẳng thức thứ hai bỏ $\sigma^{k}$ khỏi mẫu số.
:::

Đây là @thm:itm-cg-chebyshev của C1 với hằng số tốt nhất của nó. Theo @thm:cgm-chebyshev-minmax, không lập luận nào chỉ dùng khoảng $[\lambda_1, \lambda_n]$ có thể cho một cận nhỏ hơn. Dạng thứ nhất nhỏ hơn $2\sigma^{k}$ một thừa số $1 + \sigma^{2k}$, điều chỉ có ý nghĩa ở những bước đầu.

## Đếm số bước

Cần bao nhiêu bước để đưa cận xuống dưới một sai số cho phép $\varepsilon$?

::: proposition prop:cgm-steps (Số bước cho một sai số cho phép)
Nếu $k \ge \tfrac12 (\sqrt{\kappa} + 1) \ln(2 / \varepsilon)$ thì $2 \sigma^{k} \le \varepsilon$.
:::

::: proof
Viết $\sigma = 1 - t$ với $t = 2/(\sqrt{\kappa} + 1)$. Vì $\ln(1 - t) \le -t$, ta được $\sigma^{k} \le e^{-k t} \le \varepsilon / 2$.
:::

::: lean prop:cgm-steps
:::

Với $\kappa = 100$ và $\varepsilon = 10^{-6}$, ta có $\sigma = 9/11$ và quy tắc đòi 80 bước. Bản thân cận $2\sigma^{k}$ đã nằm dưới $10^{-6}$ từ bước 73, vì $\ln(11/9) = 0.2007$ lớn hơn $t = 2/11$. Quy tắc này đơn giản và an toàn, và thông điệp của nó là số bước tăng như $\sqrt{\kappa}$.

::: algorithm alg:cgm-chebyshev-bound (Cận Chebyshev và số bước)
1. $\sigma \leftarrow (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$, $\ s \leftarrow \sigma^{k}$
2. cận $\leftarrow 2 s / (1 + s^{2})$
3. số bước $\leftarrow \lceil \tfrac12 (\sqrt{\kappa} + 1) \ln(2/\varepsilon) \rceil$
:::

Các hàm Go `ChebyshevBound` và `Steps` tính các đại lượng này, và `BoundSteps` tìm $k$ đầu tiên với $2\sigma^{k} \le \varepsilon$. Phương pháp đường dốc nhất giảm chuẩn năng lượng theo thừa số $(\kappa - 1)/(\kappa + 1)$ mỗi bước trong trường hợp xấu nhất (@sec:itm-descent), nên số bước của nó tăng như $\kappa$. @fig:cgm-rate so sánh hai phương pháp.

::: figure fig:cgm-rate {fig=c3-cgm-rate width=0.85}
(a) Các tốc độ $\sigma$ của CG và $(\kappa - 1)/(\kappa + 1)$ của phương pháp đường dốc nhất theo $\kappa$. (b) Số bước để đạt $10^{-6}$ cho bởi @prop:cgm-steps với CG và cho bởi cận với phương pháp đường dốc nhất: 80 với CG và 691 với phương pháp đường dốc nhất khi $\kappa = 100$, và 733 và 69078 khi $\kappa = 10^{4}$.
:::

## Đa thức Chebyshev trong N3 {#sec:cgm-link-n3 link=N3}

Mục này nối bài toán min-max với lý thuyết xấp xỉ của N3. Viết $p(x) = 1 - x q(x)$ với $q$ bậc nhỏ hơn $k$. Khi đó $E_k(a, b)$ là khoảng cách theo chuẩn đều trên $[a, b]$ từ hằng số 1 đến không gian các hàm $x q(x)$. Không gian này có số chiều $k$, và một hàm khác không trong nó có nhiều nhất $k - 1$ không điểm trong $[a, b]$, vì $a > 0$. N3 chứng minh định lý dao động đều Chebyshev cho đa thức (@thm:sw-equioscillation). Cùng đặc trưng đó, với $k + 1$ điểm, đúng cho mọi không gian số chiều $k$ mà các hàm khác không của nó có nhiều nhất $k - 1$ không điểm trong khoảng, và không gian này là một không gian như vậy. Theo @prop:sw-chebyshev-minimal, $T_k / 2^{k - 1}$ là đa thức monic bậc $k$ có chuẩn đều nhỏ nhất trên $[-1, 1]$; ở đây phép chuẩn hóa lại được đặt tại $\gamma$. Tốc độ cấp số nhân $\sigma^{k}$ đến từ tính giải tích của $1/x$ gần $[a, b]$.

::: check chk:cgm-chebyshev
1. Tìm các điểm xen kẽ của $p^{*}_2$ với $[a, b] = [1, 9]$, và giá trị $M$.
2. Vì sao bước 2 của chứng minh cần $0 < a$?
3. Chứng minh rằng $T_k(\gamma) \ge \tfrac12 \sigma^{-k}$.
:::
