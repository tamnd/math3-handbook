---
title: Số chiều hữu hạn
source: content/N7-functional-analysis/01-banach-spaces/03-bsp-finite-dim.md
source_hash: "7165e87a"
translator: agent
reviewed_by: ""
---

Trong số chiều hữu hạn, việc chọn chuẩn không quan trọng lắm. N3 đã chứng minh điều này, và mục này tập hợp các kết quả, vì phần còn lại của cuốn sách thường xuyên dùng chúng.

Mọi chuẩn trên một không gian hữu hạn chiều đều [[equivalent-norms|tương đương]] (@prop:nsp-norms-equivalent): với hai chuẩn, có các hằng số $a, b > 0$ với $a \lVert x \rVert \le \lVert x \rVert' \le b \lVert x \rVert$. N2 đã chứng minh điều này trên $\mathbb{R}^n$. Vậy một không gian định chuẩn hữu hạn chiều là đầy đủ, một không gian con hữu hạn chiều của một không gian định chuẩn bất kỳ là đóng, và mỗi ánh xạ tuyến tính từ một không gian hữu hạn chiều đều bị chặn (@cor:nsp-finite-dim). Trên $\mathbb{R}^n$, các bất đẳng thức $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1 \le n \lVert x \rVert_\infty$ cho các hằng số một cách trực tiếp.

::: example ex:bsp-quadratics (Hai chuẩn trên các đa thức bậc hai)
Cho $P_2$ là không gian các đa thức $p(x) = a_0 + a_1 x + a_2 x^2$, với chuẩn sup $\lVert p \rVert_\infty$ trên $[0, 1]$ và chuẩn $N(p) = \max(|a_0|, |a_1|, |a_2|)$. Không gian có số chiều $3$, nên hai chuẩn tương đương. Ở đây ta tìm các hằng số tốt nhất. Với $x \in [0, 1]$, $|p(x)| \le |a_0| + |a_1| + |a_2| \le 3 N(p)$, và $p = 1 + x + x^2$ cho đẳng thức tại $x = 1$. Với chiều ngược lại, viết các hệ số theo các giá trị tại $0$, $\frac12$ và $1$:
$$ a_0 = p(0) , \qquad a_1 = -3 p(0) + 4 p(\tfrac12) - p(1) , \qquad a_2 = 2 p(0) - 4 p(\tfrac12) + 2 p(1) . $$
Mỗi giá trị có giá trị tuyệt đối không quá $\lVert p \rVert_\infty$, nên $N(p) \le 8 \lVert p \rVert_\infty$. Đa thức $q(x) = 1 - 8 x (1 - x) = 1 - 8x + 8x^2$ có các giá trị $1$, $-1$, $1$ tại $0$, $\frac12$, $1$. Vì $0 \le 8 x (1 - x) \le 2$ trên $[0, 1]$, $\lVert q \rVert_\infty = 1$, trong khi $N(q) = 8$. Vậy
$$ \tfrac18 N(p) \le \lVert p \rVert_\infty \le 3 N(p) \quad \text{với mọi } p \in P_2 , $$
và không thể cải thiện hằng số nào. Trên không gian mọi đa thức, với $N(p)$ là giá trị tuyệt đối lớn nhất của một hệ số, hai chuẩn không tương đương. Đa thức $(1 - x)^n$ có chuẩn sup $1$ trên $[0, 1]$, và hệ số lớn nhất $\binom{n}{\lfloor n/2 \rfloor}$ của nó ít nhất là $2^n/(n + 1)$, vì tổng của $n + 1$ hệ số $\binom{n}{k}$ là $2^n$.
:::

Trong số chiều vô hạn, mỗi khẳng định này đều sai. Trên $c_{00}$ với chuẩn sup, phiếm hàm tuyến tính $f(x) = \sum_k k x_k$ có $f(e_k) = k$ và $\lVert e_k \rVert_\infty = 1$, nên nó không bị chặn. Các chuẩn $\lVert \cdot \rVert_1$ và $\lVert \cdot \rVert_\infty$ trên $c_{00}$ không tương đương, vì $x = e_1 + \dots + e_n$ có $\lVert x \rVert_1 = n$ và $\lVert x \rVert_\infty = 1$. Và $c_{00}$ là một không gian con của $c_0$ nhưng không đóng.

## Bổ đề Riesz

Cho $M$ là một không gian con đóng của $X$ với $M \ne X$, và cho $0 < \theta < 1$. Bổ đề Riesz cho một vectơ đơn vị $x$ có khoảng cách ít nhất là $\theta$ đến $M$ (@thm:nsp-riesz-lemma). @fig:bsp-riesz-lemma minh họa bổ đề trong mặt phẳng với chuẩn $\lVert (a, b) \rVert_1 = |a| + |b|$ và đường thẳng $M$ qua $(2, 1)$. Khoảng cách từ $(a, b)$ đến $M$ là giá trị nhỏ nhất của $|a - 2t| + |b - t|$. Hàm lồi theo $t$ này có các điểm gãy tại $t = a/2$ và $t = b$, nên khoảng cách là $|a - 2b|/2$.

