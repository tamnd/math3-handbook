---
title: Lời giải
source: content/D4-probabilistic-method/06-dependent-random-choice/solutions.md
source_hash: "416760cb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drch-opening
1. Mỗi đỉnh của $A$ kề với $y_1$, và $y_1$ nằm trong $Y$. Đồ thị $G$ là hai phía, nên không đỉnh nào của $Y$ kề với $y_1$.
2. Với $t = 1$, $A = N(y_1)$, và $\mathbb{E} \lvert A \rvert$ là bậc trung bình của một đỉnh của $Y$, tức là $e/n$. Cận @eq:drch-mean-bound bằng $n \cdot e/n^2 = e/n$, nên nó chặt khi $t = 1$.
3. $\mathbb{P}(A \ne \emptyset) = 2 \cdot 2^{-3} = 1/4$, và $\mathbb{E} \lvert A \rvert = 100 \cdot 2^{-3} = 12.5$.
:::

::: answer chk:drch-lemma
1. Mỗi tập xấu nằm trong $A$ đã mất một đỉnh của nó. Vậy không tập xấu nào nằm trong $U$, và mỗi $r$ đỉnh của $U$ có ít nhất $m$ đỉnh kề chung.
2. Vế trái của @eq:drch-condition là $27 - 499\,500 \cdot 0.02^3 = 27 - 3.996 = 23.004$. Vậy @thm:drch-lemma với $a = 23$ cho một tập ít nhất 23 đỉnh. Số $\lvert A \rvert - Z$ là một số nguyên ít nhất bằng $23.004$, nên chứng minh cho 24.
3. Mỗi bước từ $t$ lên $t + 1$ nhân số hạng thứ nhất với $d/n < 1$. Khi số hạng thứ hai đã nhỏ, $t$ lớn hơn làm hiệu nhỏ đi. Trong @fig:drch-lemma, hiệu giảm sau $t = 3$.
:::

::: answer chk:drch-turan
1. Phép nhúng đưa $A$ vào $U$ rồi đưa mỗi đỉnh của $B$ tới một đỉnh kề chung chưa dùng. Ở bước cuối, có $a + b - 1$ đỉnh đã dùng. Nếu chỉ có $a$ đỉnh kề chung thì tất cả chúng có thể đã bị dùng.
2. Ở bước lấy $s$ đỉnh của $U$. Với $a = 1$, tập $U$ có thể có ít hơn $s$ đỉnh, và khi đó tính chất của $U$ đúng một cách hiển nhiên (@pit:drch-small-u).
3. Ở đây $a = 1$, $b = 2$ và $r = 1$, nên $h = 3$ và $\operatorname{ex}(n, P_3) < 3n$. Một đồ thị không có đường đi 3 đỉnh có bậc lớn nhất không quá 1, nên nó là một cặp ghép, và giá trị thật là $\lfloor n/2 \rfloor$.
:::

::: answer chk:drch-ramsey
1. Cho $H$ có $k$ đỉnh. Khi đó $K_{k-1}$ có quá ít đỉnh để chứa một bản sao của $H$, nên không cách tô màu nào của $K_{k-1}$ có bản sao đơn sắc. Vậy $r(H) > k - 1$.
2. Tập $S_w$ là ảnh của các đỉnh kề của $w$ trong số $w_1, \dots, w_{i-1}$. Đỉnh $w$ có không quá $d$ đỉnh kề, và $w_i$ là một trong số đó, nằm ngoài danh sách này.
3. $2^{3d} < d \, 2^{2d+3}$ khi và chỉ khi $2^d < 8d$, nghĩa là khi $d \le 5$. Với $Q_{10}$, hệ quả cho $10 \cdot 2^{23} = 83\,886\,080$, còn $2^{30} = 1\,073\,741\,824$. Vậy hệ quả tốt hơn.
:::

