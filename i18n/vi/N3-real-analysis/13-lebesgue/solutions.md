---
title: Lời giải
source: content/N3-real-analysis/13-lebesgue/solutions.md
source_hash: "06ece119"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:leb-measure-zero
1. Khoảng $(0, \varepsilon/2)$ chứa mọi điểm $\frac1n$ với $n > 2/\varepsilon$. Các điểm còn lại là hữu hạn, chẳng hạn có $m$ điểm. Phủ mỗi điểm bởi một khoảng mở có độ dài $\varepsilon / (2m + 2)$. Tổng độ dài nhỏ hơn $\varepsilon$.
2. Cả hai tập đều đếm được: $\mathbb{Z}$ đếm được, và tập thứ hai là ảnh của tập đếm được các số hữu tỉ dương qua $q \mapsto \sqrt q$. Dùng @prop:leb-countable-union.
3. Nếu $A$ có độ đo không thì mỗi tập con của nó cũng vậy. Ngược lại, $A$ là hợp của các tập $A \cap [-n, n]$, và @prop:leb-countable-union áp dụng được.
:::

::: answer chk:leb-oscillation
1. Với $\lfloor x \rfloor$, mỗi khoảng quanh $0$ chứa các giá trị $-1$ và $0$, nên $\omega_f(0) = 1$. Với $x \sin(1/x)$ ta có $|f(x)| \le |x|$, nên $f$ liên tục tại $0$ và $\omega_f(0) = 0$.
2. Hàm này liên tục tại mỗi điểm trừ $\frac12$, nơi nó nhảy một lượng $1$. Vậy $D_\varepsilon = \{ \frac12 \}$ với $0 < \varepsilon \le 1$.
3. Theo phần 3 của @ex:leb-oscillations, $\omega_T = T$. Vậy $D_{1/3}$ là tập các phân số có mẫu số nhiều nhất là $3$: $\{0, \frac13, \frac12, \frac23, 1\}$.
:::

::: answer chk:leb-criterion
1. Hàm này bị chặn, và nó liên tục tại mỗi điểm trừ $0$ và các điểm $\frac1n$. Tập này đếm được, nên nó có độ đo không, và hàm khả tích.
2. Hàm này liên tục tại mỗi điểm ngoài tập Cantor $C$, vốn là tập đóng, và gián đoạn tại mỗi điểm của $C$, vì $C$ không chứa khoảng nào. Tập $C$ có độ đo không (@ex:leb-cantor-null), nên hàm khả tích. Mỗi mảnh của một phân hoạch chứa những điểm ngoài $C$, nên các tổng dưới bằng $0$, và tích phân bằng $0$.
3. Lập luận với @eq:leb-gap chỉ đếm các mảnh có phần trong chứa một điểm của $D_{1/n}$. Một điểm chia $x_i$ của $P$ có thể có dao độ $\frac1n$ trong khi hai mảnh kề nó mỗi mảnh có dao độ nhỏ hơn. Một ví dụ là hàm bằng $0$ ở bên trái $x_i$, bằng $\frac{1}{2n}$ tại $x_i$, và bằng $\frac1n$ ở bên phải. Hữu hạn điểm này cần các khoảng riêng của chúng.
:::

::: answer chk:leb-consequences
1. Có. Hàm căn bậc hai liên tục trên $[0, 1]$, nên $\sqrt T$ khả tích theo @prop:leb-compositions. Mỗi mảnh của một phân hoạch chứa một điểm vô tỉ, nên các tổng dưới bằng $0$, và tích phân bằng $0$.
2. Một phủ của tập lớn hơn cũng là một phủ của tập con.
3. Không. Nếu $\mathbf 1_G = 1 - \mathbf 1_S$ khả tích, thì $\mathbf 1_S = 1 - \mathbf 1_G$ cũng khả tích, trái với @prop:leb-fat-cantor.
:::

