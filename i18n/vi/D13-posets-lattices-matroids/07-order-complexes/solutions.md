---
title: "Lời giải"
source: content/D13-posets-lattices-matroids/07-order-complexes/solutions.md
source_hash: "3bffdeaf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ocx-opening

1. Sáu đường nối là $\{1\}$ với $\{1, 2\}$, $\{1\}$ với $\{1, 3\}$, $\{2\}$ với $\{1, 2\}$, $\{2\}$ với $\{2, 3\}$, $\{3\}$ với $\{1, 3\}$, và $\{3\}$ với $\{2, 3\}$.
2. Mỗi tập $T$ trong $4$ tập ba phần tử chứa $3$ tập $S$ một phần tử, nên có $12$ cặp như vậy. Có $6 \cdot 2 = 12$ cặp với $\lvert S \rvert = 1$, $\lvert T \rvert = 2$, và $4 \cdot 3 = 12$ cặp với $\lvert S \rvert = 2$, $\lvert T \rvert = 3$. Vậy tổng cộng là $36$.
3. Một tam giác $\{i\} \subset \{i, j\} \subset \{i, j, k\}$ chứa điểm $1$ khi $i = 1$, và có $3 \cdot 2 = 6$ cách chọn $j$ và $k$. Nó chứa điểm $12$ khi $\{i, j\} = \{1, 2\}$: có $2$ cách chọn $i$ và $2$ cách chọn $k$, nên có $4$ tam giác.
:::

::: answer chk:ocx-complexes

1. Lục giác có $\tilde{\chi} = -1$, và hai điểm có $\tilde{\chi} = 1$. Theo @prop:ocx-join, phép treo có $\tilde{\chi} = -(1)(-1) = 1$. Nó có $8$ đỉnh, $6 + 12 = 18$ đoạn thẳng và $12$ tam giác, và $-1 + 8 - 18 + 12 = 1$.
2. Đó chính xác là các nón. Nếu $\Delta = a * \Gamma$ thì $\Delta * \Delta' = a * (\Gamma * \Delta')$. Ngược lại, lấy $\Delta' = \{\varnothing\}$; khi đó $\Delta * \Delta' = \Delta$ phải là một nón.
3. Tam giác tô kín là một nón, nên nó có $\tilde{\chi} = 0$; đoạn thẳng và đỉnh cũng vậy. Vậy hợp có $\tilde{\chi} = 0 + 0 - 0 = 0$.
:::

::: answer chk:ocx-hall

1. Đoạn mở có các ước $2$, $3$, $5$, $6$, $10$, $15$. Các đoạn thẳng nối mỗi số nguyên tố với hai tích là bội của nó, nên chúng tạo thành lục giác $2, 6, 3, 15, 5, 10$.
2. Đoạn mở là xích $1 < 2$, nên $\Delta(0, 3)$ là đoạn thẳng $\{1, 2\}$, với $\tilde{\chi} = -1 + 2 - 1 = 0$. Vậy $\mu(0, 3) = 0$.
3. Đoạn mở gồm ba phân hoạch $12$, $13$, $23$, và hai phân hoạch bất kỳ trong số đó không so sánh được. Vậy $\Delta(\hat{0}, \hat{1})$ là ba điểm, với $\tilde{\chi} = 2$, và @thm:mob-partition-lattice cho $\mu = (-1)^2 \, 2! = 2$.
:::

::: answer chk:ocx-faces

1. Tập sắp thứ tự các mặt gồm $6$ đỉnh và $6$ đoạn thẳng, nên có $12$ phần tử. Mỗi đoạn thẳng phủ hai đỉnh của nó, nên có $12$ quan hệ phủ. Phức thứ tự của nó là một chu trình có $12$ đoạn thẳng.
2. Tập sắp thứ tự các mặt là một phản xích có hai phần tử, và phức thứ tự của nó lại là hai điểm.
3. Phần thực sự có $(1, 0) < (2, 0)$, $(1, 0) < (1, 1)$ và $(0, 1) < (1, 1)$. Phức thứ tự là đường đi $(2, 0)$, $(1, 0)$, $(1, 1)$, $(0, 1)$, với $\tilde{\chi} = 0$. Ở vế phải của @eq:ocx-product, $\Delta(\overline{P})$ là một điểm, với $\tilde{\chi} = 0$, nên tích bằng $0 \cdot (-1) = 0$.
:::

