---
title: "Lời giải"
source: content/D4-probabilistic-method/11-derandomization/solutions.md
source_hash: "cfb7bc98"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drnd-opening
1. Ở đây $m = 3$, và sau hai bước $c_2 = 0$ và $e_2 = 1$. Vậy trung bình có điều kiện là $0 + (3 - 1)/2 = 1$.
2. Đỉnh $v_1$ sang phía 0, và $v_2$ sang phía 1. Đỉnh $v_3$ thấy một láng giềng đã đặt ở mỗi phía, tức là hòa, nên nó sang phía 0. Lát cắt có 2 cạnh $v_1 v_2$ và $v_2 v_3$. Không có lát cắt nào của một tam giác có 3 cạnh, vì khi đó ba đỉnh cần ba phía khác nhau, nên 2 là tốt nhất.
3. Sau bước cuối cùng, mọi phía đều đã cố định, nên điều kiện đúng tại đúng một kết quả, và $X$ có một giá trị trên đó. Trong @eq:drnd-cut-mean, $e_n = m$, nên trung bình là $c_n$, kích thước của lát cắt.
:::

::: answer chk:drnd-conditional
1. Ta có $(11/4 + 7/2)/2 = (11/4 + 14/4)/2 = 25/8$.
2. Ít nhất $(1 - 1/4) \cdot 3 = 9/4$, nên ít nhất 3 mệnh đề tuyển, vì số đếm là một số nguyên. Vậy nó thỏa cả 3.
3. Cận là $\binom{4}{3} 2^{1 - 3} = 1$. Thuật toán bảo đảm có nhiều nhất 1 tam giác đơn sắc.
:::

::: answer chk:drnd-games
1. Có $\binom{5}{4} = 5$ tập thắng, mỗi tập có 6 cạnh, nên $\Phi_0 = 5/64 < 1/2$. Định lý áp dụng được, và Breaker thắng.
2. Mỗi tập trong hai tập có 2 điểm tự do, $y$ và một điểm khác. Vậy $w(y) = 1/4 + 1/4 = 1/2$.
3. Một vòng ghép một nước đi của Breaker với nước đi tiếp theo của Maker. Nước đi đầu tiên của Maker không có nước đi nào của Breaker đứng trước, nên nó có thể làm $\Phi$ tăng mà không có gì bù lại. Nó làm $\Phi_0$ tăng nhiều nhất gấp đôi, và đó là lý do điều kiện là $\Phi_0 < 1/2$.
:::

::: answer chk:drnd-pessimistic
1. Nó là một cận trên của chính nó, và nó là trung bình có trọng số của các giá trị tiếp theo của nó, nên nó không tăng với một lựa chọn nào đó. Nhưng $B$ là hợp của $m$ biến cố phụ thuộc lẫn nhau, và xác suất có điều kiện của nó không có công thức ngắn gọn. Hàm ước lượng @eq:drnd-balance-estimator thì có.
2. Tổng là $(\cosh \lambda)^2 \sinh(2 \lambda) + \sinh(-\lambda)$. Vì $\sinh(2 \lambda) > \sinh \lambda > 0$ và $\cosh \lambda \ge 1$ nên tổng dương. Vậy điểm đó nhận dấu $-1$.
3. Ta có $t = \sqrt{2 \cdot 16 \ln 16} = \sqrt{32 \ln 16} \approx 9.419$, và $\lambda = t/16 \approx 0.589$.
:::

::: answer chk:drnd-kwise
1. Các hàng $(B_1, B_2)$ cho $(Y_{\{1\}}, Y_{\{2\}}, Y_{\{1, 2\}})$ như sau: $(0, 0)$ cho $(0, 0, 0)$, $(0, 1)$ cho $(0, 1, 1)$, $(1, 0)$ cho $(1, 0, 1)$, và $(1, 1)$ cho $(1, 1, 0)$.
2. Có $3^2 = 9$ điểm. Ta có $X_0 = a_0$ và $X_2 = a_0 + 2 a_1$, nên $a_0 = 1$ và $2 a_1 = -1 = 2$, tức là $a_1 = 1$. Có đúng một điểm, $9 \cdot (1/3)^2 = 1$.
3. Với một tập $I$ gồm ít hơn $k$ điểm, chứng minh thêm điểm để có $k$ phần tử phân biệt của $\mathbb{F}_p$. Điều này cần $p \ge k$.
:::

