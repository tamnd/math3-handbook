---
title: Lời giải
source: content/N3-real-analysis/04-compactness/solutions.md
source_hash: "504572a4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cpt-covers
1. Các khoảng $(-1, n)$ với $n \ge 1$ phủ $[0, \infty)$, và hữu hạn khoảng trong số đó có hợp là $(-1, N)$, tập này không chứa $N$. Các khoảng $(1/n, 1)$ với $n \ge 2$ phủ $(0, 1)$, và hữu hạn khoảng trong số đó có hợp là $(1/N, 1)$, tập này không chứa $1/(2N)$.
2. Tập $L$ đóng theo @prop:cpt-closed-bounded, nên $K \cap L$ là một tập đóng của $X$ nằm trong tập compact $K$. Theo @prop:cpt-closed-subset, nó compact.
3. Không. Các điểm $1/n$ tiến tới $0$, điểm này không thuộc tập, nên tập không đóng và không compact theo @prop:cpt-closed-bounded. Điểm $1$ đã thuộc tập, dưới dạng $1/1$. Khi thêm điểm $0$, tập trở thành compact. Một phủ mở có một phần tử $U$ chứa $0$ và một phần tử $V$ chứa $1$. Khi đó $U$ chứa $1/n$ với mọi $n$ lớn, và $V$ chứa $1 + 1/n$ với mọi $n$ lớn. Hữu hạn phần tử nữa phủ các điểm còn lại.
:::

::: answer chk:cpt-sequential
1. Dãy $x_n = n$ không có dãy con hội tụ, vì các số hạng của một dãy con đôi một cách nhau ít nhất $1$. Một dãy trong $\mathbb{Z}$ chỉ hội tụ khi nó là dãy hằng kể từ một chỉ số nào đó trở đi. Vậy một dãy trong $\mathbb{Z}$ có một dãy con hội tụ khi và chỉ khi nó nhận một giá trị nào đó vô hạn lần.
2. Các số hạng nằm trên đường tròn đơn vị, là một tập đóng và bị chặn trong $\mathbb{R}^2$. Theo @prop:cpt-rm-sequential, một dãy con nào đó hội tụ về một điểm của đường tròn. Giới hạn nằm trên đường tròn vì đường tròn đóng (@thm:mtop-closed-sequential).
3. Một dãy con hội tụ là một dãy Cauchy, nên hai số hạng của nó với chỉ số lớn cách nhau một khoảng nhỏ hơn $\delta$. Các số hạng của dãy đôi một cách nhau ít nhất $\delta$, nên điều này không thể xảy ra.
:::

::: answer chk:cpt-totally-bounded
1. Đối với $d_\infty$, hình cầu $B(s, \tfrac14)$ là một hình vuông mở cạnh $\tfrac12$. Trong mỗi tọa độ, các khoảng mở độ dài $\tfrac12$ quanh $0.2$, $0.5$ và $0.8$ phủ $[0, 1]$. Vậy $9$ điểm $(a, b)$ với $a, b \in \{0.2, 0.5, 0.8\}$ tạo thành một $\tfrac14$-lưới. Ít điểm hơn thì không đủ: $9$ điểm $(i/2, j/2)$ với $i, j \in \{0, 1, 2\}$ đôi một cách nhau ít nhất $\tfrac12$, nên không hình cầu bán kính $\tfrac14$ nào chứa hai điểm trong số đó. Vậy $N([0, 1]^2, \tfrac14) = 9$.
2. Cho $A$ hoàn toàn bị chặn và $\varepsilon > 0$. Lấy một $(\varepsilon/2)$-lưới hữu hạn $S$ của $A$. Mỗi điểm $y$ của bao đóng của $A$ có một điểm $a \in A$ với $d(y, a) < \varepsilon/2$, và $a$ có một điểm $s \in S$ với $d(a, s) < \varepsilon/2$. Vậy $d(y, s) < \varepsilon$, và $S$ là một $\varepsilon$-lưới hữu hạn của bao đóng.
3. Ánh xạ $n \mapsto 2^{-n}$ là một phép đẳng cự từ không gian này lên tập các lũy thừa $2^k$, $k \in \mathbb{Z}$, của $\mathbb{R}$. Với $n = -k$ và $k \ge 1$ ta có $d(n, 0) = 2^k - 1$, nên không gian không bị chặn và không hoàn toàn bị chặn. Phần $\{ n \ge 0 \}$ hoàn toàn bị chặn, vì ảnh của nó nằm trong $[0, 1]$.
:::

