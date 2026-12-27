---
title: "Bất đẳng thức Harnack"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/04-edg-harnack.md
source_hash: "d66b87fb"
translator: agent
reviewed_by: ""
---

Với các hàm điều hòa $u \ge 0$, N9 đã chứng minh rằng thương của giá trị lớn nhất và giá trị nhỏ nhất trong một tập compact bị chặn (@thm:plp-harnack). Chứng minh đó dùng tính chất giá trị trung bình. Moser tìm ra một chứng minh chỉ dùng các hàm thử, và vì thế nó đúng với mọi hệ số. Trong mục này vế phải là $0$, và $\chi = \frac{n}{n - 2}$ khi $n \ge 3$. Khi $n = 2$, lấy $\chi > 1$ là một số bất kỳ, và các hằng số có thể phụ thuộc vào nó.

## Mọi lũy thừa cùng một lúc

Cho $u \ge \varepsilon > 0$. Các trung bình $m_p(u, B)$ có nghĩa với mọi $p \ne 0$ nếu ta đọc @eq:edg-mean cả với $p$ âm. Chúng tăng từ $\inf_B u$ tại $p = -\infty$ tới $\sup_B u$ tại $p = \infty$. Bất đẳng thức Harnack nói rằng hai đầu so sánh được với nhau. Ta đi từ đầu này sang đầu kia (@fig:edg-powers).

::: figure fig:edg-powers {fig=n11-edg-powers width=0.85}
Trung bình $m_p(u, B)$ theo $p$, với các giá trị từ $1$ đến $16$ của một hàm dương. Thang của $p$ được nén lại để cả hai đầu đều nhìn thấy được. Các mũi tên cho thấy đường đi của chứng minh: phép lặp Moser từ $-p_0$ tới $-\infty$ và từ $p_0$ sang phải, và cầu nối giữa $-p_0$ và $p_0$, do @lem:ecz-exponential dựng nên.
:::

::: proposition prop:edg-moser (Lũy thừa của một hàm dương)
Cho $u \in H^1(B_R)$ với $u \ge \varepsilon$, trong đó $\varepsilon > 0$ nào đó. Các hằng số $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$, và phụ thuộc vào $p$ và $\bar p$ ở những chỗ có nói rõ.

1. Nếu $-\operatorname{div}(A \nabla u) \le 0$ và $p > 1$, thì $\sup_{B_{R/2}} u \le C \, m_p(u, B_R)$, trong đó $C$ còn phụ thuộc vào $p$.
2. Nếu $-\operatorname{div}(A \nabla u) \ge 0$ và $p > 0$, thì $\sup_{B_{R/2}} u^{-p} \le \frac{C}{|B_R|} \int_{B_R} u^{-p} \, dx$.
3. Nếu $-\operatorname{div}(A \nabla u) \ge 0$ và $0 < p < \bar p < \chi$, thì $m_{\bar p}(u, B_{R/2}) \le C \, m_p(u, B_R)$, trong đó $C$ còn phụ thuộc vào $p$ và $\bar p$.
:::

::: proof
Lấy $R = 1$.