::: answer chk:drnd-lower
1. Cận là $\binom{7}{0} + \binom{7}{1} = 8$. Không gian với $b = 3$ có 8 điểm; 7 bit của nó độc lập từng đôi, và cận với $k = 2$ cũng là 8.
2. Mỗi $X_j$ phải có phương sai $\sigma_j^2$ dương, vì chứng minh chia cho $\sigma_j$.
3. Trung bình của $W_S W_T$ liên quan đến các biến của $S \cup T$, và có nhiều nhất $2 \lfloor k/2 \rfloor \le k$ biến như vậy. Với các tập lớn hơn, sẽ có hơn $k$ biến xuất hiện, và không dùng được tính độc lập $k$-bộ.
:::

::: answer chk:drnd-limits
1. Khi cần đến bổ đề địa phương, số trung bình các biến cố xấu thường từ 1 trở lên, và biến cố tốt có thể có xác suất nhỏ theo hàm mũ. Khi đó bảo đảm $X \le \mathbb{E} X$ của phương pháp không cho gì cả.
2. Định lý Spencer (@thm:dsc-spencer), hoặc các phép tô màu một phần của Lovett và Meka (@prop:dsc-lovett-meka).
3. Các trọng số đóng vai trò một hàm ước lượng bi quan.
:::

## Bài tập

::: solution exr:drnd-cycle-hand
Cho chu trình là $v_1 v_2 v_3 v_4 v_5$, với $m = 5$. Đỉnh $v_1$ sang phía 0, và trung bình vẫn là $5/2$. Đỉnh $v_2$ thấy $v_1$ ở phía 0 và sang phía 1, và trung bình là 3. Đỉnh $v_3$ sang phía 0, với trung bình $7/2$, và $v_4$ sang phía 1, với trung bình 4. Đỉnh $v_5$ thấy $v_4$ ở phía 1 và $v_1$ ở phía 0, tức là hòa, nên nó sang phía 0, và trung bình vẫn là 4. Các phía là $0, 1, 0, 1, 0$, và lát cắt có 4 cạnh khác $v_5 v_1$. Một lát cắt chứa cả 5 cạnh sẽ cho chu trình lẻ một phép tô màu đúng bằng hai màu, điều không tồn tại. Vậy 4 là lớn nhất.
:::

::: solution exr:drnd-sat-hand
Với $x_1$, các mệnh đề tuyển $x_1 \lor x_2$ và $x_1 \lor \neg x_2$ cho $w_+ = 1/2 + 1/2 = 1$, và hai mệnh đề tuyển kia cho $w_- = 1$. Khi hòa, $x_1$ được đặt đúng. Khi đó mệnh đề tuyển thứ nhất và thứ ba được thỏa. Với $x_2$, mệnh đề tuyển $\neg x_1 \lor x_2$ có $u = 0$ và cho $w_+ = 1$, và $\neg x_1 \lor \neg x_2$ cho $w_- = 1$. Vậy $x_2$ đúng, và 3 mệnh đề tuyển được thỏa. Một phép gán $(a, b)$ làm đúng một trong bốn mệnh đề tuyển sai: mệnh đề tuyển có hai literal đều sai tại $(a, b)$. Vậy mọi phép gán thỏa đúng 3 mệnh đề tuyển, tức là $(1 - 2^{-2}) \cdot 4$.
:::

::: solution exr:drnd-tic-tac-toe
Ta có $\Phi_0 = 8 \cdot 2^{-3} = 1$. Sau khi Maker chiếm ô giữa, 4 đường thẳng đi qua nó có 2 điểm tự do và 4 đường kia có 3. Vậy $\Phi = 4/4 + 4/8 = 3/2$. Định lý cần $\Phi_0 < 1/2$.

Đánh số các ô $1, 2, 3$ ở hàng trên, $4, 5, 6$ ở hàng giữa và $7, 8, 9$ ở hàng dưới. Maker chiếm 5. Nếu Breaker chiếm một ô cạnh, theo tính đối xứng là 2, thì Maker chiếm 1. Breaker buộc phải chiếm 9. Sau đó Maker chiếm 7 và đe dọa cả 3 lẫn 4, và Breaker không chặn được cả hai. Nếu Breaker chiếm một ô góc, theo tính đối xứng là 1, thì Maker chiếm 6. Breaker buộc phải chiếm 4. Sau đó Maker chiếm 3 và đe dọa cả 7 lẫn 9. Trong cả hai trường hợp, Maker thắng.
:::

::: solution exr:drnd-ramsey-small
Cận là $\binom{5}{3} 2^{-2} = 10/4 = 5/2$, nên phương pháp cho nhiều nhất 2 tam giác đơn sắc. Tô chu trình $0, 1, 2, 3, 4$ màu đỏ và năm cạnh còn lại màu xanh. Các cạnh xanh tạo thành chu trình $0, 2, 4, 1, 3$. Một chu trình độ dài 5 không có tam giác, nên không màu nào có tam giác. Với $n = 6$, cận là $\binom{6}{3}/4 = 5$.
:::

