---
title: Lời giải
source: content/N3-real-analysis/02-open-closed/solutions.md
source_hash: "e3d8ebf4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mtop-open-sets
1. Tập $\{x_1 x_2 > 0\}$ là hợp của góc phần tư thứ nhất mở và góc phần tư thứ ba mở. Một điểm $x$ của góc phần tư thứ nhất có hình cầu bán kính $\min(x_1, x_2)$ tâm tại nó nằm trong góc phần tư đó, và với góc phần tư thứ ba cũng vậy. Điểm $(1, 0)$ nằm trong $\{x_1 x_2 \ge 0\}$, và mỗi hình cầu tâm tại điểm này chứa $(1, -r/2)$, tại đó $x_1 x_2 < 0$.
2. Không: mỗi khoảng tâm tại một số hữu tỉ đều chứa các số vô tỉ. Với mêtric rời rạc, mỗi tập đều mở, nên $\mathbb{Q}$ là tập mở.
3. Đặt $s = \sup_k |x_k| < 1$ và $r = 1 - s$. Nếu $d_\infty(x, y) < r/2$, thì $|y_k| \le s + r/2$ với mọi $k$, nên $\sup_k |y_k| < 1$. Vậy $B(x, r/2)$ nằm trong tập đó.
:::

::: answer chk:mtop-convergence
1. Giới hạn là $(0, 2)$, vì $d_1(x_n, (0, 2)) = 1/n + 1/n^2 \le 2/n$. Lựa chọn $N = 200$ thỏa mãn.
2. Khoảng cách $d_\infty(x_n, 0) = 1/n$, nên $x_n \to 0$. Cũng vậy, $d_\infty(y_n, 0) = 1/n$, nên $y_n \to 0$.
3. Tổng riêng là $(3^n - 1)/2$, và $|\tfrac{3^n - 1}{2} - (-\tfrac12)|_3 = |\tfrac{3^n}{2}|_3 = 3^{-n}$. Vậy giới hạn là $-\tfrac12$.
:::

::: answer chk:mtop-closed-sets
1. $\mathbb{Z}$ là tập đóng, không có điểm giới hạn nào. Tập $\{1/n\}$ không đóng: điểm giới hạn duy nhất của nó là $0$, mà nó không chứa. Tập $\{0\} \cup \{1/n\}$ là tập đóng, với điểm giới hạn $0$.
2. Nếu $x_n$ nằm trên đường tròn và $x_n \to x$, thì mỗi tọa độ hội tụ, và $x_{n,1}^2 + x_{n,2}^2 = 1$ cho $x_1^2 + x_2^2 = 1$ khi qua giới hạn.
3. Nếu $x_n \to x$ trong $\ell^\infty$, thì $x_{n,k} \to x_k$ với mọi $k$, và giới hạn của các số $\ge 0$ cũng $\ge 0$. Theo @thm:mtop-closed-sequential, tập đó là tập đóng.
:::

::: answer chk:mtop-closure
1. Phần trong rỗng, vì mỗi khoảng tâm $1/n$ chứa các điểm nằm ngoài tập đó. Bao đóng là $\{0\} \cup \{1/n\}$, và biên chính là bao đóng.
2. Phần trong là hình tròn mở thủng $0 < x^2 + y^2 < 1$. Bao đóng là hình tròn đóng $x^2 + y^2 \le 1$. Biên là đường tròn $x^2 + y^2 = 1$ cùng với gốc tọa độ.
3. Cả hai tập đều chứa $A$ và $B$. Tập $\overline{A} \cup \overline{B}$ là tập đóng và chứa $A \cup B$, nên nó chứa $\overline{A \cup B}$ theo @thm:mtop-closure-limits. Ngược lại, $\overline{A} \subseteq \overline{A \cup B}$, vì mỗi hình cầu giao với $A$ thì cũng giao với $A \cup B$, và tương tự với $B$.
:::

