---
title: Bài tập
source: content/P1-probability/01-probability-spaces/exercises.md
source_hash: "e551fd61"
translator: agent
reviewed_by: ""
---

::: exercise exr:ps-axioms-compute {level=1}
Cho $A$ và $B$ là các biến cố với $\mathbb{P}(A) = 0.5$, $\mathbb{P}(B) = 0.4$ và $\mathbb{P}(A \cap B) = 0.1$. Dùng @thm:probability-properties để tìm

1. $\mathbb{P}(A \cup B)$;
2. $\mathbb{P}(A^c \cap B^c)$, xác suất để không biến cố nào xảy ra;
3. $\mathbb{P}(A \setminus B)$;
4. xác suất để đúng một trong hai biến cố $A$ và $B$ xảy ra.
:::

::: exercise exr:ps-sigma-check {level=1}
Cho $\Omega = \{1, 2, 3, 4\}$. Họ nào trong các họ sau là σ-đại số trên $\Omega$? Với mỗi họ không phải là σ-đại số, hãy chỉ ra một quy tắc của @def:sigma-algebra bị vi phạm.

1. $\{\varnothing, \{1, 2\}, \{3, 4\}, \Omega\}$.
2. $\{\varnothing, \{1\}, \{2, 3, 4\}, \{1, 2\}, \Omega\}$.
3. $\{\varnothing, \{1\}, \{2\}, \{1, 2\}, \{3, 4\}, \{1, 3, 4\}, \{2, 3, 4\}, \Omega\}$.
4. $\{\{1\}, \{2, 3, 4\}, \Omega\}$.
:::

::: exercise exr:ps-impossible-values {level=1}
Chứng minh rằng không có không gian xác suất nào có các biến cố $A$ và $B$ với các giá trị đã cho.

1. $\mathbb{P}(A) = 0.6$, $\mathbb{P}(B) = 0.7$ và $\mathbb{P}(A \cap B) = 0.2$.
2. $\mathbb{P}(A) = 0.3$ và $\mathbb{P}(A \cap B) = 0.4$.
3. $\mathbb{P}(A) = 0.5$, $\mathbb{P}(B) = 0.2$ và $\mathbb{P}(A \cup B) = 0.4$.
:::

::: exercise exr:ps-dice-events {level=1}
Gieo một con xúc xắc đỏ và một con xúc xắc xanh, với 36 kết cục đồng khả năng của @fig:ps-sample-space. Hãy viết mỗi biến cố dưới dạng một tập hợp, hoặc đếm số kết cục của nó, rồi tìm xác suất của nó.

1. Số lớn hơn trong hai số là 4.
2. Tích của hai số là số chẵn.
3. Tổng của hai số ít nhất là 10.
4. Hai số hơn kém nhau đúng 1.
:::

::: exercise exr:ps-discrete-weights {level=1}
Trên $\Omega = \{1, 2, 3, \ldots\}$, cho $p(n) = c \cdot 4^{-n}$.

1. Tìm hằng số $c$ để $p$ là một hàm trọng số.
2. Tìm xác suất để kết cục là số lẻ.
3. Tìm xác suất để kết cục ít nhất là 3.
:::

::: exercise exr:ps-union-bound-use {level=2}
Một bộ kiểm thử có 20 phép thử. Mỗi phép thử báo động giả với xác suất $0.002$, và các phép thử có thể phụ thuộc vào nhau theo bất kỳ cách nào.

1. Hãy cho một cận trên của xác suất có ít nhất một báo động giả.
2. Chứng minh rằng với mọi biến cố $A_1, \ldots, A_n$,
$$ \mathbb{P}(A_1 \cap \cdots \cap A_n) \ge 1 - \sum_{k=1}^{n} \mathbb{P}(A_k^c) . $$
3. Dùng phần 2 để cho một cận dưới của xác suất để cả 20 phép thử đều đạt.
:::

::: exercise exr:ps-first-head-even {level=2}
Một đồng xu ra mặt ngửa với xác suất $p \in (0, 1)$ ở mỗi lần tung, và các lần tung độc lập, nên mặt ngửa đầu tiên xuất hiện ở lần tung thứ $n$ với xác suất $(1 - p)^{n-1} p$.

1. Chứng minh rằng mặt ngửa đầu tiên xuất hiện ở một lần tung chẵn với xác suất $\frac{1 - p}{2 - p}$.
2. Kiểm tra rằng xác suất này bằng $\frac13$ với đồng xu cân đối, và nhỏ hơn $\frac12$ với mọi $p$. Hãy giải thích điều thứ hai bằng lời.
3. Tìm xác suất để mặt ngửa đầu tiên xuất hiện ở một lần tung có số thứ tự chia hết cho 3.
:::

