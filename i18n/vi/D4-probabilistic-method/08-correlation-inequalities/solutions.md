---
title: Lời giải
source: content/D4-probabilistic-method/08-correlation-inequalities/solutions.md
source_hash: "d5ab973a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:corr-opening
1. Có. Một tập lớn hơn chứa ít nhất những điểm như vậy trong ba điểm $1, 2, 3$. Các tập không chứa $4$ tạo thành một tập dưới, vì một tập con của một tập không chứa $4$ cũng không chứa $4$.
2. Cho $n = 2$, $\mathcal{U} = \{S : 1 \in S\}$ và $\mathcal{D} = \{S : 2 \notin S\}$. Khi đó $\mathcal{U} \cap \mathcal{D} = \{\{1\}\}$. Họ này không là tập trên, vì nó không chứa $[2]$, và không là tập dưới, vì nó không chứa $\emptyset$.
3. Biến cố $A$ tăng và $B$ giảm. Ta có $\mathbb{P}_p(A) = 1 - (1 - p)^3$, $\mathbb{P}_p(B) = 1 - p$ và $\mathbb{P}_p(A \cap B) = (1 - p)\big(1 - (1 - p)^2\big)$. Khoảng chênh bằng $(1 - p)\big((1 - p)^3 - (1 - p)^2\big) = -p (1 - p)^3 \le 0$, nên chúng tương quan âm, và tương quan âm thực sự khi $0 < p < 1$.
:::

