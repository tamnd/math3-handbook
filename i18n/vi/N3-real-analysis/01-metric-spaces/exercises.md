---
title: Bài tập
source: content/N3-real-analysis/01-metric-spaces/exercises.md
source_hash: "a3253f67"
translator: agent
reviewed_by: ""
---

::: exercise exr:ms-axioms-practice {level=1}
Hãy xác định hàm nào trong các hàm sau là mêtric. Với mỗi hàm không phải mêtric, hãy chỉ ra một quy tắc bị vi phạm và đưa ra các điểm tại đó quy tắc này bị vi phạm.

1. $d(x, y) = |x^3 - y^3|$ trên $\mathbb{R}$.
2. $d(x, y) = |x - 2y|$ trên $\mathbb{R}$.
3. $d(x, y) = \sqrt{|x - y|}$ trên $\mathbb{R}$.
4. $d(x, y) = |x_1 - y_1|$ trên $\mathbb{R}^2$.
5. $d(x, y) = |\log(x / y)|$ trên tập các số thực dương.
:::

::: exercise exr:ms-sequence-distances {level=1}
Cho $x_k = 2^{1-k}$ và $z_k = (-1)^{k+1} 2^{1-k}$ với $k \ge 1$, như vậy $x = (1, \tfrac12, \tfrac14, \dots)$ và $z = (1, -\tfrac12, \tfrac14, \dots)$.

1. Tính $d_1(x, 0)$, $d_2(x, 0)$ và $d_\infty(x, 0)$, trong đó $0$ là dãy toàn số không.
2. Tính $d_1(x, z)$, $d_2(x, z)$ và $d_\infty(x, z)$.
3. Xác định xem không gian nào trong các không gian $\ell^1$, $\ell^2$ và $\ell^\infty$ chứa các dãy $1/k$, $(-1)^k$ và $1/k^2$.
:::

::: exercise exr:ms-hamming-practice {level=1}
1. Tính $d_H(\mathtt{1100110}, \mathtt{1010101})$ và $d_H(\mathtt{GATTACA}, \mathtt{GACTATA})$.
2. Liệt kê các từ của $\{0, 1\}^3$ có khoảng cách đúng bằng 2 tới $\mathtt{101}$.
3. Có bao nhiêu từ của $\{0, 1\}^4$ nằm trong hình cầu đóng bán kính 2 tâm $\mathtt{0000}$?
4. Với các từ $u$ và $v$ của $\{0, 1\}^n$, gọi $u \oplus v$ là từ có chữ số 1 đúng tại những vị trí mà $u$ và $v$ khác nhau. Chứng minh rằng $d_H(u, v)$ là số chữ số 1 trong $u \oplus v$.
:::

::: exercise exr:ms-p-adic-practice {level=1}
1. Tính $|\tfrac{3}{40}|_p$ với $p = 2$, $3$, $5$ và $7$, và kiểm tra rằng tích của bốn số này với $|\tfrac{3}{40}|$ bằng 1.
2. Tính $|2^{10} - 1|_2$, $|2^{10} - 1|_3$ và $|2^{10} - 1|_{11}$.
3. Liệt kê các số nguyên $x$ với $0 \le x \le 100$ và $|x - 1|_5 \le \tfrac{1}{25}$.
4. Chứng minh rằng $|n|_p \le 1$ với mọi số nguyên $n$ và mọi số nguyên tố $p$.
:::

::: exercise exr:ms-truncated-metric {level=2}
Cho $(X, d)$ là một không gian mêtric.

1. Chứng minh rằng $d'(x, y) = \min(d(x, y), 1)$ là một mêtric trên $X$.
2. Chứng minh rằng $d''(x, y) = d(x, y) / (1 + d(x, y))$ là một mêtric trên $X$. Hãy dùng việc $t \mapsto t/(1 + t)$ tăng trên $[0, \infty)$, và chứng minh $\frac{a + b}{1 + a + b} \le \frac{a}{1 + a} + \frac{b}{1 + b}$ với $a, b \ge 0$.
3. Chứng minh rằng $X$ bị chặn đối với $d'$ và đối với $d''$. Chứng minh rằng $d'$ có cùng các hình cầu mở như $d$ với mọi bán kính $r \le 1$, và biểu diễn mỗi hình cầu của $d''$ bán kính $r < 1$ dưới dạng một hình cầu của $d$.
4. Với $X = \mathbb{R}$, chứng minh rằng $d$ và $d'$ không so sánh được với các hệ số như trong @eq:ms-comparable.
:::

