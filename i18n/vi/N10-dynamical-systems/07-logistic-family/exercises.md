---
title: Bài tập
source: content/N10-dynamical-systems/07-logistic-family/exercises.md
source_hash: "9ca4732a"
translator: agent
reviewed_by: ""
---

::: exercise exr:logi-fixed-multipliers {level=1}
1. Với $\mu$ nào thì điểm bất động $p_\mu$ của $f_\mu$ siêu ổn định, và với $\mu$ nào thì nhân tử của nó bằng $-\frac12$?
2. Chứng tỏ rằng $(f_\mu^2(x) - x)/(f_\mu(x) - x) = \mu^2 x^2 - \mu (\mu + 1) x + (\mu + 1)$, và suy ra rằng $f_3^2(x) - x = -x (3x - 2)^3$.
3. Cho $1 < \mu < 3$ và cho $x$ gần $p_\mu$. Chứng tỏ rằng quỹ đạo của $x$ tiến tới $p_\mu$ từ một phía khi $\mu < 2$, và từ hai phía luân phiên khi $\mu > 2$.
:::

::: exercise exr:logi-seven-halves {level=1}
Cho $\mu = \frac72$.

1. Kiểm tra rằng $\{ \frac37, \frac67 \}$ là một chu trình $2$ điểm của $f_\mu$, và so sánh nó với công thức của @prop:logi-two-cycle.
2. Chứng tỏ rằng nhân tử của chu trình là $-\frac54$, và tìm nhân tử của $p_\mu$. Cái nào trong hai cái hút?
3. Dùng bảng của @sec:logi-period-doubling để tìm chu kỳ của chu trình hút của $f_\mu$.
:::

::: exercise exr:logi-order {level=1}
1. Viết ra tám số đầu tiên của thứ tự Sharkovskii và năm số cuối cùng.
2. Một ánh xạ liên tục của một khoảng phải có những chu kỳ nguyên tố nào nếu nó có một điểm chu kỳ nguyên tố $6$? Chu kỳ nguyên tố $9$? Chu kỳ nguyên tố $16$?
3. Cho $f$ là một ánh xạ liên tục của một khoảng. Chứng tỏ rằng nếu $f$ có một chu trình có chu kỳ không phải là lũy thừa của $2$, thì nó có các chu trình với vô hạn chu kỳ. Chứng tỏ rằng nếu mọi chu kỳ của nó là lũy thừa của $2$, thì chúng là $1, 2, \ldots, 2^a$ với một $a$ nào đó, hoặc mọi lũy thừa của $2$.
:::

::: exercise exr:logi-euler {level=1}
Cho $y' = r y (1 - y/K)$ với $r, K > 0$, và cho $h > 0$ là một bước.

1. Viết ra bước Euler $y_{n+1} = y_n + h r y_n (1 - y_n/K)$, và chứng tỏ rằng $x_n = hr \, y_n/(\mu K)$ với $\mu = 1 + hr$ thỏa mãn @eq:logi-euler.
2. Với $h$ nào thì mọi $y_0$ với $0 < x_0 < 1$ cho $0 \le x_n \le 1$ với mọi $n$? Điều gì xảy ra với một số $y_0$ khi $h$ lớn hơn?
3. Cho $r = K = 1$ và $h = 2.2$. Tìm các giá trị mà lược đồ Euler dao động giữa chúng về lâu dài.
:::

::: exercise exr:logi-superstable-two {level=2}
1. Chứng tỏ rằng $f_\mu^2(\frac12) = \frac12$ khi và chỉ khi $\mu^3 - 4\mu^2 + 8 = 0$, và phân tích biểu thức này thành $(\mu - 2)(\mu^2 - 2\mu - 4)$.
2. Suy ra rằng $s_1 = 1 + \sqrt5$ là tham số duy nhất trong $(2, 4]$ mà tại đó $\frac12$ có chu kỳ nguyên tố $2$, và kiểm tra rằng $\mu_1 < s_1 < \mu_2$.
3. Kiểm tra rằng chu trình $2$ điểm $\{ \frac12, \frac{1 + \sqrt5}{4} \}$ phù hợp với @prop:logi-two-cycle, và rằng nhân tử $5 - (\mu - 1)^2$ triệt tiêu tại $s_1$.
:::

::: exercise exr:logi-schwarzian-examples {level=2}
1. Chứng tỏ rằng $S f_\mu(x) = -6/(1 - 2x)^2$.
2. Tính $S f$ với $f(x) = x^3 - 3x$, và chứng tỏ rằng nó âm ở mọi nơi $f'(x) \ne 0$.
3. Chứng tỏ rằng một ánh xạ Möbius $f(x) = (ax + b)/(cx + d)$ với $ad - bc \ne 0$ có $S f = 0$.
4. Cho $f$ là một đa thức bậc ít nhất $2$ có đạo hàm chỉ có nghiệm thực. Chứng tỏ bằng @eq:logi-schwarzian-n rằng $S f < 0$ ở mọi nơi $f' \ne 0$.
5. Chứng tỏ rằng $f(x) = x^3 + x$ có $S f(0) > 0$. Giả thiết nào của phần 4 không thỏa mãn?
:::

