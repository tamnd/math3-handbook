---
title: "Lời giải"
source: content/N16-ergodic-theory/06-continued-fraction-digits/solutions.md
source_hash: "e3033fbd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gkm-opening
1. Ta có $\frac{13}{5} = 2 + \frac35$, $\frac53 = 1 + \frac23$, $\frac32 = 1 + \frac12$ và $\frac21 = 2 + 0$. Các chữ số là $2, 1, 1, 2$. Sau đó quỹ đạo ở tại $0$ và các chữ số dừng lại.
2. Đẳng thức $\lfloor \frac1x \rfloor = 3$ có nghĩa là $3 \le \frac1x < 4$. Vậy $\frac14 < x \le \frac13$.
3. Điều kiện là $\frac1x - 1 = x$, tức là $x^2 + x - 1 = 0$. Vậy $x = \frac{\sqrt 5 - 1}{2} = 0.6180$, với mọi chữ số bằng $1$.
:::

::: answer chk:gkm-convergents
1. Các tử số $p_1, p_2, p_3$ là $1, 15, 16$, và các mẫu số $q_1, q_2, q_3$ là $7, 106, 113$. Cộng thêm $3$ ta được $3 + \frac{16}{113} = \frac{355}{113}$.
2. Ở đây $p_1 = 1$, $q_1 = 2$, $p_2 = 1$ và $q_2 = 3$. Các đầu mút là $\frac13$ và $\frac{1 + 1}{3 + 2} = \frac25$, và độ dài là $\frac{1}{3 \cdot 5} = \frac{1}{15}$. Không đầu mút nào thuộc $I(2, 1) = (\frac13, \frac25)$, vì $a_2 = 1$. Số $\frac13$ chỉ có chữ số $3$, và $\frac25$ có các chữ số $2, 2$.
:::

::: answer chk:gkm-gauss-measure
1. Khoảng này có các đầu mút $\frac{1}{k + 1}$ và $\frac1k$. Vậy $\mu(I(k)) = \log_2 \frac{1 + 1/k}{1 + 1/(k + 1)} = \log_2 \frac{(k + 1)^2}{k (k + 2)}$.
2. Theo @ex:gkm-interval nó là $\log_2 \frac{1 + 3/4}{1 + 2/3} = \log_2 \frac{21}{20} = 0.0704$. Độ dài là $\frac{1}{12} = 0.0833$. Mật độ của $\mu$ nhỏ hơn $1$ trên khoảng này.
3. Tọa độ thứ nhất phải thỏa mãn $Gx = x$ với chữ số $1$, nên $x = \frac{\sqrt 5 - 1}{2}$. Tọa độ thứ hai phải thỏa mãn $y = \frac{1}{1 + y}$, cũng là phương trình ấy. Điểm cần tìm là $\big( \frac{\sqrt 5 - 1}{2}, \frac{\sqrt 5 - 1}{2} \big)$.
:::

::: answer chk:gkm-ergodic
1. Ta có $q_0 = q_1 = 1$, nên $r = 1$ và $h(t) = \frac{2}{(1 + t)^2}$. Tích phân của nó là $2 \big( 1 - \frac12 \big) = 1$.
2. Các mẫu số là $5, 26, 135$, nên khoảng này có độ dài $\frac{1}{135 \cdot 161} = \frac{1}{21735}$. Các điểm có $a_1 = 1$ tạo thành một tập có độ dài $\frac12$. Vậy cận dưới là $\frac12 \cdot \frac12 \cdot \frac{1}{21735} = \frac{1}{86940}$, khoảng $1.15 \cdot 10^{-5}$.
:::

::: answer chk:gkm-statistics
1. Ta có $c_1 + c_2 = \log_2 \big( \frac43 \cdot \frac98 \big) = \log_2 \frac32 = 0.585$.
2. Theo @thm:gkm-lochs ta cần khoảng $\frac{1000}{0.9703} \approx 1031$ chữ số thập phân.
:::

::: answer chk:gkm-kuzmin
1. Với $x = 0$ các trọng số là $\frac{1}{k(k + 1)}$ và các giá trị là $f(\frac1k) = \frac{k}{k + 1}$. Vậy $Pf(0) = \sum_k \frac{1}{(k + 1)^2} = \zeta(2) - 1 = 0.6449$.
2. Ta cần $\theta^n \log 2 < 10^{-3}$, tức là $n > \frac{\log(1000 \log 2)}{-\log \theta} = 23.7$. Vậy theo cận này $24$ bước là đủ. Trong bảng, sai số đã nhỏ hơn $10^{-3}$ ngay từ $n = 4$.
:::

