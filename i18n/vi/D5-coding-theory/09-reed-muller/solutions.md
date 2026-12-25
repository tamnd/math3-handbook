---
title: "Lời giải"
source: content/D5-coding-theory/09-reed-muller/solutions.md
source_hash: "b3271446"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rmc-opening
1. Các điểm theo thứ tự là $00, 10, 01, 11$, nên từ đó là $x_1 + x_2$.
2. Có $2^{32}$ hàm, và 64 trong số đó là từ của hình.
3. Tại $2^{5-3} = 4$ điểm.
:::

::: answer chk:rmc-definition
1. Ta có $k = 1 + 6 + 15 = 22$, và tốc độ là $22/64 = 11/32$.
2. Không. Các chữ số 1 nằm tại các điểm 110 và 111, nên từ đó là $x_1 x_2$, có bậc 2.
3. Cần $5 \cdot 2^4 = 80$ phép cộng.
:::

::: answer chk:rmc-plotkin
1. Ta có $k = 1 + 7 + 21 + 35 = 64$, nên mã là $[128, 64, 16]$. Mã này tự đối ngẫu, vì $7 = 2 \cdot 3 + 1$.
2. Mã là $[48, 13, 16]$, vì $\min(2 \cdot 8, 24) = 16$.
3. Mã đối ngẫu của $\operatorname{RM}(r, 4)$ là $\operatorname{RM}(3 - r, 4)$, nên cần $r \le 3 - r$. Đó là $\operatorname{RM}(0, 4)$ và $\operatorname{RM}(1, 4)$, và cả mã không $\operatorname{RM}(-1, 4)$.
:::

::: answer chk:rmc-zeros
1. Nó có nhiều nhất $3 \cdot 7 = 21$ nghiệm trong số 49 điểm.
2. Ta có $4 = 1 \cdot 3 + 1$, nên $a = b = 1$ và $d = (4 - 1) \cdot 4^0 = 3$.
3. Đa thức $x_1^2 - x_1$ khác không, nhưng nó bằng 0 tại mọi điểm của $\{0, 1\}^m$.
:::

::: answer chk:rmc-majority
1. Mỗi $x_i$ có 8 phiếu bầu, mỗi phiếu dùng 2 điểm. Định lý cho phép $2^{4-1-1} - 1 = 3$ lỗi.
2. Các số hạng $x_1 x_2$, $x_1 x_3$ và $x_1 x_4$ có thể có mặt. Khi đó tổng trên $\{b, b + e_1\}$ phụ thuộc vào $b$, và @prop:rmc-votes không áp dụng được.
3. Có 4 phiếu bầu cho $S = \{1, 2\}$. Hai lỗi trong hai hình vuông khác nhau, chẳng hạn tại các điểm mang số 0 và 4, làm hỏng hai phiếu trong số đó.
:::

::: answer chk:rmc-hadamard
1. Ta có $F = (1, 1, -1, 1)$ và $\widehat{F} = (2, -2, 2, 2)$. Cả bốn giá trị đều có độ lớn 2, nên có bốn từ gần nhất, ở khoảng cách $(4 - 2)/2 = 1$.
2. Khoảng cách là 32, nên mã sửa được 15 lỗi. Khi đó độ lớn ít nhất là $64 - 30 = 34$.
3. Hai chữ cái cho một bit được chọn của thông điệp với xác suất ít nhất là $0.8$.
:::

::: answer chk:rmc-limits
1. Ta có $9 = 2 \cdot 4 + 1$, nên tốc độ là $1/2$. Khoảng cách tương đối là $2^{-4} = 1/16$.
2. Với mọi $R < 0.6$.
3. Theo @eq:rmc-parseval, tổng các bình phương là $4^m$, và mỗi bình phương như vậy ít nhất là $4^m/16$. Vậy có nhiều nhất 16 giá trị như vậy.
:::

## Bài tập

::: solution exr:rmc-dim-24
Ta có $k = 1 + 4 + 6 = 11$ và $d = 4$, nên mã là $[16, 11, 4]$, sửa được 1 lỗi. Mã đối ngẫu $\operatorname{RM}(1, 4)$ là $[16, 5, 8]$ và sửa được 3 lỗi.
:::

