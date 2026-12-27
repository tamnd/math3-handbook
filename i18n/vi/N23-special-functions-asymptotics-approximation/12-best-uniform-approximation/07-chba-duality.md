---
title: "Tính đối ngẫu và xấp xỉ trung bình"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/07-chba-duality.md
source_hash: "89d84b36"
translator: agent
reviewed_by: ""
---

## Khoảng cách như một giá trị lớn nhất

Khoảng cách từ $f$ đến $V$ là một giá trị nhỏ nhất trên $V$. Nó cũng là một giá trị lớn nhất trên những bộ trọng số nhất định. Mỗi xấp xỉ cho một cận trên của khoảng cách, mỗi bộ trọng số cho một cận dưới, và các cận tốt nhất ở hai phía trùng nhau.

::: theorem thm:chba-duality (Tính đối ngẫu) {lean="none: Mathlib không có định lý nào về xấp xỉ đều tốt nhất; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V \subseteq C(K)$ là một không gian tuyến tính có số chiều $n \ge 1$, và cho $f \in C(K)$ với $f \notin V$. Khi đó
$$ \operatorname{dist}(f, V) = \max \sum_{i=1}^k c_i \, f(x_i) . $$
Ở đây giá trị lớn nhất được lấy trên mọi cách chọn $k \le n + 1$ điểm $x_i \in K$ và các số thực $c_i$ sao cho $\sum_i |c_i| = 1$ và $\sum_i c_i v(x_i) = 0$ với mọi $v \in V$.
:::

::: proof
Với những điểm và số như vậy và với $u \in V$, ta có $\sum c_i f(x_i) = \sum c_i (f - u)(x_i) \le \lVert f - u \rVert$. Vậy mỗi tổng này không vượt quá khoảng cách. Bây giờ cho $p$ là một xấp xỉ tốt nhất (@prop:chba-existence) và $e = f - p$, rồi lấy các điểm và các số $\lambda_i$ của @prop:chba-certificate. Với $c_i = \lambda_i \operatorname{sgn} e(x_i)$ ta có $\sum |c_i| = 1$, và theo @eq:chba-certificate
$$ \sum_i c_i f(x_i) = \sum_i c_i e(x_i) = \sum_i \lambda_i |e(x_i)| = \lVert e \rVert = \operatorname{dist}(f, V) . $$
:::

Trong giải tích hàm, khoảng cách từ một điểm đến một không gian con của một không gian định chuẩn là giá trị lớn nhất của một phiếm hàm có chuẩn 1 và triệt tiêu trên không gian con ấy (@prop:hahn-distance). Định lý trên nói rằng ở đây chỉ cần một tổng hữu hạn của nhiều nhất $n + 1$ giá trị tại các điểm.

::: example ex:chba-chebyshev-weights (Trọng số cho các điểm Chebyshev)
Đặt $N = n + 1$ và $\eta_j = \cos \frac{j\pi}{N}$ với $0 \le j \le N$. Ta khẳng định rằng các trọng số $(-1)^j$, lấy một nửa khi $j = 0$ và $j = N$, triệt tiêu trên $\mathcal{P}_n$. Chỉ cần xét $T_k$ với $0 \le k \le n$. Hai lần tổng ứng với $T_k$ là
$$ \sum_{j=-N+1}^{N} (-1)^j \cos \frac{jk\pi}{N} = \operatorname{Re} \sum_{j=-N+1}^N r^j , \qquad r = e^{i \pi (k + N)/N} . $$
Vì $r^{2N} = 1$ và $r \ne 1$, tổng của $2N$ lũy thừa liên tiếp bằng 0. Các giá trị tuyệt đối của các trọng số có tổng là $N$. Vậy với mỗi $f \in C[-1, 1]$
$$ E_n(f) \ge \frac{1}{n + 1} \Big| \tfrac12 f(\eta_0) - f(\eta_1) + f(\eta_2) - \dots + \tfrac12 (-1)^{n+1} f(\eta_{n+1}) \Big| . $$ {#eq:chba-chebyshev-bound}
Đối với $e^x$ và $n = 2$, các điểm là $1$, $\frac12$, $-\frac12$, $-1$, và cận là $\frac13 \big( \sinh 1 - 2 \sinh \frac12 \big) = 0.0443369$. Khoảng cách là $0.0450174$.
:::

## Xấp xỉ trung bình tốt nhất

Nếu sai số được phép lớn trên một tập nhỏ, ta đo sai số bằng tích phân của giá trị tuyệt đối của nó. Với $f \in L^1[-1, 1]$ đặt $\lVert f \rVert_1 = \int_{-1}^1 |f(x)| \, dx$. Một xấp xỉ tốt nhất theo chuẩn này được gọi là một *xấp xỉ trung bình* tốt nhất. Tiêu chuẩn ở đây có cùng dạng với tiêu chuẩn Kolmogorov, với một tích phân thay cho các điểm cực trị.

::: theorem thm:chba-mean (Xấp xỉ trung bình tốt nhất) {lean="none: Mathlib không có tiêu chuẩn nào cho xấp xỉ tốt nhất trong không gian L1; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V$ là một không gian con tuyến tính của $L^1[-1, 1]$, cho $f \in L^1[-1, 1]$ và $p \in V$. Khi đó $\lVert f - p \rVert_1 \le \lVert f - u \rVert_1$ với mọi $u \in V$ khi và chỉ khi
$$ \Big| \int_{-1}^1 q \, \operatorname{sgn}(f - p) \, dx \Big| \le \int_{\{f = p\}} |q| \, dx \qquad \text{với mọi } q \in V . $$ {#eq:chba-mean}
:::

::: proof
Đặt $e = f - p$ và $Z = \{ e = 0 \}$, và với $q \in V$ đặt
$$ D(q) = - \int_{-1}^1 q \operatorname{sgn} e \, dx + \int_Z |q| \, dx . $$
Vì trong $D(-q)$ số hạng thứ nhất có dấu ngược lại, @eq:chba-mean nói rằng $D(q) \ge 0$ với mọi $q \in V$.

Giả sử điều này đúng, và cho $u \in V$ và $q = u - p$. Bên ngoài $Z$ ta có $|e - q| \ge (e - q) \operatorname{sgn} e = |e| - q \operatorname{sgn} e$, và trên $Z$ ta có $|e - q| = |q|$. Vậy $\lVert f - u \rVert_1 = \lVert e - q \rVert_1 \ge \lVert e \rVert_1 + D(q) \ge \lVert e \rVert_1$.

Ngược lại, giả sử $p$ là tốt nhất và $q \in V$. Với $0 < t \le 1$, thương $\frac{|e - tq| - |e|}{t}$ có giá trị tuyệt đối không vượt quá $|q|$. Khi $t \to 0$, thương này tiến tới $-q \operatorname{sgn} e$ bên ngoài $Z$ và tiến tới $|q|$ trên $Z$. Theo định lý hội tụ bị trội (@thm:mct-dominated)
$$ 0 \le \frac{\lVert e - tq \rVert_1 - \lVert e \rVert_1}{t} \to D(q) \qquad (t \to 0+) . $$
:::

Nếu $f = p$ chỉ trên một tập có độ đo 0, thì điều kiện là $\int q \operatorname{sgn}(f - p) \, dx = 0$ với mọi $q \in V$. Điều kiện này chỉ phụ thuộc những chỗ mà $f - p$ đổi dấu, và không phụ thuộc độ lớn của $f - p$. Đối với các đa thức, có một cách chọn những chỗ này dùng được cho nhiều hàm $f$ cùng một lúc: đó là các không điểm của $U_{n+1}$. Các không điểm này là $x_k = \cos \frac{k\pi}{n + 2}$ với $1 \le k \le n + 1$, vì $U_{n+1}(\cos \theta) = \frac{\sin (n+2)\theta}{\sin \theta}$.

::: corollary cor:chba-canonical (Nội suy tại các không điểm của $U_{n+1}$) {lean="none: Mathlib có các không điểm của các đa thức Chebyshev loại hai, nhưng không có tiêu chuẩn nào cho xấp xỉ tốt nhất trong không gian L1"}
Cho $n \ge 0$.

1. Với mỗi đa thức $q$ bậc nhiều nhất là $n$, ta có $\int_{-1}^1 q \, \operatorname{sgn} U_{n+1} \, dx = 0$.
2. Cho $f \in C[-1, 1]$ và $p \in \mathcal{P}_n$. Nếu các không điểm của $f - p$ trong $(-1, 1)$ là đúng các không điểm của $U_{n+1}$, và $f - p$ đổi dấu tại mỗi điểm này, thì $p$ là một xấp xỉ trung bình tốt nhất của $f$, và
$$ \lVert f - p \rVert_1 = \Big| \int_{-1}^1 f \, \operatorname{sgn} U_{n+1} \, dx \Big| . $$ {#eq:chba-mean-error}
3. Nếu $f \in C[-1, 1]$ có $n + 1$ đạo hàm trong $(-1, 1)$ và $f^{(n+1)}$ không có không điểm nào trong khoảng đó, thì đa thức $p \in \mathcal{P}_n$ với $p(x_k) = f(x_k)$ khi $1 \le k \le n + 1$ thỏa mãn điều kiện trong phần 2.
:::

::: proof
*Phần 1.* Đặt $N = n + 2$ và $x = \cos \theta$. Tích phân là $\int_0^\pi q(\cos \theta) \sin \theta \, S(\theta) \, d\theta$ với $S(\theta) = \operatorname{sgn} \sin N\theta$. Vì $2 \cos m\theta \sin \theta = \sin (m+1)\theta - \sin (m-1)\theta$, hàm $q(\cos \theta) \sin \theta$ là một tổ hợp tuyến tính của các hàm $\sin j\theta$ với $1 \le j \le n + 1 = N - 1$. Các hàm $\sin j\theta \, S(\theta)$ là chẵn, nên chỉ cần chỉ ra rằng $I_j = \int_{-\pi}^\pi e^{ij\theta} S(\theta) \, d\theta$ bằng 0 với $0 < j < N$. Ta tịnh tiến $\theta$ một đoạn $\frac\pi N$. Vì $S(\theta + \frac\pi N) = - S(\theta)$ và mọi hàm đều có chu kỳ $2\pi$, ta được $I_j = - e^{ij\pi/N} I_j$. Thừa số này khác 1, vì $0 < \frac{j\pi}{N} < \pi$. Vậy $I_j = 0$.

*Phần 2.* Có một dấu $\sigma$ với $\operatorname{sgn}(f - p) = \sigma \operatorname{sgn} U_{n+1}$ bên ngoài một tập hữu hạn. Theo phần 1, vế trái của @eq:chba-mean bằng 0 với mọi $q \in \mathcal{P}_n$. Vậy $p$ là tốt nhất. Hơn nữa $\lVert f - p \rVert_1 = \sigma \int (f - p) \operatorname{sgn} U_{n+1} \, dx$, và theo phần 1 số hạng chứa $p$ bằng 0.

*Phần 3.* Hàm $e = f - p$ có $n + 1$ không điểm $x_k$. Nếu hàm này có thêm một không điểm trong $(-1, 1)$, thì theo định lý Rolle, $e'$ có ít nhất $n + 1$ không điểm, $e''$ có ít nhất $n$ không điểm, và cứ thế, và $e^{(n+1)} = f^{(n+1)}$ có ít nhất một không điểm. Nếu $e$ không đổi dấu tại một $x_k$ nào đó, thì $e'(x_k) = 0$, và $e'$ có không điểm này cùng với $n$ không điểm khác ở giữa các $x_k$. Điều này cho cùng mâu thuẫn như trên.
:::

@fig:chba-mean cho thấy trường hợp $n = 3$.

::: figure fig:chba-mean {fig=n23-chba-mean width=1}
Xấp xỉ trung bình tốt nhất với $n = 3$. (a) Đa thức $U_4$ (nét liền) và dấu của nó (nét đứt). Tích phân của dấu này nhân với một đa thức bậc ba bằng 0. (b) Hàm $x^4$ (nét liền) và đa thức bậc ba tốt nhất của nó $\frac{12 x^2 - 1}{16}$ (nét đứt). Hai đồ thị gặp nhau tại bốn không điểm $\pm 0.3090$ và $\pm 0.8090$ của $U_4$, và hiệu của hai hàm đổi dấu tại các điểm này.
:::

::: example ex:chba-mean-line (Đường thẳng xấp xỉ trung bình tốt nhất cho $e^x$)
Với $n = 1$, các không điểm của $U_2 = 4x^2 - 1$ là $\pm \frac12$, và $f'' = e^x$ không có không điểm nào. Vậy đường thẳng xấp xỉ trung bình tốt nhất cắt đồ thị tại $\pm \frac12$. Đường này là
$$ p(x) = \cosh \tfrac12 + 2x \sinh \tfrac12 = 1.127626 + 1.042191 \, x . $$
Theo @eq:chba-mean-error, sai số trung bình của đường này là $\int_{1/2}^1 e^x \, dx + \int_{-1}^{-1/2} e^x \, dx - \int_{-1/2}^{1/2} e^x \, dx = 2 \sinh 1 - 4 \sinh \frac12 = 0.266021$. Đường thẳng của @sec:chba-opening có sai số trung bình $0.338024$. Đối với chuẩn max thì ngược lại. Theo chuẩn này, đường thẳng xấp xỉ trung bình tốt nhất có sai số $0.548465$ tại $x = 1$, còn sai số tốt nhất là $0.278802$.
:::

::: pitfall pit:chba-mean-points (Các điểm không phụ thuộc $f$, nhưng định lý có một điều kiện)
Phép nội suy tại các không điểm của $U_{n+1}$ là một ánh xạ tuyến tính, và đơn giản hơn nhiều so với phương pháp thay điểm. Nhưng @cor:chba-canonical chỉ bảo đảm rằng phép nội suy này cho xấp xỉ trung bình tốt nhất đối với những hàm có sai số đổi dấu tại các điểm này và không đổi dấu ở nơi nào khác. Đối với các hàm khác, điều đó có thể sai. Với $f = |x|$ và $n = 1$, phép nội suy tại $\pm \frac12$ cho hằng số $\frac12$, và sai số đổi dấu đúng tại hai điểm đó. Vậy hằng số này là tốt nhất. Với $n = 2$, các không điểm của $U_3$ là $0$ và $\pm \frac{1}{\sqrt 2}$. Đa thức nội suy là $\sqrt2 \, x^2$, và sai số không đổi dấu tại 0. Vậy @cor:chba-canonical không nói gì về đa thức này.
:::

::: check chk:chba-duality
1. Viết $E_0(f)$ dưới dạng giá trị lớn nhất của @thm:chba-duality. Những điểm và những số $c_i$ nào xuất hiện?
2. Từ @thm:chba-mean, tìm hằng số xấp xỉ trung bình tốt nhất cho một hàm tăng nghiêm ngặt $f \in C[-1, 1]$.
3. Đa thức nào bậc nhiều nhất là 2 là xấp xỉ trung bình tốt nhất của $x^3$ trên $[-1, 1]$?
:::