::: exercise exr:ms-quadrilateral {level=2}
Cho $(X, d)$ là một không gian mêtric.

1. Chứng minh rằng $|d(x, y) - d(x', y')| \le d(x, x') + d(y, y')$ với mọi $x$, $x'$, $y$ và $y'$ thuộc $X$.
2. Chứng minh bất đẳng thức đa giác $d(x_0, x_n) \le d(x_0, x_1) + d(x_1, x_2) + \dots + d(x_{n-1}, x_n)$ bằng quy nạp theo $n$.
3. Suy ra @prop:ms-reverse-triangle từ phần 1.
:::

::: exercise exr:ms-ball-diameters {level=2}
1. Trong mặt phẳng, hãy tính đường kính của từng hình cầu trong ba hình cầu đơn vị đóng của $d_1$, $d_2$ và $d_\infty$ tâm tại gốc tọa độ, đo theo từng mêtric trong ba mêtric đó. Sắp xếp chín số này thành một bảng.
2. Chứng minh rằng $\operatorname{diam} \overline{B}(x, r) \le 2r$ trong mọi không gian mêtric.
3. Chứng minh rằng hình cầu đóng $\overline{B}(0, r)$ của $\ell^\infty$ có đường kính đúng bằng $2r$, và đưa ra một không gian mêtric cùng một hình cầu đóng bán kính 1 có đường kính 0.
:::

::: exercise exr:ms-railway {level=2}
Cho $P$ là gốc tọa độ của mặt phẳng và $\lVert x \rVert$ là độ dài Euclid. Đặt $d(x, y) = \lVert x - y \rVert$ khi $P$, $x$ và $y$ nằm trên một đường thẳng, và $d(x, y) = \lVert x \rVert + \lVert y \rVert$ trong trường hợp ngược lại.

1. Chứng minh rằng $\lVert x - y \rVert \le d(x, y) \le \lVert x \rVert + \lVert y \rVert$ với mọi $x$ và $y$.
2. Chứng minh rằng $d$ là một mêtric. Trong bất đẳng thức tam giác $d(x, z) \le d(x, y) + d(y, z)$, hãy xét trường hợp $P$, $x$ và $z$ nằm trên một đường thẳng, rồi đến trường hợp chúng không nằm trên một đường thẳng.
3. Cho $x \ne P$. Mô tả hình cầu $B(x, r)$ với $r \le \lVert x \rVert$ và với $r > \lVert x \rVert$, và mô tả hình cầu $B(P, r)$.
:::

::: exercise exr:ms-chord-arc {level=2}
Cho $u$ và $w$ là các điểm của mặt cầu đơn vị $S^2$, và gọi $\theta = d(u, w)$ là khoảng cách đường tròn lớn giữa chúng.

1. Chứng minh rằng $\lVert u - w \rVert = 2 \sin(\theta / 2)$, trong đó $\lVert u - w \rVert$ là độ dài dây cung.
2. Suy ra $\tfrac{2}{\pi}\, \theta \le \lVert u - w \rVert \le \theta$, do đó hai mêtric trên $S^2$ so sánh được với các hệ số như trong @eq:ms-comparable.
3. Tính đường kính của $S^2$ theo từng mêtric trong hai mêtric đó.
:::

::: exercise exr:ms-isometry-practice {level=2}
1. Chứng minh rằng mỗi song ánh từ một tập lên chính nó là một phép đẳng cự đối với mêtric rời rạc.
2. Chứng minh rằng mỗi phép nhúng đẳng cự từ một không gian mêtric hữu hạn vào chính nó là toàn ánh.
3. Chứng minh rằng các ánh xạ của $\{0, 1\}^n$ hoán vị các vị trí, và các ánh xạ lật các bit tại một tập vị trí cố định, là các phép đẳng cự đối với khoảng cách Hamming. Tìm 8 phép đẳng cự của $\{0, 1\}^2$ sinh ra từ các ánh xạ này và các hợp thành của chúng.
:::