::: answer chk:gkm-borel-bernstein
1. Không: chuỗi $\sum \frac{1}{n^2}$ hội tụ, nên điều đó chỉ xảy ra hữu hạn lần. Với cận hằng $10^6$ chuỗi phân kỳ, nên $a_n \ge 10^6$ xảy ra vô hạn lần với hầu mọi $x$.
2. Cộng @eq:gkm-large theo mọi khoảng hạng $9$. Xác suất nằm giữa $\frac{1}{400}$ và $\frac{2}{100}$.
3. Với $s \le 2$. Khi đó $q^{-s} \ge q^{-2}$, và theo @eq:gkm-error các phân số hội tụ là vô hạn phân số như vậy, thậm chí với mọi số vô tỉ $x$. Với $s > 2$, dùng $\psi(q) = q^{1 - s}$ trong @thm:gkm-khinchin-approx. Chuỗi hội tụ, nên hầu mọi $x$ chỉ có hữu hạn phân số như vậy.
:::

::: answer chk:gkm-exceptions
1. Ở đây $q_n = F_{n+1}$, tăng như $\varphi^n$ với $\varphi = \frac{1 + \sqrt 5}{2}$. Giới hạn là $\log \varphi = 0.4812$.
2. Các số $\sqrt 3$ và $\frac{1 + \sqrt 5}{2}$ là số vô tỉ bậc hai, nên các chữ số của chúng bị chặn và chúng là số xấp xỉ kém. Các chữ số của $e$ không bị chặn, nên $e$ không phải là số xấp xỉ kém.
3. Lấy chữ số ở vị trí $2^j$ bằng $j + 1$ với $j \ge 1$, và mọi chữ số khác bằng $1$. Các chữ số không bị chặn. Trong $n$ vị trí đầu tiên có nhiều nhất $\log_2 n$ vị trí có chữ số khác $1$, và $\frac{\log_2 n}{n} \to 0$.
:::

::: answer chk:gkm-computing
1. Ban đầu $\frac uv = \frac{25}{100}$ và $\frac wz = \frac{26}{100}$. Khi đó $k = \lfloor \frac{100}{26} \rfloor = 3$ và $l = \lfloor \frac{99}{25} \rfloor = 3$, nên chữ số đầu tiên là $3$. Các đầu mút mới là $\frac{22}{26}$ và $\frac{25}{25}$. Bây giờ $k = 1$ và $l = \lfloor \frac{25}{22} \rfloor = 1$, nên chữ số thứ hai là $1$. Đầu mút dưới mới có tử số $25 - 25 = 0$, và thuật toán dừng. Các chữ số $3, 1$ là chắc chắn.
2. Ta có $\frac1x < \frac vu$ chứ không phải $\frac1x = \frac vu$. Nếu $\frac vu$ là số nguyên, thì chữ số đầu tiên nhiều nhất là $\frac vu - 1$, tức là $\lfloor \frac{v - 1}{u} \rfloor$. Nếu $\frac vu$ không phải là số nguyên, hai cách làm tròn cho cùng một kết quả.
3. Sai khác các điểm hữu tỉ, $G^{n+1}x < t$ đúng khi và chỉ khi $G^n x$ nằm trong một trong các khoảng $(\frac{1}{k + t}, \frac1k)$. Các khoảng này rời nhau, và tập các $x$ có $G^n x$ trong khoảng thứ $k$ có độ dài $\Phi_n(\frac1k) - \Phi_n(\frac{1}{k + t})$. Cộng theo $k$.
:::

## Lời giải

::: solution exr:gkm-sqrt2
Đặt $x = \sqrt 2 - 1$. Khi đó $\frac1x = \sqrt 2 + 1 = 2 + x$. Vậy $a_1 = 2$ và $Gx = x$, và mọi chữ số là $2$. Bốn chữ số đầu tiên là $2, 2, 2, 2$.

Chữ số $2$ có tần suất $1$, và mọi chữ số khác có tần suất $0$. Luật Gauss cho $c_2 = 0.1699$ với chữ số $2$. Điều này không mâu thuẫn, vì @cor:gkm-frequencies nói về hầu mọi $x$. Số $\sqrt 2 - 1$ thuộc tập có độ đo không mà hệ quả ấy bỏ ra ngoài.
:::

::: solution exr:gkm-interval-111
Các tử số $p_1, p_2, p_3$ là $1, 1, 2$, và các mẫu số là $1, 2, 3$. Theo @prop:gkm-cylinder các đầu mút là $\frac23$ và $\frac{2 + 1}{3 + 2} = \frac35$. Hạng là số lẻ, nên $\frac23$ là đầu mút phải, và nó không thuộc khoảng này vì $a_3 = 1$. Vậy $I(1, 1, 1) = (\frac35, \frac23)$.

Độ dài là $\frac{1}{3 \cdot 5} = \frac{1}{15}$. Độ đo Gauss là $\log_2 \frac{5/3}{8/5} = \log_2 \frac{25}{24} = 0.0589$.

