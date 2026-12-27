---
title: "Đa diện cơ sở"
source: content/C7-combinatorial-optimization/09-submodular-functions/03-subm-base.md
source_hash: "4cce20db"
translator: agent
reviewed_by: ""
---

Những người phụ trách ba dự án của Mục 9.1 quyết định làm tất cả các dự án. Bây giờ họ phải chia nhau chi phí 15 của các máy. Khi nào một cách chia $x = (x_1, x_2, x_3)$ là công bằng? Không nhóm nào phải trả nhiều hơn chi phí của các máy mà nhóm đó cần. Vậy dự án 2 trả nhiều nhất 6, các dự án 1 và 2 cùng nhau trả nhiều nhất 10, và cứ như thế. Có phải lúc nào cũng có một cách chia như vậy không?

Đây là một cách để tìm ra nó. Những người phụ trách lần lượt đến, và mỗi người trả phần chi phí *tăng thêm*. Theo thứ tự 1, 2, 3, họ trả 10, 0 và 5. Theo thứ tự 3, 2, 1, dự án thứ ba trả 9, dự án thứ hai trả 6, và dự án thứ nhất không trả gì. Hãy kiểm tra rằng cả hai cách chia đều công bằng: với mỗi nhóm, tổng số tiền không vượt quá chi phí của các máy của nhóm đó. Các chi phí tăng thêm giảm dần, và đó là lý do, như ta sẽ thấy.