::: answer chk:leb-almost-everywhere
1. Không. Cho $g$ liên tục trên $[0, 1]$ với $g = f$ hầu khắp nơi. Cho $x \in (0, 1]$. Tập mà $g \ne f$ không chứa khoảng nào, nên có các điểm $y_k \to x$ với $g(y_k) = f(y_k)$. Cả hai hàm đều liên tục tại $x$, nên $g(x) = f(x)$. Khi đó $g = \sin(1/x)$ trên $(0, 1]$, và hàm này không có giới hạn tại $0$, nên $g$ không liên tục tại $0$.
2. Cho $\varphi = c_i$ trên mảnh mở $(x_{i-1}, x_i)$. Khi đó $c_i \ge 0$ và $\sum_i c_i (x_i - x_{i-1}) = 0$, nên mỗi $c_i = 0$. Vậy $\varphi = 0$ trừ tại các điểm $x_i$.
3. Ta có $\varphi_0 = 1$ và $\varphi_k \le 1$, nên $d_1(\varphi_0, \varphi_k) = 1 - (\frac12 + 2^{-k-1}) = \frac12 - 2^{-k-1}$.
:::

::: answer chk:leb-riesz-integral
1. Hàm này bằng $0$ hầu khắp nơi, vì các số hữu tỉ có độ đo không. Vậy nó là một hàm trên với $\varphi_n = 0$, và tích phân của nó bằng $0$.
2. Có. Nếu $\varphi_n \uparrow f$ hầu khắp nơi với tích phân bị chặn, thì $\varphi_n - \varphi \uparrow f - \varphi$ hầu khắp nơi, và các tích phân $\int \varphi_n - \int \varphi$ bị chặn.
3. Một điểm $x = (2j + 1)/2^{n+1}$ là một điểm chia của $P_{n+1}$ nhưng không phải của $P_n$. Với giá trị $0$ tại các điểm chia của các phân hoạch, $s_{n+1}(x) = 0$, nhưng $s_n(x)$ là cận dưới đúng của $f$ trên một mảnh, một số dương. Vậy $s_n \le s_{n+1}$ không đúng tại các điểm này.
:::

::: answer chk:leb-next
1. Ta có $x^n \to 0$ với $0 \le x < 1$, tức là hầu khắp nơi, và $|x^n| \le 1$. Hằng số $1$ khả tích, nên @thm:leb-dominated-convergence cho $\int_0^1 x^n \, dx \to 0$.
2. Một hàm $g$ như vậy sẽ thỏa mãn $g \ge f_n$ hầu khắp nơi với mỗi $n$. Với $0 < x < 1$, cho $n$ là số nguyên lớn nhất với $x < \frac1n$. Khi đó $f_n(x) = n \ge \frac1x - 1$. Vậy $g + 1 \ge \frac1x$ hầu khắp nơi, và $g + 1$, do đó cả $g$, không khả tích, theo phần 2 của @exr:leb-improper với $s = 1$.
3. Hàm chỉ tiêu của các số vô tỉ trong $[0, 1]$ bằng $1$ hầu khắp nơi. Vậy $\lambda = \int_0^1 1 = 1$.
:::

## Bài tập

::: solution exr:leb-covers
1. Các khoảng $(-0.001, 0.001)$, $(0.499, 0.501)$ và $(0.999, 1.001)$ có tổng độ dài $0.006$.
2. Liệt kê các số theo $n$ rồi theo $k$, và bỏ qua các số đã liệt kê: $0, 1, \frac12, \frac14, \frac34, \frac18, \frac38, \dots$. Phủ số thứ $j$ bởi một khoảng mở có độ dài $\varepsilon / 2^{j+1}$. Tổng độ dài là $\varepsilon / 2$.
3. Một đa thức khác $0$ có hữu hạn nghiệm. Có đếm được đa thức hệ số nguyên, và một hợp đếm được của các tập hữu hạn là đếm được. Vậy tập các nghiệm đếm được, và nó có độ đo không theo @prop:leb-countable-union.
:::

::: solution exr:leb-oscillations-practice
1. Hàm này nhảy một lượng $1$ tại $1$ và tại $2$. Tại đầu mút $3$, khoảng $J_\delta = (3 - \delta, 3]$ chứa các giá trị $2$ và $3$, nên $\omega_f(3) = 1$. Tại mọi điểm khác, $\omega_f = 0$.
2. Hàm này liên tục tại mỗi $x \ne 0$, và $|f(x)| \le |x|$ cho tính liên tục tại $0$. Vậy $\omega_f = 0$ ở mọi nơi.
3. Gần $x$, các số hữu tỉ cho các giá trị gần $x$ và các số vô tỉ cho giá trị $0$. Vậy $\omega_f(x) = |x|$.
4. Gần $x$, các số hữu tỉ cho các giá trị gần $x$ và các số vô tỉ cho các giá trị gần $1 - x$. Vậy $\omega_f(x) = |2x - 1|$, và $f$ chỉ liên tục tại $\frac12$.
:::