Độ đo Gauss của $[0, \frac12]$ là $\log_2 \frac32 = 0.5850$, lớn hơn độ dài $\frac12$: mật độ lớn hơn ở gần $0$.
:::

::: solution exr:gkm-ten
Ta có $a_1(x) \ge 10$ khi và chỉ khi $0 < x \le \frac{1}{10}$. Theo @cor:bkh-time-space và @thm:gkm-ergodic, tỉ lệ các chữ số ít nhất bằng $10$ dần tới $\mu((0, \frac{1}{10}]) = \log_2 \frac{11}{10} = 0.1375$ với hầu mọi $x$. Độ dài của tập này chỉ là $0.1$. Độ đo Gauss có nhiều trọng lượng hơn ở gần $0$, nên các chữ số lớn xuất hiện thường xuyên hơn so với điều mà các độ dài gợi ra.
:::

::: solution exr:gkm-pair
Theo @cor:gkm-frequencies tần suất là $\mu(I(1, 1))$. Theo @ex:gkm-interval ta có $I(1, 1) = (\frac12, \frac23)$. Vậy tần suất là $\log_2 \frac{5/3}{3/2} = \log_2 \frac{10}{9} = 0.1520$.

Tỉ lệ các vị trí có chữ số $1$ là $c_1 = 0.4150$. Trong các vị trí này, tỉ lệ các vị trí có một chữ số $1$ ở vị trí kế tiếp là $\frac{0.1520}{0.4150} = 0.3662$. Số này nhỏ hơn $0.4150$. Vậy sau một chữ số $1$, khả năng gặp một chữ số $1$ thấp hơn.
:::

::: solution exr:gkm-arithmetic
Cho $K$ là một số nguyên dương. Hàm $f_K = \min(a_1, K)$ bị chặn, nên nó khả tích. Theo @cor:bkh-time-space và @thm:gkm-ergodic có một tập có độ đo không $Z_K$ với tính chất sau. Với $x \notin Z_K$, các trung bình của $f_K$ dọc theo quỹ đạo dần tới
$$ \int f_K \, d\mu \ge \sum_{k = 1}^K k \, c_k \ge \sum_{k=1}^K \frac{1}{k + 2} . $$
Bước cuối dùng $\log_2(1 + u) \ge u$ với $0 \le u \le 1$. Điều này đúng vì lôgarit là hàm lõm và hai vế bằng nhau tại $0$ và $1$.

Cho $x$ nằm ngoài hợp của mọi $Z_K$, hợp này là một tập có độ đo không. Vì $a_j \ge \min(a_j, K)$, ta có
$$ \liminf_{n \to \infty} \frac1n (a_1 + \dots + a_n) \ge \sum_{k=1}^K \frac{1}{k + 2} $$
với mỗi $K$. Vế phải dần tới $\infty$ khi $K \to \infty$.
:::

::: solution exr:gkm-harmonic
Nghịch đảo của trung bình điều hòa là $\frac1n \sum_{j \le n} \frac{1}{a_j}$. Đây là trung bình của $f(x) = \frac{1}{a_1(x)}$ dọc theo quỹ đạo. Ta có $0 < f \le 1$, nên $f$ khả tích. Theo @cor:bkh-time-space và @thm:gkm-ergodic, với hầu mọi $x$ các trung bình dần tới
$$ \frac1H = \int f \, d\mu = \sum_{k=1}^\infty \frac{c_k}{k} = \sum_{k=1}^\infty \frac1k \log_2 \Big( 1 + \frac{1}{k(k + 2)} \Big) . $$
Tổng này là $0.5729$, và $H = 1.7454$.
:::

::: solution exr:gkm-error-rate
Theo @eq:gkm-error và $q_n \le q_{n+1}$, ta có
$$ \frac{1}{2 q_{n+1}^2} \le \frac{1}{q_n (q_n + q_{n+1})} < \Big\lvert x - \frac{p_n}{q_n} \Big\rvert < \frac{1}{q_n q_{n+1}} \le \frac{1}{q_n^2} . $$
Vậy $\frac1n \log \lvert x - \frac{p_n}{q_n} \rvert$ nằm giữa $-\frac{\log 2}{n} - \frac2n \log q_{n+1}$ và $-\frac2n \log q_n$. Theo @thm:gkm-levy, với hầu mọi $x$ cả $\frac1n \log q_n$ và $\frac1n \log q_{n+1} = \frac{n+1}{n} \cdot \frac{1}{n+1} \log q_{n+1}$ đều dần tới $\frac{\pi^2}{12 \log 2}$. Vậy cả hai cận dần tới $-\frac{\pi^2}{6 \log 2}$.
:::

::: solution exr:gkm-pair-law
Cho $(x, y)$ có phân phối $\widehat\mu$. Theo @prop:gkm-extension $x$ có phân phối $\mu$, và với mỗi $n$ điểm $\widehat{G}^n(x, y) = (G^n x, y_n)$ có phân phối $\widehat\mu$. Vậy trung bình của $f(G^n x, y_n)$ là $\int f \, d\widehat\mu$ với mỗi $n$.