::: answer chk:mtop-dense
1. Có: với $x < y$ có một số hữu tỉ $q \ne 0$ nằm giữa $x/\sqrt 2$ và $y/\sqrt 2$, và $q \sqrt 2$ là một số vô tỉ trong $(x, y)$. Có: với $x < y$, chọn $k$ với $2^{-k} < y - x$; khi đó một bội $m/2^k$ nào đó nằm trong $(x, y)$.
2. Với $x \in \ell^1$, dãy cắt cụt $(x_1, \dots, x_N, 0, \dots)$ cách nó một khoảng $d_1$ bằng $\sum_{k > N} |x_k|$, và khoảng cách này tiến tới 0. Trong $\ell^\infty$, dãy $(1, 1, 1, \dots)$ có khoảng cách ít nhất 1 tới mỗi dãy chỉ có hữu hạn số hạng khác không.
3. Không. Với một số nguyên $n$, $\tfrac12 - n = \tfrac{1 - 2n}{2}$, và $1 - 2n$ lẻ, nên $|\tfrac12 - n|_2 = 2$. Hình cầu $B(\tfrac12, 1)$ không chứa số nguyên nào.
:::

::: answer chk:mtop-equivalent
1. Trong $\mathbb{R}^3$, $d_1 \le 3\, d_\infty$, nên $s = r/3$ thỏa mãn.
2. Không. Đối với mêtric 2-adic, $2^n \to 0$, còn đối với mêtric thông thường, $2^n$ không có giới hạn. Theo @prop:mtop-equivalent-same-open, các mêtric này không tương đương.
3. Ánh xạ $x \mapsto x^3$ là một song ánh tăng ngặt của $\mathbb{R}$, liên tục và có ánh xạ ngược liên tục. Vậy $x_n \to x$ khi và chỉ khi $x_n^3 \to x^3$, và phần 3 của @prop:mtop-equivalent-same-open áp dụng được. Tỉ số $|x^3 - y^3|/|x - y| = x^2 + xy + y^2$ nhận mọi giá trị trong $(0, \infty)$, nên không mêtric nào nhỏ hơn hoặc bằng một hằng số nhân với mêtric kia.
:::

::: answer chk:mtop-subspaces
1. Có, vì $(0, 1] = [-1, 1] \cap (0, 2)$ là vết của một tập mở. Trong $[0, 1]$ nó là $[0, 1] \cap (0, 2)$, nên nó là tập mở. Trong $(0, 2)$ nó là $(0, 2) \cap [0, 1]$, nên nó là tập đóng.
2. Điểm $1/n$ có hình cầu bán kính $\tfrac{1}{n} - \tfrac{1}{n+1}$ tâm tại nó, và hình cầu này giao với không gian con chỉ tại $1/n$. Mỗi hình cầu tâm $0$ chứa $1/n$ với $n$ lớn, nên $\{0\}$ không phải là tập mở.
3. Các tập mở là các tập $\{ (x, 0) : x \in U \}$ với $U$ mở trong $\mathbb{R}$, vì hình tròn $B((x, 0), r)$ giao với trục theo khoảng bán kính $r$ tâm $x$.
:::

## Bài tập

::: solution exr:mtop-open-closed-practice
1. $(0, 1]$ không mở cũng không đóng: không có khoảng nào tâm 1 nằm trong nó, và $0$ là giới hạn của các điểm của nó. $\mathbb{Z}$ là tập đóng và không mở. $\{1/n\}$ không mở cũng không đóng, vì nó không chứa điểm giới hạn $0$ của nó. Các số vô tỉ tạo thành một tập không mở cũng không đóng, vì mỗi khoảng đều chứa cả số hữu tỉ lẫn số vô tỉ.
2. $\{xy > 1\}$ là tập mở, vì đó là tập mà tại đó một hàm liên tục lớn hơn 1; trực tiếp hơn, nếu $xy > 1$ thì tích vẫn lớn hơn 1 tại các điểm đủ gần. Hình tròn bỏ đi đường kính thẳng đứng của nó, $\{x^2 + y^2 \le 1, x \ne 0\}$, không mở cũng không đóng: $(1, 0)$ nằm trong nó và có các điểm nằm ngoài nó ở gần, và $(0, \tfrac12)$ là giới hạn của các điểm của nó. $\mathbb{Q} \times \mathbb{Q}$ không mở cũng không đóng.
3. $\{x_1 > 0\}$ là tập mở: hình cầu bán kính $x_1$ tâm $x$ nằm trong nó. $\{x_k > 0 \text{ với mọi } k\}$ không mở cũng không đóng. Nó không mở, như trong @ex:mtop-open-sets với $x_k = 1/k$. Nó không đóng, vì $\tfrac1n (1, 1, \dots) \to 0$.
:::