::: answer chk:cpt-equivalence
1. Chứng minh giả thiết rằng $\mathbb{R}$ compact, và giả thiết này không đúng. Với $x_n = n$, mỗi $y \in \mathbb{R}$ có hình cầu $B(y, 1)$, hình cầu này chứa không quá hai số hạng. Các hình cầu này phủ $\mathbb{R}$, và một phủ con hữu hạn sẽ chỉ chứa hữu hạn số hạng, nên nó không tồn tại.
2. Số $\tfrac16$. Với $x \le \tfrac12$, hình cầu $B(x, \tfrac16)$ trong $[0, 1]$ nằm trong $[0, \tfrac23)$, và với $x \ge \tfrac12$ nó nằm trong $(\tfrac13, 1]$. Không số nào lớn hơn thỏa mãn, vì một hình cầu quanh $\tfrac12$ bán kính lớn hơn $\tfrac16$ chứa $\tfrac13$ và $\tfrac23$.
3. Hình cầu đóng đơn vị của $\ell^2$ đầy đủ và bị chặn, và nó không compact theo @ex:cpt-l2-ball-not-tb. Tập $\mathbb{N}$ với mêtric rời rạc là một ví dụ khác. Khoảng $(0, 1)$ hoàn toàn bị chặn và không compact, vì nó không đầy đủ.
:::

::: answer chk:cpt-heine-borel
1. Hình cầu đóng đơn vị của $\mathbb{R}^5$ đối với $d_1$ là đóng và bị chặn, nên nó compact. Hình vành khăn $1 \le d_2(x, 0) < 2$ không chứa các điểm với $d_2(x, 0) = 2$, là giới hạn của các điểm của nó, nên nó không đóng và không compact. Đồ thị bị chặn, nhưng các điểm $(0, y)$ với $|y| \le 1$ là giới hạn của các điểm của nó và không nằm trên nó, nên nó không đóng và không compact.
2. Tập này đóng trong $\ell^2$, vì giới hạn giữ nguyên các bất đẳng thức $|x_n| \le 2^{-n}$, như trong chứng minh của @prop:cpt-hilbert-cube. Về tính hoàn toàn bị chặn, chứng minh của @prop:cpt-hilbert-cube vẫn đúng với $\sum_{n > N} 4^{-n}$ thay cho $\sum_{n > N} 1/n^2$. Theo @cor:cpt-closed-totally-bounded, tập này compact.
3. Định lý giao Cantor (@thm:cmpl-cantor-intersection) cần các tập đóng khác rỗng lồng nhau có đường kính tiến tới $0$. Với các khối lập phương mở, giao có thể rỗng, như các khoảng $(0, 1/n)$ cho thấy.
:::

::: answer chk:cpt-products
1. Một điểm của $F_{n+1}$ có $x_1 = \dots = x_{n+1} = 0$, nên nó nằm trong $F_n$. Mỗi $F_n$ chứa $0$ và $e^{(n+1)}$. Một điểm của giao có mọi số hạng bằng $0$, nên giao là $\{0\}$.
2. Hai điểm bất kỳ trong các điểm $e^{(k)}$ cách nhau $\sqrt 2$, nên một hình cầu bán kính $\tfrac12$ chứa không quá một điểm trong số đó và không dãy nào gồm các điểm khác nhau của $G_n$ hội tụ. Vậy $G_n$ không có điểm giới hạn nào ngoài chính nó và là tập đóng. Mỗi $G_n$ nằm trong hình cầu đơn vị, $G_{n+1} \subseteq G_n$, và $e^{(k)} \notin G_{k+1}$, nên giao là rỗng. Điều này không mâu thuẫn với @cor:cpt-nested-compact, vì các tập $G_n$ không compact.
3. Khoảng cách giữa $0, 0, 0, \dots$ và $1, 1, 1, \dots$ là $\sum_{n \ge 1} 2^{-n} = 1$. Hai dãy chỉ khác nhau ở vị trí $n$ cách nhau $2^{-n}$.
:::

::: answer chk:cpt-cantor-set
1. Số $\tfrac14 = 0.020202\dots_3$ nằm trong $C$. Số $\tfrac{3}{10} = 0.02200220\dots_3$ nằm trong $C$, như các bước $0.9, 2.7, 2.1, 0.3$ của phép nhân với $3$ cho thấy. Số $\tfrac59$ nằm trong khoảng bị bỏ đi $(\tfrac13, \tfrac23)$, nên nó không nằm trong $C$. Số $\tfrac79 = 0.20222\dots_3$ nằm trong $C$, và nó là đầu mút phải của khoảng $[\tfrac23, \tfrac79]$ của $C_2$.
2. Nếu $x = \sum_k a_k 3^{-k}$ với $a_k \in \{0, 2\}$, thì $1 - x = \sum_k (2 - a_k) 3^{-k}$, vì $\sum_k 2 \cdot 3^{-k} = 1$. Các chữ số $2 - a_k$ lại nằm trong $\{0, 2\}$. Vậy $x \in C$ kéo theo $1 - x \in C$ theo @prop:cpt-cantor-digits, và chiều ngược lại có được bằng cách áp dụng điều này cho $1 - x$.
3. Bước $C_{10}$ có $2^{10} = 1024$ khoảng độ dài $3^{-10}$, với tổng độ dài $(2/3)^{10} = 1024/59049 \approx 0.0173$.
:::

