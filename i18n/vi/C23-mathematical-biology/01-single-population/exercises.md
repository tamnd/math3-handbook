---
title: Bài tập
source: content/C23-mathematical-biology/01-single-population/exercises.md
source_hash: "985ad897"
translator: agent
reviewed_by: ""
---

::: exercise exr:popu-steepest {level=1}
Một nghiệm của $x' = f(x)$ với $f(x) = x g(x)$ tăng nhanh nhất ở nơi $f$ lớn nhất.

1. Với luật Gompertz $g(x) = r \ln(K/x)$ của @ex:popu-gompertz, chứng minh rằng điểm dốc nhất là $x = K/e$, và rằng một nghiệm với $0 < x_0 < K/e$ đi qua nó tại thời điểm $t^* = \ln(\ln(K/x_0))/r$.
2. Tính $t^*$ với $K = 100$, $r = 0.5$ và $x_0 = 1$.
3. Tìm điểm dốc nhất của luật $g(x) = r(1 - (x/K)^\theta)$ với $\theta > 0$. Kiểm tra rằng $\theta = 1$ cho $K/2$.
:::

::: exercise exr:popu-return-time {level=1}
Tìm thời gian trở về tại sức chứa $K$ của luật logistic, của luật Gompertz và của luật $g(x) = (1 - x/1000)(x/100 - 1)$ trong @ex:popu-allee. Với luật cuối, tính $f'(100)$ với $f(x) = x g(x)$, và giải thích vì sao ngưỡng không có thời gian trở về.
:::

::: exercise exr:popu-allee-graph {level=1}
Vẽ đồ thị của $f(x) = x g(x)$ trên $[0, 5]$ với hai luật dưới đây. Tìm các điểm cân bằng, vẽ đường pha, và cho biết điểm cân bằng nào hút. Luật nào có hiệu ứng Allee mạnh, và luật nào có hiệu ứng Allee không mạnh?

1. $g(x) = (x - 1)(4 - x)/4$.
2. $g(x) = (1 + x)(4 - x)/4$.
:::

::: exercise exr:popu-effort-yield {level=1}
Lấy @eq:popu-effort với $r = 0.4$ và $K = 1000$.

1. Cho $0 < Y < rK/4$. Chứng minh rằng đúng hai cường độ cho sản lượng $Y$ ở trạng thái cân bằng, đó là $E_\pm = \frac{r}{2} \big( 1 \pm \sqrt{1 - 4Y/(rK)} \big)$.
2. Với $Y = 75$, tìm hai cường độ, hai cỡ đàn cá và hai thời gian trở về.
3. Bạn chọn cường độ nào trong hai cường độ này, và vì sao?
:::

::: exercise exr:popu-bh-hand {level=1}
Lấy ánh xạ Beverton-Holt @eq:popu-beverton-holt với $R = 2$ và $M = 50$, và $x_0 = 10$. Tính $x_1, \dots, x_4$ bằng tay. Sau đó kiểm tra $x_4$ bằng hệ thức truy hồi cho $u_n = 1/x_n$ trong chứng minh của @prop:popu-beverton-holt, và tìm giới hạn.
:::

::: exercise exr:popu-slow-collapse {level=2}
Lấy @eq:popu-quota với $a = r/K$, $\delta = H - rK/4 > 0$ và một điểm xuất phát $x_0 > K/2$, và cho $T(\delta)$ là thời điểm đàn cá cạn.

1. Chứng minh rằng $T(\delta) \sqrt{a \delta} \to \pi$ khi $\delta \to 0$.
2. Với $r = 0.4$, $K = 1000$, $x_0 = 1000$ và $H = 101$, tính $T$ từ @eq:popu-collapse-time.
3. Một hạn ngạch cao hơn sản lượng tối đa 1 phần trăm làm cạn đàn cá, nhưng chậm. Nghiệm ở đâu trong phần lớn thời gian này? Giải thích vì sao một người quản lý theo dõi đàn cá suốt hai mươi năm có thể không thấy nguy cơ.
:::

