---
title: Tập trù mật và không gian khả li
source: content/N3-real-analysis/02-open-closed/05-mtop-dense.md
source_hash: "fd5f3157"
translator: agent
reviewed_by: ""
---

N1 gọi một tập $D$ các số thực là trù mật khi mỗi khoảng $(x, y)$ chứa một điểm của $D$ (@def:reals-dense), và chứng minh rằng $\mathbb{Q}$ là trù mật (@thm:reals-rationals-dense). Trong một không gian mêtric, các hình cầu thay thế cho các khoảng.

::: definition def:mtop-dense (Tập con trù mật)
Một tập $D \subseteq X$ là một **tập con trù mật** của $X$, hay là **trù mật** trong $X$, khi $\overline{D} = X$. Nói cách khác, mỗi hình cầu $B(x, r)$ của $X$ chứa một điểm của $D$, và mỗi điểm của $X$ là giới hạn của một dãy các điểm của $D$.
:::

::: lean def:mtop-dense
:::

Ba dạng này trùng nhau theo @def:mtop-closure và @thm:mtop-closure-limits. Một tập trù mật cho phép ta đạt tới mỗi điểm của $X$ như một giới hạn của các điểm của một tập nhỏ hơn, đơn giản hơn. Máy tính làm việc với một tập như vậy: nó lưu các số hữu tỉ có dạng nhị phân hữu hạn, và các số này trù mật trong $\mathbb{R}$.

::: definition def:mtop-separable (Không gian khả li)
Một không gian mêtric là **khả li** khi nó có một tập con trù mật đếm được.
:::

::: lean def:mtop-separable
:::

::: example ex:mtop-separable-spaces (Các không gian khả li)
1. Tập $\mathbb{Q}^n$ các điểm có tọa độ hữu tỉ là trù mật trong $\mathbb{R}^n$ với $d_2$, và nó đếm được theo @prop:card-product-countable. Mỗi hộp $(x_1 - \tfrac{r}{n}, x_1 + \tfrac{r}{n}) \times \dots \times (x_n - \tfrac{r}{n}, x_n + \tfrac{r}{n})$ chứa một điểm của $\mathbb{Q}^n$, và nó nằm trong $B(x, r)$. Vậy $\mathbb{R}^n$ là khả li (@fig:mtop-dense-rationals).
2. Một không gian rời rạc là khả li khi và chỉ khi nó đếm được. Mỗi hình cầu $B(x, \tfrac12) = \{x\}$ phải chứa một điểm của một tập trù mật, nên tập con trù mật duy nhất là toàn bộ không gian.
3. Không gian $\ell^1$ là khả li. Cho $D$ là tập các dãy số hữu tỉ chỉ có hữu hạn số hạng khác không. Khi đó $D$ đếm được theo @prop:card-countable-union, vì nó là hợp theo $N$ của các bản sao của $\mathbb{Q}^N$. Cho $x \in \ell^1$ và $\varepsilon > 0$, chọn $N$ với $\sum_{k > N} |x_k| < \varepsilon/2$, và các số hữu tỉ $q_k$ với $|x_k - q_k| < \varepsilon/(2N)$ với $k \le N$. Dãy $q = (q_1, \dots, q_N, 0, 0, \dots)$ thuộc $D$, và $d_1(x, q) < \varepsilon$.
4. Không gian $C[a, b]$ với $d_\infty$ là khả li. Theo định lý xấp xỉ Weierstrass (@thm:weierstrass-approximation), các đa thức là trù mật. Một đa thức $c_0 + c_1 x + \dots + c_m x^m$ cách đa thức với các hệ số hữu tỉ $q_k$ không quá $\varepsilon$, nếu $\sum_k |c_k - q_k| M^k < \varepsilon$ với $M = \max(|a|, |b|, 1)$. Các đa thức với hệ số hữu tỉ tạo thành một tập đếm được.
:::

::: figure fig:mtop-dense-rationals {fig=n3-mtop-dense-rationals width=0.75}
Trái: các số hữu tỉ có mẫu số không quá 8 trên khoảng $[0, 1]$, vẽ bằng các vạch. Mỗi khoảng, dù ngắn đến đâu, đều chứa một vài số như vậy. Phải: các điểm có tọa độ hữu tỉ với mẫu số không quá 6 trong hình vuông đơn vị, và một hình tròn nhỏ chứa một vài điểm trong số đó.
:::

Không phải mọi không gian mêtric đều khả li, và không gian $\ell^\infty$ các dãy bị chặn là ví dụ đầu tiên thuộc loại này.

::: theorem thm:mtop-linf-not-separable (Không gian các dãy bị chặn không khả li)
Không gian $\ell^\infty$ không khả li.
:::

::: proof
Cho $S$ là tập các dãy có mọi số hạng bằng 0 hoặc 1. Mỗi dãy như vậy thuộc $\ell^\infty$, và theo lập luận đường chéo của Cantor, $S$ không đếm được (@thm:cantor-diagonal). Hai dãy khác nhau $s$ và $t$ của $S$ khác nhau tại một vị trí nào đó, nên $d_\infty(s, t) = 1$. Vậy các hình cầu $B(s, \tfrac12)$ với $s \in S$ rời nhau từng đôi một: một điểm $x$ thuộc $B(s, \tfrac12) \cap B(t, \tfrac12)$ sẽ cho $d_\infty(s, t) < 1$. Một tập con trù mật $D$ của $\ell^\infty$ có một điểm trong mỗi hình cầu này. Các hình cầu khác nhau cho các điểm khác nhau, nên $D$ không đếm được.
:::

Chứng minh cho thấy nhiều hơn thế: một không gian có một tập không đếm được các điểm đôi một cách nhau ít nhất $\delta > 0$ thì không khả li (@fig:mtop-linf-binary). Theo nghĩa này, $\ell^\infty$ lớn hơn nhiều so với $\ell^1$ và $C[a, b]$. Chương 4 chứng minh rằng mỗi không gian mêtric compact là khả li. Các không gian khả li với một mêtric đầy đủ là bối cảnh của phần lớn giải tích và xác suất hiện đại, dưới tên gọi không gian Ba Lan [@kechris1995].

::: figure fig:mtop-linf-binary {fig=n3-mtop-linf-binary width=0.8}
Hai dãy $s$ và $t$ gồm các số 0 và 1, với mười hai số hạng đầu tiên vẽ bằng các chấm. Hình cầu $B(s, \tfrac12)$ của $\ell^\infty$ chứa các dãy có các số hạng nằm trong các thanh tô màu quanh các số hạng của $s$, và tương tự với $t$. Tại một vị trí mà $s$ và $t$ khác nhau, ở đây là 3, 6 và 10, các thanh không chồng lên nhau, nên hai hình cầu rời nhau.
:::

::: check chk:mtop-dense
1. Tập các số vô tỉ có trù mật trong $\mathbb{R}$ không? Còn tập $\{ m/2^k : m \in \mathbb{Z}, k \ge 0 \}$ thì sao?
2. Chứng minh rằng tập $c_{00}$ các dãy có hữu hạn số hạng khác không là trù mật trong $\ell^1$ và không trù mật trong $\ell^\infty$.
3. Trong $\mathbb{Q}$ với khoảng cách 2-adic, $\mathbb{Z}$ có trù mật không? Hãy tính $|\tfrac12 - n|_2$ với một số nguyên $n$.
:::
