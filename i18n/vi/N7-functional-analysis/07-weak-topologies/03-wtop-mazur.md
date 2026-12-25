---
title: Các tập lồi và bổ đề Mazur
source: content/N7-functional-analysis/07-weak-topologies/03-wtop-mazur.md
source_hash: "fd83688b"
translator: agent
reviewed_by: ""
---

Một tập đóng yếu thì đóng theo chuẩn, vì tôpô yếu thô hơn. Chiều ngược lại sai: theo @prop:wtop-sphere-dense, mặt cầu đơn vị của một không gian vô hạn chiều đóng theo chuẩn nhưng không đóng yếu. Với các tập lồi, hai khái niệm này trùng nhau, và đó là mối liên hệ chính giữa tôpô yếu và chuẩn.

::: definition def:wtop-closed-convex-hull (Bao lồi đóng)
Cho $A$ là một tập con của một không gian định chuẩn $X$. Bao lồi $\operatorname{conv} A$ là tập các tổ hợp lồi $\sum_{i=1}^n t_i a_i$ với $a_i \in A$, $t_i \ge 0$ và $\sum_i t_i = 1$. **Bao lồi đóng** $\overline{\operatorname{conv}}\, A$ là bao đóng của $\operatorname{conv} A$ theo chuẩn.
:::

::: lean def:wtop-closed-convex-hull
:::

Bao đóng của một tập lồi là lồi: nếu $y_k \to y$ và $z_k \to z$ với $y_k, z_k$ thuộc tập đó, thì $(1 - t) y_k + t z_k \to (1 - t) y + t z$. Vậy $\overline{\operatorname{conv}}\, A$ là một tập lồi đóng chứa $A$. Mỗi tập lồi đóng chứa $A$ đều chứa $\operatorname{conv} A$ và bao đóng của nó. Vậy $\overline{\operatorname{conv}}\, A$ là tập lồi đóng nhỏ nhất chứa $A$.

::: theorem thm:wtop-mazur (Định lý Mazur)
Cho $X$ là một không gian định chuẩn.

1. Một tập lồi $A \subseteq X$ đóng yếu khi và chỉ khi nó đóng theo chuẩn.
2. Nếu $x_n \rightharpoonup x$ trong $X$ thì $x \in \overline{\operatorname{conv}} \{ x_n, x_{n+1}, \ldots \}$ với mỗi $n$. Vậy có các tổ hợp lồi $y_n$ của $x_n, x_{n+1}, \ldots$ với hữu hạn hệ số khác không, và $\lVert y_n - x \rVert \to 0$.
:::

::: proof
Với phần 1, cho $A$ lồi và đóng theo chuẩn, và cho $x_0 \notin A$. Theo @cor:hahn-closed-convex, có một $f \in X^*$ với $c = \sup_A f < f(x_0)$. Tập $\{ x : f(x) > c \}$ mở yếu, chứa $x_0$ và không giao với $A$. Vậy phần bù của $A$ mở yếu. Chiều ngược lại đúng với mọi tập. @exr:wtop-mazur yêu cầu bạn suy ra phần 2 từ phần 1.
:::

::: lean thm:wtop-mazur
:::

Phần 2 là **bổ đề Mazur**. Một giới hạn yếu là một giới hạn theo chuẩn của các trung bình của dãy. Với $e_n \rightharpoonup 0$ trong $\ell^2$, các trung bình $y_n = \frac1n (e_1 + \dots + e_n)$ có $\lVert y_n \rVert = 1/\sqrt{n} \to 0$. @fig:wtop-mazur minh họa chúng. Trong $c_0$, các trung bình của $e_1, \dots, e_n$ có chuẩn $1/n$.

::: figure fig:wtop-mazur {fig=n7-wtop-mazur width=0.95}
Trái: các vectơ đơn vị $e_1$, $e_2$, $e_3$ của $\mathbb{R}^3$, tam giác các tổ hợp lồi của chúng, và tâm $\frac13 (e_1 + e_2 + e_3)$ của tam giác, điểm gần $0$ nhất. Phải: với $n = 1, \dots, 30$, chuẩn $1$ của $e_n$ trong $\ell^2$ và chuẩn $1/\sqrt{n}$ của trung bình của $e_1, \dots, e_n$.
:::