::: exercise exr:popu-budworm-scaling {level=2}
Mô hình sâu cuốn chồi theo các đơn vị gốc của nó là $N' = \rho N (1 - N/\kappa) - B N^2/(A^2 + N^2)$, với các hằng số dương $\rho$, $\kappa$, $A$ và $B$.

1. Đặt $x = N/A$ và $s = Bt/A$. Chứng minh rằng $x$ là nghiệm của @eq:popu-budworm theo thời gian $s$, với $r = \rho A/B$ và $q = \kappa/A$.
2. Lấy $q = 3\sqrt3$. Chứng minh rằng $S(\sqrt3) = S'(\sqrt3) = 0$ và $S''(\sqrt3) > 0$, với $S$ trong chứng minh của @thm:popu-budworm-cusp.
3. Suy ra rằng $R'(\sqrt3) = R''(\sqrt3) = 0$ và $R'''(\sqrt3) > 0$. Vậy tại điểm lùi, $R(x) - r$ có một không điểm bội ba tại $\sqrt3$, nơi ba điểm cân bằng nhập làm một.
:::

::: exercise exr:popu-gompertz-effort {level=2}
Lấy luật Gompertz với một cường độ khai thác cố định, $x' = r x \ln(K/x) - E x$ với $E > 0$.

1. Chứng minh rằng mọi nghiệm với $x_0 > 0$ tiến tới $x_E = K e^{-E/r}$.
2. Chứng minh rằng sản lượng $E x_E$ lớn nhất tại $E = r$, với giá trị $rK/e$, và rằng thời gian trở về là $1/r$ với mọi $E$.
3. So sánh với @prop:popu-effort khi $r = 0.4$ và $K = 1000$. Luật nào cho phép sản lượng lớn hơn, và luật nào giữ một đàn cá trở về nhanh hơn sau một năm xấu?
:::

::: exercise exr:popu-rhythm-capacity {level=2}
Cho $x^*$ là nghiệm tuần hoàn của @thm:popu-periodic, và viết $\langle f \rangle$ cho trung bình trên một chu kỳ.

1. Chứng minh rằng $\langle r (1 - x^*/K) \rangle = 0$ và $\langle r/x^* \rangle = \langle r/K \rangle$.
2. Cho $r > 0$ ở mọi nơi, và cho $K$ liên tục. Chứng minh rằng $x^*$ tăng ở những nơi $x^* < K$ và chỉ ở đó, và rằng $x^*(t_0) = K(t_0)$ với một $t_0$.
3. Suy ra rằng giá trị lớn nhất và giá trị nhỏ nhất của $x^*$ nằm trên đồ thị của $K$. Kiểm tra điều này với các con số của @ex:popu-seasons.
:::

::: exercise exr:popu-period-map {level=2 compute=true}
Lấy $T = 1$ và $K(t) = 100(1 + 0.5 \sin 2\pi t)$, như trong @ex:popu-seasons, với các tốc độ không đổi $r = 0.25$ và $r = 4$.

1. Tính ánh xạ $P$ qua một chu kỳ bằng hàm `Periodic` của phần ví dụ, hoặc bằng chương trình Runge-Kutta của bạn, và tìm $x^*(0)$ từ điểm bất động của nó.
2. Lặp $P$ bốn lần từ $x(0) = 50$, và so sánh tốc độ tiến gần với hệ số $e^{-r}$.
3. Tìm giá trị lớn nhất, giá trị nhỏ nhất và trung bình của $x^*$. So sánh trung bình với các cận $86.60$ và $100$ của @prop:popu-variable-capacity, và giải thích xu hướng khi $r$ tăng.
:::

::: exercise exr:popu-ricker-two-cycle {level=2}
Chứng minh trực tiếp rằng ánh xạ Ricker @eq:popu-ricker không có chu trình chu kỳ $2$ với $0 < r \le 2$. Giả sử $p \ne q$ dương với $f(p) = q$ và $f(q) = p$.

