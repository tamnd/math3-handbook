---
title: "Các vật thể từ các mặt tối đa"
source: content/G26-convex-geometry/11-minkowski-problem/01-mnkp-opening.md
source_hash: "5a293693"
translator: agent
reviewed_by: ""
---

## Một đa giác từ các cạnh của nó

Cho $e_1, \dots, e_m$ là các vectơ khác không trong mặt phẳng thỏa mãn $e_1 + \dots + e_m = 0$. Ta đòi hỏi rằng không có hai vectơ nào cùng hướng, và các vectơ không cùng nằm trên một đường thẳng. Viết $e_k = |e_k| (\cos\theta_k, \sin\theta_k)$ và đánh số các vectơ sao cho $0 \le \theta_1 < \theta_2 < \dots < \theta_m < 2\pi$. Đặt $p_0 = 0$ và $p_k = e_1 + \dots + e_k$, nên $p_m = p_0$.

::: example ex:mnkp-pentagon (Một ngũ giác từ năm vectơ)
Các vectơ $(3, 0)$, $(1, 2)$, $(-2, 2)$, $(-2, -1)$ và $(0, -3)$ có tổng bằng $0$, và chúng được xếp theo thứ tự các góc $0^\circ$, $63.4^\circ$, $135^\circ$, $206.6^\circ$ và $270^\circ$. Các tổng riêng cho các điểm $(0, 0)$, $(3, 0)$, $(4, 2)$, $(2, 4)$ và $(0, 3)$. Đây là các đỉnh của một ngũ giác lồi $P$ theo chiều dương, như trong @fig:mnkp-edges. Công thức dây giày cho
$$ \operatorname{area}(P) = \frac12 \big| 0 + (6 - 0) + (16 - 4) + (6 - 0) + 0 \big| = 12 . $$
Quay cạnh $e_k$ một phần tư vòng theo chiều âm, ta được $(e_{k,2}, -e_{k,1})$. Vectơ này bằng $|e_k|$ nhân với pháp tuyến ngoài đơn vị $u_k$ của cạnh đó. Vậy các pháp tuyến là $(0, -1)$, $(2, -1)/\sqrt5$, $(1, 1)/\sqrt2$, $(-1, 2)/\sqrt5$ và $(-1, 0)$, còn các độ dài là $3$, $\sqrt5$, $2\sqrt2$, $\sqrt5$ và $3$.
:::

Cách dựng này dùng được cho mọi danh sách vectơ như vậy. Gọi $J$ là phép quay một phần tư vòng $J(x_1, x_2) = (x_2, -x_1)$, và đặt $u_k = J e_k / |e_k|$. Với hai chỉ số bất kỳ,
$$ \langle e_j, u_k \rangle = |e_j| \sin(\theta_k - \theta_j) . $$
Trước hết, góc của hai vectơ kề nhau theo thứ tự vòng quanh hơn kém nhau ít hơn $\pi$. Thật vậy, nếu $\theta_{k+1} - \theta_k \ge \pi$, thì mọi vectơ $e_j$ còn lại thỏa mãn $\langle e_j, u_k \rangle > 0$, và $\langle e_{k+1}, u_k \rangle \ge 0$. Tổng của mọi vectơ bằng $0$ và $\langle e_k, u_k \rangle = 0$, nên tất cả các số này bằng $0$, và các vectơ cùng nằm trên một đường thẳng. Điều này trái với giả thiết.

