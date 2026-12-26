---
title: "Một cận cho các nghiệm"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/02-dsun-effective.md
source_hash: "1df55e2b"
translator: agent
reviewed_by: ""
---

Ta chặn mọi nghiệm của một phương trình Thue bằng một số mà ta tính được. Công cụ là định lý về các phần tử khả nghịch của T2 và một cận dưới cho dạng tuyến tính của các lôgarit từ Mục 6.6.

## Một dạng monic và trường của nó

Cho $F$ là một dạng bất khả quy bậc $n \geq 3$ có hệ số nguyên và hệ số cao nhất $a_0$. Dạng $G(X, y) = a_0^{n-1}F(X/a_0, y)$ có hệ số nguyên và hệ số cao nhất $1$, và $F(x, y) = m$ cho $G(a_0x, y) = a_0^{n-1}m$. Vậy ta có thể giả sử $F$ là monic. Khi đó $F(t, 1)$ có một nghiệm $\theta$ là số nguyên đại số. Đặt $K = \mathbb{Q}(\theta)$, với các phép nhúng $\sigma_1, \dots, \sigma_n$ và $\theta_l = \sigma_l(\theta)$. Với các số nguyên $x, y$, đặt $\beta = x - \theta y$ và $\beta_l = \sigma_l(\beta) = x - \theta_ly$. Khi đó $\operatorname{N}(\beta) = \beta_1\cdots\beta_n = F(x, y)$, nên một nghiệm cho một số nguyên đại số $\beta$ có chuẩn $m$ và không có các hạng tử $\theta^2, \dots, \theta^{n-1}$.