Cho $n \ge 1$. Theo @eq:gkm-extension ta có $y_n = [0; a_n, \dots, a_2, a_1 + y]$. Nếu bắt đầu với $0$ thay cho $y$, ta được $\frac{q_{n-1}}{q_n} = [0; a_n, \dots, a_1]$ theo @eq:gkm-reverse. Cả hai số là các giá trị của $\psi_w$ trên $[0, 1]$ với từ $w = (a_n, \dots, a_1)$. Vậy chúng nằm trong khoảng đóng có các đầu mút của $I(w)$. Khoảng này có độ dài nhiều nhất $F_{n+1}^{-2}$ theo @eq:gkm-length và @prop:gkm-convergents.

Hàm $f$ liên tục đều trên $[0, 1]^2$. Vậy giá trị lớn nhất $\varepsilon_n$ của $\lvert f(u, v) - f(u, v') \rvert$ trên $\lvert v - v' \rvert \le F_{n+1}^{-2}$ dần tới $0$. Trung bình của $f \big( G^n x, \frac{q_{n-1}}{q_n} \big)$ khác $\int f \, d\widehat\mu$ nhiều nhất $\varepsilon_n$, và điều này chứng minh khẳng định.

Lấy một $f$ chỉ phụ thuộc vào tọa độ thứ hai. Mật độ của $\widehat\mu$ đối xứng, nên phân phối giới hạn của $\frac{q_{n-1}}{q_n}$ cũng là $\mu$.
:::

::: solution exr:gkm-quadratic
*Các chữ số lặp lại.* Cho $a_{n+r} = a_n$ với mọi $n > s$, với một $r \ge 1$ nào đó. Khi đó $y = G^s x$ và $G^r y$ có cùng các chữ số, nên $G^r y = y$ theo @prop:gkm-expansion. Gọi $p_r$, $q_r$ là tử số và mẫu số ứng với các chữ số $a_{s+1}, \dots, a_{s+r}$. Phần 2 của @prop:gkm-convergents cho $y = \frac{p_r + p_{r-1} y}{q_r + q_{r-1} y}$, tức là
$$ q_{r-1} y^2 + (q_r - p_{r-1}) y - p_r = 0 . $$
Ở đây $p_r \ge 1$, nên đa thức này của $y$ khác $0$.

Số $x$ là $\psi_w(y)$ với từ $w$ gồm $s$ chữ số đầu tiên. Ma trận của $\psi_w$ có các phần tử nguyên và có định thức $\pm 1$. Vậy $y = \frac{\alpha x + \beta}{\gamma x + \delta}$ với các số nguyên $\alpha, \beta, \gamma, \delta$. Thay vào phương trình và nhân với $(\gamma x + \delta)^2$. Kết quả là $A x^2 + B x + C = 0$ với các số nguyên $A$, $B$, $C$. Chúng không cùng bằng $0$: nếu không, phương trình của $y$ sẽ có vô hạn nghiệm. Nếu $A$ bằng $0$, thì $x$ sẽ là số hữu tỉ. Vậy $A \ne 0$, và $x$ là một số vô tỉ bậc hai.

*Các số vô tỉ bậc hai.* Cho $A x^2 + B x + C = 0$ với các số nguyên và $A \ne 0$. Đặt $f(s, t) = A s^2 + B s t + C t^2$ và $y_n = G^n x$. Theo phần 2 của @prop:gkm-convergents $x$ là thương của $p_n + p_{n-1} y_n$ và $q_n + q_{n-1} y_n$. Vậy $f$ bằng $0$ tại cặp này, và điều đó có nghĩa là
$$ A_n y_n^2 + B_n y_n + C_n = 0 , \qquad A_n = f(p_{n-1}, q_{n-1}) , \quad C_n = f(p_n, q_n) , $$
với một số nguyên $B_n$. Ma trận trong @eq:gkm-matrix có định thức $\pm 1$, nên biệt thức không đổi: $B_n^2 - 4 A_n C_n = B^2 - 4AC$. Số này khác $0$, vì nếu không thì $x = -\frac{B}{2A}$ sẽ là số hữu tỉ. Vậy $A_n$, $B_n$, $C_n$ không cùng bằng $0$.

Theo @eq:gkm-error ta có $p_n = q_n x + \frac{\varepsilon}{q_n}$ với $\lvert \varepsilon \rvert < 1$. Vậy
$$ C_n = q_n^2 (A x^2 + B x + C) + 2 A x \varepsilon + B \varepsilon + \frac{A \varepsilon^2}{q_n^2} , \qquad \lvert C_n \rvert \le 3 \lvert A \rvert + \lvert B \rvert . $$
Với $n \ge 1$ ta có $A_n = C_{n-1}$, nên $A_n$ có cùng cận ấy. Khi đó $B_n^2 = B^2 - 4AC + 4 A_n C_n$ cũng bị chặn. Vậy chỉ có hữu hạn bộ ba $(A_n, B_n, C_n)$. Mỗi bộ ba cho nhiều nhất hai nghiệm, nên các $y_n$ chỉ nhận hữu hạn giá trị. Vậy $G^j x = G^{j+l} x$ với $j \ge 1$ và $l \ge 1$ nào đó. Điều này có nghĩa là $a_{n+l} = a_n$ với mọi $n > j$.
:::

::: solution exr:gkm-periodic
Đặt $B = b_1 b_2 \cdots b_r$, và giả sử chu kỳ bắt đầu sau vị trí $s$. Khi $n > s$, trong $n$ chữ số đầu tiên có $\lfloor \frac{n - s}{r} \rfloor$ chu kỳ đầy đủ. Các chữ số còn lại có số lượng nhiều nhất là $s + r$, và tất cả thuộc một tập hữu hạn. Vậy $\log(a_1 \cdots a_n) = \frac{n - s}{r} \log B + O(1)$. Chia cho $n$: trung bình nhân dần tới $B^{1/r}$, trung bình nhân của chu kỳ.

*Lớn hơn $M$.* Lấy một số nguyên $b > M$ và cho mọi chữ số là $b$. Theo @exr:gkm-quadratic số này là một số vô tỉ bậc hai. Giới hạn là $b > M$.

*Gần $K_0$.* Lấy một chu kỳ có $u$ chữ số $2$ và $v$ chữ số $3$. Lôgarit của giới hạn là $\frac{u \log 2 + v \log 3}{u + v} = (1 - t) \log 2 + t \log 3$ với $t = \frac{v}{u + v}$. Ở đây $t$ có thể là số hữu tỉ bất kỳ trong $[0, 1]$. Vì $2 < K_0 < 3$, có một số thực $t_0 \in (0, 1)$ cho $\log K_0$. Hàm mũ liên tục. Vậy một số hữu tỉ $t$ đủ gần $t_0$ cho một giới hạn cách $K_0$ không quá $10^{-6}$.
:::

::: solution exr:gkm-even
Các chữ số chẵn ứng với tập các điểm $x$ là $\bigcup_j I(2j)$, nên theo @cor:bkh-time-space tỉ lệ của chúng dần tới
$$ \sum_{j \ge 1} c_{2j} = \log_2 \prod_{j=1}^\infty \frac{(2j + 1)^2}{2j (2j + 2)} = \log_2 \prod_{j=1}^\infty \frac{(j + \frac12)^2}{j (j + 1)} . $$
Theo $\Gamma(s + 1) = s \, \Gamma(s)$ tích của $N$ thừa số đầu tiên là
$$ \frac{\Gamma(N + \frac32)^2}{\Gamma(\frac32)^2} \cdot \frac{1}{\Gamma(N + 1) \, \Gamma(N + 2)} . $$
Đặt $n = N + 1$. Khi đó $\Gamma(N + 2) = n \, \Gamma(n)$. Vậy tích này là $\Gamma(\frac32)^{-2}$ nhân với bình phương của $\frac{\Gamma(n + 1/2)}{\Gamma(n)} n^{-1/2}$, và đại lượng này dần tới $1$. Vì $\Gamma(\frac32) = \frac12 \Gamma(\frac12) = \frac{\sqrt \pi}{2}$ (@ex:tech-gamma-half), tích vô hạn là $\frac4\pi$.

Tỉ lệ các chữ số chẵn là $\log_2 \frac4\pi = 0.3485$. Khoảng $65$ phần trăm các chữ số là số lẻ.
:::

::: solution exr:gkm-bounded
Dịch đi một số nguyên không làm thay đổi gì, nên cho $x \in X$. Đặt $\delta(q) = \min_p \lvert x - \frac pq \rvert$. Các chữ số là số nguyên, nên $a_n \le M$ với mọi $n$ từ một $n_0$ nào đó trở đi, và $a_n = M$ với vô hạn $n$.

*Cận trên.* Với mỗi $n$ có $a_{n+1} = M$ ta có $q_n^2 \, \delta(q_n) < \frac1M$ theo @eq:gkm-error. Có vô hạn $q_n$ như vậy, và $q_n \to \infty$.

*Cận dưới.* Cho $Q > q_{n_0}$ là một số nguyên. Khoảng cách từ $x$ đến các phân số có mẫu số nhỏ hơn $Q$ có một giá trị nhỏ nhất $\delta > 0$. Cho $\frac pq$ là một phân số với $q^2 \delta \ge 1$, và cho $\frac{p'}{q'}$ là cùng số ấy ở dạng tối giản, nên $q' \le q$.

- Nếu $q' < Q$, thì $q^2 \lvert x - \frac pq \rvert \ge q^2 \delta \ge 1$.
- Nếu $q' \ge Q$ và phân số này là một phân số hội tụ $\frac{p_n}{q_n}$, thì $n > n_0$ và $a_{n+1} \le M$. Vậy $q^2 \lvert x - \frac pq \rvert \ge q_n^2 \lvert x - \frac{p_n}{q_n} \rvert \ge \frac{1}{M + 2}$ theo @eq:gkm-error.
- Nếu $q' \ge Q$ và phân số này không phải là phân số hội tụ, thì $q^2 \lvert x - \frac pq \rvert \ge \frac12$ theo @lem:gkm-legendre.

Vì $M \ge 1$, ta có $\frac{1}{M + 2} < \frac12$. Vậy $q^2 \delta(q) \ge \frac{1}{M + 2}$ với mọi $q$ đủ lớn.

Nếu $a_n \le M$ với mọi $n \ge 1$, hai trường hợp cuối bao gồm mọi phân số, không cần $Q$. Vậy cận $\frac{1}{(M + 2) q^2}$ đúng cho tất cả chúng.
:::

::: solution exr:gkm-log
Đặt $b_1 = 1$ và $b_{n+1} = n \log 4$ với $n \ge 1$. Mọi số này ít nhất là $1$, và $\sum \frac{1}{b_n} = \infty$. Theo @thm:gkm-borel-bernstein hầu mọi $x$ có $a_{n+1} \ge n \log 4$ với vô hạn $n$.

Theo @thm:gkm-levy hầu mọi $x$ có $\frac1n \log q_n \to 1.18657$, và số này nhỏ hơn $\log 4 = 1.386$. Vậy $\log q_n \le n \log 4$ với mọi $n$ đủ lớn. Với các $n$ có cả hai tính chất, @eq:gkm-error cho
$$ \Big\lvert x - \frac{p_n}{q_n} \Big\rvert < \frac{1}{a_{n+1} q_n^2} \le \frac{1}{n \log 4 \cdot q_n^2} \le \frac{1}{q_n^2 \log q_n} . $$
Đây là vô hạn phân số khác nhau.
:::

::: solution exr:gkm-monotone
Cho $f$ là một hàm không giảm trên $[0, 1]$. Nó bị chặn. Cho $0 \le x < x' \le 1$ và đặt $u_k = f(\frac{1}{k + x})$. Khi đó $f(\frac{1}{k + x'}) \le u_k$, nên $Pf(x') \le \sum_k \pi_k(x') \, u_k$. Các $u_k$ không tăng theo $k$. Gọi $u$ là giới hạn của chúng. Với $s_k = \pi_1 + \dots + \pi_k \to 1$, phép lấy tổng từng phần cho
$$ \sum_k \pi_k(x') \, u_k = u + \sum_k s_k(x') (u_k - u_{k+1}) \le u + \sum_k s_k(x) (u_k - u_{k+1}) = Pf(x) . $$
Bất đẳng thức đúng vì $u_k - u_{k+1} \ge 0$ và $s_k = \frac{k}{k + 1 + x}$ giảm theo $x$ (@eq:gkm-weights). Vậy $Pf$ không tăng. Với $-f$ thay cho $f$ ta thấy rằng $Pf$ không giảm nếu $f$ không tăng.

