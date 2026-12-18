---
title: Bài tập
source: content/N10-dynamical-systems/10-chaos/exercises.md
source_hash: "d220be41"
translator: agent
reviewed_by: ""
---

::: exercise exr:chao-tripling-exponent {level=1}
Cho $E(x) = 3x \bmod 1$ trên đường tròn.

1. Chứng minh rằng mọi điểm có số mũ Lyapunov $\log 3$.
2. Điều chỉnh @ex:chao-doubling-entropy để chứng minh rằng $h(E) = \log 3$.
:::

::: exercise exr:chao-rotation-entropy {level=1}
1. Chứng minh rằng $f(x) = x/2$ trên $[0, 1]$ có $d_n = d$, và suy ra rằng $h(f) = 0$.
2. Chứng minh rằng một ánh xạ $f$ của một không gian mêtric compact với $d(f(x), f(y)) \le d(x, y)$ với mọi $x, y$ có $h(f) = 0$.
:::

::: exercise exr:chao-identity {level=1}
Những điều kiện nào trong ba điều kiện của @def:chao-devaney thỏa mãn với mỗi ánh xạ sau?

1. Ánh xạ đồng nhất của $[0, 1]$.
2. Phép quay $R_{1/3}$ của đường tròn.
3. Ánh xạ $x \mapsto 2x$ của $\mathbb{R}$.
:::

::: exercise exr:chao-exponent-periodic {level=1}
1. Tìm số mũ Lyapunov của mỗi điểm bất động của ánh xạ lều và của $L(x) = 4x(1 - x)$.
2. Cho $\mu = 3.2$. Tìm số mũ của điểm bất động $p_\mu$, và cho biết nó có hút hay không.
3. Chứng minh rằng một chu trình siêu ổn định, tức là một chu trình chứa điểm ngoặt $\frac12$ của $f_\mu$, có số mũ $-\infty$ theo nghĩa của @eq:chao-mean-log.
:::

::: exercise exr:chao-doubling-devaney {level=2}
Cho $D$ là ánh xạ nhân đôi trên đường tròn.

1. Chứng minh rằng $D^n$ biến mỗi cung $[j 2^{-n}, (j + 1) 2^{-n}]$ lên đường tròn.
2. Suy ra rằng $D$ bắc cầu tô pô, và cùng với @prop:orb-doubling-periodic rằng $D$ hỗn loạn theo nghĩa Devaney.
3. Tìm một $\delta$ dùng được trong định nghĩa của sự phụ thuộc nhạy cảm cho $D$.
:::

::: exercise exr:chao-tent-laps {level=2}
1. Chứng minh rằng $\ell(T^n) = 2^n$ với ánh xạ lều.
2. Cho $f$ đơn đỉnh với điểm ngoặt $c$ và $f(c) \le c$. Chứng minh rằng $\ell(f^n) = 2$ với mọi $n$, và suy ra $h(f) = 0$. Điều này áp dụng cho $f_\mu$ với những $\mu$ nào?
3. Chạy @alg:chao-laps bằng tay cho $f_4$ trong ba bước.
:::

::: exercise exr:chao-two-cycle-exponent {level=2}
Với $3 < \mu < 1 + \sqrt6$ ánh xạ logistic có một chu trình $2$ điểm hút với nhân tử $5 - (\mu - 1)^2$ (@prop:logi-two-cycle).

1. Chứng minh rằng số mũ Lyapunov của nó là $\frac12 \log |4 + 2\mu - \mu^2|$.
2. Tìm các tham số tại đó nó bằng $0$ và tham số tại đó nó bằng $-\infty$.
3. So sánh với @fig:chao-lyapunov-logistic.
:::

::: exercise exr:chao-middle-half {level=2}
Bỏ nửa mở ở giữa của $[0, 1]$, giữ lại $[0, \frac14]$ và $[\frac34, 1]$, và lặp lại trên mỗi mảnh. Cho $C_{1/4}$ là giao của mọi bước.

1. Chứng minh rằng $C_{1/4}$ là tập hút của $f_1(x) = x/4$ và $f_2(x) = x/4 + \frac34$.
2. Điều chỉnh @prop:chao-box-cantor để chứng minh rằng $\dim_B C_{1/4} = \frac12$.
:::

