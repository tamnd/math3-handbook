---
title: "Định lý Rademacher"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/03-lipf-rademacher.md
source_hash: "60b485a7"
translator: agent
reviewed_by: ""
---

Một hàm Lipschitz trên đường thẳng liên tục tuyệt đối, nên nó có đạo hàm hầu khắp nơi. Với nhiều biến, điều này cho các đạo hàm riêng. Theo @ex:lipf-slopes, chúng không đủ tại một điểm. Ta sẽ chứng minh rằng chúng đủ tại hầu hết mọi điểm.

Cho $U \subseteq \mathbb{R}^n$ là một tập mở. Một ánh xạ $f \colon U \to \mathbb{R}^N$ khả vi tại $x \in U$ với đạo hàm $M$, một ma trận có $N$ hàng và $n$ cột, nếu
$$ \lim_{y \to x} \frac{|f(y) - f(x) - M(y - x)|}{|y - x|} = 0 . $$ {#eq:lipf-differentiable}
Khi đó $M$ là duy nhất, và ta viết $Df(x) = M$.

## Định lý

::: theorem thm:lipf-rademacher (Rademacher)
Cho $U \subseteq \mathbb{R}^n$ là một tập mở, và cho $f \colon U \to \mathbb{R}^N$ Lipschitz trên mỗi tập con compact của $U$. Khi đó $f$ khả vi tại hầu hết mọi điểm của $U$. Nếu $f$ có hằng số $L$ trên một lân cận của $x$ và khả vi tại $x$, thì $|Df(x)| \le L$.
:::

::: proof
Với $U = \mathbb{R}^n$, $N = 1$ và một hàm Lipschitz trên toàn bộ $\mathbb{R}^n$, đây là @prop:phj-rademacher. Một ánh xạ $f = (f_1, \dots, f_N)$ khả vi tại $x$ khi và chỉ khi mọi $f_i$ khả vi tại đó, và hợp của $N$ tập có độ đo không là một tập có độ đo không. Vậy chỉ cần xét một hàm thực trên $U$.

Cho $\overline{B}(a, r) \subset U$. Trên hình cầu compact này $f$ là Lipschitz. Theo @thm:lipf-mcshane có một hàm Lipschitz trên $\mathbb{R}^n$ bằng $f$ trên hình cầu, và hàm đó khả vi hầu khắp nơi. Vậy $f$ khả vi tại hầu hết mọi điểm của $B(a, r)$. Một số đếm được các hình cầu này phủ $U$: hãy lấy $r$ hữu tỉ và các tâm có tọa độ hữu tỉ.

Để có cận, cho $|v| = 1$. Khi đó $|f(x + tv) - f(x)| \le L|t|$ với $t$ nhỏ. Hãy chia cho $|t|$ rồi cho $t \to 0$.
:::

Đây là **định lý Rademacher**. Để lấy tích phân, ta còn cần đạo hàm là một hàm đo được.

::: lemma lem:lipf-borel (Đạo hàm là một hàm Borel)
Cho $f \colon U \to \mathbb{R}^N$ liên tục trên tập mở $U \subseteq \mathbb{R}^n$. Tập $D$ các điểm của $U$ mà tại đó $f$ khả vi là một tập Borel, và $Df$ là một hàm Borel trên $D$.
:::

::: proof
Với một ma trận $M$ có các phần tử hữu tỉ và $j, k \in \mathbb{N}$, cho $A(M, j, k)$ là tập các điểm $x \in U$ thỏa mãn
$$ |f(y) - f(x) - M(y - x)| \le \tfrac1j |y - x| \qquad \text{với mọi } y \in U \text{ có } |y - x| < \tfrac1k . $$
Tập này đóng trong $U$. Thật vậy, cho $x_i \in A(M, j, k)$ tiến tới $x \in U$. Nếu $y \in U$ và $|y - x| < \frac1k$, thì $|y - x_i| < \frac1k$ với $i$ lớn. Bất đẳng thức cho $x_i$ được bảo toàn khi qua giới hạn, vì $f$ liên tục. Ta khẳng định rằng
$$ D = \bigcap_{j} \bigcup_{k} \bigcup_{M} A(M, j, k) . $$ {#eq:lipf-borel}
Nếu $f$ khả vi tại $x$, với mỗi $j$ hãy chọn một ma trận hữu tỉ $M$ có $|M - Df(x)| \le \frac{1}{2j}$. Khi đó $x \in A(M, j, k)$ với $k$ lớn. Ngược lại, cho $x$ thuộc tập ở vế phải, với $M_j$ và $k_j$ cho mỗi $j$. Với $y$ gần $x$ ta được $|(M_i - M_j)(y - x)| \le (\frac1i + \frac1j) |y - x|$, nên $|M_i - M_j| \le \frac1i + \frac1j$. Các ma trận $M_j$ có một giới hạn $M$, và $|M - M_j| \le \frac1j$. Vậy với mỗi $j$, thương trong @eq:lipf-differentiable không quá $\frac2j$ ở gần $x$, và $f$ khả vi tại $x$.

Trên $D$, cột $i$ của $Df$ là giới hạn của $k \big( f(x + \frac1k e_i) - f(x) \big)$ khi $k \to \infty$. Ta đặt số hạng này bằng $0$ nếu $x + \frac1k e_i \notin U$. Khi đó mỗi số hạng là một hàm Borel, và giới hạn cũng vậy.
:::

## Chứng minh thứ hai, từ bất đẳng thức Morrey

Điều kiện Lipschitz cho một cận của độ dốc ở mọi nơi. Một điều kiện yếu hơn cho một cận của độ dốc theo nghĩa trung bình. Với $1 \le p \le \infty$, cho $W_{\mathrm{loc}}^{1,p}(U)$ là tập các hàm thuộc $W^{1,p}(V)$ với mỗi tập mở $V$ có bao đóng là một tập con compact của $U$. Nếu $p > n$, thì theo @thm:esm-morrey một hàm như vậy bằng một hàm liên tục hầu khắp nơi. Để thấy điều này ở gần một điểm, hãy nhân $u$ với một hàm trơn có giá compact trong $U$ và bằng $1$ ở gần điểm đó. Tích thuộc $W^{1,q}(\mathbb{R}^n)$ với $n < q < \infty$, $q \le p$.

::: theorem thm:lipf-sobolev-differentiable (Hàm Sobolev với p > n)
Cho $U \subseteq \mathbb{R}^n$ là một tập mở, cho $n < p \le \infty$, và cho $u \in W_{\mathrm{loc}}^{1,p}(U)$ liên tục. Khi đó $u$ khả vi tại hầu hết mọi điểm của $U$, và đạo hàm của nó là gradient yếu $\nabla u$ hầu khắp nơi.
:::

::: proof
Một hàm trong $W_{\mathrm{loc}}^{1,\infty}(U)$ thuộc $W_{\mathrm{loc}}^{1,p}(U)$ với mỗi $p$ hữu hạn, nên ta xét $p < \infty$. Ta viết $h = \nabla u$ cho một cách chọn của gradient yếu.

*Các điểm tốt.* Tại hầu hết mọi $x \in U$ ta có
$$ \lim_{r \to 0} \frac{1}{|B(x, r)|} \int_{B(x, r)} |h(y) - h(x)|^p \, dy = 0 . $$ {#eq:lipf-good-point}
Với một vectơ $q$ có tọa độ hữu tỉ, hàm $|h - q|^p$ khả tích trên các tập con compact của $U$. Vậy theo @thm:ldiff-lebesgue-differentiation, các trung bình của nó trên $B(x, r)$ tiến tới $|h(x) - q|^p$, ở ngoài một tập có độ đo không $Z_q$. Cho $x$ nằm ngoài hợp của các tập $Z_q$, một họ đếm được. Vì $|h(y) - h(x)|^p \le 2^{p-1} \big( |h(y) - q|^p + |q - h(x)|^p \big)$, giới hạn trên của các trung bình trong @eq:lipf-good-point không quá $2^p |h(x) - q|^p$. Số này nhỏ tùy ý với một $q$ thích hợp.

*Đạo hàm.* Cho $x$ là một điểm tốt. Xét hàm $w(y) = u(y) - u(x) - h(x) \cdot (y - x)$, có $w(x) = 0$ và có gradient yếu $h - h(x)$. Cho $\overline{B}(x, 2\rho) \subset U$, và cho $\zeta$ trơn, có giá compact trong $B(x, 2\rho)$ và có $\zeta = 1$ trên $B(x, \rho)$. Khi đó $\zeta w \in W^{1,p}(\mathbb{R}^n)$. Cho $0 < |y - x| = r \le \frac\rho2$. Hình cầu $B(x, 2r)$ nằm trong $B(x, \rho)$, nơi $\zeta w = w$. Vậy bất đẳng thức Morrey @eq:esm-morrey cho
$$ \begin{aligned} |w(y)| &= |w(y) - w(x)| \le C \, r^{1 - n/p} \Big( \int_{B(x, 2r)} |h - h(x)|^p \, dz \Big)^{1/p} \\ &= C' \, r \Big( \frac{1}{|B(x, 2r)|} \int_{B(x, 2r)} |h - h(x)|^p \, dz \Big)^{1/p} , \end{aligned} $$ {#eq:lipf-morrey-remainder}
vì $|B(x, 2r)|^{1/p}$ là một hằng số nhân với $r^{n/p}$. Theo @eq:lipf-good-point, vế phải là $r$ nhân với một đại lượng tiến tới $0$. Vậy $u$ khả vi tại $x$ với đạo hàm $h(x)$.
:::

Định lý này lại cho định lý Rademacher, và lần này ta không dùng kết quả nào về hàm Lipschitz nhiều biến. Cho $f$ là một hàm thực trên $\mathbb{R}^n$ có hằng số $L$. Trên mỗi đường thẳng song song với một trục, $f$ liên tục tuyệt đối. Vậy đạo hàm riêng $\partial_i f$ tồn tại tại hầu hết mọi điểm của đường thẳng, và giá trị tuyệt đối của nó không quá $L$. Ta cũng có thể lấy tích phân từng phần với một hàm thử (@thm:ldiff-ftc). Tập các điểm mà tại đó $\partial_i f$ tồn tại là một tập Borel, như trong @lem:lipf-borel. Theo định lý Tonelli (@thm:fub-tonelli), phần bù của nó là một tập có độ đo không, và hàm $\partial_i f$ là đạo hàm yếu. Vậy $f \in W_{\mathrm{loc}}^{1,\infty}(\mathbb{R}^n)$, và @thm:lipf-sobolev-differentiable áp dụng được.

## Giới hạn của phương pháp

Với $n \ge 2$ và $p = n$, không nhất thiết có một phiên bản liên tục.

::: example ex:lipf-poles (Số mũ n)
Cho $n \ge 2$, và đặt $\varphi(x) = \log \big( 1 + \log \frac{1}{|x|} \big)$ với $0 < |x| < 1$ và $\varphi(x) = 0$ với $|x| \ge 1$. Hàm này tiến tới vô cực tại $0$. Với $s = 1 + \log \frac1r$ ta có $|\nabla \varphi| = \frac{1}{rs}$ khi $r = |x| < 1$, và
$$ \int_{\mathbb{R}^n} |\nabla \varphi|^n \, dx = n \omega_n \int_0^1 \frac{r^{n-1} \, dr}{r^n s^n} = n \omega_n \int_1^\infty \frac{ds}{s^n} = \frac{n \omega_n}{n - 1} , $$ {#eq:lipf-pole-energy}
trong đó $\omega_n$ là độ đo của hình cầu đơn vị. Với $n = 2$, đây là hàm của @ex:esb-loglog với năng lượng $2\pi$. Vậy $\varphi \in W^{1,n}(\mathbb{R}^n)$.

Cho $q_1, q_2, \dots$ là các điểm của $\mathbb{R}^n$ có tọa độ hữu tỉ. Chuỗi $u(x) = \sum_j 2^{-j} \varphi(x - q_j)$ hội tụ trong $W^{1,n}(\mathbb{R}^n)$, và $u \ge 2^{-j} \varphi(\cdot - q_j)$ hầu khắp nơi với mỗi $j$. Vậy trong mọi hình cầu, $u$ lớn hơn một số bất kỳ cho trước trên một tập có độ đo dương. Không hàm nào bằng $u$ hầu khắp nơi lại liên tục tại một điểm nào. @exr:lipf-dense-poles có các chi tiết cho $n = 2$.
:::

## Hàm khoảng cách

::: example ex:lipf-distance (Khoảng cách đến một tập đóng)
Cho $F \subset \mathbb{R}^n$ là một tập đóng, $\varnothing \ne F \ne \mathbb{R}^n$, và đặt $d(x) = d(x, F)$. Hàm này có hằng số $1$. Nó khả vi ở đâu?

*Các điểm ngoài $F$.* Cho $x \notin F$. *Hàm $d$ khả vi tại $x$ khi và chỉ khi $x$ có đúng một điểm gần nhất trong $F$.*

Giả sử $d$ khả vi tại $x$, và cho $a \in F$ là một điểm gần nhất. Đặt $e = \frac{x - a}{|x - a|}$. Với $t > 0$ nhỏ ta có $d(x - te) = d(x) - t$, vì $a$ cách $x - te$ đúng khoảng cách này và $d$ có hằng số $1$. Vậy $\nabla d(x) \cdot e = 1$, và $|\nabla d(x)| \le 1$. Do đó $\nabla d(x) = e$ và $a = x - d(x) \nabla d(x)$. Chỉ có một điểm như vậy.

Bây giờ cho $a$ là điểm gần nhất duy nhất của $x$, và cho $a_y$ là một điểm gần nhất của $y$. Khi $y \to x$, các điểm $a_y$ bị chặn, và mỗi giới hạn của một dãy con là một điểm gần nhất của $x$. Vậy $a_y \to a$. Vì $d(y) \le |y - a|$ và $d(x) \le |x - a_y|$, ta có
$$ 2 (x - a_y) \cdot (y - x) + |y - x|^2 \le d(y)^2 - d(x)^2 \le 2 (x - a) \cdot (y - x) + |y - x|^2 . $$ {#eq:lipf-distance}
Vậy $d^2$ khả vi tại $x$ với gradient $2(x - a)$. Vì $d(x) > 0$, căn bậc hai $d$ cũng khả vi tại $x$.

*Các điểm của $F$.* Ở đây $d \ge 0$ đạt giá trị nhỏ nhất. Vậy đạo hàm bằng $0$ tại mỗi điểm của $F$ mà ở đó nó tồn tại, tức là tại hầu hết mọi điểm của $F$.

Từ đó suy ra các điểm có hai hay nhiều điểm gần nhất trong $F$ tạo thành một tập có độ đo $0$.
:::

::: check chk:lipf-rademacher
1. Hàm $x \mapsto |x|$ trên $\mathbb{R}^2$ không khả vi ở đâu? Lấy $F = \{0\}$ trong @ex:lipf-distance.
2. Trong chứng minh của @thm:lipf-sobolev-differentiable, bước nào không còn đúng khi $p = n$?
3. Cho $f \colon \mathbb{R}^2 \to \mathbb{R}^2$ có hằng số $1$. Ma trận có các hàng $(1, 1)$ và $(0, 0)$ có thể là $Df(x)$ tại một điểm nào đó không?
:::
