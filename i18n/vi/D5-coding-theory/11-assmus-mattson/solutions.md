---
title: "Lời giải"
source: content/D5-coding-theory/11-assmus-mattson/solutions.md
source_hash: "69ab51a3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:asm-opening
1. Đường thẳng là 356, nên điểm thứ ba là 5. Các đường thẳng 145 và 246 có chung điểm 4.
2. Ta có $8 + 8 - 2 \cdot 4 = 8$.
3. Có $2^3 = 8$ từ với giá này. Hai trong số đó, $111$ và $222$, là bội của $111$.
:::

::: answer chk:asm-designs
1. Có $\lambda_0 = \binom{9}{2}/\binom{3}{2} = 12$ khối, và có $\lambda_1 = 8/2 = 4$ khối đi qua một điểm.
2. Không. Vì $2 \le 6 < 16$ nên bất đẳng thức Fisher áp dụng được, và nó đòi hỏi $b \ge 16$.
3. Ta có $\lambda_1 - \lambda_2 = 253 - 77 = 176$.
:::

::: answer chk:asm-transitive
1. Các phép dịch có thể biến mỗi vị trí thành mỗi vị trí khác, nên $t = 1$ thỏa mãn, và các giá tạo thành một 1-thiết kế. Với $t = 2$, nhóm gồm 15 phép dịch không thể bắc cầu trên tập 105 cặp.
2. Để có $\lambda \ge 1$: một giá có $w < t$ phần tử không chứa tập con $t$ phần tử nào.
3. Chỉ với $t = n$, khi đó chỉ có một tập con $t$ phần tử. Với $t < n$ có ít nhất hai tập như vậy.
:::

::: answer chk:asm-theorem
1. Với $t = 5$, các trọng số $12, 16, \dots, 36$ đều không vượt quá 43, nên $s = 7 = d - t$. Với $6 \le t \le 11$, cận $n - t \ge 37$ vẫn cho $s = 7 > d - t$. Vậy $t = 5$.
2. Ở Bước 2: các phương trình cần $C^T$ không có từ nào trọng số $1, \dots, s - 1$, và các trọng số của nó ít nhất là $d - t$.
3. Ở đây $w - \lfloor (w + 1)/2 \rfloor = \lfloor w/2 \rfloor < 6$ với $w \le 11$, nên $v_0 = 11$.
:::

::: answer chk:asm-golay
1. Có $\lambda_2 - \lambda_3 = 77 - 21 = 56$ bộ tám như vậy.
2. Với $t = 6$, các trọng số $8, 12, 16$ đều không vượt quá 18, nên $s = 3$, nhưng $d - t = 2$.
3. Phần bù của chúng là 253 giá của các từ trọng số 7. Một từ trọng số 16 chứa bốn vị trí khi phần bù của nó không chứa vị trí nào trong số đó. Vậy $\lambda = 253 \cdot \binom{16}{4} / \binom{23}{4} = 253 \cdot 1820/8855 = 52$.
:::

::: answer chk:asm-witt
1. Theo @thm:act-orbit-stabilizer, có $244823040/759 = 322560$ phần tử như vậy.
2. Có $24!/244823040$ hệ, theo @thm:asm-witt và lập luận của @ex:asm-count-systems.
3. Phần tử đơn vị, vì có đúng một tự đẳng cấu biến $(1, 2, 3, 4, 5)$ thành chính nó.
:::

::: answer chk:asm-limits
1. Ta có $\lambda_1 = 42/6 = 7$ và $b = 43$. Bất đẳng thức Fisher đòi hỏi $b \ge 43$ và không loại trừ nó. Đây là mặt phẳng cấp 6, và một định lý khác loại trừ nó.
2. Trọng số là $11 + 11 - 2 = 20$.
3. Không. Đó là một khẳng định về thiết kế, và chứng minh của nó phụ thuộc vào các chương trình. Các chương trình độc lập có chứng nhận làm cho khả năng có lỗi nhỏ đi.
:::

## Bài tập

::: solution exr:asm-eight
Hai từ khác nhau trọng số 4 mà giá có chung ba vị trí sẽ có tổng trọng số 2, nhưng khoảng cách tối thiểu là 4. Vậy mỗi tập ba vị trí nằm trong nhiều nhất một giá. 14 giá chứa $14 \cdot 4 = 56 = \binom{8}{3}$ tập như vậy, nên mỗi tập nằm trong đúng một giá.
:::