Phần 1 có một hệ quả cho các không gian con. Một không gian con đóng là lồi, nên nó đóng yếu. Do đó bao đóng theo chuẩn của một không gian con bất kỳ chính là bao đóng yếu của nó.

## Các trung bình trong một không gian Hilbert

Trong một không gian Hilbert $H$, các tổ hợp lồi của phần 2 có thể là các trung bình thông thường của một dãy con. Đây là trường hợp không gian Hilbert của định lý Banach và Saks. Cho $x_n \rightharpoonup x$ trong $H$. Ta tìm các chỉ số $n_1 < n_2 < \cdots$ với
$$ \Big\lVert \frac1m \sum_{k=1}^m x_{n_k} - x \Big\rVert \to 0 \quad (m \to \infty) . $$ {#eq:wtop-banach-saks}

Thay $x_n$ bởi $x_n - x$. Khi đó $x_n \rightharpoonup 0$, và theo @prop:wtop-bounded có một $M$ với $\lVert x_n \rVert \le M$ với mọi $n$. Đặt $n_1 = 1$. Khi đã chọn được $n_1 < \dots < n_k$, $k$ số $\langle x_{n_i}, x_n \rangle$ với $i \le k$ dần tới $0$ khi $n \to \infty$. Vậy có một $n_{k+1} > n_k$ với $|\langle x_{n_i}, x_{n_{k+1}} \rangle| \le 1/k$ với mỗi $i \le k$.

Bây giờ khai triển bình phương chuẩn của tổng. Mỗi số hạng trong $m$ số hạng đường chéo không vượt quá $M^2$. Với mỗi $k \ge 2$, $k - 1$ số hạng $\langle x_{n_i}, x_{n_k} \rangle$ với $i < k$ đều có giá trị tuyệt đối không vượt quá $1/(k - 1)$. Vậy
$$ \Big\lVert \sum_{k=1}^m x_{n_k} \Big\rVert^2 \le m M^2 + 2 \sum_{k=2}^m (k - 1) \cdot \frac{1}{k - 1} \le m (M^2 + 2) . $$
Chia cho $m^2$. Chuẩn của trung bình không vượt quá $\sqrt{(M^2 + 2)/m}$, và nó dần tới $0$. Điều này chứng minh @eq:wtop-banach-saks.

Dãy con là cần thiết. Trong $\ell^2$, đặt $x_n = e_j$ với $2^{j - 1} \le n < 2^j$, sao cho $e_j$ xuất hiện $2^{j - 1}$ lần. Với mỗi $y \in \ell^2$, $\langle x_n, y \rangle = y_j \to 0$, nên $x_n \rightharpoonup 0$. Tổng của $N = 2^r - 1$ số hạng đầu tiên là $\sum_{j=1}^{r} 2^{j - 1} e_j$. Chuẩn của nó ít nhất bằng $2^{r - 1} > N/2$. Vậy các trung bình của cả dãy có chuẩn lớn hơn $\frac12$ dọc theo các giá trị $N$ này, và chúng không dần tới $0$.

Chứng minh dùng tích trong, và trong một không gian Banach tổng quát, các trung bình của một dãy con không nhất thiết hội tụ. Bổ đề Mazur đúng trong mọi không gian định chuẩn, nhưng nó cần các tổ hợp lồi với các trọng số phụ thuộc vào dãy.

Một ví dụ cho thấy các tập lồi kiểm soát các giới hạn yếu như thế nào. Cho $r_n(t)$ là dấu của $\sin(2\pi n t)$ trên $[0, 1]$, sao cho $r_n$ nhận các giá trị $\pm 1$ trên các khoảng có độ dài $1/(2n)$. Trên mỗi khoảng $[j/n, (j + 1)/n]$, tích phân của $r_n$ bằng $0$. Vậy với $0 \le a < b \le 1$,
$$ \Big| \int_a^b r_n(t) \, dt \Big| \le \frac1n . $$
Cho $g \in L^2[0, 1]$ và $\varepsilon > 0$. Chọn một hàm bậc thang $s$ với $\lVert g - s \rVert_2 < \varepsilon$. Khi đó $\langle r_n, s \rangle \to 0$ theo cận vừa nêu, và $|\langle r_n, g - s \rangle| \le \varepsilon$, vì $\lVert r_n \rVert_2 = 1$. Vậy $r_n \rightharpoonup 0$ trong $L^2[0, 1]$.

Các hàm $1 + r_n$ chỉ nhận các giá trị $0$ và $2$, và chúng dần yếu tới hằng số $1$. Tập các hàm có giá trị trong $\{0, 2\}$ đóng theo chuẩn và không lồi, và nó không đóng yếu. Giới hạn yếu nằm trong tập lồi đóng $\{ f : 0 \le f \le 2 \text{ hầu khắp nơi} \}$, đúng như phần 1 khẳng định.

## Tính nửa liên tục dưới

::: corollary cor:wtop-lower-semicontinuous (Tính nửa liên tục dưới yếu)
Cho $A$ là một tập con lồi đóng của một không gian định chuẩn $X$, và cho $\varphi \colon A \to \mathbb{R}$ lồi và liên tục.

1. Với mỗi $c \in \mathbb{R}$, tập $\{ x \in A : \varphi(x) \le c \}$ đóng yếu.
2. Nếu $x_n \in A$ và $x_n \rightharpoonup x$ thì $x \in A$ và $\varphi(x) \le \liminf_n \varphi(x_n)$.

Nói riêng, nếu $x_n \rightharpoonup x$ thì $\lVert x \rVert \le \liminf_n \lVert x_n \rVert$.
:::

::: proof
Tập trong phần 1 lồi, vì $\varphi$ lồi, và nó đóng theo chuẩn, vì $\varphi$ liên tục và $A$ đóng. Vậy nó đóng yếu theo @thm:wtop-mazur. Với phần 2, $A$ đóng yếu, nên $x \in A$. Đặt $L = \liminf_n \varphi(x_n)$ và giả sử $\varphi(x) > L$. Chọn $c$ với $L < c < \varphi(x)$. Có vô hạn $x_n$ nằm trong tập đóng yếu $\{ \varphi \le c \}$, và các $x_n$ này tạo thành một dãy con dần yếu tới $x$. Vậy $\varphi(x) \le c$, vô lý. Chuẩn là lồi và liên tục trên $A = X$.
:::

::: lean cor:wtop-lower-semicontinuous
:::

Bất đẳng thức có thể ngặt: $e_n \rightharpoonup 0$ trong $\ell^2$, và $\lVert 0 \rVert = 0 < 1$. Một giới hạn yếu có thể mất chuẩn, nhưng không thể được thêm chuẩn. Trong một không gian Hilbert, sự mất mát này quyết định sự hội tụ theo chuẩn: nếu $x_n \rightharpoonup x$ và $\lVert x_n \rVert \to \lVert x \rVert$ thì $\lVert x_n - x \rVert \to 0$. @exr:wtop-norms chứng minh điều này, và chỉ ra rằng nó sai trong $c_0$.

::: check chk:wtop-mazur
1. Nửa không gian đóng $\{ x \in \ell^2 : x_1 + x_2 \le 1 \}$ có đóng yếu không? Mặt cầu đơn vị của $\ell^2$ có đóng yếu không?
2. $0$ có thuộc $\overline{\operatorname{conv}} \{ e_n : n \ge 1 \}$ trong $\ell^2$ không? Nó có thuộc $\operatorname{conv} \{ e_n : n \ge 1 \}$ không?
3. Cho $x_n = e_1 + e_n$ trong $\ell^2$. Tìm giới hạn yếu $x$, $\lim_n \lVert x_n \rVert$ và $\lVert x \rVert$.
:::
