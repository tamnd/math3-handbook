---
title: Lời giải
source: content/D4-probabilistic-method/01-first-moment/solutions.md
source_hash: "1ff46842"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fmm-opening
1. Không. Đấu thủ đứng đầu thắng mọi người, nên không đấu thủ nào thắng tập gồm đấu thủ đứng đầu.
2. Mỗi đấu thủ trong 5 đấu thủ còn lại thắng cả hai với xác suất $1/4$, một cách độc lập, nên đáp số là $(3/4)^5 = 243/1024 \approx 0.237$.
3. Chúng phụ thuộc vào các tập trận đấu rời nhau, gồm các trận giữa $v$ và $K$ và các trận giữa $w$ và $K$, và các đồng xu của những trận khác nhau là độc lập.
:::

::: answer chk:fmm-principle
1. Mỗi điểm là điểm bất động với xác suất $1/n$, nên $\mathbb{E} X = n \cdot 1/n = 1$.
2. $\mathbb{P}(X > 0) \le 0.3$, nên $\mathbb{P}(X = 0) \ge 0.7$.
3. $\binom{5}{3} \cdot 2 \cdot 2^{-3} = 2.5$. Điều này không chứng minh $R(3,3) > 5$, vì giá trị trung bình không nhỏ hơn 1. Dù vậy cận này vẫn đúng: ngũ giác và phần bù của nó cho thấy điều đó.
:::

::: answer chk:fmm-property-b
1. Không. Một cạnh chỉ có một điểm là đơn sắc trong mọi phép tô màu.
2. Ở đây $k = 4$ và $2^{k-1} = 8 > 7$, nên @thm:fmm-property-b-lower áp dụng được.
3. $v = 4$, $u = 2$ và $p = 2\binom{2}{2}/\binom{4}{2} = 1/3$. Khi đó $m = \lfloor 4 \ln 2 \cdot 3 \rfloor + 1 = \lfloor 8.32 \rfloor + 1 = 9$.
:::

::: answer chk:fmm-set-pairs
1. Thứ tự trên $\{1, \dots, 5\}$ là đều, và $2! \, 3!$ trong $5!$ thứ tự của nó đặt $1, 2$ lên đầu. Vậy đáp số là $12/120 = 1/10$.
2. $A_i \cap B_i = \emptyset$, và $A_i \cap B_j = \{j\}$ với $i \ne j$.
3. Mọi đỉnh có bậc 2, nên cận là $5/3$, và tồn tại một tập độc lập gồm 2 đỉnh. Ngoài ra $\alpha(C_5) = 2$.
:::

::: answer chk:fmm-list
1. $3 < 2^{3-1} = 4$, nên $K_{3,3}$ là 3-chọn được và $\operatorname{ch}(K_{3,3}) \le 3$.
2. Một phép tô màu từ các danh sách nhỏ hơn cũng là một phép tô màu từ các danh sách ban đầu.
3. Hai cách chia đưa cả sáu màu về cùng một phía. Khi đó cả bốn đỉnh ở phía bên kia đều xấu.
:::

::: answer chk:fmm-sum-free
1. $\{1, 4\}$: các tổng $2$, $5$ và $8$ không thuộc tập này. Các tập $\{1, 3\}$, $\{2, 3\}$ và $\{3, 4\}$ cũng thỏa mãn.
2. Ở đây $p = 5 = 3 \cdot 1 + 2$ và $k = 1$. Các tổng $4$, $5 \equiv 0$ và $6 \equiv 1$ không thuộc $\{2, 3\}$.
3. Với $x = 1$ các thặng dư là $2, 3, 5, 7, 11, 13$, và $7$ và $11$ nằm trong $C$.
:::

::: answer chk:fmm-limits
1. $4!/2^3 = 3$.
2. Có. Cho $X = 10\,000$ với xác suất $0.01$ và $X = 0$ trong trường hợp còn lại. Khi đó $\mathbb{E} X = 100$ và $\mathbb{P}(X = 0) = 0.99$.
3. $H$ là $K_4$ thêm một đỉnh treo, nên nó chứa $K_4$. Nếu $X > 0$ thì $G$ chứa $H$ và do đó chứa $K_4$, và $Y > 0$. Vậy biến cố $\{X > 0\}$ nằm trong $\{Y > 0\}$.
:::

## Bài tập

