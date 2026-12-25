---
title: "Lời giải"
source: content/D5-coding-theory/12-expander-codes/solutions.md
source_hash: "54afb0b7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:expc-opening
1. Đó là các vị trí mà cột tương ứng có một số lẻ số 1: 1, 2, 4 và 7.
2. Với mã trọng số chẵn, năm vị trí được nối với một phép kiểm tra. Với mã lặp, phép kiểm tra $j$ được nối với các vị trí $j$ và $j + 1$, với $j = 1, \dots, 4$. Đồ thị này là một đường đi.
3. Khoảng cách bằng 1, vì từ có một chữ cái 1 duy nhất ở vị trí này là một từ mã.
:::

::: answer chk:expc-ldpc
1. Ta có $m = 4 \cdot 600/6 = 400$. Vì $c$ chẵn nên số chiều ít nhất là $600 - 400 + 1 = 201$.
2. Mỗi hàng là một từ khác không của mã đơn hình, nên có trọng số 4. Các phần tử của một cột của $H$ trong cả bảy tổng là các giá trị của một dạng tuyến tính khác không, nên có bốn phần tử bằng 1. Cận cho số chiều ít nhất là $7 - 7 + 1 = 1$, nhưng số chiều là 4.
3. Ma trận có 5000 số 1 trong số $500 \cdot 1000$ phần tử, nên mật độ là $0.01$.
:::

::: answer chk:expc-expanders
1. Cận cho $|N(S)| \ge 33 - 3 = 30$, nên có ít nhất $2 \cdot 30 - 33 = 27$ láng giềng duy nhất. Định lý với $\alpha = 3/4$ cho nhiều hơn $16.5$.
2. Cặp vị trí này có 3 láng giềng, nên $3 > 6\alpha$, tức là $\alpha < 1/2$.
3. Ta cần $1/c < 0.1$, nên $c \ge 11$.
:::

::: answer chk:expc-distance
1. Ta có $\gamma n = 20$, nên khoảng cách ít nhất là 21.
2. Nó cần $\alpha = 3/4 < 1 - 1/c$ trong @thm:expc-random. Với $c = 4$, điều này sai, nên @thm:expc-random không áp dụng được.
3. Có $\lceil 7/3 \rceil = 3$ phép kiểm tra mới. Nếu chúng đều thỏa thì tổng của chúng, tức là phép kiểm tra cũ, cũng thỏa.
:::

::: answer chk:expc-flipping
1. Nó sửa được $\gamma n/2 = 10$ lỗi.
2. Không. Nó có hai phép kiểm tra không thỏa và hai phép kiểm tra thỏa, mà thuật toán cần số phép kiểm tra không thỏa nhiều hơn.
3. Lúc bắt đầu có nhiều hơn $\gamma n/2$ lỗi. Theo chứng minh, lúc kết thúc có nhiều hơn $\gamma n$ chữ cái sai.
:::

::: answer chk:expc-spectral
1. Bổ đề nói rằng $|e(S, T) - 14| \le 4$. Giá trị đúng là 16, vì mọi cặp đều được nối với nhau.
2. Đó là mã gồm mọi từ trọng số chẵn. Khi đó $\delta_0 = 2/10 = 0.2$, nhỏ hơn $\lambda/d = 0.4$, nên cận là số âm và không nói được gì.
3. Nó chỉ nói rằng tốc độ ít nhất là 0.
:::

::: answer chk:expc-limits
1. Đó là bộ mã hóa dùng ma trận sinh. @prop:expc-spielman cho những mã khác có bộ mã hóa tuyến tính.
2. Điều này không suy ra được. Một mẫu trong một nghìn mẫu có thể thất bại, và những mẫu như vậy có thể tồn tại với số lỗi nhỏ hơn nhiều, như trong @pit:expc-single.
3. Xác suất để một chữ cái nhận được bị sai, và một chữ cái bị xóa.
:::

## Bài tập

::: solution exr:expc-extended-tanner
Các vị trí 1, 2 và 4 có bậc 2, các vị trí 3, 5 và 6 có bậc 3, vị trí 7 có bậc 4, và vị trí 8 có bậc 1. Ba phép kiểm tra có bậc 4 và một phép kiểm tra có bậc 8. Một đồ thị $(2, 4)$-chính quy với 8 vị trí có 4 phép kiểm tra. Vì $c = 2$ là số chẵn, theo @prop:expc-ldpc-rate, mã của nó có số chiều ít nhất là $8 - 4 + 1 = 5$, chứ không phải 4.
:::

::: solution exr:expc-rate-36
Ta có $m = 3 \cdot 1200/6 = 600$, nên số chiều ít nhất là 600. Với $(4, 8)$, ta lại có $m = 600$. Lần này $c$ chẵn, nên số chiều ít nhất là 601.
:::