Theo @prop:unth-norm-equation, các phần tử có chuẩn $m$ chia thành hữu hạn lớp theo môđun các phần tử khả nghịch có chuẩn $1$. Theo @thm:unth-dirichlet, các phần tử khả nghịch là $\zeta\varepsilon_1^{b_1}\cdots\varepsilon_r^{b_r}$ với một căn của đơn vị $\zeta$, một hệ phần tử khả nghịch cơ bản cố định và $r = r_1 + r_2 - 1$. Do đó có một tập hữu hạn $M$ các phần tử có chuẩn $\pm m$ sao cho mọi $\beta$ có chuẩn $m$ là
$$ \beta = \mu\,\varepsilon_1^{b_1}\cdots\varepsilon_r^{b_r}, \qquad \mu \in M,\ b_1, \dots, b_r \in \mathbb{Z} . $$ {#eq:dsun-beta-units}
Căn của đơn vị được gộp vào $\mu$. Tập hữu hạn này và các phần tử khả nghịch có thể tính được (T2, Chương 7).

## Đồng nhất thức Siegel

Với ba chỉ số khác nhau $i, j, k$, ta có
$$ (\theta_i - \theta_k)\beta_j - (\theta_i - \theta_j)\beta_k = (\theta_j - \theta_k)\beta_i , $$ {#eq:dsun-siegel-identity}
như ta thấy khi khai triển. Nếu $\beta_i$ rất nhỏ thì vế trái gần bằng $0$, và thương $\beta_j/\beta_k$ gần bằng số cố định $(\theta_i - \theta_j)/(\theta_i - \theta_k)$. Lôgarit của thương này là một dạng tuyến tính của các lôgarit.

::: proposition prop:dsun-to-logarithms (Từ một nghiệm lớn đến một dạng tuyến tính nhỏ) {lean="none: Mathlib has the unit theorem but no linear forms in logarithms"}
Cho $F$ là một dạng monic bất khả quy bậc $n \geq 3$, và $m \neq 0$. Có các số tính được $Y_0 \geq 3$, $c_2, c_3 > 0$ và một tập hữu hạn $A$ các số đại số với tính chất sau. Với mọi nghiệm có $\lvert y\rvert \geq Y_0$, có các chỉ số khác nhau $i, j, k$, một số $\alpha_0 \in A$ và các số nguyên $b_1, \dots, b_{r+1}$ với $\max_l\lvert b_l\rvert \leq c_3\log\lvert y\rvert$ sao cho dạng tuyến tính
$$ \Lambda = \log\alpha_0 + b_1\log\alpha_1 + \dots + b_r\log\alpha_r + b_{r+1}\log(-1), \qquad \alpha_l = \frac{\sigma_j(\varepsilon_l)}{\sigma_k(\varepsilon_l)}, $$ {#eq:dsun-linear-form}
với các lôgarit chính, thỏa mãn $0 < \lvert\Lambda\rvert \leq c_2\lvert y\rvert^{-n}$.
:::

Kế hoạch chứng minh:

1. Một thừa số $\beta_i$ có độ lớn $\lvert y\rvert^{1-n}$, và mọi thừa số khác có độ lớn khoảng $\lvert y\rvert$.
2. Vậy mọi $\log\lvert\beta_l\rvert$ là $O(\log\lvert y\rvert)$, và ma trận của số điều chỉnh chặn các $b_l$.
3. Đồng nhất thức Siegel cho một số $\Gamma \neq 0$ có độ lớn $\lvert y\rvert^{-n}$ với $1 + \Gamma = \alpha_0\alpha_1^{b_1}\cdots\alpha_r^{b_r}$.
4. Ta có $\Lambda = \log(1 + \Gamma)$, và $b_{r+1}$ đếm các bội của $2\pi i$.

::: proof
Đặt $\gamma = \min_{l\neq l'}\lvert\theta_l - \theta_{l'}\rvert$ và $M_0 = \lvert m\rvert^{1/n}$.

*Độ lớn.* Cho $\lvert y\rvert \geq 2M_0/\gamma$, và cho $i$ là một chỉ số có $\lvert\beta_i\rvert$ nhỏ nhất. Như trong chứng minh của @thm:dsun-thue, $\lvert\beta_l\rvert \geq \gamma\lvert y\rvert/2$ với $l \neq i$, và $\lvert\beta_i\rvert \leq c_1\lvert y\rvert^{1-n}$ theo @eq:dsun-small-factor. Ta cũng có $\lvert\beta_l\rvert \leq c_5\lvert y\rvert$ với mọi $l$, trong đó $c_5 = M_0 + 2\max_l\lvert\theta_l\rvert$, và do đó $\lvert\beta_i\rvert \geq \lvert m\rvert(c_5\lvert y\rvert)^{1-n}$. Vậy $\bigl\lvert\log\lvert\beta_l\rvert\bigr\rvert \leq c_6\log\lvert y\rvert$ với mọi $l$, khi $\lvert y\rvert$ đủ lớn.

*Các số mũ.* Theo @eq:dsun-beta-units, $\operatorname{Log}_K(\beta) - \operatorname{Log}_K(\mu) = \sum_lb_l\operatorname{Log}_K(\varepsilon_l)$ (@def:unth-log). Ma trận cỡ $r \times r$ của $r$ tọa độ đầu của các $\operatorname{Log}_K(\varepsilon_l)$ có định thức $\pm R_K \neq 0$ (@def:unth-regulator). Nghịch đảo của nó chặn các $b_l$ bằng các lôgarit của các liên hợp của $\beta$ và của hữu hạn số $\mu$. Vậy $\max_{l\leq r}\lvert b_l\rvert \leq c_7\log\lvert y\rvert$ khi $\lvert y\rvert$ lớn.

*Số nhỏ.* Chọn $j \neq k$ khác $i$. Chia @eq:dsun-siegel-identity cho $(\theta_i - \theta_j)\beta_k$, ta được
$$ \Gamma = \frac{(\theta_i - \theta_k)\beta_j}{(\theta_i - \theta_j)\beta_k} - 1 = \frac{(\theta_j - \theta_k)\beta_i}{(\theta_i - \theta_j)\beta_k} . $$ {#eq:dsun-gamma}
Vế phải khác $0$, vì $\beta_i \neq 0$, và giá trị tuyệt đối của nó không quá $c_8\lvert y\rvert^{-n}$ với một $c_8$ tính được. Theo @eq:dsun-beta-units, vế trái là $\alpha_0\alpha_1^{b_1}\cdots\alpha_r^{b_r} - 1$, trong đó $\alpha_0 = \frac{(\theta_i - \theta_k)\sigma_j(\mu)}{(\theta_i - \theta_j)\sigma_k(\mu)}$ chạy trên một tập hữu hạn $A$.

*Lôgarit.* Cho $\lvert y\rvert$ lớn đến mức $\lvert\Gamma\rvert \leq \frac12$. Đặt $\Lambda = \log(1 + \Gamma)$ với nhánh chính. Khi đó $\lvert\Lambda\rvert \leq \sum_{s\geq1}\lvert\Gamma\rvert^s/s \leq 2\lvert\Gamma\rvert$, và $\Lambda \neq 0$ vì $1 + \Gamma \neq 1$. Hiệu $\Lambda - \log\alpha_0 - \sum_lb_l\log\alpha_l$ là $2\pi i$ nhân với một số nguyên $t$. Mỗi phần ảo trong đó có giá trị tuyệt đối không quá $\pi$, nên $2\pi\lvert t\rvert \leq \pi(2 + rc_7\log\lvert y\rvert)$. Với $\log(-1) = \pi i$, ta đặt $b_{r+1} = 2t$. Vậy $\lvert b_{r+1}\rvert \leq 2 + rc_7\log\lvert y\rvert$, và mọi khẳng định đều đúng với $c_2 = 2c_8$ và một $c_3$ thích hợp.
:::

Khi mọi $\theta_l$ là số thực, ta làm việc với các giá trị tuyệt đối, và hạng tử $\log(-1)$ biến mất.

## Cận

::: theorem thm:dsun-effective (Một cận hữu hiệu, từ cận được phát biểu của Mục 6.6) {lean="none: rests on a lower bound for linear forms in logarithms that Mathlib does not have"}
Giả sử @thm:dbak-baker-wustholz. Cho $F$ là một dạng hai biến bất khả quy bậc $n \geq 3$ có hệ số nguyên, và cho $m \neq 0$. Có một số $Y$, tính được từ $F$ và $m$, sao cho mọi nghiệm nguyên của $F(x, y) = m$ có $\max(\lvert x\rvert, \lvert y\rvert) \leq Y$.
:::

::: proof
Ta có thể giả sử $F$ là monic. Cho $(x, y)$ là một nghiệm với $\lvert y\rvert \geq Y_0$, và lấy $\Lambda$ từ @prop:dsun-to-logarithms. Bỏ các hạng tử có $\alpha_l = 1$ hoặc $b_l = 0$. Các số còn lại nằm trong trường phân rã của $F(t, 1)$, có bậc $d \leq n!$, và có nhiều nhất $r + 2 \leq n + 1$ số. Mọi hệ số có giá trị tuyệt đối không quá $B = \max(3, c_3\log\lvert y\rvert)$. Vì $\Lambda \neq 0$, @thm:dbak-baker-wustholz cho một $C$ tính được với $\log\lvert\Lambda\rvert > -C\log B$. Do đó $n\log\lvert y\rvert < \log c_2 + C\log\max(3, c_3\log\lvert y\rvert)$. Vế phải tăng như $\log\log\lvert y\rvert$, nên $\lvert y\rvert$ bị chặn bởi một số tính được, và cùng với nó là $\lvert x\rvert \leq \lvert m\rvert^{1/n} + \max_l\lvert\theta_l\rvert\lvert y\rvert$.
:::

Định lý này là của Baker năm 1968 [@baker1968b]. Nghiệm chưa biết chỉ đi vào dạng tuyến tính qua các số mũ $b_l$, và cận dưới $e^{-C\log B}$ thắng cận trên, vốn có dạng $e^{-cB}$. Cận này khổng lồ, nhưng phép rút gọn của Mục 6.7 làm nó giảm xuống.

## Một số mũ nhỏ hơn bậc

Cận $Y$ trong chứng minh tăng nhanh hơn mọi lũy thừa cố định của $\lvert m\rvert$. Feldman làm chặt hơn các cận cho dạng tuyến tính, và nhờ đó một lũy thừa của $\lvert m\rvert$ là đủ [@feldman1971].

::: theorem thm:dsun-feldman (Feldman, phát biểu mà không chứng minh) {lean="none: rests on a sharper lower bound for linear forms in logarithms that Mathlib does not have"}
Cho $F$ là một dạng hai biến bất khả quy bậc $n \geq 3$ có hệ số nguyên. Có các số tính được $c, A > 0$, chỉ phụ thuộc vào $F$, sao cho với mọi số nguyên $m \neq 0$, mọi nghiệm của $F(x, y) = m$ có $\max(\lvert x\rvert, \lvert y\rvert) \leq c\lvert m\rvert^A$.
:::

::: corollary cor:dsun-effective-liouville (Số mũ của Feldman) {lean="none: rests on the stated theorem of Feldman"}
Giả sử @thm:dsun-feldman. Cho $\alpha$ là một số đại số thực có bậc $n \geq 3$. Có các số tính được $c > 0$ và $\kappa < n$, phụ thuộc vào $\alpha$, sao cho $\lvert\alpha - p/q\rvert > c/q^\kappa$ với mọi số nguyên $p$ và $q \geq 1$.
:::

::: proof
Gọi $F(x, y) = a_0(x - \alpha_1y)\cdots(x - \alpha_ny)$ là đa thức tối tiểu của $\alpha = \alpha_1$ được làm thuần nhất, với các hệ số nguyên có ước chung lớn nhất bằng một. Gọi $C$ và $A$ là các số $c$ và $A$ của @thm:dsun-feldman, và đặt $E = \lvert\alpha - p/q\rvert$. Nếu $E \geq 1$ thì khẳng định đúng với mọi $c < 1$. Cho $E < 1$. Khi đó số nguyên $m = F(p, q)$ khác $0$, và $\lvert m\rvert \leq c'q^nE$ với $c' = \lvert a_0\rvert\prod_{l\geq2}(\lvert\alpha\rvert + 1 + \lvert\alpha_l\rvert)$. Vì $(p, q)$ là một nghiệm của $F(x, y) = m$, định lý cho $q \leq C\lvert m\rvert^A \leq C(c'q^nE)^A$. Vậy $E \geq C^{-1/A}c'^{-1}q^{1/A-n}$, và có thể lấy $\kappa = n - \frac1A$.
:::

Số mũ $\kappa$ chỉ nhỏ hơn $n$ một chút. Trong các tài liệu đã qua phản biện mà ta biết, không có hằng số tính được nào cho các số mũ của Thue hay của Roth với một số đại số tổng quát có bậc $n \geq 3$. Tính đến ngày 2026-12-25, một bản thảo ngày 11 tháng 12 năm 2026 tuyên bố có một dạng hữu hiệu của giả thuyết Vojta [@openai2026al]. Bản thảo này chưa qua phản biện. Theo nhận xét của riêng ta, một bất đẳng thức như vậy trên đường thẳng, với các liên hợp của $\alpha$ là các điểm được đánh dấu, sẽ cho một hằng số tính được trong định lý Roth. Với $\sqrt[3]2$, Mục 10.4 cho nhiều hơn hẳn.

::: check chk:dsun-effective
1. Kiểm tra @eq:dsun-siegel-identity với $n = 3$ bằng cách khai triển cả hai vế.
2. Trong chứng minh của @prop:dsun-to-logarithms, vì sao $\Gamma$ không thể là $0$?
3. Nếu cận của @thm:dsun-feldman đúng với $A = 100$ cho $F = x^3 - 2y^3$, thì @cor:dsun-effective-liouville cho số mũ nào?
:::