::: answer chk:drch-embedding
1. Ở bước đặt $S$ vào một tập $R$ gồm đúng $r$ đỉnh của $U$. Giả thiết chỉ nói về các tập $r$ đỉnh.
2. Mỗi đỉnh kề chung chưa dùng của ảnh các đỉnh kề của $b_j$. Giả thiết đúng với mọi $r$ đỉnh của $U$, nên chứng minh không cần tính chất nào của ánh xạ trên $A$ ngoài tính đơn ánh.
3. Các đỉnh kề của $b_3$ là $a_3$ và $a_1$, với ảnh $u_3$ và $u_1$. Đỉnh $w_1$ không kề với $u_3$. Đỉnh $w_2$ là một đỉnh kề chung, nhưng $b_2$ đã dùng nó. Vậy đỉnh kề chung chưa dùng đầu tiên là $w_3$.
:::

::: answer chk:drch-subdivisions
1. Mỗi cạnh của phép chia nhỏ bậc 1 nối một đỉnh của $F$ với một đỉnh mới. Vậy các đỉnh của $F$ tạo thành một phần và các đỉnh mới tạo thành phần kia. Mỗi đỉnh mới có bậc 2.
2. Một đồ thị có $n$ đỉnh có không quá $\binom{n}{2} < n^2/2$ cạnh, nên $\varepsilon n^2 < n^2/2$. Vì $0 < \varepsilon < 1$, các lũy thừa $\varepsilon^t$ dần tới 0, và có một $t$ với $\varepsilon^t \le \sqrt{2/n}$.
3. $\varepsilon^{3/2} \sqrt{n} = \frac{1}{8} \cdot 1000 = 125$. Vậy định lý cho phép chia nhỏ bậc 1 của $K_k$ với mỗi $k \le 125$.
:::

::: answer chk:drch-limits
1. Mỗi đồ thị con của $C_6$ có bậc lớn nhất không quá 2, nên nó có một đỉnh bậc không quá 2. Chu trình độ dài 6 là đồ thị hai phía, và mỗi đỉnh ở một phần có bậc 2. Vậy @thm:drch-turan-bipartite với $r = 2$ cho $\operatorname{ex}(n, C_6) < 6 n^{3/2}$.
2. Bậc của mỗi đỉnh trong một đồ thị con không vượt quá bậc của nó trong đồ thị, nên không quá $\Delta$. Vậy bậc nhỏ nhất của đồ thị con không quá $\Delta$.
3. $r(Q_6) \le 6 \cdot 2^{15} = 196\,608$. Hằng số $c(r)$ của Lee phụ thuộc vào độ suy biến $r$, và $Q_d$ là $d$-suy biến. Vậy hằng số tăng theo $d$.
:::

## Bài tập

::: solution exr:drch-numbers
Số hạng thứ nhất là $1000 \cdot 0.3^t$, và số hạng thứ hai là $499\,500 \cdot 0.01^t$. Các hiệu là $300 - 4995 = -4695$ với $t = 1$, rồi $90 - 49.95 = 40.05$, $27 - 0.4995 = 26.5005$, $8.1 - 0.005 = 8.095$ và $2.43 - 0.00005 = 2.43$. Vậy $t = 2$ là tốt nhất. @thm:drch-lemma với $a = 40$ cho một tập ít nhất 40 đỉnh trong đó mỗi 2 đỉnh có ít nhất 10 đỉnh kề chung. Chứng minh cho 41.
:::

::: solution exr:drch-cube-degrees
Hình lập phương $Q_4$ có $2^4 = 16$ đỉnh, mỗi đỉnh bậc 4, và $16 \cdot 4/2 = 32$ cạnh. Mỗi phần có 8 đỉnh. @cor:drch-cube cho $r(Q_4) \le 4 \cdot 2^{11} = 8192$, còn $2^{3d} = 2^{12} = 4096$. Vậy cận $2^{3d}$ tốt hơn với $Q_4$.
:::

