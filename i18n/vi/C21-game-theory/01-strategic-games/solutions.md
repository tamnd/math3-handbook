---
title: "Lời giải"
source: content/C21-game-theory/01-strategic-games/solutions.md
source_hash: "1dc4bfe3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sgam-opening
1. Không. Khi người chơi cột chơi $D$, bây giờ hàng $C$ cho $2$ và hàng $D$ cho $1$, nên ở đó $C$ tốt hơn.
2. Bốn ô có các xác suất $pq$, $p(1 - q)$, $(1 - p) q$ và $(1 - p)(1 - q)$. Vậy lợi ích là $pq - p(1 - q) - (1 - p) q + (1 - p)(1 - q) = (2p - 1)(2q - 1)$.
3. Nhà hát opera cho $2 \cdot \frac14 = \frac12$ và trận bóng cho $1 \cdot \frac34 = \frac34$. Vậy trận bóng cho nhiều hơn.
:::

::: answer chk:sgam-games
1. Người chơi cột được $3$ tại $(C, C)$, $5$ tại $(C, D)$, $0$ tại $(D, C)$ và $1$ tại $(D, D)$. Vậy $u_2 = 3pq + 5p(1 - q) + (1 - p)(1 - q) = -pq + 4p - q + 1$.
2. Nó có $2 \cdot 3 \cdot 4 = 24$ bộ chiến lược thuần. Tập các bộ chiến lược hỗn hợp là $\Delta_2 \times \Delta_3 \times \Delta_4$, có số chiều $1 + 2 + 3 = 6$.
3. Với $y = (\frac13, \frac23)$, hàng $O$ cho $2 \cdot \frac13 = \frac23$ và hàng $F$ cho $1 \cdot \frac23 = \frac23$. Theo phần 2 của @prop:sgam-multilinear, mọi $x = (p, 1 - p)$ đều cho $\frac23$, nên mỗi $x$ là một phản ứng tốt nhất.
:::

::: answer chk:sgam-dominance
1. Tổ hợp cho $(4p, 4 - 4p)$. Nó tốt hơn $(1, 1)$ khi và chỉ khi $4p > 1$ và $4 - 4p > 1$, tức là $\frac14 < p < \frac34$.
2. Không hàng nào bị loại đầu tiên: $T$ là hàng tốt nhất duy nhất khi đối thủ chơi $L$, $B$ khi đối thủ chơi $C$ và $M$ khi đối thủ chơi $R$, nên không hàng nào là chiến lược không bao giờ là phản ứng tốt nhất. Chiến lược bị loại đầu tiên là cột $R$, mà $L$ trội ngặt.
3. Có. Trong trò chơi cho thấy rằng với sự trội yếu thì thứ tự là quan trọng, hàng $B$ bị $M$ trội yếu, nhưng $B$ là một phản ứng tốt nhất với niềm tin đặt toàn bộ trọng số lên $R$.
:::

::: answer chk:sgam-nash
1. Các cân bằng thuần là $(1, 1)$ và $(2, 2)$. Theo @prop:sgam-two-by-two-odd với $e_1 = 1$, $f_1 = -1$, $e_2 = 1$ và $f_2 = -1$, cân bằng còn lại duy nhất là $x = y = (\frac12, \frac12)$.
2. Theo @eq:sgam-support, chúng bằng nhau, và chúng bằng phần tử lớn nhất của $A y$.
3. Không. Người chơi hàng được lợi khi đổi sang $D$: $5 > 3$.
:::

::: answer chk:sgam-two-by-two
1. $e_1 = 6 - 7 = -1$, $f_1 = 2 - 0 = 2$, $e_2 = 6 - 7 = -1$ và $f_2 = 2 - 0 = 2$. Khi đó $e_1 f_1 < 0$, $e_2 f_2 < 0$ và $e_1 e_2 > 0$, nên trò chơi có ba cân bằng.
2. Cho $p$ và $q$ là các xác suất của $C$. Mỗi người chơi chọn $D$ trước mọi chiến lược của đối thủ, nên mỗi đồ thị là một cạnh của hình vuông: $p = 0$ với người chơi hàng và $q = 0$ với người chơi cột. Chúng chỉ gặp nhau tại $(0, 0)$, tức là bộ chiến lược $(D, D)$.
3. Lấy $A = \begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$ và $B = A$. Khi đó $e_1 = 0$, cột $1$ trội ngặt cột $2$, và người chơi hàng bàng quan trước mọi chiến lược của đối thủ. Mọi $(p, 1)$ đều là một cân bằng.
:::