*Năng lượng của một lũy thừa.* Cho $s \ne 0, 1$. Giả sử $s > 1$ trong phần 1 và $s < 1$ trong các phần 2 và 3. Hàm thử là $\eta^2 u^{s-1}$ với $\eta \in C_c^\infty(B_1)$, $0 \le \eta \le 1$. Nó hợp lệ, vì $u$ bị chặn dưới, và trong phần 1 thì $u$ bị chặn trên giá của $\eta$ theo @thm:edg-bounded. Ta được
$$ (s - 1) \int \eta^2 u^{s-2} A \nabla u \cdot \nabla u + 2 \int \eta \, u^{s-1} A \nabla u \cdot \nabla \eta \ \le 0 \ \text{ hoặc } \ge 0 . $$
Trong cả hai trường hợp, dấu của $s - 1$ là dấu cần có, và
$$ |s - 1| \, a_0 \int \eta^2 u^{s-2} |\nabla u|^2 \, dx \le 2 a_1 \int \eta \, u^{s-1} |\nabla u| |\nabla \eta| \, dx . $$
Theo bất đẳng thức Cauchy-Schwarz
$$ \int \eta^2 u^{s-2} |\nabla u|^2 \, dx \le \frac{4 a_1^2}{a_0^2 (s - 1)^2} \int u^s |\nabla \eta|^2 \, dx . $$ {#eq:edg-power}
Vì $\nabla u^{s/2} = \frac s2 u^{s/2 - 1} \nabla u$, hàm $\eta u^{s/2}$ có năng lượng không vượt quá $C \big( 1 + \frac{s^2}{(s-1)^2} \big) \int u^s |\nabla \eta|^2$.

*Một bước.* Cho $\frac12 \le \rho < r \le 1$, và lấy $\eta = 1$ trên $B_\rho$ với giá trong $B_r$ và $|\nabla \eta| \le \frac{C}{r - \rho}$. Khi đó @lem:edg-volume với số mũ $2\chi$ cho
$$ \Big( \int_{B_\rho} u^{s\chi} \, dx \Big)^{1/\chi} \le \frac{C}{(r - \rho)^2} \Big( 1 + \frac{s^2}{(s - 1)^2} \Big) \int_{B_r} u^s \, dx . $$ {#eq:edg-moser-step}
Số mũ $s$ đã trở thành số mũ lớn hơn $s \chi$, trong một hình cầu nhỏ hơn.

*Các phần 1 và 2.* Đặt $s_0 = p$ trong phần 1 và $s_0 = -p$ trong phần 2, và đặt $s_j = \chi^j s_0$. Khi đó $\frac{s_j}{s_j - 1}$ không vượt quá $\frac{p}{p-1}$ trong phần 1 và không vượt quá $1$ trong phần 2. Với $r_j = \frac12 + 2^{-j-1}$ và
$$ Y_j = \Big( \int_{B_{r_j}} u^{s_j} \, dx \Big)^{\chi^{-j}} \qquad \text{ta có} \qquad Y_{j+1} \le \big( C 4^j \big)^{\chi^{-j}} Y_j . $$
Các tổng của $\chi^{-j}$ và $j \chi^{-j}$ hội tụ, nên $Y_j \le C Y_0 = C \int_{B_1} u^{s_0} \, dx$ với mọi $j$. Đặt $g = u^{s_0}$ và lấy $T < \sup_{B_{1/2}} g$. Tập $\{ g > T \} \cap B_{1/2}$ có độ đo dương $\mu$, và $Y_j \ge \mu^{\chi^{-j}} T \to T$. Vậy $\sup_{B_{1/2}} g \le C Y_0$.

*Phần 3.* Chọn một số nguyên $l \ge 1$ với $s_0 = \chi^{-l} \bar p \le p$. Các số mũ $s_j = \chi^j s_0$ với $j < l$ không vượt quá $\frac{\bar p}{\chi} < 1$. Vậy $l$ bước với các bán kính nằm giữa $1$ và $\frac12$ dẫn từ $s_0$ tới $\bar p$, và $m_{s_0} \le m_p$.
:::

Đây là **phép lặp Moser**. Phần 1 với $p = 2$ lại cho cận của @thm:edg-bounded, nhưng chứng minh của ta đã dùng định lý đó để biết rằng $u$ bị chặn.

Phép lặp không thể đi từ số mũ âm sang số mũ dương: tại $s = 0$, lũy thừa là hằng số và không cho ta biết gì. Nhưng @eq:edg-power vẫn đúng khi $s = 0$. Nó trở thành một ước lượng cho lôgarit: nếu $u \ge \varepsilon$ và $-\operatorname{div}(A \nabla u) \ge 0$, thì
$$ \int \eta^2 \, |\nabla \log u|^2 \, dx \le \frac{4 a_1^2}{a_0^2} \int |\nabla \eta|^2 \, dx . $$ {#eq:edg-log}
Vế phải không chứa $u$.

::: example ex:edg-log (Một lôgarit)
Cho $n \ge 3$ và $u = |x|^{2-n}$, một hàm điều hòa ngoài $0$. Ở đây $w = \log u = -(n - 2) \log |x|$ và
$$ \int_{B_r} |\nabla w|^2 \, dx = (n - 2)^2 \int_{B_r} \frac{dx}{|x|^2} = (n - 2) \, n \omega_n \, r^{n-2} . $$
Đây đúng là độ lớn mà @eq:edg-log cho phép khi $\eta = 1$ trên $B_r$. Hàm $w$ không bị chặn, nhưng khoảng cách trung bình bình phương của nó tới một hằng số thì như nhau trong mọi hình cầu $B_r$, vì $w(rx)$ và $w(x)$ sai khác nhau một hằng số. Các hàm bị chặn $u_\varepsilon = (|x|^2 + \varepsilon^2)^{(2-n)/2}$ thỏa mãn $-\Delta u_\varepsilon = n (n - 2) \, \varepsilon^2 (|x|^2 + \varepsilon^2)^{-(n+2)/2} \ge 0$. Khi $\varepsilon \to 0$, cận dưới đúng của chúng trên $B_{1/2}$ vẫn bị chặn, còn $m_p(u_\varepsilon, B_{1/2})$ chỉ bị chặn khi $p < \frac{n}{n-2}$. Vậy phạm vi của $p$ trong định lý tiếp theo là tốt nhất.
:::

## Từ trung bình đến giá trị nhỏ nhất

::: theorem thm:edg-weak-harnack (Bất đẳng thức Harnack yếu)
Cho $u \in H^1(B_R)$ với $u \ge 0$ và $-\operatorname{div}(A \nabla u) \ge 0$ trong $B_R$, và cho $0 < p < \chi$ (khi $n = 2$: $0 < p < \infty$). Khi đó
$$ m_p(u, B_{R/2}) \le C \inf_{B_{R/2}} u , $$ {#eq:edg-weak-harnack}
trong đó $C$ chỉ phụ thuộc vào $n$, $a_0$, $a_1$ và $p$.
:::

::: proof
Ta có thể thay $u$ bằng $u + \varepsilon$ và cho $\varepsilon \to 0$ ở cuối. Vậy giả sử $u \ge \varepsilon > 0$, và đặt $w = \log u$.

*Cầu nối.* Đặt $\rho = \frac{R}{3\sqrt n}$, và gọi $Q_0$ là hình lập phương tâm $0$ với cạnh $2\rho$. Cho $Q \subset Q_0$ là một hình lập phương tâm $z$ với cạnh $l \le 2\rho$. Khi đó $Q \subset B_{\sqrt n \, l/2}(z)$ và $B_{\sqrt n \, l}(z) \subset B_{3 \sqrt n \rho} = B_R$. Ta dùng @eq:edg-log với $\eta = 1$ trên $Q$, có giá trong $B_{\sqrt n \, l}(z)$ và $|\nabla \eta| \le \frac Cl$. Cùng với @thm:esm-poincare-wirtinger, đổi tỉ lệ sang một hình lập phương cạnh $l$,
$$ \frac{1}{|Q|} \int_Q |w - w_Q| \, dx \le m_2(w - w_Q, Q) \le C l \, m_2(|\nabla w|, Q) \le M , $$
trong đó $M$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$. Vậy $w$ thỏa mãn giả thiết của @lem:ecz-exponential. Với $p_0 = c_n / (2M)$, bổ đề cho
$$ \frac{1}{|Q_0|} \int_{Q_0} u^{p_0} \, dx \cdot \frac{1}{|Q_0|} \int_{Q_0} u^{-p_0} \, dx \le 9 . $$ {#eq:edg-bridge}

*Đường đi.* Ta có $B_\rho \subset Q_0$, nên @eq:edg-bridge đúng cho $B_\rho$ với một hằng số lớn hơn. Theo phần 2 của @prop:edg-moser trong $B_\rho$
$$ m_{p_0}(u, B_\rho)^{p_0} \le C \Big( \frac{1}{|B_\rho|} \int_{B_\rho} u^{-p_0} \, dx \Big)^{-1} \le C \inf_{B_{\rho/2}} u^{p_0} . $$
Phần 3 cho $m_p(u, B_{\rho/2}) \le C \, m_{p_0}(u, B_\rho)$ nếu $p > p_0$. (Khi $n = 2$, chọn $\chi > p$.) Với $p \le p_0$, điều này suy ra từ bất đẳng thức Hölder. Vậy @eq:edg-weak-harnack đúng khi thay $B_{R/2}$ bằng $B_{\kappa R}$ ở cả hai vế, trong đó $\kappa = \frac{1}{6 \sqrt n}$.

*Hình cầu lớn hơn.* Với $x \in B_{R/2}$, đặt $D(x) = B_{\kappa R/2}(x)$. Ta áp dụng kết quả cho $B_{R/2}(x) \subset B_R$: trung bình của $u^p$ trên $D(x)$ không vượt quá $C \inf_{D(x)} u^p$. Nếu $|x - y| \le \frac{\kappa R}{2}$, thì $D(x) \cap D(y)$ chứa một hình cầu bán kính $\frac{\kappa R}{4}$. Vậy trung bình trên $D(x) \cap D(y)$ không vượt quá $C$ lần trung bình trên $D(y)$, và
$$ \inf_{D(x)} u^p \le C \inf_{D(y)} u^p . $$
Ta nối hai điểm bất kỳ của $B_{R/2}$ bằng một dãy điểm liên tiếp gồm không quá $\frac2\kappa + 1$ bước. Vậy bất đẳng thức này đúng với mọi $x, y \in B_{R/2}$ với một $C$ lớn hơn. Phủ $B_{R/2}$ bằng các tập $D(x_i)$, với số tập chỉ phụ thuộc vào $n$. Tích phân của $u^p$ trên $B_{R/2}$ không vượt quá $C R^n \inf_{D(y)} u^p$ với mỗi $y \in B_{R/2}$, và đây là điều phải chứng minh.
:::

**Bất đẳng thức Harnack yếu** nói rằng nếu một nghiệm trên có giá trị lớn trên một tập không quá nhỏ, thì nó lớn ở mọi nơi. Đây là một nguyên lý cực đại mạnh ở dạng định lượng. Hãy so sánh nó với @lem:edg-oscillation: ở đó $1 - w$ là một nghiệm trên, và nó ít nhất là $1$ trên một phần của hình cầu.

::: theorem thm:edg-harnack (Bất đẳng thức Harnack cho nghiệm yếu)
Cho $U$ mở và liên thông, và cho $K \subset U$ compact và khác rỗng. Có một hằng số $C$ chỉ phụ thuộc vào $n$, $a_0$, $a_1$, $U$ và $K$ với
$$ \max_K u \le C \min_K u $$ {#eq:edg-harnack}
với mỗi nghiệm yếu $u \in H^1(U)$ của $\operatorname{div}(A \nabla u) = 0$ trong $U$ mà $u \ge 0$. Khi $U = B_R$ và $K = \bar B_{R/2}$, hằng số chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.
:::

::: proof
Theo @thm:edg-holder, $u$ liên tục. Đặt $p = \frac{1 + \chi}{2}$, khi đó $1 < p < \chi$, và giả sử $B_{4r}(x) \subset U$. Áp dụng phần 1 của @prop:edg-moser cho $u + \varepsilon$, rồi @thm:edg-weak-harnack trong $B_{4r}(x)$, ta được
$$ \sup_{B_r(x)} u \le C \, m_p(u, B_{2r}(x)) \le C \inf_{B_{2r}(x)} u . $$ {#eq:edg-harnack-local}
Giả sử $|x - y| \le r$ và $B_{4r}(y) \subset U$. Khi đó $B_r(y) \subset B_{2r}(x)$, và do đó $\inf_{B_{2r}(x)} u \le \sup_{B_r(y)} u \le C \inf_{B_{2r}(y)} u$. Một tập compact liên thông trong $U$ chứa $K$ được phủ bởi hữu hạn hình cầu $B_r$ có cùng một bán kính $r$ với $B_{4r} \subset U$. Vậy hai điểm bất kỳ của $K$ được nối với nhau bằng một dãy điểm liên tiếp có số bước bị chặn, mỗi bước $\le r$. Khi $U = B_R$ và $K = \bar B_{R/2}$, lấy $r = \frac R8$ và các dãy điểm trên đoạn thẳng, với không quá $8$ bước.
:::

Đây là **bất đẳng thức Harnack cho nghiệm yếu**. Nó lại cho sự giảm dao độ trong @thm:edg-holder, khi không có vế phải. Gọi $\omega(R)$ là dao độ của $u$ trong $B_R$. Cả $\sup_{B_R} u - u$ lẫn $u - \inf_{B_R} u$ đều là các nghiệm không âm trong $B_R$. Ta áp dụng @eq:edg-harnack với $K = \bar B_{R/2}$ cho cả hai và cộng hai bất đẳng thức. Kết quả là
$$ \omega(R) + \omega(\tfrac R2) \le C \big( \omega(R) - \omega(\tfrac R2) \big) , \qquad \text{nên} \quad \omega(\tfrac R2) \le \frac{C - 1}{C + 1} \, \omega(R) . $$ {#eq:edg-harnack-decay}

::: corollary cor:edg-liouville (Định lý Liouville)
Cho $A$ thỏa mãn @eq:ewk-elliptic trên $\mathbb{R}^n$, và cho $u$ thuộc $H^1(B)$ với mỗi hình cầu $B$, với $\operatorname{div}(A \nabla u) = 0$ trong $\mathbb{R}^n$. Nếu $u$ bị chặn dưới, thì $u$ là hằng số.
:::

::: proof
Đặt $v = u - \inf u \ge 0$. Theo @thm:edg-harnack, $\sup_{B_{R/2}} v \le C \inf_{B_{R/2}} v$, và $C$ không phụ thuộc vào $R$. Vế phải tiến tới $0$ khi $R \to \infty$.
:::

::: pitfall pit:edg-harnack (Khoảng cách giữa hai hình cầu)
@eq:edg-harnack so sánh các giá trị trong $K$, và $K$ có khoảng cách dương tới $\partial U$. Hằng số phải tăng lên khi $K$ tới gần $\partial U$: hàm $u = x_1$ trong $(0, 1)^2$ là một nghiệm dương, và $\inf u = 0$. Dấu cũng quan trọng. Với $u = x_1$ trong $B_1$, không có hằng số nào dùng được.
:::

::: check chk:edg-harnack
1. Chứng minh của @prop:edg-moser cho phép $p = 1$ trong những phần nào?
2. Cho $u \ge 0$ là một nghiệm trên trong $B_R$ với $u \ge 1$ trên một nửa của $B_{R/2}$. Hãy chứng tỏ rằng $u \ge c$ trong $B_{R/2}$ với $c > 0$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.
3. Cho $u \ge 0$ là một nghiệm trong $B_R$ và $u(0) = 0$. Hàm $u$ là hàm nào?
4. Hãy tìm hằng số tốt nhất trong $\max_K u \le C \min_K u$ với $u'' = 0$, $u \ge 0$ trên $(-1, 1)$ và $K = [-\frac12, \frac12]$.
:::