## Bài tập

::: solution exr:cpt-which-compact
1. Tập $[0, 1] \cup [2, 3]$ đóng và bị chặn, nên nó compact theo @thm:cpt-heine-borel. Tập $\mathbb{Q} \cap [0, 1]$ không đóng, và $[0, \infty)$ không bị chặn. Tập $\{ (-1)^n + 1/n \}$ có các điểm $1 + 1/n$ với $n$ chẵn và $-1 + 1/n$ với $n$ lẻ, các điểm này tiến tới $1$ và $-1$. Các giới hạn này không thuộc tập, nên tập không đóng và không compact.
2. Đường tròn đơn vị, cung và tam giác đóng là đóng và bị chặn, nên chúng compact. Hình tròn mở không đóng. Tập $xy \ge 1$ đóng và không bị chặn, vì nó chứa các điểm $(n, 1/n)$. Hai tập này không compact.
3. Một tập compact chứa một tập $S$ thì đóng, nên nó chứa bao đóng của $S$. Khi $S$ bị chặn, bao đóng của nó đóng và bị chặn, và do đó nó là tập compact nhỏ nhất chứa $S$. Điều này cho $[0, 1]$ đối với $\mathbb{Q} \cap [0, 1]$, và tập được thêm hai điểm $\pm 1$ đối với $\{ (-1)^n + 1/n \}$. Không tập compact nào chứa $[0, \infty)$.
:::

::: solution exr:cpt-finite-subcover
1. Mỗi $x \in [0, \tfrac12)$ nằm trong $(-1, \tfrac12)$, và mỗi $x \in [\tfrac12, 1]$ nằm trong $(\tfrac13, 2)$. Vậy hai tập $(-1, \tfrac12)$ và $(\tfrac13, 2)$ đã phủ $[0, 1]$.
2. Mỗi $x \in [0, 1)$ có $x < 1 - 1/n$ khi $n$ lớn. Các tập lớn dần theo $n$, nên hữu hạn tập trong số đó có hợp là $(-1, 1 - 1/N)$, tập này không chứa điểm $1 - 1/N$ của $[0, 1)$.
3. Khoảng tâm $x_j$ chứa $[x_j, x_{j+1})$, vì $x_{j+1} = x_j + r(x_j)$. Vậy các khoảng với $j < J$ phủ $[0, x_J)$, và khoảng với $J$ chứa $x_J$. Vì $r(x) \ge 0.06$, mỗi bước ít nhất là $0.06$ và $x_j \ge 0.06j$. Hệ thức truy hồi $x_{j+1} = 1.08 x_j + 0.06$ cho $x_j = 0.75 (1.08^j - 1)$. Vậy $x_{10} + r(x_{10}) = x_{11} \approx 0.9987 < 1$ và $x_{11} + r(x_{11}) \approx 1.1386 > 1$. Giá trị $J$ nhỏ nhất là $11$, và mười hai khoảng với $j = 0, \dots, 11$ là các khoảng vẽ có màu của @fig:cpt-opening.
:::

::: solution exr:cpt-ternary-quarter
1. Phép nhân với $3$ cho $\tfrac14 \to \tfrac34$ với chữ số $0$, và $\tfrac34 \to \tfrac94$ với chữ số $2$ và phần còn lại $\tfrac14$. Vậy $\tfrac14 = 0.020202\dots_3$ và $\tfrac34 = 0.202020\dots_3$. Cả hai chỉ có các chữ số $0$ và $2$, nên cả hai nằm trong $C$ theo @prop:cpt-cantor-digits.
2. Các khoảng của $C_n$ có độ dài $3^{-n}$ và các đầu mút của chúng là bội của $3^{-n}$, bằng quy nạp theo $n$. Một đầu mút $k/3^n$ có một dạng tam phân hữu hạn. Số $\tfrac14$ có một dạng tam phân không kết thúc bằng các chữ số không hay bằng các chữ số hai, nên nó không có dạng $k/3^n$, và nó không phải là một đầu mút.
:::

