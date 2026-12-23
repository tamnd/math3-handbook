---
title: "Các bộ lọc Daubechies"
source: content/C6-signal-processing/07-wavelets/07-wvlt-daubechies.md
source_hash: "47a76727"
translator: agent
reviewed_by: ""
---

Những bộ lọc nào cho một sóng con có $p$ mômen triệt tiêu? Theo @prop:wvlt-strang-fix, thừa số $\big( \frac{1 + e^{-i\omega}}{2} \big)^p$ phải chia hết $m_0$. Phần còn lại là một câu hỏi về một đa thức. Ingrid Daubechies trả lời nó năm 1988.

::: theorem thm:wvlt-daubechies (Daubechies) {lean="none: Daubechies's theorem needs the Bezout identity for the polynomials of the filter, spectral factorization and the infinite product of Cohen, which Mathlib does not have"}
Cho $p \ge 1$.

1. Cho $h$ là một bộ lọc gương liên hợp thực có hữu hạn hệ số và có tổng $\sqrt2$, và cho $m_0$ có một không điểm cấp ít nhất $p$ tại $\pi$. Nếu $h[N_1]$ và $h[N_2]$ là hệ số khác không đầu tiên và cuối cùng thì $N_2 - N_1 + 1 \ge 2p$.
2. Có một bộ lọc như vậy với đúng $2p$ hệ số $h[0], \dots, h[2p - 1]$. Nó thỏa mãn các điều kiện của @thm:wvlt-cohen. Các hàm $\varphi$ và $\psi$ của nó sống trên các khoảng có độ dài $2p - 1$, sóng con $\psi$ có $p$ mômen triệt tiêu, và các $\psi_{j, k}$ là một cơ sở trực chuẩn của $L^2(\mathbb{R})$.
:::