::: solution exr:drch-subdivision-count
Phép chia nhỏ bậc 1 của $K_k$ có $k$ đỉnh của $K_k$ và một đỉnh mới trên mỗi cạnh trong $\binom{k}{2}$ cạnh. Vậy nó có $k + k(k-1)/2 = k(k+1)/2$ đỉnh. Mỗi cạnh của $K_k$ trở thành 2 cạnh, nên nó có $k(k - 1)$ cạnh. Với $k = 5$, ta được 15 đỉnh và 20 cạnh, như trong @fig:drch-subdivision. Cuối cùng, $k(k+1)/2 \le k^2$ tương đương với $k + 1 \le 2k$, đúng với $k \ge 1$.
:::

::: solution exr:drch-common-q3
Hai đỉnh có khoảng cách 1 hoặc 3 khác nhau ở một số lẻ vị trí, nên chúng nằm ở hai phần khác nhau. Một đỉnh kề chung sẽ phải nằm trong phần của từng đỉnh, điều này không thể. Vậy chúng không có đỉnh kề chung nào. Hai đỉnh có khoảng cách 2 khác nhau ở hai vị trí, chẳng hạn $i$ và $j$. Một đỉnh kề chung khác mỗi đỉnh đó ở một vị trí. Vậy nó là một trong hai từ khác từ thứ nhất chỉ ở vị trí $i$ hoặc chỉ ở vị trí $j$, và có đúng 2 từ như vậy. 4 từ có trọng số chẵn $000, 011, 101, 110$ khác nhau ở đúng 2 vị trí với mỗi cặp, nên mỗi cặp có đúng 2 đỉnh kề chung.
:::

::: solution exr:drch-embedding-tight
Đưa $A$ vào $U$ bằng một đơn ánh, và ánh xạ $b_1, \dots, b_b$ theo thứ tự. Ở bước $j$, đặt $S = f(N(b_j))$, và gọi $R$ là một tập $r$ đỉnh của $U$ chứa $S$. Khi đó $\lvert N(S) \rvert \ge \lvert N(R) \rvert \ge a + b - 1$. Đến lúc này có $a + j - 1$ đỉnh đã dùng.

Nếu $S$ khác rỗng thì không đỉnh nào của $S$ nằm trong $N(S)$, vì không đỉnh nào kề với chính nó. Các đỉnh của $S$ đã được dùng, nên có không quá $a + j - 1 - \lvert S \rvert \le a + j - 2$ đỉnh đã dùng nằm trong $N(S)$. Vì $j \le b$, số này nhỏ hơn $a + b - 1$, và $N(S)$ có một đỉnh chưa dùng. Nếu $S$ rỗng thì $N(S) = V(G)$. Tập $R$ và các đỉnh kề chung của nó rời nhau, nên $G$ có ít nhất $r + a + b - 1 \ge a + b > a + j - 1$ đỉnh. Lại có một đỉnh chưa dùng. Phần còn lại của chứng minh không đổi.

Về ví dụ, cho $H = K_2$ với $a = b = r = 1$, để $a + b - 2 = 0$. Cho $G$ có một đỉnh và không có cạnh, và đặt $U = V(G)$. Khi đó $\lvert U \rvert \ge \max(a, r)$, và mỗi đỉnh của $U$ có ít nhất 0 đỉnh kề chung. Nhưng $G$ không có cạnh, nên nó không chứa $K_2$.
:::

::: solution exr:drch-kst-compare
Với $s = 2$, hằng số của @prop:drch-kst-again là $\frac{1}{2} (t^2/2 + 2)^{1/2}$.

| $t$ | @prop:drch-kst-again | $h = 2 + t$ | @thm:tur-kst |
| --- | --- | --- | --- |
| 2 | 1 | 4 | 0.5 |
| 3 | 1.275 | 5 | 0.707 |
| 10 | 3.606 | 12 | 1.5 |

Cận của Kővári, Sós và Turán tốt nhất trong mỗi trường hợp, hơn mệnh đề một thừa số từ 1.8 đến 2.4. Định lý tổng quát mất thêm một thừa số từ 3 đến 4, vì nó không dùng cấu trúc của $K_{2,t}$.
:::

