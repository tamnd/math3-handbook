---
title: "Chứng minh"
source: content/T8-diophantine-approximation/08-roth/07-drot-proof.md
source_hash: "2631ae88"
translator: agent
reviewed_by: ""
---

Bây giờ, chứng minh của @thm:drot-roth chỉ còn là chuyện chọn các số theo thứ tự nào (@fig:drot-plan). Mỗi lựa chọn có thể phụ thuộc vào các lựa chọn trước, và không bao giờ phụ thuộc vào các lựa chọn sau.

## Các lựa chọn

Theo @lem:drot-integer, ta có thể giả sử $\alpha$ là một số nguyên đại số thực bậc $n \geq 2$. Gọi $f$ là đa thức tối tiểu monic của nó, và đặt $c = 4(1 + H(f))$ và $C_1 = 16c\max(1, \lvert\alpha\rvert)$, như trong @prop:drot-polynomial và @prop:drot-index-at-fractions. Giả sử với một $\varepsilon > 0$ nào đó, bất đẳng thức @eq:drot-roth có vô hạn nghiệm. Khi giảm $\varepsilon$, mọi nghiệm vẫn là nghiệm, nên ta có thể giả sử $\varepsilon \leq 1$. Theo Mục 8.1, vô hạn nghiệm trong số đó là tối giản. Các mẫu số của chúng không bị chặn, vì với mỗi $q$ chỉ có hữu hạn $p$ thỏa mãn @eq:drot-roth.

1. *Các số nhỏ.* Đặt $\eta = \varepsilon/12$ và $\gamma = \frac12 - \eta - \frac{(1 + \eta)^2}{2 + \varepsilon}$. Khi đó $\gamma + \eta = \frac{\varepsilon - 4\eta - 2\eta^2}{2(2+\varepsilon)} = \frac{\varepsilon(\frac23 - \frac\varepsilon{72})}{2(2 + \varepsilon)} \geq \frac{47\varepsilon}{432}$ với $\varepsilon \leq 1$, nên $\gamma \geq \frac{47\varepsilon - 36\varepsilon}{432} = \frac{11\varepsilon}{432} > \frac\varepsilon{40}$.
2. *Số biến.* Cho $m$ là một số nguyên với $m > \log(2n)/\eta^2 = 144\log(2n)/\varepsilon^2$.
3. *Độ giảm của các bậc.* Đặt $\omega = (\varepsilon/400)^{2^{m-1}}$. Khi đó $\omega \leq 10^{-2^{m-1}}$, và $10\,\omega^{2^{1-m}} = \frac\varepsilon{40}$.
4. *Phân số thứ nhất.* Chọn một nghiệm tối giản $p_1/q_1$ với $q_1^\eta \geq C_1$ và $q_1^\omega \geq c^2$. Vì $c \geq 8$, ta cũng có $q_1^\omega \geq 64$.
5. *Các phân số khác.* Chọn các nghiệm tối giản $p_2/q_2, \dots, p_m/q_m$ sao cho $\log q_{h+1} \geq \frac2\omega\log q_h$ với $1 \leq h < m$. Đây là chỗ ta cần có vô hạn nghiệm.
6. *Các bậc.* Chọn một số nguyên $d_1$ với $\eta d_1\log q_1 \geq \log q_m$ và $\omega d_1\log q_1 \geq 2\log q_m$, và đặt $d_h = \lceil d_1\log q_1/\log q_h\rceil$ với $h = 1, \dots, m$.

Các bậc đến cuối cùng vì chúng phải cân bằng các mẫu số, như trong @eq:drot-balance và @fig:drot-degrees.

::: lemma lem:drot-degrees (Các bậc thỏa mãn yêu cầu) {lean="none: for this chapter only"}
Với các lựa chọn này và với $1 \leq h \leq m$, ta có
$$ q_1^{d_1} \leq q_h^{d_h} \leq q_1^{(1+\eta)d_1}, \qquad d_{h+1} \leq \omega d_h \ (h < m), \qquad d_1 + \dots + d_m \leq 2d_1 . $$
:::

::: proof
Từ $d_h \geq d_1\log q_1/\log q_h$, ta được $q_h^{d_h} \geq q_1^{d_1}$. Từ $d_h < d_1\log q_1/\log q_h + 1$, ta được $d_h\log q_h < d_1\log q_1 + \log q_h \leq d_1\log q_1 + \log q_m \leq (1 + \eta)d_1\log q_1$, theo điều kiện thứ nhất trên $d_1$. Tiếp theo, $d_h \geq d_1\log q_1/\log q_h \geq d_1\log q_1/\log q_m \geq 2/\omega$ theo điều kiện thứ hai, và theo bước 5
$$ d_{h+1} < \frac{d_1\log q_1}{\log q_{h+1}} + 1 \leq \frac\omega2\,\frac{d_1\log q_1}{\log q_h} + 1 \leq \frac\omega2d_h + \frac\omega2d_h = \omega d_h . $$
Khi đó $d_1 + \dots + d_m \leq d_1(1 + \omega + \omega^2 + \dots) \leq 2d_1$.
:::

## Hai cận

::: proof (Chứng minh của @thm:drot-roth)
*Đa thức.* Thực hiện các lựa chọn 1 đến 6. Áp dụng @prop:drot-polynomial với $\eta$ thay cho $\varepsilon$: ta có $0 < \eta < \frac12$ và $m > \log(2n)/\eta^2$. Mệnh đề cho $P \in \mathbb{Z}[x_1, \dots, x_m]$, $P \neq 0$, có bậc không quá $d_h$ theo $x_h$, với $H(P) \leq c^{d_1+\dots+d_m}$ và chỉ số ít nhất $(\frac12 - \eta)m$ tại $(\alpha, \dots, \alpha)$.