::: solution exr:cpt-union
1. Cho $K_1, \dots, K_n$ compact và cho $\mathcal{U}$ là một phủ mở của hợp của chúng. Nó phủ mỗi $K_j$, nên hữu hạn phần tử phủ $K_j$. Gộp lại, hữu hạn phần tử này phủ hợp.
2. Cho $K$ là giao và $K_0$ là một phần tử của họ. Mỗi phần tử là tập đóng theo @prop:cpt-closed-bounded, nên $K$ là một tập đóng của $X$ nằm trong $K_0$, và nó compact theo @prop:cpt-closed-subset.
3. Các tập $[n, n + 1]$ với $n \in \mathbb{N}$ là compact, và hợp $[0, \infty)$ của chúng không bị chặn. Các tập $\{1/n\}$ là compact, và hợp của chúng không đóng.
4. Tập $K \cap F$ đóng trong $X$ và nằm trong $K$, nên nó compact theo @prop:cpt-closed-subset.
:::

::: solution exr:cpt-separable
1. Cho $X$ hoàn toàn bị chặn. Với mỗi $n$, chọn một $(1/n)$-lưới hữu hạn $S_n$ của $X$ gồm các điểm của $X$, theo @prop:cpt-net-inside. Hợp $S$ của các tập $S_n$ là đếm được. Mỗi hình cầu $B(x, r)$ chứa một điểm của $S_n$ với $1/n < r$, nên $S$ trù mật.
2. Các số hữu tỉ tạo thành một tập đếm được trù mật của $\mathbb{R}$. Các số nguyên đôi một cách nhau ít nhất $1$, nên một hình cầu bán kính $\tfrac12$ chứa không quá một số trong số đó, và không họ hữu hạn hình cầu như vậy nào phủ $\mathbb{R}$.
3. Với mỗi tập $E \subseteq \mathbb{N}$, cho $\chi_E$ là dãy có số hạng $1$ tại các vị trí trong $E$ và $0$ ở những vị trí khác. Nó nằm trong hình cầu đơn vị của $\ell^\infty$. Với $E \ne F$, có một vị trí nằm trong một tập và không nằm trong tập kia, nên $d_\infty(\chi_E, \chi_F) = 1$. Có không đếm được tập $E$. Một hình cầu bán kính $\tfrac12$ chứa không quá một $\chi_E$, nên không họ hữu hạn hình cầu như vậy nào phủ hình cầu đơn vị.
:::

::: solution exr:cpt-cantor-uncountable
1. Ánh xạ $\varphi$ là một song ánh từ $\{0, 1\}^{\mathbb{N}}$ lên $C$, theo @prop:cpt-cantor-digits. Tập $\{0, 1\}^{\mathbb{N}}$ không đếm được theo @thm:cantor-diagonal, nên $C$ không đếm được.
2. Bước $C_n$ có $2^{n+1}$ đầu mút, và một hợp đếm được của các tập hữu hạn là đếm được. Một tập con đếm được của tập không đếm được $C$ để lại không đếm được điểm của $C$ nằm ngoài nó. Một ví dụ là $\tfrac14$, theo @exr:cpt-ternary-quarter.
:::

::: solution exr:cpt-l1-ball
1. Các vectơ đơn vị nằm trong $B$ và $d_1(e^{(m)}, e^{(n)}) = 2$ với $m \ne n$. Không dãy con nào là một dãy Cauchy, nên $B$ không compact theo dãy, và theo @thm:cpt-sequential-equivalence nó không compact.
2. Với $x \in \ell^1$, các số hạng tiến tới $0$, nên $\max_k |x_k|$ tồn tại. Nếu nó nhỏ hơn $\tfrac12$, thì hình cầu $B(x, \tfrac12 - \max_k |x_k|)$ nằm trong $U_0$, vì $|y_k - x_k| \le d_1(y, x)$. Vậy $U_0$ mở. Tập $U_n$ mở theo cùng cận đó cho một số hạng $n$. Một điểm $x$ của $B$ nằm ngoài $U_0$ có $|x_k| \ge \tfrac12 > \tfrac13$ với một $k$ nào đó, nên nó nằm trong $U_k$. Một họ con hữu hạn nằm trong số $U_0, U_1, \dots, U_n$ với một $n$ nào đó, và $e^{(n+1)}$ không nằm trong tập nào trong số này.
3. Cho $K$ là tập đó. Nó đóng, vì một giới hạn trong $\ell^1$ cũng là giới hạn theo từng số hạng, và giới hạn giữ nguyên các bất đẳng thức $|x_n| \le 2^{-n}$. Không gian $\ell^1$ đầy đủ (@exr:cmpl-l1-complete), nên theo @cor:cpt-closed-totally-bounded, chỉ cần chứng minh $K$ hoàn toàn bị chặn. Cho $\varepsilon > 0$, chọn $N$ với $2^{-N} < \varepsilon/2$. Với $x \in K$, phần đuôi $\sum_{n > N} |x_n|$ không quá $\sum_{n > N} 2^{-n} = 2^{-N}$. Các phép cắt cụt của các điểm của $K$ về $N$ số hạng đầu tiên tạo thành một tập bị chặn của $\mathbb{R}^N$ với $d_1$. Một $(\varepsilon/2)$-lưới hữu hạn của nó là một $\varepsilon$-lưới hữu hạn của $K$, như trong chứng minh của @prop:cpt-hilbert-cube.
:::