::: answer chk:sgam-potential
1. Lấy $\Phi(O, O) = 2$, $\Phi(O, F) = 1$, $\Phi(F, O) = 0$ và $\Phi(F, F) = 2$. Với người chơi hàng, việc đổi từ $O$ sang $F$ cho $0 - 2 = -2$ khi đối thủ chơi $O$ và $1 - 0 = 1$ khi đối thủ chơi $F$, và $\Phi$ thay đổi $0 - 2$ và $2 - 1$. Với người chơi cột, việc đổi từ $O$ sang $F$ cho $-1$ khi đối thủ chơi $O$ và $2$ khi đối thủ chơi $F$, và $\Phi$ thay đổi $1 - 2$ và $2 - 0$.
2. Các tải là $n_a = 2$ và $n_b = n_c = n_d = 1$. Vậy $P = (1 + 2) + 1 + 1 + 4 = 9$.
3. Có. Trên $s \to A \to t$, mỗi người lái xe mất $21 + 45 = 66$ phút, và một người chuyển sang $s \to B \to t$ mất $45 + 1901/100 = 64.01$ phút.
:::

::: answer chk:sgam-continuous
1. Theo @prop:sgam-cournot, mỗi hãng sản xuất $q^* = 9/4$, và giá là $(10 + 3)/4 = \frac{13}{4}$.
2. Tại $(5, 5)$, hãng $2$ bán $\frac52$ và được $3 \cdot \frac52 = 7.5$. Ở giá $4$, hãng này bán $6$ và được $2 \cdot 6 = 12$.
3. Không. Mỗi ứng cử viên nhận $\frac12$. Ứng cử viên $1$ dịch đến $\frac12$ và nhận $\frac58$; cũng vậy, ứng cử viên $2$ được lợi nhờ dịch đến $\frac12$.
:::

::: answer chk:sgam-interpretations
1. Chỉ có $B$ và $C$. Theo @prop:sgam-rationalizable, các chiến lược hợp lý hóa được là các chiến lược của $X^\infty = \{ B \} \times \{ C \}$.
2. Lấy $Z_1 = \{ O \}$ và $Z_2 = \{ O \}$. Mỗi $O$ là một phản ứng tốt nhất với niềm tin rằng người kia chơi $O$.
3. Chỉ có $D$, với mỗi người chơi. $C$ bị trội ngặt, nên nó không nằm trong $X^\infty$.
:::

::: answer chk:sgam-next
1. @thm:sgam-never-best-response, và qua nó là @thm:sgam-iterated-elimination, @prop:sgam-survive và @prop:sgam-rationalizable.
2. Định lý Nash, @thm:sgam-nash.
:::

## Bài tập

::: solution exr:sgam-chicken
Tại $(S, G)$, người chơi hàng được $2$, và việc đổi sang $G$ cho $0$; người chơi cột được $7$, và việc đổi sang $S$ cho $6$. Vậy $(S, G)$ là một cân bằng, với các lợi ích $(2, 7)$, và $(G, S)$ cũng vậy, với $(7, 2)$. Tại $(S, S)$, việc đổi sang $G$ cho $7 > 6$, và tại $(G, G)$, việc đổi sang $S$ cho $2 > 0$. Như trong câu tự kiểm tra thứ nhất của @sec:sgam-two-by-two, $e_1 = e_2 = -1$ và $f_1 = f_2 = 2$, nên @prop:sgam-two-by-two-odd cho thêm một cân bằng, với $p^* = q^* = \frac23$ trên $S$. Ở đó $S$ cho $6 \cdot \frac23 + 2 \cdot \frac13 = \frac{14}{3}$ và $G$ cho $7 \cdot \frac23 = \frac{14}{3}$, nên các lợi ích là $(\frac{14}{3}, \frac{14}{3})$.
:::

