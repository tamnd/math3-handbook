---
title: "Bài tập"
source: content/C7-combinatorial-optimization/07-total-unimodularity/exercises.md
source_hash: "e4937e4e"
translator: agent
reviewed_by: ""
---

::: exercise exr:tuni-three-by-four {level=1}
Chứng minh rằng ma trận
$$ \begin{pmatrix} 1 & 1 & 0 & 1 \\ -1 & 0 & 1 & 0 \\ 0 & -1 & -1 & 0 \end{pmatrix} $$
unimodular hoàn toàn. Hãy dùng @thm:tuni-ghouila-houri chứ không dùng các định thức.
:::

::: exercise exr:tuni-cycle-det {level=1}
Viết ma trận có một hàng cho mỗi đỉnh và một cột cho mỗi cạnh của một chu trình có bốn đỉnh, và tính định thức của nó. Tìm các dấu cho bốn hàng sao cho tổng có dấu bằng 0. Vì sao không có cách chọn như thế với năm đỉnh?
:::

::: exercise exr:tuni-hull-triangle {level=1}
Cho $P$ là tam giác $x, y \ge 0$, $2x + 3y \le 7$. Vẽ các điểm nguyên của nó, và tìm các góc và các bất đẳng thức của $P_I$. Những bất đẳng thức nào trong số này là nhát cắt Chvátal-Gomory của $P$?
:::

::: exercise exr:tuni-half-half {level=1}
Trong bài toán của xưởng ở @ex:tuni-plane, cho cả hai hàng trọng số $\frac12$. Bạn được nhát cắt nào? Chứng minh rằng nó loại góc $(\frac94, \frac{15}{4})$. Giá trị mới của bài toán quy hoạch tuyến tính là bao nhiêu?
:::

::: exercise exr:tuni-add-identity {level=2}
Cho $A$ là một ma trận unimodular hoàn toàn. Dùng hai màu để chứng minh rằng $(A, I)$ unimodular hoàn toàn. Sau đó tìm một ma trận unimodular hoàn toàn mà lại mất tính chất này khi bạn thêm một hàng có mọi phần tử bằng 1.
:::

::: exercise exr:tuni-two-ones {level=2}
Cho $A$ là một ma trận với các phần tử 0 và 1 và có đúng hai số 1 trong mỗi cột. Chứng minh rằng $A$ unimodular hoàn toàn khi và chỉ khi có thể chia các hàng thành hai lớp sao cho mỗi cột có một số 1 trong mỗi lớp.
:::

::: exercise exr:tuni-mixed-intervals {level=2}
Cho các số 1 trong mỗi *hàng* của một ma trận 0/1 đứng liền nhau. Chứng minh rằng ma trận này unimodular hoàn toàn. Bây giờ đặt một ma trận loại này lên trên một ma trận mà các số 1 của mỗi *cột* đứng liền nhau. Tìm một ví dụ có ba hàng và ba cột mà không unimodular hoàn toàn.
:::

::: exercise exr:tuni-dilworth-matching {level=2}
Chứng minh định lý Dilworth từ định lý Kőnig. Với một tập sắp thứ tự bộ phận có $n$ phần tử, lấy một đồ thị hai phía có hai đỉnh $v'$ và $v''$ cho mỗi phần tử $v$, và các cạnh $v'w''$ với $v < w$. Gọi $k$ là cỡ lớn nhất của một cặp ghép. Tìm $n - k$ xích và một phản xích có ít nhất $n - k$ phần tử.
:::

::: exercise exr:tuni-clique-rounds {level=2}
Cho $Q$ là một tập gồm $q \ge 2$ đỉnh đôi một kề nhau của một đồ thị, và cho $P$ được xác định bởi $x \ge 0$ và $x_u + x_v \le 1$ với mọi cạnh. Chứng minh rằng $x(Q) \le 1$ đúng trên $P^{(t)}$ nếu $2^t \ge q - 1$.
:::

::: exercise exr:tuni-coloring-system {level=2}
Viết một bài toán quy hoạch 0/1 tìm số màu nhỏ nhất cho các đỉnh của một đồ thị sao cho các đỉnh kề nhau có màu khác nhau. Bạn được dùng $k \ge 2$ màu có thể có, với $k$ đủ lớn. Chứng minh rằng giá trị của bài toán nới lỏng tuyến tính của nó nhiều nhất là 2 với mỗi đồ thị không có khuyên.
:::

::: exercise exr:tuni-two-parts {level=2}
Cho $X, Y \subseteq \mathbb{Z}^n$ là các tập hữu hạn, và giả sử có một điểm thuộc cả hai bao lồi. Viết $\max \{cx : x \in X \cap Y\}$ thành một bài toán với hai bản sao $x \in X$ và $y \in Y$ và điều kiện khó $x = y$. Chứng minh rằng cận Lagrange tốt nhất là $\max \{cx : x \in \operatorname{conv} X \cap \operatorname{conv} Y\}$.
:::