::: solution exr:expc-no-unique
Một vị trí đơn lẻ có một láng giềng duy nhất. Một cặp $\{i, j\}$ không có láng giềng duy nhất thì phải có hai cột bằng nhau, mà các cột đều khác nhau. Vậy kích thước ít nhất là 3. Tập $\{1, 2, 3\}$ không có láng giềng duy nhất: phép kiểm tra 1 đọc 1 và 3, còn phép kiểm tra 2 đọc 2 và 3. Còn có những tập khác, chẳng hạn $\{3, 5, 6\}$.

Tập $\{3, 5, 7\}$ có ba cạnh tới phép kiểm tra 1, và hai cạnh tới mỗi phép kiểm tra 2 và 3, nên nó không có láng giềng duy nhất. Nhưng 3 là số lẻ, nên từ tương ứng không phải là từ mã. Chứng minh chỉ dùng một chiều: một từ mã cho một tập không có láng giềng duy nhất.
:::

::: solution exr:expc-flip-seven
Với lỗi ở vị trí 7, cả ba phép kiểm tra đều không thỏa, nên mọi vị trí đều sẵn sàng. Hàng đợi lật vị trí 1, rồi 2, rồi 4, và mỗi lần lật làm thỏa một phép kiểm tra. Thuật toán kết thúc tại $1101001$, một từ mã trọng số 4, chứ không phải tại 0. Với lỗi ở vị trí 3, các phép kiểm tra 1 và 2 không thỏa. Thuật toán lật 1 và 2 và kết thúc tại $1110000$. Tương tự, các lỗi ở 5 và 6 cũng bị giải mã sai. Chỉ các lỗi ở 1, 2 và 4 được sửa. Khi đó chỉ có một phép kiểm tra không thỏa, và trong các vị trí của nó, chỉ vị trí sai không có phép kiểm tra thỏa nào. Bộ giải mã hội chứng sửa được cả bảy lỗi.
:::

::: solution exr:expc-irregular
Số cạnh là $\bar{c} n = \bar{d} m$. Vậy $m/n = \bar{c}/\bar{d}$, và tốc độ ít nhất là $1 - m/n$. Trong ví dụ, $\bar{c} = 5/2$ và $\bar{d} = 5$, nên cận là $1/2$.
:::

::: solution exr:expc-one-or-two
Gọi $b_1$ và $b_2$ là số phép kiểm tra có một cạnh và có hai cạnh tới $S$. Các phép kiểm tra còn lại của $N(S)$ có ít nhất ba cạnh. Vậy
$$ c|S| \ge b_1 + 2b_2 + 3(|N(S)| - b_1 - b_2) , $$
tức là $2b_1 + b_2 \ge 3|N(S)| - c|S| > (3\alpha - 1)c|S|$. Vế trái nhiều nhất là $2(b_1 + b_2)$. Điều này nói được điều gì đó khi $\alpha \ge 1/3$, còn @thm:expc-unique chỉ khi $\alpha \ge 1/2$.
:::

::: solution exr:expc-inner-checks
Gọi $S$ là tập các chữ cái khác không của một từ khác không, và giả sử $|S| \le \gamma n$. Tại mỗi phép kiểm tra của $N(S)$, các chữ cái tạo thành một từ khác không của mã trong, nên có ít nhất $d_0$ cạnh đi tới $S$. Khi đó $c|S| \ge d_0|N(S)| > d_0 \alpha c|S| \ge c|S|$, một mâu thuẫn. Với $d_0 = 2$, lấy mã trong gồm mọi từ trọng số chẵn. Đây là @thm:expc-distance cho các mã nhị phân với các phép kiểm tra bậc $d$.
:::

::: solution exr:expc-greedy
Có thể có tới $m$ lần lật, và mỗi lần tìm kiếm mất tới $n$ bước. Vậy cận là $O(mn)$, tức là $O(n^2)$ với $c$ cố định.

Với chương trình thứ hai, ta giữ $c + 1$ danh sách. Danh sách $b$ chứa các vị trí có $b$ phép kiểm tra không thỏa, và mỗi vị trí biết chỗ của nó trong danh sách của nó. Một lần lật đổi nhiều nhất $cd$ số đếm, và mỗi thay đổi chuyển một vị trí sang danh sách khác trong một số cố định bước. Để tìm một vị trí có số đếm lớn nhất, ta lần lượt xét các danh sách $c, c - 1, \dots$, việc này mất nhiều nhất $c + 1$ bước. Vậy một lần lật cần $O(cd)$ phép toán.
:::