::: solution exr:asm-lambda-two
Ta có $\lambda_2 = \binom{6}{1}/\binom{2}{1} = 3$, $\lambda_1 = \binom{7}{2}/\binom{3}{2} = 7$ và $b = \binom{8}{3}/\binom{4}{3} = 14$. Theo @prop:asm-avoid, có $14 - 2 \cdot 7 + 3 = 3$ khối không chứa điểm nào trong hai điểm cho trước.
:::

::: solution exr:asm-eleven
Ta có $b = \binom{11}{4}/\binom{5}{4} = 330/5 = 66$. Một $S(5, 6, 12)$ có $132 \cdot 6/12 = 66$ khối đi qua mỗi điểm, và bỏ điểm đó đi ta được các khối của một $S(4, 5, 11)$.
:::

::: solution exr:asm-recursion
Ta chứng minh bằng quy nạp, từ $s = t$ xuống $s = 0$, rằng mỗi tập con $s$ phần tử nằm trong cùng một số $\lambda_s$ khối, với $\lambda_t = \lambda$. Giả sử $S$ với $s < t$ nằm trong $m$ khối. Mỗi khối này có $k - s$ điểm bên ngoài $S$, nên có $m(k - s)$ cặp. Có $v - s$ điểm $p \notin S$, và $S \cup \{p\}$ nằm trong $\lambda_{s+1}$ khối. Vậy $m(k - s) = (v - s)\lambda_{s+1}$. Vì $k > s$ nên số $m$ không phụ thuộc vào $S$. Nhân các đẳng thức này lại, ta được
$$ \lambda_s = \lambda \prod_{i=s}^{t-1} \frac{v - i}{k - i} , $$
và đây là @eq:asm-lambda-s, vì $\binom{v-s}{t-s} = \prod_{i=s}^{t-1} (v - i) / (t - s)!$.
:::

::: solution exr:asm-quadruples
Các số $\lambda_2 = (v - 2)/2$ và $\lambda_1 = (v - 1)(v - 2)/6$ là số nguyên. Vậy $v$ chẵn, và $(v - 1)(v - 2)$ chia hết cho 3, nên $v$ không chia hết cho 3. Còn lại các số dư 2 và 4. Ví dụ đó cho các hệ với $v = 2^r$ và $r \ge 2$.
:::

::: solution exr:asm-symmetric
Từ $b k = v \lambda_1$ và $b = v$ ta được $\lambda_1 = k$. Theo chứng minh của @thm:asm-fisher, ma trận vuông $M^{\mathsf T}$ có không gian null $\{0\}$, nên $M$ khả nghịch. Gọi $J$ là ma trận $v \times v$ có mọi phần tử bằng 1. Mỗi hàng và mỗi cột của $M$ có tổng $k$, nên $MJ = kJ = JM$. Vậy $M^{-1} J = \frac{1}{k} J$ và $M^{-1} J M = J$. Với $M M^{\mathsf T} = (k - \lambda) I + \lambda J$ ta được $M^{\mathsf T} M = (k - \lambda) I + \lambda J$. Phần tử của ma trận này ứng với hai khối khác nhau đếm số điểm chung của chúng, và nó bằng $\lambda$.
:::

::: solution exr:asm-affine
Nếu $f$ là một đa thức bậc không quá $r$ thì $f(Ax + a)$ cũng vậy, sau khi rút gọn bằng $x_i^2 = x_i$. Nghịch đảo của một ánh xạ như vậy có cùng dạng. Vậy mỗi ánh xạ hoán vị các vị trí và biến mã thành chính nó.

Cho $x, y, z$ là ba điểm khác nhau. Các vectơ $x + y$ và $x + z$ khác không và khác nhau, nên trên $\mathbb{F}_2$ chúng độc lập tuyến tính. Điều tương tự đúng với $x', y', z'$. Vậy có một $A$ khả nghịch biến $x + y$ thành $x' + y'$ và $x + z$ thành $x' + z'$, và $u \mapsto A(u + x) + x'$ biến $x, y, z$ thành $x', y', z'$. Theo @thm:asm-transitive, với mỗi trọng số $w \ge 3$ xuất hiện trong mã, giá của các từ trọng số đó tạo thành một 3-thiết kế.
:::

