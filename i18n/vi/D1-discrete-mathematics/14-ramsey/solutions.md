---
title: Lời giải
source: content/D1-discrete-mathematics/14-ramsey/solutions.md
source_hash: "27e3f408"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ram-party
1. Cạnh $\{i, j\}$ là đỏ khi $i$ và $j$ cùng tính chẵn lẻ. Vậy $\{1, 3, 5\}$ là một tam giác đỏ, và $\{2, 4, 6\}$ cũng vậy.
2. Lấy sáu người bất kỳ trong bảy người. Theo @thm:r33, sáu người này có ba người đôi một quen nhau hoặc ba người đôi một không quen nhau.
3. Hai cạnh đỏ và hai cạnh xanh.
:::

::: answer chk:ram-numbers
1. $R(3, 5) \le R(2, 5) + R(3, 4) \le 5 + 10 = 15$, và $R(4, 5) \le R(3, 5) + R(4, 4) \le 15 + 20 = 35$.
2. $\binom{8}{4} = 70$. Bảng cho $43 \le R(5, 5) \le 46$.
3. Một đồ thị $G$ có một clique cỡ $s$ hoặc một tập độc lập cỡ $t$ khi và chỉ khi đồ thị bù của nó có một tập độc lập cỡ $s$ hoặc một clique cỡ $t$. Phép lấy đồ thị bù là một song ánh trên các đồ thị có $n$ đỉnh.
:::

::: answer chk:ram-colors
1. $R(3, 3, 2) = 6$. Nếu có cạnh nào màu 3, nó là một $K_2$ màu 3. Nếu không, cách tô màu chỉ dùng các màu 1 và 2, và $R(3, 3) = 6$ đỉnh buộc phải có một tam giác. Trên $K_5$, cách tô màu của @ex:ram-k5 không có cả hai thứ đó.
2. $R(3, 3, 3) \le R(3, R(3, 3)) = R(3, 6) = 18$, lớn hơn @prop:ram-r333 một đơn vị.
3. Một đỉnh của $K_{16}$ có 15 cạnh, và nguyên lý chuồng bồ câu chỉ cho $\lceil 15/3 \rceil = 5$ cạnh cùng một màu. Năm đỉnh thì ít hơn $R(3, 3) = 6$.
:::

::: answer chk:ram-erdos
1. Với $k = 4, 10, 20$, cận theo khối là $9, 81, 361$ và cận bằng phép đếm là $4, 32, 1024$. Cận bằng phép đếm lớn hơn từ $k = 16$ trở đi, khi đó $2^8 = 256 > 225 = 15^2$.
2. $K_4$ có 6 cạnh và $2^6 = 64$ cách tô màu. Hai trong số đó làm cả bốn đỉnh trở thành đơn sắc: toàn đỏ và toàn xanh.
3. Thừa số $n^k$ phải bị triệt tiêu bởi $2^{-k^2/2}$. Với $n \le 2^{k/2}$, $n^k \le 2^{k^2/2}$. Với $n = 2^k$, $n^k = 2^{k^2}$ là quá lớn.
:::

::: answer chk:ram-schur
1. Giả sử 1 thuộc lớp $A$. Vì $1 + 1 = 2$, số 2 thuộc lớp kia là $B$, và vì $2 + 2 = 4$, số 4 thuộc $A$. Nếu 3 thuộc $A$, thì $1 + 3 = 4$ sẽ nằm trong $A$, nên 3 thuộc $B$. Bây giờ $1 + 4 = 5$ không cho phép $5 \in A$, và $2 + 3 = 5$ không cho phép $5 \in B$.
2. Xem @ex:ram-schur-check. Hàm `SumFree` cho cùng câu trả lời.
3. Nếu $x \equiv y \equiv 1 \pmod 3$, thì $x + y \equiv 2 \pmod 3$.
:::

::: answer chk:ram-infinite
1. Chứng minh đi qua vô hạn bước. Ở mỗi bước nó cần một đỉnh mới và một phần vô hạn, và nguyên lý chuồng bồ câu vô hạn chỉ áp dụng cho một tập vô hạn. Một tập $X_{i-1}$ hữu hạn khác rỗng có thể chỉ còn các phần rỗng sau vài bước.
2. Các số chẵn tạo thành một tập vô hạn đỏ. Không có tập vô hạn xanh nào: trong ba số bất kỳ, có hai số cùng tính chẵn lẻ, nên một tập xanh có nhiều nhất 2 phần tử.
3. Các số xanh là $3, 4, 7, 8$. Các cặp của chúng xác định các số hạng thứ ba $5, 11, 13, 10, 12, 9$, và không số nào trong đó là xanh.
:::

## Bài tập