::: solution exr:leb-integrable-or-not
1. Hàm này gián đoạn tại mỗi điểm của $(0, 1]$. Tập này không có độ đo không (@thm:leb-interval-not-null), nên hàm không khả tích.
2. Hàm này bị chặn, và nó liên tục trừ tại $0$ và các điểm $1/(k\pi)$. Tập này đếm được, nên hàm khả tích.
3. Nó khả tích, như trong @chk:leb-criterion.
4. Nó không khả tích, theo @prop:leb-fat-cantor.
5. Mỗi khoảng chứa các số hữu tỉ có mẫu số lớn, nơi $f$ nhỏ, và các số vô tỉ, nơi $f = 1$. Vậy $f$ gián đoạn tại mỗi điểm: tại một điểm vô tỉ, các giá trị gần nó tiến gần tới $0$, và tại một điểm hữu tỉ $p/q$ với $q \ge 2$, các giá trị gần nó có cả $1$. Tại $0$ và $1$ giá trị bằng $1$, và các giá trị gần chúng tiến gần tới $0$. Hàm này không khả tích.
:::

::: solution exr:leb-interval-kinds
1. Cho các khoảng $[c_k, d_k]$ phủ $A$ với tổng độ dài nhỏ hơn $\varepsilon$. Các khoảng mở $(c_k - \varepsilon 2^{-k-1}, d_k + \varepsilon 2^{-k-1})$ phủ $A$, với tổng độ dài nhỏ hơn $2 \varepsilon$.
2. Cùng cách mở rộng đó dùng được cho $[c_k, d_k)$.
3. Một khoảng mở $(c, d)$ là hợp của các khoảng nhị phân đóng $[k 2^{-n}, (k + 1) 2^{-n}]$ nằm trong nó và không nằm trong một khoảng như vậy lớn hơn. Các khoảng này có phần trong rời nhau và tổng độ dài $d - c$. Phần trong của chúng phủ $(c, d)$ trừ các đầu mút của các khoảng nhị phân, vốn nằm trong bao đóng. Làm như vậy với mỗi khoảng của một phủ của $A$ có tổng độ dài nhỏ hơn $\varepsilon$.
:::

::: solution exr:leb-digit-seven
1. Với mỗi cách chọn $n$ chữ số $d_1, \dots, d_n$ khác $7$, lấy khoảng các số có khai triển bắt đầu bằng $0.d_1 \dots d_n$. Đó là $[0.d_1 \dots d_n, 0.d_1 \dots d_n + 10^{-n}]$. Có $9^n$ cách chọn như vậy, và chúng phủ $A$.
2. Tổng độ dài là $(9/10)^n$, tiến tới $0$. Theo @exr:leb-interval-kinds, được phép dùng các khoảng đóng.
3. Cho ứng mỗi dãy chữ số $0$ và $2$ với số có các chữ số thập phân này. Hai dãy khác nhau cho hai số khác nhau, vì một khai triển không có chữ số $9$ là duy nhất. Các dãy gồm $0$ và $2$ tạo thành một tập không đếm được, theo lập luận đường chéo, nên $A$ không đếm được.
:::

::: solution exr:leb-monotone-jumps
1. Cho $x_1 < \dots < x_m$ là các điểm mà $f$ nhảy một lượng ít nhất $\frac1n$. Các bước nhảy $f(x_j^+) - f(x_j^-)$ cộng lại nhiều nhất là $f(b) - f(a)$, nên $m / n \le f(b) - f(a)$. Tại một điểm gián đoạn của một hàm tăng, $f(x^-) < f(x^+)$ (@prop:cont-monotone-one-sided). Vậy các điểm gián đoạn tạo thành một hợp đếm được của các tập hữu hạn. Chúng đếm được, và @thm:leb-criterion cho thấy $f$ khả tích.
2. Mỗi số hạng $2^{-k} \mathbf 1_{[r_k, 1]}$ là hàm tăng, nên $f$ tăng. Với $y < r_k$ ta có $f(r_k) - f(y) \ge 2^{-k}$, nên $f$ không liên tục bên trái tại $r_k$. Nó khả tích vì nó đơn điệu, và các điểm gián đoạn của nó đếm được.
:::