Bây giờ cố định $k$ và đi một vòng quanh chu trình, bắt đầu từ $p_k$. Bước từ $p_{j-1}$ đến $p_j$ làm $\langle \cdot, u_k \rangle$ thay đổi một lượng $|e_j| \sin(\theta_k - \theta_j)$. Với các chỉ số $j$ sau $k$ mà $0 < \theta_j - \theta_k < \pi$ (theo nghĩa vòng quanh), lượng này âm; với các chỉ số mà $\pi < \theta_j - \theta_k < 2\pi$, nó dương. Nhiều nhất một chỉ số thỏa mãn $\theta_j - \theta_k = \pi$. Vậy các giá trị $\langle p_j, u_k \rangle$ giảm rồi tăng trở lại đến $\langle p_{k-1}, u_k \rangle = \langle p_k, u_k \rangle$. Bước đầu tiên giảm ngặt, vì khoảng cách góc ngay sau $\theta_k$ nhỏ hơn $\pi$, và bước cuối cùng tăng ngặt, vì khoảng cách góc ngay trước $\theta_k$ nhỏ hơn $\pi$. Do đó $\langle \cdot, u_k \rangle$ đạt giá trị lớn nhất trên $P = \operatorname{conv}\{p_1, \dots, p_m\}$ tại các điểm của đoạn thẳng $[p_{k-1}, p_k]$, và chỉ tại đó. Vậy $[p_{k-1}, p_k] = F(P, u_k)$ là một cạnh của $P$ với pháp tuyến ngoài $u_k$, và mỗi $p_k$ nằm trên hai trong số các cạnh này. Một đỉnh của một đa giác nằm trên đúng hai cạnh, nên đây là tất cả các cạnh của $P$.

Đa giác này là duy nhất, sai khác một phép tịnh tiến. Thật vậy, pháp tuyến ngoài của một cạnh có được khi quay cạnh đó bằng $J$, nên các cạnh, lấy theo chiều dương, là các vectơ $e_k$ xếp theo thứ tự các góc của chúng. Khi một đỉnh đã được cố định, các cạnh xem như các vectơ xác định mọi đỉnh.

Theo ngôn ngữ của Chương 6, độ đo diện tích mặt của đa giác này là
$$ S_P = \sum_{k=1}^m |e_k| \, \delta_{u_k} , $$
theo @eq:mixv-polytope-measure. Vậy độ đo $\sum_k |e_k| \delta_{u_k}$ đến từ một đa giác. Trọng tâm của nó là $\sum_k |e_k| u_k = J\big(\sum_k e_k\big) = 0$, và đó cũng là điều kiện đặt cho các vectơ.

## Một tứ diện từ các pháp tuyến của nó

Cho $T = \operatorname{conv}\{0, \sqrt2 e_1, \sqrt2 e_2, \sqrt2 e_3\}$ trong $\mathbb{R}^3$ (@fig:mnkp-normals). Ba mặt tối đa nằm trong các mặt phẳng tọa độ. Chúng là các tam giác vuông có hai cạnh góc vuông bằng $\sqrt2$, có diện tích $1$, và các pháp tuyến ngoài của chúng là $-e_1$, $-e_2$ và $-e_3$. Mặt tối đa thứ tư là một tam giác đều cạnh $2$, có diện tích $\sqrt3$, và pháp tuyến ngoài của nó là $(1, 1, 1)/\sqrt3$. Các mặt tối đa cân bằng nhau, như @prop:mixv-closed khẳng định:
$$ 1 \cdot (-e_1) + 1 \cdot (-e_2) + 1 \cdot (-e_3) + \sqrt3 \cdot \frac{(1, 1, 1)}{\sqrt3} = 0 . $$

::: figure fig:mnkp-normals {fig=g26-mnkp-normals width=0.6}
Tứ diện $T = \operatorname{conv}\{0, \sqrt2 e_1, \sqrt2 e_2, \sqrt2 e_3\}$. Mỗi mặt tối đa mang pháp tuyến ngoài đơn vị và diện tích của nó: $1$ trên ba mặt tối đa nằm trong các mặt phẳng tọa độ, và $\sqrt3$ trên mặt tối đa có pháp tuyến $(1, 1, 1)/\sqrt3$.
:::

Bây giờ ta đi theo chiều ngược lại. Cho $u_1, \dots, u_4$ là các vectơ đơn vị trong $\mathbb{R}^3$ không cùng nằm trong một nửa mặt cầu đóng, và cho $a_1, \dots, a_4 > 0$ thỏa mãn $\sum_i a_i u_i = 0$. Ta khẳng định rằng có một tứ diện với các pháp tuyến ngoài $u_i$ và diện tích các mặt tối đa $a_i$.

