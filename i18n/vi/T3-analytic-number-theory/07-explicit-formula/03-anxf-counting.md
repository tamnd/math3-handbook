---
title: "Đếm các không điểm"
source: content/T3-analytic-number-theory/07-explicit-formula/03-anxf-counting.md
source_hash: "2ca756cc"
translator: agent
reviewed_by: ""
---

Với $T > 0$, gọi $N(T)$ là số các không điểm không tầm thường $\rho$ của $\zeta(s)$ với $0 < \gamma_\rho \le T$, kể cả cấp. Ta so sánh nó với một hàm trơn.

| $T$ | $N(T)$ | $\frac{T}{2\pi} \log \frac{T}{2\pi e} + \frac78$ | hiệu |
| --- | --- | --- | --- |
| $50$ | $10$ | $9.4228$ | $0.5772$ |
| $100$ | $29$ | $29.0023$ | $-0.0023$ |
| $200$ | $79$ | $79.1932$ | $-0.1932$ |
| $500$ | $269$ | $269.5867$ | $-0.5867$ |
| $1000$ | $649$ | $648.6162$ | $0.3838$ |

Hiệu này luôn nhỏ. Trong @fig:anxf-count, đường bậc thang $N(T)$ dao động quanh đường cong trơn. Hiệu này có một ý nghĩa: nó là độ biến thiên của acgumen của $\zeta(s)$ dọc theo một đường đi.

::: figure fig:anxf-count {fig=t3-anxf-count width=0.85}
Số $N(T)$ các không điểm tới độ cao $T$ (đường bậc thang) và phần trơn của nó (nét đứt) với $T \le 100$. Mỗi bước nhảy nằm ở độ cao của một không điểm.
:::