::: exercise exr:ms-edit-compute {level=2 compute=true}
Hãy dùng gói Go `examples/N3/editdist`, hoặc tự viết chương trình của bạn, cho các nhiệm vụ sau.

1. Tính $d_E(\mathtt{intention}, \mathtt{execution})$ và $d_E(\mathtt{sunday}, \mathtt{saturday})$.
2. Mở rộng chương trình để nó cũng trả về một danh sách phép chỉnh sửa ngắn nhất. Bắt đầu tại ô $D(m, n)$, mỗi lần lùi về một ô mà từ đó công thức truy hồi @eq:ms-edit-recursion đạt giá trị nhỏ nhất, và ghi lại phép chỉnh sửa của mỗi bước. In ra một danh sách cho hai cặp ở phần 1.
3. Sửa chương trình để nó chỉ giữ hai hàng của bảng tại mỗi thời điểm, và do đó dùng bộ nhớ tỉ lệ với $n$. Tại sao phiên bản này không trực tiếp cho danh sách ở phần 2?
:::

::: exercise exr:ms-hamming-lean {level=2 lean=true}
Trong Mathlib, `hammingDist x y` là khoảng cách Hamming của hai hàm `x y : ι → β` trên một kiểu hữu hạn `ι`; một từ độ dài $n$ trên bảng chữ cái $\{0, 1\}$ là một hàm `Fin n → Bool`. Hãy chứng minh trong Lean bất đẳng thức tam giác và tính đối xứng của khoảng cách Hamming cho các từ này, cùng với sự kiện $d_H(u, u) = 0$.
:::

::: lean exr:ms-hamming-lean
:::

::: exercise exr:ms-lp-spaces {level=3}
Cho $1 < p < \infty$, và cho $q$ xác định bởi $\tfrac1p + \tfrac1q = 1$. Với một dãy thực $x$, đặt $\lVert x \rVert_p = (\sum_k |x_k|^p)^{1/p}$, và gọi $\ell^p$ là tập các dãy có $\lVert x \rVert_p$ hữu hạn.

1. Chứng minh bất đẳng thức Young $ab \le \frac{a^p}{p} + \frac{b^q}{q}$ với $a, b \ge 0$. Một cách làm: cố định $b > 0$ và tìm giá trị nhỏ nhất của vế phải trừ vế trái như một hàm theo $a$.
2. Chứng minh bất đẳng thức Hölder $\sum_k |x_k y_k| \le \lVert x \rVert_p \lVert y \rVert_q$ với $x \in \ell^p$ và $y \in \ell^q$. Đưa về trường hợp $\lVert x \rVert_p = \lVert y \rVert_q = 1$ và áp dụng phần 1 cho từng số hạng.
3. Chứng minh bất đẳng thức Minkowski $\lVert x + y \rVert_p \le \lVert x \rVert_p + \lVert y \rVert_p$ với $x, y \in \ell^p$. Viết $|x_k + y_k|^p \le |x_k|\, |x_k + y_k|^{p-1} + |y_k|\, |x_k + y_k|^{p-1}$, lấy tổng theo $k \le N$, và áp dụng phần 2 cho các tổng hữu hạn.
4. Kết luận rằng $d_p(x, y) = \lVert x - y \rVert_p$ là một mêtric trên $\ell^p$. Cùng với $\ell^1$ và $\ell^\infty$, điều này cho một không gian mêtric $\ell^p$ với mỗi $1 \le p \le \infty$.
5. Chứng minh rằng $\ell^p \subseteq \ell^r$ và $\lVert x \rVert_r \le \lVert x \rVert_p$ với $1 \le p \le r \le \infty$. Bắt đầu với $\lVert x \rVert_p = 1$, khi đó $|x_k| \le 1$ với mọi $k$.
:::

