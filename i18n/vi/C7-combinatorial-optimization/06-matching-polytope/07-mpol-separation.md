---
title: "Tìm một lát cắt lẻ bị vi phạm"
source: content/C7-combinatorial-optimization/06-matching-polytope/07-mpol-separation.md
source_hash: "d8006363"
translator: agent
reviewed_by: ""
---

Một chương trình cho các cạnh giữa sáu đỉnh $0, \dots, 5$ các giá trị sau. Mọi cạnh khác có giá trị 0.

| cạnh | 01 | 02 | 12 | 03 | 24 | 34 | 35 | 45 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $10 x_e$ | 8 | 1 | 2 | 1 | 7 | 1 | 8 | 2 |

Tổng tại mỗi đỉnh là 1. Điểm $x$ có nằm trong $\operatorname{PM}(K_6)$ không? Theo @thm:mpol-edmonds, ta phải xem mười cách chia thành $3 + 3$. Hãy thử tìm cách chia bị vi phạm. Tập $\{0, 1, 2\}$ có lát cắt $\{03, 24\}$ với giá trị $\frac{1 + 7}{10} = \frac{8}{10} < 1$. Vậy $x$ không phải là một tổ hợp lồi của các cặp ghép hoàn hảo.

Với 60 đỉnh, có hơn $10^{17}$ cách chia. Một lát cắt nhỏ nhất thuộc loại bất kỳ thì dễ tìm, nhưng nó có thể có hai phía chẵn.

## Lát cắt lẻ nhỏ nhất trong cây

Cho $u_e \ge 0$ là các khả năng thông qua, và cho $T$ là một tập khác rỗng có một số chẵn đỉnh. Ta tìm một tập $U$ có $\lvert U \cap T \rvert$ lẻ sao cho $u(\delta(U))$ nhỏ nhất có thể. Với các cặp ghép, ta lấy $u = x$ và $T = V$. Một cây Gomory-Hu (@def:fcut-gomory-hu-tree) có, với hai đỉnh bất kỳ, một lát cắt nhỏ nhất giữa chúng. Nó chỉ có $n - 1$ cạnh.

::: theorem thm:mpol-padberg-rao (Padberg và Rao) {lean="none: Mathlib không có cây Gomory-Hu; được các phép thử Go kiểm tra"}
Cho $G = (V, E)$ là một đồ thị với các khả năng thông qua $u \ge 0$, cho $T \subseteq V$ có một số chẵn $\lvert T \rvert \ge 2$ đỉnh, và cho $H$ là một cây Gomory-Hu của $G$ trên $V$. Xét các cạnh của $H$ mà khi bỏ đi thì $T$ bị chia thành hai phần lẻ. Có ít nhất một cạnh như thế, và một cạnh có nhãn nhỏ nhất trong số đó cho một lát cắt $\delta(U)$ nhỏ nhất của $G$ có $\lvert U \cap T \rvert$ lẻ.
:::

::: proof
Gọi $F$ là tập các cạnh của cây chia $T$ thành hai phần lẻ. Trước hết, một đỉnh $v$ có một số lẻ cạnh trong $F$ khi và chỉ khi $v \in T$. Thật vậy, các nhánh của $H$ tại $v$ gộp lại chứa $\lvert T \rvert$ hoặc $\lvert T \rvert - 1$ đỉnh của $T$, và số thứ hai, số lẻ, xảy ra khi $v \in T$. Vậy số nhánh có một số lẻ đỉnh của $T$ là lẻ khi và chỉ khi $v \in T$.

Bây giờ xét một lát cắt $\delta(U)$ bất kỳ của $G$ có $\lvert U \cap T \rvert$ lẻ. Đếm số cạnh trong $F$ tại mỗi đỉnh, rồi cộng các số này trên mọi $v \in U$. Tổng này lẻ, và một cạnh của $F$ có cả hai đầu trong $U$ được đếm hai lần. Vậy có một cạnh $xy \in F$ có đúng một đầu trong $U$. Có những tập $U$ như thế, chẳng hạn $U = \{t\}$ với $t \in T$, nên $F$ khác rỗng. Tập $U$ tách $x$ khỏi $y$, và nhãn của $xy$ là khả năng thông qua của một lát cắt nhỏ nhất giữa $x$ và $y$. Vậy nhãn này nhiều nhất là $u(\delta(U))$. Bản thân cạnh $xy$ cho một lát cắt chia $T$ thành hai phần lẻ. Vậy không có lát cắt nào như thế nhỏ hơn nhãn nhỏ nhất trong $F$.
:::

::: algorithm alg:mpol-odd-cut (Lát cắt lẻ nhỏ nhất) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một đồ thị $G$ với các khả năng thông qua $u \ge 0$, và một tập đỉnh $T$ có $\lvert T \rvert \ge 2$ chẵn.

1. Tìm một cây Gomory-Hu $H$ của $G$ bằng @alg:fcut-gomory-hu.
2. Với mỗi cạnh $e$ của $H$, tìm một trong hai phần của $H$ khi không có $e$, và đếm số đỉnh của phần này trong $T$.
3. Trong các cạnh có số đếm lẻ, chọn một cạnh có nhãn nhỏ nhất. Trả về phần $U$ của nó và nhãn của nó.
:::