::: solution exr:asm-lean
```lean
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset

example {α : Type*} [Fintype α] [DecidableEq α] (blocks : Finset (Finset α)) :
    ∑ B ∈ blocks, B.card = ∑ x : α, (blocks.filter (fun B => x ∈ B)).card := by
  simp_rw [Finset.card_filter]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun B _ => ?_
  simp
```
Sau bước thứ nhất, vế phải là một tổng kép của các số 0 và 1. Bước thứ hai đổi chỗ hai tổng. Bước cuối nói rằng tổng theo $x$ là kích thước của $B$.
:::

::: solution exr:asm-one-weight
Cho $T$ có $t$ phần tử, và đặt $N = n - t$. Như trong Bước 1, $C^T$ có khoảng cách ít nhất $d - t = 1$, và mã đối ngẫu $D_T$ của nó có $K = 2^{N-k}$ từ: từ 0 và $K - 1$ từ trọng số $w_1$. Áp dụng @thm:macw-krawtchouk cho $D_T$ với $K_1(X) = N - 2X$. Số từ trọng số 1 của $C^T$ là
$$ \frac{1}{K} \bigl( N + (K - 1)(N - 2w_1) \bigr) = N - 2w_1 + \frac{2w_1}{K} . $$
Một từ mã trở thành một từ trọng số 1 thì có trọng số không quá $1 + t = d$. Vậy nó có trọng số $d$ và bằng 1 trên toàn bộ $T$. Do đó số này là $\lambda$.

Với mã $[7, 4, 3]$, các giá trị $t = 2$, $w_1 = 4$ và $K = 2$ cho $5 - 8 + 4 = 1$. Với mã $[8, 4, 4]$, các giá trị $t = 3$, $w_1 = 4$ và $K = 2$ cho cùng kết quả.
:::

::: solution exr:asm-forty-eight
Lấy $t = 5$. Các trọng số của mã đối ngẫu không vượt quá 43 là $12, 16, 20, 24, 28, 32, 36$. Vậy $s = 7 = 12 - 5$, và @thm:asm-assmus-mattson cho một 5-thiết kế với $\lambda = 17296 \binom{12}{5} / \binom{48}{5} = 17296 \cdot 792/1712304 = 8$. Theo @exr:asm-recursion, ta có $\lambda_4 = 8 \cdot 44/8 = 44$, $\lambda_3 = 44 \cdot 45/9 = 220$, $\lambda_2 = 220 \cdot 46/10 = 1012$, $\lambda_1 = 1012 \cdot 47/11 = 4324$ và $\lambda_0 = 4324 \cdot 48/12 = 17296$.
:::

::: solution exr:asm-hexads
Cho $c$ và $c'$ có trọng số 6 với các giá có chung ít nhất năm vị trí. Trên năm vị trí chung, các thương $c_i/c'_i$ bằng 1 hoặc $-1$, nên có một giá trị $a$ xuất hiện ít nhất ba lần. Gộp lại, hai giá có nhiều nhất $6 + 6 - 5 = 7$ vị trí. Vậy $c - ac'$ có trọng số không quá $7 - 3 = 4 < 6$, và $c = ac'$.

Vậy 264 từ có $264/2 = 132$ giá, và không có năm vị trí nào nằm trong hai giá. Các giá chứa $132 \cdot 6 = 792 = \binom{12}{5}$ tập năm vị trí, nên mỗi tập nằm trong đúng một giá.
:::

::: solution exr:asm-split
Giả sử $O$ có chung $j$ vị trí với $D$. Tổng của hai từ có trọng số $20 - 2j$, và số này phải là 8, 12 hoặc 16 vì nó nằm giữa 4 và 20. Vậy $j$ bằng 6, 4 hoặc 2. Năm vị trí của $D$ nằm trong đúng một bộ tám. Bộ tám này có chung ít nhất năm vị trí với $D$, nên có chung sáu vị trí. Vậy các tập $O \cap D$ kích thước 6 tạo thành một $S(5, 6, 12)$ trên $D$. Hai bộ tám không cho cùng một tập, vì chúng có chung nhiều nhất bốn vị trí. Vậy có 132 bộ tám với $j = 6$.