::: exercise exr:logi-period-three-hand {level=2}
Cho $f \colon [0, 1] \to [0, 1]$ tuyến tính trên $[0, \frac12]$ và trên $[\frac12, 1]$, với $f(0) = \frac12$, $f(\frac12) = 1$ và $f(1) = 0$.

1. Kiểm tra rằng $0, \frac12, 1$ là một chu trình $3$ điểm, và tìm điểm bất động của $f$.
2. Chứng tỏ rằng $\{ \frac13, \frac56 \}$ là một chu trình $2$ điểm.
3. Cho $I = [0, \frac12]$ và $J = [\frac12, 1]$. Vẽ đồ thị phủ của @prop:logi-covering, và dùng vòng $I \to J \to J \to J \to I$ để tìm một chu trình chu kỳ nguyên tố $4$ bằng cách giải các phương trình tuyến tính.
4. $f$ có những chu kỳ nguyên tố nào?
:::

::: exercise exr:logi-newton-superstable {level=2}
Cho $G(\mu) = f_\mu^2(\frac12) - \frac12$.

1. Chứng tỏ rằng $G(\mu) = \mu^2 (4 - \mu)/16 - \frac12$, và rằng @eq:logi-parameter-derivative cho $G'(\mu) = \mu (8 - 3\mu)/16$.
2. Thực hiện một bước của phương pháp Newton từ $\mu = 3.2$, và so sánh kết quả với $s_1 = 1 + \sqrt5$.
3. $G'$ triệt tiêu ở đâu? Giải thích vì sao phương pháp Newton bắt đầu gần điểm đó không tìm được $s_1$.
:::

::: exercise exr:logi-doubling-operator {level=2}
Cho $D$ là toán tử của @eq:logi-doubling.

1. Viết ra $D(\mathrm{id})$ trên ba phần ba của $[0, 1]$. Tìm điểm bất động của nó, và chứng tỏ rằng mọi điểm của $[0, \frac13]$ có chu kỳ nguyên tố $2$.
2. Cho $g$ có các chu kỳ nguyên tố là đuôi của $5$, như ánh xạ của @exr:logi-period-five sau một phép đổi thang. Những số nào trong $3$, $6$, $10$, $12$ và $20$ là chu kỳ nguyên tố của $D g$?
3. Chứng tỏ trực tiếp từ chứng minh của @prop:logi-tails rằng $D g$ có đúng một điểm bất động và không có chu kỳ nguyên tố lẻ nào khác.
:::

::: exercise exr:logi-kneading-word {level=2}
1. Tại $\mu = s_2 = 3.4985617$, tính $f_\mu^k(\frac12)$ với $k = 1, \ldots, 4$, và đọc ra dãy nhào trộn.
2. Dãy nhào trộn là gì với $\mu$ hơi dưới và hơi trên $s_1$?
3. Chứng tỏ rằng từ $W_n$ của @eq:logi-doubling-word có $2^n - 1$ chữ cái, và chữ $x$ là $L$ với $n$ lẻ và $R$ với $n$ chẵn.
:::

::: exercise exr:logi-tent-periods {level=2}
Cho $T(x) = 1 - |1 - 2x|$ là ánh xạ lều, và $f_4$ là ánh xạ logistic với $\mu = 4$.

1. Chứng tỏ rằng $T^n$ tuyến tính với độ dốc $\pm 2^n$ trên mỗi khoảng $[j 2^{-n}, (j + 1) 2^{-n}]$ và ánh xạ mỗi khoảng đó lên $[0, 1]$. Suy ra rằng $T^n$, và do đó $f_4^n$, có đúng $2^n$ điểm bất động.
2. Tìm hai chu trình $3$ điểm của $T$, và chuyển chúng sang $f_4$ bằng phép liên hợp của @prop:orb-tent-logistic.
3. Chứng tỏ rằng mọi chu trình của $f_4$ đều đẩy, phù hợp với @cor:logi-one-cycle.
:::

::: exercise exr:logi-feigenbaum-compute {level=2 compute=true}
Dùng các hàm `Superstable`, `Deltas` và `Newton` của gói `logistic` (@alg:logi-superstable).

1. Tính $s_n$ với $n$ tới $15$. Phương pháp Newton thôi đạt dung sai của nó ở đâu, và vì sao? Các tỉ số cho bao nhiêu chữ số của $\delta$?
2. Tính $d_n = f_{s_n}^{2^{n-1}}(\frac12) - \frac12$ và các tỉ số $d_n/d_{n+1}$ với $n \le 11$, và so sánh chúng với $-\alpha$.
3. Sửa mã cho họ $g_\mu(x) = \mu \sin(\pi x)$, với điểm tới hạn $\frac12$, điểm bắt đầu $s_0 = \frac12$ và đạo hàm $x_{k+1}' = \sin(\pi x_k) + \mu \pi \cos(\pi x_k) \, x_k'$. Tìm $s_1$ gần $0.78$, tính các tỉ số của các khoảng cách, và so sánh chúng với $\delta$.
:::