::: answer chk:ocx-dismantling

1. Phần tử $a$ có một phần tử phủ trên duy nhất là $b$, và $e$ có một phần tử phủ trên duy nhất là $d$. Các phần tử $b$ và $d$ có hai phần tử phủ dưới và không có phần tử phủ trên, còn $c$ có hai phần tử phủ trên và không có phần tử phủ dưới. Vậy chỉ có $a$ và $e$ là gỡ được.
2. Đây là lập luận đối ngẫu với lập luận cho trường hợp có phần tử lớn nhất. Bỏ một phần tử tối tiểu của $P \setminus \{\hat{0}\}$; phần tử phủ dưới duy nhất của nó là $\hat{0}$. Phần còn lại vẫn có phần tử nhỏ nhất $\hat{0}$, nên ta lặp lại cho tới khi chỉ còn $\hat{0}$.
3. Các tam giác là các xích ba phần tử: $a < c < e$, $a < d < e$, $a < d < f$, $b < c < e$, $b < d < e$ và $b < d < f$.
:::

::: answer chk:ocx-shellable

1. Không. Các mặt tối đa $N12$ và $S34$ rời nhau. Với $i = 1$, $j = 2$, chỉ số $l < 2$ duy nhất là $l = 1$, và $\lvert N12 \cap S34 \rvert = 0$, chứ không bằng $2$.
2. Các tập hạn chế là $\varnothing$, $\{3\}$, $\{4\}$ và $\{1, 4\}$. Đoạn thẳng cuối cùng là mặt tối đa khép kín duy nhất, và $\tilde{\chi} = (-1)^1 \cdot 1 = -1$, như với một chu trình.
3. Lấy $i = 1$ trong @def:ocx-shellable. Với $j \ge 2$, mỗi đoạn thẳng $F_j$ có chung một đỉnh với một đoạn thẳng $F_l$ đứng trước. Quy nạp theo $j$, các đoạn thẳng $F_1, \dots, F_j$ tạo thành một đồ thị liên thông. Một phức thuần túy có số chiều $1$ không có đỉnh nào nằm ngoài các đoạn thẳng.
:::

::: answer chk:ocx-labels

1. Một điểm giảm không ngặt tại vị trí $1$ có nghĩa là $\lambda_1 \ge \lambda_2$. Điều này đúng với các từ $213$, $312$ và $321$.
2. Nó là xích giảm, vì $2 \ge 2$. Nó không tăng, vì $2 < 2$ sai.
3. Không. Đoạn $[0, 3]$ có một xích tối đại duy nhất, với từ $(1, 1, 1)$, và từ này không tăng ngặt. Vậy $[0, 3]$ không có xích tăng. Đoạn mở $(0, 3)$ là một đoạn thẳng, và $\mu(0, 3) = 0$.
:::

::: answer chk:ocx-lattices

1. Các nhãn là $5$, $2$ và $1$. Thứ nhất, $\hat{0} \vee j_a = j_a$, và phần tử này bằng $24$ chỉ khi $a = 5$. Tiếp theo, $24 \vee 12 = 124$ và $24 \vee 13 = 13|24$. Cuối cùng, $13|24 \vee 12 = \hat{1}$.
2. Ở đây $x \vee \{a\} = x \cup \{a\}$. Với một quan hệ phủ $x \lessdot x \cup \{b\}$, chỉ số $a$ duy nhất với $x \cup \{a\} = x \cup \{b\}$ là $a = b$, nên nhãn là $b$.
3. Các phần tử bất khả quy đối với hội là $1$ và $2$, với $1 < 2$. Chúng không tạo thành một phản xích, nên $\mu(0, 2) = 0$.
:::

::: answer chk:ocx-ranks

1. Mọi xích tối đại của $B_3$ đi qua các hạng $1$ và $2$, nên $\alpha(\{1, 2\}) = 6$. Với $\alpha(\{1\}) = \alpha(\{2\}) = 3$, ta được $\beta(\{1, 2\}) = 6 - 3 - 3 + 1 = 1$.
2. Một xích có một phần tử ở mỗi hạng, nên $\alpha(S) = 1$ với mọi $S$. Khi đó $\beta(\varnothing) = 1$, và $\beta(S) = \sum_{T \subseteq S} (-1)^{\lvert S \setminus T \rvert} = 0$ với $S \ne \varnothing$.
3. Ở đây $\alpha(\varnothing) = 1$, $\alpha(\{1\}) = 6$, $\alpha(\{2\}) = 7$ và $\alpha(\{1, 2\}) = 18$. Vậy $\beta = 1, 5, 6, 6$, với tổng bằng $18$. Tổng quát, $\alpha([n-1]) = \sum_{T} \beta(T)$, và $\alpha([n-1])$ đếm các xích tối đại của $P$.
:::