::: solution exr:rmc-extended-743
Các hàng ứng với các đơn thức $1, x_1, x_2, x_3$ là $11111111$, $01010101$, $00110011$ và $00001111$. Mã của ví dụ chứa $11111111$, $00011110$, $00101101$ và $01001011$, và bốn từ này độc lập tuyến tính. Đọc ba từ cuối như các tọa độ $x_1, x_2, x_3$ của tám vị trí. Ta được các điểm $000, 001, 010, 100, 111, 110, 101, 011$, đôi một khác nhau. Vậy thứ tự này của các điểm biến $\operatorname{RM}(1, 3)$ thành mã của ví dụ.
:::

::: solution exr:rmc-transform-and
Danh sách $(1, 1, 1, -1)$ trở thành $(2, 0, 0, 2)$ rồi $(2, 2, 2, -2)$. Mọi độ lớn đều bằng 2, nên có bốn từ gần nhất ở khoảng cách 1: các từ của $0$, $x_1$, $x_2$ và $x_1 + x_2 + 1$.
:::

::: solution exr:rmc-hadamard-12
Hai hàng khác nhau có khoảng cách 6, và một hàng với hàng đối của một hàng khác cũng vậy. Một hàng và hàng đối của chính nó có khoảng cách 12. Vậy 24 từ có khoảng cách $d = 6$ và độ dài $2d$, và theo @prop:cbd-plotkin-2d, có nhiều nhất $4d = 24$ từ. Chữ cái đầu tiên của 12 hàng luôn bằng 0. Bỏ nó đi, ta được 12 từ độ dài 11 với khoảng cách 6. Theo @thm:cbd-plotkin, có nhiều nhất $6/(6 - 11/2) = 12$ từ.
:::

::: solution exr:rmc-dim-q
Hàm $\prod_i (1 - (x_i - b_i)^{q-1})$ bằng 1 tại $b$ và bằng 0 tại mọi điểm khác, và bậc của nó theo mỗi biến là $q - 1$. Vậy mọi hàm trên $\mathbb{F}_q^m$ là một đa thức thuộc loại đã cho. Có $q^{q^m}$ hàm và cũng có chừng ấy đa thức, nên mỗi hàm đến từ một đa thức.

Vậy số chiều là số vectơ số mũ có các thành phần trong $\{0, \dots, q - 1\}$ và tổng nhiều nhất là $r$. Với $q = 3$ và $m = 2$, số này là 6 khi $r = 2$. Khi $r = 3$, có thêm các vectơ mới $(2, 1)$ và $(1, 2)$, nên ta được 8.
:::

::: solution exr:rmc-uuv-dual
Tích $(a - b) \cdot u + b \cdot (u + v) = a \cdot u + b \cdot v$ bằng 0, nên các từ này thuộc mã đối ngẫu. Ánh xạ $(a, b) \mapsto (a - b, b)$ là đơn ánh, nên chúng tạo thành một không gian có số chiều $(n - k_1) + (n - k_2)$. Đây là số chiều của mã đối ngẫu.

Với $r = m$, mã đối ngẫu là $\{0\}$, và với $r = 0$, nó là mã trọng số chẵn. Cho $1 \le r \le m - 1$. Theo giả thiết quy nạp, $a$ chạy qua $\operatorname{RM}(m - r - 2, m - 1)$ và $b$ chạy qua $\operatorname{RM}(m - r - 1, m - 1)$, và mã thứ nhất nằm trong mã thứ hai. Đặt $u = a + b$. Các từ là $(u, u + a)$, và $u$ cũng chạy qua $\operatorname{RM}(m - r - 1, m - 1)$. Với $r \le m - 2$, đây là $\operatorname{RM}(m - r - 1, m)$ theo @prop:rmc-recursion. Với $r = m - 1$, ta có $a = 0$ và $u$ là hằng, nên được $\operatorname{RM}(0, m)$.
:::

::: solution exr:rmc-flats
Tập $b + V$ được cho bởi $r$ phương trình tuyến tính độc lập. Viết mỗi phương trình dưới dạng $\ell_i(x) = 1$, với $\ell_i$ có bậc 1. Từ đó là từ của $\ell_1 \cdots \ell_r$, nên nó thuộc $\operatorname{RM}(r, m)$. Trọng số của nó là $2^{m-r}$, bằng khoảng cách tối thiểu.

