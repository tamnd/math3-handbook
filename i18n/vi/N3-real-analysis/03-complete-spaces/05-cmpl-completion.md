---
title: Bổ sung đầy đủ
source: content/N3-real-analysis/03-complete-spaces/05-cmpl-completion.md
source_hash: "f5d34159"
translator: agent
reviewed_by: ""
---

Không gian $\mathbb{Q}$ không đầy đủ, nhưng nó nằm bên trong không gian đầy đủ $\mathbb{R}$, và mỗi số thực là một giới hạn của các số hữu tỉ. Mục này chứng minh rằng mỗi không gian mêtric nằm trong một không gian đầy đủ theo cùng cách đó, và không gian lớn hơn là duy nhất sai khác một phép đẳng cự.

::: definition def:cmpl-completion (Bổ sung đầy đủ)
Một **bổ sung đầy đủ** của một không gian mêtric $X$ là một không gian mêtric đầy đủ $\widehat{X}$ cùng với một phép nhúng đẳng cự $\iota \colon X \to \widehat{X}$ có ảnh $\iota(X)$ trù mật trong $\widehat{X}$.
:::

::: lean def:cmpl-completion
:::

Vậy $\mathbb{R}$, với phép bao hàm của $\mathbb{Q}$, là một bổ sung đầy đủ của $\mathbb{Q}$. Tổng quát hơn, nếu $X$ là một tập con của một không gian đầy đủ $Y$, thì bao đóng $\overline{X}$ là đầy đủ theo @thm:cmpl-closed-subspace, và $X$ trù mật trong nó. Vậy $\overline{X}$ với phép bao hàm là một bổ sung đầy đủ của $X$. Điều này cho các bổ sung đầy đủ của $(0, 1)$, là $[0, 1]$, và của $\{ 1/n : n \ge 1 \}$, là chính tập đó thêm điểm $0$. Một không gian đầy đủ là bổ sung đầy đủ của chính nó.

Khi không có sẵn một không gian đầy đủ lớn hơn, ta dựng một không gian như vậy. Ý tưởng đến từ @fig:cmpl-opening: một lỗ hổng của $X$ được nhận biết qua các dãy Cauchy dồn về nó. Hai dãy Cauchy dồn về cùng một lỗ hổng khi khoảng cách giữa các số hạng của chúng dần tới $0$, như với hai dãy của @fig:cmpl-completion-classes. Vậy ta lấy các điểm mới là các lớp dãy Cauchy, với hai dãy cùng một lớp khi khoảng cách của chúng dần tới $0$.

::: figure fig:cmpl-completion-classes {fig=n3-cmpl-completion-classes width=1}
Hai dãy Cauchy các số hữu tỉ theo $n$: các xấp xỉ dưới $a_n$ của $\sqrt 2$, vẽ bằng các chấm, và các xấp xỉ trên $b_n = a_n + 10^{1-n}$, vẽ bằng các vòng tròn. Khoảng cách $b_n - a_n$ dần tới $0$, nên hai dãy tương đương. Kể từ $n = 3$, chấm và vòng tròn chồng lên nhau ở tỉ lệ này. Trong bổ sung đầy đủ của $\mathbb{Q}$, cả hai đều đại diện cho một điểm, số $\sqrt 2$.
:::

## Phép dựng

Cho $(X, d)$ là một không gian mêtric, và cho $\mathcal{C}$ là tập các dãy Cauchy trong $X$. Ta cần một bổ đề.

::: lemma lem:cmpl-distance-limit (Khoảng cách giữa các dãy Cauchy)
Nếu $(x_n)$ và $(y_n)$ là các dãy Cauchy trong $X$, thì các số thực $d(x_n, y_n)$ tạo thành một dãy Cauchy, nên chúng có một giới hạn.
:::