::: solution exr:leb-ae-examples
1. Đúng. Tập mà $f \ne h$ nằm trong hợp của tập mà $f \ne g$ và tập mà $g \ne h$.
2. Đúng. Nếu $f(x) \ne g(x)$, thì $f_n(x) \ne g_n(x)$ với một $n$ nào đó. Vậy tập mà $f \ne g$ nằm trong một hợp đếm được của các tập có độ đo không.
3. Đúng. Tập mà $f \ne 0$ là mở trong $[0, 1]$. Nếu nó khác rỗng, nó chứa một khoảng có độ dài dương, vốn không có độ đo không.
4. Sai. Hàm $f = \mathbf 1_{\{1\}}$ tăng và bằng $0$ hầu khắp nơi, nhưng $f(1) = 1$.
5. Đúng. Hàm $g \circ f$ liên tục tại mỗi điểm mà $f$ liên tục.
:::

::: solution exr:leb-compute
1. Chương trình cho $\beta_n(0.1) = 0.048$, $0.0048$ và $0.00048$. Một ô là xấu khi nó chứa một phân số $p/q$ với $q \le 10$. Với $n = 10^k$ và $k \ge 3$, không ô nào chứa hai phân số như vậy. Các đầu mút $0$ và $1$ mỗi điểm nằm trong một ô. $15$ phân số trong $(0, 1)$ với $q \in \{2, 4, 5, 8, 10\}$ là đầu mút của hai ô. $16$ phân số còn lại mỗi phân số nằm bên trong một ô. Điều này cho $2 + 30 + 16 = 48$ ô xấu.
2. Các độ dài xấu cho ở dưới.

| $n$ | $16$ | $64$ | $256$ | $1024$ | $4096$ | $16384$ | $65536$ |
|---|---|---|---|---|---|---|---|
| $\beta_n(\frac12)$ | $0.875$ | $0.71875$ | $0.61719$ | $0.56055$ | $0.53076$ | $0.51550$ | $0.50778$ |

Chúng khớp chính xác với $\beta_n(\frac12) = \frac12 + 2/\sqrt n - 2/n$.

3. Các ước lượng là $0.11$, $0.034$, $0.0108$ và $0.00346$ với $n = 10^2, \dots, 10^5$, và $\sqrt n \, \beta_n(0.5)$ bằng $1.10$, $1.08$, $1.08$ và $1.09$. Một ô $[x, x + h]$ với $x > 0$ có dao độ lớn khi $1/x$ thay đổi khoảng $1$ trở lên trên nó, tức là khi $h / x^2$ ít nhất vào khoảng $1$. Vậy các ô xấu nằm trong $[0, c\sqrt h]$ với một hằng số $c$, và $\beta_n$ có bậc $1/\sqrt n$. Ước lượng là giá trị lớn nhất trừ giá trị nhỏ nhất của một số giá trị của $f$ trên ô, nên nó nhiều nhất bằng dao độ. Với $n = 10^5$ giá trị chính xác là $0.00354$.
:::

::: solution exr:leb-lean
Tập các số hữu tỉ là ảnh của một ánh xạ từ một kiểu đếm được, nên nó đếm được. Với các số vô tỉ, bỏ đi một tập có độ đo không không làm thay đổi độ đo.

```lean
import Mathlib

open Set MeasureTheory

theorem rationals_null : volume (range ((↑) : ℚ → ℝ)) = 0 :=
  (countable_range _).measure_zero volume

theorem irrationals_unit :
    volume (Icc (0 : ℝ) 1 \ range ((↑) : ℚ → ℝ)) = 1 := by
  rw [measure_sdiff_null rationals_null, Real.volume_Icc]
  simp
```
:::