::: solution exr:mtop-linf-limits
1. $d_\infty(x_n, 0) = 1/n$, nên $x_n \to 0$.
2. Giới hạn là $x = (1, \tfrac12, \tfrac13, \dots)$, vì $d_\infty(x_n, x) = \tfrac{1}{n+1}$.
3. Một giới hạn sẽ phải có các tọa độ của $(1, 1, 1, \dots)$, nhưng $d_\infty(x_n, (1, 1, \dots)) = 1$. Vậy không có giới hạn.
4. Một giới hạn trong $\ell^1$ cũng sẽ là giới hạn của từng tọa độ, nên nó phải là $(1, \tfrac12, \tfrac13, \dots)$, nhưng dãy này không thuộc $\ell^1$. Vậy dãy không có giới hạn trong $\ell^1$.
:::

::: solution exr:mtop-closure-practice
1. Phần trong $\emptyset$, bao đóng $[0, 1]$, biên $[0, 1]$.
2. Hàm $y - x^2$ liên tục, nên phần trong là chính tập đó, bao đóng là $\{y \le x^2\}$, và biên là parabol $y = x^2$.
3. Mỗi $1/m = \tfrac{1}{2m} + \tfrac{1}{2m}$ thuộc $A$. Các điểm giới hạn là các số $1/m$ và $0$, nên bao đóng là $A \cup \{0\}$. Phần trong rỗng, vì $A$ đếm được, và biên là $A \cup \{0\}$.
4. Mỗi tập đều vừa mở vừa đóng, nên $\operatorname{int} A = \overline{A} = A$ và $\partial A = \emptyset$.
:::

::: solution exr:mtop-boundary-closed
1. Theo phần 4 của @thm:mtop-closure-limits, $X \setminus \operatorname{int} A = \overline{X \setminus A}$. Vậy $\partial A = \overline{A} \setminus \operatorname{int} A = \overline{A} \cap \overline{X \setminus A}$, một giao của các tập đóng. Công thức này như nhau đối với $A$ và $X \setminus A$.
2. Nếu $A$ vừa mở vừa đóng, $\overline{A} = A = \operatorname{int} A$, nên $\partial A = \emptyset$. Nếu $\partial A = \emptyset$, thì $\overline{A} \subseteq \operatorname{int} A \subseteq A \subseteq \overline{A}$, nên cả ba tập bằng nhau.
3. Một điểm thuộc $\operatorname{int} A$ khi có một hình cầu nào đó nằm trong $A$, thuộc $\operatorname{int}(X \setminus A)$ khi có một hình cầu nào đó không giao với $A$, và thuộc $\partial A$ khi không điều nào trong hai điều đó xảy ra.
4. Với $A = \mathbb{Q}$, $\partial A = \mathbb{R}$ và $\partial \mathbb{R} = \emptyset$.
:::

::: solution exr:mtop-derived-closed
1. Một hình cầu tâm $x$ có bán kính nhỏ hơn khoảng cách dương nhỏ nhất từ $x$ đến hữu hạn điểm của $A$ không chứa điểm nào của $A$ khác $x$. Vậy $A' = \emptyset \subseteq A$, và $A$ là tập đóng.
2. Cho $x$ là một điểm giới hạn của $A'$ và $r > 0$. Hình cầu $B(x, r)$ chứa một điểm $y \in A'$, và một hình cầu tâm $y$ nằm trong $B(x, r)$ chứa vô hạn điểm của $A$ theo @prop:mtop-limit-point-sequence. Vậy $x \in A'$, và $A'$ chứa các điểm giới hạn của nó.
3. Công thức thứ nhất là phần 1 của @thm:mtop-closure-limits. Với công thức thứ hai, một hình cầu chứa vô hạn điểm của $A \cup B$ thì chứa vô hạn điểm của $A$ hoặc của $B$. Nếu $x$ không thuộc $A' \cup B'$, có một hình cầu tâm $x$ chứa hữu hạn điểm của $A$ và một hình cầu khác chứa hữu hạn điểm của $B$, và hình cầu nhỏ hơn chứa hữu hạn điểm của $A \cup B$.
:::