::: solution exr:drch-ramsey-families
Với $k \ge 2$, chu trình $C_{2k}$ là đồ thị hai phía, có $n = 2k$ đỉnh và bậc lớn nhất 2. Định lý cho $r(C_{2k}) \le 2 \cdot 2^5 \cdot 2k = 128 k$. Đồ thị $K_{s,s}$ là đồ thị hai phía, có $n = 2s$ đỉnh và bậc lớn nhất $s$. Vậy $r(K_{s,s}) \le s \, 2^{s+3} \cdot 2s = s^2 \, 2^{s+4}$. Cận trên này lớn hơn cận dưới $2s$ một thừa số $s \, 2^{s+3}$, là hàm mũ theo $s$.
:::

::: solution exr:drch-r-c4
*Cận trên.* Tô các cạnh của $K_6$ bằng màu đỏ và màu xanh, và giả sử không có $C_4$ đơn sắc. Một đỉnh $v$ có 5 cạnh, nên có 3 cạnh cùng một màu, chẳng hạn màu đỏ, nối tới $a$, $b$ và $c$. Nếu hai cạnh của tam giác $abc$ màu đỏ, chẳng hạn $ab$ và $ac$, thì $v b a c$ là một $C_4$ đỏ. Vậy ít nhất hai cạnh của tam giác màu xanh, và ta có thể đặt tên chúng là $ab$ và $ac$.

Gọi $x$ và $y$ là hai đỉnh còn lại. Nếu $x$ có cạnh đỏ tới hai trong số $a, b, c$, chẳng hạn $p$ và $q$, thì $v p x q$ là một $C_4$ đỏ. Vậy $x$ có cạnh xanh tới ít nhất hai trong số $a, b, c$. Nếu chúng đi tới $b$ và $c$ thì $x b a c$ là một $C_4$ xanh. Vậy $x$ có một cạnh xanh tới $a$ và tới đúng một trong hai đỉnh $b, c$, và một cạnh đỏ tới đỉnh kia. Điều tương tự đúng với $y$. Nếu $x$ và $y$ có cạnh xanh tới cùng một đỉnh $z \in \{b, c\}$ thì $x a y z$ là một $C_4$ xanh. Vậy ta có thể giả sử $xb$, $yc$ màu xanh và $xc$, $yb$ màu đỏ.

Nếu $xy$ màu xanh thì $x y c a$ là một $C_4$ xanh. Vậy $xy$ màu đỏ. Nếu $vx$ màu đỏ thì $v x y b$ là một $C_4$ đỏ. Nếu $vy$ màu đỏ thì $v y x c$ là một $C_4$ đỏ. Vậy $vx$ và $vy$ màu xanh, và $v x a y$ là một $C_4$ xanh. Trường hợp nào cũng dẫn tới mâu thuẫn, nên $r(C_4) \le 6$.

*Cận dưới.* Phần bù của chu trình độ dài 5 trong $K_5$ lại là một chu trình độ dài 5. Tô một chu trình màu đỏ và chu trình kia màu xanh. Bốn đỉnh của một chu trình độ dài 5 cảm sinh một đường đi có 3 cạnh, nên chu trình độ dài 5 không chứa $C_4$. Vậy $r(C_4) > 5$, và $r(C_4) = 6$.

Định lý với $n = 4$ và $\Delta = 2$ cho $r(C_4) \le 2 \cdot 2^5 \cdot 4 = 256$.
:::

