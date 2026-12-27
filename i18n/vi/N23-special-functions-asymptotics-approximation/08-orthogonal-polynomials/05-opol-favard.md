---
title: "Từ hệ thức truy hồi trở về độ đo"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/05-opol-favard.md
source_hash: "c1932c81"
translator: agent
reviewed_by: ""
---

Một độ đo cho hai dãy số, $a_n > 0$ và $b_n \in \mathbb{R}$. Bây giờ ta đi theo chiều ngược lại. Ta chọn hai dãy bất kỳ như vậy và hỏi có độ đo nào ứng với chúng hay không. Các quy tắc Gauss chỉ ra cách tìm. Quy tắc với $N$ nút chỉ phụ thuộc vào ma trận $J_N$, và bản thân quy tắc là một độ đo có $N$ khối lượng điểm. Nếu ta cho $N \to \infty$ thì các khối lượng điểm phải tiến gần đến độ đo cần tìm. Đối với giới hạn này, ta cần một bổ đề về tính compact.

## Một bổ đề chọn

::: lemma lem:opol-selection (Bổ đề chọn) {lean="none: ta không tìm thấy định lý chọn nào cho các hàm đơn điệu trong Mathlib"}
Cho $C \ge 0$, và cho $F_1, F_2, \dots$ là các hàm không giảm từ $\mathbb{R}$ vào $[-C, C]$. Khi đó có một dãy con hội tụ tại mỗi điểm của $\mathbb{R}$. Giới hạn là một hàm không giảm từ $\mathbb{R}$ vào $[-C, C]$.
:::

::: proof
Câu cuối cùng là hiển nhiên đối với mỗi giới hạn. Theo @prop:asc-diagonal, có một dãy con hội tụ tại mọi điểm hữu tỉ. Ta lại gọi dãy con này là $(F_k)$, và gọi giới hạn của dãy là $G \colon \mathbb{Q} \to [-C, C]$. Với $x$ thực, đặt
$$ H(x) = \sup \{ G(q) : q \in \mathbb{Q}, \; q < x \} . $$
Hàm $H$ không giảm.

*Các điểm liên tục.* Giả sử $H$ liên tục tại $x$, và cho $\varepsilon > 0$. Có $\delta > 0$ sao cho $H(x - \delta) \ge H(x) - \varepsilon$ và $H(x + \delta) \le H(x) + \varepsilon$. Ta chọn các số hữu tỉ $q \in (x - \delta, x)$ và $r \in (x, x + \delta)$. Khi đó $G(q) \ge H(x - \delta) \ge H(x) - \varepsilon$ và $G(r) \le H(x + \delta) \le H(x) + \varepsilon$. Từ $F_k(q) \le F_k(x) \le F_k(r)$ ta thấy rằng mọi điểm giới hạn của dãy $(F_k(x))$ nằm trong $[H(x) - \varepsilon, H(x) + \varepsilon]$. Vậy $F_k(x) \to H(x)$.

*Các điểm còn lại.* Một hàm đơn điệu có không quá đếm được điểm gián đoạn (@prop:monotone-discontinuities-countable). Ta áp dụng @prop:asc-diagonal một lần nữa, cho $(F_k)$ và tập đếm được các điểm này. Dãy con mới cũng hội tụ tại các điểm đó.
:::

Nếu các hàm chỉ được cho trên $[0, \infty)$ thì ta mở rộng mỗi hàm sang bên trái bằng hằng số $F_n(0)$. Vậy bổ đề cũng đúng với các hàm không giảm trên $[0, \infty)$. Chương 10 dùng bổ đề ở dạng này.

## Định lý Favard