::: solution exr:fmm-triangles-k6
Một tam giác là đơn sắc với xác suất $2 \cdot 2^{-3} = 1/4$, nên giá trị trung bình là $\binom{6}{3}/4 = 5$. Giá trị trung bình không chứng minh rằng mọi phép tô màu đều có một tam giác như vậy. Nó chỉ cho thấy có một phép tô màu có ít nhất 5 tam giác như vậy. Việc mọi phép tô màu đều có một tam giác như vậy chính là $R(3,3) = 6$, được chứng minh bằng nguyên lý chuồng bồ câu trong D1.
:::

::: solution exr:fmm-three-players
Mỗi đấu thủ trong $n - 3$ đấu thủ còn lại thắng cả ba với xác suất $1/8$, một cách độc lập, nên xác suất cần tìm là $(7/8)^{n-3}$. Với $n = 19$ giá trị trung bình là $\binom{19}{3} (7/8)^{16} = 969 \cdot 0.118 \approx 114.4$. Ở đây cận hợp thất bại rất xa, thế nhưng $Q_{19}$ không có tập 3 phần tử nào thất bại. Cận hợp là một điều kiện đủ và thường là một điều kiện yếu.
:::

::: solution exr:fmm-count-ksets
Mỗi danh sách có thứ tự gồm $k$ phần tử phân biệt cho một tập $k$ phần tử, và mỗi tập $k$ phần tử đến từ $k!$ danh sách. Vậy có $n(n-1)\cdots(n-k+1)/k! \le n^k/k!$ tập như vậy. Vì $e^k = \sum_j k^j/j! \ge k^k/k!$, ta được $1/k! \le (e/k)^k$. Với $n = 21$ và $k = 2$: $\binom{21}{2} = 210$, $n^2/2 = 220.5$ và $(21e/2)^2 \approx 814.7$.
:::

::: solution exr:fmm-ramsey-ten
$2^{-1/10} \cdot 10 \cdot 2^5/(e\sqrt 2) \approx 0.933 \cdot 320/3.844 \approx 77.7$. Vậy $R(10,10) > 77$, so với $R(10,10) > 2^5 = 32$. Giá trị trung bình chính xác cho $R(10,10) > 100$.
:::

::: solution exr:fmm-size-sk
Số đấu thủ thắng từng đấu thủ cộng lại bằng $\binom{n}{2}$, nên trung bình của chúng là $(n-1)/2$, và có một $v$ bị nhiều nhất $(n-1)/2$ đấu thủ thắng. Cho $K \subseteq W$ có $k - 1$ đấu thủ. Tập $K \cup \{v\}$ có một người thắng chung $w$ nằm ngoài nó. Khi đó $w$ thắng $v$, nên $w \in W$, và $w$ thắng mọi đấu thủ của $K$. Ngoài ra $|W| \ge k$: nếu không thì $W \cup \{v\}$ nằm trong một tập $K'$ có $k$ phần tử, và người thắng chung của $K'$ thắng $v$, nên nó nằm trong $W \subseteq K'$, điều này không thể xảy ra. Vậy giải đấu trên $W$ có $S_{k-1}$.

Gọi $f(k)$ là số đấu thủ nhỏ nhất của một giải đấu có $S_k$. Một hoặc hai đấu thủ không bao giờ có $S_1$, nên $f(1) \ge 3$. Lập luận trên cho $f(k-1) \le (n-1)/2$, nên $f(k) \ge 2f(k-1) + 1$. Bằng quy nạp, $f(k) \ge 2^{k+1} - 1$. Với $k = 2$ số này là 7, và $Q_7$ đạt được nó.
:::

::: solution exr:fmm-r-colors
Tô mỗi điểm bằng một trong $r$ màu, một cách đều và độc lập. Một cạnh là đơn sắc với xác suất $r \cdot r^{-k} = r^{1-k}$. Số trung bình các cạnh đơn sắc là $|E| r^{1-k} < 1$, và @eq:fmm-first-moment cho một phép tô màu không có cạnh đơn sắc nào.
:::

::: solution exr:fmm-m-k-strict
Cho $|E| = 2^{k-1}$, và gọi $X$ là số cạnh đơn sắc của một phép tô màu ngẫu nhiên. Khi đó $\mathbb{E} X = 1$. Phép tô mọi điểm màu đỏ có $X = 2^{k-1} \ge 2$. Nếu $X \ge 1$ đúng với mọi phép tô màu thì $\mathbb{E} X > 1$, vì mọi phép tô màu có xác suất $2^{-|V|} > 0$. Vậy có một phép tô màu với $X = 0$. Kết hợp với @thm:fmm-property-b-lower, mọi siêu đồ thị $k$-đều với nhiều nhất $2^{k-1}$ cạnh có tính chất B.
:::

