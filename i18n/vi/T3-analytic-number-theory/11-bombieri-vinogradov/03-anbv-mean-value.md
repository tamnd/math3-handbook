---
title: "Giá trị trung bình"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/03-anbv-mean-value.md
source_hash: "100d7335"
translator: agent
reviewed_by: ""
---

Với một đặc trưng có dẫn tử lớn, ta không thể chặn $\psi(y, \chi)$ cho tốt. Trung bình theo mọi đặc trưng nguyên thủy lại là chuyện khác.

## Ta chờ đợi điều gì?

Cho $x = 10^6$. Bảng sau cộng $\frac{r}{\varphi(r)} |\psi(x, \chi)|$ theo các đặc trưng nguyên thủy modulo $r$ với $1 < r \le Q$. Cột thứ hai chỉ cộng các trọng số $\frac{r}{\varphi(r)}$, nên thương là một giá trị trung bình của $|\psi(x, \chi)|$.

| $Q$ | Tổng của các trọng số | Tổng với $\lvert \psi(x, \chi) \rvert$ | Thương |
| --- | --- | --- | --- |
| 10 | 23.08 | 10078 | 437 |
| 30 | 217.24 | 170347 | 784 |
| 100 | 2389.24 | 2752864 | 1152 |
| 1000 | 239744.60 | 430173017 | 1794 |

Trung bình ở gần $\sqrt x = 1000$ và tăng chậm, còn cận tầm thường cho mỗi $|\psi(x, \chi)|$ là khoảng $10^6$. Vậy ta chờ đợi tổng này vào khoảng $\sqrt x \, Q^2$. Định lý chứa số hạng này, và hai số hạng nữa đến từ phương pháp.

