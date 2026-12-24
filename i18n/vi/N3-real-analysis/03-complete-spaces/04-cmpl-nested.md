---
title: Các tập đóng lồng nhau
source: content/N3-real-analysis/03-complete-spaces/04-cmpl-nested.md
source_hash: "d568e59e"
translator: agent
reviewed_by: ""
---

Trong N1, một dãy các khoảng đóng bị chặn, mỗi khoảng nằm trong khoảng trước nó, có một điểm chung (@prop:reals-nested-intervals). Điểm chung được tìm dưới dạng một cận trên đúng, và điều này cần thứ tự của đường thẳng. Trong một không gian mêtric không có thứ tự, nhưng một dãy lồng nhau các tập đóng có đường kính co về $0$ vẫn có một điểm chung khi không gian là đầy đủ.

::: theorem thm:cmpl-cantor-intersection (Định lý giao Cantor)
Cho $X$ là một không gian mêtric đầy đủ, và cho $F_1 \supseteq F_2 \supseteq F_3 \supseteq \cdots$ là các tập đóng khác rỗng của $X$ với $\operatorname{diam} F_n \to 0$. Khi đó giao $\bigcap_{n} F_n$ gồm đúng một điểm.
:::

::: proof
Với mỗi $n$, chọn một điểm $x_n \in F_n$. Với $m \ge n$, cả $x_m$ và $x_n$ đều nằm trong $F_n$, vì $F_m \subseteq F_n$. Vậy $d(x_m, x_n) \le \operatorname{diam} F_n$. Cho $\varepsilon > 0$, chọn $N$ với $\operatorname{diam} F_N < \varepsilon$. Với $m, n \ge N$ ta được $d(x_m, x_n) \le \operatorname{diam} F_{\min(m, n)} \le \operatorname{diam} F_N < \varepsilon$. Vậy $(x_n)$ là một dãy Cauchy, và nó có một giới hạn $x$ vì $X$ đầy đủ.

Cố định $n$. Các số hạng $x_m$ với $m \ge n$ nằm trong $F_n$, và chúng hội tụ về $x$. Vì $F_n$ đóng, $x \in F_n$ theo @thm:mtop-closed-sequential. Điều này đúng với mỗi $n$, nên $x$ nằm trong giao. Nếu $y$ là một điểm thứ hai của giao, thì $d(x, y) \le \operatorname{diam} F_n$ với mỗi $n$, nên $d(x, y) = 0$ và $y = x$.
:::

::: lean thm:cmpl-cantor-intersection
:::

Các hình cầu đóng của @fig:cmpl-nested-balls là một trường hợp điển hình. Mỗi hình cầu nằm trong hình cầu trước nó và có bán kính bằng một nửa, và các tâm tạo thành một dãy Cauchy hội tụ về điểm chung.

::: figure fig:cmpl-nested-balls {fig=n3-cmpl-nested-balls width=0.5}
Các hình cầu đóng $B_1 \supseteq B_2 \supseteq B_3 \supseteq \cdots$ của mặt phẳng, mỗi hình cầu có bán kính bằng một nửa bán kính của hình cầu trước nó. Theo định lý giao Cantor, chúng có đúng một điểm chung $x$.
:::

Với một dãy lồng nhau các khoảng đóng bị chặn $[a_n, b_n]$ có độ dài $b_n - a_n \to 0$, định lý cho trường hợp của @prop:reals-nested-intervals với một điểm chung. Mệnh đề của N1 đúng mà không cần điều kiện về độ dài. Sức mạnh thêm đó đến từ tính compact của các khoảng đóng bị chặn, và Chương 4 chứng minh một phiên bản cho các tập compact trong mỗi không gian mêtric.

## Các điều kiện là cần thiết

Mỗi điều kiện trong ba điều kiện của định lý đều cần thiết: tính đầy đủ, các tập đóng và các đường kính dần tới $0$.