::: solution exr:fmm-cyclic-triangles
Trong một giải đấu ngẫu nhiên, một tập 3 đấu thủ tạo thành vòng trong 2 trên 8 kết cục của 3 trận đấu giữa họ, tức là với xác suất $1/4$. Số trung bình các tam giác vòng là $\binom{n}{3}/4$, và theo @prop:dp-first-moment có một giải đấu có ít nhất chừng đó tam giác vòng.
:::

::: solution exr:fmm-bipartite-half
Đặt mỗi đỉnh vào một trong hai phía bằng một đồng xu cân đối. Một cạnh có hai đầu mút ở hai phía khác nhau với xác suất $1/2$, nên số trung bình các cạnh như vậy là $m/2$. Có một cách chia có ít nhất $m/2$ cạnh như vậy, và các cạnh này tạo thành một đồ thị con hai phía. Đây chính là chứng minh của @prop:large-cut được nói theo cách khác.
:::

::: solution exr:fmm-sum-free-real
Với một số nguyên khác không $b$, số $\alpha b$ phân bố đều trên một khoảng có độ dài $|b|$ với hai đầu mút nguyên, nên phần lẻ của nó phân bố đều trên $[0, 1)$. Nó nằm trong $(1/3, 2/3)$ với xác suất $1/3$. Số trung bình các phần tử được giữ lại là $n/3$, và có một $\alpha$ giữ lại ít nhất $n/3$ phần tử. Nếu $b + b' = b''$ với các phần tử được giữ lại thì các phần lẻ thỏa mãn $\{\alpha b\} + \{\alpha b'\} \equiv \{\alpha b''\} \pmod 1$. Vế trái nằm trong $(2/3, 4/3)$, mà theo modulo 1 là $(2/3, 1) \cup [0, 1/3)$, nên nó không rơi vào $(1/3, 2/3)$. Do đó tập được giữ lại là tập không chứa tổng. Chứng minh này cho $\ge n/3$ chứ không cho $> n/3$.
:::

::: solution exr:fmm-property-b-best-v
Chứng minh của @thm:fmm-property-b-upper chỉ dùng điều kiện mỗi tập $k$ phần tử ngẫu nhiên là đơn sắc dưới mỗi phép tô màu với xác suất ít nhất $p_v$. Vậy $2^v e^{-p_v m} < 1$ với $m = \lfloor v \ln 2/p_v \rfloor + 1$, và $m(k) \le m$. Với $k = 3$ các cận ứng với $v = 6, \dots, 12$ là $42, 34, 39, 38, 42, 42, 46$. Tốt nhất là $v = 7$, khi đó $p_7 = (1 + 4)/35 = 1/7$ và $m = \lfloor 49 \ln 2 \rfloor + 1 = 34$. Giá trị thật là $m(3) = 7$.
:::

::: solution exr:fmm-critical-graphs
Gọi $A_1, \dots, A_h$ là các cạnh, tức các tập 2 đỉnh, và gọi $B_i$ là một phủ đỉnh gồm $b$ đỉnh của $G$ khi bỏ $A_i$. Vì $G$ không có phủ nào gồm $b$ đỉnh nên $B_i$ không giao $A_i$. Nó giao mọi cạnh khác $A_j$. Vậy các cặp $(A_i, B_i)$ thỏa mãn @thm:fmm-set-pairs với $a = 2$, và $h \le \binom{b+2}{2}$. Đồ thị đầy đủ $K_{b+2}$ cho thấy cận này là chặt: phủ nhỏ nhất của nó có $b + 1$ đỉnh, và khi bỏ một cạnh $\{x, y\}$ thì mọi đỉnh trừ $x$ và $y$ tạo thành một phủ gồm $b$ đỉnh.
:::

::: solution exr:fmm-multipartite
Gửi mỗi màu tới một trong $r$ phần, một cách đều và độc lập. Một đỉnh của phần $j$ là xấu khi không màu nào trong $k$ màu của nó được gửi tới phần $j$, với xác suất $(1 - 1/r)^k$. Số trung bình các đỉnh xấu là $rn(1 - 1/r)^k < 1$, nên có một cách gán không có đỉnh xấu nào. Mỗi đỉnh lấy một màu trong danh sách của nó đã được gửi tới chính phần của nó. Các đỉnh kề nhau nằm trong các phần khác nhau, nên màu của chúng khác nhau. Với $r = 2$ đây là @thm:fmm-list-knn.
:::