::: exercise exr:ms-sequence-ultrametric {level=3}
Gọi $\Omega$ là tập các dãy $x = (x_1, x_2, \dots)$ với mỗi $x_k$ bằng 0 hoặc 1. Với $x \ne y$, đặt $d(x, y) = 2^{-m}$, trong đó $m$ là chỉ số $k$ nhỏ nhất với $x_k \ne y_k$, và đặt $d(x, x) = 0$.

1. Chứng minh rằng $d$ là một siêu mêtric trên $\Omega$, với $d(x, y) \le \tfrac12$.
2. Cho $m \ge 1$. Chứng minh rằng hình cầu đóng $\overline{B}(x, 2^{-m})$ là tập các dãy trùng với $x$ ở $m - 1$ số hạng đầu tiên. Chứng minh rằng nó là hợp của hai hình cầu đóng rời nhau bán kính $2^{-m-1}$, và vẽ các hình cầu dưới dạng một cây nhị phân, như trong @fig:ms-p-adic-tree.
3. Cho $f(x) = \sum_k 2x_k / 3^k$. Chứng minh rằng $3^{-m} \le |f(x) - f(y)| \le 3^{1-m}$ khi $d(x, y) = 2^{-m}$. Suy ra $f$ là đơn ánh.
4. Chứng minh rằng mêtric cảm sinh của $\ell^\infty$ trên $\Omega$ là mêtric rời rạc.
:::

::: exercise exr:ms-indel-distance {level=3}
Với các xâu $s$ và $t$, gọi $L(s, t)$ là độ dài của một dãy con chung dài nhất. Đây là một xâu mà các chữ cái của nó xuất hiện trong $s$ theo đúng thứ tự, không nhất thiết liền kề nhau, và cũng xuất hiện trong $t$ theo đúng thứ tự. Gọi $d_{ID}(s, t)$ là số nhỏ nhất các phép chèn và phép xóa, không dùng phép thay, biến $s$ thành $t$.

1. Chứng minh rằng $d_{ID}(s, t) = m + n - 2 L(s, t)$, trong đó $m$ và $n$ là độ dài của $s$ và $t$.
2. Chứng minh rằng $d_{ID}$ là một mêtric trên $\Sigma^*$.
3. Chứng minh rằng $d_E \le d_{ID} \le 2\, d_E$, và tìm các xâu có $d_{ID} = 2\, d_E \ne 0$.
4. Viết công thức truy hồi cho $d_{ID}$ tương ứng với @eq:ms-edit-recursion, và tính $d_{ID}(\mathtt{flaw}, \mathtt{lawn})$.
:::

::: exercise exr:ms-hamming-perfect {level=3}
Với một từ $x = x_1 x_2 \dots x_7$ của $\{0, 1\}^7$, hãy tính ba bit
$$ s_1 = x_1 + x_3 + x_5 + x_7 , \quad s_2 = x_2 + x_3 + x_6 + x_7 , \quad s_3 = x_4 + x_5 + x_6 + x_7 , $$
mỗi bit lấy theo modulo 2. Vị trí $i$ xuất hiện trong $s_j$ đúng khi chữ số nhị phân của $i$ có giá trị $2^{j-1}$ bằng 1. Gọi $C$ là tập các từ có $s_1 = s_2 = s_3 = 0$.

1. Chứng minh rằng $C$ có 16 từ: các bit $x_3$, $x_5$, $x_6$ và $x_7$ có thể chọn tùy ý, và chúng xác định các bit còn lại.
2. Với $\oplus$ như trong @exr:ms-hamming-practice, chứng minh rằng $c \oplus c'$ thuộc $C$ với $c, c' \in C$. Suy ra khoảng cách tối thiểu của $C$ là số chữ số 1 ít nhất trong một từ mã khác không.
3. Chứng minh rằng không có từ nào có một hoặc hai chữ số 1 thuộc $C$, và tìm một từ mã có ba chữ số 1. Vậy khoảng cách tối thiểu bằng 3.
4. Chứng minh rằng $C$ đạt cận đóng gói của @thm:ms-packing-bound với $e = 1$, do đó mỗi từ của $\{0, 1\}^7$ nằm trong khoảng cách 1 tới đúng một từ mã.
5. Chứng minh rằng nếu một bit của một từ mã bị lật, tại vị trí $i$, thì $s_1 + 2s_2 + 4s_3 = i$ đối với từ nhận được. Hãy sửa từ nhận được $\mathtt{1111010}$.
:::