::: proof
*Bước 1: một đa thức.* Cho $h$ như trong phần 1. Khi đó $m_0(\omega) = \big( \frac{1 + e^{-i\omega}}{2} \big)^p r(\omega)$, trong đó $r$ là một đa thức lượng giác có hệ số thực và có $N_2 - N_1 - p + 1$ hệ số. Vì $r(-\omega) = \overline{r(\omega)}$, hàm $|r|^2$ là hàm chẵn. Vậy nó là một đa thức theo $\cos \omega$, có bậc $N_2 - N_1 - p$, vì tích của hệ số đầu và hệ số cuối của $r$ khác $0$. Đặt
$$ y = \sin^2 \tfrac\omega2 = \tfrac12 (1 - \cos \omega) , \qquad \Big| \frac{1 + e^{-i\omega}}{2} \Big|^2 = \cos^2 \tfrac\omega2 = 1 - y , \qquad |r(\omega)|^2 = B(y) , $$ {#eq:wvlt-y}
với một đa thức thực $B$ bậc $N_2 - N_1 - p$. Khi $\omega$ tăng thêm $\pi$, $y$ đổi thành $1 - y$. Vậy @eq:wvlt-cmf trở thành
$$ (1 - y)^p B(y) + y^p B(1 - y) = 1 . $$ {#eq:wvlt-bezout}
Phương trình này đúng với $0 \le y \le 1$, và do đó với mọi $y$.

*Bước 2: nghiệm nhỏ nhất.* Cho $B$ là một đa thức bất kỳ thỏa mãn @eq:wvlt-bezout. Số hạng thứ hai bắt đầu bằng $y^p$, nên các chuỗi Taylor tại $0$ của $B(y)$ và của $(1 - y)^{-p} = \sum_k \binom{p - 1 + k}{k} y^k$ trùng nhau đến lũy thừa $y^{p - 1}$. Vậy
$$ B(y) = B_p(y) + y^p R(y) , \qquad B_p(y) = \sum_{k=0}^{p - 1} \binom{p - 1 + k}{k} \, y^k , $$ {#eq:wvlt-smallest}
với một đa thức $R$ nào đó. Hệ số của $y^{p - 1}$ trong $B$ là $\binom{2p - 2}{p - 1} \ne 0$. Vậy bậc của $B$ ít nhất là $p - 1$, và điều này cho $N_2 - N_1 \ge 2p - 1$. Đây là phần 1.

*Bước 3: $B_p$ là một nghiệm.* Các đa thức $(1 - y)^p$ và $y^p$ không có nhân tử chung. Theo đẳng thức Bézout (@prop:minp-bezout), có các đa thức $U$ và $V$ với $(1 - y)^p U(y) + y^p V(y) = 1$. Ta chia $U$ cho $y^p$ có dư và cộng bội tương ứng của $(1 - y)^p$ vào $V$. Vậy ta có thể lấy $U$ có bậc nhỏ hơn $p$, và khi đó $V$ cũng có bậc nhỏ hơn $p$. Cặp này là duy nhất: với hai cặp, $y^p$ chia hết hiệu của hai đa thức $U$, nên hiệu đó là $0$. Đổi chỗ $y$ và $1 - y$. Cặp $V(1 - y)$, $U(1 - y)$ thỏa mãn cùng phương trình, nên $V(y) = U(1 - y)$. Do đó $U$ là một nghiệm của @eq:wvlt-bezout. Bậc của nó nhỏ hơn $p$, và Bước 2 cho $U = B_p$.

*Bước 4: căn bậc hai.* Mọi hệ số của $B_p$ đều dương, nên $B_p(y) \ge 1$ khi $0 \le y \le 1$. Vậy $B_p\big( \sin^2 \frac\omega2 \big)$ là một đa thức lượng giác dương bậc $p - 1$. Theo định lý của Fejér và Riesz (@thm:ztrf-fejer-riesz), nó là $|r(\omega)|^2$ với $r(\omega) = \sum_{n=0}^{p - 1} r_n e^{-in\omega}$. Nhân tử có các không điểm nằm trong hình tròn đơn vị là duy nhất sai khác một hằng số, nên với một phổ công suất có hệ số thực ta có thể lấy các $r_n$ thực. Vì $B_p(0) = 1$, ta cũng có thể chọn dấu sao cho $r(0) = 1$. Đặt
$$ m_0(\omega) = \Big( \frac{1 + e^{-i\omega}}{2} \Big)^p r(\omega) , \qquad h[n] = \sqrt2 \cdot (\text{hệ số của } e^{-in\omega} \text{ trong } m_0) . $$ {#eq:wvlt-factor}
Đây là một đa thức bậc $2p - 1$ theo $e^{-i\omega}$, nên $h$ có các hệ số $h[0], \dots, h[2p - 1]$, và không có hệ số nào trước hay sau đó. Nó thỏa mãn @eq:wvlt-cmf theo Bước 3, và tổng của nó là $\sqrt2 \, m_0(0) = \sqrt2$. Trong $[-\pi, \pi]$, các không điểm duy nhất của $m_0$ là $\pm\pi$, vì $|r|^2 \ge 1$. Vậy @thm:wvlt-cohen áp dụng được, và @thm:wvlt-mallat-meyer cho cơ sở. @prop:wvlt-strang-fix cho các mômen triệt tiêu.
:::

Đây là các **sóng con Daubechies**. Với $p = 1$ ta có $B_1 = 1$ và lại được Haar. Theo phần 1, không bộ lọc thực nào có ít hệ số hơn mà có cùng số mômen triệt tiêu.

::: example ex:wvlt-daubechies-four (Bộ lọc có bốn hệ số)
Với $p = 2$ ta có $B_2(y) = 1 + 2y = 2 - \cos \omega$. Ta tìm $r(\omega) = \alpha + \beta e^{-i\omega}$ với $|r|^2 = \alpha^2 + \beta^2 + 2\alpha\beta \cos \omega$ và $r(0) = 1$. Vậy
$$ \alpha^2 + \beta^2 = 2 , \quad 2\alpha\beta = -1 , \quad \alpha + \beta = 1 , \qquad \text{do đó} \quad \alpha = \frac{1 + \sqrt3}{2} , \quad \beta = \frac{1 - \sqrt3}{2} . $$ {#eq:wvlt-r-four}
Tích với $\big( \frac{1 + e^{-i\omega}}{2} \big)^2 = \frac14 (1 + 2 e^{-i\omega} + e^{-2i\omega})$ có các hệ số $\frac14 (\alpha, \, 2\alpha + \beta, \, \alpha + 2\beta, \, \beta)$. Nhân với $\sqrt2$, ta được các hệ số @eq:wvlt-four của bộ lọc. Nếu đổi chỗ $\alpha$ và $\beta$, ta được cùng bộ lọc theo thứ tự ngược lại.
:::

Với $p$ lớn hơn, phải tìm các không điểm của $B_p$ bằng máy tính. Với $p = 3$ và $p = 4$, các hệ số là
$$ \begin{aligned} h &= (0.332671, \ 0.806892, \ 0.459878, \ -0.135011, \ -0.085441, \ 0.035226) , \\ h &= (0.230378, \ 0.714847, \ 0.630881, \ -0.027984, \ -0.187035, \ 0.030841, \ 0.032883, \ -0.010597) . \end{aligned} $$ {#eq:wvlt-longer}
Trong mỗi nhóm không điểm, ta có thể lấy các không điểm ở trong hoặc ở ngoài đường tròn, nên có nhiều bộ lọc với $2p$ hệ số. Lựa chọn thông thường là lấy mọi không điểm trong hình tròn đơn vị. Theo @prop:ztrf-energy-delay, lựa chọn này đặt nhiều năng lượng nhất vào các hệ số đầu. @fig:wvlt-daubechies cho thấy các hàm.

::: figure fig:wvlt-daubechies {fig=c6-wvlt-daubechies width=0.95}
Các hàm tỉ lệ $\varphi$ (hàng trên) và các sóng con $\psi$ (hàng dưới) với $p = 2, 3, 4$. Chúng sống trên các khoảng có độ dài $3$, $5$ và $7$. Khi $p$ tăng, các hàm dài hơn và trơn hơn.
:::

## Độ trơn

Các hàm trong @fig:wvlt-daubechies đều liên tục, nhưng với $p = 2$ chúng có những điểm gãy ở mọi tỉ lệ. Với $p = 2$, các hàm $\varphi$ và $\psi$ là Hölder bậc
$$ 2 - \log_2 (1 + \sqrt3) = 0.5500 , $$ {#eq:wvlt-holder}
và không có bậc cao hơn. Hai thừa số $\frac{1 + e^{-i\omega}}{2}$ cho độ trơn, và phần còn lại $r$ lấy đi một phần của nó. Với $p$ lớn, bậc của độ trơn tăng như $0.2075 \, p$. Ta phát biểu cả hai kết quả không kèm chứng minh [@daubechies1992, Chapter 7].

Vậy có một cái giá. Mỗi mômen triệt tiêu mới tốn thêm hai hệ số của bộ lọc, và các hàm dài hơn, nên nhiều hàm hơn gặp một bước nhảy. Với $p$ lớn, nó chỉ cho thêm khoảng một phần năm của một đạo hàm. Trong thực tế người ta dùng các bộ lọc có từ $4$ đến $20$ hệ số. Các bộ lọc dài hợp với tín hiệu trơn, và các bộ lọc ngắn hợp với tín hiệu có nhiều bước nhảy.

::: check chk:wvlt-daubechies
1. Tìm $B_3(y)$ và kiểm tra @eq:wvlt-bezout với $p = 3$ tại $y = \frac12$.
2. Một bộ lọc thực cần ít nhất bao nhiêu hệ số để có $5$ mômen triệt tiêu, và giá của $\psi$ dài bao nhiêu?
3. Vì sao bộ lọc của @ex:wvlt-stretched không mâu thuẫn với phần 2 của @thm:wvlt-daubechies?
:::