::: solution exr:fmm-transitive
Gọi $t$ là số nguyên nhỏ nhất lớn hơn $2 \log_2 n + 1$; nếu $t > n$ thì không có gì phải chứng minh. Một giải đấu bắc cầu trên $t$ đấu thủ có đúng một thứ tự trong đó mỗi đấu thủ thắng mọi đấu thủ đứng sau nó. Vậy số trung bình các giải đấu con bắc cầu trên $t$ đấu thủ của một giải đấu ngẫu nhiên là $\binom{n}{t} t! \, 2^{-\binom{t}{2}} \le \big(n 2^{-(t-1)/2}\big)^t$. Vì $t - 1 > 2 \log_2 n$, cơ số nhỏ hơn 1, và giá trị trung bình cũng vậy. Có một giải đấu không có giải đấu con bắc cầu nào trên $t$ đấu thủ, và do đó cũng không có giải đấu con bắc cầu nào trên nhiều đấu thủ hơn. Với cận dưới, lấy một đấu thủ thắng ít nhất $\lfloor n/2 \rfloor$ đấu thủ khác rồi lặp lại bên trong tập các đấu thủ mà nó thắng.
:::

::: solution exr:fmm-tournament-constant
*Gợi ý.* Đặt $n = c k^2 2^k$ với $c = (1 + \varepsilon) \ln 2$. Như trong chứng minh, lôgarit của cận không vượt quá $k \ln n - \ln k! - (n - k)2^{-k}$. Ở đây $k \ln n = k^2 \ln 2 + 2k \ln k + O(k)$, $\ln k! = k \ln k - O(k)$ và $n 2^{-k} = c k^2$. Vậy lôgarit không vượt quá $-\varepsilon (\ln 2) k^2 + k \ln k + O(k)$, là số âm khi $k$ đủ lớn. Với $n$ lớn hơn, hàm số giảm như trước.
:::

::: solution exr:fmm-local-coloring
*Gợi ý.* Tô các điểm bằng các đồng xu cân đối, và gọi $A_e$ là biến cố cạnh $e$ là đơn sắc, với $\mathbb{P}(A_e) = 2^{1-k}$. Biến cố $A_e$ độc lập với các biến cố của những cạnh không giao $e$. Chứng minh bằng quy nạp theo $|S|$ rằng $\mathbb{P}(A_e \mid \bigcap_{f \in S} \overline{A_f}) \le 1/(d+1)$ với mọi tập cạnh $S$ mà $e \notin S$, bằng cách tách $S$ thành các cạnh giao $e$ và các cạnh còn lại. Khi đó $\mathbb{P}(\bigcap_e \overline{A_e}) \ge (1 - 1/(d+1))^{|E|} > 0$. Chương 5 chứng minh đầy đủ bổ đề địa phương này.
:::

::: solution exr:fmm-compute-s2
Phép tìm kiếm thấy 0 trong $32\,768$ giải đấu trên 6 đấu thủ có $S_2$, và 240 trong $2\,097\,152$ giải đấu trên 7 đấu thủ. Phép thử với $Q_7$ trả về true khi $k = 2$ và false khi $k = 3$; kết quả thứ hai cũng suy ra từ @exr:fmm-size-sk, vì $S_3$ cần 15 đấu thủ. Những người thắng chung của một cặp $\{i, j\}$ là các $w$ mà $i - w$ và $j - w$ là các bình phương khác không. Mỗi đấu thủ trong 7 đấu thủ thắng 3 đấu thủ khác, cho ra 3 cặp, nên 21 cặp và $7 \cdot 3 = 21$ bộ ba như vậy tương ứng một đối một.
:::

::: solution exr:fmm-lean-union
Chặn mỗi số hạng bởi $q$, rồi lấy tổng của hằng số.

```lean
open MeasureTheory

example {Ω ι : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (s : Finset ι) (A : ι → Set Ω)
    (q : ENNReal) (h : ∀ i ∈ s, μ (A i) ≤ q) :
    μ (⋃ i ∈ s, A i) ≤ s.card * q := by
  calc μ (⋃ i ∈ s, A i) ≤ ∑ i ∈ s, μ (A i) := measure_biUnion_finset_le s A
    _ ≤ ∑ i ∈ s, q := Finset.sum_le_sum h
    _ = s.card * q := by rw [Finset.sum_const, nsmul_eq_mul]
```
:::