::: exercise exr:ps-two-sided-bound {level=2}
Cho $A$, $B$ và $C$ là các biến cố. Đặt $S_1 = \mathbb{P}(A) + \mathbb{P}(B) + \mathbb{P}(C)$ và $S_2 = \mathbb{P}(A \cap B) + \mathbb{P}(A \cap C) + \mathbb{P}(B \cap C)$. Chứng minh rằng
$$ S_1 - S_2 \le \mathbb{P}(A \cup B \cup C) \le S_1 . $$
Bạn có thể dùng công thức cho ba biến cố của @sec:ps-rules. Khi nào hai cận này gần nhau?
:::

::: exercise exr:ps-uniform-events {level=2}
Một điểm $x$ đều trong $[0, 1]$. Tìm xác suất của mỗi biến cố sau.

1. $x^2 < \frac12$.
2. Hai chữ số thập phân đầu tiên của $x$ bằng nhau.
3. $\sin(\pi x) > \frac12$.
4. $x$ nằm trong một trong các khoảng $[\frac{1}{2k + 1}, \frac{1}{2k}]$ với $k = 1, 2, 3, \ldots$. Hãy dùng đẳng thức $1 - \frac12 + \frac13 - \frac14 + \cdots = \ln 2$.
:::

::: exercise exr:ps-inclusion-exclusion-three {level=2}
1. Từ phần 4 của @thm:probability-properties, hãy chứng minh công thức cho $\mathbb{P}(A \cup B \cup C)$ của @sec:ps-rules.
2. Chọn đều một số từ $\{1, 2, \ldots, 1000\}$. Tìm xác suất để số đó chia hết cho 2, cho 3 hoặc cho 5.
:::

::: exercise exr:ps-lean-union-bound {level=2 lean=true}
Trong Mathlib, một không gian xác suất là một kiểu `Ω` cùng với một `MeasurableSpace` và một độ đo `P` với `IsProbabilityMeasure P`. Cận hợp cho một dãy tập hợp là định lý `MeasureTheory.measure_iUnion_le`. Hãy hoàn thành chứng minh.

```lean
open MeasureTheory

example {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (A : ℕ → Set Ω) : P (⋃ n, A n) ≤ ∑' n, P (A n) := by
  sorry
```

Ở đây `⋃ n, A n` là hợp của dãy, và `∑' n` là tổng của một chuỗi. Hãy so sánh phát biểu này với @thm:union-bound. Phát biểu Lean không cần giả thiết nào của định lý?
:::

::: lean exr:ps-lean-union-bound
:::

::: exercise exr:ps-buffon-simulation {level=2 compute=true}
Dùng gói Go `examples/P1/buffon` của @sec:ps-uniform-interval, hoặc tự viết chương trình theo @alg:buffon.

1. Từ bảng của @sec:ps-uniform-interval, hãy tính sai số của mỗi ước lượng của $\pi$. Khi $n$ tăng lên 10 lần, sai số có giảm đi 10 lần không?
2. Chạy mô phỏng với $\ell = d = 1$ cho $n = 10^6$ cây kim và với nhiều hạt giống khác nhau. So sánh tỉ lệ số lần cắt với $\frac{2}{\pi}$.
3. Sửa chương trình để $\sin\theta$ đều trong $[0, 1]$, như ở @pit:ps-uniform-which. Kiểm tra rằng tỉ lệ số lần cắt tiến đến $\frac{\ell}{2d}$.
:::

::: exercise exr:ps-continuity-full {level=3}
Cho $\mathcal{F}$ là một σ-đại số trên $\Omega$, và cho $\mathbb{P} : \mathcal{F} \to [0, 1]$ thỏa mãn $\mathbb{P}(\Omega) = 1$ và $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B)$ với mọi $A$ và $B$ rời nhau.

1. Giả sử $\mathbb{P}(A_n) \to \mathbb{P}(A)$ với mọi dãy tăng các biến cố có hợp là $A$. Chứng minh rằng $\mathbb{P}$ cộng tính đếm được.
2. Thay vào đó, giả sử $\mathbb{P}(A_n) \to 0$ với mọi dãy giảm các biến cố có $\bigcap_n A_n = \varnothing$. Chứng minh rằng $\mathbb{P}$ cộng tính đếm được.

Cùng với @thm:continuity-of-probability, bài tập này cho thấy tính cộng tính đếm được cũng chính là tính liên tục.
:::

::: exercise exr:ps-generated-partition {level=3}
Cho $\Omega$ là một tập hợp và cho $C_1, \ldots, C_k$ là một phân hoạch của $\Omega$ thành $k$ tập khác rỗng.