::: answer chk:corr-harris
1. Ở hai đẳng thức $\mu_p(S) = (1 - q) \, \mu_{p'}(S)$ và $\mu_p(S \cup \{n\}) = q \, \mu_{p'}(S)$. Cả hai nửa của hình lập phương mang cùng một độ đo $\mu_{p'}$. Vì vậy giả thiết quy nạp áp dụng được cho mỗi nửa, và các bất đẳng thức $a_0 \le a_1$, $b_0 \le b_1$ so sánh các trung bình theo cùng một độ đo.
2. Ta có $|\mathcal{A}| = |\mathcal{B}| = 2$ và $\mathcal{A} \cap \mathcal{B} = \{[2]\}$, nên $4 \cdot 1 \ge 2 \cdot 2$. Đây là một đẳng thức: hai biến cố phụ thuộc vào những điểm khác nhau, và chúng độc lập theo độ đo đều.
3. Tính liên thông là tính chất tăng và “không có tam giác” là tính chất giảm, nên theo @prop:corr-decreasing chúng tương quan âm.
:::

::: answer chk:corr-four-functions
1. Ta có $\mathcal{A} \vee \mathcal{B} = \mathcal{B}$, và $\mathcal{A} \wedge \mathcal{B} = \{\emptyset\}$ nếu $\mathcal{B}$ khác rỗng. Khi đó @eq:corr-daykin trở thành $|\mathcal{B}| \le |\mathcal{B}|$, một đẳng thức.
2. Giả thiết cuối cùng: $\alpha_1 \beta_1 = 1 > 0 = \gamma_1 \delta_1$. Ba giả thiết còn lại đúng, vì $\gamma_0 \delta_0 = \gamma_1 \delta_0 = 2$. Kết luận $(1 + 1)(1 + 1) \le (1 + 1)(2 + 0)$ đúng với dấu bằng, nên bổ đề chỉ cho một điều kiện đủ.
3. Có. Đặt $a = |S \cap T|$, $s = |S|$ và $t = |T|$, khi đó $|S \cup T| = s + t - a$. Ta có $(s + t - a)^2 + a^2 - s^2 - t^2 = 2 (s - a)(t - a) \ge 0$, và đây chính là @eq:corr-lsm sau khi lấy lôgarit cơ số $2$.
:::

::: answer chk:corr-fkg
1. Độ đo đều trên $\mathcal{P}([2])$ là $\mu_p$ với $p = (1/2, 1/2)$, nên nó log-siêu môđula. Độ đo đều trên $\{1\}$ và $\{2\}$ thì không: $\mu(\{1\}) \, \mu(\{2\}) = 1/4$, nhưng $\mu([2]) \, \mu(\emptyset) = 0$.
2. Nhân hai bất đẳng thức $a \le b$ và $c \le d$ chỉ cho $ac \le bd$ với các số lớn hơn hoặc bằng $0$. Chẳng hạn nhân $-2 \le 1$ với chính nó cho $4 \le 1$, điều này sai.
3. Biến cố $2 \in S$ có trọng số $1 + 2 + 2 + 4 = 9$, biến cố $1 \notin S$ có trọng số $1 + 1 + 1 + 2 = 5$, và cả hai cùng xảy ra có trọng số $1 + 2 = 3$. Vậy $\mu(\text{cả hai}) = 3/13 = 39/169 < 45/169$, và chúng tương quan âm, đúng như @thm:corr-fkg áp dụng cho $f$ và $-g$ khẳng định.
:::

::: answer chk:corr-random-graphs
1. Tương quan âm. Tính liên thông là tính chất tăng, còn tính phẳng là tính chất giảm, vì một đồ thị con của một đồ thị phẳng là phẳng. Áp dụng @prop:corr-decreasing.
2. Hai tập có kích thước ít nhất $3$ trong $[4]$ có ít nhất $3 + 3 - 4 = 2$ điểm chung. Họ này có $5$ tập, còn một họ giao nhau tối đại có $2^3 = 8$ tập, nên họ này không tối đại. Chẳng hạn $\{1, 2\}$ giao với mọi tập của họ.
3. Có. Ta có $\mu(S) \, \mu(T) = 1/16$, nhưng $\mu(S \cup T) \, \mu(S \cap T) = \mu([3]) \, \mu(\{1\}) = 0$.
:::

::: answer chk:corr-bk
1. Ta luôn có $\mathcal{A} \square \mathcal{D} \subseteq \mathcal{A} \cap \mathcal{D}$. Cho $S \in \mathcal{A} \cap \mathcal{D}$, $K = S$ và $L = [n] \setminus S$. Một tập $T$ với $T \cap K = S \cap K$ chứa $S$, nên $T \in \mathcal{A}$. Một tập $T$ với $T \cap L = S \cap L = \emptyset$ nằm trong $S$, nên $T \in \mathcal{D}$.
2. Tập $S$ phải chứa các tập rời nhau $K \ni 1$ và $L \ni 2$, nên $\mathcal{A} \square \mathcal{B} = \{S : 1, 2 \in S\} = \mathcal{A} \cap \mathcal{B}$. Cả hai vế của @eq:corr-bk đều bằng $p_1 p_2$.
3. Đúng với $\mathcal{A} = \emptyset$ và $\mathcal{A} = \mathcal{P}([n])$, và chỉ với hai họ này. Với họ thứ hai, lấy $K = L = \emptyset$. Trong các trường hợp khác, $\emptyset \notin \mathcal{A} \ne \emptyset$. Cho $S$ là một tập tối tiểu của $\mathcal{A}$. Hai tập rời nhau của $\mathcal{A}$ nằm trong $S$ sẽ đều bằng $S$, mà $S \ne \emptyset$, nên $S \notin \mathcal{A} \square \mathcal{A}$.
:::

::: answer chk:corr-limits
1. Các cây chứa $ac$ là $6 - 2 = 4$ trong số các tập $\{ac, x, y\}$, nên $\mathbb{P}(ac \in T) = 1/2$. Khi có $ab$ và $ac$, cạnh thứ ba là $cd$ hoặc $da$, nên xác suất đồng thời bằng $2/8 = 1/4 < 5/16$.
2. Ba cặp cạnh rời nhau $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$, với $1/3 > 1/9$. Hai cạnh có chung một đỉnh có xác suất đồng thời bằng $0$.
3. Hai cây phân biệt $S, T$ cho $\mu(S) \, \mu(T) = 1/64$. Hợp $S \cup T$ có ít nhất $4$ cạnh, nên nó không phải là cây, và $\mu(S \cup T) = 0$.
:::

## Bài tập

::: solution exr:corr-list-upsets
Có sáu tập trên: $\emptyset$, $\{[2]\}$, $\{\{1\}, [2]\}$, $\{\{2\}, [2]\}$, $\{\{1\}, \{2\}, [2]\}$ và $\mathcal{P}([2])$. Chỉ có $\emptyset$ và $\mathcal{P}([2])$ cũng là tập dưới. Một tập dưới khác rỗng chứa $\emptyset$, và một tập trên chứa $\emptyset$ thì chứa mọi tập.
:::

::: solution exr:corr-harris-g3
Ta có $\mathbb{P}_p(A) = 1 - (1 - p)^3$ và $\mathbb{P}_p(B) = 3p^2 (1 - p) + p^3 = 3p^2 - 2p^3$. Vì $B \subseteq A$ nên $\mathbb{P}_p(A \cap B) = \mathbb{P}_p(B)$. Khoảng chênh bằng $\mathbb{P}_p(B) \big(1 - \mathbb{P}_p(A)\big) = (3p^2 - 2p^3)(1 - p)^3 \ge 0$. Nó bằng $0$ khi và chỉ khi $p = 0$ hoặc $p = 1$.
:::

::: solution exr:corr-daykin-check
Các hợp là $\{1\}$ và $[2]$, và các giao là $\{1\}$, $\emptyset$ và $\{2\}$. Vậy $|\mathcal{A}| \, |\mathcal{B}| = 4 \le 2 \cdot 3 = 6$. Với $\mathcal{A} = \mathcal{B} = \{S\}$, cả hai vế đều bằng $1$.
:::

::: solution exr:corr-tree-edges
Mỗi cây có $3$ trong $6$ cạnh, và các phép đối xứng của $K_4$ biến mỗi cạnh thành mọi cạnh khác. Vậy $\mathbb{P}(e \in T) = 1/2$. Cho $e = 12$. Với $f = 13$, cạnh thứ ba là một trong các cạnh $14$, $24$, $34$, vì $23$ khép kín một tam giác, nên xác suất bằng $3/16 < 1/4$. Với $f = 34$, mỗi cạnh trong $4$ cạnh còn lại đều nối hai cạnh này, nên xác suất bằng $4/16 = 1/4$, một đẳng thức trong @eq:corr-spanning-tree.
:::

::: solution exr:corr-conditioning
Theo @prop:corr-decreasing, ta có $\mathbb{P}_p(Q \cap R) \le \mathbb{P}_p(Q) \, \mathbb{P}_p(R)$. Chia cho $\mathbb{P}_p(R)$. Tính liên thông là tính chất tăng, còn tính phẳng là tính chất giảm. Với $p < 1$, đồ thị rỗng cho $\mathbb{P}_p(\text{phẳng}) > 0$. Vậy $\mathbb{P}_p(\text{liên thông} \mid \text{phẳng}) \le \mathbb{P}_p(\text{liên thông})$.
:::

::: solution exr:corr-product-mixed
Cho $n = 1$, $p_1 = 1/2$, $k = 2$, $\mathcal{U}_1 = \mathcal{U}_2 = \{\{1\}\}$ và $l = 1$, $\mathcal{D}_1 = \mathcal{P}([1])$. Vế trái bằng $1/2$, còn tích bằng $1/4$. Giao của các tập trên là một tập trên, và giao của các tập dưới là một tập dưới. Vì vậy @prop:corr-decreasing cho $\bigcap_i \mathcal{U}_i$ và $\bigcap_j \mathcal{D}_j$ cho cận đúng.
:::

::: solution exr:corr-daykin-downsets
Nếu $S \in \mathcal{A}$ và $T \in \mathcal{B}$ thì $S \cap T$ nằm trong $S$ và trong $T$, nên nó thuộc cả hai tập dưới. Ngược lại, mỗi $S \in \mathcal{A} \cap \mathcal{B}$ bằng $S \cap S$. Vậy $\mathcal{A} \wedge \mathcal{B} = \mathcal{A} \cap \mathcal{B}$. Khi đó @eq:corr-daykin và $|\mathcal{A} \vee \mathcal{B}| \le 2^n$ cho cận cần tìm, chính là @eq:corr-kleitman.
:::

::: solution exr:corr-product-lsm
Đặt $\psi = \mu / \mu(\emptyset)$. Với $S$ và $T$ rời nhau, đẳng thức trở thành $\psi(S) \, \psi(T) = \psi(S \cup T)$. Bằng quy nạp theo $|S|$, ta có $\psi(S) = \prod_{i \in S} r_i$ với $r_i = \psi(\{i\}) > 0$. Đặt $p_i = r_i/(1 + r_i)$, một số thuộc $(0, 1)$. Tổng khối lượng là $1 = \mu(\emptyset) \prod_i (1 + r_i)$, nên $\mu(\emptyset) = \prod_i (1 - p_i)$. Khi đó $\mu(S) = \prod_{i \in S} p_i \prod_{i \notin S} (1 - p_i)$.
:::

::: solution exr:corr-holley-monotone
Cả hai vế của @eq:corr-holley là tích theo các điểm $i$. Nếu $i$ thuộc cả $S$ và $T$ hoặc không thuộc tập nào, hai thừa số bằng nhau. Nếu $i \in T \setminus S$, cả hai thừa số đều bằng $(1 - p_i) \, q_i$. Nếu $i \in S \setminus T$, thừa số bên trái là $p_i (1 - q_i)$ và thừa số bên phải là $(1 - p_i) \, q_i$, và bất đẳng thức $p_i (1 - q_i) \le (1 - p_i) \, q_i$ tương đương với $p_i \le q_i$. Mọi thừa số đều lớn hơn hoặc bằng $0$, nên tích của các bất đẳng thức chính là @eq:corr-holley. Sau đó áp dụng @thm:corr-holley.
:::

::: solution exr:corr-bk-example
Cả hai họ đều là tập trên. Một tập thuộc $\mathcal{A} \square \mathcal{B}$ khi nó chứa $x \in \{1, 2\}$ và $y \in \{2, 3\}$ với $x \ne y$. Vậy $\mathcal{A} \square \mathcal{B}$ là họ các tập có ít nhất $2$ phần tử, với $\mu_p = 3p^2 - 2p^3$. Tiếp theo, $\mu_p(\mathcal{A}) \, \mu_p(\mathcal{B}) = (2p - p^2)^2$, và $\mathcal{A} \cap \mathcal{B}$ là họ các tập chứa $2$ hoặc chứa cả $1$ và $3$, với $\mu_p = p + (1 - p) \, p^2$. Các hiệu là $(2p - p^2)^2 - (3p^2 - 2p^3) = p^2 (1 - p)^2$ và $p + (1 - p) \, p^2 - (2p - p^2)^2 = p (1 - p)^3$. Vậy $\mu_p(\mathcal{A} \square \mathcal{B}) \le \mu_p(\mathcal{A}) \, \mu_p(\mathcal{B}) \le \mu_p(\mathcal{A} \cap \mathcal{B})$, đúng như @thm:corr-bk và @thm:corr-harris khẳng định.
:::

::: solution exr:corr-compute
Bài kiểm thử `TestComputeScan` trong `examples/D4/correlation/correlation_test.go` thực hiện tính toán này với bộ sinh `rand.NewPCG(13, 14)`. Mỗi hàm ngẫu nhiên là tổng của ba tập trên từ @alg:corr-random-upset với các trọng số phân phối đều trên $[0, 1)$. Mỗi $p_i$ bằng $0$ hoặc $1$, mỗi trường hợp với xác suất $1/10$, và trong các trường hợp còn lại thì phân phối đều trên $[0, 1)$. Bài kiểm thử kiểm tra rằng mỗi hàm là hàm tăng và mỗi khoảng chênh ít nhất là $-10^{-12}$. Kết quả như sau.

| $n$ | khoảng chênh nhỏ nhất | khoảng chênh lớn nhất | số khoảng chênh cách $0$ không quá $10^{-12}$ |
| --- | --- | --- | --- |
| 2 | $-2.2 \cdot 10^{-16}$ | 0.4603 | 36 |
| 4 | $-1.1 \cdot 10^{-16}$ | 0.3746 | 17 |
| 6 | $-3.3 \cdot 10^{-16}$ | 0.1712 | 24 |
| 8 | $-1.1 \cdot 10^{-16}$ | 0.2920 | 23 |
| 10 | $-2.2 \cdot 10^{-16}$ | 0.1825 | 29 |
| 12 | $-7.8 \cdot 10^{-16}$ | 0.0799 | 35 |

Các giá trị lẻ của $n$ cho kết quả tương tự. Các giá trị âm là sai số làm tròn của những khoảng chênh bằng $0$. Sau đó, với mỗi $n$ từ $1$ đến $6$, bài kiểm thử rút $100$ độ đo ngẫu nhiên từ `RandomIsing`, là các độ đo log-siêu môđula, cùng hai họ ngẫu nhiên. Nó kiểm tra giả thiết của @thm:corr-four-functions với $\alpha = \beta = \gamma = \delta = \mu$ và kết luận $\mu(\mathcal{A}) \, \mu(\mathcal{B}) \le \mu(\mathcal{A} \vee \mathcal{B}) \, \mu(\mathcal{A} \wedge \mathcal{B})$, và cả $600$ trường hợp đều đạt.
:::

::: solution exr:corr-lean
Mathlib phát biểu dạng đếm của @thm:corr-harris cho các tập dưới là `IsLowerSet.le_card_inter_finset`, với `2 ^ Fintype.card (Fin n)` thay cho $2^n$. Chiến thuật `simpa` viết lại `Fintype.card (Fin n)` thành `n`.

```lean
import Mathlib.Combinatorics.SetFamily.HarrisKleitman

open Finset

example (n : ℕ) (𝒜 ℬ : Finset (Finset (Fin n)))
    (h𝒜 : IsLowerSet (𝒜 : Set (Finset (Fin n))))
    (hℬ : IsLowerSet (ℬ : Set (Finset (Fin n)))) :
    #𝒜 * #ℬ ≤ 2 ^ n * #(𝒜 ∩ ℬ) := by
  simpa using h𝒜.le_card_inter_finset hℬ
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: hint exr:corr-harris-chains
Với $n = 1$ và phân phối $\nu$ của $X_1$, ta có $\mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g] = \frac12 \sum_{x, y} \nu(x) \, \nu(y) \big(f(x) - f(y)\big)\big(g(x) - g(y)\big)$, và mỗi số hạng đều lớn hơn hoặc bằng $0$. Ở bước quy nạp, cố định $X_n = x$, áp dụng giả thiết quy nạp cho $f(\cdot, x)$ và $g(\cdot, x)$, rồi dùng trường hợp $n = 1$ cho các trung bình $F(x) = \mathbb{E}[f(X_1, \dots, X_{n-1}, x)]$ và $G(x)$, là các hàm tăng theo $x$.
:::

::: hint exr:corr-four-sublattice
Mở rộng bốn hàm bằng $0$ bên ngoài $\mathcal{L}$. Nếu $S \notin \mathcal{L}$ hoặc $T \notin \mathcal{L}$ thì vế trái của @eq:corr-four-hyp bằng $0$. Nếu không thì $S \cup T$ và $S \cap T$ thuộc $\mathcal{L}$. Với FKG, mở rộng $\mu$ bằng $0$ và mở rộng một hàm tăng $f$ thành $\tilde f(S) = \max\{f(T) : T \in \mathcal{L}, \, T \subseteq S\}$, hoặc thành giá trị nhỏ nhất của $f$ nếu không có $T$ như vậy. Khi đó $\tilde f$ tăng và trùng với $f$ trên $\mathcal{L}$.
:::

::: hint exr:corr-holley-to-fkg
Giả thiết @eq:corr-holley suy ra từ @eq:corr-lsm và $0 \le g(T) \le g(S \cup T)$. Kết luận cho $f$ trở thành $\mathbb{E}[f] \le \mathbb{E}[fg] / \mathbb{E}[g]$. Với một hàm tăng $g$ tổng quát, áp dụng điều này cho $g + c$ với $c$ lớn, và với $f, g$ giảm thì áp dụng cho $-f$ và $-g$.
:::

::: hint exr:corr-kleitman-sharp
Đáp số là $2^n - 1$. Không họ giao nhau nào chứa $\emptyset$. Các họ $\{S : i \in S\}$, $n$ họ, với một họ được lặp lại $k - n$ lần, phủ mọi tập khác rỗng.
:::

::: hint exr:corr-fkg-paper
Định lý Birkhoff biến dàn thành họ các tập dưới của tập sắp thứ tự bộ phận gồm các phần tử bất khả quy đối với hợp, biến hợp thành phép hợp và giao thành phép giao. Một độ đo log-siêu môđula và các hàm tăng trên dàn trở thành các đối tượng cùng loại trên họ tập hợp này.
:::

::: hint exr:corr-ahlswede-paper
Đặt $\mathcal{B} = \{[n] \setminus T : T \in \mathcal{A}\}$, khi đó $|\mathcal{B}| = |\mathcal{A}|$. Ta có $S \cap ([n] \setminus T) = S \setminus T$, nên $\mathcal{A} \wedge \mathcal{B} = \mathcal{A} - \mathcal{A}$. Phần bù của $S \cup ([n] \setminus T)$ là $T \setminus S$, nên $|\mathcal{A} \vee \mathcal{B}| = |\mathcal{A} - \mathcal{A}|$. Áp dụng @cor:corr-daykin.
:::