Mật độ của $m$ đối với $\mu$ là $f_0(x) = (1 + x) \log 2$, một hàm tăng. Vậy $f_n = P^n f_0$ không giảm với $n$ chẵn và không tăng với $n$ lẻ. Theo chứng minh của @thm:gkm-kuzmin ta có
$$ D_n(t) = m \{ G^n x < t \} - \log_2(1 + t) = \int_0^t (f_n - 1) \, d\mu , \qquad D_n(0) = D_n(1) = 0 . $$
Cho $n$ chẵn. Khi đó $f_n - 1$ không giảm. Vậy nó nhiều nhất là $0$ cho tới một điểm nào đó và ít nhất là $0$ sau điểm ấy. Vậy $D_n$ lúc đầu không tăng rồi sau đó không giảm. Cả hai giá trị ở đầu mút là $0$, nên $D_n \le 0$. Với $n$ lẻ các dấu ngược lại, và $D_n \ge 0$. Vậy $D_n(t)$ có dấu $(-1)^{n+1}$ hoặc bằng $0$.
:::

::: solution exr:gkm-largest
*Các chữ số có khoảng trống ở giữa.* Cho $I = I(w)$ có hạng $r$. Lấy $\mu$ thu hẹp trên $I$ và chia cho $\mu(I)$. Theo chứng minh của @cor:gkm-mixing, ảnh của độ đo này qua $G^r$ có một mật độ $f$ đối với $\mu$. Theo công thức ở đó và @eq:gkm-derivative nó là một hằng số nhân với
$$ \frac{1 + t}{(1 + \psi_w(t)) (q_r + q_{r-1} t)^2} = \frac{1 + t}{\big( (q_r + p_r) + (q_{r-1} + p_{r-1}) t \big) (q_r + q_{r-1} t)} . $$
Đạo hàm của $\log f$ là $\frac{1}{1 + t}$ trừ đi hai số hạng. Mỗi số hạng trong hai số hạng ấy nằm giữa $0$ và $1$, vì $q_{r-1} \le q_r$ và $q_{r-1} + p_{r-1} \le q_r + p_r$. Vậy $\lvert (\log f)' \rvert \le 2$. Tích phân của $f$ là $1$, nên $f = 1$ tại một điểm nào đó. Điều này cho $f \le e^2$ và $\lvert f' \rvert \le 2 e^2 < 15$. Theo @thm:gkm-kuzmin, với mỗi $g \ge 0$ và mỗi tập Borel $B$, ta có
$$ \lvert \mu(A \cap G^{-(r + g)}B) - \mu(A) \mu(B) \rvert \le 15 \, \theta^g \mu(A) \mu(B) \qquad (*) $$
với $A = I$. Ta cộng các bất đẳng thức như vậy. Vậy $(*)$ đúng với mỗi $A$ là một hợp các khoảng hạng $r$.