::: solution exr:sgam-majority
Tại $(0, 0, 0)$, mỗi người chơi được $1$, và một người chơi đổi sang $1$ sẽ là người duy nhất có lựa chọn đó, nên được $0$. Vậy $(0, 0, 0)$ là một cân bằng, và $(1, 1, 1)$ cũng vậy. Mỗi bộ trong sáu bộ chiến lược còn lại có hai lựa chọn giống nhau và một lựa chọn khác. Người chơi có lựa chọn khác được $0$, và một lần đổi làm cho người đó trùng với đa số, với lợi ích $1$. Vậy có đúng hai cân bằng thuần.
:::

::: solution exr:sgam-mixed-dominator
Tổ hợp cho $(5p, 5 - 5p)$ đối với $L$ và $R$. Nó trội ngặt $M$ khi và chỉ khi $5p > 2$ và $5 - 5p > 2$, tức là $\frac25 < p < \frac35$.
:::

::: solution exr:sgam-pd-general
Khi đối thủ chơi $C$, hàng $D$ cho $\alpha > \beta$, và khi đối thủ chơi $D$, nó cho $\gamma > \delta$. Vậy $D$ trội ngặt $C$ với người chơi hàng, và do tính đối xứng, với cả người chơi cột. Phép loại bỏ loại cả hai $C$ trong một bước và để lại $X^\infty = \{ (D, D) \}$. Theo phần 2 của @prop:sgam-survive, $(D, D)$ là cân bằng duy nhất. Ở đó mỗi người chơi được $\gamma$, còn tại $(C, C)$ mỗi người được $\beta > \gamma$.
:::

::: solution exr:sgam-support-three
Mỗi hàng và mỗi cột của $A$ có tổng bằng $1$. Vậy $A y = \frac13 \mathbf 1$ và $A^{\mathsf T} x = \frac13 \mathbf 1$. Mọi hàng cho người chơi hàng $\frac13$, và mọi cột cho người chơi cột $-\frac13$. Vậy mọi chiến lược thuần đều là một phản ứng tốt nhất, và theo @prop:sgam-support, $(x, y)$ là một cân bằng, với lợi ích $x^{\mathsf T} A y = \frac13$ cho người chơi hàng.

Hàng tốt nhất khi đối thủ chơi các cột $1$, $2$ và $3$ lần lượt là $2$, $3$ và $1$, vì các phần tử lớn nhất của các cột là $a_{21}$, $a_{32}$ và $a_{13}$. Người chơi cột cực tiểu hóa $a_{ij}$, nên cột tốt nhất khi đối thủ chơi các hàng $1$, $2$ và $3$ lần lượt là $2$, $3$ và $1$. Một cân bằng thuần $(i, j)$ cần $i$ tốt nhất đối với $j$ và $j$ tốt nhất đối với $i$. Các phản ứng tốt nhất đi quanh chu trình hàng $1$, cột $2$, hàng $3$, cột $1$, hàng $2$, cột $3$, hàng $1$, nên không cặp $(i, j)$ nào có cả hai tính chất.
:::

::: solution exr:sgam-weak-removes
Tại $(B, R)$, mỗi người chơi được $0$, và một lần đổi của một người chơi lại cho $0$. Vậy $(B, R)$ là một cân bằng. Hàng $T$ cho $(1, 0)$ và $B$ cho $(0, 0)$, nên $T$ trội yếu $B$; cũng vậy, $L$ trội yếu $R$. Loại bỏ $B$, hoặc $R$, hoặc cả hai. Trong mỗi trường hợp, nhiều nhất một bước nữa chỉ để lại $T$ và $L$, vì khi đối thủ chơi hàng $T$ thì cột $L$ cho $1 > 0$, và khi đối thủ chơi cột $L$ thì hàng $T$ cho $1 > 0$. Vậy phép loại bỏ các chiến lược bị trội yếu kết thúc tại $(T, L)$, và cân bằng $(B, R)$ đã mất.
:::