## Bài tập

::: solution exr:ocx-small

1. Số đếm là $-1 + k - (k - 1) = 0$. Với $k \ge 2$, đường đi là một nón có đỉnh nón là một đỉnh đầu mút, trên đường đi nhận được khi bỏ đỉnh đó, nên @prop:ocx-cone cho $0$; với $k = 1$ nó là một điểm.
2. Số đếm là $-1 + k - k = -1$. Bằng phép dán: chu trình là hợp của một đường đi có $k$ đỉnh và đoạn thẳng nối hai đầu mút của đường đi đó. Chúng gặp nhau tại hai điểm, nên $\tilde{\chi} = 0 + 0 - 1 = -1$.
3. Số đếm là $-1 + 3 - 3 + 1 = 0$. Đơn hình là một nón có đỉnh nón $1$ trên đoạn thẳng $\{2, 3\}$.
:::

::: solution exr:ocx-antichain
Không có hai phần tử nào của $A$ so sánh được, nên các mặt của $\Delta(A)$ là $\varnothing$ và $k$ điểm. Vậy $\tilde{\chi}(\Delta(A)) = k - 1$; với $k = 0$ ta có $\Delta(A) = \{\varnothing\}$, với $\tilde{\chi} = -1$. Nếu $P$ có độ dài $2$ thì phần thực sự của nó không có hai phần tử nào so sánh được, vì hai phần tử như vậy cùng với $\hat{0}$ và $\hat{1}$ sẽ cho một xích có độ dài $3$. Vậy phần thực sự là một phản xích có $k \ge 1$ phần tử, và $\mu(\hat{0}, \hat{1}) = k - 1$.
:::

::: solution exr:ocx-ordinal
Mỗi phần tử của $P$ nhỏ hơn hoặc bằng $z$, và mỗi phần tử của $Q$ lớn hơn hoặc bằng $z$. Vậy $z$ so sánh được với mọi phần tử. Vì $P$ và $Q$ có độ dài ít nhất $1$ nên $z$ nằm trong đoạn mở $(\hat{0}_P, \hat{1}_Q)$. Theo @cor:ocx-cone-point, $\mu(\hat{0}_P, \hat{1}_Q) = 0$. Một xích $0 < 1 < \dots < n$, trong đó $n \ge 2$, là kết quả của phép dán hai xích $0 < 1$ và $1 < \dots < n$, nên $\mu(0, n) = 0$.
:::

::: solution exr:ocx-triangle
Tập sắp thứ tự các mặt gồm $3$ đỉnh, $3$ đoạn thẳng và tam giác, nên có $7$ phần tử. Phức thứ tự của nó có $7$ đỉnh. Các đoạn thẳng của phức này là $6$ cặp gồm một đỉnh nằm trong một đoạn thẳng, $3$ cặp gồm một đỉnh nằm trong tam giác và $3$ cặp gồm một đoạn thẳng nằm trong tam giác, nên có $12$ đoạn thẳng. Các tam giác của phức này là $6$ xích gồm một đỉnh, một đoạn thẳng và tam giác. Vậy $\tilde{\chi} = -1 + 7 - 12 + 6 = 0$, đúng bằng $\tilde{\chi}(\Delta)$.
:::

::: solution exr:ocx-fence
Có. Phần tử $a$ có một phần tử phủ trên duy nhất là $b$; bỏ $a$. Khi đó $b$ có một phần tử phủ dưới duy nhất là $c$; bỏ $b$. Khi đó còn lại $c < d$; bỏ $d$. Phức thứ tự là đường đi $a, b, c, d$, với $\tilde{\chi} = -1 + 4 - 3 = 0$.
:::

::: solution exr:ocx-boundary