::: definition def:anxf-argument (Hàm acgumen)
Cho $T > 0$, và giả sử không có không điểm nào của $\zeta(s)$ ở độ cao $T$. Ta theo dõi $\log \zeta(s)$ một cách liên tục dọc theo đoạn từ $2$ đến $2 + iT$ rồi dọc theo đoạn đến $\frac12 + iT$, bắt đầu từ số thực $\log \zeta(2)$. Gọi $\arg \zeta(\frac12 + iT)$ là phần ảo của nó ở điểm cuối. **Hàm acgumen** là
$$ S(T) = \frac1\pi \arg \zeta\big( \tfrac12 + iT \big) . $$ {#eq:anxf-argument}
Nếu $T$ là độ cao của một không điểm, thì $S(T)$ là giới hạn của $S(T')$ khi $T' \to T$ từ bên phải.
:::

Đường đi là một phần của định nghĩa. Trên đường đi này không có không điểm nào: khi $\sigma = 2$, ta có $|\zeta(s) - 1| \le \zeta(2) - 1 < 0.65$, nên ở đó cũng có $\operatorname{Re} \zeta(s) > 0$. Cực điểm tại $1$ không nằm trên đường đi này, vì $T > 0$. Với **công thức Riemann-von Mangoldt**, ta còn cần hàm $\vartheta(T)$ của Riemann trong @eq:gz-hardy-z. Theo nhánh của $\log\Gamma$ trong @thm:anzf-stirling, hàm này là $\vartheta(T) = \operatorname{Im} \log \Gamma(\frac14 + \frac{iT}{2}) - \frac T2 \log \pi$.

::: theorem thm:anxf-riemann-von-mangoldt (Công thức Riemann-von Mangoldt)
1. Với mọi $T > 0$, ta có $N(T) = 1 + \frac{\vartheta(T)}{\pi} + S(T)$.
2. Với $T \ge 1$ và một hằng số tuyệt đối,
$$ N(T) = \frac{T}{2\pi} \log \frac{T}{2\pi e} + \frac78 + S(T) + O\Big( \frac1T \Big) . $$ {#eq:anxf-riemann-von-mangoldt}
:::

::: proof
Ta đếm các không điểm của $\xi(s)$ trong một hình chữ nhật bằng nguyên lý acgumen, và tính đối xứng của $\xi$ làm giảm một nửa công việc. Trước hết, giả sử $T$ không phải là độ cao của một không điểm.

*Bước 1: hình chữ nhật.* Các không điểm của hàm nguyên $\xi$ trong @eq:anzf-xi là các không điểm không tầm thường. Gọi $\mathcal{R}$ là hình chữ nhật với $-1 \le \sigma \le 2$ và $0 \le t \le T$. Trên trục thực, $\xi$ nhận giá trị thực. Nó không có không điểm ở đó, vì $\zeta(\sigma) < 0$ trên $(0, 1)$ theo @eq:anzf-negative. Vậy theo @thm:argp-argument-principle, độ biến thiên của $\arg \xi$ quanh $\mathcal{R}$ là $2\pi N(T)$, và cạnh dưới đóng góp $0$.

*Bước 2: một nửa của biên.* Gọi $L$ là đường đi từ $2$ đến $2 + iT$ rồi đến $\frac12 + iT$. Phương trình hàm và $\xi(\bar s) = \overline{\xi(s)}$ cho $\xi(1 - \bar s) = \overline{\xi(s)}$. Ánh xạ $s \mapsto 1 - \bar s$ đưa $L$ tới nửa kia của đường đi theo chiều ngược lại. Phép liên hợp đổi dấu của acgumen, và chiều ngược lại cũng vậy. Vậy hai nửa cho cùng một độ biến thiên, và $\pi N(T)$ là độ biến thiên của $\arg \xi$ dọc theo $L$.

*Bước 3: các thừa số.* Ta có $\xi(s) = \frac12 s (s - 1) \cdot \pi^{-s/2} \cdot \Gamma(\frac s2) \cdot \zeta(s)$. Tại $s = 2$, mọi thừa số đều dương. Tại $s = \frac12 + iT$, hai số $s$ và $s - 1$ đối xứng với nhau qua trục ảo, nên $\arg s + \arg (s - 1) = \pi$. Độ biến thiên của $\arg \pi^{-s/2}$ là $-\frac T2 \log \pi$. Độ biến thiên ứng với $\Gamma(\frac s2)$ là $\operatorname{Im} \log\Gamma(\frac14 + \frac{iT}{2})$, và ứng với $\zeta(s)$ là $\pi S(T)$. Tổng là $\pi + \vartheta(T) + \pi S(T)$. Đây là phần 1.

*Bước 4: công thức Stirling.* Cho $T \ge 1$ và đặt $z = \frac14 + \frac{iT}{2}$. Khi đó $\log z = \log\frac T2 + \frac{\pi i}{2} - \frac{i}{2T} + O(T^{-2})$, và
$$ \operatorname{Im} \Big( \big( z - \tfrac12 \big) \log z - z \Big) = \frac T2 \log \frac T2 - \frac\pi8 - \frac T2 + O\Big( \frac1T \Big) . $$
Phần còn lại $R(z)$ trong @eq:anzf-stirling là $O(\frac1T)$ theo @eq:anzf-stirling-bound. Do đó
$$ \vartheta(T) = \frac T2 \log \frac{T}{2\pi e} - \frac\pi8 + O\Big( \frac1T \Big) , $$ {#eq:anxf-theta}
và $1 - \frac18 = \frac78$.

*Bước 5: độ cao của một không điểm.* Hàm $N(T)$ liên tục phải, vì ta đếm $\gamma_\rho \le T$. Theo định nghĩa, $S(T)$ cũng vậy. Với một $T$ như thế, cả hai công thức được suy ra bằng cách lấy giới hạn.
:::

Ở độ cao của một không điểm cấp $m$, cả $N(T)$ và $S(T)$ đều nhảy lên $m$ đơn vị. Giữa hai độ cao, $S(T)$ giảm, vì phần trơn tăng. @fig:anxf-argument cho thấy hình răng cưa này.

::: figure fig:anxf-argument {fig=t3-anxf-argument width=0.95}
Hàm $S(T)$ với $0 < T \le 200$. Tại mỗi độ cao trong số 79 độ cao, hàm này nhảy lên $1$ đơn vị, và nó giảm ở giữa các độ cao đó.
:::

Cho tới $T = 1000$, các giá trị của $S(T)$ nằm giữa $-1.146$ và $1.172$. Để chứng minh một cận, ta dùng một mẹo của Backlund: muốn acgumen thay đổi một lượng $\pi$, phần thực phải có một không điểm.

::: proposition prop:anxf-s-bound (Độ lớn của S(T))
Với $T \ge 2$, ta có $S(T) = O(\log T)$.
:::

::: proof
Nhờ giới hạn từ bên phải, ta có thể giả sử $T$ không phải là độ cao của một không điểm. Trên đoạn từ $2$ đến $2 + iT$, phần thực của $\zeta(s)$ dương, nên $|\arg \zeta(2 + iT)| < \frac\pi2$. Gọi $m$ là số các không điểm của $\operatorname{Re} \zeta(\sigma + iT)$ với $\frac12 \le \sigma \le 2$. Chúng chia đoạn này thành nhiều nhất $m + 1$ phần. Trên mỗi phần, các giá trị của $\zeta$ nằm trong một nửa mặt phẳng đóng, nên acgumen thay đổi không quá $\pi$. Từ đó ta có $|S(T)| \le m + \frac32$.

Để chặn $m$, ta xét hàm
$$ g(z) = \tfrac12 \big( \zeta(z + iT) + \zeta(z - iT) \big) . $$ {#eq:anxf-backlund}
Với $z = \sigma$ thực, hai giá trị liên hợp với nhau, nên $g(\sigma) = \operatorname{Re} \zeta(\sigma + iT)$. Với $T \ge 2$, các cực điểm của $g$ cách điểm $2$ một khoảng $\sqrt{1 + T^2} > 2$. Vậy $g$ chỉnh hình với $|z - 2| \le \frac74$. Ở đó $|g(z)| \le C T^C$ với một hằng số tuyệt đối $C$ (@cor:anzf-polynomial-growth, và với các độ cao nhỏ, hàm số bị chặn khi ở xa cực điểm). Tại tâm, $g(2) \ge 1 - (\zeta(2) - 1) > 0.35$.

Ta chọn một bán kính $R$ với $\frac{13}{8} \le R \le \frac74$ sao cho $g$ không có không điểm trên đường tròn $|z - 2| = R$. Theo công thức Jensen (@thm:ent-jensen), các không điểm $z_k$ của $g$ trong đĩa thỏa mãn
$$ \sum_k \log \frac{R}{|z_k - 2|} \le \log (C T^C) - \log 0.35 . $$
Các không điểm mà ta đếm nằm trong $[\frac12, 2]$, cách $2$ không quá $\frac32$. Mỗi không điểm đó đóng góp ít nhất là $\log \frac{13}{12}$. Vậy $m = O(\log T)$.
:::

Kết hợp với định lý, ta được $N(T) = \frac{T}{2\pi} \log \frac{T}{2\pi e} + O(\log T)$ với $T \ge 2$. Gần độ cao $T$, các không điểm có mật độ $\frac{1}{2\pi} \log \frac{T}{2\pi}$ trên mỗi đơn vị độ dài.

## Các không điểm của một hàm L

Cho $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$. Nếu $\chi$ là đặc trưng phức, thì các không điểm của $L(s, \chi)$ không đối xứng qua trục thực. Vì thế ta đếm ở cả hai phía: $N(T, \chi)$ là số các không điểm không tầm thường với $|\gamma_\rho| \le T$, kể cả cấp.

::: theorem thm:anxf-count-l (Số các không điểm của một hàm L)
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$, và cho $T \ge 2$. Số các không điểm không tầm thường của $L(s, \chi)$ với $-T \le \gamma_\rho \le T$ là
$$ N(T, \chi) = \frac T\pi \log \frac{qT}{2\pi e} + O(\log qT) . $$ {#eq:anxf-count-l}
Hằng số không phụ thuộc vào $q$ và $\chi$.
:::

::: proof
Cả hai vế đều liên tục phải, nên ta có thể giả sử không có không điểm nào ở độ cao $\pm T$. Ta lấy hàm nguyên $\xi(s, \chi)$ của @eq:anch-xi và hình chữ nhật $-1 \le \sigma \le 2$, $|t| \le T$. Theo @prop:anch-zeros, các không điểm của hàm này là các không điểm không tầm thường, và chúng có $0 \le \sigma \le 1$. Vậy độ biến thiên của acgumen quanh hình chữ nhật là $2\pi N(T, \chi)$. Theo @eq:anch-xi-reflection, $\xi(s, \chi)$ bằng một hằng số nhân với $\overline{\xi(1 - \bar s, \chi)}$. Như trước, nửa đường đi ở bên trái $\sigma = \frac12$ cho cùng một độ biến thiên như nửa bên phải. Vậy $\pi N(T, \chi)$ là độ biến thiên dọc theo đường đi từ $\frac12 - iT$ đến $2 - iT$, đến $2 + iT$ rồi đến $\frac12 + iT$.

Thừa số $(\frac q\pi)^{(s + a)/2}$ cho $T \log \frac q\pi$. Thừa số gamma cho $2 \operatorname{Im} \log\Gamma(\frac14 + \frac a2 + \frac{iT}{2}) = T \log \frac T2 - T + O(1)$ theo công thức Stirling. Tổng của hai số này là $T \log \frac{qT}{2\pi e} + O(1)$.

Ta còn phải chứng minh rằng $\arg L(s, \chi)$ thay đổi một lượng $O(\log qT)$. Trên $\sigma = 2$, ta có $\operatorname{Re} L(s, \chi) > 0$, nên cạnh này đóng góp không quá $\pi$. Với cạnh ở độ cao $T$, ta dùng $g(z) = \frac12 \big( L(z + iT, \chi) + L(z - iT, \bar\chi) \big)$, và hàm này bằng $\operatorname{Re} L(\sigma + iT, \chi)$ với $z = \sigma$ thực. Với $|z - 2| \le \frac74$, ta có $\sigma \ge \frac14$, và @eq:anch-l-tail cho $|g(z)| \le 4q (T + 4)$. Ngoài ra, $g(2) > 0.35$. Phần còn lại của chứng minh của @prop:anxf-s-bound được giữ nguyên. Với cạnh ở độ cao $-T$, ta làm tương tự với $\bar\chi$.
:::

Với một đặc trưng thực, các không điểm đối xứng qua trục thực. Nếu $L(s, \chi)$ không có không điểm thực nào trong dải, thì có $\frac12 N(T, \chi)$ không điểm với $0 < \gamma_\rho \le T$. Một không điểm thực có độ cao $0$, nên $N(T, \chi)$ tính nó còn số này thì không. Định lý cho $L(s, \chi)$ đếm các không điểm ở cả hai phía của trục thực, và đó là lý do hai định lý khác nhau một thừa số $2$.

| $\chi$ | $T$ | $N(T, \chi)$ | $\frac T\pi \log \frac{qT}{2\pi e}$ |
| --- | --- | --- | --- |
| $\chi_{-4}$ | $30$ | $20$ | $18.62$ |
| $\chi_{-4}$ | $100$ | $100$ | $100.38$ |
| $\chi_{-3}$ | $30$ | $16$ | $15.87$ |
| $\chi_{-3}$ | $100$ | $92$ | $91.22$ |

::: check chk:anxf-counting
1. Phần trơn tại $T = 30$ là $3.5647$, và $N(30) = 3$. Tìm $S(30)$ từ phần 2 của định lý, bỏ qua số hạng sai số.
2. Hàm $S(T)$ thay đổi như thế nào giữa hai độ cao liền nhau $\gamma_1 < \gamma_2$?
3. Với một đặc trưng nguyên thủy $\chi$ modulo $1009$, $L(s, \chi)$ có khoảng bao nhiêu không điểm với $|\gamma_\rho| \le 10$?
:::
