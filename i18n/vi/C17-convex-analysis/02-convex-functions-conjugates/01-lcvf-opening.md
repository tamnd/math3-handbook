---
title: "Một dạng toàn phương không bị chặn"
source: content/C17-convex-analysis/02-convex-functions-conjugates/01-lcvf-opening.md
source_hash: "07e334ef"
translator: agent
reviewed_by: ""
---

Trong mục này, $\ell^2$ là không gian Hilbert của các dãy số thực $x = (x_1, x_2, \dots)$ với $\lVert x \rVert^2 = \sum x_n^2 < \infty$, và $e_n$ là vectơ đơn vị thứ $n$. Cho
$$ f(x) = \sum_{n=1}^\infty n x_n^2 \in [0, +\infty] , $$ {#eq:lcvf-opening}
với giá trị $+\infty$ khi chuỗi phân kỳ. Miền hữu hiệu $\operatorname{dom} f$ của nó là tập các điểm mà tại đó chuỗi hội tụ.

## Hàm số

**Tính lồi.** Mỗi tổng riêng $f_N(x) = \sum_{n \le N} n x_n^2$ lồi, và $f = \sup_N f_N$ cũng vậy. Miền hữu hiệu là một không gian con: $f(tx) = t^2 f(x)$, và $f(x + z) \le 2 f(x) + 2 f(z)$.

**Một miền hữu hiệu trù mật không có điểm trong.** Miền hữu hiệu chứa các dãy hữu hạn, nên nó trù mật. Bây giờ cho $x \in \operatorname{dom} f$ và $\varepsilon > 0$, và cho $w = (1, \frac12, \frac13, \dots)$. Khi đó $w \in \ell^2$, nhưng $f(w) = \sum 1/n = \infty$. Nếu $x + \varepsilon w$ thuộc $\operatorname{dom} f$, thì $w = \varepsilon^{-1}((x + \varepsilon w) - x)$ cũng sẽ thuộc không gian con $\operatorname{dom} f$. Vậy $x + \varepsilon w \notin \operatorname{dom} f$, mặc dù khoảng cách từ nó tới $x$ là $\varepsilon \lVert w \rVert$. Không hình cầu nào quanh $x$ nằm trong $\operatorname{dom} f$.

**Tính nửa liên tục dưới.** Mỗi $f_N$ liên tục, nên mỗi tập $\{ f \le r \} = \bigcap_N \{ f_N \le r \}$ đóng, và $f$ nửa liên tục dưới (@sec:lcvf-lsc).

**Không có điểm liên tục nào trong miền hữu hiệu.** Cho $x \in \operatorname{dom} f$, và đặt $t_n = n^{-1/4}$. Khi đó $t_n e_n \to 0$, và
$$ f(x + t_n e_n) = f(x) + 2 n t_n x_n + n t_n^2 \ge f(x) + \sqrt{n} - 2 n^{3/4} \lvert x_n \rvert . $$
Các số hạng $n x_n^2$ của một chuỗi hội tụ dần tới $0$, nên $\lvert x_n \rvert \le n^{-1/2}$ với mọi $n$ đủ lớn. Khi đó $2 n^{3/4} \lvert x_n \rvert \le 2 n^{1/4}$, và $f(x + t_n e_n) \ge f(x) + \sqrt{n} - 2 n^{1/4} \to \infty$. Vậy $f$ không liên tục tại $x$. Tại một điểm nằm ngoài $\operatorname{dom} f$, tính nửa liên tục dưới cho $f(z) \to +\infty$, nên $f$ mất tính liên tục đúng tại các điểm mà ở đó nó hữu hạn.

## Bạn đồng hành

**Hàm liên hợp.** Với $y \in \ell^2$, cho
$$ f^*(y) = \sup_{x \in \ell^2} \big( \langle x, y \rangle - f(x) \big) . $$
Chỉ các điểm của $\operatorname{dom} f$ là đáng kể. Với chúng, đưa từng số hạng về bình phương đủ, ta được
$$ \langle x, y \rangle - f(x) = \sum_{n=1}^\infty \Big( \frac{y_n^2}{4n} - n \Big( x_n - \frac{y_n}{2n} \Big)^2 \Big) \le \sum_{n=1}^\infty \frac{y_n^2}{4n} . $$ {#eq:lcvf-opening-square}
Dãy hữu hạn $x^N$ với $x^N_n = y_n/(2n)$ khi $n \le N$ và $0$ ở các vị trí sau đó cho giá trị $\sum_{n \le N} y_n^2/(4n)$. Vậy
$$ f^*(y) = \sum_{n=1}^\infty \frac{y_n^2}{4n} \le \frac14 \lVert y \rVert^2 . $$ {#eq:lcvf-opening-conjugate}
Hàm này hữu hạn và liên tục: $f^*(y) = \langle T y, y \rangle$ với toán tử bị chặn $T y = (y_n/(4n))$.

::: example ex:lcvf-opening-numbers (Hàm liên hợp tại dãy điều hòa)
Lấy $y = (1, \frac12, \frac13, \dots)$. Khi đó @eq:lcvf-opening-conjugate cho $f^*(y) = \sum 1/(4n^3)$, tức là $\frac14 \zeta(3) \approx 0.300514$. Các điểm $x^N$ cho các cận dưới $0.25$, $0.28125$ và $0.290509$ với $N = 1, 2, 3$, và $0.299383$ với $N = 10$. Supremum đạt được tại $x_n = 1/(2n^2)$.
:::

::: example ex:lcvf-truncated (Hàm liên hợp của một tổng bị cắt)
Tổng riêng $f_N$ hữu hạn và liên tục trên $\ell^2$, và $f_N \le f$. Hàm liên hợp của nó là
$$ f_N^*(y) = \begin{cases} \sum_{n \le N} y_n^2/(4n) & \text{nếu } y_n = 0 \text{ với mọi } n > N , \\ +\infty & \text{trong các trường hợp khác} . \end{cases} $$
Thật vậy, nếu $y_m \ne 0$ với một $m > N$, thì các điểm $t y_m e_m$ cho $t y_m^2 \to \infty$. Trong trường hợp còn lại, @eq:lcvf-opening-square chạy trên $n \le N$. Vậy $f_N$ là hàm tốt hơn nhưng lại có hàm liên hợp xấu hơn: tại dãy điều hòa $y$, mỗi $f_N^*(y)$ đều là $+\infty$.
:::

**Liên hợp của hàm liên hợp.** Hàm $f^*$ là một dạng toàn phương bị chặn, và phép tính của @eq:lcvf-opening-square với hai vai trò đổi chỗ cho
$$ f^{**}(x) = \sup_{y \in \ell^2} \big( \langle x, y \rangle - f^*(y) \big) = \sum_{n=1}^\infty n x_n^2 = f(x) . $$
Các dãy cắt cụt của $y_n = 2n x_n$ cho giá trị này, kể cả khi nó là $+\infty$. Vậy bạn đồng hành tốt nhớ trọn vẹn hàm xấu. Định lý Fenchel-Moreau (@thm:lcvf-fenchel-moreau) nói rằng điều này đúng với mọi hàm lồi chính thường nửa liên tục dưới.

## Những gì bạn đồng hành không thấy

::: example ex:lcvf-opening-not-lsc (Một hàm mà hàm liên hợp không phân biệt được với f)
Cho $g(x) = f(x)$ khi $x$ là một dãy hữu hạn, và $g(x) = +\infty$ trong các trường hợp khác. Khi đó $g$ lồi, vì các dãy hữu hạn tạo thành một không gian con. Các điểm $x^N$ trong phép tính $f^*$ là các dãy hữu hạn, nên $g^* = f^*$, và $g^{**} = f^{**} = f$. Nhưng $g \ne f$: tại $x = (2^{-1}, 2^{-2}, 2^{-3}, \dots)$ ta có $g(x) = +\infty$ và $f(x) = \sum n 4^{-n} = \frac49$. Hàm $g$ không nửa liên tục dưới: các dãy cắt cụt của $x$ dần tới $x$ và có các giá trị nhỏ hơn $\frac49$.
:::

Vậy hàm liên hợp chỉ thấy hàm lồi nửa liên tục dưới lớn nhất nằm dưới một hàm, khi hàm đó có một cận dưới afin liên tục (@cor:lcvf-closed-hull). Hàm $f$ của @eq:lcvf-opening còn là $2$-lồi mạnh, và @sec:lcvf-strong-smooth giải thích vì sao khi đó $f^*$ có gradient với hằng số Lipschitz $\frac12$.

::: check chk:lcvf-opening
Cho $a_n > 0$ và $h(x) = \sum a_n x_n^2$ trên $\ell^2$. Tìm $h^*$. Với $a_n = 2^{-n}$, $h$ hữu hạn ở đâu, $h^*$ hữu hạn ở đâu, và hàm nào trong hai hàm này liên tục?
:::