::: solution exr:leb-bad-length
1. Trên một ô $J$, cận dưới đúng của $T$ bằng $0$ và cận trên đúng bằng $1/q$ với $q$ là mẫu số nhỏ nhất của một phân số trong $J$. Vậy $J$ xấu đúng khi nó chứa một phân số với $1/q \ge \varepsilon$. Mỗi phân số như vậy nằm trong nhiều nhất hai ô, nên có nhiều nhất $2 N(\varepsilon)$ ô xấu, mỗi ô có độ dài $1/n$.
2. Một ô gặp $S$ thì không nằm trong $S$, nên dao độ của $\mathbf 1_S$ trên nó bằng $1 \ge \varepsilon$. Các ô xấu phủ $S$. Mở rộng chúng một chút thành các khoảng mở, với tổng độ dài thêm $\eta$. Cùng với các khoảng bị bỏ đi, chúng phủ $[0, 1]$, nên $\beta_n + \eta + \frac12 \ge 1$ theo @thm:leb-interval-not-null. Cho $\eta \to 0$.
3. Cho $c_1, \dots, c_m$ là các điểm gián đoạn, cho $|f| \le B$ và cho $\eta > 0$. Cho $G$ là hợp của các khoảng $(c_j - \eta, c_j + \eta)$, và đặt $K = [a, b] \setminus G$. Với mỗi $x \in K$ có một $\delta_x$ cho $\operatorname{osc}(f, J_{\delta_x}) < \varepsilon$. Cho $\delta$ là một số Lebesgue của phủ này của $K$, như trong chứng minh của @thm:leb-criterion. Với $h < \delta$, một ô xấu gặp $G$, và các ô gặp $G$ có tổng độ dài nhiều nhất là $m (2\eta + 2h)$. Vậy $\limsup \beta_n(\varepsilon) \le 2 m \eta$ với mỗi $\eta$.
:::

::: solution exr:leb-fat-cantor-general
1. Sau $k - 1$ bước, mỗi khoảng có độ dài $L_{k-1} = \big( 1 - \sum_{j < k} 2^{j-1} r_j \big) / 2^{k-1}$. Số này bằng $\big( 1 - c + \sum_{j \ge k} 2^{j-1} r_j \big) / 2^{k-1} > r_k$, nên bước $k$ thực hiện được. Phần còn lại là chứng minh của @prop:leb-fat-cantor, với $L_k \le 2^{-k}$, và với $\frac12$ được thay bởi $c$ và $1 - c$.
2. Hàm chỉ tiêu của hợp $G$ các khoảng bị bỏ đi là một hàm trên có tích phân $c$, như trong @sec:leb-riesz-integral. Vậy $\lambda(S) = \int_0^1 (1 - \mathbf 1_G) = 1 - c$.
3. Cho $F_m$ là tập ứng với $c = 1/m$, và đặt $E = \bigcup_m F_m$. Với mỗi $m$, tập $[0, 1] \setminus E$ nằm trong phần bù của $F_m$, vốn được phủ bởi các khoảng mở bị bỏ đi có tổng độ dài $1/m$. Vậy $[0, 1] \setminus E$ có độ đo không. Mỗi $F_m$ đóng và không có điểm trong, nên $E$ là một hợp đếm được của các tập không đâu trù mật, thuộc phạm trù thứ nhất theo nghĩa của Chương 9.
:::

::: solution exr:leb-composition-fails
1. Hàm $f$ có một điểm gián đoạn, và $T$ khả tích theo @sec:leb-consequences. Vì $T > 0$ đúng trên các số hữu tỉ, $f \circ T$ bằng $1$ trên các số hữu tỉ và bằng $0$ trên các số vô tỉ. Đây là hàm Dirichlet, vốn không khả tích.
2. Khoảng cách tới một tập là $1$-Lipschitz, nên $g$ liên tục. Vì $S$ đóng, $g(x) = 0$ đúng khi $x \in S$. Vậy $f \circ g = \mathbf 1_G = 1 - \mathbf 1_S$, hàm này không khả tích theo @chk:leb-consequences.
:::