::: definition def:subm-base-polytope (Đa diện cơ sở và polymatroid)
Cho $f$ là một hàm dưới môđun trên các tập con của tập hữu hạn $E$ với $f(\emptyset) = 0$. Đặt
$$ P(f) = \{x \in \mathbb{R}^E : x(S) \le f(S) \text{ với mọi } S \subseteq E\}, \qquad B(f) = \{x \in P(f) : x(E) = f(E)\} . $$ {#eq:subm-base}
Tập $B(f)$ là **đa diện cơ sở** (base polytope) của $f$. Nếu $f$ còn đơn điệu, thì tập $\{x \in P(f) : x \ge 0\}$ là **polymatroid** của $f$.
:::

Các điểm của $B(f)$ là các cách chia công bằng của $f(E)$. Một tọa độ có thể âm: hàm $f$ của xưởng có cách chia $(2, -5, 1)$. Điều kiện $f(\emptyset) = 0$ là cần thiết, vì $x(\emptyset) = 0$. Nếu một hàm có giá trị khác tại $\emptyset$, thì trước hết hãy trừ giá trị này ở mọi tập.

Vì sao $B(f)$ bị chặn? Với $x \in B(f)$ và $e \in E$, ta có $x_e \le f(\{e\})$ và $x_e = x(E) - x(E - e)$. Vậy
$$ f(E) - f(E - e) \le x_e \le f(\{e\}) . $$ {#eq:subm-box}
Mỗi tọa độ nằm giữa giá trị tăng thêm cuối cùng và giá trị tăng thêm đầu tiên của $e$. Tập $B(f)$ được cho bởi hữu hạn bất đẳng thức tuyến tính và bị chặn, nên nó là một [[polytope|đa diện lồi]] nếu nó không rỗng. Với một hàm $f$ đơn điệu, vế trái của @eq:subm-box ít nhất bằng 0, nên $B(f)$ nằm trong polymatroid. Với hàm hạng $r$ của một matroid, polymatroid là đa diện matroid (@thm:mati-polytope), và $B(r)$ là bao lồi của các cơ sở (@exr:subm-matroid-base).

## Thuật toán tham lam

Cho $e_1, \dots, e_n$ là một thứ tự của $E$, và gọi $E_i = \{e_1, \dots, e_i\}$ là tập $i$ phần tử đầu tiên, với $E_0 = \emptyset$. *Vectơ tham lam* của thứ tự này có các tọa độ
$$ x_{e_i} = f(E_i) - f(E_{i-1}) \qquad (i = 1, \dots, n) . $$ {#eq:subm-greedy}
Vậy $x(E_i) = f(E_i)$ với mỗi $i$: $i$ phần tử đầu tiên trả đúng chi phí của chúng.

::: theorem thm:subm-greedy (Edmonds: thuật toán tham lam cho đa diện cơ sở) {lean="none: Mathlib không có đa diện cơ sở; được các phép thử Go kiểm tra"}
Cho $f$ là một hàm dưới môđun trên các tập con của $E$ với $f(\emptyset) = 0$ và $\lvert E \rvert = n \ge 1$. Cho $w \in \mathbb{R}^E$, và sắp thứ tự các phần tử sao cho $w_{e_1} \ge \dots \ge w_{e_n}$. Gọi $x$ là vectơ tham lam của thứ tự này.

1. Vectơ $x$ nằm trong $B(f)$, và nó cực đại hóa $wx = \sum_e w_e x_e$ trên $B(f)$. Giá trị lớn nhất là
$$ \sum_{i=1}^{n-1} (w_{e_i} - w_{e_{i+1}}) f(E_i) + w_{e_n} f(E) . $$ {#eq:subm-greedy-value}
Nếu $w \ge 0$, thì $x$ cũng cực đại hóa $wx$ trên $P(f)$.
2. Các góc của $B(f)$ chính là các vectơ tham lam của các thứ tự của $E$.
3. Nếu mọi giá trị của $f$ đều nguyên, thì mọi góc của $B(f)$ là điểm nguyên.
:::

::: proof
*Vectơ $x$ nằm trong $B(f)$.* Ta có $x(E) = f(E)$. Ta chứng minh $x(S) \le f(S)$ bằng quy nạp theo $\lvert S \rvert$. Với $S = \emptyset$, cả hai vế bằng 0. Với $S \neq \emptyset$, gọi $e_j$ là phần tử của $S$ đứng cuối cùng trong thứ tự. Khi đó $S \cup E_{j-1} = E_j$ và $S \cap E_{j-1} = S - e_j$. Tính dưới môđun với $S$ và $E_{j-1}$ cho
$$ x_{e_j} = f(E_j) - f(E_{j-1}) \le f(S) - f(S - e_j) . $$
Theo giả thiết quy nạp, $x(S - e_j) \le f(S - e_j)$. Cộng hai bất đẳng thức, ta được $x(S) \le f(S)$.

*Nó là vectơ tốt nhất.* Với mỗi vectơ $z$, ta có $z_{e_i} = z(E_i) - z(E_{i-1})$. Thay điều này vào $wz$ và gom các số hạng có $z(E_i)$:
$$ wz = \sum_{i=1}^{n-1} (w_{e_i} - w_{e_{i+1}}) z(E_i) + w_{e_n} z(E) . $$ {#eq:subm-abel}
Các hệ số $w_{e_i} - w_{e_{i+1}}$ không âm. Với $z \in B(f)$, ta có $z(E_i) \le f(E_i)$ và $z(E) = f(E)$. Vậy $wz$ không vượt quá số @eq:subm-greedy-value. Với $z = x$ có dấu bằng, vì $x(E_i) = f(E_i)$. Nếu $w_{e_n} \ge 0$, thì chỉ cần $z(E) \le f(E)$, và cận này đúng với mọi $z \in P(f)$.

*Các góc.* Gọi $v$ là một góc. Theo phần 5 của @thm:pldy-faces, $\{v\}$ là một mặt, nên $v$ là nghiệm tối ưu duy nhất của $\max wx$ trên $B(f)$ với một $w$ nào đó. Vectơ tham lam ứng với $w$ này cũng tối ưu, nên nó là $v$. Ngược lại, lấy một thứ tự bất kỳ, và cho các phần tử các trọng số $w_{e_i} = n - i$. Mọi hệ số $w_{e_i} - w_{e_{i+1}}$ đều bằng 1. Vậy $z \in B(f)$ tối ưu chỉ khi $z(E_i) = f(E_i)$ với mọi $i$, và điều này xác định mọi tọa độ của $z$. Vectơ tham lam là nghiệm tối ưu duy nhất, nên nó là một góc. Phần 3 suy ra từ phần 2 và @eq:subm-greedy.
:::

Chứng minh này chứa một nghiệm của bài toán đối ngẫu. Với $w \ge 0$, các số $y_{E_i} = w_{e_i} - w_{e_{i+1}}$ với $i < n$ và $y_E = w_{e_n}$ không âm, và với mỗi $e$, tổng của các $y_S$ có $e \in S$ là $w_e$. Mọi tập khác có số 0. Vậy *có một nghiệm đối ngẫu tối ưu mà các tập của nó tạo thành một xích $E_1 \subset E_2 \subset \dots \subset E_n$*, và nó có các tọa độ nguyên nếu $w$ có các tọa độ nguyên. Mục 9.7 cần điều này.

@fig:subm-greedy cho thấy cả hai thứ tự cho một hàm trên hai phần tử với các giá trị $f(\{1\}) = 3$, $f(\{2\}) = 2$ và $f(\{1, 2\}) = 4$. Mỗi bước đi xa đến mức các bất đẳng thức cho phép.

::: figure fig:subm-greedy {fig=c7-subm-greedy width=0.62}
Miền màu xám là một phần của $P(f)$ của một hàm trên hai phần tử, và đoạn thẳng đậm là $B(f)$. Đường nét liền lấy phần tử 1 trước và kết thúc tại góc $(3, 1)$. Đường nét đứt lấy phần tử 2 trước và kết thúc tại $(2, 2)$.
:::

::: example ex:subm-hexagon (Một hình lục giác)
Cho $E = \{1, 2, 3\}$ và $f(S) = g(\lvert S \rvert)$ với $g = 0, 3, 5, 6$. Các bước tăng của $g$ là 3, 2, 1. Chúng giảm dần, nên $f$ dưới môđun. Phần tử đầu tiên của một thứ tự được 3, phần tử thứ hai được 2, và phần tử cuối cùng được 1. Vậy các góc của $B(f)$ là sáu cách sắp thứ tự các số 3, 2, 1. Đa diện này nằm trong mặt phẳng $x_1 + x_2 + x_3 = 6$. Các bất đẳng thức của nó là $x_e \le 3$ và $x_e + x_{e'} \le 5$, và loại thứ hai nói rằng tọa độ thứ ba ít nhất bằng 1. @fig:subm-hexagon cho thấy hình lục giác.

Ta hãy cực đại hóa $5x_1 + x_2 + 4x_3$. Các trọng số giảm theo thứ tự 1, 3, 2. Vậy $x = (3, 1, 2)$, và giá trị lớn nhất là $15 + 1 + 8 = 24$. Công thức @eq:subm-greedy-value cho cùng số ấy: $(5 - 4) \cdot 3 + (4 - 1) \cdot 5 + 1 \cdot 6 = 24$.
:::

::: figure fig:subm-hexagon {fig=c7-subm-hexagon width=0.85}
Đa diện cơ sở của $g(\lvert S \rvert)$ với $g = 0, 3, 5, 6$, vẽ trong mặt phẳng của chính nó. Mỗi góc có thứ tự của các phần tử 1, 2, 3 ứng với nó. Hai góc kề nhau khác nhau ở một phép đổi chỗ hai phần tử đứng cạnh nhau trong thứ tự. Điểm $(2, 2, 2)$ là tâm.
:::

Hai thứ tự có thể cho cùng một góc. Với hàm $f$ của xưởng, sáu thứ tự chỉ cho bốn góc:

| Thứ tự | 1 2 3 | 1 3 2 | 2 1 3 | 2 3 1 | 3 1 2 | 3 2 1 |
| --- | --- | --- | --- | --- | --- | --- |
| $x_1$ | 2 | 2 | $-4$ | $-8$ | $-2$ | $-8$ |
| $x_2$ | $-5$ | $-5$ | 1 | 1 | $-5$ | 1 |
| $x_3$ | 1 | 1 | 1 | 5 | 5 | 5 |

Các dự án 2 và 3 không dùng chung máy nào. Vì thế, nếu chúng đứng cạnh nhau trong thứ tự, thì dự án nào đứng trước cũng không làm thay đổi gì.

Một góc tốn $n$ câu hỏi, vì đã biết $f(\emptyset) = 0$. Vậy có thể cực đại hóa một hàm tuyến tính trên $B(f)$ bằng $n$ câu hỏi và một lần sắp xếp các trọng số, mặc dù $B(f)$ có khoảng $2^n$ bất đẳng thức. Để tìm giá trị nhỏ nhất của $wx$, hãy lấy thứ tự *tăng dần* của các trọng số, vì khi đó ta có giá trị lớn nhất cho $-w$.

::: check chk:subm-base
1. Cách chia nào của số 15 cho các máy ứng với thứ tự 2, 1, 3?
2. Cực tiểu hóa $5x_1 + x_2 + 4x_3$ trên hình lục giác.
3. Với những hàm dưới môđun $f$ nào có $f(\emptyset) = 0$ thì $B(f)$ chỉ có một điểm?
4. Cho $f$ đơn điệu với $f(\emptyset) = 0$, và cho một số trọng số âm. Vectơ nào của polymatroid cực đại hóa $wx$? Hãy sửa vectơ tham lam.
:::