::: solution exr:mtop-normed-ball-closure
1. Bao đóng nằm trong $\overline{B}(x, r)$, là một tập đóng. Nếu $d(x, y) = r$, các điểm $y_t = x + t(y - x)$ với $0 < t < 1$ có $d(x, y_t) = t r < r$ và $d(y_t, y) = (1 - t) r \to 0$. Vậy $y$ thuộc bao đóng. Với phần trong: nếu $d(x, y) = r$, các điểm $x + t(y - x)$ với $t > 1$ nằm gần $y$ và nằm ngoài $\overline{B}(x, r)$, nên $y$ không phải là điểm trong.
2. Các giá trị của $|\cdot|_2$ là $0$ và các lũy thừa của 2, nên $|x|_2 < 1$ khi và chỉ khi $|x|_2 \le \tfrac12$. Các hình cầu đóng là tập đóng, nên $B(0, 1)$ là tập đóng và bằng bao đóng của nó. Nó không chứa $1$, một điểm nằm trong $\overline{B}(0, 1)$.
3. Cho $d(x, y) \ge r$. Nếu $z \in B(x, r) \cap B(y, r)$, quy tắc siêu mêtric cho $d(x, y) \le \max(d(x, z), d(z, y)) < r$, mâu thuẫn. Vậy $B(y, r)$ không giao với $B(x, r)$, và phần bù của $B(x, r)$ là tập mở.
:::

::: solution exr:mtop-integers-open
1. $B(n, \tfrac12) \cap \mathbb{Z} = \{n\}$, nên mỗi tập một điểm là tập mở, và mỗi hợp của các tập như vậy cũng mở. Khi đó mỗi phần bù cũng là tập mở. Một dãy số nguyên hội tụ có $|x_n - x| < \tfrac12$ với $n$ lớn, điều này chỉ để lại một số nguyên.
2. Hàm $n \mapsto 1/n$ là đơn ánh, nên $d$ là một mêtric theo @ex:ms-metric-from-injection. Hình cầu bán kính $\tfrac1n - \tfrac{1}{n+1}$ tâm $n$ là $\{n\}$, nên mỗi tập đều mở đối với $d$, như đối với $\delta$. Nhưng $d(n, n+1) \to 0$ trong khi $\delta(n, n + 1) = 1$.
3. $\{2\} = Y \cap (1, 3)$ là tập mở và $\{2\} = Y \cap [2, 2]$ là tập đóng. Khi đó phần bù $[0, 1)$ của nó trong $Y$ vừa đóng vừa mở.
:::

::: solution exr:mtop-arctan-metric
1. Hàm $\arctan$ là đơn ánh, nên $d$ là một mêtric theo @ex:ms-metric-from-injection. Hàm này liên tục và tăng ngặt, với hàm ngược liên tục $\tan$ trên $(-\pi/2, \pi/2)$. Vậy $x_n \to x$ khi và chỉ khi $\arctan x_n \to \arctan x$, và phần 3 của @prop:mtop-equivalent-same-open áp dụng được.
2. $d(x, y) < \pi$ với mọi $x$ và $y$, trong khi $|x - y|$ không bị chặn. Vậy $|x - y| \le b\, d(x, y)$ bị vi phạm với mỗi $b$.
3. $\arctan n \to \pi/2$, nên $d(m, n) \to 0$. Nếu $n \to x$ đối với $d$, thì $\arctan n \to \arctan x < \pi/2$, mâu thuẫn.
:::

::: solution exr:mtop-closed-lean
Mathlib có cả hai sự kiện, và sự kiện thứ hai cần tính chất `∀ᶠ n in atTop, x n ∈ s`, tính chất này đúng với mọi `n`:

```lean
example {X : Type*} [MetricSpace X] (a : X) (r : ℝ) :
    IsClosed (Metric.closedBall a r) :=
  Metric.isClosed_closedBall

example {X : Type*} [MetricSpace X] {s : Set X} (hs : IsClosed s)
    {x : ℕ → X} {a : X} (hx : ∀ n, x n ∈ s)
    (ha : Filter.Tendsto x Filter.atTop (nhds a)) : a ∈ s :=
  hs.mem_of_tendsto ha (Filter.Eventually.of_forall hx)
```
:::

::: solution exr:mtop-binary-compute
1. Hai từ khác nhau thì khác nhau tại một vị trí nào đó, nơi các chữ cái là 0 và 1, nên hiệu lớn nhất bằng 1. Chương trình kiểm tra $2^n (2^n - 1)/2$ cặp, khoảng $8 \cdot 10^6$ cặp với $n = 12$.
2. Tại vị trí $k$, các từ $v$ và $w_k$ khác nhau, nên $d_\infty(v, w_k) = 1$.
3. Cho $x_1, x_2, \dots$ là các điểm của $\ell^\infty$. Làm tròn mỗi số hạng của $x_n$ về số gần hơn trong hai số 0 và 1, và cho $v$ khác $x_k$ đã làm tròn tại vị trí $k$. Khi đó $|v_k - x_{k,k}| \ge \tfrac12$, nên $x_k \notin B(v, \tfrac12)$ với mọi $k$. Vậy dãy không gặp một trong các hình cầu, như trong chứng minh của @thm:mtop-linf-not-separable.
:::