::: solution exr:leb-zero-integral
1. Cho $f$ liên tục tại $x$ với $f(x) > 0$. Khi đó $f > f(x)/2$ trên một khoảng $J \subseteq [a, b]$ có độ dài $\ell > 0$. Vì $f \ge 0$, tích phân ít nhất bằng $\ell f(x)/2 > 0$. Vậy $f(x) = 0$ tại mỗi điểm liên tục, và các điểm này tạo thành phần bù của một tập có độ đo không theo @thm:leb-criterion.
2. Áp dụng phần 1 cho $|f - g|$, vốn khả tích. Chiều ngược lại là @prop:leb-ae-zero-integral.
3. Hàm này là một hàm trên với $\varphi_n = 0$, và tích phân của nó bằng $0$. Lấy $u = f$ và $v = 0$.
:::

::: solution exr:leb-upper-not-symmetric
1. Cho $\varphi = c_i$ trên mảnh mở $(x_{i-1}, x_i)$. Mảnh này không nằm trong $S$, nên nó gặp tập mở $G$ theo một khoảng mở có độ dài dương. Khoảng này không có độ đo không, nên nó chứa một điểm mà $\varphi \le -\mathbf 1_G = -1$. Vậy $c_i \le -1$.
2. Giả sử $\varphi_n \uparrow -\mathbf 1_G$ hầu khắp nơi. Một dãy tăng nằm dưới giới hạn của nó, nên $\varphi_n \le -\mathbf 1_G$ hầu khắp nơi. Theo phần 1, $\varphi_n \le -1$ trừ trên một tập đếm được $Q$. Khi đó giới hạn nhiều nhất bằng $-1$ ngoài $Q$ và ngoài một tập có độ đo không. Nhưng $-\mathbf 1_G = 0$ trên $S$, và $S$ không có độ đo không, nên dãy không hội tụ tới $-\mathbf 1_G$ trên một tập không có độ đo không.
3. Không. Nếu $\varphi_n \uparrow \mathbf 1_S$, thì $\varphi_n - 1 \uparrow -\mathbf 1_G$, trái với phần 2.
:::

::: solution exr:leb-improper
1. Dùng các hàm bậc thang $s_n$ của @ex:leb-unbounded với $k^{-s}$ thay cho $k^{-1/2}$. Với $N = 2^n$, việc so sánh với $\int t^{-s} \, dt$ cho
$$ \frac{(N + 1)^{1 - s} - 1}{(1 - s) N^{1 - s}} \le \int_0^1 s_n = N^{s - 1} \sum_{k=1}^{N} k^{-s} \le \frac{1}{1 - s} , $$
và vế trái tiến tới $1/(1 - s)$.
2. Hàm $\min(f, N)$ bị chặn và liên tục trừ tại $0$, nên nó khả tích Riemann. Tích phân của nó bằng $1 + \ln N$ với $s = 1$, và bằng $N^{1 - 1/s} + (N^{1 - 1/s} - 1)/(s - 1)$ với $s > 1$. Cả hai đều tiến tới $\infty$. Nếu $f$ khả tích Lebesgue, thì $\int_0^1 f \ge \int_0^1 \min(f, N)$ với mọi $N$, điều này không thể xảy ra.
3. Cho $\delta_n \to 0$. Hàm $f_n = f \mathbf 1_{[\delta_n, 1]}$ bị chặn, vì $f$ liên tục trên $[\delta_n, 1]$, và nó có nhiều nhất một điểm gián đoạn. Vậy nó khả tích Riemann, với tích phân $\int_{\delta_n}^1 f$. Hơn nữa $f_n \to f$ trên $(0, 1]$ và $|f_n| \le |f|$. Theo @thm:leb-dominated-convergence, $\int_{\delta_n}^1 f \to \int_0^1 f$.
:::