::: solution exr:expc-lean
```lean
import Mathlib.Combinatorics.SimpleGraph.LapMatrix
import Mathlib.Basic.Real.Basic

example {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]
    (G : SimpleGraph V) [DecidableRel G.Adj] {d : ℕ}
    (h : G.IsRegularOfDegree d) :
    (d : ℝ) ∈ spectrum ℝ (G.adjMatrix ℝ) :=
  h.mem_spectrum_adjMatrix ℝ

example {V : Type*} [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] {d : ℕ}
    (h : G.IsRegularOfDegree d) :
    (G.adjMatrix ℝ).mulVec (fun _ => 1) = fun _ => (d : ℝ) := by
  funext v
  simp [h v]
```
Hàng $v$ của ma trận có một số 1 cho mỗi láng giềng của $v$. Vì vậy tích của nó với vectơ toàn số 1 là bậc của $v$. Một đồ thị không có đỉnh nào thì không có vectơ riêng, nên phát biểu thứ nhất cần `Nonempty V`.
:::

::: solution exr:expc-compute
Với $c = 5$, đường cong là @fig:expc-success. Cận về số lần lật là một phần của @prop:expc-linear-time, nên nếu nó bị vi phạm thì đó là lỗi của chương trình. Bảng cho biết bao nhiêu trong 1000 từ được sửa đúng, mỗi ô từ một lần chạy:

| số lỗi | $c = 3$ | $c = 4$ | $c = 5$ | $c = 6$ | $c = 7$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 771 | 900 | 994 | 988 | 999 |
| 20 | 408 | 592 | 965 | 964 | 988 |
| 30 | 78 | 168 | 566 | 602 | 309 |
| 40 | 1 | 9 | 13 | 26 | 0 |

Có một đồ thị cho mỗi $c$. Bộ sinh số ngẫu nhiên là PCG từ gói Go `math/rand/v2`, và nó bắt đầu với hạt giống 1 cho mỗi $c$. Phép thử `TestDegrees` trong `examples/D5/expander` kiểm tra các số này. Với $c = 5$, đồ thị là $G_{1000}$, nhưng các mẫu lỗi khác với các mẫu của @fig:expc-success. Một bộ sinh khác sẽ cho các số khác.
:::

::: solution exr:expc-cycles
1. Chu trình có $s$ vị trí và $s$ phép kiểm tra. Nó dùng $2s$ trong số $cs$ cạnh tại các vị trí của nó, và các cạnh này dẫn tới $s$ phép kiểm tra. Còn lại $(c - 2)s$ cạnh dẫn tới nhiều nhất $(c - 2)s$ phép kiểm tra khác. Tổng là $(c - 1)s$.
2. Đặt $r = \lfloor \log_b n \rfloor + 1$, và giả sử mỗi chu trình có nhiều hơn $2r$ vị trí. Xuất phát từ một vị trí và đi $2r$ cạnh, không bao giờ quay lại theo cạnh vừa đi. Có $c(d - 1)b^{r-1} > b^r$ cách đi như vậy, và mỗi cách kết thúc tại một vị trí. Hai cách đi có cùng điểm cuối, hoặc một cách đi tự gặp lại chính nó, sẽ cho một chu trình có nhiều nhất $4r$ cạnh, tức là có nhiều nhất $2r$ vị trí. Vậy mọi điểm cuối đều khác nhau, và $n > b^r > n$. Đây là một mâu thuẫn.
3. Với $n$ lớn, số trong phần 2 nhiều nhất là $\gamma n$. Các vị trí của chu trình tạo thành một tập $S$ có kích thước $s \le \gamma n$ với $|N(S)| \le (c - 1)s = (1 - 1/c)cs \le \alpha cs$.
:::

::: solution exr:expc-larger-radius
Ta lặp lại chứng minh của @thm:expc-flipping. Nếu $0 < v \le k$ thì $u > (2\alpha - 1)cv \ge cv/2$, nên có một vị trí sẵn sàng. Lúc bắt đầu, $1 \le v_0 \le (2\alpha - 1)k \le k$ và $u_0 \le cv_0 \le (2\alpha - 1)ck$. Nếu tại một thời điểm nào đó có $v > k$ thì trước đó có $v = k$, với $u > (2\alpha - 1)ck \ge u_0$. Đây là một mâu thuẫn.

Với $\alpha$ gần 1, bán kính gần bằng $\gamma n$, trong khi một nửa cận $\gamma n$ của khoảng cách chỉ là $\gamma n/2$. Vậy với những $\alpha$ như vậy, khoảng cách thực ra vào khoảng $2\gamma n$ hoặc hơn.
:::