::: solution exr:cpt-discrete
1. Một không gian hữu hạn là compact theo @ex:cpt-first-examples. Trong mêtric rời rạc, mỗi tập một điểm $\{x\} = B(x, \tfrac12)$ là mở. Các tập này phủ $X$, và một phủ con phải giữ lại mỗi tập đó. Vậy một phủ con hữu hạn chỉ tồn tại khi $X$ hữu hạn.
2. Với mỗi $x \in K$, chọn $r_x > 0$ với $B(x, r_x) \cap K = \{x\}$. Các hình cầu này phủ $K$, và một phủ con hữu hạn chỉ chứa hữu hạn điểm của $K$. Vì chúng phủ $K$, tập $K$ hữu hạn.
3. Nếu mỗi điểm của một không gian mêtric compact vô hạn đều cô lập, thì phần 2 sẽ làm cho không gian hữu hạn.
:::

::: solution exr:cpt-compact-lean
Mệnh đề thứ nhất là một bổ đề của Mathlib. Mệnh đề thứ hai lấy hai phần của một tập compact, và mệnh đề thứ ba dùng tính chất $\mathbb{R}$ là một không gian proper, trong đó các tập đóng bị chặn là compact:

```lean
example : IsCompact (Set.Icc (0 : ℝ) 1) :=
  isCompact_Icc

example {X : Type*} [MetricSpace X] {K : Set X} (hK : IsCompact K) :
    IsClosed K ∧ Bornology.IsBounded K :=
  ⟨hK.isClosed, hK.isBounded⟩

example {K : Set ℝ} (hc : IsClosed K) (hb : Bornology.IsBounded K) :
    IsCompact K :=
  Metric.isCompact_of_isClosed_isBounded hc hb
```
:::

::: solution exr:cpt-lebesgue-fails
1. Cho $\delta > 0$ và cho $x \in (0, 1]$ với $x < \delta$. Hình cầu $B(x, \delta)$ trong $(0, 1]$ chứa $(0, x]$. Với mỗi $n$, nó chứa điểm $\min(x, 1/n)$ nằm ngoài $(1/n, 2)$, nên nó không nằm trong phần tử nào của phủ.
2. Một khoảng bị chặn chứa hữu hạn điểm của $A$, nên $A$ không có điểm giới hạn nào và là tập đóng. Quanh $n$ và $n + 1/n$, lấy các khoảng bán kính $1/(3n)$. Mỗi khoảng chứa một điểm của $A$, nên trong không gian $A$ các tập này là các tập một điểm. Cho $\delta > 0$, chọn $n > 1/\delta$. Hình cầu $B(n, \delta)$ trong $A$ chứa $n$ và $n + 1/n$, nên nó không nằm trong phần tử nào của phủ.
3. Cho $\mathcal{U}$ là một phủ mở của $X$ với một số Lebesgue $\delta$. Tồn tại một $\delta$-lưới hữu hạn $\{ s_1, \dots, s_m \}$ của $X$, và mỗi hình cầu $B(s_j, \delta)$ nằm trong một phần tử $U_j$ nào đó. Các tập $U_1, \dots, U_m$ phủ $X$. Đây là bước (2) suy ra (1) của @thm:cpt-sequential-equivalence.
:::

::: solution exr:cpt-tb-cauchy-subsequence
1. Cho $A$ hoàn toàn bị chặn và $(x_n)$ là một dãy trong $A$. Chứng minh của (3) suy ra (2) trong @thm:cpt-sequential-equivalence chỉ dùng các phủ hữu hạn bởi các hình cầu bán kính $1/k$, và nó cho một dãy con là dãy Cauchy. Ngược lại, cho $A$ không hoàn toàn bị chặn. Theo @prop:cpt-net-inside, có một $\varepsilon > 0$ không có $\varepsilon$-lưới hữu hạn nào gồm các điểm của $A$. Cách chọn tham lam của @sec:cpt-totally-bounded cho một dãy có các số hạng đôi một cách nhau ít nhất $\varepsilon$, và dãy này không có dãy con Cauchy.
2. Cho $X$ hoàn toàn bị chặn và $\widehat{X}$ là bổ sung đầy đủ của nó. Một $\varepsilon$-lưới hữu hạn của $X$ là một $2\varepsilon$-lưới hữu hạn của $\widehat{X}$, vì $X$ trù mật trong $\widehat{X}$, như trong @chk:cpt-totally-bounded. Vậy $\widehat{X}$ đầy đủ và hoàn toàn bị chặn, và nó compact theo @thm:cpt-sequential-equivalence. Ngược lại, cho $\widehat{X}$ compact và cho $\varepsilon > 0$. Một $(\varepsilon/2)$-lưới hữu hạn của $\widehat{X}$ cho một phủ hữu hạn của $X$ bởi các hình cầu bán kính $\varepsilon/2$. Chọn một điểm của $X$ trong mỗi hình cầu giao với $X$. Các điểm này tạo thành một $\varepsilon$-lưới hữu hạn của $X$.
3. Tập $\mathbb{Q} \cap [0, 1]$ nằm trong tập hoàn toàn bị chặn $[0, 1]$, nên nó hoàn toàn bị chặn theo bước cuối của phần 2. Bổ sung đầy đủ của nó là bao đóng $[0, 1]$ của nó trong không gian đầy đủ $\mathbb{R}$.
:::

