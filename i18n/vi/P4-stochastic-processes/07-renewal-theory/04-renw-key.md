---
title: Định lý Blackwell và định lý đổi mới then chốt
source: content/P4-stochastic-processes/07-renewal-theory/04-renw-key.md
source_hash: "a542166d"
translator: agent
reviewed_by: ""
---

Ở xa thời điểm bắt đầu, một cửa sổ $(t, t + h]$ nên chứa trung bình $h / \mu$ lần đổi mới. Có một trở ngại. Nếu mọi tuổi thọ đều là một số nguyên ngày, thì một cửa sổ dài một giờ có thể trống trong mọi ngày.

::: definition def:renw-arithmetic (Phân phối có dạng lưới)
Phân phối của $X > 0$ là một *phân phối có dạng lưới* nếu $\mathbb{P}(X \in \{d, 2d, 3d, \ldots\}) = 1$ với một $d > 0$ nào đó. Số $d$ lớn nhất như vậy là *bước* của phân phối. Trong trường hợp ngược lại, phân phối *không có dạng lưới*.
:::

::: lean def:renw-arithmetic
:::

Số $d$ lớn nhất tồn tại: nếu $\mathbb{P}(X = x_0) > 0$ thì mỗi số $d$ như vậy là một trong các số $x_0, \frac{x_0}{2}, \frac{x_0}{3}, \ldots$. Chỉ có hữu hạn số trong chúng không nhỏ hơn một số dương cho trước. Một phân phối có hàm mật độ thì không có dạng lưới.

::: theorem thm:renw-blackwell (Định lý đổi mới Blackwell) {lean="none: định lý đổi mới Blackwell không có trong Mathlib và cần một chứng minh ghép cặp dài"}
1. Cho phân phối của $X$ có dạng lưới với bước $d$. Khi đó $\mathbb{P}(nd \text{ là một thời điểm đổi mới}) \to \dfrac{d}{\mu}$ khi $n \to \infty$ chạy qua các số nguyên.
2. Cho phân phối của $X$ không có dạng lưới. Khi đó $U(t + h) - U(t) \to \dfrac h\mu$ khi $t \to \infty$, với mỗi $h > 0$.

Hai phần gộp lại là **định lý đổi mới Blackwell**. Chúng cũng đúng khi $\mu = \infty$, với giới hạn $0$.
:::

Ta chứng minh phần 1 cho $\mu < \infty$, còn @exr:renw-blackwell-infinite xử lý trường hợp $\mu = \infty$. Ta không chứng minh phần 2. Durrett cho một chứng minh [@durrett2019, Theorem 2.6.4], và @exr:renw-blackwell-coupling dẫn qua một phiên bản ngắn hơn của phép ghép cặp của ông, cho các phân phối có hàm mật độ.