*Các biến cố.* Cố định $s > 0$ và đặt $N = \lfloor \frac{s n}{\log 2} \rfloor + 1$. Đặt $A_j = \{ a_j \ge N \}$ và $p = \mu(A_j) = \log_2(1 + \frac1N)$. Khi đó $n p \to \frac1s$. Ta cần giới hạn của độ đo của $V = \{ L_n < N \}$, biến cố không có $A_j$ nào với $j \le n$ xảy ra. Theo $(*)$ với $g = 0$ ta có $\mu(A_i \cap A_j) \le 16 p^2$ với $i < j$.

*Các khối.* Cố định $k$, và đặt $l = \lfloor \frac nk \rfloor$ và $g = \lfloor \sqrt n \rfloor$. Với $i = 1, \dots, k$ gọi $V_i$ là biến cố không có $A_j$ nào xảy ra với $(i - 1) l < j \le i l - g$. Tập $V_1 \cap \dots \cap V_i$ là một hợp các khoảng hạng $i l - g$, sai khác các điểm hữu tỉ, và $V_{i+1} = G^{-i l} V_1$. Vậy ta dùng $(*)$ trong $k - 1$ bước và được
$$ \lvert \mu(V_1 \cap \dots \cap V_k) - \mu(V_1)^k \rvert \le 15 k \, \theta^g \to 0 \qquad (n \to \infty) . $$
Có nhiều nhất $k g + k$ vị trí nằm ngoài các khối, và $(k g + k) p \to 0$. Vậy $\mu(V) - \mu(V_1)^k \to 0$.