::: exercise exr:chao-kaplan-yorke {level=2}
1. Tính $D_{KY}$ với các số mũ của ánh xạ con mèo, của ánh xạ Hénon và của hệ Lorenz cho trong @sec:chao-lyapunov.
2. Chứng minh rằng $j \le D_{KY} < j + 1$ trong @eq:chao-kaplan-yorke.
3. Một ánh xạ của mặt phẳng có các số mũ $\lambda_1 > 0 > \lambda_2$ với $\lambda_1 + \lambda_2 < 0$. Chứng minh rằng $1 < D_{KY} < 2$. Điều kiện $\lambda_1 + \lambda_2 < 0$ nói gì về diện tích?
:::

::: exercise exr:chao-henon-basics {level=2}
Cho $H$ là ánh xạ Hénon @eq:chao-henon với $b \ne 0$.

1. Chứng minh rằng $H$ là một song ánh của mặt phẳng với nghịch đảo $(x, y) \mapsto (y/b, \, x - 1 + a y^2/b^2)$.
2. Chứng minh rằng $\det DH = -b$ ở mọi nơi, và suy ra $\lambda_1 + \lambda_2 = \log |b|$ với mọi quỹ đạo có các số mũ.
3. Tìm các điểm bất động của $H$ với $a = 1.4$ và $b = 0.3$.
:::

::: exercise exr:chao-lyapunov-compute {level=2 compute=true}
Dùng các hàm `Lyapunov`, `LyapunovFlow` và `KaplanYorke` của gói `chaos` (@alg:chao-lyapunov).

1. Tính các số mũ của ánh xạ Hénon với $n = 10^3, 10^4, 10^5, 10^6$ bước. Chúng ổn định nhanh tới mức nào, và $\lambda_1 + \lambda_2$ gần $\log 0.3$ tới mức nào?
2. Tính các số mũ của hệ Lorenz với các bước $h = 0.01$ và $0.005$ và các thời gian $1000$ và $4000$. Những chữ số nào ổn định?
3. Tính $D_{KY}$ cho cả hai, và so sánh giá trị cho ánh xạ Hénon với số đếm hộp của @fig:chao-box-counting.
:::

::: exercise exr:chao-lean {level=2 lean=true}
Trong Lean, định nghĩa ánh xạ $x \mapsto 2x$ của $\mathbb{R}$ bằng `def dbl (x : ℝ) : ℝ := 2 * x`. Chứng minh rằng bước lặp thứ $n$ có đạo hàm $2^n$ tại điểm bất động $0$, tức là `HasDerivAt dbl^[n] (2 ^ n) 0`, bằng `HasDerivAt.iterate`. Sau đó chứng minh rằng `dbl^[n] = fun x => 2 ^ n * x`, và suy ra cùng đạo hàm đó tại mọi điểm. Vậy số mũ Lyapunov bằng $\log 2$ ở mọi nơi.
:::

::: exercise exr:chao-banks-finite {level=3}
1. Cho $X$ là một tập hữu hạn với mêtric rời rạc, và cho $f$ hoán vị nó thành một chu trình duy nhất. Chứng minh rằng $f$ bắc cầu và có các điểm tuần hoàn trù mật nhưng không có sự phụ thuộc nhạy cảm. Bước nào của chứng minh của @thm:chao-banks không đúng?
2. Chứng minh rằng $x \mapsto 2x$ trên $(0, \infty)$ có sự phụ thuộc nhạy cảm, và rằng nó liên hợp với một ánh xạ của $\mathbb{R}$ không có tính chất đó.
3. Chứng minh rằng một phép liên hợp giữa các ánh xạ của các không gian mêtric compact giữ nguyên sự phụ thuộc nhạy cảm.
:::