::: solution exr:sgam-three-player-belief
Với niềm tin $\frac12 (U, L) + \frac12 (D, R)$, chiến lược $M_1$ cho $\frac12 \cdot 8 = 4$, $M_2$ cho $\frac12 \cdot 4 + \frac12 \cdot 4 = 4$, $M_3$ cho $4$ và $M_4$ cho $3$. Vậy $M_2$ là một phản ứng tốt nhất, và theo @thm:sgam-never-best-response, nó không bị trội ngặt.

Bây giờ cho người chơi $1$ chọn $U$ với xác suất $p$ và người chơi $2$ chọn $L$ với xác suất $q$, một cách độc lập. Đặt $a = pq$ và $b = (1 - p)(1 - q)$. Khi đó $M_1$ cho $8a$, $M_2$ cho $4a + 4b$, $M_3$ cho $8b$ và $M_4$ cho $3$. Lợi ích của $M_2$ là trung bình cộng của các lợi ích của $M_1$ và $M_3$, nên nó nhiều nhất bằng giá trị lớn hơn trong hai lợi ích đó, và dấu bằng chỉ xảy ra khi $a = b$. Từ $pq = 1 - p - q + pq$ ta được $p + q = 1$, và khi đó $a = p(1 - p) \le \frac14$. Vậy $M_2$ cho $8a \le 2 < 3$, và $M_4$ tốt hơn. Trong mọi trường hợp, $M_2$ không là một phản ứng tốt nhất.
:::

::: solution exr:sgam-potential-decomposition
Cho $\Phi$ là một thế năng chính xác. Theo @eq:sgam-potential, $u_i(t, s_{-i}) - \Phi(t, s_{-i}) = u_i(s) - \Phi(s)$ với mọi $t \in S_i$. Vậy $u_i - \Phi$ không phụ thuộc vào chiến lược của người chơi $i$, và $d_i(s_{-i}) = u_i(s) - \Phi(s)$ được xác định đúng đắn. Ngược lại, nếu $u_i = \Phi + d_i$, thì trong $u_i(t, s_{-i}) - u_i(s)$ hai số hạng $d_i(s_{-i})$ triệt tiêu nhau, và suy ra @eq:sgam-potential.
:::

::: solution exr:sgam-braess-six
Khi chưa có đường mới, mỗi tuyến có $3$ người lái xe. Mỗi người mất $30 + 53 = 83$ phút. Một người đổi tuyến đặt tải $4$ lên cả hai đường của tuyến kia và mất $54 + 40 = 94$ phút. Vậy đây là một cân bằng.

Khi có đường $A \to B$ và hai người lái xe trên mỗi tuyến, các tải là $4$ trên $s \to A$ và trên $B \to t$, và $2$ trên $A \to t$, $s \to B$ và $A \to B$. Mỗi tuyến mất $40 + 52 = 92$ hoặc $40 + 12 + 40 = 92$ phút. Các lần đổi cho các thời gian sau:

| Từ | Đến | Thời gian |
| --- | --- | --- |
| $s A t$ | $s B t$ | $53 + 50 = 103$ |
| $s A t$ | $s A B t$ | $40 + 13 + 50 = 103$ |
| $s B t$ | $s A t$ | $50 + 53 = 103$ |
| $s B t$ | $s A B t$ | $50 + 13 + 40 = 103$ |
| $s A B t$ | $s A t$ | $40 + 53 = 93$ |
| $s A B t$ | $s B t$ | $53 + 40 = 93$ |

Mọi thời gian đều lớn hơn $92$, nên đây là một cân bằng. Đường mới làm mỗi người lái xe đi chậm hơn, từ $83$ lên $92$ phút. Phép kiểm thử `TestExercises` kiểm tra cả hai cân bằng bằng `BetterResponse`.
:::