::: figure fig:bsp-riesz-lemma {fig=n7-bsp-riesz-lemma width=0.5}
Mặt cầu đơn vị của $\lVert (a, b) \rVert_1 = |a| + |b|$ và đường thẳng $M$ qua $(2, 1)$. Dải tô bóng chứa các điểm có khoảng cách nhỏ hơn $\theta = 0.9$ đến $M$. Các cung đậm của mặt cầu nằm ngoài dải. Các vectơ đơn vị $x = (0, 1)$ và $-x$ có khoảng cách $1$ đến $M$.
:::

Các cung đậm của hình là các vectơ đơn vị mà bổ đề cho phép với $\theta = 0.9$. Trong số chiều hữu hạn, mặt cầu đơn vị là compact, nên tồn tại một vectơ đơn vị có khoảng cách đúng bằng $1$, như $x = (0, 1)$ cho thấy. Trong số chiều vô hạn, bổ đề cho định lý hình cầu compact: hình cầu đơn vị đóng là compact khi và chỉ khi số chiều hữu hạn (@cor:nsp-compact-ball). Trong $\ell^p$ với $p < \infty$, điều này thấy được trực tiếp: $\lVert e_n - e_m \rVert_p = 2^{1/p}$ với $n \ne m$, nên các vectơ đơn vị không có dãy con hội tụ.

::: example ex:bsp-hats-ball (Các hàm lều trong $C[0, 1]$)
Với $n \ge 1$ cho $f_n$ là hàm bằng $0$ ngoài $[2^{-n}, 2^{1-n}]$, bằng $1$ tại trung điểm của khoảng này, và tuyến tính trên mỗi nửa. Mỗi $f_n$ là một vectơ đơn vị của $C[0, 1]$. Với $n \ne m$ hai khoảng gặp nhau nhiều nhất tại một điểm mút, nơi cả hai hàm bằng $0$, nên $\lVert f_n - f_m \rVert_\infty = 1$. Không có dãy con nào là dãy Cauchy, nên hình cầu đơn vị đóng của $C[0, 1]$ không compact. Tại mỗi điểm $x$, $f_n(x) = 0$ với mọi $n$ đủ lớn. Vậy $f_n \to 0$ tại mỗi điểm, nhưng không theo chuẩn.
:::

Trong số chiều vô hạn, bổ đề có thể sai với $\theta = 1$, như ví dụ sau cho thấy.

::: example ex:bsp-riesz-sharp (Không có vectơ đơn vị nào ở khoảng cách $1$)
Cho $X = \{ f \in C[0, 1] : f(0) = 0 \}$ với chuẩn sup, và cho $\varphi(f) = \int_0^1 f$. Khi đó $|\varphi(f)| \le \lVert f \rVert_\infty$, nên $\varphi$ bị chặn, và hạt nhân $M$ của nó là một không gian con đóng với $M \ne X$. Khoảng cách từ $f \in X$ đến $M$ là $|\varphi(f)|$.

1. Với $m \in M$, $|\varphi(f)| = |\varphi(f - m)| \le \lVert f - m \rVert_\infty$.
2. Cho $h_n(x) = \min(n x, 1)$. Khi đó $h_n \in X$, $\lVert h_n \rVert_\infty = 1$ và $\varphi(h_n) = 1 - \frac1{2n}$. Hàm $m = f - (\varphi(f)/\varphi(h_n)) \, h_n$ thuộc $M$, và $\lVert f - m \rVert_\infty = |\varphi(f)|/(1 - \frac1{2n})$. Cho $n \to \infty$.

Bây giờ cho $f \in X$ là một vectơ đơn vị. Vì $f(0) = 0$, có một $\eta > 0$ với $|f| \le \frac12$ trên $[0, \eta]$. Vậy $|\varphi(f)| \le \int_0^1 |f| \le 1 - \frac{\eta}2 < 1$. Mỗi vectơ đơn vị của $X$ có khoảng cách nhỏ hơn $1$ đến $M$. Với mỗi $\theta < 1$, vectơ đơn vị $h_n$ với $1 - \frac1{2n} \ge \theta$ có khoảng cách ít nhất là $\theta$, như bổ đề khẳng định.
:::

## Không có cơ sở Hamel đếm được

Một [[hamel-basis|cơ sở Hamel]] viết mỗi vectơ thành một tổ hợp tuyến tính hữu hạn theo đúng một cách. Trong một không gian Banach có số chiều vô hạn, một cơ sở Hamel không bao giờ đếm được (@exr:baire-hamel). Chứng minh dùng định lý phạm trù Baire: nếu $e_1, e_2, \ldots$ là một cơ sở Hamel, thì không gian sẽ là hợp đếm được của các bao tuyến tính đóng của $e_1, \dots, e_n$, và mỗi bao tuyến tính có phần trong rỗng. Vậy $c_{00}$, với cơ sở Hamel $(e_n)$ của nó, không có chuẩn đầy đủ nào, và các cơ sở hữu ích của một không gian Banach thuộc một loại khác (@sec:bsp-bases).

::: check chk:bsp-finite-dim
1. Hãy tìm các hằng số tốt nhất $a$, $b$ với $a \lVert x \rVert_2 \le \lVert x \rVert_1 \le b \lVert x \rVert_2$ trên $\mathbb{R}^n$.
2. Trong mặt phẳng với $\lVert \cdot \rVert_1$, hãy tìm khoảng cách từ $(1, 1)$ đến đường thẳng $M$ qua $(2, 1)$.
3. Vì sao chứng minh rằng $c_{00}$ không có chuẩn đầy đủ không dùng được cho $\ell^2$?
:::