::: exercise exr:chao-entropy-power {level=3}
1. Cho $(a_n)$ là các số thực với $a_{m+n} \le a_m + a_n$. Chứng minh rằng $a_n/n \to \inf_n a_n/n$, giới hạn này có thể là $-\infty$.
2. Cho $f$ là một ánh xạ liên tục của một không gian mêtric compact và $k \ge 1$. Chứng minh rằng $h(f^k) = k \, h(f)$.
3. Suy ra rằng ánh xạ logistic $f_\mu$ có $h(f_\mu^2) = 2 h(f_\mu)$, và tìm $h(L^3)$.
:::

::: exercise exr:chao-doubling-shadowing {level=3}
Cho $D$ là ánh xạ nhân đôi trên đường tròn.

1. Cho $(y_k)_{0 \le k \le N}$ là một $\delta$-giả quỹ đạo với $\delta < \frac18$. Viết $\tilde y_{k+1} = 2 \tilde y_k + e_k$ với $|e_k| \le \delta$, và chứng minh rằng $u_k = \sum_{j \ge 0} 2^{-(j+1)} e_{k+j}$ cho một quỹ đạo thật $\tilde y_k + u_k$ $\delta$-bám đuổi nó.
2. Giải thích tại sao quỹ đạo bám đuổi không nhất thiết duy nhất với một giả quỹ đạo hữu hạn, và tại sao nó duy nhất với một giả quỹ đạo đánh chỉ số theo $k \ge 0$ khi $\delta$ nhỏ.
3. Một chương trình tính $D$ bằng số dấu phẩy động nhị phân. Nó tính gì, và quỹ đạo thật nào bám đuổi kết quả đó?
:::

::: exercise exr:chao-entropy-factor {level=3}
1. Chứng minh rằng ánh xạ lều thỏa mãn $T \circ T = T \circ D$, để $T$, như một ánh xạ của đường tròn lên $[0, 1]$, là một phép nửa liên hợp từ $D$ tới $T$.
2. Chứng minh rằng $h(T) \le \log 2$ bằng @thm:chao-entropy-conjugacy.
3. Chứng minh rằng các chữ số nhị phân cho một phép nửa liên hợp từ phép dịch đầy đủ trên hai ký hiệu lên $D$. Nó có phải là một phép liên hợp không?
:::

::: exercise exr:chao-akm {level=4 source=adler1965}
Adler, Konheim và McAndrew định nghĩa entropy bằng các phủ mở. Với một phủ mở hữu hạn $\mathcal{U}$ của một không gian compact $X$, cho $N(\mathcal{U})$ là số nhỏ nhất các tập của nó phủ $X$, và cho $\mathcal{U}_n$ là phủ bởi các tập $U_0 \cap f^{-1}(U_1) \cap \cdots \cap f^{-(n-1)}(U_{n-1})$ với $U_i \in \mathcal{U}$.

1. Chứng minh rằng $\lim \frac1n \log N(\mathcal{U}_n)$ tồn tại, bằng @exr:chao-entropy-power.
2. Cho $h_{AKM}(f)$ là cận trên đúng của các giới hạn này trên mọi phủ mở hữu hạn. Chứng minh rằng nó trùng với @def:chao-entropy trên một không gian mêtric compact, bằng cách dùng các phủ bởi các hình cầu và một số Lebesgue.
3. Suy ra lại @thm:chao-entropy-conjugacy cho các phép liên hợp, mà không dùng mêtric.
:::

::: exercise exr:chao-lorenz-paper {level=4 source=lorenz1963}
Đọc bài báo năm 1963 của Lorenz.

1. Lorenz vẽ các cực đại liên tiếp của $z$, như trong @fig:chao-lorenz-map. Chứng minh rằng một ánh xạ liên tục của một khoảng với $|g'| > 1$ tại mọi nơi nó khả vi, và có hữu hạn điểm góc, không có chu trình hút. Điều này gợi ý gì về hệ Lorenz?
2. Lorenz tính với bước $0.01$ bằng một phương pháp cấp hai. Làm lại @fig:chao-opening với phương pháp Euler và bước $0.01$. Hai phương pháp khớp nhau bao lâu từ cùng một điểm đầu?
3. Giải thích bằng @thm:chao-shadowing tại sao các hình của ông vẫn có thể đáng tin, và tại sao định lý không áp dụng trực tiếp cho hệ Lorenz.
:::