::: exercise exr:tuni-ratio {level=2}
Với mỗi số $r$, tìm một bài toán quy hoạch 0/1 có $\operatorname{opt} = 1$ và $\operatorname{lp} \ge r$. Điều này có thể xảy ra với một bài toán có ma trận unimodular hoàn toàn và dữ liệu nguyên không?
:::

::: exercise exr:tuni-inverse {level=3}
Cho $A$ là một ma trận vuông unimodular hoàn toàn với $\det A \ne 0$. Chứng minh rằng $A^{-1}$ unimodular hoàn toàn. (Hãy xét ma trận $(A, I)$.)
:::

::: exercise exr:tuni-odd-cycles {level=3}
Cho $x \ge 0$ thỏa $x_u + x_v \le 1$ với mọi cạnh $uv$ của một đồ thị. Cho cạnh $uv$ độ dài $1 - x_u - x_v$. Chứng minh rằng có một bất đẳng thức chu trình lẻ bị vi phạm khi và chỉ khi có một chu trình lẻ có độ dài nhỏ hơn 1. Sau đó tìm một bất đẳng thức bị vi phạm, hoặc chứng minh rằng không có, bằng các đường đi ngắn nhất trong một đồ thị có số đỉnh gấp đôi.
:::

::: exercise exr:tuni-long-triangle {level=3}
Với $k \ge 1$, cho $P_k$ là tam giác có các góc $(0, 0)$, $(0, 1)$ và $(k, \frac12)$. Tìm bao nguyên của nó. Chứng minh rằng bao đóng thứ nhất của $P_k$ chứa điểm $(k - 1, \frac12)$. $P_k$ cần ít nhất bao nhiêu vòng?
:::

::: exercise exr:tuni-cube-rounds {level=4 source=eisenbrandschulz2003}
Cho $P$ là một tập đa diện hữu tỉ trong hình lập phương $0 \le x \le 1$ của $\mathbb{R}^n$. Chứng minh rằng có một bao đóng $P^{(t)}$ là bao nguyên.

1. Cho $w$ là một hàng nguyên và $\delta$ là một số nguyên sao cho $wx \le \delta$ đúng trên $P$, và cho $F = \{x \in P : wx = \delta\}$. Chứng minh rằng $F' = P' \cap F$. (Nếu $ux \le \gamma$ đúng trên $F$, thì $(u + \lambda w)x \le \gamma + \lambda \delta$ đúng trên $P$ với một số nguyên $\lambda$ lớn.)
2. Cho $P$ không có điểm nguyên nào. Chứng minh bằng quy nạp theo $n$ rằng $P^{(n)} = \emptyset$. Hãy dùng các phần của $P$ có $x_n = 0$ và $x_n = 1$.
3. Cho $u$ là một hàng nguyên, $\gamma$ là một số nguyên, và cho $ux \le \gamma$ đúng trên $P_I$. Chứng minh: nếu $ux \le \delta$ đúng trên $P^{(s)}$ với một số nguyên $\delta > \gamma$, thì $ux \le \delta - 1$ đúng trên $P^{(s + n + 1)}$.
4. Hoàn thành chứng minh. Bạn được cận nào cho $t$ từ các bất đẳng thức của $P_I$?
:::

::: exercise exr:tuni-random-tests {level=2 compute=true}
Tạo 1000 ma trận $4 \times 4$ ngẫu nhiên với các phần tử $0, 1, -1$, mỗi giá trị có cùng xác suất. Thử từng ma trận bằng định thức và bằng hai màu. Có bao nhiêu ma trận unimodular hoàn toàn? Hai phép thử có luôn cho cùng câu trả lời không? Điều gì xảy ra với các ma trận lớn hơn?
:::

::: exercise exr:tuni-lean-incidence {level=3 lean=true}
Mathlib có định nghĩa `Matrix.IsTotallyUnimodular`. Chứng minh trong Lean rằng ma trận liên thuộc của một đồ thị có hướng, với $-1$ ở đuôi và $1$ ở đầu, unimodular hoàn toàn.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ bảng các ca làm việc cho một người bạn và chọn một vài giờ. Hãy để bạn ấy tô các giờ này bằng hai màu sao cho không ca nào có hiệu lớn hơn 1. Sau đó thử làm như vậy với một tam giác.
- Một đối thủ bán từng giờ lẻ, và một cái túi bán những giờ mà ta không dùng. Các giá trong chương này nói gì với một người phải quyết định?
- Khi nào một cận cho nghiệm tốt nhất có ích, dù không ai biết nghiệm tốt nhất?
- Dự án: Lập một kế hoạch ca làm việc cho một cửa hàng, một thư viện hoặc một đội mà bạn biết. Những mong muốn nào giữ cho ma trận unimodular hoàn toàn, và mong muốn nào làm mất tính chất này?
