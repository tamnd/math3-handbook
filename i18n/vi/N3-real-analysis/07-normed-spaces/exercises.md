---
title: Bài tập
source: content/N3-real-analysis/07-normed-spaces/exercises.md
source_hash: "eb7e18d4"
translator: agent
reviewed_by: ""
---

::: exercise exr:nsp-norms-practice {level=1}
1. Trên $[0, 1]$, hãy tìm $\lVert f \rVert_\infty$, $\lVert f \rVert_1$ và $\lVert f \rVert_{C^1}$ với $f(x) = x^3 - x$ và với $f(x) = \sin(\pi x)$.
2. Hãy tìm $\lVert x \rVert_1$, $\lVert x \rVert_2$ và $\lVert x \rVert_\infty$ với dãy $x_k = 2^{-k}$, $k \ge 1$.
3. Với những số thực $p$ nào thì dãy $x_k = k^{-p}$ nằm trong $\ell^1$, trong $\ell^2$, trong $\ell^\infty$ và trong $c_0$?
:::

::: exercise exr:nsp-uniform-or-not {level=1}
Hãy xác định xem $f_n$ có hội tụ đều trên tập đã cho hay không, và tìm giới hạn theo từng điểm.

1. $f_n(x) = x/n$ trên $[0, 1]$, và trên $\mathbb{R}$.
2. $f_n(x) = nx/(1 + n^2 x^2)$ trên $[0, 1]$, và trên $[1, 2]$.
3. $f_n(x) = \sqrt{x^2 + 1/n^2}$ trên $\mathbb{R}$.
4. $\gamma_n(t) = (\cos t, \sin t) + \tfrac1n (\cos nt, \sin nt)$ trên $[0, 2\pi]$, xem như các ánh xạ vào $\mathbb{R}^2$ với $d_2$.
:::

::: exercise exr:nsp-matrix-norms {level=1}
Cho $A$ là ma trận có các hàng $(2, -1)$ và $(1, 3)$.

1. Hãy tìm $\lVert A \rVert$ với chuẩn $\lVert \cdot \rVert_\infty$ trên $\mathbb{R}^2$, nhờ @ex:nsp-operators.
2. Chứng minh rằng với chuẩn $\lVert \cdot \rVert_1$ ở cả hai phía, chuẩn của một ma trận là tổng cột lớn nhất $\max_j \sum_i |a_{ij}|$ của nó. Hãy tìm $\lVert A \rVert$ với chuẩn này.
3. Chứng minh rằng $\lVert A^2 \rVert \le \lVert A \rVert^2$ với cả hai chuẩn, và so sánh hai vế.
:::

::: exercise exr:nsp-integral-operator-norm {level=2}
Cho $k$ liên tục trên $[a, b]^2$, và cho $T$ là toán tử tích phân của @sec:nsp-operators trên $C[a, b]$.

1. Nếu $k \ge 0$, chứng minh rằng $\lVert T \rVert = \max_x \int_a^b k(x, y) \, dy$. Dùng $f = 1$.
2. Hãy tìm $\lVert T \rVert$ với $k(x, y) = x - y$ trên $[0, 1]^2$.
3. Trong trường hợp tổng quát, cho $x_0$ là một điểm tại đó $\int_a^b |k(x, y)| \, dy$ lớn nhất, và đặt $f_\varepsilon(y) = k(x_0, y)/(|k(x_0, y)| + \varepsilon)$. Chứng minh rằng $Tf_\varepsilon(x_0) \ge \int_a^b |k(x_0, y)| \, dy - \varepsilon (b - a)$, và suy ra $\lVert T \rVert = \max_x \int_a^b |k(x, y)| \, dy$.
:::

::: exercise exr:nsp-c0-closed {level=2}
1. Chứng minh rằng $c_0$ là một không gian con đóng của $\ell^\infty$. Vậy $c_0$ là một không gian Banach.
2. Chứng minh rằng $c_{00}$ trù mật trong $c_0$: mỗi $x \in c_0$ là giới hạn của một dãy các phần tử của $c_{00}$.
3. Chứng minh rằng bao đóng của $c_{00}$ trong $\ell^\infty$ là $c_0$. Hãy tìm khoảng cách từ $(1, 1, 1, \dots)$ tới $c_0$.
:::