1. Chứng minh rằng $\sigma(\{C_1, \ldots, C_k\})$ là họ tất cả các hợp của một số tập $C_i$, và họ này có đúng $2^k$ phần tử.
2. Chứng minh rằng mọi σ-đại số hữu hạn trên $\Omega$ đều có được theo cách này. Do đó số phần tử của một σ-đại số hữu hạn là một lũy thừa của 2.
:::

::: exercise exr:ps-countable-null {level=3}
Cho $\mathbb{P}$ là xác suất đều trên $[0, 1]$.

1. Cho $C = \{x_1, x_2, \ldots\} \subseteq [0, 1]$ là một tập đếm được và cho $\varepsilon > 0$. Phủ $x_k$ bằng một khoảng có độ dài $\varepsilon 2^{-k}$, rồi dùng cận hợp để chứng minh $\mathbb{P}(C) \le \varepsilon$. Cách này chứng minh $\mathbb{P}(C) = 0$ mà không cần đến giá trị của $\mathbb{P}$ trên các điểm.
2. Từ $[0, 1]$, bỏ đi khoảng mở một phần ba ở giữa $(\frac13, \frac23)$, rồi bỏ đi các khoảng mở một phần ba ở giữa của hai đoạn còn lại, và cứ tiếp tục như thế. Cho $K$ là tập các điểm không bao giờ bị bỏ đi. Chứng minh rằng $K$ là một tập Borel và $\mathbb{P}(K) = 0$.
3. Chứng minh rằng $K$ không đếm được. Vậy một tập có xác suất 0 không nhất thiết đếm được.
:::

::: exercise exr:ps-atoms-countable {level=3}
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất trong đó mỗi tập $\{\omega\}$ là một biến cố. Chứng minh rằng tập các kết cục $\omega$ với $\mathbb{P}(\{\omega\}) > 0$ là đếm được. Từ đó suy ra rằng mô hình phi tiêu của @sec:ps-beyond-finite không thể là một không gian xác suất rời rạc, dù chọn các trọng số thế nào.
:::

::: exercise exr:ps-buffon {level=4 source=buffon1777}
Đây là bài toán của Buffon, từ năm 1777. Các đường thẳng song song cách đều nhau với khoảng cách $d$, và một cây kim có độ dài $\ell \le d$ rơi ngẫu nhiên, theo mô hình của @sec:ps-uniform-interval.

1. Giải thích vì sao cây kim cắt một đường thẳng khi và chỉ khi $x \le \frac{\ell}{2} \sin\theta$, trong đó $x$ là khoảng cách từ trung điểm của cây kim đến đường thẳng gần nhất và $\theta$ là góc nhọn giữa cây kim và các đường thẳng. Vì sao điều kiện $\ell \le d$ bảo đảm rằng cây kim cắt nhiều nhất một đường thẳng, trừ một biến cố có xác suất 0?
2. Chứng minh rằng xác suất cây kim cắt một đường thẳng là $\frac{2\ell}{\pi d}$.
3. Trong $n$ lần thả có $h$ lần cắt. Hãy giải thích $h$ cho một ước lượng của $\pi$ như thế nào, và điều gì xảy ra khi $h = 0$.
4. Bây giờ cho $\ell > d$. Tìm xác suất cây kim cắt một đường thẳng. Kiểm tra rằng kết quả của bạn dần tới 1 khi $\ell / d \to \infty$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao mỗi vị trí riêng lẻ của phi tiêu có xác suất 0, trong khi phi tiêu vẫn rơi vào một chỗ nào đó. Hãy dùng @fig:ps-dart.
- Thảo luận với một bạn học: “xác suất 0” có giống với “không thể xảy ra” không? Hãy tìm một ví dụ trong đời sống hằng ngày mà ở đó câu trả lời có ý nghĩa.
- Các tiên đề của Kolmogorov không nói gì về ý nghĩa của xác suất. Một xác suất là một tần suất, một mức độ tin tưởng, hay một thứ gì khác? Hãy thu thập các lập luận cho mỗi quan điểm.
- Nhiều người nói “chọn ngẫu nhiên một số tự nhiên”. Hãy giải thích cho cả nhóm vì sao câu này không có nghĩa nếu không có thêm thông tin, bằng lập luận của @sec:ps-discrete.
- Dự án nhỏ: thả một que xuống một sàn nhà có các đường thẳng song song, chẳng hạn các khe ván sàn, 100 lần. Đếm số lần cắt, tính ước lượng của bạn cho $\pi$, rồi trình bày số liệu và công thức cho những người khác.