::: solution exr:cpt-hilbert-diagonal
1. Sự hội tụ đối với $d_2$ cho sự hội tụ của mỗi số hạng, vì $|x^{(k)}_n - x_n| \le d_2(x^{(k)}, x)$. Ngược lại, giả sử mỗi số hạng hội tụ và cho $\varepsilon > 0$. Chọn $N$ với $\sum_{n > N} 1/n^2 < \varepsilon^2/2$. Với $n > N$, cả $x^{(k)}_n$ và $x_n$ đều nằm trong $[0, 1/n]$, nên phần đuôi của $d_2(x^{(k)}, x)^2$ nhỏ hơn $\varepsilon^2/2$. $N$ số hạng đầu tiên cho một đại lượng nhỏ hơn $\varepsilon^2/2$ khi $k$ lớn. Vậy $d_2(x^{(k)}, x) < \varepsilon$ khi $k$ lớn.
2. Theo @thm:cpt-countable-product, tích của các khoảng compact $[0, 1/n]$ là compact đối với mêtric @eq:cpt-product-metric. Vậy mỗi dãy của $H$ có một dãy con hội tụ theo từng số hạng về một điểm của $H$. Theo phần 1, nó hội tụ đối với $d_2$. Vậy $H$ compact theo dãy đối với $d_2$, và compact theo @thm:cpt-sequential-equivalence.
3. Các vectơ đơn vị $e^{(k)}$ nằm trong hình cầu đóng đơn vị, và mỗi số hạng $e^{(k)}_n$ tiến tới $0$ khi $k \to \infty$. Nhưng $d_2(e^{(k)}, 0) = 1$, nên chúng không hội tụ về $0$ đối với $d_2$, và không có giới hạn nào khác.
:::

::: solution exr:cpt-l2-tails
1. Không gian $\ell^2$ đầy đủ, nên theo @cor:cpt-closed-totally-bounded, chỉ cần chứng minh $K$ hoàn toàn bị chặn. Cho $\varepsilon > 0$ và chọn $N$ ứng với $\varepsilon/2$ trong điều kiện về đuôi. Các phép cắt cụt $P(x) = (x_1, \dots, x_N, 0, \dots)$ của các điểm của $K$ tạo thành một tập bị chặn của $\mathbb{R}^N$. Nó có một $(\varepsilon/2)$-lưới hữu hạn, và đây là một $\varepsilon$-lưới của $K$, như trong chứng minh của @prop:cpt-hilbert-cube.
2. Cho $K$ compact và $\varepsilon > 0$. Nó hoàn toàn bị chặn, nên nó có một $(\varepsilon/2)$-lưới hữu hạn $s^{(1)}, \dots, s^{(m)}$. Chọn $N$ với $\sum_{n > N} (s^{(j)}_n)^2 < \varepsilon^2/4$ với mỗi $j$. Với $x \in K$, lấy $j$ với $d_2(x, s^{(j)}) < \varepsilon/2$. Các phần đuôi thỏa mãn bất đẳng thức tam giác của $\ell^2$, nên $(\sum_{n > N} x_n^2)^{1/2} < \varepsilon/2 + \varepsilon/2 = \varepsilon$.
3. Tập này đóng, như trong chứng minh của @prop:cpt-hilbert-cube. Nếu $\sum c_n^2$ hội tụ, tập này bị chặn và các phần đuôi của nó không quá $\sum_{n > N} c_n^2$, nên nó compact theo phần 1. Nếu $\sum c_n^2$ phân kỳ, các phép cắt cụt $(c_1, \dots, c_N, 0, \dots)$ nằm trong tập và có độ dài không bị chặn. Vậy tập này không bị chặn và không compact.
:::