::: exercise exr:nsp-dini-fails {level=2}
Định lý Dini (@prop:nsp-dini) có bốn giả thiết: $K$ compact, các $f_n$ liên tục, dãy đơn điệu, và giới hạn liên tục. Với mỗi giả thiết, hãy cho một ví dụ trong đó giả thiết đó không thỏa mãn, ba giả thiết còn lại thỏa mãn, và sự hội tụ không đều.
:::

::: exercise exr:nsp-polynomials-incomplete {level=2}
Cho $P$ là không gian các đa thức trên $[0, 1]$, với chuẩn sup.

1. Chứng minh rằng các đa thức Taylor $p_n(x) = \sum_{k \le n} x^k/k!$ tạo thành một dãy Cauchy của $P$ không có giới hạn trong $P$.
2. Chứng minh rằng với mỗi $n$, các đa thức bậc không quá $n$ tạo thành một không gian con đóng của $C[0, 1]$.
3. Chứng minh rằng ánh xạ $p \mapsto p(2)$ tuyến tính trên $P$ và không bị chặn.
:::

::: exercise exr:nsp-power-series-uniform {level=2}
1. Chứng minh rằng $\sum_{n \ge 1} x^n/n^2$ hội tụ đều trên $[-1, 1]$, và tổng của nó liên tục ở đó.
2. Chứng minh rằng chuỗi các đạo hàm $\sum_{n \ge 1} x^{n-1}/n$ hội tụ đều trên $[-r, r]$ với mỗi $r < 1$.
3. Suy ra tổng $f$ của phần 1 khả vi trên $(-1, 1)$, với $f'(x) = \sum_{n \ge 1} x^{n-1}/n$.
:::

::: exercise exr:nsp-volterra {level=2}
Cho $V$ là ánh xạ tuyến tính trên $C[0, 1]$ với $(Vf)(x) = \int_0^x f(t) \, dt$.

1. Chứng minh rằng $|V^k f(x)| \le \lVert f \rVert_\infty \, x^k/k!$, và suy ra $\lVert V^k \rVert \le 1/k!$.
2. Chứng minh rằng chuỗi $S = \sum_k \lambda^k V^k$ hội tụ trong $L(C[0, 1])$ với mỗi số thực $\lambda$, mặc dù $\lVert \lambda V \rVert \ge 1$ khi $|\lambda| \ge 1$.
3. Chứng minh rằng $(I - \lambda V) S = S (I - \lambda V) = I$, trong đó $I$ là ánh xạ đồng nhất. Vậy phương trình $f - \lambda V f = g$ có đúng một nghiệm $f = Sg$ trong $C[0, 1]$.
4. Hãy tìm $f$ với $g = 1$.
:::

::: exercise exr:nsp-lean {level=2 lean=true}
Hãy phát biểu các sự kiện sau trong Lean 4 với Mathlib, và chứng minh mỗi sự kiện bằng một bổ đề của thư viện. Mathlib viết `E →L[ℝ] F` cho các ánh xạ tuyến tính bị chặn, mà nó gọi là các ánh xạ tuyến tính liên tục, và `‖T‖` cho chuẩn toán tử.

1. Cận $\lVert Tx \rVert \le \lVert T \rVert \, \lVert x \rVert$.
2. Nếu $\lVert Tx \rVert \le M \lVert x \rVert$ với mọi $x$, với $M \ge 0$, thì $\lVert T \rVert \le M$.
3. Cận $\lVert ST \rVert \le \lVert S \rVert \, \lVert T \rVert$ của @thm:nsp-bounded-continuous.
4. Trong một không gian Banach, một chuỗi hội tụ tuyệt đối thì hội tụ (@thm:nsp-absolute-series).
:::

::: lean exr:nsp-lean
:::

::: exercise exr:nsp-certified-sup-compute {level=2 compute=true}
1. Hãy viết một chương trình cho @alg:nsp-certified-sup. Kiểm tra nó với $x^n (1 - x)$ trên $[0, 1]$, có giá trị lớn nhất là $n^n/(n + 1)^{n+1}$, với hằng số Lipschitz $2n + 1$.
2. Hãy viết một phiên bản thích nghi, chỉ chia một ô khi cận của ô đó còn vượt giá trị tốt nhất tìm được cho tới lúc đó nhiều hơn một dung sai $\tau$. So sánh số giá trị của $f$ mà hai phiên bản cần với $n = 20$ và $\tau = 10^{-6}$.
3. Dùng chương trình để tìm $\lVert s_n - f \rVert_\infty$ với chuỗi của @ex:nsp-cosine-series và $n = 2, 5, 10$. So sánh với phần dư $t_n$.
:::