::: solution exr:drnd-poly-size
Không gian có $7^3 = 343$ điểm. Cận với $n = 7$ và $k = 3$ là $\binom{7}{0} + \binom{7}{1} = 8$.
:::

::: solution exr:drnd-greedy-bad
Ta chỉ ra rằng $x_i$ và $y_i$ sang phía 0 với $i$ lẻ và sang phía 1 với $i$ chẵn. Giả sử điều này đúng với các chỉ số nhỏ hơn $i$. Các láng giềng đã đặt của $x_i$ là $y_1, \dots, y_{i-1}$, và của $y_i$ là $x_1, \dots, x_{i-1}$. Trong $1, \dots, i - 1$ có $\lceil (i-1)/2 \rceil$ chỉ số lẻ và $\lfloor (i-1)/2 \rfloor$ chỉ số chẵn. Với $i$ lẻ, hai số đếm bằng nhau, nên khi hòa cả hai đỉnh sang phía 0. Với $i$ chẵn, phía 0 nhiều hơn một, nên cả hai sang phía 1.

Một cạnh $x_i y_j$, với $i \ne j$, bị cắt đúng khi $i$ và $j$ khác tính chẵn lẻ. Có $t/2$ chỉ số lẻ và $t/2$ chỉ số chẵn, nên $2 (t/2)^2 = t^2/2$ cạnh bị cắt. Đồ thị là hai phía, nên lát cắt giữa $\{x_i\}$ và $\{y_i\}$ chứa cả $t(t - 1)$ cạnh. Tỉ số $t/(2(t-1))$ dần tới $1/2$.
:::

::: solution exr:drnd-weighted-cut
Gọi $a$ và $b$ là tổng trọng số của các cạnh từ $v_j$ tới các láng giềng đã đặt ở phía 0 và ở phía 1, và đặt $v_j$ ở phía 1 nếu $a > b$. Gọi $X$ là trọng số của một lát cắt ngẫu nhiên. Khi đó $\mathbb{E} X = C/2$, và như trong @eq:drnd-cut-mean, $\mathbb{E}[X \mid s(v_1), \dots, s(v_j)] = c_j + (C - e_j)/2$, trong đó $c_j$ và $e_j$ bây giờ là các tổng trọng số. Phía 1 cho một trung bình lớn hơn phía 0 một lượng $a - b$, nên quy tắc này chính là phương pháp, và @eq:drnd-end cho một lát cắt có trọng số ít nhất $C/2$.
:::

::: solution exr:drnd-breaker-first
Ghép mỗi nước đi của Breaker với nước đi tiếp theo của Maker. Như trong chứng minh của @thm:drnd-erdos-selfridge, không vòng nào làm $\Phi$ tăng, và một nước đi cuối cùng của Breaker chỉ làm nó giảm. Không có nước đi đầu tiên nào của Maker nằm ngoài một vòng. Vậy $\Phi \le \Phi_0 < 1$ sau mọi nước đi, và Maker không bao giờ sở hữu một tập thắng. Với tổng bằng 1, lấy hai điểm $u, v$ và các tập thắng $\{u\}$ và $\{v\}$. Breaker chiếm một điểm, và Maker chiếm điểm kia và thắng.
:::

::: solution exr:drnd-property-b
Tô mỗi đỉnh màu đỏ hoặc xanh bằng một đồng xu cân đối, và gọi $X$ là số cạnh đơn sắc. Khi đó $\mathbb{E} X = m 2^{1-k} < 1$. Cố định màu của một số đỉnh. Với một cạnh có $f$ đỉnh tự do, xác suất có điều kiện để nó đơn sắc bằng 0 nếu nó có cả hai màu, bằng $2^{-f}$ nếu nó có một màu, và bằng $2^{1-f}$ nếu nó chưa có màu nào, như trong @eq:drnd-clique-mean. Lần lượt tô các đỉnh, mỗi đỉnh bằng màu cho tổng nhỏ hơn trên các cạnh của nó. Theo phương pháp, phép tô màu có $X \le \mathbb{E} X < 1$, nên $X = 0$. Khi lưu các số đếm của mỗi cạnh, một đỉnh bậc $d$ cần $O(d)$ phép toán, nên thời gian là $O(n + km)$ với $n$ đỉnh và $m$ cạnh.
:::

