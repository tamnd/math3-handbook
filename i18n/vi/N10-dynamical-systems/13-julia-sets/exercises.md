---
title: Bài tập
source: content/N10-dynamical-systems/13-julia-sets/exercises.md
source_hash: "4cc8b921"
translator: agent
reviewed_by: ""
---

::: exercise exr:jul-escape-3i {level=1}
Cho $c = 3i$. Hãy tìm bán kính thoát $R$, số $n$ đầu tiên với $|f^n(0)| > R$, và quyết định xem $3i \in M$ hay không. @thm:jul-dichotomy nói gì về $K_{3i}$? Làm lại với $c = -2.1$.
:::

::: exercise exr:jul-orbit-i {level=1}
Hãy tính quỹ đạo của $0$ dưới $z \mapsto z^2 + i$, và quyết định xem $0 \in K_i$ hay không và $i \in M$ hay không. Sau đó tìm các điểm bất động của $z \mapsto z^2 + i$ từ $z = \frac12 \pm \sqrt{\frac14 - i}$, và quyết định xem chúng hút hay đẩy.
:::

::: exercise exr:jul-fixed-chebyshev {level=1}
Hãy tìm các điểm bất động của $z \mapsto z^2 - 2$ và nhân tử của chúng. Dùng @prop:jul-repelling, chứng minh rằng cả hai nằm trong $J_{-2}$, và tìm $t \in [0, \pi]$ với $2\cos t$ bằng từng điểm.
:::

::: exercise exr:jul-conjugacy {level=2}
1. Chứng minh rằng $z \mapsto z^2 + az + b$ liên hợp với $z \mapsto z^2 + c$ với $c = b + a/2 - a^2/4$.
2. Dùng @prop:jul-normal-form để chứng minh rằng ánh xạ logistic $x \mapsto \mu x(1 - x)$ liên hợp với $f_c$ với $c = \mu/2 - \mu^2/4$, như trong @eq:jul-logistic-parameter.
3. Với những $\mu$ nào thì hai ánh xạ logistic cho cùng một $c$? Hãy giải thích câu trả lời bằng một phép liên hợp.
4. Hãy tìm $c$ với $\mu = 3.2$, và kiểm tra rằng nó nằm trong đĩa $|c + 1| < 1/4$ của @sec:jul-mandelbrot. Điều này nói gì về ánh xạ logistic với $\mu = 3.2$?
:::

::: exercise exr:jul-period-two {level=2}
1. Hãy kiểm tra $f^2(z) - z = (z^2 - z + c)(z^2 + z + c + 1)$.
2. Hãy tìm chu trình chu kỳ $2$ với $c = -1$ và với $c = 0$.
3. Với những $c$ nào thì các điểm của nhân tử thứ hai trùng với các điểm bất động? Hãy tìm nhân tử của điểm bất động ở đó.
4. Hãy tìm các điểm chu kỳ $2$ với $c = -2$, và chứng minh rằng chúng nằm trong $[-2, 2]$.
:::

::: exercise exr:jul-disc-boundary {level=2}
Chứng minh rằng trên đường tròn $|c + 1| = 1/4$, chu trình chu kỳ $2$ có nhân tử $e^{i\theta}$ khi $c = -1 + e^{i\theta}/4$. Những điểm nào của đường tròn nằm trên đường thẳng thực, và điều gì xảy ra với chu trình ở đó?
:::

::: exercise exr:jul-real-steps {level=2}
Cho $c > 1/4$ thực. Chứng minh rằng quỹ đạo của $0$ rời khỏi $[-2, 2]$ sau nhiều nhất $2/(c - \frac14) + 1$ bước. Hãy so sánh cận này với $30$ bước của @pit:jul-slow với $c = 0.26$, và với $312$ bước với $c = \frac14 + 10^{-4}$.
:::

::: exercise exr:jul-cardioid-third {level=2}
Hãy tìm điểm $c$ trên biên của đường tim chính tại đó điểm bất động hút có nhân tử $e^{2\pi i/3}$. Hãy so sánh nó với con thỏ $c = -0.1226 + 0.7449i$ và với argument $0.333176$ vòng của nhân tử của $\alpha$ trong @sec:jul-basins.
:::

::: exercise exr:jul-misiurewicz {level=2}
Cho $c = i$. Chứng minh rằng quỹ đạo của $0$ rơi vào một chu trình chu kỳ $2$, tìm nhân tử của chu trình đó, và suy ra từ @rem:jul-one-cycle rằng $f_i$ không có chu trình hút nào.
:::

::: exercise exr:jul-escape-sharp {level=3}
Đặt $r_0 = \frac12 + \sqrt{\frac14 + |c|}$.

1. Chứng minh rằng $|z| > r_0$ kéo theo $f^n(z) \to \infty$, nên $K_c \subseteq D_{r_0}$.
2. Chứng minh rằng $r_0 \le \max(2, |c|)$, với dấu bằng chỉ khi $|c| = 2$.
3. Dùng trường hợp $c = -|c|$, chứng minh rằng $r_0$ là bán kính nhỏ nhất dùng được cho mọi $c$ có một môđun cho trước.
4. Với $c = i$, hãy so sánh $r_0$ với $R = 2$.
:::