::: solution exr:ram-small-values
1. Đặt $n = R(s', t')$. Mọi cách tô màu của $K_n$ đều có một $K_{s'}$ đỏ hoặc một $K_{t'}$ xanh, và chúng chứa một $K_s$ đỏ hoặc một $K_t$ xanh. Vậy $R(s, t) \le n$.
2. Tô màu đỏ các cạnh bên trong một khối, và màu xanh các cạnh giữa các khối. Một clique đỏ nằm trong một khối, nên nó có nhiều nhất $s - 1$ đỉnh. Một clique xanh có các đỉnh nằm trong các khối khác nhau, nên nó có nhiều nhất $t - 1$ đỉnh. Vậy $K_{(s-1)(t-1)}$ có một cách tô màu tốt.
3. $R(3, 5) \le R(2, 5) + R(3, 4) = 5 + 9 = 14$, và phần 2 cho $R(3, 5) > 8$. Bảng cho $R(3, 5) = 14$, nên ở đây hệ thức truy hồi là chính xác.
:::

::: solution exr:ram-petersen
1. Các cạnh ngoài và các cạnh trong tạo thành hai chu trình độ dài 5, chúng không có tam giác nào. Mỗi đỉnh trong có một đỉnh kề ở bên ngoài, nên một tam giác không thể có hai đỉnh ngoài và một đỉnh trong. Điều tương tự đúng với một đỉnh ngoài và hai đỉnh trong.
2. $\{0, 2, 8, 9\}$.
3. Các đỉnh ngoài tạo thành một chu trình $C_5$, và một tập độc lập trong $C_5$ có nhiều nhất 2 đỉnh. Điều tương tự đúng với các đỉnh trong.
4. Cách tô màu không có tam giác đỏ và không có $K_5$ xanh, nên $R(3, 5) > 10$.
:::

::: solution exr:ram-schur-small
1. $\{1, 4\}$, $\{2, 3\}$ và $\{5, 6, 7, 8\}$.
2. Các lũy thừa của 2 không tạo thành tập không chứa tổng, vì $1 + 1 = 2$. Các lũy thừa của 3 tạo thành tập không chứa tổng: $3^a + 3^a = 2 \cdot 3^a$ không phải là lũy thừa của 3, và với $a < b$, $3^a + 3^b = 3^a (1 + 3^{b-a})$ với $1 + 3^{b-a} > 1$ không chia hết cho 3.
3. Tổng của hai phần tử của nó ít nhất là $2n + 2$.
:::

::: solution exr:ram-infinite-examples
1. Các bội của 3 tạo thành một tập vô hạn đỏ. Một tập xanh có các phần tử nằm trong các lớp khác nhau modulo 3, nên nó có nhiều nhất 3 phần tử.
2. Các số chẵn tạo thành một tập vô hạn xanh, vì tổng của hai số chẵn phân biệt là số chẵn và ít nhất là 6. Một tập đỏ có nhiều nhất 2 phần tử, vì trong ba số bất kỳ có hai số có tổng chẵn và ít nhất là 4.
3. Các số $1, 10, 100, \dots$ tạo thành một tập vô hạn xanh. Một tập đỏ nằm trong các số có một số chữ số cố định, nên nó hữu hạn.
:::

::: solution exr:ram-binomial-bound
1. $R(3, t) \le \binom{t + 1}{2} = t(t + 1)/2$.
2. Các cận là $10$, $15$ và $21$, so với các giá trị thật $9$, $14$ và $18$.
3. Hàng $2m$ của tam giác Pascal có $2m + 1$ số với tổng $4^m$, và $\binom{2m}{m}$ là số lớn nhất trong đó. Vậy $\binom{2m}{m} \ge 4^m / (2m + 1)$. Với $m = k - 1$, cận của @eq:ram-binomial ít nhất là $4^{k-1} / (2k - 1)$. Với $c < 4$, thương $4^{k-1} / ((2k - 1) c^k)$ tăng không bị chặn, nên cận nhị thức không nhỏ hơn hoặc bằng một hằng số nhân với $c^k$.
:::

::: solution exr:ram-multicolor-bound
1. Với $r = 1$, $R_1(3) = 3 = 3 \cdot 1!$. Với $r \ge 2$, giả thiết quy nạp cho $R_r(3) \le r (3 (r - 1)! - 1) + 2 = 3 \cdot r! - r + 2 \le 3 \cdot r!$.
2. $R_4(3) \le 4 \cdot 16 + 2 = 66 < 72 = 3 \cdot 4!$ và $R_5(3) \le 5 \cdot 65 + 2 = 327 < 360 = 3 \cdot 5!$.
3. Theo phần 1, $N = R_r(3) - 1 \le 3 \cdot r! - 1$. Một cách tô màu $\{1, \dots, 3 \cdot r! - 1\}$ tô màu $\{1, \dots, N\}$, và @thm:schur áp dụng được ở đó.
:::