::: example ex:cmpl-nested-empty (Các tập đóng lồng nhau không có điểm chung)
1. Trong $\mathbb{R}$, các tập $F_n = [n, \infty)$ khác rỗng, đóng và lồng nhau. Giao của chúng là rỗng, vì một số thực $x$ không thuộc $F_n$ với mỗi $n > x$ (@fig:cmpl-nested-empty). Ở đây $\operatorname{diam} F_n = \infty$.
2. Trên $\mathbb{N}$ lấy mêtric rời rạc, để không gian là đầy đủ và mỗi tập là đóng. Các tập $F_n = \{ n, n + 1, n + 2, \dots \}$ khác rỗng và lồng nhau với giao rỗng. Mỗi tập có đường kính $1$, nên các đường kính không dần tới $0$.
3. Trong không gian không đầy đủ $\mathbb{Q}$, các tập $F_n = \{ q \in \mathbb{Q} : |q - \sqrt 2| \le \tfrac1n \}$ đóng trong $\mathbb{Q}$, khác rỗng theo tính trù mật của $\mathbb{Q}$, lồng nhau, và có đường kính không quá $\tfrac2n$. Giao của chúng là rỗng, vì ứng viên duy nhất của nó là $\sqrt 2$ không phải là số hữu tỉ.
4. Trong $\mathbb{R}$, các khoảng $(0, \tfrac1n)$ lồng nhau và độ dài của chúng dần tới $0$, nhưng chúng không đóng, và giao của chúng là rỗng.
:::

::: figure fig:cmpl-nested-empty {fig=n3-cmpl-nested-empty width=0.7}
Các tập đóng $F_n = [n, \infty)$ của đường thẳng, vẽ thành các tia phía trên nó. Mỗi tia nằm trong tia trước nó, và điểm $x$ không thuộc các tia bắt đầu ở bên phải nó. Vậy không điểm nào nằm trong tất cả các tia.
:::

Định lý cũng có một chiều ngược lại. Nếu mỗi dãy lồng nhau các tập đóng khác rỗng có đường kính dần tới $0$ đều có một điểm chung, thì không gian là đầy đủ (@exr:cmpl-nested-converse). Vậy định lý giao Cantor là một dạng khác của tính đầy đủ, một dạng nói về các tập thay vì các dãy. Dạng này là dạng mà Chương 9 dùng để chứng minh định lý Baire: trong một không gian đầy đủ, một giao đếm được các tập mở trù mật là trù mật.

## Một ứng dụng: các điểm tránh một dãy

Đây là một ứng dụng của định lý, theo phong cách của Chương 9. Cho $X$ là một không gian mêtric đầy đủ trong đó không điểm nào là điểm cô lập của $X$. Ta chứng minh rằng không dãy $(a_n)$ nào liệt kê hết các điểm của $X$. Cho $B_0$ là một hình cầu đóng bất kỳ có bán kính dương. Cho một hình cầu đóng $B_{n-1} = \overline{B}(c, r)$ với $r > 0$, hình cầu mở $B(c, r)$ chứa một điểm khác $c$, vì $c$ không cô lập. Vậy nó chứa ít nhất hai điểm, và một trong hai điểm đó, $c'$, khác $a_n$. Chọn một bán kính $r'$ với $0 < r' \le r/2$, với $r' < d(c', a_n)$ và với $r' < r - d(c, c')$. Khi đó $B_n = \overline{B}(c', r')$ nằm trong $B_{n-1}$ và không chứa $a_n$. Các hình cầu $B_n$ lồng nhau và đóng với bán kính dần tới $0$, nên chúng có một điểm chung. Điểm đó khác mỗi $a_n$, vì nó nằm trong $B_n$.

Với $X = \mathbb{R}$, đây là một chứng minh mới rằng $\mathbb{R}$ không đếm được (@thm:reals-uncountable). Nó cũng cho thấy các tập con đóng khác rỗng của $\mathbb{R}$ không có điểm cô lập, chẳng hạn tập Cantor của @exr:mtop-cantor-set, là không đếm được.

::: check chk:cmpl-nested
1. Tìm các tập đóng khác rỗng $F_1 \supseteq F_2 \supseteq \cdots$ của $(0, 1)$, với mêtric thông thường của nó, có đường kính dần tới $0$ và có giao rỗng.
2. Trong $\ell^\infty$, cho $F_n$ là tập các dãy $x$ với $|x_k| \le 1$ với mỗi $k$ và $x_k = 1$ với $k \le n$. Các $F_n$ có đóng và lồng nhau không? Giao của chúng là gì, và đường kính của chúng là bao nhiêu?
3. Vì sao chứng minh của định lý cần các tập $F_n$ lồng nhau?
:::