::: solution exr:sgam-cournot-costs
Chứng minh của phần 1 của @prop:sgam-cournot vẫn đúng khi thay $c$ bằng $c_i$. Vậy một phản ứng tốt nhất dương của hãng $i$ thỏa $2 b q_i = a - c_i - b Q_{-i}$, tức là $b q_i = a - c_i - b Q$. Lấy tổng theo $i$: $b Q = n a - \sum_j c_j - n b Q$, nên $b Q = (n a - \sum_j c_j)/(n + 1)$. Khi đó
$$ b q_i = a - c_i - \frac{n a - \sum_j c_j}{n + 1} = \frac{a - (n + 1) c_i + \sum_j c_j}{n + 1} . $$
:::

::: solution exr:sgam-lp-elimination
Phép kiểm thử `TestRandomElimination` làm việc này cho $30$ trò chơi với một hạt giống cố định, và cả hai phép kiểm tra đều qua. Phép kiểm tra thứ nhất là @thm:sgam-iterated-elimination: mọi dãy loại bỏ cực đại đều kết thúc ở cùng một tập. Phép kiểm tra thứ hai là phần 1 của @prop:sgam-survive: các chiến lược của mỗi cân bằng thuần đều nằm trong $X^\infty$.
:::

::: solution exr:sgam-lean-potential
Lấy một điểm cực đại $s$ của $\Phi$ trên tập hữu hạn các bộ chiến lược. Với mỗi $i$ và $t$, thế năng tại bộ chiến lược đã đổi nhiều nhất bằng $\Phi(s)$, nên theo @eq:sgam-potential, lợi ích không tăng.

```lean
import Mathlib

theorem exists_pure_equilibrium {ι : Type*} [Fintype ι] [DecidableEq ι]
    {S : ι → Type*} [∀ i, Fintype (S i)] [∀ i, Nonempty (S i)]
    (u : ι → (∀ i, S i) → ℝ) (Φ : (∀ i, S i) → ℝ)
    (hΦ : ∀ i (s : ∀ i, S i) (t : S i),
      u i (Function.update s i t) - u i s = Φ (Function.update s i t) - Φ s) :
    ∃ s : ∀ i, S i, ∀ i (t : S i), u i (Function.update s i t) ≤ u i s := by
  obtain ⟨s, -, hs⟩ := Finset.exists_max_image Finset.univ Φ Finset.univ_nonempty
  refine ⟨s, fun i t => ?_⟩
  have h1 := hs (Function.update s i t) (Finset.mem_univ _)
  have h2 := hΦ i s t
  linarith
```
:::

::: solution exr:sgam-bertrand-costs
Viết $\pi_1$ và $\pi_2$ cho các lợi nhuận. Giá $10$ cho lợi nhuận $0$, nên ở một cân bằng thì $\pi_1, \pi_2 \ge 0$. Hàm $f(p) = (p - 2)(10 - p)$ tăng ngặt trên $[2, 6]$.

Giá nguyên. Cho $p_1 < p_2$. Hãng $2$ được $0$. Một giá $p$ với $4 < p < 10$ và $p < p_1$, hoặc $p = p_1$ với $4 < p_1 < 10$, cho hãng này lợi nhuận dương; vậy $p_1 \le 4$. Nếu $p_1 = 2$, hãng $1$ được $0$, và giá $3$ cho hãng này lợi nhuận dương. Vậy $p_1 \in \{ 3, 4 \}$. Hãng $1$ phải cực đại hóa $f$ trên các số nguyên nhỏ hơn $p_2$, và $f$ tăng trên $[2, 6]$, nên $p_2 = p_1 + 1$. Bộ chiến lược $(3, 4)$ cho $\pi_1 = 7$; các giá khác cho hãng $1$ nhiều nhất là $f(4)/2 = 6$ (tại $4$) hoặc $0$ hay ít hơn. Hãng $2$ được $0$ tại $(3, 4)$, và nó chỉ bán được ở một giá nhiều nhất là $3 < 4$, và bị lỗ. Bộ chiến lược $(4, 5)$ cho $\pi_1 = 12$; hãng $1$ được $f(3) = 7$ tại $3$ và $f(5)/2 = 7.5$ tại $5$. Hãng $2$ chỉ bán được ở một giá nhiều nhất là $4$, với lợi nhuận nhiều nhất là $0$. Vậy cả hai bộ chiến lược đều là cân bằng. Cho $p_1 = p_2 = p$. Hãng $2$ cần $p \ge 4$. Nếu $4 \le p \le 9$, hãng $1$ được lợi nhờ đặt giá $p - 1$, vì $f(p - 1) > f(p)/2$ với các $p$ này (các giá trị là $7 > 6$, $12 > 7.5$, $15 > 8$, $16 > 7.5$, $15 > 6$ và $12 > 3.5$). Nếu $p = 10$, hãng $1$ được lợi nhờ đặt giá $6$. Cho $p_2 < p_1$. Khi đó hãng $2$ bán được, nên $p_2 \ge 4$, và hãng $1$ được lợi nhờ đặt giá $p_2 - 1$, với $f(p_2 - 1) > 0$. Vậy các cân bằng thuần đúng là $(3, 4)$ và $(4, 5)$.

