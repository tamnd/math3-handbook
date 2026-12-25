---
title: "Mở rộng"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/02-lipf-extension.md
source_hash: "063afc3f"
translator: agent
reviewed_by: ""
---

Bạn chỉ biết một hàm tại một số điểm, và bạn biết một cận cho độ dốc của nó. Giá trị của nó tại các điểm khác có thể là gì? Với các hàm thực có một câu trả lời lớn nhất và một câu trả lời nhỏ nhất, và cả hai đều có công thức.

## Hàm thực

::: theorem thm:lipf-mcshane (Mở rộng hàm Lipschitz thực)
Cho $X$ là một không gian mêtric với khoảng cách $d$, cho $A \subseteq X$ khác rỗng, và cho $f \colon A \to \mathbb{R}$ có hằng số $L \ge 0$. Khi đó
$$ F^+(x) = \inf_{a \in A} \big( f(a) + L \, d(x, a) \big) , \qquad F^-(x) = \sup_{a \in A} \big( f(a) - L \, d(x, a) \big) $$ {#eq:lipf-mcshane}
là các hàm thực trên $X$ có hằng số $L$, và cả hai đều bằng $f$ trên $A$. Mọi hàm $F$ trên $X$ có hằng số $L$ và có $F = f$ trên $A$ đều thỏa mãn $F^- \le F \le F^+$.
:::

::: proof
Cố định $a_0 \in A$. Với $a \in A$ và $x \in X$ ta có $f(a) \ge f(a_0) - L \, d(a, a_0)$ và $d(x, a) \ge d(a, a_0) - d(x, a_0)$. Vậy $f(a) + L \, d(x, a) \ge f(a_0) - L \, d(x, a_0)$. Vế phải không phụ thuộc vào $a$, nên cận dưới đúng $F^+(x)$ là một số thực.

Với mỗi $a$, hàm $x \mapsto f(a) + L \, d(x, a)$ có hằng số $L$, theo bất đẳng thức tam giác. Vậy $F^+(x) \le f(a) + L \, d(x, a) \le f(a) + L \, d(y, a) + L \, d(x, y)$ với mọi $a$. Lấy cận dưới đúng theo $a$ ở vế phải, ta được $F^+(x) \le F^+(y) + L \, d(x, y)$. Điều tương tự đúng khi đổi chỗ $x$ và $y$.

Cho $x \in A$. Cách chọn $a = x$ cho $F^+(x) \le f(x)$, và $f(a) + L \, d(x, a) \ge f(x)$ với mọi $a \in A$ cho bất đẳng thức kia. Nếu $F$ là một mở rộng có hằng số $L$, thì $F(x) \le F(a) + L \, d(x, a) = f(a) + L \, d(x, a)$ với mọi $a$, nên $F \le F^+$.

Các khẳng định về $F^-$ suy ra từ các khẳng định về $F^+$ cho hàm $-f$.
:::

Một mở rộng với cùng hằng số Lipschitz là một **mở rộng McShane** của $f$. Mỗi số $s$ thỏa mãn $F^-(x) \le s \le F^+(x)$ là giá trị tại $x$ của một mở rộng như vậy: hãy áp dụng định lý cho dữ liệu có thêm giá trị $s$ tại $x$.

::: example ex:lipf-three-points (Ba điểm của đường thẳng)
Cho $A = \{0, 1, 3\}$ với các giá trị $0$, $1$, $0$. Các hệ số góc giữa các điểm là $1$, $-\frac12$ và $0$, nên $\operatorname{Lip}(f) = 1$. Với $L = 1$ ta được $F^+(x) = \min \big( |x|, \; 1 + |x - 1|, \; |x - 3| \big)$. Trên $[0, 1]$ hai mở rộng bằng nhau, vì dữ liệu có hệ số góc $1$ ở đó. Trên $[1, 3]$ mở rộng lớn nhất đi tiếp với hệ số góc $1$ cho đến giá trị $\frac32$ tại $x = \frac32$, rồi nó giảm. Mở rộng nhỏ nhất giảm xuống $-\frac12$ tại $x = \frac52$. Tại $x = 2$ mọi số từ $0$ đến $1$ đều có thể xảy ra. @fig:lipf-mcshane cho thấy cả hai.
:::

::: figure fig:lipf-mcshane {fig=n20-lipf-mcshane width=0.8}
Dữ liệu của @ex:lipf-three-points (các chấm), mở rộng lớn nhất $F^+$ (đường trên) và mở rộng nhỏ nhất $F^-$ (đường dưới) với hằng số $1$. Đồ thị của mọi mở rộng có hằng số $1$ nằm trong miền tô bóng.
:::

## Ánh xạ vào một không gian Euclid

Bây giờ cho $f \colon A \to \mathbb{R}^N$. Bạn có thể mở rộng từng tọa độ. Nếu $f$ có hằng số $L$ thì mỗi tọa độ cũng vậy, và ánh xạ mở rộng $F$ thỏa mãn $|F(x) - F(y)| \le \Big( \sum_{i=1}^{N} L^2 d(x, y)^2 \Big)^{1/2} = \sqrt N \, L \, d(x, y)$. Hằng số đã lớn hơn, và đây là lỗi của phương pháp, không phải của ước lượng.

::: example ex:lipf-coordinates (Các tọa độ làm mất một nhân tử)
Cho $A = \{0, e_1, e_2\} \subset \mathbb{R}^2$ với các vectơ đơn vị $e_1$ và $e_2$, và đặt $f(a) = a$. Các tọa độ $f_1$ và $f_2$ có hằng số $1$. Các mở rộng lớn nhất của chúng là
$$ F_1^+(x) = \min \big( |x|, \, 1 + |x - e_1|, \, |x - e_2| \big) , \qquad F_2^+(x) = \min \big( |x|, \, |x - e_1|, \, 1 + |x - e_2| \big) . $$
Với $|x| \le \frac12$ ta có $|x - e_i| \ge \frac12 \ge |x|$, nên cả hai đều bằng $|x|$. Ở đó ánh xạ $(F_1^+, F_2^+)$ đưa $x$ đến $(|x|, |x|)$, và hằng số của nó là $\sqrt2$. Ánh xạ đồng nhất của mặt phẳng là một mở rộng có hằng số $1$.
:::

Để không làm tăng hằng số, ta phải chọn các tọa độ cùng một lúc. Với một điểm mới $x$, ta tìm $y \in \mathbb{R}^N$ thỏa mãn $|y - f(a)| \le L|x - a|$ với mọi $a \in A$, tức một điểm chung của các hình cầu đóng. Các hình cầu quanh các điểm $a$ với chính các bán kính đó, sai khác nhân tử $L$, có điểm chung $x$.

::: lemma lem:lipf-balls (Các hình cầu xích lại gần nhau)
Cho $x_i \in \mathbb{R}^n$, $y_i \in \mathbb{R}^N$ và $r_i \ge 0$ với các chỉ số $i$ thuộc một tập khác rỗng $I$, hữu hạn hoặc vô hạn. Giả sử
$$ |y_i - y_j| \le |x_i - x_j| \qquad \text{với mọi } i, j \in I . $$ {#eq:lipf-balls}
Nếu các hình cầu đóng $\overline{B}(x_i, r_i)$ có một điểm chung, thì các hình cầu đóng $\overline{B}(y_i, r_i)$ có một điểm chung.
:::

::: proof
*Khi $I$ hữu hạn.* Tịnh tiến các điểm $x_i$ sao cho $0$ là một điểm chung của các hình cầu thứ nhất. Khi đó $|x_i| \le r_i$ với mọi $i$.

Nếu $x_i = 0$ với một $i$ nào đó, hãy lấy $y = y_i$. Khi đó $|y - y_j| \le |x_i - x_j| = |x_j| \le r_j$ với mọi $j$.

Nếu mọi $x_i \ne 0$, hãy xét hàm
$$ M(y) = \max_{i \in I} \frac{|y - y_i|}{|x_i|} , \qquad y \in \mathbb{R}^N . $$ {#eq:lipf-ball-function}
Nó liên tục và tiến tới vô cực khi $|y| \to \infty$, nên nó có một giá trị nhỏ nhất $\lambda$. Tịnh tiến các điểm $y_i$ sao cho giá trị nhỏ nhất đạt được tại $y = 0$. Ta chứng minh $\lambda \le 1$. Khi đó $|0 - y_i| \le \lambda |x_i| \le r_i$ với mọi $i$, và $0$ là một điểm chung của các hình cầu thứ hai.

Cho $J$ là tập các chỉ số có $|y_i| = \lambda |x_i|$. Bao lồi $H$ của các điểm $y_i$, $i \in J$, chứa $0$. Để thấy điều này, giả sử ngược lại, và cho $v$ là điểm của tập lồi compact $H$ gần $0$ nhất. Khi đó $\langle v, y_i \rangle \ge |v|^2 > 0$ với $i \in J$. Với $t > 0$ nhỏ, ta có $|tv - y_i|^2 = |y_i|^2 - 2t \langle v, y_i \rangle + t^2 |v|^2 < |y_i|^2$ với $i \in J$. Với các chỉ số khác, $|tv - y_i| < \lambda |x_i|$ vẫn đúng. Vậy $M(tv) < \lambda$, điều này không thể xảy ra.

Do đó $0 = \sum_{i \in J} t_i y_i$ với $t_i \ge 0$ và $\sum_{i \in J} t_i = 1$. Với $i, j \in J$, giả thiết cho
$$ 2 \langle y_i, y_j \rangle = |y_i|^2 + |y_j|^2 - |y_i - y_j|^2 \ge \lambda^2 |x_i|^2 + \lambda^2 |x_j|^2 - |x_i - x_j|^2 = (\lambda^2 - 1) \big( |x_i|^2 + |x_j|^2 \big) + 2 \langle x_i, x_j \rangle . $$
Nhân với $t_i t_j$ rồi cộng theo $i, j \in J$, ta được
$$ 0 = 2 \Big| \sum_{i \in J} t_i y_i \Big|^2 \ge 2 (\lambda^2 - 1) \sum_{i \in J} t_i |x_i|^2 + 2 \Big| \sum_{i \in J} t_i x_i \Big|^2 \ge 2 (\lambda^2 - 1) \sum_{i \in J} t_i |x_i|^2 . $$ {#eq:lipf-balls-sum}
Tổng cuối dương, nên $\lambda^2 \le 1$.

*Khi $I$ vô hạn.* Các hình cầu $\overline{B}(y_i, r_i)$ compact, và theo phần thứ nhất, cứ hữu hạn hình cầu trong số đó thì có một điểm chung. Vậy tất cả chúng có một điểm chung.
:::

Chứng minh dùng tích trong để đổi các khoảng cách thành các số $\langle y_i, y_j \rangle$. Với các chuẩn khác, bổ đề có thể sai. @exr:lipf-maxnorm có một phản ví dụ với chuẩn cực đại trên mặt phẳng của các điểm $x_i$.

::: theorem thm:lipf-kirszbraun (Mở rộng với cùng hằng số Lipschitz)
Cho $A \subseteq \mathbb{R}^n$ là một tập bất kỳ, và cho $f \colon A \to \mathbb{R}^N$ có hằng số $L \ge 0$ đối với các chuẩn Euclid của $\mathbb{R}^n$ và $\mathbb{R}^N$. Khi đó có một ánh xạ $F \colon \mathbb{R}^n \to \mathbb{R}^N$ có hằng số $L$ và có $F = f$ trên $A$.
:::

::: proof
Nếu $A$ rỗng, hãy lấy $F = 0$. Nếu $L = 0$ thì $f$ là hằng, và $F$ cũng vậy. Trong trường hợp còn lại, ta thay $f$ bằng $\frac1L f$ và giả sử $L = 1$.

*Một điểm.* Cho $x \notin A$. Các hình cầu $\overline{B}(a, |x - a|)$, $a \in A$, có điểm chung $x$. Theo @lem:lipf-balls có một điểm $y$ thỏa mãn $|y - f(a)| \le |x - a|$ với mọi $a \in A$. Với giá trị $y$ tại $x$, ánh xạ $f$ có hằng số $1$ trên $A \cup \{x\}$.

*Một tập trù mật.* Cho $x_1, x_2, \dots$ là các điểm của $\mathbb{R}^n$ có tọa độ hữu tỉ. Ta thêm chúng lần lượt từng điểm một, và bỏ qua những điểm nằm trong $A$. Điều này cho một ánh xạ có hằng số $1$ trên $A' = A \cup \{x_1, x_2, \dots\}$, vì mỗi cặp điểm nằm trong tập xác định sau hữu hạn bước.

*Mọi điểm.* Cho $x \in \mathbb{R}^n$, và cho $z_k \in A'$ tiến tới $x$. Khi đó $|F(z_k) - F(z_l)| \le |z_k - z_l|$, nên $F(z_k)$ có một giới hạn. Giới hạn này là như nhau đối với mọi dãy như vậy, vì có thể trộn hai dãy vào nhau. Ta gọi nó là $F(x)$. Với $x \in A'$ nó là giá trị cũ. Bất đẳng thức $|F(x) - F(y)| \le |x - y|$ đúng, vì nó là giới hạn của chính bất đẳng thức đó trên $A'$.
:::

Đây là **định lý Kirszbraun**.

::: example ex:lipf-triangle (Ảnh của tâm)
Cho $x_1, x_2, x_3$ là các đỉnh của một tam giác đều có tâm $0$ cách mỗi đỉnh một khoảng $1$. Các cạnh của nó dài $\sqrt3 = 1.732\ldots$. Cho $y_1 = (0, 0)$, $y_2 = (1.5, \, 0)$ và $y_3 = (0, \, 0.8)$, với các khoảng cách $1.5$, $0.8$ và $1.7$. Ánh xạ $x_i \mapsto y_i$ có một hằng số nhỏ hơn $1$, nên nó mở rộng được với hằng số $1$.

Điểm $0$ có thể đi đến đâu? Mọi điểm chung của các hình tròn đơn vị quanh các điểm $y_i$ đều được phép. Chứng minh chọn trung điểm $(0.75, \, 0.4)$ của cạnh dài nhất, điểm này cách cả ba điểm một khoảng $\lambda = 0.85$. @fig:lipf-balls cho thấy các hình tròn.
:::

::: figure fig:lipf-balls {fig=n20-lipf-balls width=0.95}
(a) Ba hình tròn đơn vị quanh các đỉnh của một tam giác đều có một điểm chung, là tâm của tam giác. (b) Các tâm đã xích lại gần nhau hơn. Các hình tròn vẫn có một điểm chung: miền tô bóng, với điểm $(0.75, \, 0.4)$ của chứng minh.
:::

::: check chk:lipf-extension
1. Chứng minh của @thm:lipf-mcshane dùng giả thiết $A$ khác rỗng ở đâu?
2. Cho $f$ là thu hẹp trên $A = \{0, 1\}$ của một hàm có hằng số $1$ trên $\mathbb{R}$, và cho $f(0) = 0$, $f(1) = 1$. Với những $x$ nào thì mở rộng có hằng số $1$ là duy nhất?
3. Trong @lem:lipf-balls, cho $y_i = y_j$ với mọi $i$ và $j$. Bạn thấy ngay điểm chung nào?
:::