::: solution exr:drch-subdivision-turan
Phép chia nhỏ bậc 1 $F'$ là đồ thị hai phía. Một phần là $V(F)$, với $a = f \ge 1$ đỉnh, và phần kia chứa $q$ đỉnh mới, mỗi đỉnh có 2 đỉnh kề. Vậy @thm:drch-turan-bipartite áp dụng được với $r = 2$ và $h = f + q$, và nó cho $\operatorname{ex}(n, F') < (f + q) \, n^{3/2}$. Với $F$ cố định, thừa số $f + q$ là một hằng số, nên $\operatorname{ex}(n, F') = O(n^{3/2})$.
:::

::: solution exr:drch-subdivision-random
1. Đồ thị $K_{2t+2}$ có $2t + 2$ đỉnh và $\binom{2t+2}{2} = (t + 1)(2t + 1)$ cạnh. Vậy phép chia nhỏ bậc 1 có $v = (2t + 2) + (t + 1)(2t + 1) = (t + 1)(2t + 3)$ đỉnh và $e = 2 (t + 1)(2t + 1) = (2t + 2)(2t + 1)$ cạnh.
2. Mỗi bản sao là ảnh của ít nhất một đơn ánh từ $v$ đỉnh vào $n$ đỉnh của $G(n, p)$ biến cạnh thành cạnh. Có không quá $n^v$ ánh xạ như vậy, và mỗi ánh xạ đưa $e$ cạnh tới $e$ cặp phân biệt, và tất cả các cặp này là cạnh với xác suất $p^e$. Vậy số trung bình các bản sao không quá $n^v p^e$. Số mũ của $n$ là
$$ v - e \, \frac{t + 1}{2t} = (t + 1) \left( 2t + 3 - \frac{(t + 1)(2t + 1)}{t} \right) = (t + 1) \cdot \frac{-1}{t} = -\frac{t + 1}{t} . $$
3. Gọi $X$ là số bản sao. Theo bất đẳng thức Markov, $\mathbb{P}(X \ge 1) \le \mathbb{E}[X] \le n^{-(t+1)/t}$. Vậy $G(n, p)$ không có bản sao nào với xác suất ít nhất $1 - n^{-(t+1)/t}$.
:::

::: solution exr:drch-lean-degrees
Với phần 1, `cliqueFree_of_card_lt` cho khẳng định thứ nhất, và khẳng định thứ hai suy ra bằng phản chứng. Một bản sao của $H$ trong $K_N$ cần $\lvert V(H) \rvert$ đỉnh phân biệt, giống như một clique, nên $r(H) \ge \lvert V(H) \rvert$. Với phần 2, bổ đề `pow_sum_div_card_le_sum_pow` của Mathlib phát biểu $\bigl( \sum_{i \in s} f(i) \bigr)^{t+1} / \lvert s \rvert^t \le \sum_{i \in s} f(i)^{t+1}$ với $f \ge 0$ trên một tập hữu hạn $s$. Ta áp dụng nó cho các bậc trên tập mọi đỉnh.

```lean
import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Basic.Real.Basic

open SimpleGraph Finset

/-- A graph on fewer than `n` vertices has no clique with `n` vertices. -/
example {V : Type*} [Fintype V] (G : SimpleGraph V) (n : ℕ) (h : Fintype.card V < n) :
    G.CliqueFree n :=
  cliqueFree_of_card_lt h

/-- So a graph with a clique of `n` vertices has at least `n` vertices. -/
example {V : Type*} [Fintype V] (G : SimpleGraph V) (n : ℕ) (h : ¬ G.CliqueFree n) :
    n ≤ Fintype.card V := by
  by_contra hn
  exact h (cliqueFree_of_card_lt (not_le.mp hn))

/-- The Jensen step of the lemma: the sum of the `(t+1)`-th powers of the degrees is at least
`(∑ d(v))^(t+1) / n^t`. -/
example {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (t : ℕ) :
    (∑ v, (G.degree v : ℝ)) ^ (t + 1) / (Fintype.card V : ℝ) ^ t ≤
      ∑ v, (G.degree v : ℝ) ^ (t + 1) := by
  have h := pow_sum_div_card_le_sum_pow (s := (univ : Finset V))
    (f := fun v => (G.degree v : ℝ)) (fun v _ => by positivity) t
  simpa only [card_univ] using h

/-- With the degree sum: `(2 e)^(t+1) / n^t ≤ ∑ d(v)^(t+1)`. -/
example {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (t : ℕ) :
    (2 * (#G.edgeFinset : ℝ)) ^ (t + 1) / (Fintype.card V : ℝ) ^ t ≤
      ∑ v, (G.degree v : ℝ) ^ (t + 1) := by
  have h := pow_sum_div_card_le_sum_pow (s := (univ : Finset V))
    (f := fun v => (G.degree v : ℝ)) (fun v _ => by positivity) t
  have hs : (∑ v, (G.degree v : ℝ)) = 2 * (#G.edgeFinset : ℝ) := by
    exact_mod_cast G.sum_degrees_eq_twice_card_edges
  rw [card_univ, hs] at h
  exact h
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib. Chia bất đẳng thức cuối cho $n^{t+1}$, đặt $2e = nd$ và viết $t$ thay cho $t + 1$; nó trở thành $\sum_v (d(v)/n)^t \ge d^t / n^{t-1}$. Đây là bước $\mathbb{E} \lvert A \rvert \ge d^t / n^{t-1}$ trong chứng minh của @thm:drch-lemma, với $t \ge 1$.
:::

::: solution exr:drch-compute-t
Đồ thị được rút bằng bộ sinh `rand.NewPCG(2026, 2)`, và nó có 4890 cạnh. Tập $T$ với hạt giống $s$ được rút bằng `rand.NewPCG(s, 2)`, với $s = 1, \dots, 40$. Chương trình cho các giá trị sau.

| $t$ | cận @eq:drch-bipartite | trung bình của $\lvert A \rvert$ | trung bình của $\lvert U \rvert$ |
| --- | --- | --- | --- |
| 1 | $-446.10$ | 48.67 | 48.58 |
| 2 | $-25.59$ | 23.50 | 23.50 |
| 3 | 6.74 | 11.97 | 11.97 |
| 4 | 5.22 | 5.45 | 5.45 |
| 5 | 2.75 | 2.62 | 2.62 |

Giá trị $t = 1$ cho các tập lớn nhất, và hầu như không đỉnh nào bị bỏ. Cận âm khi $t = 1$ và $t = 2$, và lớn nhất tại $t = 3$. Vậy cận là một chỉ dẫn kém để chọn $t$ tốt nhất. Nó tính mọi cặp như thể chúng đều xấu, trong khi ở đồ thị này hầu như không cặp nào có ít hơn 10 đỉnh kề chung. Với $t = 5$, trung bình của 40 lần chạy thấp hơn cận một chút. Cận là cận cho kỳ vọng, và trung bình của 40 lần chạy khác kỳ vọng do ngẫu nhiên.
:::

::: solution exr:drch-no-repetition
1. Tập $S$ nằm trong $A$ khi và chỉ khi $T \subseteq N(S)$. Có $\binom{\lvert N(S) \rvert}{t}$ tập $T$ như vậy trong số $\binom{n}{t}$ tập. Viết $k = \lvert N(S) \rvert \le n$. Khi đó
$$ \frac{\binom{k}{t}}{\binom{n}{t}} = \prod_{i=0}^{t-1} \frac{k - i}{n - i} \le \left( \frac{k}{n} \right)^t , $$
vì $(k - i)/(n - i) \le k/n$ với $0 \le i < t$. Nếu $k < t$ thì cả hai vế của đẳng thức thứ nhất đều bằng 0.
2. Một đỉnh $v$ nằm trong $A$ khi $T \subseteq N(v)$, với xác suất $\binom{d(v)}{t} / \binom{n}{t}$. Theo tính tuyến tính, $\mathbb{E} \lvert A \rvert = \sum_v \binom{d(v)}{t} / \binom{n}{t}$. Một tập xấu có $\lvert N(S) \rvert < m$, nên theo phần 1 nó nằm trong $A$ với xác suất không quá $(m/n)^t$. Vậy $\mathbb{E}[Z] \le \binom{n}{r} (m/n)^t$. Cố định $T$ với $\lvert A \rvert - Z \ge \mathbb{E} [\lvert A \rvert - Z]$, và bỏ một đỉnh khỏi mỗi tập xấu trong $A$, như trong chứng minh của @thm:drch-lemma.
3. Với một đồ thị $d$-chính quy, phần 1 với $k = d$ cho $\sum_v \binom{d}{t} / \binom{n}{t} \le n (d/n)^t = d^t / n^{t-1}$. Các số hạng thứ hai như nhau. Vậy cận của bổ đề, với cách chọn có lặp lại, ít nhất cũng lớn bằng.
:::

::: solution exr:drch-bipartite-host
Áp dụng @eq:drch-bipartite với $t = r$, $m = h$ và $a = h$. Vì $e \ge 2h \, n^{2 - 1/r}$, số hạng thứ nhất là $n (e/n^2)^r \ge n (2h)^r n^{-1} = (2h)^r$. Số hạng thứ hai không quá $h^r / r!$. Vậy vế trái ít nhất là $h^r (2^r - 1/r!) \ge h^r \ge h$. Do đó $X$ có một tập $U$ gồm ít nhất $h$ đỉnh trong đó mỗi $r$ đỉnh có ít nhất $h = a + b$ đỉnh kề chung trong $Y$.

Bây giờ làm theo chứng minh của @lem:drch-embedding. Vì $\lvert U \rvert \ge h \ge a \ge r$, ta đưa $A$ vào $U$. Lần lượt với mỗi $b_j$, gọi $S$ là tập ảnh của các đỉnh kề của nó, và đặt $S$ vào một tập $R$ gồm $r$ đỉnh của $U$. Khi đó $R$ có ít nhất $a + b$ đỉnh kề chung trong $Y$, và $S$ cũng vậy. Nếu $S$ rỗng, lấy toàn bộ $Y$, tập này có ít nhất $a + b$ đỉnh. Chỉ có $j - 1 < b$ đỉnh của $Y$ đã dùng, nên ta có thể đưa $b_j$ tới một đỉnh chưa dùng. Ánh xạ là đơn ánh, $A$ đi vào $X$ và $B$ đi vào $Y$.
:::

::: solution exr:drch-cube-basic
Viết $D$ cho bậc trung bình của $G$. Màu có nhiều cạnh hơn có ít nhất $\frac{1}{2} \binom{N}{2}$ cạnh, nên $D \ge (N - 1)/2$. Vế trái của @eq:drch-condition tăng theo $D$. Vì $t \le (3d + 1)/2$, số hạng thứ nhất của nó ít nhất là
$$ \frac{1}{N^{t-1}} \left( \frac{N - 1}{2} \right)^t = N \, 2^{-t} \left( 1 - \frac{1}{N} \right)^t \ge 2^{(3d - 1)/2} \left( 1 - \frac{t}{N} \right) . $$
Với $d \ge 2$ ta có $t/N \le 3/64$, và $2^{(3d - 1)/2} = 2^{d-1} \, 2^{(d+1)/2} \ge 2^{d-1} \, 2^{3/2}$. Vậy số hạng thứ nhất ít nhất là $2^{d-1} \cdot 2^{3/2} \cdot 61/64 > 2.69 \cdot 2^{d-1}$.

Vì $t \ge 3d/2$, số hạng thứ hai không quá
$$ \frac{N^d}{d!} \left( \frac{2^d}{2^{3d}} \right)^t = \frac{2^{3d^2 - 2dt}}{d!} \le \frac{1}{d!} \le \frac{1}{2} . $$
Vậy vế trái lớn hơn $2.69 \cdot 2^{d-1} - 1/2 \ge 2^{d-1}$, và @eq:drch-condition đúng với $r = d$, $m = 2^d$ và $a = 2^{d-1}$.

Theo @thm:drch-lemma, $G$ có một tập $U$ gồm ít nhất $2^{d-1}$ đỉnh trong đó mỗi $d$ đỉnh có ít nhất $2^d$ đỉnh kề chung. Gọi $A$ là các từ có trọng số chẵn và $B$ là các từ có trọng số lẻ. Khi đó $a = b = 2^{d-1}$, mỗi đỉnh của $B$ có $d$ đỉnh kề, và $a + b = 2^d$. Ngoài ra $2^{d-1} \ge d$, nên $\lvert U \rvert \ge \max(a, d)$. Theo @lem:drch-embedding, $G$ chứa $Q_d$. Vậy mỗi cách tô 2 màu $K_N$ đều có một $Q_d$ đơn sắc, và $r(Q_d) \le 2^{3d}$.
:::

::: solution exr:drch-subdivision-general
Làm theo chứng minh của @thm:drch-subdivision với $r = 2$, $a = f$ và $m = f + q \le \varepsilon^3 n$. Như ở đó, $\varepsilon < 1/2$, và với cùng $t$ và $y = \varepsilon^t$, vế trái của @eq:drch-condition ít nhất là $n y$. Nếu $t = 1$ thì $n y = \varepsilon n \ge \varepsilon \sqrt{n} \ge f$. Nếu $t \ge 2$ thì $n y > \varepsilon \sqrt{2n} > \varepsilon \sqrt{n} \ge f$. Vậy @thm:drch-lemma cho một tập $U$ gồm ít nhất $f \ge 2$ đỉnh trong đó mỗi 2 đỉnh có ít nhất $f + q$ đỉnh kề chung. Phép chia nhỏ bậc 1 của $F$ là đồ thị hai phía với hai phần có $f$ và $q$ đỉnh, và mỗi đỉnh mới có 2 đỉnh kề. Theo @lem:drch-embedding, $G$ chứa nó.
:::

::: solution exr:drch-degenerate-embed
Cho $H$ có hai phần $V_1$ và $V_2$. Vì $H$ là $r$-suy biến, ta có thể liệt kê các đỉnh của nó sao cho mỗi đỉnh có không quá $r$ đỉnh kề đứng trước nó trong danh sách. Để tìm danh sách, lặp lại việc bỏ một đỉnh bậc không quá $r$, rồi lấy thứ tự ngược lại. Ánh xạ các đỉnh theo thứ tự này, các đỉnh của $V_1$ vào $U_1$ và các đỉnh của $V_2$ vào $U_2$.

Cho $v \in V_k$ là đỉnh kế tiếp, và gọi $S$ là tập ảnh của các đỉnh kề đứng trước của nó. Các đỉnh kề này nằm trong $V_{3-k}$, nên $S \subseteq U_{3-k}$ và $\lvert S \rvert \le r$. Theo giả thiết cho $3 - k$, tập $S$ có ít nhất $n$ đỉnh kề chung trong $U_k$. Điều này bao gồm cả $S = \emptyset$, nên $U_k$ có ít nhất $n$ đỉnh. Có ít hơn $n$ đỉnh đã dùng, nên ta có thể đưa $v$ tới một đỉnh kề chung chưa dùng của $S$. Khi đó mỗi cạnh từ $v$ tới một đỉnh đứng trước đi tới một cạnh của $G$, và mỗi cạnh của $H$ được xử lý khi đầu mút sau của nó được ánh xạ.
:::

::: hint exr:drch-tight-subdivision
Với phần thứ nhất, liệt kê các cặp của $U$ thành $p_1, p_2, \dots$ theo số đỉnh kề chung nằm ngoài $U$ của chúng, từ nhỏ đến lớn. Nếu $p_i$ có ít hơn $i$ đỉnh như vậy thì $p_1, \dots, p_i$ sẽ là $i$ cặp có ít hơn $i$ đỉnh, điều mà giả thiết loại trừ. Vậy $p_i$ có ít nhất $i$ đỉnh kề chung nằm ngoài $U$, và không quá $i - 1$ đỉnh trong số đó đã được $p_1, \dots, p_{i-1}$ dùng. Chọn một đỉnh chưa dùng làm đỉnh giữa của $p_i$.

Với phần thứ hai, chọn $T$ như trong chứng minh của @thm:drch-lemma. Với mỗi $i$, số trung bình các cặp trong $A$ có ít hơn $i$ đỉnh kề chung không quá $\binom{n}{2} (i/n)^t$. Fox và Sudakov cộng các số đếm này với những trọng số thích hợp và xóa đi vài đỉnh [@foxsudakov2011, Theorem 8.1].
:::