::: exercise exr:logi-lean {level=2 lean=true}
Trong Lean, định nghĩa ánh xạ logistic với $\mu = \frac72$ trên các số hữu tỉ, `def logi (x : ℚ) : ℚ := 7 / 2 * x * (1 - x)`. Chứng minh rằng $\frac37$ có chu kỳ nhỏ nhất $2$, tức là `Function.minimalPeriod logi (3 / 7) = 2`. Tính hai giá trị bằng `norm_num`, và kết thúc bằng `Function.minimalPeriod_eq_prime`.
:::

::: exercise exr:logi-two-cycle-global {level=3}
Cho $3 < \mu \le 1 + \sqrt5$, và cho $q_1 < q_2$ là chu trình $2$ điểm của @prop:logi-two-cycle.

1. Chứng tỏ rằng $f_\mu$ ánh xạ $I = [\frac12, \frac{\mu}{4}]$ vào chính nó, và rằng $f_\mu^2$ tăng trên $I$.
2. Chứng tỏ rằng $\frac12 \le q_1 < p_\mu < q_2 \le \frac{\mu}{4}$, và rằng $f_\mu^2$ không có điểm bất động nào khác trong $I$.
3. Chứng tỏ rằng quỹ đạo dưới $f_\mu^2$ của mọi điểm của $I$ khác $p_\mu$ dần tới $q_1$ hoặc tới $q_2$.
4. Suy ra rằng quỹ đạo của mọi $x \in (0, 1)$ dần tới chu trình $2$ điểm, trừ khi nó rơi vào $p_\mu$.
:::

::: exercise exr:logi-period-five {level=3}
Cho $f \colon [1, 5] \to [1, 5]$ tuyến tính trên mỗi khoảng $[i, i + 1]$, với $f(1) = 3$, $f(2) = 5$, $f(3) = 4$, $f(4) = 2$ và $f(5) = 1$.

1. Kiểm tra rằng $1, 3, 4, 2, 5$ là một chu trình $5$ điểm.
2. Cho $I_i = [i, i + 1]$. Tìm đồ thị phủ của bốn khoảng.
3. Chứng tỏ rằng đồ thị không có vòng độ dài $3$ nào khác $I_3 \to I_3 \to I_3$, và rằng điểm duy nhất có quỹ đạo ở lại trong $I_3$ là điểm bất động $\frac{10}{3}$.
4. Suy ra rằng $f$ không có điểm chu kỳ nguyên tố $3$. Vì sao điều này chứng tỏ rằng $5$ không kéo theo $3$?
:::

::: exercise exr:logi-convex {level=3}
Cho $f$ có ba đạo hàm liên tục trên một khoảng, với $f' \ne 0$, và cho $u = |f'|^{-1/2}$.

1. Chứng tỏ rằng $S f = -2 u''/u$. Vậy $S f < 0$ đúng khi $u'' > 0$.
2. Suy ra lại @lem:logi-minimum theo cách sau. Nếu $S f < 0$, thì $|f'|$ không có cực tiểu địa phương dương.
3. Tìm $u$ với ánh xạ logistic và với một ánh xạ Möbius, và đối chiếu phần 1 với @exr:logi-schwarzian-examples.
:::

::: exercise exr:logi-sharkovskii-full {level=4 source=sharkovskii1964}
Bài báo của Sharkovskii [@sharkovskii1964] chứng minh @thm:logi-sharkovskii một cách đầy đủ.

1. Tìm lập luận rằng một chu trình chu kỳ nguyên tố $n \ge 2$ kéo theo một chu trình chu kỳ nguyên tố $2$. Viết nó ra với quan hệ phủ của @prop:logi-covering, và lưu ý rằng điểm mà nó cho không phải là điểm bất động.
2. Hoàn chỉnh trường hợp lẻ của bản phác thảo: chứng tỏ rằng đồ thị phủ chứa các vòng mà nó khẳng định, và rằng mỗi vòng cho một điểm có chu kỳ nguyên tố như đã nêu.
3. Thực hiện phép quy nạp trong trường hợp tổng quát với $b = a$ và $m' > m$.
:::

::: exercise exr:logi-li-yorke-chaos {level=4 source=li1975}
Đọc bài báo của Li và Yorke [@li1975].

1. Tìm giả thiết của định lý chính của họ: một điểm $a$ với $f^3(a) \le a < f(a) < f^2(a)$, hoặc các bất đẳng thức ngược lại. Chứng tỏ rằng một chu trình $3$ điểm cho một điểm như vậy, và rằng một điểm như vậy không nhất thiết tuần hoàn.
2. Tìm bổ đề của họ về các khoảng, và so sánh nó với @prop:logi-covering.
3. Đi theo cách dựng tập xáo trộn của họ. Họ dùng những dãy khoảng nào, và vì sao hai điểm của tập thỏa mãn cả hai điều kiện của @def:logi-scrambled?
4. Chứng tỏ rằng điều kiện cuối của @thm:logi-li-yorke kéo theo không điểm nào của tập dần tới một chu trình.
:::