Phần bù của $D$ cũng là một bộ mười hai, và $j = 2$ nghĩa là $O$ có chung sáu vị trí với nó. Vậy có 132 bộ tám với $j = 2$, và $759 - 264 = 495$ bộ tám với $j = 4$.
:::

::: solution exr:asm-seven-unique
Cho $p$ là một điểm. Nó nằm trong ba khối, và các khối này chia các điểm còn lại thành các cặp $\{a, a'\}$, $\{b, b'\}$ và $\{c, c'\}$. Bốn khối còn lại không chứa $p$ hay một cặp nào trong số đó, nên mỗi khối chứa một điểm của mỗi cặp. Nếu cần thì đổi tên $c$ và $c'$ cho nhau, để $abc$ là khối đi qua $a$ và $b$. Khối đi qua $a$ và $b'$ không thể chứa $c$, vì $a$ và $c$ đã nằm cùng nhau. Vậy khối đó là $ab'c'$. Tương tự, khối đi qua $a'$ và $b$ là $a'bc'$, và khối cuối cùng là $a'b'c$. Vậy với cách đặt tên điểm thích hợp, mọi hệ như vậy đều có dạng này, và cách đặt tên cho ta một đẳng cấu.
:::

::: solution exr:asm-plane-code
1. Một đường thẳng có 11 điểm, và hai đường thẳng khác nhau có chung một điểm. Vậy tổng của $m$ đường thẳng có trọng số lẻ khi và chỉ khi $m$ lẻ. Một đường thẳng $\ell$ có chung một số lẻ điểm, 11 hoặc 1, với mỗi đường thẳng trong $m$ đường thẳng đó. Vậy số điểm mà $\ell$ có chung với tổng là lẻ khi và chỉ khi $m$ lẻ.

2. Cho $c \ne 0$ có trọng số chẵn, và cho $p \in \operatorname{supp}(c)$. Mỗi đường thẳng trong 11 đường thẳng đi qua $p$ chứa một điểm thứ hai của giá. Các điểm này khác nhau, nên $\operatorname{wt}(c) \ge 12$.

Cho $w = \operatorname{wt}(c)$ lẻ, và gọi $x_\ell \ge 1$ là số điểm của giá nằm trên đường thẳng $\ell$. Mỗi điểm nằm trên 11 đường thẳng, nên $\sum x_\ell = 11w$. Có 111 đường thẳng, nên $11 w \ge 111$ và $w \ge 11$. Với $w = 11$ ta có $\sum (x_\ell - 1) = 121 - 111 = 10$. Mỗi cặp có thứ tự gồm hai điểm của giá nằm trên một đường thẳng, nên $\sum x_\ell (x_\ell - 1) = 110$. Nếu $x$ là số $x_\ell$ lớn nhất thì $110 \le 10x$. Vậy $x = 11$, và giá là một đường thẳng. Bản thân các đường thẳng có trọng số 11.
:::

::: solution exr:asm-compute
Các chương trình `Supports` và `Lambda` của `examples/D5/designs` làm việc này trong vài giây. Các bộ tám cho $\lambda = 1$ với $t = 5$. Các bộ mười hai cho $\lambda = 48$ với $t = 5$. Với $t = 6$, số này không phải là hằng số: sáu vị trí của một bộ tám và sáu vị trí không nằm trong bộ tám nào cho các số đếm khác nhau.
:::

::: hint exr:asm-paper
Với phần 1, lấy $t = 5$: các trọng số không vượt quá 19 là $9, 12, 15, 18$, nên $s = 4 = 9 - 5$. Trong @eq:asm-v0, vế trái là $\lfloor w/2 \rfloor$, nên $v_0 = 17$. Ở phần 2, sáu số chưa biết $A_9, A_{12}, \dots, A_{24}$ thỏa các phương trình @eq:macw-binomial-moments với $r = 0, \dots, 5$. Nghiệm bắt đầu bằng $A_9 = 4048$, $A_{12} = 61824$ và $A_{15} = 242880$. Mỗi giá thuộc về hai từ.
:::