::: solution exr:ram-erdos-small
1. $\binom{6}{4} = 15 < 32$ và $\binom{7}{4} = 35 > 32$. Vậy $n = 6$, và chứng minh cho $R(4, 4) > 6$. Cận này tốt hơn $2^2 = 4$, nhưng còn xa 18.
2. Thừa số là $\binom{n}{5} / 512$. Vì $\binom{11}{5} = 462$ và $\binom{12}{5} = 792$, $n$ lớn nhất là 11, và $R(5, 5) > 11$, so với $2^{2.5} \approx 5.7$.
3. Thừa số nhiều nhất là $\frac{n^k}{k!} 2^{1 - k(k-1)/2} \le 2 \bigl(n e \, 2^{-(k-1)/2} / k\bigr)^k$. Với $n \le k \, 2^{k/2} / (2e)$, cơ số nhiều nhất là $\sqrt{2} / 2$, nên thừa số nhiều nhất là $2 \cdot 2^{-k/2} < 1$ với $k \ge 3$. Vậy $R(k, k) > \lfloor k \, 2^{k/2} / (2e) \rfloor$, và như trong chứng minh, $R(k, k) > k \, 2^{k/2} / (2e)$. Cận này cải thiện @thm:erdos-lower-bound theo thừa số $k / (2e)$, thừa số này tăng theo $k$ nhưng không làm thay đổi cơ số $\sqrt{2}$.
:::

::: solution exr:ram-sum-free-size
1. Nếu $m - a \in A$, thì $a + (m - a) = m$ với cả ba số đều thuộc $A$.
2. Tập $A$ và tập các số $m - a$ với $a < m$ là các tập con rời nhau của $\{1, \dots, m\}$, có $|A|$ và $|A| - 1$ phần tử. Vậy $2|A| - 1 \le m \le N$.
3. $\{1, 3, 5\}$ và $\{3, 4, 5\}$.
:::

::: solution exr:ram-search
1. `Search(8, 3, 4)` tìm ra một cách tô màu và `Search(9, 3, 4)` không tìm ra cách tô màu nào, nên $R(3, 4) = 9$; hai lệnh gọi này mất nhiều nhất vài giây. `Search(13, 3, 5)` tìm ra một cách tô màu trong chưa tới một phút trên máy chủ của chúng tôi, nên $R(3, 5) > 13$. Với cận của @exr:ram-small-values, $R(3, 5) = 14$.
2. Quy tắc cần $d$ và $-d$ cùng là số chính phương. Vì $-1 \equiv 16 = 4^2 \pmod{17}$, số $-d = (-1) \cdot d$ là số chính phương khi $d$ là số chính phương.
3. `IsGood(Paley(17), 4, 4)` trả về true, nên $R(4, 4) > 17$. Với $R(4, 4) \le R(3, 4) + R(4, 3) = 18$, điều này cho $R(4, 4) = 18$.
:::

::: solution exr:ram-lean
1. Cạnh $\{i, j\}$ là đỏ khi $j - i \equiv \pm 1 \pmod 5$. Một tam giác đơn sắc có ba cạnh cùng một giá trị, và `decide` kiểm tra tất cả $125$ bộ ba:

```lean
def pent (i j : Fin 5) : Bool :=
  (j.val + 5 - i.val) % 5 == 1 || (i.val + 5 - j.val) % 5 == 1

theorem pent_no_mono : ∀ a b c : Fin 5, a ≠ b → b ≠ c → a ≠ c →
    ¬ (pent a b = pent b c ∧ pent b c = pent a c) := by
  decide
```

2. Ba lớp của @fig:schur-coloring nhận các màu 0, 1 và 2, và `decide` kiểm tra các cặp $x, y \le 13$:

```lean
def schurColor (n : Nat) : Nat :=
  if n = 1 ∨ n = 4 ∨ n = 10 ∨ n = 13 then 0
  else if n = 2 ∨ n = 3 ∨ n = 11 ∨ n = 12 then 1
  else 2

theorem schur_13 : ∀ x y : Fin 14, 1 ≤ x.val → 1 ≤ y.val → x.val + y.val ≤ 13 →
    ¬ (schurColor x.val = schurColor y.val ∧ schurColor y.val = schurColor (x.val + y.val)) := by
  decide
```

3. Một chứng minh $R(4, 5) \le 25$ bằng `decide` sẽ phải kiểm tra mọi cách tô màu của $K_{25}$. Có $2^{300}$ cách tô màu như vậy, quá nhiều. Chứng minh bằng máy tính của $R(4, 5) = 25$ đã dùng tính đối xứng và cách tìm kiếm khéo léo để giảm khối lượng công việc.
:::