::: exercise exr:nsp-absolute-series {level=3}
Hãy chứng minh chiều ngược lại trong @thm:nsp-absolute-series. Cho $V$ là một không gian định chuẩn trong đó mỗi chuỗi hội tụ tuyệt đối đều hội tụ, và cho $(x_n)$ là một dãy Cauchy của $V$.

1. Chọn $n_1 < n_2 < \dots$ sao cho $\lVert x_m - x_{n_j} \rVert < 2^{-j}$ với mọi $m \ge n_j$.
2. Chứng minh rằng chuỗi $\sum_j (x_{n_{j+1}} - x_{n_j})$ hội tụ tuyệt đối, và suy ra dãy con $(x_{n_j})$ hội tụ.
3. Kết luận nhờ @prop:cmpl-cauchy-bounded rằng $(x_n)$ hội tụ.
4. Dùng kết quả này để đưa ra một chứng minh thứ hai cho tính đầy đủ của $\ell^1$.
:::

::: exercise exr:nsp-norms-induction {level=3}
Bài tập này chứng minh @prop:nsp-norms-equivalent bằng quy nạp theo số chiều, không dùng tính compact. Cho $\lVert \cdot \rVert$ là một chuẩn trên một không gian $V$ có cơ sở $e_1, \dots, e_n$, và giả sử khẳng định đúng trong số chiều $n - 1$.

1. Cho $Y$ là không gian con gồm các tổng của $e_1, \dots, e_{n-1}$. Chứng minh rằng $Y$ với chuẩn $\lVert \cdot \rVert$ là đầy đủ, và do đó đóng trong $V$.
2. Cho $\delta$ là khoảng cách từ $e_n$ tới $Y$. Chứng minh rằng $\delta > 0$, và $\lVert y + c e_n \rVert \ge |c| \delta$ với $y \in Y$ và $c \in \mathbb{R}$.
3. Suy ra $\lVert y \rVert \le (1 + \lVert e_n \rVert/\delta) \lVert y + c e_n \rVert$, và hoàn thành chứng minh của $\lVert x \rVert \ge a \lVert x \rVert_1$.
:::

::: exercise exr:nsp-dual-c0 {level=3}
Một ánh xạ tuyến tính bị chặn $V \to \mathbb{R}$ là một phiếm hàm tuyến tính bị chặn. Cho $e_k$ là dãy có $1$ ở vị trí $k$ và $0$ ở những vị trí khác.

1. Với $a \in \ell^1$, đặt $\varphi_a(x) = \sum_k a_k x_k$ với $x \in c_0$. Chứng minh rằng $\varphi_a$ là một phiếm hàm tuyến tính bị chặn trên $c_0$ với $\lVert \varphi_a \rVert = \lVert a \rVert_1$.
2. Cho $\varphi$ là một phiếm hàm tuyến tính bị chặn trên $c_0$, và đặt $a_k = \varphi(e_k)$. Hãy thử $\varphi$ trên dãy $(\pm 1, \dots, \pm 1, 0, 0, \dots)$ gồm các dấu của $a_1, \dots, a_n$, và chứng minh rằng $\sum_k |a_k| \le \lVert \varphi \rVert$.
3. Chứng minh rằng $\varphi = \varphi_a$. Dùng @exr:nsp-c0-closed và tính liên tục của $\varphi$.
:::