Thuật toán dừng, vì $H$ có $n - 1$ cạnh. Định lý nói rằng câu trả lời của nó là đúng. Nó tính $n - 1$ luồng lớn nhất, và các bước 2 và 3 cần thêm $O(n^2)$ bước, với một lần tìm kiếm qua cây cho mỗi cạnh.

```go file=examples/C7/matchpoly/oddcut.go region=odd-cut
tree, _ := flows.CutTree(n, edges)
best := -1
splits := Splits(n, tree, inT)
for i, s := range splits {
    if s.Odd && (best < 0 || s.Edge.Cap < splits[best].Edge.Cap) {
        best = i
    }
}
return splits[best]
```

::: example ex:mpol-odd-cut (Cây của sáu đỉnh)
Với các giá trị của mục này, chương trình tìm được cây trong @fig:mpol-odd-cut. Tính theo phần mười, các nhãn của nó là 10 cho 01 và 35, 4 cho 12 và 45, và 8 cho 24. Hai nhãn nhỏ nhất thuộc về các cách chia chẵn, tách $\{0, 1\}$ và $\{3, 5\}$ khỏi phần còn lại. Chúng không có ích gì. Trong ba cạnh lẻ, nhãn nhỏ nhất là 8, ứng với cách chia thành $\{0, 1, 2\}$ và $\{3, 4, 5\}$. Vì $8 < 10$, bất đẳng thức này bị vi phạm.
:::

::: figure fig:mpol-odd-cut {fig=c7-mpol-odd-cut width=0.95}
Bên trái: điểm của mục này, với các giá trị tính theo phần mười. Đường nét đứt là lát cắt bị vi phạm. Bên phải: một cây Gomory-Hu với các nhãn của nó. Các cạnh nét liền chia sáu đỉnh thành hai phần lẻ, các cạnh nét chấm chia thành hai phần chẵn. Nhãn nhỏ nhất của một cạnh nét liền là 8.
:::

## Kết quả này cho ta điều gì

Cho $y \in \mathbb{Q}^E$ là một điểm, và giả sử $n$ chẵn. Để tách $y$ khỏi $\operatorname{PM}(G)$, trước hết kiểm tra $y \ge 0$ và các phương trình của các đỉnh. Nếu chúng đúng, chạy @alg:mpol-odd-cut với $u = y$ và $T = V$. Nếu lát cắt lẻ nhỏ nhất có khả năng thông qua ít nhất là 1 thì $y$ nằm trong đa diện lồi. Nếu không, ta có một bất đẳng thức bị vi phạm. Cách này giải bài toán tách (@def:pldy-separation-problem) trong thời gian đa thức. Mọi bất đẳng thức đều có các hệ số 0 và 1. Vậy @thm:pldy-gls nói rằng có thể tìm một cặp ghép hoàn hảo rẻ nhất trong thời gian đa thức từ định lý Edmonds và các luồng. Thuật toán của Chương 5 nhanh hơn.

Hai định lý kia cũng có hệ quả như vậy.

- Với tập đa diện $T$-nối có $\lvert T \rvert$ chẵn, kiểm tra $y \ge 0$, rồi dùng thuật toán với tập $T$. Nếu $T$ rỗng thì phép kiểm tra thứ nhất là đủ.
- Với đa diện cặp ghép, kiểm tra $y \ge 0$ và các bất đẳng thức của các đỉnh, rồi dựng điểm $\widehat y$ trên hai bản như trong chứng minh của @thm:mpol-matching-polytope. Nếu một tập lẻ $W = A \cup B'$ có lát cắt nhỏ hơn 1 thì theo chứng minh, tập lẻ trong hai tập $A \setminus B$ và $B \setminus A$ vi phạm bất đẳng thức bông hoa của nó.

::: pitfall pit:mpol-terminals (Có các nhãn đúng là chưa đủ)
Trong hình lăng trụ với $1/3$ trên mỗi cạnh, một lát cắt nhỏ nhất giữa hai đỉnh bất kỳ có khả năng thông qua $1$. Vậy đường đi $a, b, c, d, e, f$ với nhãn $1$ trên mỗi cạnh cho số đúng với mỗi cặp. Nhưng nó không phải là cây Gomory-Hu: cạnh $bc$ của nó tách tập $\{a, b\}$ ra, và $u(\delta(\{a, b\})) = 4/3$. Với $T = \{b, c\}$, cạnh này là cạnh lẻ duy nhất, và tập của nó không phải là một lát cắt lẻ nhỏ nhất. Chứng minh cần điều sau: mỗi cạnh của cây cho một lát cắt có khả năng thông qua bằng nhãn của nó.
:::

::: check chk:mpol-separation
1. Trong ví dụ, cho $T = \{0, 5\}$. Những cạnh nào của cây chia $T$ thành hai phần lẻ? Lát cắt nhỏ nhất như thế là gì?
2. Vì sao định lý cần $u \ge 0$?
3. Một cây chỉ có các nhãn ít nhất là 1. Khi đó $x$ có nằm trong đa diện lồi không, nếu các phương trình đúng? Một điểm của đa diện lồi có nhất thiết có một cây với các nhãn ít nhất là 1 không?
4. Giả sử các phương trình của các đỉnh đều đúng. Vì sao một cây cho nhiều nhất $n - 3$ lát cắt lẻ bị vi phạm?
:::
