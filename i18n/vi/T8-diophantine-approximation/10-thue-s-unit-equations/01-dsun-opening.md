---
title: "Một đường cong có ít điểm dàn"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/01-dsun-opening.md
source_hash: "96fac32b"
translator: agent
reviewed_by: ""
---

Có bao nhiêu điểm với tọa độ nguyên nằm trên đường cong
$$ x^3 + x^2y - 2xy^2 - y^3 = 1 ? $$ {#eq:dsun-nine}
Một phép tìm trên hình vuông $\lvert x\rvert, \lvert y\rvert \leq 400$ cho chín điểm: $(1, 0)$, $(0, -1)$, $(-1, 1)$, $(-1, -1)$, $(2, -1)$, $(-1, 2)$, $(5, 4)$, $(4, -9)$ và $(-9, 5)$ (@fig:dsun-cubic). Một phép tìm không thể cho thấy rằng ở xa hơn không còn điểm nào nữa. Chương này chứng minh rằng chỉ có hữu hạn điểm, và cho một phương pháp tìm ra tất cả chúng.

::: figure fig:dsun-cubic {fig=t8-dsun-cubic width=0.85}
Đường cong @eq:dsun-nine với chín điểm dàn của nó và ba đường tiệm cận $x = \theta_iy$, trong đó $\theta_1 = 1.2470$, $\theta_2 = -0.4450$ và $\theta_3 = -1.8019$ là các nghiệm của $t^3 + t^2 - 2t - 1$.
:::

Vế trái của @eq:dsun-nine là $(x - \theta_1y)(x - \theta_2y)(x - \theta_3y)$. Các số $\theta_k = 2\cos(2\pi k/7)$ sinh ra trường bậc ba có biệt thức $49$ của T2 (@ex:unth-real-cubic). Ở xa, một thừa số phải nhỏ, nên đường cong bám sát các đường tiệm cận của nó.

Phương trình Pell $x^2 - 2y^2 = 1$ thì khác (@fig:dsun-pell). Nó có vô hạn nghiệm. Sai khác dấu, có một nghiệm cho mỗi lũy thừa của $3 + 2\sqrt2$ (@thm:pell-all-solutions).

## Độ lớn của một thừa số

Trên đường hypebol, thừa số nhỏ có độ lớn $1/\lvert y\rvert$, và mọi số vô tỉ bậc hai có vô hạn phân số với sai số cỡ $1/y^2$ (@thm:cfr-error). Trên đường cong bậc ba, hai thừa số có độ lớn khoảng $\lvert y\rvert$, nên thừa số thứ ba có độ lớn $1/y^2$ và $\lvert\theta_i - x/y\rvert$ có cỡ $\lvert y\rvert^{-3}$. Cận Liouville cho bậc $3$ (@prop:dsie-liouville) cho phép các sai số đúng cỡ này. Ta cần một số mũ nhỏ hơn $3$, và định lý Thue của Mục 7.6 có một số mũ như vậy.

Cho $F(x, y) = a_0x^n + a_1x^{n-1}y + \dots + a_ny^n$ là một dạng hai biến có hệ số nguyên. Với một số nguyên $m \neq 0$, phương trình $F(x, y) = m$ theo các số nguyên $x, y$ là một **phương trình Thue** nếu $F$ bất khả quy trên $\mathbb{Q}$ và có bậc $n \geq 3$.

::: theorem thm:dsun-thue (Định lý Thue về phương trình) {lean="none: Mathlib has no approximation theorem for algebraic numbers beyond Liouville's"}
Cho $F$ là một dạng hai biến bậc $n \geq 3$ có hệ số nguyên và bất khả quy trên $\mathbb{Q}$, và cho $m \neq 0$ là một số nguyên. Khi đó phương trình $F(x, y) = m$ chỉ có hữu hạn nghiệm nguyên $x, y$.
:::

Kế hoạch chứng minh:

1. Phân tích $F$ thành các thừa số trên $\mathbb{C}$ và lấy nghiệm $\alpha_i$ có thừa số nhỏ nhất.
2. Các thừa số khác có độ lớn khoảng $\lvert y\rvert$, nên thừa số này có cỡ $\lvert y\rvert^{1-n}$.
3. Nếu $\alpha_i$ không phải số thực, $y$ bị chặn.
4. Nếu $\alpha_i$ là số thực, định lý Thue loại $x/y$ khi $\lvert y\rvert$ lớn.

::: proof
Hệ số $a_0$ khác $0$, vì nếu không thì $y$ chia hết $F$. Vậy $F(t, 1)$ bất khả quy có bậc $n$, và các nghiệm $\alpha_1, \dots, \alpha_n$ của nó là nghiệm đơn. Do đó $F(x, y) = a_0(x - \alpha_1y)\cdots(x - \alpha_ny)$, và $\gamma = \min_{i\neq j}\lvert\alpha_i - \alpha_j\rvert$ dương. Đặt $M = (\lvert m\rvert/\lvert a_0\rvert)^{1/n}$.

*Các nghiệm có $y = 0$.* Khi đó $a_0x^n = m$, và phương trình này có nhiều nhất hai nghiệm.

*Thừa số nhỏ nhất.* Cho $(x, y)$ là một nghiệm với $y \neq 0$, và cho $i$ là một chỉ số có $\lvert x - \alpha_iy\rvert$ nhỏ nhất. Tích của $n$ thừa số là $\lvert m\rvert/\lvert a_0\rvert$, nên thừa số nhỏ nhất không quá $M$. Vậy $\lvert x - \alpha_jy\rvert \geq \gamma\lvert y\rvert - M$ với $j \neq i$. Giả sử $\lvert y\rvert \geq 2M/\gamma$. Khi đó mỗi thừa số trong $n - 1$ thừa số khác ít nhất là $\gamma\lvert y\rvert/2$, và
$$ \lvert x - \alpha_iy\rvert \leq \frac{\lvert m\rvert}{\lvert a_0\rvert}\Bigl(\frac2{\gamma\lvert y\rvert}\Bigr)^{n-1} = \frac{c_1}{\lvert y\rvert^{n-1}} , \qquad c_1 = \frac{2^{n-1}\lvert m\rvert}{\lvert a_0\rvert\gamma^{n-1}} . $$ {#eq:dsun-small-factor}

*Một nghiệm không thực.* Nếu $\alpha_i \notin \mathbb{R}$ thì $\lvert x - \alpha_iy\rvert \geq \lvert\operatorname{Im}\alpha_i\rvert\lvert y\rvert$, vì $x$ và $y$ là số thực. Cùng với @eq:dsun-small-factor, điều này cho $\lvert y\rvert^n \leq c_1/\lvert\operatorname{Im}\alpha_i\rvert$.

*Một nghiệm thực.* Cho $\alpha_i \in \mathbb{R}$. Số này có bậc $n$, nên nó vô tỉ. Viết $x/y = p/q$ ở dạng tối giản với $q \geq 1$, khi đó $q \leq \lvert y\rvert$. Vậy @eq:dsun-small-factor cho $\lvert\alpha_i - p/q\rvert \leq c_1\lvert y\rvert^{-n} \leq c_1q^{-n}$. Lấy $\varepsilon = \frac{n-2}4$ trong @thm:dsie-thue, với số mũ $\kappa = \frac n2 + 1 + \varepsilon = \frac{3n+2}4 < n$. Nếu $q^{n-\kappa} > c_1$ thì $\lvert\alpha_i - p/q\rvert < q^{-\kappa}$, và chỉ có hữu hạn phân số như vậy. Các phân số với $q^{n-\kappa} \leq c_1$ và $\lvert\alpha_i - p/q\rvert \leq c_1$ cũng có số lượng hữu hạn. Vậy các phân số $x/y$ của các nghiệm nằm trong một tập hữu hạn.

*Mỗi phân số cho ít nghiệm.* Các nghiệm với $x/y = p/q$ là $(kp, kq)$ với một số nguyên $k \neq 0$ và $k^nF(p, q) = m$, nên có nhiều nhất hai giá trị của $k$.

Nếu $\lvert y\rvert < 2M/\gamma$ thì $x$ cũng bị chặn, vì thừa số nhỏ nhất không quá $M$. Định lý được chứng minh.
:::

Chứng minh này không hữu hiệu, vì định lý Thue về xấp xỉ không cho cận nào của các phân số ngoại lệ (@sec:dsie-ineffective). Mục 10.2 khắc phục khiếm khuyết này.

## Các dạng khả quy

Điều gì xảy ra nếu $F$ khả quy, hoặc có bậc $1$ hay $2$?

::: proposition prop:dsun-thue-condition (Khi nào một dạng nhận một giá trị vô hạn lần) {lean="none: Mathlib has no theorem on the integer values of binary forms"}
Cho $F \neq 0$ là một dạng hai biến có bậc dương và có hệ số nguyên. Phương trình $F(x, y) = m$ có hữu hạn nghiệm nguyên với mọi số nguyên $m \neq 0$, trừ hai trường hợp:

1. $F$ là một hằng số nhân với một lũy thừa của một dạng tuyến tính;
2. $F$ là một hằng số nhân với một lũy thừa của một dạng toàn phương không xác định và bất khả quy trên $\mathbb{Q}$.

Trong cả hai trường hợp có một $m \neq 0$ với vô hạn nghiệm.
:::

::: proof
*Hai trường hợp.* Nếu $F = cL^k$ với $L = ax + by$ và $\gcd(a, b) = 1$ thì $L = 1$ vô hạn lần, theo đẳng thức Bézout. Nếu $F = cQ^k$ thì phương trình Pell cho vô hạn nghiệm của $Q(x, y) = a$, trong đó $a$ là hệ số của $x^2$. @exr:dsun-reducible yêu cầu phép tính này.

*Mọi dạng khác.* Phân tích $F = c\,G_1^{e_1}\cdots G_s^{e_s}$, trong đó $c$ là một số nguyên và các $G_j$ là các dạng nguyên bản bất khả quy có hệ số nguyên, không có hai dạng nào tỉ lệ với nhau (@thm:pring-gauss-lemma). Với một nghiệm của $F(x, y) = m$, mỗi $G_j(x, y)$ chia hết $m$. Vậy chỉ cần chứng tỏ rằng mỗi hệ $G_j(x, y) = m_j$ ($j = 1, \dots, s$) với các $m_j \neq 0$ cho trước có hữu hạn nghiệm.

- Một $G_j$ nào đó có bậc ít nhất $3$. Khi đó @thm:dsun-thue áp dụng được cho $G_j$.
- Có $s \geq 2$. Hai trong các dạng, $G$ và $H$, có bậc $d$ và $e$, không có không điểm chung trên đường tròn đơn vị, nên $\max(\lvert G\rvert, \lvert H\rvert) \geq \delta > 0$ ở đó. Tại khoảng cách $r$ đến $0$, ta được $r^d\delta \leq \lvert G\rvert$ hoặc $r^e\delta \leq \lvert H\rvert$, nên $r$ bị chặn.
- Có $F = cG^k$ với một dạng xác định $G$ bậc $2$. Khi đó $\lvert G\rvert \geq \delta > 0$ trên đường tròn, và $r$ lại bị chặn.

Các dạng chưa được xét đúng là hai trường hợp đó.
:::

Vậy $xy(x + y)$ và $x^2(x^2 - 2y^2)$ chỉ nhận mỗi giá trị $m \neq 0$ hữu hạn lần, còn $(x - 2y)^3$ nhận giá trị $1$ vô hạn lần.

::: example ex:dsun-nine (Chín nghiệm)
Phương trình @eq:dsun-nine có đúng chín nghiệm nêu ở trên. Ljunggren phát biểu điều này vào năm 1942, và Baulin chứng minh nó bằng một phương pháp $p$-adic; xem [@bennett2001b, Section 1], ở đó $y$ có dấu ngược lại. Phương pháp của Mục 10.3, với các phần tử khả nghịch cơ bản $\theta$ và $1 + \theta$ của @prop:unth-real-cubic, cũng cho điều này, sau một phép tìm trực tiếp với $\lvert y\rvert$ nhỏ. Phương trình này là trường hợp $n = 0$ của họ $x^3 - (n - 1)x^2y - (n + 2)xy^2 - y^3 = 1$ mà Thomas nghiên cứu [@thomas1990].
:::

Phép thế $(x, y) \mapsto (y, -x - y)$ có cấp $3$ không làm thay đổi vế trái của @eq:dsun-nine. Vậy các nghiệm chia thành ba nhóm, mỗi nhóm ba nghiệm, chẳng hạn $(5, 4) \mapsto (4, -9) \mapsto (-9, 5)$.

::: check chk:dsun-opening
1. Kiểm tra rằng $(5, 4)$ và $(-9, 5)$ là nghiệm của @eq:dsun-nine.
2. Với $n = 4$, chứng minh của @thm:dsun-thue dùng số mũ nào của định lý Thue? Số mũ này có nhỏ hơn $4$ không?
3. Dạng $(x + y)^2(2x + 3y)$ có nhận một giá trị $m \neq 0$ nào đó vô hạn lần không? Nói rõ trường hợp nào trong chứng minh của @prop:dsun-thue-condition áp dụng được.
:::