Giá thực. Cho $p_1 < p_2$. Như trên, hãng $2$ được lợi trừ khi $p_1 \le 4$. Nếu $p_1 < 2$, hãng $1$ bán lỗ và được lợi nhờ đặt giá $10$. Nếu $2 \le p_1 \le 4$, hãng $1$ được lợi nhờ đặt một giá $p$ với $p_1 < p < \min(p_2, 6)$, vì $f$ tăng ngặt ở đó. Cho $p_1 = p_2 = p$. Hãng $2$ cần $p \ge 4$. Nếu $4 \le p < 10$, hãng $1$ được $f(p)/2$, và một giá thấp hơn $p$ một chút cho gần $f(p) > f(p)/2$. Nếu $p = 10$, hãng $1$ được lợi nhờ đặt giá $6$. Cho $p_2 < p_1$. Khi đó $p_2 \ge 4$, và hãng $1$ được lợi nhờ đặt một giá trong $(2, p_2)$. Vậy không có cân bằng thuần. Trên lưới số nguyên, hãng có chi phí thấp hơn có thể đặt giá thấp hơn đối thủ một đơn vị, nhưng trên tập số thực không có giá nào nhỏ hơn $p_2$ là giá tốt nhất.
:::

::: solution exr:sgam-infinite-elimination
1. Chiến lược $k$ bị $k + 1$ trội ngặt, vì $1 - \frac{1}{k + 1} > 1 - \frac1k$, và $\omega$ bị $2$ trội ngặt. Một cân bằng của một trò chơi một người là một chiến lược có lợi ích lớn nhất. Cận trên đúng của các lợi ích là $1$, và không chiến lược nào đạt được nó.
2. Mỗi chiến lược $k$ bị trội ngặt trong $G_S$, nên một bước có thể loại bỏ tất cả chúng. Khi đó còn lại $\{ \omega \}$. Một trò chơi chỉ có một chiến lược thì không có chiến lược bị trội.
3. Sau khi $\omega$ bị loại, tập còn lại sau hữu hạn bước nữa chứa mọi $k$ kể từ một $K$ nào đó. Mỗi chiến lược $k$ trong tập đó bị trội ngặt bởi chiến lược $k + 1$ hoặc bởi một chiến lược lớn hơn vẫn còn đó. Vậy mỗi bước để lại một tập có chiến lược bị trội, và không tồn tại dãy cực đại nào thuộc loại này.

Định lý giả thiết rằng trò chơi là hữu hạn. Ở đây $S$ là vô hạn. Hai cách loại bỏ kết thúc khác nhau, và cách thứ hai không bao giờ kết thúc.
:::