::: exercise exr:nsp-riesz-best {level=3}
1. Cho $Y$ là một không gian con hữu hạn chiều của một không gian định chuẩn $V$, và cho $v \in V$. Chứng minh rằng có một $y_0 \in Y$ thỏa mãn $\lVert v - y_0 \rVert = \inf_{y \in Y} \lVert v - y \rVert$. Suy ra bổ đề Riesz đúng với $\theta = 1$ khi $Y$ hữu hạn chiều và $Y \ne V$.
2. Cho $\varphi$ là một phiếm hàm tuyến tính bị chặn trên $V$ với $\varphi \ne 0$, và đặt $Y = \{ x : \varphi(x) = 0 \}$. Chứng minh rằng $Y$ đóng và khoảng cách từ $x$ tới $Y$ là $|\varphi(x)|/\lVert \varphi \rVert$.
3. Trên $c_0$, đặt $\varphi(x) = \sum_k 2^{-k} x_k$. Dùng @exr:nsp-dual-c0 và phần 2 để chứng minh rằng không có $x \in c_0$ nào với $\lVert x \rVert_\infty = 1$ có khoảng cách $1$ tới $Y$. Vậy bổ đề Riesz không đúng với $\theta = 1$.
:::

::: exercise exr:nsp-power-series-trace {level=3}
1. Cho $f_n$ liên tục trên $[a, b]$, và cho $(f_n)$ là Cauchy đều trên $(a, b)$. Chứng minh rằng $(f_n)$ là Cauchy đều trên $[a, b]$.
2. Cho $\sum a_n x^n$ hội tụ đều trên $(-1, 1)$. Chứng minh rằng $\sum a_n$ và $\sum (-1)^n a_n$ hội tụ, và chuỗi hội tụ đều trên $[-1, 1]$.
3. Chứng minh rằng $\sum x^n/n$ không hội tụ đều trên $[0, 1)$, còn $\sum (-1)^n x^n/n$ thì hội tụ đều trên $[0, 1]$.
:::

::: exercise exr:nsp-parallelogram {level=4 source=jordanvonneumann1935}
Một chuẩn đến từ một tích vô hướng khi $\lVert x \rVert^2 = \langle x, x \rangle$ với một dạng song tuyến tính đối xứng $\langle \cdot, \cdot \rangle$ có $\langle x, x \rangle > 0$ với $x \ne 0$. Jordan và von Neumann đã chứng minh năm 1935 rằng điều này xảy ra khi và chỉ khi chuẩn thỏa mãn đẳng thức hình bình hành
$$ \lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2 . $$

1. Chứng minh rằng một chuẩn đến từ một tích vô hướng thì thỏa mãn luật này.
2. Chứng minh rằng các chuẩn của $\ell^1$, $\ell^\infty$ và $C[0, 1]$ không thỏa mãn luật này. Hãy thử $e_1$ và $e_2$, và hai hàm có giá rời nhau.
3. Giả sử luật này đúng, và đặt $\langle x, y \rangle = \tfrac14 \big( \lVert x + y \rVert^2 - \lVert x - y \rVert^2 \big)$. Chứng minh rằng $\langle x, x \rangle = \lVert x \rVert^2$ và dạng này đối xứng.
4. Áp dụng luật cho các cặp $(x + y, z)$ và $(x - y, z)$, trừ hai đẳng thức, và chứng minh rằng $\langle x + z, y \rangle + \langle x - z, y \rangle = 2 \langle x, y \rangle$. Suy ra $\langle x + x', y \rangle = \langle x, y \rangle + \langle x', y \rangle$.
5. Suy ra $\langle c x, y \rangle = c \langle x, y \rangle$, trước tiên với $c$ nguyên, rồi với $c$ hữu tỉ, rồi với $c$ thực nhờ tính liên tục.
:::

::: exercise exr:nsp-riesz-compact {level=4 source=riesz1918}
Riesz đã chứng minh bổ đề của mình năm 1918 để nghiên cứu các phương trình $x - Tx = y$ trong $C[a, b]$, trong đó $T$ gửi hình cầu đơn vị vào một tập compact. Cho $V$ là một không gian định chuẩn và $T \in L(V)$, và giả sử bao đóng của $T(\{ x : \lVert x \rVert \le 1 \})$ là compact.

1. Chứng minh rằng $N = \{ x : Tx = x \}$ là một không gian con đóng của $V$.
2. Chứng minh rằng hình cầu đơn vị đóng của $N$ nằm trong bao đóng của ảnh của hình cầu đơn vị qua $T$, và nó compact.
3. Suy ra $N$ hữu hạn chiều.
4. Chứng minh rằng trên một không gian định chuẩn vô hạn chiều, ánh xạ đồng nhất không gửi hình cầu đơn vị vào một tập compact.
:::