::: proof
Theo bất đẳng thức tam giác đảo (@prop:ms-reverse-triangle), dùng hai lần,
$$ |d(x_m, y_m) - d(x_n, y_n)| \le |d(x_m, y_m) - d(x_n, y_m)| + |d(x_n, y_m) - d(x_n, y_n)| \le d(x_m, x_n) + d(y_m, y_n) . $$
Vế phải nhỏ hơn $\varepsilon$ khi $m$ và $n$ lớn. Vậy $(d(x_n, y_n))$ là một dãy Cauchy các số thực, và nó hội tụ theo tiêu chuẩn Cauchy.
:::

::: lean lem:cmpl-distance-limit
:::

Trên $\mathcal{C}$ định nghĩa quan hệ $(x_n) \sim (y_n)$ khi $d(x_n, y_n) \to 0$. Nó có tính phản xạ và đối xứng, và nó có tính bắc cầu theo bất đẳng thức tam giác $d(x_n, z_n) \le d(x_n, y_n) + d(y_n, z_n)$. Vậy nó là một quan hệ tương đương (@def:equivalence-relation). Cho $\widehat{X} = \mathcal{C}/{\sim}$ là tập thương (@def:quotient-set), và viết $[x_n]$ cho lớp của $(x_n)$. Với hai lớp, đặt
$$ \widehat{d}\big([x_n], [y_n]\big) = \lim_{n \to \infty} d(x_n, y_n) . $$ {#eq:cmpl-completion-metric}
Giới hạn tồn tại theo @lem:cmpl-distance-limit. Nó không phụ thuộc vào các dãy được chọn trong các lớp: nếu $(x'_n) \sim (x_n)$, thì $|d(x'_n, y_n) - d(x_n, y_n)| \le d(x'_n, x_n) \to 0$, và điều tương tự đúng ở vị trí thứ hai. Vậy $\widehat{d}$ là một hàm được định nghĩa tốt trên các cặp lớp, theo nghĩa của @prop:well-defined-quotient-map. Cuối cùng, cho $\iota(x)$ là lớp của dãy hằng $x, x, x, \dots$.

::: theorem thm:cmpl-completion-exists (Sự tồn tại và duy nhất của bổ sung đầy đủ)
Cho $X$ là một không gian mêtric.

1. Hàm $\widehat{d}$ là một mêtric trên $\widehat{X}$, và $(\widehat{X}, \widehat{d})$ với ánh xạ $\iota$ là một bổ sung đầy đủ của $X$.
2. Nếu $(Y, j)$ là một bổ sung đầy đủ thứ hai của $X$, thì có đúng một phép đẳng cự $\varphi$ từ $\widehat{X}$ lên $Y$ với $\varphi \circ \iota = j$.
:::

::: proof
Ta chứng minh phần 1. Các quy tắc của một mêtric cho $\widehat{d}$ suy ra từ các quy tắc của $d$ bằng cách lấy giới hạn: $\widehat{d} \ge 0$, nó đối xứng, và bất đẳng thức tam giác đúng cho các số hạng nên đúng cho các giới hạn. Nếu $\widehat{d}([x_n], [y_n]) = 0$, thì $d(x_n, y_n) \to 0$, nên hai lớp bằng nhau. Ánh xạ $\iota$ là một phép nhúng đẳng cự, vì $\widehat{d}(\iota(x), \iota(y)) = \lim d(x, y) = d(x, y)$.

Ảnh của $\iota$ là trù mật. Cho $\xi = [x_n]$ và $\varepsilon > 0$, và chọn $N$ với $d(x_m, x_n) < \varepsilon$ với $m, n \ge N$. Với $m \ge N$,
$$ \widehat{d}(\iota(x_m), \xi) = \lim_{n \to \infty} d(x_m, x_n) \le \varepsilon . $$ {#eq:cmpl-iota-limit}
Vậy hình cầu bán kính $2\varepsilon$ quanh $\xi$ giao $\iota(X)$, và thực ra $\iota(x_m) \to \xi$ trong $\widehat{X}$.

Không gian $\widehat{X}$ là đầy đủ. Cho $(\xi_k)$ là một dãy Cauchy của $\widehat{X}$. Vì $\iota(X)$ trù mật, ta có thể chọn $x_k \in X$ với $\widehat{d}(\iota(x_k), \xi_k) < 1/k$. Khi đó
$$ d(x_k, x_l) = \widehat{d}(\iota(x_k), \iota(x_l)) < \tfrac1k + \widehat{d}(\xi_k, \xi_l) + \tfrac1l , $$
nên $(x_k)$ là một dãy Cauchy của $X$. Cho $\xi$ là lớp của nó. Theo @eq:cmpl-iota-limit, $\iota(x_k) \to \xi$, và do đó $\widehat{d}(\xi_k, \xi) < 1/k + \widehat{d}(\iota(x_k), \xi) \to 0$. Vậy $\xi_k \to \xi$.

Phần 2 suy ra từ định lý thác triển của mục tiếp theo, và ta chứng minh nó ở đó.
:::

::: lean thm:cmpl-completion-exists
:::

Chứng minh cho thấy các điểm mới là gì. Lớp $\xi = [x_n]$ là giới hạn trong $\widehat{X}$ của các điểm $\iota(x_n)$, nên mỗi dãy Cauchy của $X$ hội tụ trong $\widehat{X}$ về lớp mà nó xác định. Không gian $X$ là đầy đủ khi và chỉ khi $\iota$ là toàn ánh, tức là khi mỗi lớp chứa một dãy hằng.

::: example ex:cmpl-completions (Các bổ sung đầy đủ)
1. Bổ sung đầy đủ của $(0, 1)$ với mêtric thông thường là $[0, 1]$. Các điểm mới là $0$, lớp của $(1/n)$, và $1$, lớp của $(1 - 1/n)$.
2. Bổ sung đầy đủ của $\mathbb{R}$ với mêtric $|\arctan x - \arctan y|$ thêm vào hai điểm, các lớp của $(n)$ và của $(-n)$. Ánh xạ $x \mapsto \arctan x$ là một phép nhúng đẳng cự của không gian này lên tập con trù mật $(-\tfrac{\pi}{2}, \tfrac{\pi}{2})$ của không gian đầy đủ $[-\tfrac{\pi}{2}, \tfrac{\pi}{2}]$, và do đó không gian này là một bổ sung đầy đủ.
3. Các đa thức trên $[a, b]$ với khoảng cách đều trù mật trong không gian đầy đủ $C[a, b]$ theo định lý xấp xỉ Weierstrass (@thm:weierstrass-approximation). Vậy bổ sung đầy đủ của chúng là $C[a, b]$.
4. Bổ sung đầy đủ của $C[0, 1]$ với khoảng cách $L^1$ là một không gian mới. Chương 13 đồng nhất các điểm của nó với các lớp hàm khả tích.
:::

Phép dựng cho $\widehat{X}$ dưới dạng một tập các lớp dãy, khác xa hình ảnh một không gian có các lỗ hổng đã được lấp. Phần 2 của định lý cho thấy chỉ hình ảnh đó là quan trọng: hai bổ sung đầy đủ bất kỳ trùng nhau sai khác một phép đẳng cự giữ nguyên các bản sao của $X$. Trong thực hành, người ta tìm một bổ sung đầy đủ bằng cách tìm một không gian đầy đủ trong đó $X$ nằm như một tập con trù mật, như trong các ví dụ, và phép dựng chỉ cần để biết rằng bổ sung đầy đủ tồn tại.

::: check chk:cmpl-completion
1. Tìm một bổ sung đầy đủ của $\mathbb{Q} \cap [0, 1]$, và của tập $\{ 2^{-n} : n \ge 0 \}$ với khoảng cách thông thường.
2. Trong phép dựng, chứng minh rằng $\iota(x) = \iota(y)$ chỉ khi $x = y$.
3. Cho $(x_n)$ là một dãy Cauchy của $X$ và $(x_{n_k})$ là một dãy con. Chứng minh rằng $[x_{n_k}] = [x_n]$.
:::