::: theorem thm:opol-favard (Favard) {lean="none: Mathlib không có đa thức trực giao của một độ đo"}
Cho $b_0, b_1, \dots$ là các số thực và cho $a_1, a_2, \dots$ là các số dương. Đặt $p_{-1} = 0$, $p_0 = 1$, và gọi $p_1, p_2, \dots$ là các đa thức thỏa mãn
$$ a_{n+1} \, p_{n+1}(x) = (x - b_n) \, p_n(x) - a_n \, p_{n-1}(x) \qquad (n \ge 0) . $$ {#eq:opol-favard}

1. Có một độ đo $\mu$ với hai tính chất của @sec:opol-recurrence và $\mu(\mathbb{R}) = 1$, sao cho $p_0, p_1, \dots$ là các đa thức trực chuẩn của $\mu$.
2. Nếu $a_n \le A$ và $|b_n| \le B$ với mọi $n$ thì chỉ có một độ đo như vậy. Giá của độ đo này chứa trong $[-L, L]$ với $L = B + 2A$.
:::

Đây là **định lý Favard**. Chứng minh xây dựng các độ đo $\mu_N$ chỉ có hữu hạn điểm. Sau đó chứng minh chỉ ra rằng các độ đo này có một giới hạn, và rằng không khối lượng nào và không mômen nào bị mất.

::: proof
Theo @eq:opol-favard, đa thức $p_n$ có bậc $n$ và hệ số đầu $1/(a_1 \cdots a_n) > 0$.

*Các độ đo $\mu_N$.* Cho $N \ge 1$ và gọi $J = J_N$ là ma trận của @eq:opol-jacobi-matrix. Ma trận này thực và đối xứng, nên $J = Q \Lambda Q^T$ với một ma trận trực giao $Q$ và một ma trận đường chéo $\Lambda$ có các phần tử $t_1, \dots, t_N$ (@thm:spectral-real). Gọi $\mu_N$ là độ đo có khối lượng $Q_{1k}^2$ tại $t_k$ với $k = 1, \dots, N$, trong đó các khối lượng tại những điểm trùng nhau được cộng lại. Khi đó với mỗi đa thức $f$
$$ \int f \, d\mu_N = \sum_{k=1}^N Q_{1k}^2 \, f(t_k) = e_1^T \, f(J) \, e_1 . $$ {#eq:opol-spectral-measure}
Nói riêng, $\mu_N(\mathbb{R}) = 1$. Ta khẳng định rằng $p_j(J) \, e_1 = e_{j+1}$ với $0 \le j \le N - 1$. Khẳng định đúng với $j = 0$. Nếu khẳng định đúng đến $j \le N - 2$ thì $J e_{j+1} = a_j e_j + b_j e_{j+1} + a_{j+1} e_{j+2}$, không có số hạng đầu khi $j = 0$. Cùng với @eq:opol-favard, ta được $a_{j+1} \, p_{j+1}(J) \, e_1 = J e_{j+1} - b_j e_{j+1} - a_j e_j = a_{j+1} e_{j+2}$. Khẳng định được chứng minh. Vì $p_i(J)$ đối xứng nên
$$ \int p_i \, p_j \, d\mu_N = (p_i(J) e_1)^T (p_j(J) e_1) = \begin{cases} 1 & \text{nếu } i = j , \\ 0 & \text{nếu } i \ne j , \end{cases} \qquad (0 \le i, j \le N - 1) . $$ {#eq:opol-orth-finite}

*Các mômen.* Ta viết $x^m = \sum_{j=0}^m c_{mj} \, p_j$. Nếu $N \ge m + 1$ thì @eq:opol-orth-finite với $i = 0$ cho $\int x^m \, d\mu_N = c_{m0}$. Số này không phụ thuộc $N$. Ta gọi số này là $s_m$.

*Giới hạn.* Đặt $F_N(x) = \mu_N((-\infty, x])$. Theo @lem:opol-selection, một dãy con hội tụ tại mỗi điểm đến một hàm không giảm $G$ nhận giá trị trong $[0, 1]$. Từ đây trở đi, $N$ chạy trên dãy con này. Hàm $F(x) = \lim_{y \to x+} G(y)$ không giảm và liên tục phải, và $F = G$ tại mỗi điểm mà $G$ liên tục. Gọi $E$ là tập các điểm này. Phần bù của $E$ đếm được. Theo @thm:omeas-stieltjes, có một độ đo Borel $\mu$ sao cho $\mu((c, d]) = F(d) - F(c)$ với $c < d$. Vậy
$$ \mu_N((c, d]) \to \mu((c, d]) \qquad \text{với } c < d \text{ thuộc } E . $$ {#eq:opol-interval-limit}

*Khối lượng.* Cho $R > 0$ và $N \ge 3$. Theo bất đẳng thức Markov (@prop:lint-markov), $\mu_N(\{ |x| \ge R \}) \le s_2/R^2$. Vậy $\mu_N((-R, R]) \ge 1 - s_2/R^2$. Với $\pm R \in E$, qua giới hạn ta được $1 \ge \mu((-R, R]) \ge 1 - s_2/R^2$. Khi $R \to \infty$ ta được $\mu(\mathbb{R}) = 1$.

*Các mômen của giới hạn.* Cố định $m \ge 0$. Cho $R \ge 1$ với $\pm R \in E$, và cho $\varepsilon > 0$. Ta chọn các điểm $-R = t_0 < t_1 < \dots < t_l = R$ thuộc $E$ sao cho $x^m$ thay đổi không quá $\varepsilon$ trên mỗi khoảng $(t_{i-1}, t_i]$. Gọi $g$ là hàm bậc thang có giá trị $t_i^m$ trên $(t_{i-1}, t_i]$. Theo @eq:opol-interval-limit, $\int g \, d\mu_N \to \int g \, d\mu$, và $g$ khác $x^m$ không quá $\varepsilon$ trên $(-R, R]$. Vì $\varepsilon$ tùy ý nên
$$ \int_{(-R, R]} x^m \, d\mu_N \to \int_{(-R, R]} x^m \, d\mu . $$ {#eq:opol-truncated}
Với $|x| \ge R \ge 1$ ta có $|x|^m \le x^{2m+2}/R$. Vậy với $N \ge 2m + 3$, tích phân ở vế trái khác $s_m$ không quá $s_{2m+2}/R$. Qua giới hạn ta được
$$ \Big| \int_{(-R, R]} x^m \, d\mu - s_m \Big| \le \frac{s_{2m+2}}{R} . $$
Với $m$ chẵn và $R \to \infty$, bất đẳng thức này chỉ ra rằng $\int x^m \, d\mu = s_m < \infty$ (@thm:mct-monotone). Vậy $\int |x|^m \, d\mu < \infty$ với mọi $m$, và khi đó $R \to \infty$ cho $\int x^m \, d\mu = s_m$ với mọi $m$.

*Kết thúc phần 1.* Với mỗi đa thức $p$, ta có $\int p \, d\mu = \int p \, d\mu_N$ với mọi $N$ đủ lớn. Vậy theo @eq:opol-orth-finite, các $p_j$ trực chuẩn đối với $\mu$. Giá của $\mu$ là tập vô hạn. Thật vậy, nếu giá có $M$ điểm thì có một đa thức $q \ne 0$ bậc $M$ triệt tiêu trên giá. Với $q = \sum c_j \, p_j$ ta sẽ có $0 = \int q^2 \, d\mu = \sum c_j^2 > 0$. Vậy $\mu$ có hai tính chất đã nêu, và theo @thm:opol-recurrence, các $p_j$ là các đa thức trực chuẩn của $\mu$.

*Phần 2.* Cho $\nu$ là một độ đo bất kỳ như trong phần 1. Vì $\int p_j \, d\nu = \int p_0 \, p_j \, d\nu = 0$ với $j \ge 1$ nên các mômen của $\nu$ là các số $s_m = c_{m0}$. Theo @eq:opol-spectral-measure, $s_m = e_1^T J_N^m e_1$ khi $N$ lớn. Ma trận $J_N$ là tổng của một ma trận đường chéo và hai ma trận mà mỗi ma trận dời các phần tử của một vectơ rồi nhân chúng với các số $a_n$. Vậy $|J_N v| \le (B + A + A) |v|$ với mỗi vectơ $v$, và $|s_m| \le L^m$. Cho $r > L$. Khi đó với mọi $k$
$$ \nu(\{ |x| \ge r \}) \le \frac{s_{2k}}{r^{2k}} \le \Big( \frac Lr \Big)^{2k} . $$
Khi $k \to \infty$, ta được $\nu(\{ |x| \ge r \}) = 0$. Vậy giá của $\nu$ chứa trong $[-L, L]$.

Bây giờ cho $\mu$ và $\nu$ là hai độ đo như vậy. Hai độ đo này có cùng các mômen, nên cho cùng một tích phân đối với mỗi đa thức. Theo định lý Weierstrass (@thm:weierstrass-approximation), chúng cho cùng một tích phân đối với mỗi hàm liên tục trên $[-L, L]$. Cho $c \in \mathbb{R}$, và gọi $f_\delta$ là hàm bằng 1 trên $(-\infty, c]$, bằng 0 trên $[c + \delta, \infty)$ và tuyến tính ở giữa. Khi $\delta \to 0$, định lý hội tụ bị trội (@thm:mct-dominated) cho $\mu((-\infty, c]) = \nu((-\infty, c])$. Theo @thm:omeas-stieltjes, $\mu = \nu$.
:::

Độ đo $\mu_N$ không phải là mới. Theo @eq:opol-orth-finite, độ đo này cho mọi tích $p_i \, p_j$ với $i, j \le N - 1$ cùng tích phân như $\mu$, và các điểm của $\mu_N$ là các không điểm của $p_N$ (@prop:opol-jacobi-matrix). Đây là quy tắc Gauss của $\mu$ với $N$ nút.

## Các độ đo khác nhau có cùng các mômen

Đối với các dãy không bị chặn, độ đo không nhất thiết duy nhất. Stieltjes đã tìm ra ví dụ sau.

::: proposition prop:opol-stieltjes (Ví dụ của Stieltjes) {lean="none: Mathlib không có ví dụ nào về bài toán mômen không xác định"}
Với $-1 \le \varepsilon \le 1$, đặt
$$ w_\varepsilon(x) = x^{-\ln x} \big( 1 + \varepsilon \sin(2\pi \ln x) \big) \qquad (x > 0) . $$ {#eq:opol-stieltjes}
Khi đó $w_\varepsilon \ge 0$, và với mỗi số nguyên $n \ge 0$ và mỗi $\varepsilon$
$$ \int_0^\infty x^n \, w_\varepsilon(x) \, dx = \sqrt\pi \; e^{(n+1)^2/4} . $$ {#eq:opol-stieltjes-moments}
:::

::: proof
Ta thay $x = e^t$. Khi đó $x^{-\ln x} = e^{-t^2}$ và $dx = e^t \, dt$, và tích phân là
$$ \int_{-\infty}^\infty e^{(n+1)t - t^2} \big( 1 + \varepsilon \sin(2\pi t) \big) \, dt . $$
Bây giờ đặt $t = s + \frac{n+1}{2}$. Số mũ trở thành $-s^2 + \frac{(n+1)^2}{4}$, và $\sin(2\pi t) = \sin(2\pi s + (n+1)\pi) = (-1)^{n+1} \sin(2\pi s)$. Hàm $e^{-s^2} \sin(2\pi s)$ là hàm lẻ, nên có tích phân bằng 0. Phần còn lại là tích phân Gauss (@thm:gaussian-integral).
:::

@fig:opol-stieltjes cho thấy hai trong số các hàm trọng này. Hai hàm trông khác nhau, nhưng không đa thức nào thấy được sự khác nhau. Mọi độ đo $w_\varepsilon(x) \, dx$ có cùng các đa thức $p_n$, cùng các số $a_n$ và $b_n$, và cùng các quy tắc Gauss. Ở đây $a_1 = 1.705$, $a_2 = 5.875$, $a_3 = 17.70$, $a_4 = 50.77$ và $a_5 = 142.2$, và các tỉ số giảm dần tới $e$. Vậy dãy không bị chặn, và phần 2 của @thm:opol-favard không áp dụng được.

::: figure fig:opol-stieltjes {fig=n23-opol-stieltjes width=0.85}
Các hàm trọng $w_0(x) = x^{-\ln x}$ và $w_1(x) = w_0(x) (1 + \sin(2\pi \ln x))$ với $0 < x \le 6$. Hai hàm này có cùng các mômen mọi bậc.
:::

**Bài toán mômen** đòi hỏi tìm mọi độ đo có các mômen $s_0, s_1, s_2, \dots$ cho trước. Bây giờ ta có thể nói khi nào có một độ đo như vậy với giá vô hạn. Nếu $\mu$ là một độ đo như thế thì
$$ \sum_{i,j=0}^N s_{i+j} \, c_i \, c_j = \int \Big( \sum_{i=0}^N c_i x^i \Big)^2 d\mu > 0 $$ {#eq:opol-moment-condition}
với mọi $N$ và mọi số thực $c_0, \dots, c_N$ không đồng thời bằng 0. Điều kiện này cũng là điều kiện đủ, vì theo đó $\langle x^i, x^j \rangle = s_{i+j}$ xác định một tích trong trên các đa thức. Phần đại số của @sec:opol-recurrence chỉ dùng tích trong này, nên cho các đa thức $p_n$ và một hệ thức truy hồi với $a_n > 0$. @thm:opol-favard cho một độ đo có các đa thức này, sai khác thừa số $\sqrt{s_0}$, và $s_0$ lần độ đo này có các mômen $s_n$. Bài toán được gọi là *xác định* (determinate) nếu chỉ có một độ đo, và *không xác định* (indeterminate) nếu có nhiều hơn một độ đo. Theo @prop:opol-stieltjes, các số $e^{(n+1)^2/4}$ cho một bài toán không xác định. Một hệ thức truy hồi bị chặn cho một bài toán xác định. Điều kiện $\sum \frac{1}{a_n} = \infty$ cũng đủ để bài toán xác định, và @exr:opol-carleman chứng minh điều đó.

::: check chk:opol-favard
1. Độ đo nào ứng với $b_n = 0$ với mọi $n$, $a_1 = \frac{1}{\sqrt2}$ và $a_n = \frac12$ với $n \ge 2$? Đó có phải là độ đo duy nhất hay không?
2. Trong chứng minh của @thm:opol-favard, vì sao chưa đủ nếu chỉ có $\int f \, d\mu_N \to \int f \, d\mu$ đối với các hàm liên tục $f$ triệt tiêu ở ngoài một khoảng bị chặn? Cận $s_{2m+2}/R$ bổ sung điều gì?
3. Đặt $f(x) = \sin(2\pi \ln x)$. Các quy tắc Gauss với $n$ nút của $w_0(x) \, dx$ và của $w_1(x) \, dx$ có cùng hội tụ hay không, mỗi quy tắc đến tích phân của $f$ đối với hàm trọng của mình?
:::