Mỗi $V$ có $2^r$ lớp kề. Với $\operatorname{RM}(2, 4)$, có 35 không gian con số chiều 2, nên ta được 140 từ. Với $\operatorname{RM}(2, 5)$, có 155 không gian con số chiều 3, nên ta được 620 từ.

Với $r = 1$, một từ có trọng số $2^{m-1}$ là $a \cdot x + b$ với $a \ne 0$, và nó bằng 1 trên một lớp kề của không gian con $a \cdot x = 0$. Với $r = m - 1$, trọng số là 2, và hai điểm $p \ne p'$ tạo thành tập $p + \{0, p + p'\}$.
:::

::: solution exr:rmc-grid
Ta quy nạp theo $m$. Với $m = 1$, đa thức có nhiều nhất $d_1$ nghiệm. Cho $m \ge 2$ và $f = \sum_{j \le t} h_j x_m^j$ với $h_t \ne 0$ và $t \le d_m$. Theo giả thiết quy nạp, $h_t$ khác không tại ít nhất $\prod_{i < m} (|A_i| - d_i)$ điểm $x'$. Với mỗi điểm như vậy, $f(x', x_m)$ có bậc $t$, nên nó khác không tại ít nhất $|A_m| - d_m$ giá trị $x_m \in A_m$.

Với $x_1^2 x_2^2$ trên $\mathbb{F}_5$, kết quả này cho ít nhất $3 \cdot 3 = 9$ điểm. Mệnh đề với $d = 4$ cho nhiều nhất 20 nghiệm, tức là ít nhất 5 điểm. Số đúng là 16.
:::

::: solution exr:rmc-bent
Theo @eq:rmc-parseval, $2^m$ bình phương $\widehat{F}(a)^2$ có tổng $4^m$. Vậy một trong số đó ít nhất là $2^m$, và $|\widehat{F}(a)| \ge 2^{m/2}$. Khi đó @eq:rmc-nearest cho khoảng cách nhiều nhất là $2^{m-1} - 2^{m/2-1}$.

Với $x_1 x_2 + x_3 x_4$, tổng @eq:rmc-wht là tích của một tổng theo $(x_1, x_2)$ và một tổng theo $(x_3, x_4)$. Theo @exr:rmc-transform-and, mỗi thừa số bằng $2$ hoặc $-2$. Vậy mọi $\widehat{F}(a)$ bằng $4$ hoặc $-4$, và khoảng cách là $(16 - 4)/2 = 6 = 2^3 - 2$.
:::

::: solution exr:rmc-lean
```lean
import Mathlib.Algebra.MvPolynomial.SchwartzZippel

open MvPolynomial Finset

theorem card_zeros_le {F : Type*} [Field F] [Fintype F] [DecidableEq F] {m : ℕ}
    {f : MvPolynomial (Fin m) F} (hf : f ≠ 0) :
    #{x : Fin m → F | eval x f = 0} * Fintype.card F ≤
      f.totalDegree * Fintype.card F ^ m := by
  have h := schwartz_zippel_totalDegree hf (univ : Finset F)
  have hq : (0 : ℚ≥0) < Fintype.card F := by exact_mod_cast Fintype.card_pos
  rw [Fintype.piFinset_univ, card_univ, div_le_div_iff₀ (pow_pos hq m) hq] at h
  exact_mod_cast h
```
Thừa số $|F|$ ở vế trái tránh được số mũ $m - 1$, là số âm khi $m = 0$. Trong trường hợp đó $f$ là một hằng số khác không, và cả hai vế đều bằng 0.
:::

::: solution exr:rmc-cyclic
1. Mỗi tọa độ của $Mx + b$ là một đa thức bậc nhiều nhất là 1 theo $x$. Vậy một đơn thức bậc nhiều nhất là $r$ trở thành một tích của nhiều nhất $r$ thừa số như vậy. Sau khi rút gọn bằng $x_i^2 = x_i$, bậc của nó vẫn nhiều nhất là $r$.
2. Phép nhân với $\alpha$ là một ánh xạ tuyến tính khả nghịch của $\mathbb{F}_2^m$. Theo phần 1, từ $x \mapsto c(\alpha x)$ thuộc mã. Các chữ cái của nó tại $1, \alpha, \dots$ là $c(\alpha), c(\alpha^2), \dots, c(1)$, vì $\alpha^{2^m - 1} = 1$. Đây là một phép dịch vòng.
3. Theo chứng minh của @prop:rmc-extended-hamming, các từ không có chữ cái tại 0 là mọi $c$ thỏa $\sum_{j} c(\alpha^j) \alpha^j = 0$. Vậy một từ thuộc mã khi và chỉ khi đa thức của nó có nghiệm $\alpha$. Các không điểm là $\alpha$ và các liên hợp của nó $\alpha^2, \alpha^4, \dots, \alpha^{2^{m-1}}$.
:::