::: solution exr:drnd-small-sets
Đặt $t = \sqrt{2 s \ln(2m)}$ và $\lambda = t/s$, và dùng cùng $Z$ và $U_j$. Lúc bắt đầu $r_i = \lvert S_i \rvert \le s$, nên
$$ U_0 \le 2m \, e^{-\lambda t} (\cosh \lambda)^s < 2m \, e^{-\lambda t + \lambda^2 s/2} = 2m \, e^{-t^2/(2s)} = 1 . $$
Phần còn lại của chứng minh không thay đổi.
:::

::: solution exr:drnd-lean-step
```lean
import Mathlib

open Finset
open scoped BigOperators

/-- One step of the method of conditional expectations: a weighted average
of two values with equal weights is at most one of them. -/
theorem drnd_step_two (a x y : ℝ) (h : a ≤ (x + y) / 2) : a ≤ x ∨ a ≤ y := by
  by_contra hc
  push Not at hc
  linarith [hc.1, hc.2]

/-- The step for a finite set of equally likely choices. -/
theorem drnd_step {ι : Type*} (s : Finset ι) (hs : s.Nonempty) (f : ι → ℝ) (a : ℝ)
    (h : a ≤ 𝔼 i ∈ s, f i) : ∃ i ∈ s, a ≤ f i :=
  Finset.exists_le_of_le_expect hs h

/-- The root of the tree in the figure is the average of its children. -/
example : (25 : ℚ) / 8 = (11 / 4 + 7 / 2) / 2 := by norm_num
```
Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:drnd-compute-cut
Một lần chạy với bộ sinh PCG của Go, khởi tạo bằng hạt giống $(2026, 1)$, cho các đồ thị có trung bình 94.0 cạnh và các lát cắt lớn nhất có trung bình 63.8 cạnh. Lát cắt lớn nhất cần một phép tìm kiếm trên $2^{19}$ lát cắt, vì phía của một đỉnh có thể cố định. Tính theo tỉ lệ của lát cắt lớn nhất, `MaxCut` đạt trung bình 0.944 và thấp nhất 0.844. `EnumerationCut` đạt 0.886 và 0.828, và lát cắt tốt nhất trong 20 lát cắt ngẫu nhiên đạt 0.857 và 0.793. Mọi phương pháp đều cao hơn nhiều so với bảo đảm $m/2$, ở đây vào khoảng $0.74$ của lát cắt lớn nhất. Phương pháp kỳ vọng có điều kiện làm tốt nhất, và phép tìm kiếm trên không gian độc lập từng đôi làm tốt hơn 20 lát cắt ngẫu nhiên.
:::

::: solution exr:drnd-three-wise
Cho $S, T, U$ là các tập phân biệt chứa 1. Với một phần khác rỗng của $\{S, T, U\}$, tổng theo môđun 2 các bit của nó là $Y_R$, trong đó $R$ là tập các chỉ số thuộc một số lẻ thành viên của nó. Một tập cho $R = S$. Hai tập phân biệt cho một $R$ khác rỗng. Cả ba tập cho $R \ni 1$. Vậy $R$ không bao giờ rỗng, và $Y_R$ có phân phối đều theo chứng minh của @prop:drnd-pairwise-bits.

Ánh xạ từ $(B_1, \dots, B_{b+1})$ tới $(Y_S, Y_T, Y_U)$ là tuyến tính trên $\mathbb{F}_2$. Nếu ảnh của nó không phải toàn bộ $\mathbb{F}_2^3$, nó sẽ nằm trong một không gian con số chiều 2, và có một $c \in \mathbb{F}_2^3$ khác không với $c_1 Y_S + c_2 Y_T + c_3 Y_U = 0$ luôn luôn. Tổng này là một $Y_R$ như trên, và nó không luôn bằng 0. Vậy ánh xạ là toàn ánh, và mỗi giá trị có $2^{b+1-3}$ nghịch ảnh. Do đó $(Y_S, Y_T, Y_U)$ có phân phối đều trên $\{0, 1\}^3$, và ba bit này độc lập.

Có $n = 2^b$ bit trên $2^{b+1} = 2n$ điểm, và cận với $k = 3$ là $1 + n$.
:::

::: solution exr:drnd-biased
Đặt $\Phi = \sum_{A \text{ sống}} (1 + q)^{-f(A)}$, và gọi trọng số của một điểm tự do là tổng các số hạng của các tập sống đi qua nó. Một nước đi của Maker tại $x$ nhân các số hạng đi qua $x$ với $1 + q$, nên nó làm $\Phi$ tăng thêm $q$ lần trọng số của $x$. Một nước đi của Breaker tại $y$ làm $\Phi$ giảm đi trọng số của $y$.

