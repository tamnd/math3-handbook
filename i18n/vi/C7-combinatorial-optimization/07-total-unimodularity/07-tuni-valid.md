---
title: "Các nhát cắt từ cấu trúc"
source: content/C7-combinatorial-optimization/07-total-unimodularity/07-tuni-valid.md
source_hash: "c1199fee"
translator: agent
reviewed_by: ""
---

Chương 1 có một cái túi nhỏ: năm đồ vật với các trọng lượng $7, 4, 6, 3, 8$, các giá trị $36, 23, 29, 14, 41$ và giới hạn 15. Viết thành bài toán quy hoạch 0/1, nó là
$$ \max 36x_1 + 23x_2 + 29x_3 + 14x_4 + 41x_5 \quad \text{với điều kiện} \quad 7x_1 + 4x_2 + 6x_3 + 3x_4 + 8x_5 \le 15 . $$ {#eq:tuni-knapsack}
Bài toán nới lỏng của nó lấy trước các đồ vật có giá trị trên mỗi kilôgam tốt nhất (@prop:grd-fractional-knapsack). Nó lấy các đồ vật 1 và 2 và một nửa đồ vật 5, với giá trị $79.5$. Nhưng các đồ vật 1, 2 và 5 cùng nhau nặng 19, nên không nghiệm nguyên nào có cả ba:
$$ x_1 + x_2 + x_5 \le 2 . $$
Điểm $(1, 1, 0, 0, \frac12)$ vi phạm bất đẳng thức này. Ta đã tìm ra nhát cắt mà không cần trọng số nào cho các hàng. Ta chỉ xét *ý nghĩa* của hàng.

## Các phủ

Trong mục này, hàng là $ax \le b$ với các số nguyên $0 \le a_j \le b$, nên mỗi đồ vật vừa túi khi nó đứng một mình. Gọi $K$ là tập các $x \in \{0, 1\}^n$ với $ax \le b$, và với một tập $J$ các đồ vật, gọi $K_J$ là tập các $x \in K$ với $x_j = 0$ khi $j \notin J$. Điểm 0 và các vectơ đơn vị $e_j$, $j \in J$, thuộc $K_J$. Vậy đa diện lồi $\operatorname{conv} K_J$ có số chiều $\lvert J \rvert$.

::: proposition prop:tuni-cover-inequality (Bất đẳng thức phủ) {lean="none: Mathlib không có đa diện của bài toán cái túi"}
Cho $C$ là một *phủ*, tức là một tập đồ vật với $\sum_{j \in C} a_j > b$. Khi đó **bất đẳng thức phủ** (cover inequality)
$$ \sum_{j \in C} x_j \le \lvert C \rvert - 1 $$ {#eq:tuni-cover}
đúng với mọi $x \in K$. Nếu mỗi tập con thực sự của $C$ đều vừa túi, thì @eq:tuni-cover xác định một mặt tối đa của $\operatorname{conv} K_C$.
:::

::: proof
Nếu bất đẳng thức sai, thì $x_j = 1$ với mọi $j \in C$, và $ax > b$. Bây giờ giả sử mỗi tập con thực sự của $C$ đều vừa túi. Với $i \in C$, vectơ liên thuộc của $C \setminus \{i\}$ thuộc $K_C$ và thỏa bất đẳng thức với dấu bằng. Đó là $\lvert C \rvert$ điểm $\chi^C - e_i$, và chúng độc lập afin, vì các vectơ $e_i$ độc lập afin. Vậy mặt này có số chiều $\lvert C \rvert - 1$.
:::

Ta gọi $C$ là một *phủ cực tiểu* nếu mỗi tập con thực sự của nó đều vừa túi. Ví dụ có bảy phủ như thế:
$$ \{1, 2, 3\}, \ \{1, 3, 4\}, \ \{1, 2, 5\}, \ \{1, 3, 5\}, \ \{2, 3, 5\}, \ \{1, 4, 5\}, \ \{3, 4, 5\} . $$
@fig:tuni-cover chỉ vẽ các đồ vật 1, 2 và 5. Bất đẳng thức của các trọng lượng cắt xiên góc của hình lập phương và tạo ra những góc không nguyên. Bất đẳng thức phủ đi qua ba điểm nguyên.

::: figure fig:tuni-cover {fig=c7-tuni-cover width=0.92}
Các điểm $(x_1, x_2, x_5)$ của hình lập phương. Trái: với hàng $7x_1 + 4x_2 + 8x_5 \le 15$, có các góc $(1, 1, \frac12)$ và $(\frac37, 1, 1)$. Phải: với $x_1 + x_2 + x_5 \le 2$, mọi góc đều nguyên.
:::

Làm sao tìm được một bất đẳng thức phủ bị vi phạm? Hãy viết @eq:tuni-cover thành $\sum_{j \in C} (1 - x_j) \ge 1$. Với một điểm $x$, ta tìm một phủ có tổng nhỏ nhất của các số $1 - x_j \ge 0$. Đó lại là một bài toán cái túi: các chi phí là $1 - x_j$, và trọng lượng phải ít nhất là $b + 1$. Một bảng theo các trọng lượng $0, \dots, b + 1$ giải nó bằng $O(nb)$ phép cộng, như trong @thm:dyp-knapsack. Vậy bài toán tách (@def:pldy-separation-problem) dễ khi giới hạn $b$ nhỏ.

## Phép nâng (lifting)

Phủ $\{1, 3, 5\}$ cho $x_1 + x_3 + x_5 \le 2$. Đồ vật 2 có tham gia vào được không? Nếu ta lấy đồ vật 2, thì còn chỗ cho $15 - 4 = 11$. Khi đó chỉ một trong các đồ vật 1, 3, 5 vừa chỗ này. Vậy ngay cả $x_1 + x_2 + x_3 + x_5 \le 2$ cũng hợp lệ. Bất đẳng thức mới mạnh hơn, và ta chỉ phải giải một bài toán cái túi nhỏ để có nó.

::: proposition prop:tuni-lifting (Phép nâng) {lean="none: Mathlib không có đa diện của bài toán cái túi"}
Giả sử $\alpha x \le \beta$ đúng trên $K_J$, trong đó $\alpha_j = 0$ khi $j \notin J$. Cho $k \notin J$ và
$$ z = \max \{\alpha x : x \in K_J, \ ax \le b - a_k\} . $$
Khi đó $\alpha x + \gamma x_k \le \beta$ đúng trên $K_{J \cup \{k\}}$ khi và chỉ khi $\gamma \le \beta - z$. Nếu $\alpha x \le \beta$ xác định một mặt tối đa của $\operatorname{conv} K_J$, thì với $\gamma = \beta - z$, bất đẳng thức mới xác định một mặt tối đa của $\operatorname{conv} K_{J \cup \{k\}}$.
:::

::: proof
Với các điểm có $x_k = 0$, bất đẳng thức mới chính là bất đẳng thức cũ. Các điểm có $x_k = 1$ là $x + e_k$ với $x \in K_J$ và $ax \le b - a_k$. Bất đẳng thức đúng với mọi điểm này khi và chỉ khi $z + \gamma \le \beta$. Giá trị lớn nhất tồn tại, vì $x = 0$ được phép.

Với phần thứ hai, mặt tối đa đã cho chứa $\lvert J \rvert$ điểm độc lập afin của $K_J$, vì một mặt tối đa của bao lồi của một tập hữu hạn là bao lồi của một số điểm của tập đó. Các điểm này thỏa bất đẳng thức mới với dấu bằng. Nếu $x$ đạt giá trị $z$, thì $x + e_k$ cũng thỏa bất đẳng thức mới với dấu bằng, và nó độc lập afin với các điểm kia, vì chỉ nó có phần tử $k$ khác 0. Vậy mặt mới có số chiều ít nhất là $\lvert J \rvert$. Nó không phải là cả đa diện lồi, vì $\alpha \neq 0$. Vậy nó là một mặt tối đa.
:::

Ta bắt đầu với $J = C$ và thêm lần lượt từng đồ vật còn lại. Cuối cùng, ta có một mặt tối đa của $\operatorname{conv} K$. Kết quả phụ thuộc vào thứ tự. Với $C = \{1, 3, 5\}$, ta được
$$ x_1 + x_2 + x_3 + x_5 \le 2 \ \text{ (trước 2, sau 4)}, \qquad x_1 + x_3 + x_4 + x_5 \le 2 \ \text{ (trước 4, sau 2)} . $$
Các hệ số lớn hơn 1 cũng xuất hiện. Với các trọng lượng $4, 6, 3, 5, 8$, giới hạn 11 và phủ $\{1, 2, 4\}$, thứ tự 5, 3 cho $x_1 + x_2 + x_4 + 2x_5 \le 2$.

## Clique và chu trình lẻ

Cho $G = (V, E)$ là một đồ thị không có khuyên. Các tập độc lập của $G$ là các nghiệm của $x_u + x_v \le 1$ với mọi cạnh $uv$ và với $x \in \{0, 1\}^V$. Điểm có mọi phần tử $\frac12$ thỏa bài toán nới lỏng, nên giá trị của bài toán này ít nhất là $\frac12 \lvert V \rvert$, ngay cả với một đồ thị đầy đủ, trong khi tập tốt nhất chỉ có một đỉnh. Cấu trúc cho các bất đẳng thức tốt hơn:

- Nếu các đỉnh của $Q$ đôi một kề nhau, thì $x(Q) \le 1$, vì một tập độc lập có nhiều nhất một đỉnh trong $Q$. Đây là một *bất đẳng thức clique*.
- Nếu $C$ là một chu trình có $2k + 1$ đỉnh, thì $x(V(C)) \le k$. Đây là một *bất đẳng thức chu trình lẻ*. Ta được nó bằng một lần làm tròn từ các cạnh của $C$ với các trọng số $\frac12$.

Trong @exr:tuni-clique-rounds, bạn thu được các bất đẳng thức clique sau vài vòng. Trong @exr:tuni-odd-cycles, bạn tách các bất đẳng thức chu trình lẻ bằng các đường đi ngắn nhất. Với các bất đẳng thức clique, bài toán tách là NP-khó. Nếu mọi phần tử của $x$ là $\frac1k$, thì câu hỏi là $G$ có nhiều hơn $k$ đỉnh đôi một kề nhau hay không, tức là đồ thị bù của $G$ có một tập độc lập cỡ này hay không (@prop:ckl-independent-set).

::: pitfall pit:tuni-cover (Một phủ thuộc về một hàng)
Một bất đẳng thức phủ hợp lệ cho cả bài toán, vì mỗi hàng của bài toán đều phải đúng. Nhưng một hệ số có được nhờ phép nâng chỉ được tính cho một hàng và cho *mọi* ẩn còn tự do. Nếu một số ẩn đã được cố định trước phép nâng, thì bất đẳng thức chỉ hợp lệ với các điểm có những giá trị cố định này.
:::

::: check chk:tuni-valid
1. Điểm $(\frac57, 1, 1, 0, 0)$ vi phạm bất đẳng thức phủ nào?
2. Hãy nâng bất đẳng thức phủ của $\{1, 2, 3\}$ với đồ vật 5.
3. Vì sao mỗi đồ vật phải vừa túi nếu ta muốn $\operatorname{conv} K$ có số chiều $n$?
4. Bất đẳng thức nào của một chu trình có ba đỉnh vừa là bất đẳng thức clique vừa là bất đẳng thức chu trình lẻ?
:::