::: exercise exr:ms-kuratowski {level=4 source=kuratowski1935}
Cho $(X, d)$ là một không gian mêtric, và cố định một điểm $a \in X$. Với mỗi $x \in X$, định nghĩa hàm $f_x \colon X \to \mathbb{R}$ bởi $f_x(z) = d(z, x) - d(z, a)$.

1. Chứng minh rằng $|f_x(z)| \le d(x, a)$ với mọi $z$, do đó $f_x \in B(X)$.
2. Chứng minh rằng $d_\infty(f_x, f_y) = d(x, y)$ với mọi $x, y \in X$. Với cận dưới, hãy lấy $z = y$.
3. Kết luận rằng $x \mapsto f_x$ là một phép nhúng đẳng cự của $X$ vào $B(X)$ với khoảng cách đều.
4. Chứng minh rằng khi $X$ bị chặn, ánh xạ đơn giản hơn $x \mapsto d(\cdot, x)$ cũng là một phép nhúng đẳng cự của $X$ vào $B(X)$.
5. Suy ra mỗi không gian mêtric có $n$ điểm đẳng cự với một không gian con của $\mathbb{R}^n$ với mêtric $d_\infty$.
:::

::: exercise exr:ms-ostrowski {level=4 source=ostrowski1916}
Một giá trị tuyệt đối trên $\mathbb{Q}$ là một hàm $x \mapsto \lVert x \rVert$ từ $\mathbb{Q}$ vào $[0, \infty)$ với $\lVert x \rVert = 0$ chỉ khi $x = 0$, $\lVert xy \rVert = \lVert x \rVert \lVert y \rVert$, và $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$. Giá trị tuyệt đối tầm thường bằng 1 tại mọi $x \ne 0$. Chứng minh rằng mọi giá trị tuyệt đối khác đều có dạng $|x|^\alpha$ với $0 < \alpha \le 1$, hoặc $|x|_p^\alpha$ với một số nguyên tố $p$ và một $\alpha > 0$ nào đó.

1. Chứng minh rằng $\lVert 1 \rVert = \lVert -1 \rVert = 1$ và $\lVert n \rVert \le n$ với mọi số nguyên $n \ge 1$. Suy ra giá trị tuyệt đối được xác định bởi các giá trị của nó tại các số nguyên $n \ge 2$.
2. Cho $m, n \ge 2$ là các số nguyên. Viết $m^k$ trong cơ số $n$ và chứng minh $\lVert m \rVert^k \le (1 + k \log m / \log n)\, n \max(1, \lVert n \rVert)^{k \log m / \log n}$. Lấy căn bậc $k$ và cho $k \to \infty$ để được $\lVert m \rVert \le \max(1, \lVert n \rVert)^{\log m / \log n}$.
3. Giả sử $\lVert n_0 \rVert > 1$ với một số nguyên $n_0$ nào đó. Chứng minh rằng $\lVert n \rVert > 1$ với mọi $n \ge 2$, rồi chứng minh rằng $\lVert n \rVert^{1/\log n}$ không phụ thuộc vào $n$. Kết luận rằng $\lVert x \rVert = |x|^\alpha$, và chứng minh $\alpha \le 1$ từ $\lVert 2 \rVert \le 2$.
4. Giả sử $\lVert n \rVert \le 1$ với mọi số nguyên $n$. Khai triển $(x + y)^k$ theo định lý nhị thức để chứng minh $\lVert x + y \rVert \le \max(\lVert x \rVert, \lVert y \rVert)$. Chứng minh rằng các số nguyên $n$ với $\lVert n \rVert < 1$ là các bội của một số nguyên tố $p$, và kết luận rằng $\lVert x \rVert = |x|_p^\alpha$ với $\lVert p \rVert = p^{-\alpha}$.
:::