::: solution exr:mtop-countable-base
1. Cho $U$ là tập mở và $x \in U$, với $B(x, 2/m) \subseteq U$. Chọn $a \in D$ với $d(a, x) < 1/m$. Khi đó $x \in B(a, 1/m) \subseteq B(x, 2/m) \subseteq U$. Vậy $U$ là hợp của các hình cầu $B(a, 1/m) \subseteq U$ với $a \in D$, một họ đếm được.
2. Chọn một điểm trong mỗi phần tử khác rỗng của cơ sở. Mỗi hình cầu chứa một phần tử nào đó, nên nó chứa một điểm đã chọn, và các điểm đã chọn tạo thành một tập trù mật đếm được.
3. Các vết trên $Y$ của một cơ sở đếm được của $X$ tạo thành một cơ sở đếm được của $Y$ theo @prop:mtop-relatively-open, và phần 2 áp dụng được.
4. Tập $\mathbb{Q} \times (\mathbb{Q} \setminus \{0\})$ trù mật trong $\mathbb{R}^2$ và không giao với trục. Vậy tập trù mật của $X$ không cho một tập trù mật của $Y$, và chứng minh phải đi qua cơ sở.
:::

::: solution exr:mtop-open-sets-of-r
1. Mỗi khoảng trong hợp đều chứa $x$, nên hợp là một khoảng, và nó mở vì là hợp của các tập mở. Nếu $I_x$ và $I_y$ giao nhau, thì $I_x \cup I_y$ là một khoảng mở trong $U$ chứa $x$, nên nó nằm trong $I_x$. Tương tự, nó nằm trong $I_y$, và $I_x = I_y$.
2. Một số hữu tỉ trong mỗi khoảng cho một đơn ánh từ tập các khoảng vào $\mathbb{Q}$, tập này đếm được. Mỗi điểm $x$ của $U$ nằm trong $I_x$, nên $U$ là hợp của các khoảng đó.
3. Không. Một hình vuông mở không phải là hợp của các hình tròn mở rời nhau: khi đó sẽ cần đến hai hình tròn, và hình vuông không thể tách thành hai tập mở khác rỗng rời nhau, như Chương 6 chỉ ra.
:::

::: solution exr:mtop-sequences-c0
1. Cho $x_n \in c_0$ và $x_n \to x$ trong $\ell^\infty$. Cho trước $\varepsilon$, chọn $n$ với $d_\infty(x_n, x) < \varepsilon/2$, rồi chọn $K$ với $|x_{n,k}| < \varepsilon/2$ với $k \ge K$. Khi đó $|x_k| < \varepsilon$ với $k \ge K$, nên $x \in c_0$.
2. Các dãy số hữu tỉ chỉ có hữu hạn số hạng khác không tạo thành một tập đếm được. Cho $x \in c_0$ và $\varepsilon$, chọn $K$ với $|x_k| < \varepsilon$ với $k > K$, và các số hữu tỉ $q_k$ trong phạm vi $\varepsilon$ quanh $x_k$ với $k \le K$. Khi đó $d_\infty(x, q) < \varepsilon$.
3. Các hàm chỉ thị $\chi_S$ của các tập con $S$ của $X$ có khoảng cách từng đôi bằng 1. Một tập vô hạn $X$ chứa một bản sao của $\mathbb{N}$, nên nó có không đếm được tập con theo @cor:card-power-nat-uncountable. Khi đó chứng minh của @thm:mtop-linf-not-separable áp dụng được.
:::