*Một khối.* Xác suất để ít nhất một $A_j$ trong khối đầu tiên xảy ra nhiều nhất là $l p$. Nó ít nhất là $(l - g) p - \sum_{i < j \le l} \mu(A_i \cap A_j) \ge (l - g) p - 8 l^2 p^2$. Vì $l p \to \frac{1}{k s}$ và $g p \to 0$, mọi điểm giới hạn của $\mu(V_1)$ nằm giữa $1 - \frac{1}{k s}$ và $1 - \frac{1}{k s} + \frac{8}{k^2 s^2}$. Vậy với $k > \frac1s$, mọi điểm giới hạn của $\mu(V)$ nằm giữa
$$ \Big( 1 - \frac{1}{k s} \Big)^k \qquad \text{và} \qquad \Big( 1 - \frac{1}{k s} + \frac{8}{k^2 s^2} \Big)^k . $$
Điều này đúng với mỗi $k$ như vậy. Khi $k \to \infty$ cả hai cận dần tới $e^{-1/s}$. Vậy $\mu(V) \to e^{-1/s}$. Cuối cùng, $L_n \le \frac{s n}{\log 2}$ có cùng nghĩa với $L_n < N$, vì $L_n$ là một số nguyên.
:::

::: solution exr:gkm-nearest
Đặt $h(x) = \frac{1}{\varphi + x} + \frac{1}{\varphi^2 - x}$. Ta có $\lvert T'(x) \rvert = x^{-2}$. Vậy theo @prop:mps-transfer ta phải chỉ ra rằng tổng của $x^2 h(x)$ trên các nghịch ảnh $x$ của hầu mọi $y$ là $h(y)$.

*Các nghịch ảnh.* Cho $0 < y < \frac12$. Ta có $Tx = y$ khi và chỉ khi $\frac1x = k + y$ hoặc $\frac1x = k - y$ với một số nguyên $k$. Vì $x \le \frac12$, ta cần $\frac1x \ge 2$. Vậy $k \ge 2$ trong trường hợp thứ nhất và $k \ge 3$ trong trường hợp thứ hai.