1. Theo định lý nhị thức, $\sum_{k=0}^{n} (-1)^{k-1} \binom{n}{k} = -(1 - 1)^n = 0$ với $n \ge 1$. Các mặt của $\partial_n$ là mọi tập con trừ $[n]$, nên $\tilde{\chi}(\partial_n) = 0 - (-1)^{n-1} = (-1)^n$. Phức $\partial_1$ là $\{\varnothing\}$.
2. Cho $F_j = [n] \setminus \{j\}$. Với $v \in F_j$, tập $F_j \setminus \{v\} = [n] \setminus \{j, v\}$ nằm trong $F_l$ khi và chỉ khi $l \in \{j, v\}$. Vậy $R_j = \{1, \dots, j - 1\}$. Với $i < j$, lấy $l = i$: khi đó $\lvert F_i \cap F_j \rvert = n - 2 = \lvert F_j \rvert - 1$. Vậy thứ tự này là một thứ tự bóc vỏ. Chỉ có $F_n$ khép kín, và @prop:ocx-shelling-euler lại cho $(-1)^{n-2} = (-1)^n$.
3. Tập sắp thứ tự các mặt của $\partial_n$ là phần thực sự của $B_n$. Theo @prop:ocx-subdivision và phần 1, $\tilde{\chi}(\Delta(\overline{B_n})) = (-1)^n$, và @thm:ocx-hall biến đẳng thức này thành $\mu_{B_n}(\varnothing, [n]) = (-1)^n$.
:::

::: solution exr:ocx-atoms