::: theorem thm:anbv-vaughan-mean (Giá trị trung bình của các tổng theo các số nguyên tố)
Có một hằng số tuyệt đối sao cho với mọi số thực $x \ge 2$ và mọi số nguyên $Q \ge 1$
$$ \sum_{r \le Q} \frac{r}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le x} |\psi(y, \chi)| = O\Big( \big( x + x^{5/6} Q + x^{1/2} Q^2 \big) \log^4 x \Big) . $$ {#eq:anbv-vaughan-mean}
Hằng số này tính được.
:::

@fig:anbv-mean-terms so sánh ba số hạng. Số hạng lớn nhất thay đổi tại $Q = x^{1/6}$ và tại $Q = x^{1/3}$.

::: figure fig:anbv-mean-terms {fig=t3-anbv-mean-terms width=0.85}
Ba số hạng của định lý với $x = 10^6$ theo $Q$, cả hai trục đều là thang lôgarit, không có thừa số $\log^4 x$. Nét liền: $x$. Nét đứt: $x^{5/6} Q$. Chấm chấm: $x^{1/2} Q^2$. Các chấm là các tổng của bảng trên, cộng thêm số hạng $\psi(x)$ ứng với $r = 1$.
:::

Chứng minh có khuôn mẫu của @thm:anex-vinogradov. Ở đó ta có một đặc trưng cộng tính $e(n\alpha)$, và mẫu số $q$ của $\frac aq$ cho phần tiết kiệm. Ở đây phần tiết kiệm đến từ số các đặc trưng.

::: proof
Gọi $S(x, Q)$ là vế trái và đặt $L = \log 4x$, nên $L = O(\log x)$. Mọi hằng số dưới đây đều là tuyệt đối. Ta dùng ba cận với $1 \le t \le 2x$:
$$ \sum_{n \le t} \Lambda(n) \le 4t , \qquad \sum_{n \le t} \Lambda(n)^2 \le 4tL , \qquad \sum_{k \le t} \tau(k)^2 \le t (1 + \log t)^3 \le 8 t L^3 . $$ {#eq:anbv-three-bounds}
Cận thứ nhất là @thm:cheb-bounds, và cận thứ hai suy ra từ đó, vì $\Lambda(n) \le L$. Với cận thứ ba, gọi $\tau_4(k)$ là số cách viết $k$ thành tích của bốn thừa số có thứ tự. Khi đó $\tau^2 \le \tau_4$ tại các lũy thừa nguyên tố, nên tại mọi nơi, và $\sum_{k \le t} \tau_4(k) \le \sum_{a, b, c \le t} \frac{t}{abc}$.

*Bước 1: khi $Q$ lớn.* Cho $Q > \sqrt x$. Trong @thm:anls-bilinear ta lấy $M = 1$, $a_1 = 1$, $N = \lfloor x \rfloor$ và $b_n = \Lambda(n)$. Khi đó $A = 1$ và $B^2 \le 4xL$, nên $S(x, Q) = O\big( \sqrt{1 + Q^2} \, \sqrt{x + Q^2} \, \sqrt{xL} \, L \big) = O\big( x^{1/2} Q^2 L^{3/2} \big)$. Từ đây cho $Q \le \sqrt x$. Số hạng với $r = 1$ là $\max_{y \le x} \psi(y) \le 4x$, và ta xét $1 < r \le Q$.

*Bước 2: bốn tổng.* Cho $U$ là một số nguyên với $1 \le U \le \sqrt x$. Ta chọn nó ở Bước 7. Lấy @thm:anex-vaughan với $V = U$, nhân với $\chi(n)$ và cộng theo $n \le y$, ta được $\psi(y, \chi) = T_1 + T_2 - T_3 + T_4$ với
$$ \begin{aligned} T_1 &= \sum_{n \le \min(U, y)} \Lambda(n) \chi(n) , & T_2 &= \sum_{d \le U} \mu(d) \chi(d) \sum_{m \le y/d} \chi(m) \log m , \\ T_3 &= \sum_{k \le U^2} c_k \, \chi(k) \sum_{h \le y/k} \chi(h) , & T_4 &= \sum_{\substack{mk \le y \\ m > U, \, k > U}} \Lambda(m) b_k \, \chi(mk) . \end{aligned} $$ {#eq:anbv-four-sums}
Ở đây $c_k = \sum \Lambda(m) \mu(d)$ theo các cặp có $md = k$, $m \le U$ và $d \le U$, và $b_k = \sum \mu(d)$ theo các $d \mid k$ có $d > U$. Vậy $|c_k| \le \sum_{m \mid k} \Lambda(m) = \log k$ và $|b_k| \le \tau(k)$.

Một đặc trưng nguyên thủy modulo $r$ có trọng số $\frac{r}{\varphi(r)}$, và có nhiều nhất $\varphi(r)$ đặc trưng như vậy. Vậy trọng số của mọi đặc trưng cộng lại không vượt quá $\sum_{r \le Q} r \le Q^2$.

*Bước 3: tổng ngắn.* Ta có $|T_1| \le 4U$, và tất cả các số hạng này cộng lại không vượt quá $4UQ^2$.

*Bước 4: tổng thứ nhất có lôgarit.* Với $\chi$ nguyên thủy modulo $r > 1$, tổng của $\chi(m)$ theo $m \le t$ có giá trị tuyệt đối không vượt quá $\sqrt r \log r$ (@thm:anch-polya-vinogradov). Phép lấy tổng từng phần với thừa số tăng $\log m$ tốn nhiều nhất một thừa số $2 \log x$, nên $|T_2| \le 2 U \sqrt r \, \log r \, \log x$. Tất cả các số hạng này cộng lại không vượt quá $2 U Q^{5/2} L^2$.

*Bước 5: tổng có $c_k$.* Với các $k \le U$ ta dùng cùng cận Pólya-Vinogradov đó. Các $k$ này cho nhiều nhất $U L \sqrt r \log r$ với mỗi $\chi$, và $U Q^{5/2} L^2$ tổng cộng. Nếu làm vậy với mọi $k \le U^2$, ta sẽ thua thiệt. Vậy ta cắt $U < k \le U^2$ thành các khối $K < k \le 2K$ với $K = 2^i U < U^2$. Một khối là một tổng song tuyến tính với $k \le 2K$, $h \le \frac xK$ và $kh \le y$. Các hệ số $c_k$ và 1 của nó có các tổng bình phương $A^2 \le 2K L^2$ và $B^2 \le \frac xK$. Theo @thm:anls-bilinear, trên mọi đặc trưng, khối này tốn
$$ O\Big( \sqrt{K + Q^2} \, \sqrt{\frac xK + Q^2} \, \sqrt x \, L \cdot L \Big) = O\Big( \sqrt x \, L^2 \Big( \sqrt x + Q \sqrt K + Q \sqrt{\frac xK} + Q^2 \Big) \Big) . $$
Ở đây ta đã dùng $\sqrt{u + v} \le \sqrt u + \sqrt v$. Có $O(L)$ khối. Các lũy thừa $\sqrt K$ và $\frac{1}{\sqrt K}$ lập thành các cấp số nhân, và tổng của chúng là $O(U)$ và $O(U^{-1/2})$. Vậy $T_3$ tốn tổng cộng
$$ O\big( U Q^{5/2} L^2 + x L^3 + x^{1/2} Q U L^2 + x Q U^{-1/2} L^2 + x^{1/2} Q^2 L^3 \big) . $$

*Bước 6: tổng với hai thừa số chưa biết.* Trong $T_4$ ta có $U < m < \frac xU$. Ta cắt thành các khối $M < m \le 2M$ với $M = 2^i U < \frac xU$. Trong một khối, $k \le \frac xM$. Theo @eq:anbv-three-bounds, $A^2 \le \sum_{m \le 2M} \Lambda(m)^2 = O(ML)$ và $B^2 \le \sum_{k \le x/M} \tau(k)^2 = O\big( \frac xM L^3 \big)$. Vậy $AB = O(\sqrt x \, L^2)$, và theo @thm:anls-bilinear một khối tốn $O\big( \sqrt x \, L^3 \big( \sqrt x + Q \sqrt M + Q \sqrt{x/M} + Q^2 \big) \big)$. Bây giờ $\sqrt M$ và $\sqrt{x/M}$ đều không vượt quá $\sqrt{x/U}$, và chúng cũng lập thành các cấp số nhân. Tổng cộng $T_4$ tốn
$$ O\big( x L^4 + x Q U^{-1/2} L^3 + x^{1/2} Q^2 L^4 \big) . $$
Số mũ 4 có gốc ở đây: một thừa số $L^2$ từ $AB$, một $L$ từ giá trị lớn nhất trong sàng lớn, và một $L$ từ số các khối.

*Bước 7: chọn $U$.* Các bước cộng lại cho
$$ S(x, Q) = O\Big( \big( x + x^{1/2} Q^2 + U Q^{5/2} + x^{1/2} Q U + x Q U^{-1/2} \big) L^4 \Big) . $$ {#eq:anbv-before-choice}

Với $Q \le x^{1/3}$, đặt $U = \lfloor x^{1/3} \rfloor$. Khi đó $x^{1/2} Q U \le x^{5/6} Q$, và $x Q U^{-1/2} \le \sqrt2 \, x^{5/6} Q$ vì $U \ge \frac12 x^{1/3}$. Hơn nữa $U Q^{5/2} \le x^{1/3} Q^{3/2} \cdot Q \le x^{5/6} Q$.

Với $x^{1/3} < Q \le x^{1/2}$, đặt $U = \lfloor x^{2/3} Q^{-1} \rfloor$. Bây giờ $x^{1/6} \le x^{2/3} Q^{-1} < x^{1/3}$, nên $U \ge 1$. Ta so sánh với $x^{1/2} Q^2 > x^{7/6}$. Trước hết, $x^{1/2} Q U \le x^{7/6}$. Tiếp theo, $x Q U^{-1/2} \le \sqrt2 \, x^{2/3} Q^{3/2}$, và số này nhỏ hơn $\sqrt2 \, x^{1/2} Q^2$ vì $Q > x^{1/3}$. Số hạng cuối là $U Q^{5/2} \le x^{2/3} Q^{3/2}$, và nó cũng nhỏ hơn $x^{1/2} Q^2$.

Trong cả hai trường hợp, mỗi số hạng không vượt quá một hằng số nhân với một trong ba số hạng của định lý.
:::

Số hạng $x^{5/6} Q$ là điểm cân bằng của hai chi phí. Một $U$ lớn hơn làm cho $T_4$ rẻ hơn, nhưng $T_3$ đắt hơn: ta có $x^{1/2} Q U = x Q U^{-1/2}$ khi $U = x^{1/3}$.

## Bốn phần bằng số

Với $x = 10^6$, bảng cho thấy $\sum \frac{r}{\varphi(r)} \sum^* |T_j(x)|$ trên $1 < r \le Q$. Ta đã lấy $U = V = 100$, nhưng $U = V = 10$ với $Q = 1000$, như trong Bước 7.

| $Q$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | Tổng với $\lvert \psi(x, \chi) \rvert$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 117 | 849 | 1452 | 9914 | 10078 |
| 30 | 1715 | 12794 | 31551 | 177022 | 170347 |
| 100 | 28810 | 251798 | 690145 | 2750469 | 2752864 |
| 1000 | 628757 | 31590015 | 11065309 | 430670814 | 430173017 |

Gần như tất cả nằm trong $T_4$, tổng với hai thừa số chưa biết. Vậy đồng nhất thức không làm cho tổng nhỏ đi. Nó cho tổng một dạng mà ta có một bất đẳng thức. Lệnh `go test -v ./T3/average -run TestParts -args -long` trong thư mục `examples` kiểm tra bảng này trong khoảng 90 giây thời gian bộ xử lý.

::: pitfall pit:anbv-max-inside
Giá trị lớn nhất theo $y$ nằm bên trong tổng theo các đặc trưng, và mỗi $\chi$ có $y$ xấu nhất của riêng nó. Một cận cho từng $y$ cố định là chưa đủ. Trong chứng minh, giá trị lớn nhất tốn một lôgarit, và lôgarit này đã có trong @thm:anls-bilinear.
:::

::: check chk:anbv-mean-value
1. Số hạng nào trong ba số hạng của định lý là lớn nhất với $x = 10^{12}$ và $Q = 10^3$?
2. Chứng minh dùng việc $\chi$ là nguyên thủy ở đâu?
3. Cho $U = 1$ trong @eq:anbv-before-choice. Với những $Q$ nào cận này vẫn tốt hơn cận tầm thường $xQ^2$ một thừa số là lũy thừa của $x$?
:::