*Cận dưới của chỉ số.* Áp dụng @prop:drot-index-at-fractions với $t = (\frac12 - \eta)m$, với $\varepsilon$ và với $\eta$. Giả thiết 1 đúng vì các $p_h/q_h$ là nghiệm, giả thiết 2 đúng theo @lem:drot-degrees và bước 5, và giả thiết 3 đúng theo bước 4. Vậy chỉ số của $P$ tại $r = (p_1/q_1, \dots, p_m/q_m)$ ít nhất là
$$ \Bigl(\frac12 - \eta\Bigr)m - \frac{m(1 + \eta)^2}{2 + \varepsilon} = m\gamma > \frac{m\varepsilon}{40} \geq \frac\varepsilon{40} . $$

*Cận trên của chỉ số.* Áp dụng @thm:drot-roth-lemma. Giả thiết 1 đúng theo bước 3, và giả thiết 2 và 3 đúng theo @lem:drot-degrees và bước 4. Với giả thiết 4, $H(P) \leq c^{d_1+\dots+d_m} \leq (c^2)^{d_1} \leq q_1^{\omega d_1}$ theo @lem:drot-degrees và bước 4. Vậy chỉ số của $P$ tại $r$ không quá $10\,\omega^{2^{1-m}} = \frac\varepsilon{40}$.

Hai cận mâu thuẫn với nhau. Vậy @eq:drot-roth chỉ có hữu hạn nghiệm.
:::

@fig:drot-two-bounds cho thấy các số với $n = 3$ và $\varepsilon = 1$, và khi đó $m = 259$ là số nguyên nhỏ nhất của bước 2.

::: figure fig:drot-two-bounds {fig=t8-drot-two-bounds width=0.9}
Hai cận cho chỉ số của $P$ tại $r = (p_1/q_1, \dots, p_m/q_m)$, với $n = 3$, $\varepsilon = 1$ và $m = 259$, trên thang từ $0$ đến $m$. Chỉ số tại $(\alpha, \dots, \alpha)$ trừ đi phần mất của @prop:drot-index-at-fractions còn lại ít nhất $m\gamma = 6.59$. Cận $\frac\varepsilon{40}$ của bổ đề Roth nằm ở đầu bên trái, được phóng to trên thang dưới.
:::

::: pitfall pit:drot-order (Các bậc đến sau các phân số)
Các bậc không thể đến trước: ta không được chọn các nghiệm theo ý mình, nên chỉ có các bậc là có thể điều chỉnh cho khớp với @eq:drot-balance. Nhưng $m$ và $\omega$ phải đến trước các phân số, vì bước 5 dùng $\omega$. Thứ tự $\varepsilon$, $m$, $\omega$, $q_1, \dots, q_m$, $d_1, \dots, d_m$, $P$ là bắt buộc.
:::

## Chứng minh không cho điều gì

Nếu có một nghiệm với $q_1$ khổng lồ, chứng minh cần thêm $m - 1$ nghiệm ở xa hơn nó để có mâu thuẫn, và ta không biết chúng có tồn tại hay không. Vậy chứng minh không cho cận nào về độ lớn của các nghiệm của @eq:drot-roth: nó không [[effective-bound|hữu hiệu]], giống như chứng minh của định lý Thue trong Mục 7.7.

::: remark rem:drot-ineffective (Không có cận tính được)
Tính đến ngày 24 tháng 12 năm 2026, ta xét các tài liệu đã qua phản biện mà ta biết. Trong đó, không có số đại số $\alpha$ nào bậc ít nhất $3$ mà người ta biết một cận tính được cho các nghiệm của @eq:drot-roth với mọi $\varepsilon > 0$. Một bản thảo ngày 11 tháng 12 năm 2026 [@openai2026al], chưa qua phản biện, khẳng định một dạng hữu hiệu của giả thuyết Vojta trên các trường số. Đó là giả thuyết về độ cao với hàm đếm cắt cụt, và hằng số của dạng này là tính được. Trên đường thẳng với các liên hợp của $\alpha$ là các điểm đánh dấu, một bất đẳng thức như vậy sẽ cho một hằng số tính được trong định lý Roth. Hệ quả này là nhận xét của ta, không phải là một phát biểu trong tóm tắt của bản thảo.
:::

Nhưng chứng minh cho một cận về số nghiệm. Một cửa sổ $Q \leq q \leq Q^{2/\omega}$ có ít nghiệm, vì các nghiệm cách xa nhau (@lem:dsie-gap), và $m - 1$ cửa sổ loại này chứa mọi nghiệm với $q$ lớn (@exr:drot-window). Davenport và Roth làm cho điều này tường minh.

::: theorem thm:drot-davenport-roth (Davenport và Roth) {lean="none: rests on Roth's theorem, which is not in Mathlib"}
Cho $\alpha$ là một số đại số thực bậc $n \geq 2$, và cho $0 < \varepsilon \leq 1$. Số các phân số tối giản $p/q$ với $q \geq 1$ thỏa mãn @eq:drot-roth không quá một số tính được từ $\varepsilon$ và đa thức tối tiểu của $\alpha$.
:::

Ta không chứng minh định lý này [@davenportroth1955].

::: check chk:drot-proof
1. Tìm $m$ của bước 2 với $\alpha = \sqrt2$ và $\varepsilon = 1$.
2. Vì sao bước 5 cần $q_{h+1}$ đến từ một nghiệm, chứ không phải là một số nguyên lớn bất kỳ?
3. Bước nào của chứng minh sẽ thất bại nếu @eq:drot-roth chỉ có $m - 1$ nghiệm?
:::