::: solution exr:expc-independent
1. Với một tập độc lập $S \ne \varnothing$, ta có $e(S, S) = 0$. Vậy $d|S|^2/N \le \lambda|S|$, và $|S| \le \lambda N/d$.
2. Với $a_1^2 = |S|^2/N$, ta có $\sum_{k \ge 2} a_k^2 = |S| - |S|^2/N$. Vậy $0 = e(S, S) \ge d|S|^2/N - \lambda(|S| - |S|^2/N)$. Chia cho $|S|$, ta được $(d + \lambda)|S|/N \le \lambda$.
3. Với $K_N$, ta có $d = N - 1$ và $\lambda = 1$, nên cận bằng 1. Với $C_4$, các trị riêng là $2, 0, 0, -2$. Vậy $\lambda = 2$, và cận là $4 \cdot 2/4 = 2$, đúng bằng kích thước của một phía.
:::

::: solution exr:expc-bipartite-edges
1. Nếu $(x, y)$ là một vectơ riêng ứng với $\mu$, với $x$ ở bên trái và $y$ ở bên phải, thì $(x, -y)$ là một vectơ riêng ứng với $-\mu$. Vậy các trị riêng đi theo từng cặp. Lấy $\mathbf{q}_1 = (\mathbf{1}, \mathbf{1})/\sqrt{2N}$ ứng với $d$ và $\mathbf{q}_{2N} = (\mathbf{1}, -\mathbf{1})/\sqrt{2N}$ ứng với $-d$. Mọi trị riêng khác có độ lớn nhiều nhất là $\lambda$. Trong tổng của @lem:expc-mixing, hai số hạng này mỗi số hạng bằng $\frac{d|S||T|}{2N}$, và tổng của chúng là $d|S||T|/N$. Theo bất đẳng thức Cauchy-Schwarz, các số hạng còn lại nhiều nhất là $\lambda\sqrt{|S||T|}$.
2. Gọi $F$ là tập các cạnh mang chữ cái khác không, và $S$ và $T$ là các đầu mút bên trái và bên phải của chúng. Khi đó $|F| \ge \delta_0 d|S|$ và $|F| \ge \delta_0 d|T|$, nên $|F| \ge \delta_0 d\sqrt{|S||T|}$. Ngoài ra $|F| \le e(S, T)$. Với $z = \sqrt{|S||T|}$, phần 1 cho $\delta_0 dz \le dz^2/N + \lambda z$. Vậy $z \ge N(\delta_0 - \lambda/d)$, và $|F| \ge \delta_0 dz \ge n\delta_0(\delta_0 - \lambda/d)$.
:::

::: solution exr:expc-peel
1. Gọi $t_j$ là số cạnh từ phép kiểm tra $j$ tới $S$. Khi đó $\ell = \sum_{j \in N(S)} (t_j - 1)$. Nếu bỏ $i$ đi, độ hao hụt giảm một lượng bằng số $f_i$ các phép kiểm tra của $i$ có $t_j \ge 2$. Tổng của mọi $f_i$ bằng tổng các $t_j$ trên các phép kiểm tra có $t_j \ge 2$. Vì ở đó $t_j \le 2(t_j - 1)$ nên tổng này nhiều nhất là $2\ell$. Vậy có một $f_i \le 2\ell/r$, và $f_i$ là số nguyên.
2. Số $\ell - \lfloor 2\ell/r \rfloor$ không giảm khi $\ell$ tăng thêm 1, vì $2/r \le 1$. Vậy một tập kích thước $r$ có độ hao hụt ít nhất là $\ell_r$ chứa một tập kích thước $r - 1$ có độ hao hụt ít nhất là $\ell_{r-1}$. Đi xuống tới một vị trí đơn lẻ, có độ hao hụt bằng 0. Thuật toán dựng cùng dãy đó theo chiều đi lên.
3. Độ hao hụt ít nhất là $\ell_4 = 20 - 13 = 7$. Khi đó $\ell_3 = 7 - 3 = 4$, $\ell_2 = 4 - 2 = 2$ và $\ell_1 = 2 - 2 = 0$.
:::

::: hint exr:expc-paper
1. Một vị trí của $A$ có ít nhất $c/2$ phép kiểm tra thỏa, và một phép kiểm tra thỏa trong $N(V)$ có ít nhất hai cạnh tới $V$.
2. Một vị trí của $B$ có nhiều hơn $c/2$ phép kiểm tra không thỏa, và chúng đều nằm trong $N(V)$.
3. Nếu $v + b > k$, hãy lấy một phần $B'$ của $B$ với $v + |B'| = k$, và dùng độ giãn nở của $V \cup B'$. Điều này cho $v > (1/2 + 2\varepsilon)k$. Sau đó hãy dùng độ giãn nở của $V \cup B$. Các vị trí sai sau vòng đó là $A \cup B$.
4. Sau $t$ vòng, có ít hơn $(1 - 4\varepsilon)^t k$ vị trí sai, hoặc không còn vị trí sai nào. Vậy $O(\log n)$ vòng là đủ.
:::