::: solution exr:ram-infinite-monotone
1. Tô cặp $\{i, j\}$ với $i < j$ màu đỏ nếu $a_i < a_j$ và màu xanh nếu $a_i \ge a_j$. Theo @prop:ramsey-infinite-pairs có một tập vô hạn đơn sắc $H$. Liệt kê $H$ theo thứ tự tăng dần. Nếu $H$ đỏ, các số hạng có chỉ số trong $H$ tăng ngặt. Nếu $H$ xanh, chúng không tăng.
2. Dùng ba màu: $a_i < a_j$, $a_i > a_j$ và $a_i = a_j$. Một tập vô hạn cùng một màu cho một dãy con tăng ngặt, giảm ngặt hoặc hằng.
3. $a_n = -n$.
:::

::: hint exr:ram-r34
1. Nếu $v$ có 4 cạnh đỏ, bốn đầu mút đó không có cạnh đỏ nào giữa chúng, nếu không sẽ có một tam giác đỏ với $v$, nên chúng là một $K_4$ xanh. Nếu $v$ có 6 cạnh xanh, sáu đầu mút đó chứa một tam giác đỏ hoặc một tam giác xanh theo @thm:r33, và một tam giác xanh cùng với $v$ là một $K_4$ xanh.
2. Mỗi đỉnh có $8 = 3 + 5$ cạnh, nên nó có đúng 3 cạnh đỏ. Đồ thị đỏ sẽ có 9 đỉnh bậc 3, và tổng các bậc $27$ là số lẻ.
3. Các cạnh đỏ có các hiệu $1$, $4$ và $7$. Một tam giác cần ba hiệu có tổng bằng $0$ modulo 8, mà không có ba số nào trong $1, 4, 7$ như vậy. Các cạnh xanh có các hiệu $2, 3, 5, 6$. Hãy kiểm tra rằng một $K_4$ xanh sẽ cần bốn đỉnh có các hiệu đôi một nằm trong $\{2, 3, 5, 6\}$, hoặc chạy `IsGood(Circulant(8, []int{1, 4, 7}), 3, 4)`.
4. Đặt $a = R(s - 1, t)$ và $b = R(s, t - 1)$, và lấy một cách tô màu tốt của $K_{a+b-1}$. Như trong phần 1, mỗi đỉnh có đúng $a - 1$ cạnh đỏ. Số $a - 1$ và số đỉnh $a + b - 1$ đều lẻ, nên các bậc đỏ có tổng lẻ.
:::

::: hint exr:ram-goodman
Tích $r(5 - r)$ nhiều nhất là $2 \cdot 3 = 6$. Có nhiều nhất $6 \cdot 6 = 36$ góc pha trộn, và mỗi tam giác không đơn sắc có hai góc như vậy, nên có nhiều nhất 18 tam giác như thế. Với phần 4, tô các cạnh của $K_{3,3}$ màu đỏ và các cạnh khác màu xanh. Đồ thị đỏ là đồ thị hai phía và không có tam giác nào, còn các cạnh xanh tạo thành hai tam giác rời nhau.
:::

::: hint exr:ram-vdw-9
Giả sử một cách tô màu không có cấp số cộng đơn sắc nào, và xét 4 và 6. Nếu chúng cùng màu, thì $2$, $5$ và $8$ có màu kia, do $2, 4, 6$, $4, 5, 6$ và $4, 6, 8$; nhưng $2, 5, 8$ là một cấp số cộng. Vậy 4 và 6 khác màu. Ánh xạ $x \mapsto 10 - x$ đổi chỗ 4 và 6 và giữ nguyên 5, nên bạn có thể giả sử 4 và 5 đỏ và 6 xanh. Sau đó đi theo các màu bị buộc: 3 xanh, 9 đỏ, 1 xanh, 2 đỏ, 8 xanh, 7 đỏ, và $5, 7, 9$ là một cấp số cộng đỏ.
:::

::: hint exr:ram-r333
1. Trong $\mathbb{F}_{16}$, $1 + 1 = 0$, nên $x - y = y - x$.
2. Một tam giác $x, y, z$ có màu của $g^i C$ cho $a = (x - y)/g^i$ và $b = (y - z)/g^i$ thuộc $C$ với $a + b = (x - z)/g^i \in C$. Ngược lại, $a, b, a + b \in C$ cho tam giác $0, b, a + b$ có màu của $C$.
3. Viết $\mathbb{F}_{16}$ dưới dạng các đa thức bậc nhiều nhất 3 trên $\mathbb{F}_2$, modulo $\alpha^4 = \alpha + 1$. Các lập phương là $1$, $\alpha^3$, $\alpha^3 + \alpha^2$, $\alpha^3 + \alpha$ và $\alpha^3 + \alpha^2 + \alpha + 1$. Cộng từng cặp hai số trong đó, và kiểm tra rằng không tổng nào nằm trong danh sách này.
:::