::: solution exr:cpt-box-dimension
1. Một khoảng độ dài $s$ nằm trong một khoảng độ dài $t > s$, nên $N(t) \le N(s)$. Với $3^{-n-1} \le s \le 3^{-n}$, @eq:cpt-cantor-boxes cho
$$ 2^{n-1} \le N(3^{-n}) \le N(s) \le N(3^{-n-1}) \le 2^{n+1} . $$
Ngoài ra $n \log 3 \le \log(1/s) \le (n + 1) \log 3$. Vậy
$$ \frac{(n - 1) \log 2}{(n + 1) \log 3} \le \frac{\log N(s)}{\log(1/s)} \le \frac{(n + 1) \log 2}{n \log 3} , $$
và cả hai cận đều tiến tới $\log 2 / \log 3$ khi $n \to \infty$.
2. Mỗi $D_n$ là một hợp hữu hạn các khoảng đóng, nên $D$ đóng, và nó nằm trong $[0, 1]$, nên nó compact. Ánh xạ $\sigma \mapsto \sum_k 3 \sigma_k 4^{-k}$ là một đơn ánh từ $\{0, 1\}^{\mathbb{N}}$ vào $D$, nên $D$ không đếm được. Bước $D_n$ có $2^n$ khoảng độ dài $4^{-n}$, và các khe giữa chúng có độ dài ít nhất $2 \cdot 4^{-n}$. Lập luận của @eq:cpt-cantor-boxes cho $2^{n-1} \le N(4^{-n}) \le 2^n$. Như trong phần 1, tỉ số tiến tới $\log 2 / \log 4 = \tfrac12$.
:::

::: solution exr:cpt-cantor-sum
1. Viết $z = \sum_k d_k 3^{-k}$ với $d_k \in \{0, 1, 2\}$. Chọn $a_k, b_k \in \{0, 2\}$ với $d_k = (a_k + b_k)/2$: các cặp là $(0, 0)$ cho $0$, $(0, 2)$ cho $1$, và $(2, 2)$ cho $2$. Đặt $x = \sum_k a_k 3^{-k}$ và $y = \sum_k b_k 3^{-k}$. Khi đó $x, y \in C$ theo @prop:cpt-cantor-digits, và $(x + y)/2 = z$.
2. Theo phần 1, mỗi số $2z$ với $z \in [0, 1]$ là một tổng $x + y$, nên $[0, 2] \subseteq C + C$. Vì $C \subseteq [0, 1]$, cũng có $C + C \subseteq [0, 2]$.
3. Với $x, y \in C$ ta có $x - y = x + (1 - y) - 1$, và $1 - y \in C$ theo @chk:cpt-cantor-set. Vậy $C - C = (C + C) - 1 = [-1, 1]$.
:::

::: solution exr:cpt-borel-countable
1. Mỗi $J_k$ là mở, nên $K_n$ là giao của tập đóng $[a, b]$ với một phần bù đóng. Nó khác rỗng, vì $J_1, \dots, J_n$ không phủ $[a, b]$. Các tập co lại khi $n$ tăng, vì có thêm các khoảng bị bỏ đi.
2. Tập $K_n$ khác rỗng và bị chặn dưới bởi $a$, nên nó có cận dưới đúng $m_n$. Cận dưới đúng là giới hạn của các điểm của $K_n$, và $K_n$ đóng, nên $m_n \in K_n$. Vì $K_{n+1} \subseteq K_n$, ta có $m_{n+1} \ge m_n$. Dãy bị chặn bởi $b$, nên nó hội tụ về một $m$ nào đó theo tính đầy đủ của $\mathbb{R}$. Với $k \ge n$ ta có $m_k \in K_k \subseteq K_n$, và $K_n$ đóng, nên $m \in K_n$.
3. Điểm $m$ nằm trong $[a, b]$, nên nó nằm trong một $J_k$ nào đó. Nhưng $m \in K_k$, tập này không chứa điểm nào của $J_k$. Mâu thuẫn này chứng minh định lý.
4. Cho $\mathcal{U}$ là một phủ mở của $[a, b]$. Cho $\mathcal{J}$ là họ các khoảng mở có đầu mút hữu tỉ nằm trong một phần tử nào đó của $\mathcal{U}$. Mỗi $x \in [a, b]$ nằm trong một phần tử $U$ và trong một hình cầu $B(x, r) \subseteq U$, và do đó trong một khoảng của $\mathcal{J}$. Họ $\mathcal{J}$ là đếm được, nên theo định lý của Borel, hữu hạn khoảng của nó phủ $[a, b]$. Mỗi khoảng đó nằm trong một phần tử của $\mathcal{U}$, và hữu hạn phần tử này phủ $[a, b]$.
:::