::: solution exr:leb-volterra
1. Với $x > 0$, $h'(x) = 2x \sin(1/x) - \cos(1/x)$, nên $|h'(x)| \le 2x + 1 \le 3$ trên $(0, 1]$. Tại $0$, $h(x)/x = x \sin(1/x) \to 0$, nên $h'(0) = 0$. Tại các điểm $1/(k\pi)$, giá trị của $h'$ bằng $\mp 1$, nên dao độ tại $0$ bằng $2$.
2. Hàm $h'$ đổi dấu trên mỗi khoảng $[1/((k+1)\pi), 1/(k\pi)]$, nên nó có các không điểm trong $(0, \ell/2]$. Cận trên đúng $c$ của chúng là số dương, và theo tính liên tục nó là một không điểm. Tại $\alpha + c$, đạo hàm trái là $h'(c) = 0$, bằng đạo hàm phải của phần hằng, và tại $\beta - c$ cũng vậy. Tại $\alpha$ và $\beta$, các đạo hàm một phía bằng $h'(0) = 0$. Chặn của $\psi'$ đến từ phần 1. Vì $|h(t)| \le t^2$, chặn của $\psi$ đúng trên hai phần ngoài, và trên phần giữa $|h(c)| \le c^2 \le \min(x - \alpha, \beta - x)^2$.
3. Cho $x \in S$ và $y \in [0, 1]$. Nếu $y \in S$, thì $V(y) = 0$. Nếu $y$ nằm trong một khoảng bị bỏ đi $(\alpha, \beta)$, thì $x$ không nằm trong đó, nên $|y - x| \ge \min(y - \alpha, \beta - y)$, và phần 2 cho $|V(y)| \le |y - x|^2$. Vậy $|V(y) - V(x)| / |y - x| \le |y - x| \to 0$. Bên trong các khoảng bị bỏ đi, $V$ khả vi theo phần 2.
4. Cho $\alpha$ là đầu mút trái của một khoảng bị bỏ đi. Khi đó $V'(\alpha) = 0$, và $V'(x) = h'(x - \alpha)$ với $x$ hơi lệch về bên phải $\alpha$, nhận các giá trị gần $1$ và gần $-1$. Vậy $\omega_{V'}(\alpha) \ge 2$, và các đầu mút phải cũng vậy. Mỗi khoảng quanh một điểm của $S$ gặp $G$, nên nó chứa một đầu mút của một khoảng bị bỏ đi. Vậy các đầu mút trù mật trong $S$, và tập đóng $D_2$ của $V'$ chứa $S$ (@prop:leb-oscillation-closed). Đạo hàm bị chặn bởi $3$, và tập các điểm gián đoạn của nó chứa $S$, vốn không có độ đo không. Theo @thm:leb-criterion, $V'$ không khả tích Riemann.
:::

::: solution exr:leb-l1-complete
1. Với mỗi $k$ có $N_k$ với $d_1(f_m, f_l) < 2^{-k}$ khi $m, l \ge N_k$. Lấy $n_k = \max(N_1, \dots, N_k) + k$.
2. Các $g_m$ tăng và khả tích Lebesgue, và $\int g_m \le \int |f_{n_1}| + \sum_k 2^{-k} \le \int |f_{n_1}| + 1$. Vậy @thm:leb-monotone-convergence áp dụng được.
3. Tại nơi $g(x)$ hữu hạn, chuỗi $f_{n_1}(x) + \sum_k \big( f_{n_{k+1}}(x) - f_{n_k}(x) \big)$ hội tụ tuyệt đối. Các tổng riêng của nó là các $f_{n_m}(x)$, nên chúng hội tụ tới một giới hạn $f(x)$, và $|f_{n_m}(x)| \le g_m(x) \le g(x)$. Đặt $f = 0$ trên tập có độ đo không mà $g = \infty$. Khi đó $|f| \le g$, @thm:leb-dominated-convergence cho thấy $f$ khả tích, và chặn $|f_{n_k} - f| \le 2g$ cùng với $|f_{n_k} - f| \to 0$ hầu khắp nơi cho $d_1(f_{n_k}, f) \to 0$.
4. Cho $\varepsilon > 0$. Với $n$ và $k$ lớn, $d_1(f_n, f_{n_k}) < \varepsilon$ và $d_1(f_{n_k}, f) < \varepsilon$. Vậy $d_1(f_n, f) < 2 \varepsilon$.
5. Vì $\varphi_n \le u$ hầu khắp nơi, $d_1(\varphi_n, u) = \int (u - \varphi_n) = \int u - \int \varphi_n \to 0$. Khi đó một hàm khả tích Lebesgue $f = u - v$ cách $\varphi - \psi$ không quá $\varepsilon$, với các hàm bậc thang $\varphi$ và $\psi$ cách $u$ và $v$ không quá $\varepsilon/2$.
:::