Các vectơ $u_i$ sinh ra $\mathbb{R}^3$. Thật vậy, nếu chúng nằm trong một mặt phẳng $v^\perp$, thì chúng nằm trong nửa đóng $\{\langle \cdot, v \rangle \ge 0\}$. Vậy ma trận $3 \times 4$ có các cột $u_i$ có hạng $3$, và hạt nhân của nó có số chiều $1$. Do đó mọi vectơ $b$ thỏa mãn $\sum_i b_i u_i = 0$ là một bội của $a$.

Đặt $P = \{x : \langle x, u_i \rangle \le 1 \text{ với } i = 1, \dots, 4\}$. Tập này chứa một hình cầu quanh $0$. Nó bị chặn: nếu $x_k \in P$ và $|x_k| \to \infty$, thì một điểm giới hạn $d$ của $x_k / |x_k|$ là một vectơ đơn vị có $\langle d, u_i \rangle \le 0$ với mọi $i$, và các $u_i$ sẽ cùng nằm trong một nửa mặt cầu đóng. Vậy $P$ là một đa diện lồi có điểm trong (@thm:pltp-facets). Mỗi pháp tuyến của mặt tối đa của $P$ là một trong các $u_i$. Cũng theo lập luận này, các pháp tuyến của mặt tối đa của một đa diện lồi có điểm trong không cùng nằm trong một nửa mặt cầu đóng, nên $P$ có ít nhất bốn mặt tối đa, và do đó có đúng bốn. Các diện tích $b_i > 0$ của chúng thỏa mãn $\sum_i b_i u_i = 0$ theo @prop:mixv-closed. Vậy $b = c a$ với $c > 0$, và tứ diện $c^{-1/2} P$ có diện tích các mặt tối đa là $a_i$.

Trong trường hợp nhỏ này, các pháp tuyến xác định các diện tích, sai khác một thừa số chung. Khi có từ năm pháp tuyến trở lên, các diện tích có thể thay đổi, và hình dạng của đa diện lồi thay đổi theo. Chứng minh của trường hợp tổng quát cần một ý tưởng mới.

## Câu hỏi

Cho $n \ge 2$. Chương 6 gán cho mỗi vật thể lồi $K$ trong $\mathbb{R}^n$ một độ đo Borel hữu hạn $S_K$ trên mặt cầu $S^{n-1}$, gọi là độ đo diện tích mặt (@def:mixv-area-measure). Với một đa diện lồi có điểm trong, độ đo này đặt khối lượng $|F(P, u)|_{n-1}$ tại pháp tuyến $u$ của mỗi mặt tối đa (@eq:mixv-polytope-measure). **Bài toán Minkowski** đặt câu hỏi ngược lại: cho một độ đo Borel hữu hạn $\mu$ trên $S^{n-1}$, có vật thể lồi $K$ nào thỏa mãn $S_K = \mu$ hay không, và có bao nhiêu vật thể như vậy?

Mục 11.2 đưa ra hai điều kiện cần. Độ đo có trọng tâm $0$, và nó không tập trung trên một mặt cầu con lớn nào khi $K$ có điểm trong. Mục 11.3 chứng minh rằng $K$ là duy nhất, sai khác một phép tịnh tiến. Mục 11.4 và Mục 11.5 chứng minh rằng hai điều kiện này là đủ, trước hết cho các đa diện lồi rồi cho mọi độ đo.

::: check chk:mnkp-opening

1. Vẽ đa giác của các vectơ $(2, 0)$, $(0, 1)$ và $(-2, -1)$. Tìm diện tích và độ đo $S_P$ của nó.
2. Vì sao ba vectơ trong $\mathbb{R}^3$ không bao giờ có thể là các pháp tuyến của mặt tối đa của một đa diện lồi có điểm trong?
3. Tìm diện tích các mặt tối đa của $\operatorname{conv}\{0, e_1, e_2, e_3\}$, và kiểm tra sự cân bằng.
:::