::: solution exr:cpt-cantor-image
1. Tập $L$ compact, nên nó hoàn toàn bị chặn. Theo @prop:cpt-net-inside, nó có một $(\varepsilon/2)$-lưới hữu hạn $s_1, \dots, s_r$ gồm các điểm của $L$. Các tập $L_i = \{ y \in L : d(y, s_i) \le \varepsilon/2 \}$ là đóng, khác rỗng và có đường kính không quá $\varepsilon$, và chúng phủ $L$. Chọn $m$ với $2^m \ge r$ và lặp lại $L_r$ để có $2^m$ tập.
2. Tiến hành theo từng giai đoạn. Giả sử các tập $K_w$ đã được dựng cho các từ có độ dài không quá $n_j$. Với mỗi từ $w$ độ dài $n_j$, phần 1 với $\varepsilon = 2^{-j}$ tách $K_w$ thành $2^{m}$ mảnh, với cùng một $m$ cho tất cả các từ này. Đánh chỉ số các mảnh của $K_w$ bởi các từ $wu$ với $u$ có độ dài $m$. Với một từ $u$ ngắn hơn, cho $K_{wu}$ là hợp của các mảnh có chỉ số bắt đầu bằng $wu$. Các tập này đóng và khác rỗng, và $K_{wu} = K_{wu0} \cup K_{wu1}$. Đặt $n_{j+1} = n_j + m$. Các tập ứng với các từ có độ dài ít nhất $n_{j+1}$ có đường kính không quá $2^{-j}$.
3. Các tập $K_{\sigma_1 \dots \sigma_n}$ lồng nhau, khác rỗng và đóng, và đường kính của chúng tiến tới $0$. Không gian compact $K$ là đầy đủ, nên theo @thm:cmpl-cantor-intersection chúng có đúng một điểm chung $g(\sigma)$. Cho $y \in K$. Vì $K_w = K_{w0} \cup K_{w1}$, các chữ cái của $\sigma$ có thể được chọn lần lượt từng chữ một sao cho $y \in K_{\sigma_1 \dots \sigma_n}$ với mỗi $n$, và khi đó $g(\sigma) = y$. Nếu $\sigma$ và $\tau$ trùng nhau ở $n$ chữ cái đầu tiên, thì $g(\sigma)$ và $g(\tau)$ nằm trong cùng một tập $K_w$ với $|w| = n$, và $d(g(\sigma), g(\tau)) \le \sup_{|w| = n} \operatorname{diam} K_w$.
4. Ánh xạ $f$ là toàn ánh, vì $g$ là toàn ánh và $\varphi$ là một song ánh lên $C$. Cho $x_k \to x$ trong $C$. Theo nhận xét sau @eq:cpt-cantor-map, với mỗi $n$, các chữ số của $x_k$ và $x$ trùng nhau ở $n$ vị trí đầu tiên kể từ một $k$ nào đó trở đi. Theo phần 3, $d(f(x_k), f(x)) \le \sup_{|w| = n} \operatorname{diam} K_w$ với các $k$ đó, và cận này tiến tới $0$ khi $n$ tăng. Vậy $f(x_k) \to f(x)$.
:::

::: solution exr:cpt-box-count
1. Viết mỗi đầu mút trái dưới dạng $a / 3^m$ với một số nguyên $a$, và tính hộp cạnh $3^{-n}$ là thương nguyên của $a$ cho $3^{m-n}$. Phép chia nguyên tránh được sai số làm tròn của số dấu phẩy động tại các đầu mút của các hộp. Thương có $n$ chữ số tam phân đầu tiên của $a / 3^m$, các chữ số này là $0$ hoặc $2$. Vậy các số đếm được là $1, 2, 4, \dots, 1024$ với $n = 0, \dots, 10$.
2. Các số đếm được với $n = 4, \dots, 20$ là $10$, $16$, $28$, $42$, $70$, $102$, $154$, $240$, $362$, $570$, $887$, $1334$, $2145$, $3258$, $4952$, $7686$, $11281$. Hệ số góc bình phương tối thiểu là $0.6295$, và $\log 2 / \log 3 \approx 0.6309$.
3. Một hộp cạnh $2^{-2k}$ cố định $k$ chữ số đầu tiên trong cơ số 4. Một hộp cạnh $2^{-2k-1}$ còn cố định chữ số nhị phân đầu tiên của chữ số tiếp theo, chữ số này phân biệt $0$ với $3$. Vậy các số đếm được là $2^{\lceil n/2 \rceil}$, tức là $4, 8, 8, 16, 16, \dots, 1024, 1024$. Hệ số góc trên $n = 4, \dots, 20$ là $0.5$, vì các nửa thêm vào tại các $n$ lẻ nằm đối xứng quanh điểm giữa của khoảng.
:::