::: proof
*Phần 1 khi $\mu < \infty$.* Đo thời gian theo đơn vị $d$, sao cho $d = 1$. Viết $p_k = \mathbb{P}(X = k)$ và $u_n = \mathbb{P}(n \text{ là một thời điểm đổi mới})$, với $u_0 = 1$. Gọi $A_n = n - S_{N_n}$ là tuổi tại thời điểm $n$. Từ tuổi $i$, tuổi kế tiếp là $i + 1$ nếu vật dùng sống lâu hơn $i + 1$, và là $0$ nếu nó hỏng ở tuổi $i + 1$. Vậy $(A_n)$ là một xích Markov xuất phát từ $0$ với
$$ P(i, 0) = \frac{p_{i+1}}{\mathbb{P}(X > i)} , \qquad P(i, i + 1) = \frac{\mathbb{P}(X > i + 1)}{\mathbb{P}(X > i)} , $$ {#eq:renw-age-chain}
trên các trạng thái $i \ge 0$ với $\mathbb{P}(X > i) > 0$. Xích ở tại $0$ đúng vào các thời điểm đổi mới, nên $u_n = P^n(0, 0)$.

Từ $0$, xích đến được mỗi trạng thái $i$, nhờ một vật dùng sống lâu hơn $i$, và nó quay lại $0$ từ mỗi trạng thái, vì $X$ hữu hạn. Vậy xích tối giản. Thời điểm quay lại $0$ có phân phối của $X$, nên kỳ vọng của nó là $\mu < \infty$, và xích hồi quy dương với $\pi(0) = 1/\mu$ (@thm:cmc-positive-recurrence). [[period|Chu kỳ]] của $0$ chia hết mỗi $k$ với $p_k > 0$, vì $P^k(0, 0) \ge p_k$. Nếu chu kỳ là $r > 1$ thì mọi giá trị của $X$ đều là bội của $r$, và bước sẽ không bằng $1$. Vậy xích không tuần hoàn, và @thm:cmc-convergence cho $u_n = P^n(0, 0) \to \pi(0) = 1/\mu$.
:::

::: example ex:renw-dice (Đi quanh một bàn cờ)
Một quân cờ di chuyển theo các lần gieo một con xúc xắc cân đối. Các khoảng cách có phân phối đều trên $\{1, \ldots, 6\}$, bước là $1$, và $\mu = \frac72$. Vậy quân cờ dừng trên một ô ở xa với xác suất gần $\frac27 \approx 0.2857$. Gần điểm xuất phát, các ô khác nhau. Hệ thức truy hồi $u_n = \sum_{k=1}^6 \frac16 u_{n-k}$ với $u_0 = 1$ và $u_n = 0$ khi $n < 0$ cho $u_1 = 0.1667$, $u_6 = 0.3602$ và $u_7 = 0.2536$. Tại $n = 20$, giá trị là $0.2856$ (@fig:renw-blackwell (a)).
:::

::: figure fig:renw-blackwell {fig=p4-renw-blackwell width=1.0 panels=2}
Định lý Blackwell cho một phân phối có dạng lưới và một phân phối không có dạng lưới. (a) Xác suất $u_n$ để một quân cờ đi theo con xúc xắc dừng trên ô $n$, với giới hạn $\frac27$. (b) Số trung bình $U(t + 1) - U(t)$ các lần đổi mới trong một cửa sổ độ dài $1$, với các khoảng cách gamma có tham số hình dạng $8$ và trung bình $2$, tính bằng @alg:renw-equation. Giới hạn là $\frac12$.
:::

## Các hàm khả tích Riemann trực tiếp

Trong @eq:renw-solution, một lần đổi mới cách $t$ một khoảng $s$ về phía trước có trọng số $z(s)$, và một cửa sổ độ dài $ds$ chứa trung bình $ds/\mu$ lần đổi mới như vậy. Vì thế ta chờ đợi $Z(t) \to \frac1\mu \int_0^\infty z(s) \, ds$. Để có giới hạn này, $z$ không được có quá nhiều gai mảnh ở xa.

::: definition def:renw-dri (Tính khả tích Riemann trực tiếp)
Với $z : [0, \infty) \to \mathbb{R}$ và $\delta > 0$, gọi $\overline z_k$ và $\underline z_k$ là cận trên đúng và cận dưới đúng của $z$ trên $[k \delta, (k + 1) \delta)$. Hàm $z$ là **khả tích Riemann trực tiếp** nếu $\delta \sum_k \sup_{[k\delta, (k+1)\delta)} |z| < \infty$ với mỗi $\delta > 0$, và
$$ \delta \sum_{k=0}^{\infty} (\overline z_k - \underline z_k) \to 0 \quad \text{khi } \delta \to 0 . $$ {#eq:renw-dri}
:::

::: lean def:renw-dri
:::

Khi đó tổng trên $\delta \sum_k \overline z_k$ và tổng dưới $\delta \sum_k \underline z_k$ có cùng giới hạn $\int_0^\infty z(s) \, ds$. Tổng và bội của các hàm như vậy là khả tích Riemann trực tiếp. Điều kiện này chặt hơn việc có tích phân hữu hạn. Chẳng hạn, xét hàm nhận giá trị $1$ trên $[n, n + 4^{-n})$ với mỗi số nguyên $n \ge 1$, và $0$ ở những chỗ khác. Hàm này có tích phân $\frac13$, nhưng mọi tổng trên của nó đều vô hạn.

::: lemma lem:renw-dri-monotone (Các hàm giảm)
Cho $z \ge 0$ là hàm giảm với $z(0) < \infty$ và $\int_0^\infty z(s) \, ds < \infty$. Khi đó $z$ khả tích Riemann trực tiếp.
:::

::: proof
Ở đây $\overline z_k = z(k \delta)$ và $\underline z_k \ge z((k + 1) \delta)$. Vì $\delta \, z((k+1) \delta) \le \int_{k \delta}^{(k+1) \delta} z(s) \, ds$ nên tổng $\delta \sum_k \overline z_k$ không vượt quá $\delta z(0) + \int_0^\infty z(s) \, ds < \infty$. Các hiệu tạo thành một tổng thu gọn: $\delta \sum_k (\overline z_k - \underline z_k) \le \delta \sum_k \big( z(k \delta) - z((k+1) \delta) \big) \le \delta z(0) \to 0$.
:::

::: lean lem:renw-dri-monotone
:::

## Định lý đổi mới then chốt

::: theorem thm:renw-key (Định lý đổi mới then chốt) {lean="none: chứng minh dựa vào định lý đổi mới Blackwell, mà Lean chưa có"}
Cho $Z$ là nghiệm @eq:renw-solution của phương trình đổi mới ứng với $z$.

1. Nếu phân phối của $X$ không có dạng lưới và $z$ đo được, khả tích Riemann trực tiếp, thì
$$ Z(t) \to \frac1\mu \int_0^\infty z(s) \, ds \quad \text{khi } t \to \infty . $$ {#eq:renw-key}
2. Nếu phân phối của $X$ có dạng lưới với bước $d$ và $\sum_{k \ge 0} |z(kd)| < \infty$, thì $Z(nd) \to \frac d\mu \sum_{k \ge 0} z(kd)$ khi $n \to \infty$.

Đây là **định lý đổi mới then chốt**.
:::

::: proof
*Phần 2.* Các thời điểm đổi mới là bội của $d$, nên $Z(nd) = \sum_{k=0}^n z(kd) \, u_{n-k}$ với $u_m = \mathbb{P}(md \text{ là một thời điểm đổi mới})$, trong đó $u_0 = 1$. Với mỗi $k$, $u_{n-k} \to d/\mu$ theo @thm:renw-blackwell, và $0 \le u_m \le 1$. Theo định lý hội tụ bị trội cho tổng, giới hạn đúng như khẳng định.

*Phần 1 cho hàm bậc thang.* Cố định $\delta > 0$ và cho $z = \sum_k a_k \mathbf{1}_{[k \delta, (k+1) \delta)}$ với $\sum_k |a_k| < \infty$. Khi đó $z(t - S_n) = a_k$ khi và chỉ khi $S_n$ nằm trong $I_k = (t - (k + 1) \delta, t - k \delta]$. Vậy $Z(t) = \sum_k a_k \, v_k(t)$, trong đó $v_k(t)$ là số trung bình các chỉ số $n \ge 0$ với $S_n \in I_k$. Với $t > (k+1) \delta$, thời điểm $0$ không nằm trong $I_k$, nên $v_k(t) = U(t - k\delta) - U(t - (k+1) \delta) \to \delta/\mu$ theo @thm:renw-blackwell. Theo @eq:renw-window, $v_k(t) \le 2 + U(\delta)$ với mọi $k$ và $t$, trong đó $1$ được cộng thêm cho thời điểm $0$. Theo định lý hội tụ bị trội, $Z(t) \to \frac \delta\mu \sum_k a_k$.

*Phần 1 trong trường hợp tổng quát.* Với $\delta > 0$, gọi $\overline z$ và $\underline z$ là các hàm bậc thang với các giá trị $\overline z_k$ và $\underline z_k$. Khi đó $\underline z \le z \le \overline z$, và các nghiệm cũng được sắp thứ tự như vậy, theo @eq:renw-solution. Theo trường hợp thứ nhất,
$$ \frac \delta\mu \sum_k \underline z_k \le \liminf_{t \to \infty} Z(t) \le \limsup_{t \to \infty} Z(t) \le \frac \delta\mu \sum_k \overline z_k . $$
Khi $\delta \to 0$, cả hai đầu đều tiến tới $\frac1\mu \int_0^\infty z(s) \, ds$.
:::

Định lý Blackwell là trường hợp $z = \mathbf{1}_{[0, h)}$, nên hai định lý là tương đương.

::: pitfall pit:renw-span (Quên bước của phân phối)
Với một phân phối có dạng lưới, @eq:renw-key sai khi $t$ chạy qua mọi số thực. Cho $X = 1$ là hằng số và $z = \mathbf{1}_{[0, 1/2)}$. Khi đó $Z(t)$ bằng $1$ nếu phần lẻ của $t$ nhỏ hơn $\frac12$, và bằng $0$ trong trường hợp còn lại. Không có giới hạn.
:::

::: check chk:renw-key
1. Hãy tìm bước của các phân phối trên $\{4, 6\}$, trên $\{\frac12, \frac13\}$ và trên $\{1, \sqrt 2\}$, mỗi phân phối có hai trọng số bằng nhau.
2. Một quân cờ di chuyển theo tổng của hai con xúc xắc cân đối. Nó dừng trên một ô ở xa với xác suất bao nhiêu?
3. Hàm $z(s) = \min(1, 1/s^2)$ có khả tích Riemann trực tiếp không? Còn $z(s) = \min(1, 1/s)$ thì sao?
:::