::: exercise exr:jul-chebyshev-cycles {level=3}
Cho $f(z) = z^2 - 2$. Dùng @thm:jul-chebyshev để chứng minh rằng $2^n$ nghiệm của $f^n(z) = z$ là $2\cos(2\pi k/(2^n - 1))$ và $2\cos(2\pi k/(2^n + 1))$, và rằng $|(f^n)'(z)| = 2^n$ tại mỗi nghiệm trừ $z = 2$. Vậy mọi chu trình của $f$ đều đẩy, và chúng trù mật trong $J_{-2}$.
:::

::: exercise exr:jul-circle-two {level=3}
Chứng minh rằng $M$ gặp đường tròn $|c| = 2$ chỉ tại $c = -2$. Gợi ý: với $|c| = 2$, hãy so sánh $|c^2 + c| = 2|c + 1|$ với $2$.
:::

::: exercise exr:jul-cantor-extend {level=3}
Cho $|c| > (5 + 2\sqrt5)/4 = 2.368034$. Chứng minh rằng có một $r$ với $r^2 - r \ge |c|$ và $|c| - r > \frac14$, và khi đó chứng minh của @thm:jul-cantor đúng với $\kappa = 1/(2\sqrt{|c| - r}) < 1$. Hãy kiểm tra các số $r = 2.2$ và $\kappa = 0.9129$ của @fig:jul-cantor.
:::

::: exercise exr:jul-area-compute {level=2 compute=true}
Hãy chạy hàm `Area` của gói Go `julia` với $h = 0.01, 0.005, 0.0025$ và $n_{\max} = 100, 10^3, 10^4$. Vì sao các ước lượng giảm khi $n_{\max}$ tăng, và vì sao số hạng biên không co lại theo $n_{\max}$? Nếu số hạng biên tỉ lệ với $h$ thì $h$ phải nhỏ đến đâu để số hạng này xuống dưới $0.01$?
:::

::: exercise exr:jul-two-methods-compute {level=3 compute=true}
Hãy vẽ $J_{-1}$ và tập Julia của con thỏ theo hai cách: như các ô biên của một lưới thời gian thoát (@alg:jul-escape), và bằng phép lặp ngược (@alg:jul-inverse) với $10^5$ điểm. Với mỗi phương pháp, hãy đếm tỉ lệ các ô biên của lưới mà nó chạm tới. Phép lặp ngược chạm tới những phần nào của $J_c$ sau cùng?
:::

::: exercise exr:jul-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy định nghĩa $g(z) = z^2 - 2$ trên $\mathbb{C}$. Chứng minh rằng $2$ là một điểm bất động của $g$ (`Function.IsFixedPt`) và rằng $\lVert g^{[n]}(0) \rVert \le 2$ với mọi $n$.
:::

::: exercise exr:jul-dense-cycles {level=4 source=julia1918}
Julia đã chứng minh rằng $J_c$ là bao đóng của các điểm tuần hoàn của nó. Hãy chứng minh điều này trong ba bước. Cho $U$ là một đĩa mở gặp $J_c$, không chứa $c$, và đủ nhỏ để $f^{-1}$ có hai nhánh liên tục $g_1 \ne g_2$ trên $U$.

1. Giả sử $f^n(z) \ne g_1(z)$ và $f^n(z) \ne g_2(z)$ với mọi $z \in U$ và $n \ge 1$. Chứng minh rằng $h_n = (f^n - g_1)/(g_2 - g_1)$ bỏ qua các giá trị $0$ và $1$ trên $U$.
2. Từ định lý Montel về các giá trị bị bỏ qua (xem mục cuối của chương), hãy suy ra rằng $f^n$ là chuẩn tắc trên $U$, điều này sai.
3. Hãy kết luận rằng $U$ chứa một điểm tuần hoàn.
:::

::: exercise exr:jul-full {level=4 source=douady1982}
Douady và Hubbard đã chứng minh rằng $M$ liên thông. Một bước đầu tiên là $M$ không có lỗ: $\mathbb{C} \setminus M$ liên thông. Hãy chứng minh điều này.

1. Chứng minh rằng một đa thức $P$ thỏa mãn $P(c_0) = \frac{1}{2\pi}\int_0^{2\pi} P(c_0 + re^{it})\,dt$, và suy ra rằng trên bao đóng của một tập mở bị chặn $W$, giá trị lớn nhất của $|P|$ đạt được trên $\partial W$.
2. Cho $W$ là một thành phần liên thông bị chặn của $\mathbb{C} \setminus M$. Áp dụng bước 1 cho $P_n(c) = f_c^n(0)$ trên $W$, và đi tới một mâu thuẫn với @thm:jul-mandelbrot-disc.
:::