::: solution exr:rmc-vote-erasures
Cho $|S| = j \le r$, và giả sử mọi hệ số của các tập lớn hơn đều đúng. Có $2^{m-j} \ge 2^{m-r}$ phiếu bầu. Nhiều nhất $s$ phiếu không được bỏ, nên ít nhất $2^{m-r} - s > 2e$ phiếu được bỏ. Nhiều nhất $e$ phiếu trong số đó sai, tức là ít hơn một nửa. Vậy đa số là $a_S$. Tiếp tục với bậc tiếp theo, như trong chứng minh của @thm:rmc-majority. Các chữ cái bị xóa vẫn bị xóa khi ta trừ.
:::

::: solution exr:rmc-beyond
Cho $c$ là từ của $x_1 \cdots x_r$, từ này có $2^{m-r}$ chữ số 1. Cho $y$ có chữ số 1 tại một nửa số vị trí này và 0 ở mọi chỗ khác. Khi đó $y$ có khoảng cách $2^{m-r-1}$ tới cả $0$ và $c$. Một bộ giải mã trả về một từ duy nhất cho $y$, nên nó sai với một trong hai từ.

Với $r = 0$, từ $c$ là hằng 1, và $y$ có số chữ số 1 bằng số chữ số 0. Mỗi chữ cái là một phiếu bầu cho $a_{\varnothing}$, nên số phiếu hòa, và thuật toán trả về 0.
:::

::: solution exr:rmc-local-r
Chọn $x \in \mathbb{F}_2^m$ một cách đều. Cộng $2^r$ chữ cái của $y$ tại các điểm trùng với $x$ ở ngoài $S$. Khi không có lỗi, tổng này là $a_S$ theo @prop:rmc-votes. Mỗi điểm ta đọc có phân phối đều, nên chữ cái của nó sai với xác suất nhiều nhất là $\delta$. Vậy xác suất để có một chữ cái sai nhiều nhất là $2^r \delta$.

Cách này tốt hơn tung đồng xu khi $\delta < 2^{-r-1}$, tức là khi có ít hơn $2^{m-r-1}$ lỗi. Đây cũng là giới hạn trong @thm:rmc-majority.
:::

::: solution exr:rmc-compute
Theo @thm:rmc-distance, khoảng cách là 16, nên 7 lỗi luôn được sửa, và một lần giải mã sai sẽ là lỗi của chương trình. Lần chạy của chúng tôi không cho kết quả sai nào với 7 lỗi. Các số đếm khác, khi chọn $a$ đầu tiên có độ lớn lớn nhất trong trường hợp hòa, là:

| số lỗi | số kết quả sai | số trường hợp hòa |
| --- | --- | --- |
| 8 | 375 | 737 |
| 9 | 2435 | 4207 |
| 10 | 6603 | 7778 |

Đây là số đếm của một lần chạy, và một bộ sinh số ngẫu nhiên khác cho các số khác.
:::

::: hint exr:rmc-paper
1. Từ $g$ là một từ mã. Dùng khoảng cách tối thiểu cho khẳng định thứ nhất. Với khẳng định thứ hai, giả sử từ đã gửi có nhiều nhất $2^{m-r-1} - 1$ lỗi, và dùng @thm:rmc-majority.
2. Một tổng của $w$ chữ cái cần $w - 1$ phép cộng. Có 10 hệ số bậc 2, mỗi hệ số có 8 phiếu bầu gồm 4 chữ cái, và 5 hệ số bậc 1, mỗi hệ số có 16 phiếu bầu gồm 2 chữ cái. Ta được $240 + 80 = 320$.
3. So sánh cách mô tả với @prop:rmc-votes và quy tắc cho trường hợp hòa với @alg:rmc-majority.
:::