*Một số hạng.* Đặt $x = \frac1s$. Với $\varphi^2 = \varphi + 1$, ta có
$$ \frac{1}{s^2} \cdot \frac{1}{\varphi + \frac1s} = \frac{1}{s (\varphi s + 1)} = \frac1s - \frac{1}{s + \varphi^{-1}} , \qquad \frac{1}{s^2} \cdot \frac{1}{\varphi^2 - \frac1s} = \frac{1}{s (\varphi^2 s - 1)} = \frac{1}{s - \varphi^{-2}} - \frac1s . $$
Đặt $u(s) = \frac{1}{s - \varphi^{-2}}$. Ta có $\varphi^{-1} + \varphi^{-2} = 1$. Vậy tổng của hai số hạng là $\frac{1}{s - \varphi^{-2}} - \frac{1}{s + \varphi^{-1}} = u(s) - u(s + 1)$.

*Tổng.* Cả hai chuỗi là tổng lồng nhau, và $u(s) \to 0$. Vì $\varphi^{-2} = 2 - \varphi$, chúng cho
$$ u(2 + y) + u(3 - y) = \frac{1}{\varphi + y} + \frac{1}{1 + \varphi - y} = h(y) . $$
Vậy mật độ này là bất biến.

*Hằng số.* Tích phân của $h$ trên $[0, \frac12]$ là $\log \frac{\varphi + 1/2}{\varphi} + \log \frac{\varphi^2}{\varphi^2 - 1/2}$. Vì $\varphi^2 - \frac12 = \varphi + \frac12$, tích phân này là $\log \varphi$. Vậy mật độ trong bài tập là mật độ của một độ đo xác suất.
:::

::: solution exr:gkm-cube-root
Hàm `CubeRootFraction` trong `examples/N16/gauss/gauss.go` tìm các chữ số thập phân. Phần nguyên của căn bậc ba của $2 \cdot 10^{3n}$ là $1$ rồi đến $n$ chữ số thập phân đầu tiên của $\sqrt[3]{2}$. Bỏ chữ số $1$ đi và đưa phần còn lại cho `Digits`, với $d = 10^n$. Với $n = 10^4$ kết quả có $9782$ chữ số sau chữ số $1$ đầu tiên. Vậy một chữ số thập phân xác định $0.9782$ chữ số, còn con số của Lochs là $0.9703$.

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| tỉ lệ | 0.4173 | 0.1676 | 0.0951 | 0.0636 | 0.0420 |
| $c_k$ | 0.4150 | 0.1699 | 0.0931 | 0.0589 | 0.0406 |

Trung bình nhân là $2.6534$, so với $K_0 = 2.6855$. Giá trị của $\frac1n \log q_n$ là $1.1767$, so với $1.1866$. Chữ số lớn nhất là $12737$, ở vị trí $1990$. Mọi giá trị đều gần các giới hạn. Tính đến vị trí này, các thống kê ấy không cho thấy khác biệt nào so với một số ngẫu nhiên. Điều này không chứng minh gì về các giới hạn.
:::

::: solution exr:gkm-lean
```lean
import Mathlib.Tactic

/-- `num a n` is `p (n - 1)`: it starts with `p (-1) = 1` and `p 0 = 0`. -/
def num (a : ℕ → ℤ) : ℕ → ℤ
  | 0 => 1
  | 1 => 0
  | n + 2 => a (n + 1) * num a (n + 1) + num a n

/-- `den a n` is `q (n - 1)`: it starts with `q (-1) = 0` and `q 0 = 1`. -/
def den (a : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | 1 => 1
  | n + 2 => a (n + 1) * den a (n + 1) + den a n

theorem num_den_det (a : ℕ → ℤ) (n : ℕ) :
    num a n * den a (n + 1) - num a (n + 1) * den a n = (-1) ^ n := by
  induction n with
  | zero => simp [num, den]
  | succ n ih =>
    rw [pow_succ, ← ih]
    simp only [num, den]
    ring
```

Lean đếm từ $0$, nên `num a n` là $p_{n-1}$ và `den a n` là $q_{n-1}$. Hai dòng đầu tiên của mỗi định nghĩa là các giá trị với $n = -1$ và $n = 0$, và dòng thứ ba là @eq:gkm-recurrence. Chứng minh là một phép quy nạp. Bước đầu là $1 \cdot 1 - 0 \cdot 0 = 1$. Trong bước quy nạp, công thức truy hồi cho $p_n q_{n+1} - p_{n+1} q_n = p_n q_{n-1} - p_{n-1} q_n$, vì các số hạng có $a_{n+1}$ triệt tiêu. Tactic `ring` làm việc này. Đẳng thức này không đòi hỏi các chữ số là số dương.

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