Nước đi đầu tiên của Maker làm $\Phi$ tăng nhiều nhất $q \Phi_0$, nên khi đó $\Phi \le (1 + q) \Phi_0 < 1$. Ở một vòng sau đó, Breaker chiếm $y_1, \dots, y_q$, mỗi điểm có trọng số lớn nhất tại thời điểm của nó, rồi Maker chiếm $x$. Các trọng số chỉ giảm trong các nước đi của Breaker. Vậy trọng số của $x$ trước nước đi của Maker không vượt quá trọng số của nó trước nước đi $y_i$, và trọng số này không vượt quá trọng số của $y_i$ lúc đó. Lấy tổng theo $i$, phần tăng do Maker không vượt quá phần giảm do Breaker. Do đó $\Phi < 1$ sau mọi nước đi. Một tập thắng của Maker sẽ cộng thêm 1 vào $\Phi$, nên Breaker thắng.
:::

::: solution exr:drnd-kwise-sat
Một mệnh đề tuyển có 3 biến khác nhau. Giá trị của chúng độc lập và có phân phối đều, nên mệnh đề tuyển sai với xác suất $1/8$. Theo tính tuyến tính, số trung bình các mệnh đề tuyển được thỏa là $7m/8$, và có một điểm của không gian đạt được con số này. Gọi $b \ge 2$ là số nhỏ nhất có $2^b \ge n$, và cho các biến các bit $Y_S$ phân biệt của @exr:drnd-three-wise. Không gian có $2^{b+1}$ điểm, ít hơn $4n$ với $n \ge 3$ và bằng 8 trong trường hợp còn lại. Việc kiểm tra mọi điểm tốn thời gian $O(n (n \log n + m))$.
:::

::: solution exr:drnd-full-independence
Với mỗi $j$, chọn một giá trị $v_j$ có xác suất dương. Theo tính độc lập, $\mathbb{P}(X_1 = v_1, \dots, X_n = v_n) = \prod_j \mathbb{P}(X_j = v_j) > 0$, nên biến cố xảy ra tại một điểm nào đó có xác suất dương. Các lựa chọn khác nhau cho các biến cố rời nhau. Vậy có ít nhất $s_1 \cdots s_n \ge 2^n$ điểm. @thm:drnd-sample-lower với $k = n$ cho $\sum_{i \le n/2} \binom{n}{i}$, một số nằm giữa $2^{n-1}$ và $2^n$. Vậy với tính độc lập đầy đủ, phép đếm trực tiếp tốt hơn.
:::

::: hint exr:drnd-lattice
Cho $q_j = 1$ với xác suất $p_j$, một cách độc lập, và đặt $D_i = \sum_j a_{ij} (q_j - p_j)$. Mỗi số hạng có trung bình 0 và các giá trị trong một khoảng độ dài $a_{ij} \le 1$, nên $\mathbb{E} e^{\pm \lambda a_{ij} (q_j - p_j)} \le e^{\lambda^2/8}$. Dùng $Z = \sum_i e^{-\lambda t} (e^{\lambda D_i} + e^{-\lambda D_i})$. Trung bình có điều kiện của nó là một tổng của các tích của các thừa số chính xác $p e^{\lambda a (1-p)} + (1-p) e^{-\lambda a p}$, nên nó tính được. Với $t = \sqrt{n \ln(4m)/2}$ và $\lambda = 4t/n$, ta có $U_0 \le 2m \, e^{-\lambda t + \lambda^2 n/8} = 2m \, e^{-2t^2/n} = 1/2$. Khi đó @prop:drnd-estimator cho $q$.
:::

::: hint exr:drnd-cube-lines
Viết một đường thẳng như một dãy $k$ điểm. Mỗi tọa độ hoặc là hằng, với $k$ lựa chọn, hoặc chạy lên từ 1 đến $k$, hoặc chạy xuống từ $k$ về 1, và không phải mọi tọa độ đều là hằng. Điều này cho $(k+2)^d - k^d$ dãy, và mỗi đường thẳng đến từ hai dãy trong số đó, dãy này là đảo ngược của dãy kia. Breaker thắng nếu số đường thẳng nhân với $2^{-k}$ nhỏ hơn $1/2$. Với $d = 2$, điều kiện là $4k + 4 < 2^k$, lần đầu đúng tại $k = 5$. Với $d = 3$, điều kiện là $6k^2 + 12k + 8 < 2^k$, lần đầu đúng tại $k = 10$.
:::