::: solution exr:mtop-cantor-set
1. Mỗi $C_n$ là một hợp hữu hạn các khoảng đóng, nên nó là tập đóng, và $C$ là một giao của các tập đóng. Tập $C_n$ không chứa khoảng nào dài hơn $3^{-n}$, nên $C$ không chứa khoảng nào.
2. Cho $x \in C$ và $r > 0$. Chọn $n$ với $3^{-n} < r$. Điểm $x$ nằm trong một khoảng của $C_n$ có độ dài $3^{-n}$, và cả hai đầu mút của khoảng đó đều thuộc $C$. Một trong hai đầu mút khác $x$ và nằm trong $B(x, r)$.
3. $n$ chữ số tam phân đầu tiên của $x$ xác định khoảng của $C_n$ chứa $x$. Việc bỏ đi các khoảng một phần ba ở giữa loại bỏ các số cần đến chữ số 1 tại một vị trí nào đó. Ánh xạ từ $\{0, 1\}^{\mathbb{N}}$ gửi $(b_k)$ tới $\sum 2 b_k 3^{-k}$ là đơn ánh với ảnh là $C$, nên $C$ không đếm được theo @thm:cantor-diagonal.
:::

::: solution exr:mtop-derived-sets
1. $A' = \{0\} \cup \{1/m : m \ge 1\}$, $A^{(2)} = \{0\}$ và $A^{(3)} = \emptyset$.
2. Tập các tổng $1/n_1 + \dots + 1/n_k$ với mọi $n_i \ge 1$. Tập dẫn xuất của nó là tập các tổng như vậy với $k - 1$ số hạng cùng với 0, và quy nạp cho $A^{(k)} = \{0\}$.
3. Cho $A_k$ là một tập như ở phần 2, được co giãn để nằm trong $[0, \tfrac12]$, và đặt $A = \bigcup_k (k + A_k)$. Khi đó $A^{(j)}$ chứa điểm $k$ khi và chỉ khi $k \ge j$, nên mỗi $A^{(j)}$ khác rỗng và không có điểm nào nằm trong tất cả các tập đó.
:::

::: solution exr:mtop-cantor-bendixson
1. Cho $x \in F \setminus P$. Có một khoảng tâm $x$ giao với $F$ theo một tập đếm được, và một khoảng nhỏ hơn $J$ có hai đầu mút hữu tỉ chứa $x$ và cũng có tính chất đó. Có đếm được các khoảng $J$ như vậy, và $F \setminus P$ nằm trong hợp của các tập đếm được $F \cap J$.
2. Một điểm ngưng tụ của $F$ là một điểm giới hạn của $F$, nên nó thuộc $F$, một tập đóng. Nếu $x$ là một điểm giới hạn của $P$, mỗi hình cầu tâm $x$ chứa một hình cầu tâm tại một điểm của $P$, nên nó chứa không đếm được điểm của $F$; do đó $P$ là tập đóng. Nếu $x \in P$ và $B(x, r)$ giao với $P$ chỉ tại $x$, thì $B(x, r) \cap F$ sẽ nằm trong $\{x\}$ hợp với $B(x, r) \cap (F \setminus P)$, tập này đếm được theo phần 1, mâu thuẫn.
3. $F = P \cup (F \setminus P)$.
:::

::: solution exr:mtop-perfect-uncountable
1. Bắt đầu với một khoảng đóng $I_\emptyset$ có độ dài không quá 1 mà phần trong giao với $P$. Cho trước $I_s$, phần trong của nó giao với $P$ tại một điểm $x$, điểm này không cô lập, nên phần trong chứa hai điểm khác nhau $y$ và $z$ của $P$. Chọn các khoảng đóng rời nhau quanh $y$ và $z$ nằm trong $I_s$, với $y$ và $z$ nằm bên trong chúng, và có độ dài không quá $2^{-|s| - 1}$.
2. Các khoảng dọc theo $\sigma$ lồng nhau và đóng, với độ dài tiến tới 0, nên theo tính chất các khoảng lồng nhau (@prop:reals-nested-intervals) chúng giao nhau tại một điểm $f(\sigma)$. Mỗi khoảng chứa một điểm của $P$, và các điểm này hội tụ tới $f(\sigma)$, nên $f(\sigma) \in P$ vì $P$ đóng. Nếu $\sigma \ne \tau$ khác nhau lần đầu tại vị trí $n$, thì $f(\sigma)$ và $f(\tau)$ nằm trong các khoảng rời nhau.
3. Theo phần 2 và @thm:cantor-diagonal, $P$ không đếm được. Một tập đóng không đếm được là hợp của một tập hoàn hảo và một tập đếm được theo @exr:mtop-cantor-bendixson, và phần hoàn hảo khác rỗng, nên nó chứa một bản sao như vậy.
:::