1. Lấy lôgarit và chứng minh rằng $p + q = 2$.
2. Viết $p = 1 - y$ và $q = 1 + y$ với $0 < y < 1$, và dùng @eq:popu-artanh để đi đến một mâu thuẫn.
3. Chứng minh rằng với $r > 2$, ánh xạ có đúng một chu trình chu kỳ $2$, và tìm nó tới bốn chữ số thập phân với $r = 2.3$.
:::

::: exercise exr:popu-critical-colony {level=2}
Lấy quá trình sinh tử tuyến tính với $\lambda = \mu$.

1. Giải phương trình Riccati $p' = \lambda (1 - p)^2$, $p(0) = 0$, bằng cách tách biến, và nhờ đó suy ra công thức $p(t) = \lambda t/(1 + \lambda t)$ của @prop:popu-extinct-by.
2. Với $m$ cá thể gốc, tìm trung vị của thời gian đến lúc tuyệt chủng, tức là thời điểm $t$ có $p(t)^m = 1/2$. Tính nó với $\lambda = 1$ và $m = 1$ và $m = 10$.
3. Với $m = 1$, chứng minh rằng $\mathbb{E}[\min(T, t)] = \ln(1 + \lambda t)/\lambda$. Giải thích vì sao điều này phù hợp với $\mathbb{E}[T] = \infty$ trong @prop:popu-mean-extinction.
:::

::: exercise exr:popu-delay-oscillation {level=3}
Lấy phương trình có trễ tuyến tính $v'(s) = -\alpha v(s - 1)$ với $\alpha > 0$. Ta gọi một nghiệm là dao động nếu nó không dương trên khoảng $[s_0, \infty)$ nào, và cũng không âm trên khoảng nào như thế.

1. Cho $\alpha \le 1/e$. Chứng minh rằng @eq:popu-characteristic có một nghiệm thực $\lambda$, nên $e^{\lambda s}$ là một nghiệm dương.
2. Cho $\alpha > 1/e$, và giả sử $v > 0$ trên $[s_0, \infty)$. Chứng minh rằng $v$ giảm trên $[s_0 + 1, \infty)$. Sau đó chứng minh rằng $w(s) = v(s - 1)/v(s)$ thỏa $1 \le w(s) \le 4/\alpha^2$ khi $s$ lớn.
3. Chứng minh rằng $w(s) = \exp \big( \alpha \int_{s-1}^{s} w(\sigma) \, d\sigma \big)$ khi $s$ lớn. Cho $L = \liminf_{s \to \infty} w(s)$, chứng minh rằng $L \ge e^{\alpha L}$, và đi đến một mâu thuẫn với $e^y \ge e y$.
4. Suy ra rằng với $\alpha > 1/e$, mọi nghiệm đều dao động.
:::

::: exercise exr:popu-periodic-effort {level=3}
Một đội tàu làm việc với một cường độ khai thác $E(t) \ge 0$ liên tục có chu kỳ $T$, nên $x' = r x (1 - x/K) - E(t) x$ với $r, K > 0$. Cho $\bar E = \frac1T \int_0^T E(t) \, dt$. Tốc độ $r - E(t)$ có thể âm trong một phần của năm.

1. Cho $\bar E < r$. Chứng minh rằng có đúng một nghiệm dương $x^*$ với chu kỳ $T$, và rằng $x(t) - x^*(t) \to 0$ với mọi nghiệm có $x(0) > 0$. Dùng $y = 1/x$, như trong chứng minh của @thm:popu-periodic, nhưng không giả sử $r - E(t) \ge 0$.
2. Chứng minh rằng trung bình của $x^*$ trên một chu kỳ là $K(1 - \bar E/r)$.
3. Cho $\bar E \ge r$. Chứng minh rằng mọi nghiệm tiến tới $0$.
:::

::: exercise exr:popu-variance {level=3}
Lấy quá trình sinh tử tuyến tính với $\lambda \ne \mu$, và cho $F(s, t) = \mathbb{E}[s^{N(t)}]$ với $N(0) = 1$ và $0 \le s < 1$.

