---
title: "Các nghiệm entropy của Kruzkov"
source: content/N9-partial-differential-equations/10-conservation-laws/04-pcs-entropy.md
source_hash: "2511a498"
translator: agent
reviewed_by: ""
---

Điều kiện @eq:pcs-down nói về các bước nhảy dọc theo những đường cong trơn. Ta cần một điều kiện có nghĩa với mọi hàm đo được bị chặn $u$. Điều kiện đó đến từ một hiệu ứng nhỏ mà luật bảo toàn bỏ qua.

## Nguồn gốc: một độ nhớt nhỏ

Các chất lỏng thực có ma sát, còn người lái xe nhìn về phía trước và phản ứng với sự thay đổi của mật độ. Số hạng đơn giản nhất thuộc loại này là $\varepsilon u_{xx}$ với một số $\varepsilon > 0$ nhỏ:
$$ u_t + f(u)_x = \varepsilon u_{xx} . $$ {#eq:pcs-viscous-law}
Đây là một phương trình nhiệt có thêm một số hạng, và các bước nhảy bị làm trơn ngay lập tức. Giả sử $u^\varepsilon$ là một nghiệm lớp $C^2$ với $t > 0$, rằng $|u^\varepsilon| \le B$ với mọi $\varepsilon$, và rằng $u^\varepsilon \to u$ hầu khắp nơi khi $\varepsilon \to 0$.

Cho $\eta \in C^2(\mathbb{R})$ lồi, và cho $q$ là một hàm với $q' = \eta'f'$. Ta nhân @eq:pcs-viscous-law với $\eta'(u^\varepsilon)$. Theo quy tắc dây chuyền,
$$ \eta(u^\varepsilon)_t + q(u^\varepsilon)_x = \varepsilon \eta(u^\varepsilon)_{xx} - \varepsilon \eta''(u^\varepsilon) (u^\varepsilon_x)^2 \le \varepsilon \eta(u^\varepsilon)_{xx} . $$ {#eq:pcs-entropy-viscous}
Ta không biết $\varepsilon (u^\varepsilon_x)^2$ có dần tới $0$ hay không, và tại một sóng xung kích thì không phải vậy. Nhưng ta biết dấu của nó. Nhân với một hàm thử $\psi \ge 0$ lớp $C^2$ trên $t > 0$ và lấy tích phân từng phần:
$$ \iint \big( \eta(u^\varepsilon)\psi_t + q(u^\varepsilon)\psi_x \big) \, dx \, dt \ge -\varepsilon \iint \eta(u^\varepsilon)\psi_{xx} \, dx \, dt . $$
Khi $\varepsilon \to 0$, vế phải dần tới $0$. Ở vế trái, định lý hội tụ bị trội cho tích phân ứng với $u$, nên tích phân này $\ge 0$. Một cặp $(\eta, q)$ với $\eta$ lồi và $q' = \eta'f'$ được gọi là một entropy và thông lượng của nó.

Kruzkov nhận thấy rằng các hàm $\eta(u) = |u - k|$ với các hằng số $k$ là đủ. Ở đây $\eta' = \operatorname{sgn}(u - k)$, với $\operatorname{sgn} 0 = 0$, và thông lượng là
$$ Q(u, k) = \operatorname{sgn}(u - k) \, \big( f(u) - f(k) \big) . $$ {#eq:pcs-kruzkov-flux}
Ta nhận được cặp này từ các cặp trơn. Đặt $\eta_\delta(u) = \sqrt{(u - k)^2 + \delta^2}$ và $q_\delta(u) = \int_k^u \eta_\delta'(w)f'(w) \, dw$. Khi $\delta \to 0$, ta có $\eta_\delta(u) \to |u - k|$ và $\eta_\delta'(w) \to \operatorname{sgn}(w - k)$. Vậy $q_\delta(u) \to Q(u, k)$ theo định lý hội tụ bị trội, vì $|\eta_\delta'| \le 1$.

::: definition def:pcs-entropy-solution (Nghiệm entropy)
Cho $f \in C^1(\mathbb{R})$, và cho $g$ bị chặn và đo được trên $\mathbb{R}$. Một hàm đo được bị chặn $u$ trên $\mathbb{R} \times (0, \infty)$ là một **nghiệm entropy** của @eq:pcs-law nếu

1. với mỗi $k \in \mathbb{R}$ và mỗi hàm thử $\psi \ge 0$ trên $\mathbb{R} \times (0, \infty)$
$$ \iint \big( |u - k| \, \psi_t + Q(u, k) \, \psi_x \big) \, dx \, dt \ge 0 ; $$ {#eq:pcs-entropy}
2. với mỗi $R > 0$, $\int_{-R}^R |u(x, t) - g(x)| \, dx \to 0$ khi $t \to 0$ với hầu hết $t$.
:::

::: lean def:pcs-entropy-solution
:::

Phần 2 nói dữ kiện được nhận theo nghĩa nào. Phần 1 chứa phương trình. Nếu $|u| \le B$ và $k = B$ thì $|u - k| = B - u$ và $Q(u, k) = f(B) - f(u)$. Các hằng số cho tích phân bằng $0$, và @eq:pcs-entropy trở thành $\iint (u\psi_t + f(u)\psi_x) \le 0$. Với $k = -B$, ta được $\ge 0$. Vậy đẳng thức đúng với $\psi \ge 0$. Mỗi hàm thử là hiệu của hai hàm như vậy: nếu $0 \le \omega \in C^1$ có giá compact và $\omega \ge |\psi|$ thì $\psi = (\psi + \omega) - \omega$. Theo @lem:pcs-start, mọi nghiệm entropy đều là một nghiệm tích phân.

Các hằng số là nghiệm entropy, theo phép lấy tích phân từng phần. Hai công thức ngắn sẽ có ích. Với $\max$ và $\min$ của hai số,
$$ |u - k| = \max(u, k) - \min(u, k) , \qquad Q(u, k) = f(\max(u, k)) - f(\min(u, k)) . $$ {#eq:pcs-max-min}
Đặc biệt, $Q$ đối xứng. Nếu $|u|, |k| \le B$ thì $|Q(u, k)| \le M|u - k|$ với số $M$ của @eq:pcs-speed-bound, và $Q$ Lipschitz với hằng số $M$ theo từng biến.

## Những bước nhảy nào là nghiệm entropy

::: proposition prop:pcs-entropy-jump (Các bước nhảy trong một nghiệm entropy) {lean="none: needs the divergence theorem on the two sides of a C1 curve in the plane, which Mathlib does not have"}
Cho $f \in C^1(\mathbb{R})$, và cho $u$ có một bước nhảy dọc theo đường cong $x = \sigma(t)$ trong $D$. Khi đó @eq:pcs-entropy đúng với mọi $k$ và mọi hàm thử $\psi \ge 0$ trên $D$ khi và chỉ khi hai điều kiện đúng tại mỗi điểm của đường cong trong $D$. Điều kiện thứ nhất là điều kiện Rankine-Hugoniot. Điều kiện thứ hai là, với mọi $k$ nằm giữa $u_-$ và $u_+$,
$$ f(k) \le f(u_-) + \sigma'(k - u_-) \ \text{ nếu } u_- > u_+ , \qquad f(k) \ge f(u_-) + \sigma'(k - u_-) \ \text{ nếu } u_- < u_+ . $$ {#eq:pcs-chord}
:::

Nói bằng lời: với một bước nhảy đi xuống, đồ thị của $f$ nằm dưới dây cung nối hai giá trị, và với một bước nhảy đi lên, đồ thị nằm trên dây cung. Với một thông lượng $f$ tổng quát, đây là điều kiện entropy, và một bước nhảy thỏa mãn nó là một sóng xung kích.

::: proof
Trong $D_-$ và $D_+$, hàm $u$ là một nghiệm lớp $C^1$, nên ở đó $\eta_\delta(u)_t + q_\delta(u)_x = 0$. Chứng minh của @thm:pcs-rankine-hugoniot chỉ dùng việc $u$ và $f(u)$ thuộc lớp $C^1$ ngoài đường cong với $u_t + f(u)_x = 0$. Nó vẫn đúng khi thay chúng bằng $\eta_\delta(u)$ và $q_\delta(u)$. Khi đó cho $\delta \to 0$, định lý hội tụ bị trội cho
$$ \iint \big( |u - k| \, \psi_t + Q(u, k) \, \psi_x \big) \, dx \, dt = \int_I E_k(t) \, \psi(\sigma(t), t) \, dt , $$
$$ E_k = Q(u_-, k) - Q(u_+, k) - \sigma' \big( |u_- - k| - |u_+ - k| \big) . $$
Ở đây $E_k$ liên tục theo $t$. Vậy bất đẳng thức đúng với mọi $\psi \ge 0$ khi và chỉ khi $E_k \ge 0$ tại mỗi điểm của đường cong.

Đặt $\ell(k) = f(k) - \sigma'k$. Nếu $k$ không nhỏ hơn cả $u_-$ lẫn $u_+$ thì $E_k = \ell(u_+) - \ell(u_-)$. Nếu $k$ không lớn hơn cả hai thì $E_k = \ell(u_-) - \ell(u_+)$. Vậy các giá trị $k$ này cùng nhau cho $\ell(u_-) = \ell(u_+)$, chính là điều kiện Rankine-Hugoniot. Giả sử điều kiện này đúng. Với $u_+ < k < u_-$, ta được $E_k = \ell(u_-) + \ell(u_+) - 2\ell(k) = 2(\ell(u_-) - \ell(k))$, và $E_k \ge 0$ là phần thứ nhất của @eq:pcs-chord. Với $u_- < k < u_+$, mọi dấu đổi ngược, và ta được phần thứ hai.
:::

Với $f$ lồi ngặt, đồ thị nằm dưới mọi dây cung. Vậy một bước nhảy đi xuống được phép, còn một bước nhảy đi lên thì không. Đây chính là @eq:pcs-down. Với $f$ lõm ngặt thì ngược lại, đúng như ta mong đợi cho giao thông. Với $f(u) = u^3$ và các bước nhảy giữa $-1$ và $1$, không bước nhảy nào được phép, vì đồ thị cắt dây cung (@exr:pcs-cubic).

::: example ex:pcs-entropy-loss (Điều gì bị mất tại một sóng xung kích)
Cho $u = 1$ khi $x < \frac t2$ và $u = 0$ khi $x > \frac t2$, với $f(u) = \frac12 u^2$. Với $0 < k < 1$, ta được $E_k = \frac12 (1 - k^2) - \frac12 k^2 - \frac12 (1 - 2k) = k(1 - k) > 0$. Lượng $|u - k|$ trong một khoảng quanh sóng xung kích tăng chậm hơn mức mà thông lượng qua hai đầu mút dự đoán, chậm hơn $k(1 - k)$ trên mỗi đơn vị thời gian. Với bước nhảy đi lên, mọi dấu đổi ngược, và luật bảo toàn sẽ phải tạo ra lượng này.
:::

::: check chk:pcs-entropy
1. Tính $Q(u, k)$ với $f(u) = \frac12 u^2$ và $k = 0$.
2. Với $f(u) = bu$, những nghiệm tích phân nào là nghiệm entropy? Dùng @prop:pfo-integrated.
3. Dùng @eq:pcs-chord để chứng minh rằng một bước nhảy từ $0$ lên $1$ được phép với $f(u) = u(1 - u)$. Tốc độ của nó là bao nhiêu?
:::
