---
title: "Đường kính và bề rộng trung bình"
source: content/G26-convex-geometry/08-isoperimetric/05-isym-width.md
source_hash: "2dda8fc4"
translator: agent
reviewed_by: ""
---

Bất đẳng thức đẳng chu chặn thể tích bởi diện tích mặt. Hai kích thước khác của một vật thể cũng chặn thể tích của nó: đường kính và bề rộng trung bình $w(K)$ của @def:cbod-width. Trong cả hai trường hợp, hình cầu là vật thể tốt nhất.

## Bất đẳng thức đẳng kính

::: theorem thm:isym-isodiametric (Bất đẳng thức đẳng kính) {lean="none: Mathlib có Metric.diam và EuclideanSpace.volume_ball, và không có bất đẳng thức đẳng kính"}
Cho $A \subseteq \mathbb{R}^n$ là một tập compact khác rỗng với $\operatorname{diam} A \le d$, trong đó $d > 0$. Khi đó
$$ \operatorname{vol}(A) \le \kappa_n \Big( \frac{d}{2} \Big)^n . $$ {#eq:isym-isodiametric}
Dấu bằng xảy ra khi và chỉ khi $A$ là một hình cầu bán kính $\frac{d}{2}$.
:::

::: proof
Trước hết cho $A = K$ là một vật thể lồi, và đặt $M = \frac12 K + \frac12 (-K)$. Với $x, y \in K$ ta có $|\frac12 (x - y)| \le \frac{d}{2}$, nên $M \subseteq \frac{d}{2} B$. Theo @thm:brmk-compact và $\operatorname{vol}(-K) = \operatorname{vol}(K)$,
$$ \operatorname{vol}(M)^{1/n} \ge \tfrac12 \operatorname{vol}(K)^{1/n} + \tfrac12 \operatorname{vol}(-K)^{1/n} = \operatorname{vol}(K)^{1/n} . $$
Vậy $\operatorname{vol}(K) \le \operatorname{vol}(M) \le \kappa_n (d/2)^n$.

Cho dấu bằng xảy ra. Khi đó $K$ có điểm trong, và $M$ là một vật thể lồi trong $\frac{d}{2} B$ có cùng thể tích. Nếu một điểm $z \in \frac{d}{2} B$ không nằm trong $M$, thì một hình cầu tâm $z$ không cắt $M$ và cắt phần trong của $\frac{d}{2} B$ theo một tập mở, và $M$ có thể tích nhỏ hơn. Vậy $M = \frac{d}{2} B$. Ngoài ra dấu bằng xảy ra trong bất đẳng thức Brunn-Minkowski cho $K$ và $-K$ với $t = \frac12$. Theo @thm:brmk-equality, $-K = \lambda K + x$, và $\lambda = 1$ vì các thể tích bằng nhau. Vậy $M = \frac12 K + \frac12 (K + x) = K + \frac12 x$, vì $\frac12 K + \frac12 K = K$ với một tập lồi. Do đó $K = \frac{d}{2} B - \frac12 x$ là một hình cầu.

Bây giờ cho $A$ là tập compact. Bao lồi $K$ của nó là tập compact theo @cor:cvxh-hull-compact, và $\operatorname{diam} K = \operatorname{diam} A$. Thật vậy, một tổ hợp lồi $x = \sum_i \lambda_i a_i$ của các điểm của $A$ thỏa mãn $|x - y| \le \sum_i \lambda_i |a_i - y| \le d$ với mỗi $y \in A$, và khi đó cùng bước này với $x$ thay cho $y$ cho khẳng định với hai điểm của $K$. Vậy $\operatorname{vol}(A) \le \operatorname{vol}(K) \le \kappa_n (d/2)^n$. Nếu dấu bằng xảy ra, $K$ là một hình cầu bán kính $\frac{d}{2}$ với $\operatorname{vol}(K \setminus A) = 0$. Một điểm của $K$ không nằm trong tập đóng $A$ sẽ có một hình cầu tâm tại nó nằm trong $K \setminus A$, có thể tích dương trong $K$. Vậy $A = K$.
:::

Tập sách N20 chứng minh @thm:hcov-isodiametric cho mọi tập, với phép đối xứng hóa Steiner thay cho bất đẳng thức Brunn-Minkowski. Tập sách đó xét trường hợp dấu bằng xảy ra cho các tập lồi compact trong một bài tập. Chứng minh ở trên cần các tập compact, và nó cho trường hợp dấu bằng xảy ra với mọi tập compact.

Một tập có đường kính $d$ không nhất thiết nằm trong một hình cầu có đường kính $d$ (@pit:hcov-ball). Tập $M$ của chứng minh là cách vượt qua khó khăn này. Cho $T$ là tam giác đều cạnh $1$. Diện tích của nó là $\frac{\sqrt3}{4} = 0.4330$, và bán kính ngoại tiếp của nó là $\frac{1}{\sqrt3} = 0.5774$. Tập $\frac12 (T - T)$ là lục giác đều cạnh $\frac12$. Nó có diện tích $\frac{3\sqrt3}{8} = 0.6495$ và bán kính ngoại tiếp $\frac12$, và nó nằm trong hình tròn có diện tích $\frac{\pi}{4} = 0.7854$ (@fig:isym-diameter).

::: figure fig:isym-diameter {fig=g26-isym-diameter width=0.8}
Tam giác $T$ cạnh $1$, ảnh đối xứng $-T$ của nó, và lục giác $\frac12 (T - T)$ trong hình tròn bán kính $\frac12$. Tam giác không nằm gọn trong hình tròn này, nhưng lục giác thì có, và diện tích của lục giác ít nhất bằng diện tích của $T$.
:::

## Bất đẳng thức Urysohn

::: theorem thm:isym-urysohn (Bất đẳng thức Urysohn) {lean="none: Mathlib không có thể tích hỗn hợp và không có bề rộng trung bình"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$. Khi đó
$$ \operatorname{vol}(K) \le \kappa_n \Big( \frac{w(K)}{2} \Big)^n . $$ {#eq:isym-urysohn}
Nếu $K$ có điểm trong, dấu bằng xảy ra khi và chỉ khi $K$ là một hình cầu.
:::

Đây là **bất đẳng thức Urysohn**. Trong các vật thể lồi có thể tích cho trước, các hình cầu có bề rộng trung bình nhỏ nhất.

::: proof
Dùng @thm:mixv-first với $B$ ở vị trí thứ nhất và $K$ ở vị trí thứ hai: $V(B[n-1], K)^n \ge \kappa_n^{n-1} \operatorname{vol}(K)$. Theo @eq:mixv-ball-measure, $V(B[n-1], K) = \frac{\kappa_n}{2} w(K)$. Vậy $\kappa_n^n (w(K)/2)^n \ge \kappa_n^{n-1} \operatorname{vol}(K)$. Chia cho $\kappa_n^{n-1}$. Nếu $K$ có điểm trong, @thm:mixv-first cho dấu bằng khi và chỉ khi $K = \lambda B + x$ với $\lambda > 0$.
:::

Bề rộng $w_K(u) = h_K(u) + h_K(-u)$ là khoảng cách giữa hai siêu phẳng tựa song song, nên $w_K(u) \le \operatorname{diam} K$, và giá trị trung bình của nó thỏa mãn $w(K) \le \operatorname{diam} K$. Vậy @eq:isym-urysohn kéo theo @eq:isym-isodiametric cho các vật thể lồi. Nếu $K$ là một vật thể lồi cho dấu bằng trong @eq:isym-isodiametric, thì $\kappa_n (w/2)^n \ge \operatorname{vol}(K) = \kappa_n (d/2)^n$ với $w \le d$. Vậy dấu bằng xảy ra trong @eq:isym-urysohn, và $K$ là một hình cầu. Đây là một chứng minh thứ hai của trường hợp dấu bằng xảy ra cho các vật thể lồi.

Trong mặt phẳng, $w(K) = \operatorname{per}(K)/\pi$ theo @eq:cbod-perimeter, và @eq:isym-urysohn trở thành $A \le L^2/(4\pi)$. Vậy trong mặt phẳng, bất đẳng thức Urysohn lại là bất đẳng thức đẳng chu. Với tam giác $T$ ở trên, $L = 3$ cho cận $\frac{9}{4\pi} = 0.7162$, tốt hơn cận $0.7854$ từ đường kính. Trong không gian, phép tính của @ex:mixv-tetrahedron cho bề rộng trung bình $w = 3(\pi - \theta)/(2\pi) = 0.9123$, $\theta = \arccos \frac13$, của tứ diện đều có cạnh $1$. Thể tích của nó là $\frac{\sqrt2}{12} = 0.1179$. Bất đẳng thức Urysohn cho cận $0.3975$, và bất đẳng thức đẳng kính cho $\frac{\pi}{6} = 0.5236$.

::: check chk:isym-width

1. Chứng tỏ rằng lục giác $\frac12 (T - T)$ có diện tích $\frac{3\sqrt3}{8}$.
2. Tam giác Reuleaux có bề rộng $1$ có diện tích $\frac12 (\pi - \sqrt3) = 0.7048$. Vì sao @eq:isym-isodiametric và @eq:isym-urysohn cho cùng một cận đối với nó?
3. Chứng minh của @thm:isym-isodiametric cho một vật thể lồi dùng tính lồi của $K$ ở đâu?
:::