::: solution exr:sgam-improvement-cycles
Các lợi ích là $(1, 0)$ tại $(1, 1)$, $(2, 0)$ tại $(1, 2)$, $(2, 0)$ tại $(2, 1)$ và $(0, 1)$ tại $(2, 2)$. Người chơi hàng được lợi khi đổi từ $(1, 1)$ sang $(2, 1)$ và từ $(2, 2)$ sang $(1, 2)$. Người chơi cột bàng quan khi đối thủ chơi hàng $1$, và được lợi khi đổi từ $(2, 1)$ sang $(2, 2)$. Không có lần đổi nào khác cho lợi ngặt. Vậy mỗi bộ chiến lược có nhiều nhất một lần đổi có lợi, và mọi đường cải thiện là một phần của chuỗi $(1, 1) \to (2, 1) \to (2, 2) \to (1, 2)$. Đường đó có nhiều nhất ba bước. Bộ chiến lược $(1, 2)$ là cân bằng thuần.

Giả sử $\Phi$ là một thế năng chính xác. Dọc theo đường kín $(1, 1)$, $(2, 1)$, $(2, 2)$, $(1, 2)$, $(1, 1)$, mỗi bước là một lần đổi của một người chơi. Theo @eq:sgam-potential, các thay đổi của $\Phi$ là các thay đổi lợi ích của người chơi đổi chiến lược: $2 - 1 = 1$, $1 - 0 = 1$, $2 - 0 = 2$ và $0 - 0 = 0$. Tổng của chúng là $4$, nhưng tổng các thay đổi của $\Phi$ quanh một đường kín bằng $0$. Vậy không tồn tại thế năng chính xác.

Giả sử $P$ có tính chất cùng dấu. Ba bước đầu của đường kín là các lần đổi có lợi ngặt, nên $P(1, 1) < P(2, 1) < P(2, 2) < P(1, 2)$. Bước cuối làm thay đổi lợi ích của người chơi cột một lượng $0$, nên $P(1, 1) = P(1, 2)$. Đây là một mâu thuẫn [@monderershapley1996].
:::

::: solution exr:sgam-full-support-belief
Nếu $S_1 = \{ s_1 \}$, mọi niềm tin đều dùng được, chẳng hạn niềm tin đều. Nếu không, đặt $T = S_1 \setminus \{ s_1 \}$ và $P_{t c} = u_1(t, c) - u_1(s_1, c)$, như trong chứng minh của @thm:sgam-never-best-response. Ta cần một $\mu$ với mọi $\mu(c) > 0$ và $P \mu \le 0$.

Xét cặp @eq:lpsx-dual-inequality với ma trận $P^{\mathsf T}$, vế phải $0$ và chi phí $-P \mathbf 1$:
$$ \text{cực tiểu } \ - \langle P \mathbf 1, y \rangle \ \text{ với } \ P^{\mathsf T} y \ge 0 , \ y \ge 0 \quad \text{và} \quad \text{cực đại } \ 0 \ \text{ với } \ P z \le -P \mathbf 1 , \ z \ge 0 . $$
Điểm $y = 0$ là chấp nhận được với bài toán thứ nhất, với chi phí $0$. Cho $y$ là chấp nhận được với chi phí nhỏ hơn $0$. Khi đó $y \ne 0$, và $\sigma = y / \sum_t y_t$ là một chiến lược hỗn hợp trên $T$ với $u_1(\sigma, c) - u_1(s_1, c) = (P^{\mathsf T} \sigma)_c \ge 0$ với mọi $c$ và $\sum_c (P^{\mathsf T} \sigma)_c > 0$. Vậy $\sigma$ trội yếu $s_1$, trái với giả thiết. Vậy bài toán thứ nhất có giá trị tối ưu $0$. Theo @thm:lpsx-duality, bài toán thứ hai có một điểm chấp nhận được $z \ge 0$, và $P (z + \mathbf 1) \le 0$. Đặt $\mu = (z + \mathbf 1) / \sum_c (z_c + 1)$. Khi đó $\mu(c) > 0$ với mỗi $c$, và $u_1(t, \mu) - u_1(s_1, \mu) = (P \mu)_t \le 0$ với mỗi $t \in T$. Vậy $s_1$ là một phản ứng tốt nhất với $\mu$. Đây là [@osborne1994, Exercise 64.2].
:::