1. Chứng minh rằng $F$ là nghiệm của $\partial_t F = \mu + \lambda F^2 - (\lambda + \mu) F$ với $F(s, 0) = s$. Dùng phương trình lùi, như trong chứng minh của @prop:popu-extinct-by, cho mọi trạng thái đích.
2. Giải phương trình này, và chứng minh rằng $\mathbb{E}[N(t)] = e^{\rho t}$ và $\mathbb{E}[N(t)(N(t) - 1)] = 2\lambda e^{\rho t}(e^{\rho t} - 1)/\rho$, trong đó $\rho = \lambda - \mu$.
3. Suy ra rằng với $N(0) = m$, phương sai là $m \frac{\lambda + \mu}{\lambda - \mu} e^{\rho t} (e^{\rho t} - 1)$. Tính trung bình và độ lệch chuẩn cho mười cá thể gốc tại $t = 5$, và so sánh chúng.
:::

::: exercise exr:popu-allee-chance {level=3}
Lấy một quá trình sinh tử trên $\{0, 1, 2, \dots\}$ với các tốc độ $q(n, n + 1) = \lambda_n > 0$ và $q(n, n - 1) = \mu_n > 0$ với $n \ge 1$, trong đó trạng thái $0$ là trạng thái hấp thụ. Cho $L > m \ge 1$.

1. Cho $h(n)$ là xác suất để xích xuất phát từ $n$ tới $L$ trước khi tới $0$. Chứng minh rằng
$$ h(m) = \frac{\sum_{k=0}^{m-1} \pi_k}{\sum_{k=0}^{L-1} \pi_k} , \qquad \pi_0 = 1 , \quad \pi_k = \prod_{i=1}^{k} \frac{\mu_i}{\lambda_i} . $$
2. Lấy $\lambda_n = 2n^2/(n + 5)$ và $\mu_n = n$. Chứng minh rằng tốc độ bình quân đầu cá thể $\lambda_n/n - \mu_n/n$ âm phía dưới $5$ và dương phía trên $5$, và rằng luật $g(x) = (x - 5)/(x + 5)$ có hiệu ứng Allee theo nghĩa của @def:popu-allee. Cỡ $5$ đóng vai trò của ngưỡng $A$ ở đó. Quá trình không có sức chứa; ta chỉ hỏi nó có tới $L$ không.
3. Tính $h(m)$ với $L = 10$ và $m = 1, 3, 5, 8$, và so sánh với quá trình tuyến tính có $\lambda = 2$ và $\mu = 1$.
:::

::: exercise exr:popu-lean {level=2 lean=true}
Chứng minh trong Lean, với Mathlib, bất đẳng thức $x e^{2(1 - x)} < 2 - x$ với $0 < x < 1$, tức là hình nêm của @lem:popu-ricker-wedge với $r = 2$. Đặt $y = 1 - x$. Chặn dưới $\ln(1 + y) - \ln(1 - y)$ bằng hai số hạng đầu của chuỗi của nó, với `Real.hasSum_log_sub_log_of_abs_lt_one` và `sum_le_hasSum`. Sau đó áp dụng hàm mũ.
:::

## Cùng thảo luận

- Pearl và Reed khớp ba con số và gọi kết quả là một luật tăng trưởng. Điều gì khiến bạn tin vào một luật tăng trưởng, chứ không chỉ vào việc nó khớp tốt với các số đếm trong quá khứ?
- Một hạn ngạch và một cường độ khai thác có thể lấy cùng một sản lượng từ một đàn cá. Hãy giải thích cho một người quản lý nghề cá vì sao hai quy tắc này cho kết quả khác nhau sau một năm xấu.
- Phương trình logistic nói rằng mười cá thể gốc với $\lambda = 1.2$ và $\mu = 1$ luôn thành công, còn quá trình sinh tử nói rằng chúng thất bại với xác suất $0.16$. Mô hình nào đúng, và khi nào thì sự khác biệt là quan trọng?
- Mô hình sâu cuốn chồi có một đợt bùng phát mà một thay đổi nhỏ của $r$ có thể gây ra và chỉ một thay đổi lớn mới dập được. Bạn có thể nêu một hệ khác trong tự nhiên hay xã hội có dáng điệu như vậy không?