1. Nếu $L$ có một phần tử thì $\hat{1} = \hat{0}$ là hội của tập rỗng các nguyên tử. Nếu $L$ có hai phần tử thì $\hat{1}$ là một nguyên tử. Vậy $L$ có ít nhất ba phần tử, và nó có nguyên tử. Với $y \in Q$, có một nguyên tử nằm dưới $y$, nên $\hat{0} < g(y) \le y < \hat{1}$. Nếu $y \le y'$ thì mỗi nguyên tử nằm dưới $y$ cũng nằm dưới $y'$, nên $g(y) \le g(y')$. Các nguyên tử nằm dưới $g(y)$ chính là các nguyên tử nằm dưới $y$, nên $g(g(y)) = g(y)$.
2. Cho $z < y$ trong $Q$. Theo tính tối tiểu của $y$, $g(z) = z$. Vậy $z = g(z) \le g(y)$. Ngoài ra $g(y) < y$. Vậy $g(y)$ là phần tử lớn nhất nằm dưới $y$, và đó là phần tử phủ dưới duy nhất của $y$.
3. Bỏ $y$. Ánh xạ $g$ vẫn ánh xạ phần còn lại vào phần còn lại, vì các giá trị của nó là các điểm bất động và $y$ không phải là điểm bất động. Phần 2 lại đúng trong tập sắp thứ tự nhỏ hơn, nên ta có thể lặp lại cho tới khi chỉ còn các điểm bất động của $g$. Chúng tạo thành $g(Q)$. Hội $a$ của mọi nguyên tử nằm trong $Q$, vì theo giả thiết $a \ne \hat{1}$, và mỗi điểm bất động $y = g(y)$ đều nhỏ hơn hoặc bằng $a$. Một tập sắp thứ tự có phần tử lớn nhất là tháo dỡ được, nên $Q$ tháo dỡ được.
4. Theo @cor:ocx-dismantlable-euler và @thm:ocx-hall, $\mu(\hat{0}, \hat{1}) = \tilde{\chi}(\Delta(Q)) = 0$.
:::

::: solution exr:ocx-chains

1. Phần thực sự của $C_1$ là rỗng, với $\tilde{\chi}(\{\varnothing\}) = -1$. Với $a \ge 2$, phần thực sự của $C_a$ là xích $1 < \dots < a - 1$, và phức thứ tự của xích này là một đơn hình, với $\tilde{\chi} = 0$. Theo @eq:ocx-product, $\tilde{\chi}(\Delta(\overline{P})) = (-1)(-1) = 1$ nếu $a = b = 1$, và bằng $0$ trong trường hợp còn lại.
2. Với $a = b = 1$, $\Delta(\overline{P})$ là hai điểm $(1, 0)$ và $(0, 1)$. Với $a = b = 2$, danh sách $(2, 0)$, $(0, 2)$, $(1, 0)$, $(0, 1)$, $(2, 1)$, $(1, 2)$, $(1, 1)$ thỏa mãn yêu cầu. Ở mỗi bước, phần tử được bỏ có một phần tử phủ dưới duy nhất hoặc một phần tử phủ trên duy nhất trong phần còn lại: $(2, 0)$ chỉ phủ $(1, 0)$, và sau khi bỏ $(2, 0)$ thì $(1, 0)$ chỉ bị phủ bởi $(1, 1)$.
3. Trên một xích, $\mu(0, a) = -1$ khi $a = 1$ và bằng $0$ khi $a \ge 2$. Theo @thm:mob-product, tích có $\mu = 1$ chỉ khi $a = b = 1$, và $\mu = 0$ trong trường hợp còn lại, như trong phần 1.
:::

::: solution exr:ocx-crown
Ánh xạ $a \mapsto b$, $b \mapsto a$, $c \mapsto d$, $d \mapsto c$ bảo toàn thứ tự, vì nó gửi bốn quan hệ $a < c$, $a < d$, $b < c$, $b < d$ lần lượt tới $b < d$, $b < c$, $a < d$, $a < c$. Nó không có điểm bất động. Tập sắp thứ tự $P$ có phần tử lớn nhất $e$, nên nó tháo dỡ được. Một mở rộng $f$ của ánh xạ này có $f(e) \ge f(c) = d$ và $f(e) \ge f(d) = c$, và chỉ có $e$ nằm trên cả $c$ và $d$. Vậy $f(e) = e$, và $e$ là điểm bất động mà @thm:ocx-rival bảo đảm.
:::

::: solution exr:ocx-two-triangles

1. Hai mặt tối đa chỉ có chung đỉnh $3$, theo thứ tự nào cũng vậy. Vậy không có $l$ nào với $\lvert F_l \cap F_2 \rvert = 2$. Phức này có $5$ đỉnh, $6$ đoạn thẳng và $2$ tam giác, và $\tilde{\chi} = -1 + 5 - 6 + 2 = 0$.
2. Ở đây $123 \cap 234 = 23$ có hai phần tử. Với $j = 3$, $123 \cap 345 = \{3\}$ nằm trong $234 \cap 345 = 34$, và tập này có hai phần tử. Vậy thứ tự này là một thứ tự bóc vỏ. Các tập hạn chế là $\varnothing$, $\{4\}$ và $\{5\}$. Không có mặt tối đa nào khép kín, và $\tilde{\chi} = 0$; đếm trực tiếp, $-1 + 5 - 7 + 3 = 0$.
3. Lấy $i = 1$ trong @def:ocx-shellable: với $j \ge 2$, mỗi $F_j$ có chung $d$ đỉnh với một $F_l$ nào đó, $l < j$. Quy nạp theo $j$, mỗi $F_j$ được nối với $F_1$ bởi một danh sách như vậy, và hai danh sách đi qua $F_1$ nối hai mặt tối đa bất kỳ.
:::

::: solution exr:ocx-boolean

1. Một xích tối đại của $[S, T]$ thêm các phần tử của $T \setminus S$ theo một thứ tự nào đó, và từ của nó là danh sách các giá trị của chúng qua $\sigma$. Các xích khác nhau có các từ khác nhau. Từ tăng liệt kê các giá trị theo thứ tự tăng, và đó là từ tăng duy nhất. Nó đứng đầu một cách ngặt: một từ khác có một chữ cái lớn hơn tại vị trí đầu tiên mà ở đó hai từ khác nhau.
2. Các từ của $B_n$ là các cách sắp xếp của $1, \dots, n$, nên một từ giảm là $n, n-1, \dots, 1$. Xích giảm thêm $\sigma^{-1}(n)$, rồi $\sigma^{-1}(n - 1)$, và cứ thế tiếp tục.
3. Với $S \subsetneq T$, đoạn $[S, T]$ là một bản sao của $B_k$ với $k = \lvert T \setminus S \rvert$, với một cách gán nhãn cùng loại. Nó có một xích giảm duy nhất, nên $\mu(S, T) = (-1)^k$ theo @thm:ocx-labelling.
:::

::: solution exr:ocx-divisors

1. Các phần tử bất khả quy đối với hội là các lũy thừa nguyên tố $p_i^c$ với $1 \le c \le e_i$. Liệt kê chúng theo độ lớn; nếu $p^c$ chia hết $p^{c'}$ thì $p^c$ nhỏ hơn, nên danh sách này thỏa mãn yêu cầu. Trong một quan hệ phủ $d \lessdot dp$, phần tử mới duy nhất của $\varphi(dp) \setminus \varphi(d)$ là $p^{c}$, trong đó $p^{c-1}$ là lũy thừa lớn nhất của $p$ chia hết $d$. Nhãn là chỉ số của $p^c$.
2. Tập sắp thứ tự $\operatorname{Irr}(D_n)$ là một phản xích khi và chỉ khi mọi $e_i = 1$. Vậy $\mu(1, n) = (-1)^k$ nếu $n$ không có ước chính phương, và bằng $0$ trong trường hợp còn lại, như trong @thm:mob-divisor.
3. Danh sách là $2, 3, 4$, với các chỉ số $1, 2, 3$. Các xích $1, 2, 4, 12$ và $1, 2, 6, 12$ và $1, 3, 6, 12$ lần lượt có các từ $(1, 3, 2)$, $(1, 2, 3)$ và $(2, 1, 3)$. Không xích nào trong số đó là xích giảm, và $\mu(1, 12) = 0$.
:::

::: solution exr:ocx-partitions-compute

1. Hàm `FallingPartitions` của chương trình đếm các xích giảm của $\Pi_n$:

```go file=examples/D13/ordercomplex/labels.go region=partitions
// FallingPartitions returns the number of falling chains of the partition lattice of {1, ..., n}, for the labels
// of SemimodularLabels with the join-irreducible elements in the order of IrrExtension.
func FallingPartitions(n int) int {
    l, _ := lattice.Partitions(n)
    p := FromLattice(l)
    lab := SemimodularLabels(l, IrrExtension(l))
    return p.CountFalling(l.Bottom(), l.Top(), lab)
}
```

Với $n = 2, \dots, 6$ hàm này trả về $1, 2, 6, 24, 120$. Trên máy thử của chúng tôi, toàn bộ phép thử của gói chạy chưa tới một giây.

2. Dàn $\Pi_n$ là nửa môđula có hạng $n - 1$ (@prop:dml-partitions). Theo @thm:ocx-lattices, số xích giảm là $(-1)^{n-1} \mu(\hat{0}, \hat{1})$, và theo @thm:mob-partition-lattice số này bằng $(n-1)!$. Vậy số đếm không phụ thuộc vào thứ tự của danh sách.
3. Với danh sách $12$, $13$, $23$, xích đi qua $12$ có từ $(1, 2)$, vì $12 \vee 13 = \hat{1}$. Các xích đi qua $13$ và $23$ lần lượt có các từ $(2, 1)$ và $(3, 1)$, vì $13 \vee 12 = 23 \vee 12 = \hat{1}$. Hai xích này là xích giảm.
:::

::: solution exr:ocx-fano

1. Một mặt phẳng chứa ba đường thẳng. Một đường thẳng qua $0$ nằm trong ba mặt phẳng: các mặt phẳng chứa nó tương ứng với các đường thẳng của không gian thương $\mathbb{F}_2^3 / \text{đường thẳng} \cong \mathbb{F}_2^2$, và không gian này có ba đường thẳng.
2. Mỗi đoạn thẳng nối một đường thẳng với một mặt phẳng, nên một chu trình đi xen kẽ giữa các đường thẳng và các mặt phẳng và có một số chẵn đoạn thẳng. Một chu trình có bốn đoạn thẳng sẽ cho hai đường thẳng nằm trong hai mặt phẳng khác nhau. Nhưng hai đường thẳng khác nhau sinh ra đúng một mặt phẳng. Vậy mỗi chu trình có ít nhất sáu đoạn thẳng. Các đường thẳng sinh bởi $e_1$, $e_2$, $e_3$ và các mặt phẳng $\langle e_1, e_2 \rangle$, $\langle e_2, e_3 \rangle$, $\langle e_1, e_3 \rangle$ cho một chu trình có sáu đoạn thẳng.
3. Hai đường thẳng bất kỳ nằm trong một mặt phẳng chung, và mỗi mặt phẳng chứa một đường thẳng, nên $G$ liên thông. Cố định một cây khung có $13$ đoạn thẳng. Mỗi đoạn thẳng trong $21 - 13 = 8$ đoạn thẳng còn lại khép kín một chu trình cùng với cây. Vậy $-\tilde{\chi}(G) = 21 - 14 + 1 = 8$, và theo @thm:ocx-hall, $\mu = \tilde{\chi}(G) = -8$.
:::

::: solution exr:ocx-beta-boolean

1. Một xích có các hạng $s_1 < \dots < s_k$ chọn một tập $s_1$ phần tử, rồi thêm $s_2 - s_1$ phần tử, cứ thế tiếp tục, và còn lại $n - s_k$ phần tử cuối cùng. Đây là hệ số đa thức.
2. Theo @ex:ocx-boolean-labels, cách gán nhãn này là một cách gán nhãn EL, và các từ của các xích tối đại là các hoán vị của $[n]$, mỗi hoán vị xuất hiện một lần. Các chữ cái của một từ phân biệt, nên các điểm giảm không ngặt của nó chính là các điểm giảm của nó. Phần 2 của @prop:ocx-rank-selection cho khẳng định cần chứng minh.
3. Ở đây $\alpha(\{2\}) = \binom{4}{2} = 6$ và $\alpha(\varnothing) = 1$, nên $\beta(\{2\}) = 5$. Các hoán vị có tập điểm giảm $\{2\}$ là $1324$, $1423$, $2314$, $2413$ và $3412$.
:::

::: solution exr:ocx-closure

1. Với mỗi $y$, các phần tử $y \le f(y) \le f^2(y) \le \dots$ tạo thành một xích trong $Q$, nên chúng không đổi kể từ một chỗ nào đó trở đi. Với $N = \lvert Q \rvert$, điều này đúng đồng thời cho mọi $y$, và khi đó $f(f^N(y)) = f^N(y)$. Vậy $f^N(f^N(y)) = f^N(y)$, và $f^N(Q) \subseteq \operatorname{Fix}(f)$. Một điểm bất động $y$ bằng $f^N(y)$. Hợp của các ánh xạ bảo toàn thứ tự là bảo toàn thứ tự, và $f^N(y) \ge y$ suy ra từ xích ở trên.
2. Cho $z > y$. Theo tính tối đại của $y$, $g(z) = z$, nên $z = g(z) \ge g(y)$. Ngoài ra $g(y) > y$. Vậy $g(y)$ là phần tử nhỏ nhất nằm trên $y$, và đó là phần tử phủ trên duy nhất của $y$.
3. Bỏ $y$. Giá trị $g(y)$ của nó vẫn còn, và các giá trị của $g$ là các điểm bất động, nên $g$ ánh xạ phần còn lại vào phần còn lại. Lặp lại cho tới khi chỉ còn $\operatorname{Fix}(f)$; @prop:ocx-irreducible giữ nguyên $\tilde{\chi}$ ở mỗi bước. Nếu $Q$ khác rỗng thì một phần tử tối đại $m$ có $f(m) \ge m$, nên $f(m) = m$. Vậy $\operatorname{Fix}(f)$ rỗng chỉ khi $Q$ rỗng.
4. Với $y \in Q$, ta có $x \vee y \ne \hat{1}$ và $x \vee y \ge x > \hat{0}$, nên $f$ ánh xạ $Q$ vào $Q$. Ánh xạ này bảo toàn thứ tự và thỏa mãn $f(y) \ge y$. Các điểm bất động của nó là các $y \in Q$ với $y \ge x$, và chúng có phần tử nhỏ nhất $x$. Vậy $\operatorname{Fix}(f)$ tháo dỡ được, $\tilde{\chi}(\Delta(Q)) = 0$ theo phần 3 và @cor:ocx-dismantlable-euler, và $\mu(\hat{0}, \hat{1}) = 0$ theo @thm:ocx-hall.
:::

::: solution exr:ocx-lean
Các mặt là $\varnothing$, ba tập một phần tử và ba tập hai phần tử. Tổng của $(-1)^{\lvert s \rvert}$ là $1 - 3 + 3 = 1$, nên đặc trưng Euler rút gọn bằng $-1$. Mọi tập đều hữu hạn và nhỏ, nên `decide` có thể kiểm tra đẳng thức bằng cách tính giá trị.

```lean
import Mathlib

/-- The faces of the boundary of a triangle: the subsets of `Fin 3` with at most two elements. -/
def boundaryFaces : Finset (Finset (Fin 3)) :=
  Finset.univ.filter (fun s => s.card ≤ 2)

/-- The reduced Euler characteristic: a face with `k` elements adds `(-1) ^ (k - 1)`. -/
def redEuler (faces : Finset (Finset (Fin 3))) : ℤ :=
  -(∑ s ∈ faces, (-1 : ℤ) ^ s.card)

theorem redEuler_boundaryFaces : redEuler boundaryFaces = -1 := by
  decide
```
:::
