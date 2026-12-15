---
title: Lời giải
source: content/F1-proofs/11-n-to-q/solutions.md
source_hash: "5c59c778"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nq-peano
1. Không. Phần tử đầu 1 là một giá trị của bước, vì $1 = 0 + 1$, nên tiên đề 2 không đúng. Tiên đề quy nạp cũng không đúng: tập $\{1, 2, 3, \dots\}$ chứa 1 và đóng với bước, nhưng nó không phải là toàn bộ $\mathbb{N}$. Bước là đơn ánh, nên tiên đề 1 đúng.
2. Ở bước đi từ $n$ đến $s(n)$. Một cặp $(s(m), g(w))$ bằng $(s(n), y)$ thì có $s(m) = s(n)$, và tính đơn ánh cho $m = n$. Khi đó giá trị tại $n$ là duy nhất, nên $w = x$ và $g(w) = g(x)$.
3. $f(n) = 5 + 3n$: $f(0) = 5$, và $f(n + 1) = f(n) + 3$.
:::

::: answer chk:nq-arith
1. $2 \cdot 2 = 2 \cdot s(1) = 2 \cdot 1 + 2 = (2 \cdot 0 + 2) + 2 = (0 + 2) + 2$. Tiếp theo, $0 + 2 = s(0 + 1) = s(s(0 + 0)) = s(s(0)) = 2$. Cuối cùng, $2 + 2 = s(2 + 1) = s(s(2 + 0)) = s(s(2)) = s(3) = 4$.
2. Ở bước cuối của bước quy nạp, $s(k + m) = s(k) + m$.
3. $m + n = m + n$ cho thấy $m \leq m + n$ với $k = n$. Và $n = 0 + n$ theo phần 1 của @lem:nq-add-left, nên $0 \leq n$.
:::

::: answer chk:nq-int
1. $[(1 \cdot 5 + 4 \cdot 2, \; 1 \cdot 2 + 4 \cdot 5)] = [(13, 22)]$, tức là $-9$. Kiểm tra: $[(1, 4)] = -3$, $[(5, 2)] = 3$, và $(-3) \cdot 3 = -9$.
2. Cho $x = [(a, b)]$. Khi đó $-x = [(b, a)]$ và $-(-x) = [(a, b)] = x$.
3. Phép so sánh $a \leq c$ không xác định tốt. Các cặp $(0, 0)$ và $(1, 1)$ đều thuộc lớp của 0. Hãy so sánh 0 với chính nó. Với các cặp $(1, 1)$ và $(0, 0)$, phép so sánh thành $1 \leq 0$, điều này sai. Với các cặp $(0, 0)$ và $(0, 0)$, nó thành $0 \leq 0$, điều này đúng. Vậy câu trả lời phụ thuộc vào các cặp. Phép so sánh $a + d \leq b + c$ so sánh các hiệu, và các hiệu không phụ thuộc vào các cặp.
:::

::: answer chk:nq-rat
1. $2 \cdot 2 = 4$ và $(-4) \cdot (-1) = 4$, nên $(2, -4) \sim (-1, 2)$. Dạng tối giản là $(-1, 2)$, tức là số $-\frac12$.
2. $\frac12 + \frac13 = \frac{1 \cdot 3 + 2 \cdot 1}{2 \cdot 3} = \frac56$. $\frac23 \cdot \frac94 = \frac{18}{12} = \frac32$.
3. Bắt đầu chu trình từ số dư 2: các chữ số là $2, 8, 5, 7, 1, 4$, rồi số dư 2 quay lại. Vậy $\frac27 = 0.\overline{285714}$.
:::

::: answer chk:nq-gap
1. $N(\frac32) = \frac{9/4 + 2}{3} = \frac{17}{12}$, và $\left(\frac{17}{12}\right)^2 = \frac{289}{144} > \frac{288}{144} = 2$.
2. Phần 3. Chứng minh của nó dùng sự kiện không có cận trên nào có bình phương bằng 2. Với tập mới, cận trên 2 có bình phương bằng 4, đúng là số chặn trong định nghĩa, nên không trường hợp nào của chứng minh áp dụng được. Ánh xạ $\frac{b^2 + 4}{2b}$ thay cho $N$ đưa 2 về 2, và không cho cận trên nào nhỏ hơn.
3. Số 1 là một cận trên. Cho $b < 1$. Khi đó $\frac{b + 1}{2}$ thuộc tập và lớn hơn $b$, nên $b$ không phải là một cận trên. Vậy 1 là cận trên nhỏ nhất. Với mỗi $q < 1$, số $\frac{q + 1}{2}$ là một phần tử lớn hơn, nên tập không có phần tử lớn nhất.
:::

::: answer chk:nq-reals
1. Tính đầy đủ. Tập $A$ các số hữu tỉ có bình phương nhỏ hơn 2 bị chặn trên và không có cận trên nhỏ nhất trong $\mathbb{Q}$ (@prop:rationals-gap).
2. Lát cắt $\{q \in \mathbb{Q} : q < \frac12\}$.
3. Số thập phân có $n$ chữ số 9 là $1 - 10^{-n}$. Vậy $0.999\ldots$ lớn hơn hoặc bằng $1 - 10^{-n}$ với mỗi $n$, và nhỏ hơn hoặc bằng 1. Một số thực $d \geq 0$ với $d \leq 10^{-n}$ với mỗi $n$ thì bằng 0, nên $1 - 0.999\ldots = 0$.
:::

::: answer chk:nq-lean
1. Tiên đề 1, tiên đề nói rằng ánh xạ liền sau là đơn ánh: từ `succ n = succ m`, nó cho `n = m`.
2. Mục tiêu là `add (succ m) (succ k) = succ (add m (succ k))`. Phép viết lại `add_succ` đổi vế trái thành `succ (add (succ m) k)`, và sau đó giả thiết `ih` áp dụng được.
3. Nó in ra `2`. Thương $10/(-4)$ ở dạng tối giản là $-5/2$. Dấu đi vào tử số, vì mẫu số có kiểu `ℕ`.
:::

## Bài tập

::: solution exr:nq-peano-or-not
1. Có. Bước $x \mapsto 2x$ là đơn ánh, và $2x = 1$ không có nghiệm trong các lũy thừa của 2. Một tập chứa 1 và đóng với phép nhân đôi thì chứa $2^n$ với mỗi $n$, theo quy nạp theo $n$ trong $\mathbb{N}$.
2. Không. Tiên đề 2 không đúng, vì $0 = s(-1)$. Tiên đề quy nạp không đúng: $\mathbb{N}$ chứa 0 và đóng với $s$, nhưng $\mathbb{N} \neq \mathbb{Z}$. Bước là đơn ánh.
3. Không. Bước là đơn ánh, và 0 không là một giá trị, vì $n + 2 \geq 2$. Tiên đề quy nạp không đúng: các số chẵn chứa 0 và đóng với $s$.
4. Không. Tiên đề 2 không đúng, vì $s(0) = 0$. Hai tiên đề còn lại đúng.
5. Không. Tiên đề 2 không đúng, vì $s(0) = 1$, và tiên đề quy nạp không đúng, vì $\{1, 2, 3, \dots\}$ chứa 1 và đóng với $s$. Bước là đơn ánh.
:::

::: solution exr:nq-compute-recursion
1. $2 + 3 = s(2 + 2) = s(s(2 + 1)) = s(s(s(2 + 0))) = s(s(s(2))) = s(s(3)) = s(4) = 5$. Và $3 \cdot 2 = 3 \cdot 1 + 3 = (3 \cdot 0 + 3) + 3 = (0 + 3) + 3 = 3 + 3$, và $3 + 3 = s(s(s(3))) = 6$ theo cùng cách.
2. $f(0) = 3$, $f(1) = 9$, $f(2) = 81$, $f(3) = 6561$. Tổng quát, $f(n) = 3^{2^n}$: điều này đúng với $n = 0$, và $f(n + 1) = \left(3^{2^n}\right)^2 = 3^{2^{n + 1}}$.
3. Các giá trị luân phiên: $0, 1, 0, 1, \dots$. Theo quy nạp theo $k$, $f(2k) = 0$ và $f(2k + 1) = 1$. Vậy $f(n) = 1$ đúng khi $n$ là số lẻ.
:::

::: solution exr:nq-add-assoc
Cố định $k$ và $m$, và dùng quy nạp theo $n$. Với $n = 0$: $(k + m) + 0 = k + m = k + (m + 0)$. Giả sử $(k + m) + j = k + (m + j)$. Khi đó
$$ (k + m) + s(j) = s((k + m) + j) = s(k + (m + j)) = k + s(m + j) = k + (m + s(j)) , $$
theo @eq:nq-add, giả thiết quy nạp, và @eq:nq-add hai lần. Quy tắc $n + 1 = s(n)$ là trường hợp $n = 0$ của @eq:nq-add, như trong @sec:nat-arithmetic. Và $1 + n = s(0) + n = s(0 + n) = s(n)$ theo @lem:nq-add-left.
:::

::: solution exr:nq-pairs-compute
1. $[(3, 7)] + [(5, 1)] = [(8, 8)] = 0$. $[(3, 7)] \cdot [(5, 1)] = [(15 + 7, \; 3 + 35)] = [(22, 38)] = -16$. Kiểm tra: $(-4) \cdot 4 = -16$.
2. $-[(4, 9)] = [(9, 4)] = 5$. Và $x = [(1, 8)] + [(2, 6)] = [(3, 14)] = -11$. Kiểm tra: $-11 + 4 = -7$.
3. $\frac23 + \frac{-1}{6} = \frac{2 \cdot 6 + 3 \cdot (-1)}{18} = \frac{9}{18} = \frac12$. $\frac{3}{-4} \cdot \frac89 = \frac{24}{-36} = -\frac23$.
4. Nghịch đảo là $\frac{6}{-4}$, và $(6, -4) \sim (-3, 2)$. Vậy nghịch đảo là $-\frac32$.
:::

::: solution exr:nq-decimals-compute
1. $\frac{1}{13} = 0.\overline{076923}$, $\frac37 = 0.\overline{428571}$ và $\frac{1}{12} = 0.08\overline{3}$.
2. $0.\overline{36} = \frac{36}{99} = \frac{4}{11}$. Với $x = 0.1\overline{6}$: $10x = 1.\overline{6} = 1 + \frac23 = \frac53$, nên $x = \frac16$.
3. $q = 7, 17, 19, 23, 29, 47$. Tất cả đều là số nguyên tố. Khi $q$ là một số nguyên tố khác 2 và 5, mỗi độ dài khối đều chia hết $q - 1$, và các số nguyên tố này là những số mà khối dài nhất có thể.
:::

::: solution exr:nq-lean-add-assoc
```lean
theorem add_assoc' (a b c : MyNat) : add (add a b) c = add a (add b c) := by
  induction c with
  | zero => rfl
  | succ k ih => rw [add_succ, add_succ, add_succ, ih]
```

Với `zero`, cả hai vế rút gọn về `add a b`, và `rfl` kiểm tra điều này. Với `succ k`, ba phép viết lại đưa mỗi `succ` ra ngoài, như ba lần dùng @eq:nq-add trong chứng minh của @exr:nq-add-assoc. Sau đó `ih` đóng mục tiêu.
:::

::: solution exr:nq-mul-comm
Phần 1. Trước hết, $0 \cdot n = 0$, theo quy nạp: $0 \cdot 0 = 0$, và $0 \cdot s(k) = 0 \cdot k + 0 = 0 + 0 = 0$. Tiếp theo, $s(m) \cdot n = mn + n$, theo quy nạp theo $n$. Với $n = 0$, cả hai vế đều bằng 0. Giả sử $s(m) \cdot k = mk + k$. Khi đó
$$ s(m) \cdot s(k) = s(m) \cdot k + s(m) = (mk + k) + s(m) = s(mk + k + m) , $$
và $m \cdot s(k) + s(k) = (mk + m) + s(k) = s(mk + m + k)$. Hai biểu thức bằng nhau, vì phép cộng có tính giao hoán và tính kết hợp. Cuối cùng, $1 \cdot n = s(0) \cdot n = 0 \cdot n + n = n$.

Phần 3. Quy nạp theo $n$. Với $n = 0$: $m \cdot 0 = 0 = 0 \cdot m$ theo phần 1. Giả sử $mk = km$. Khi đó $m \cdot s(k) = mk + m = km + m = s(k) \cdot m$, theo phần 1.

Phần 4. Quy nạp theo $n$. Với $n = 0$, cả hai vế đều bằng 0. Giả sử $(km)j = k(mj)$. Khi đó $(km) \cdot s(j) = (km)j + km = k(mj) + km = k(mj + m) = k(m \cdot s(j))$, theo phần 2.
:::

::: solution exr:nq-int-order
Trong $\mathbb{N}$, $x + t \leq y + t$ kéo theo $x \leq y$: từ $y + t = (x + t) + k$, luật giản ước cho $y = x + k$.

1. Cho $a + b' = a' + b$ và $c + d' = c' + d$, và giả sử $a + d \leq b + c$. Cộng $b' + c'$ vào hai vế:
$$ (a + b') + (d + c') \leq (b + c) + (b' + c') . $$
Vế trái là $(a' + b) + (c + d') = (a' + d') + (b + c)$. Giản ước $b + c$ để được $a' + d' \leq b' + c'$. Chiều ngược lại làm tương tự, với vai trò hoán đổi.
2. Phản xạ: $a + b \leq b + a$. Phản đối xứng: $a + d \leq b + c$ và $c + b \leq d + a$ cho $a + d = b + c$, tức là $(a, b) \sim (c, d)$. Bắc cầu: cộng $a + d \leq b + c$ và $c + f \leq d + e$, rồi giản ước $c + d$, để được $a + f \leq b + e$. Toàn phần: $a + d$ và $b + c$ so sánh được với nhau trong $\mathbb{N}$.
3. Cho $x = [(a, b)]$, $y = [(c, d)]$ và $w = [(e, f)]$. Khẳng định là $(a + e) + (d + f) \leq (b + f) + (c + e)$, tức là $a + d \leq b + c$ với $e + f$ được cộng thêm.
:::

::: solution exr:nq-minus-times-minus
1. $x \cdot 0 = x(0 + 0) = x \cdot 0 + x \cdot 0$. Cộng $-(x \cdot 0)$ vào hai vế để được $0 = x \cdot 0$. Tiếp theo, $(-x)y + xy = (-x + x)y = 0 \cdot y = 0$. Một số $v$ với $u + v = 0$ thì bằng $-u$, vì $v = v + (u + (-u)) = (v + u) + (-u) = -u$. Vậy $(-x)y = -(xy)$. Khi đó $(-x)(-y) = -(x(-y)) = -(-(xy)) = xy$, khi dùng quy tắc này hai lần và @chk:nq-int.
2. Chứng minh của phần 1 chỉ dùng các quy tắc 1 và 2, nên nó đúng với $\odot$. Mỗi số nguyên là $m$ hoặc $-m$ với $m \in \mathbb{N}$ (@prop:int-from-pairs). Với $m, n \in \mathbb{N}$:
$$ (-m) \odot n = -(m \odot n) = -(mn) = (-m)n, \qquad (-m) \odot (-n) = m \odot n = mn = (-m)(-n) , $$
và $m \odot (-n) = m(-n)$ theo cùng cách.
3. Mọi phép nhân trên $\mathbb{Z}$ tuân theo các quy tắc thông thường và mở rộng tích của $\mathbb{N}$ đều phải cho $(-1)(-1) = 1$. Quy tắc này bị luật phân phối buộc phải như vậy, và nó không phải là một quy ước.
:::

::: solution exr:nq-rat-order
1. Cho $(a, b) \sim (a', b')$ và $(c, d) \sim (c', d')$, với cả bốn mẫu số đều dương. Giả sử $ad \leq bc$. Nhân với $b'd' > 0$, và dùng $ab' = a'b$ và $cd' = c'd$:
$$ a'd' \cdot bd = (ab') \, d d' \leq (cd') \, b b' = b'c' \cdot bd . $$
Vì $bd > 0$ nên điều này cho $a'd' \leq b'c'$. Chiều ngược lại làm tương tự.
2. Cho $x = \frac{a}{b}$, $y = \frac{c}{d}$, $w = \frac{e}{f}$ với $b, d, f > 0$, và $ad \leq bc$. Khi đó $x + w = \frac{af + be}{bf}$ và $y + w = \frac{cf + de}{df}$, và
$$ (af + be) \, df = ad f^2 + bdef \leq bc f^2 + bdef = bf \, (cf + de) . $$
Tiếp theo, $0 \leq \frac{a}{b}$ nghĩa là $0 \cdot b \leq 1 \cdot a$, tức là $a \geq 0$. Nếu $a, c \geq 0$ thì $xy = \frac{ac}{bd}$ với $ac \geq 0$ và $bd > 0$.
3. Nếu $b > 0$ thì $\frac{a}{b} > 0$ đúng khi $a > 0$, theo phần 2. Nếu $b < 0$, viết $\frac{a}{b} = \frac{-a}{-b}$, số này dương đúng khi $-a > 0$, tức là $a < 0$.
:::

::: solution exr:nq-dense
1. Từ $x < y$, ta được $2x < x + y < 2y$, bằng cách cộng $x$ rồi cộng $y$. Nhân với $\frac12 > 0$.
2. Gọi $m_1$ là trung bình cộng của $x$ và $y$, và gọi $m_{k + 1}$ là trung bình cộng của $x$ và $m_k$. Khi đó $x < \dots < m_3 < m_2 < m_1 < y$, nên các số $m_k$ đôi một khác nhau và nằm giữa $x$ và $y$.
3. Cho $x > 0$. Phần 1, áp dụng cho $0 < x$, cho $0 < \frac{x}{2} < x$. Vậy $\frac{x}{2}$ là một số hữu tỉ dương nhỏ hơn.
4. Viết $x = \frac{a}{b}$ với $a, b \geq 1$. Lấy $n = b$. Khi đó $\frac{1}{b + 1} < \frac{a}{b}$, vì $b < a(b + 1)$.
:::

::: solution exr:nq-lean-succ-mul
```lean
theorem succ_mul (m n : MyNat) : mul (succ m) n = add (mul m n) n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    show add (mul (succ m) k) (succ m) = add (add (mul m k) m) (succ k)
    rw [ih, add_succ, add_succ, add_assoc, add_assoc, add_comm k m]
```

Sau `ih` và hai lần dùng `add_succ`, mục tiêu là `succ (add (add (mul m k) k) m) = succ (add (add (mul m k) m) k)`. Hai lần dùng `add_assoc` nhóm lại hai vế, và `add_comm k m` làm cho chúng bằng nhau. Đây là quy tắc thứ hai của phần 1 của @prop:nq-mul-rules.
:::

## Gợi ý

::: hint exr:nq-decimals-rational
1. Dời dấu chấm thập phân đi $l$ vị trí, ta được $10^l x = B + x$.
2. Đặt $y = 10^k x - A$, trong đó $A$ là số có các chữ số $a_1 \cdots a_k$. Khi đó $y$ lặp lại từ vị trí đầu tiên, nên $x = \frac{A + y}{10^k}$.
3. Một chiều là phần 2, chiều kia là @prop:nq-decimal-repeats. Công thức cho $0.\overline{9} = \frac{9}{9} = 1$, khớp với @chk:nq-reals.
:::

::: hint exr:nq-gap-three
1. Làm theo chứng minh của @thm:no-rational-square-two. Nếu 3 chia hết $a^2$ thì 3 chia hết $a$: hãy xét các số dư 0, 1 và 2.
2. $M(b) = \frac{b^2 + 3}{2b}$, với $M(b)^2 - 3 = \left(\frac{b^2 - 3}{2b}\right)^2$ và $b - M(b) = \frac{b^2 - 3}{2b}$.
3. Trong phần 2 của chứng minh, dùng $p = \frac{3}{M(q)} = \frac{6q}{q^2 + 3}$, và dùng cận 3 thay cho 2.
4. $2 \mapsto \frac74 \mapsto \frac{97}{56} \mapsto \frac{18817}{10864}$, số này cách $\sqrt3$ không quá $3 \cdot 10^{-9}$.
:::

::: hint exr:nq-recursion-parameter
1. Gọi $F \colon \mathbb{N} \to Y$ là hàm của định lý. Chứng minh bằng quy nạp rằng thành phần thứ nhất của $F(n)$ là $n$, và gọi $f(n)$ là thành phần thứ hai của nó. Về tính duy nhất, một nghiệm thứ hai $f'$ cho hàm $n \mapsto (n, f'(n))$, hàm này thỏa mãn cùng phép đệ quy như $F$.
2. $a = 1$ và $h(n, x) = s(n) \cdot x$.
3. $Y = \mathbb{N} \times \mathbb{N}$, phần tử đầu $(0, 1)$ và bước $g(u, v) = (v, u + v)$.
:::

::: hint exr:nq-lean-add-cancel
Sau đây là một chứng minh:

```lean
theorem add_right_cancel' (m n k : MyNat) (h : add m k = add n k) : m = n := by
  induction k with
  | zero => exact h
  | succ j ih =>
    apply ih
    exact MyNat.succ.inj h
```

Ở bước quy nạp, `h` nói `succ (add m j) = succ (add n j)`, và `MyNat.succ.inj` bỏ `succ` đi. Bổ đề này là tính đơn ánh của hàm liền sau, tiên đề 1 của @def:peano-system.
:::

::: hint exr:nq-peano-unique
1. Dùng định lý với $X = P'$, $a = z'$ và $g = s'$.
2. Đơn ánh: chứng minh bằng quy nạp theo $n$ rằng $\varphi(m) = \varphi(n)$ kéo theo $m = n$ với mọi $m$. Dùng @lem:nq-zero-or-successor cho $m$, và các tiên đề 1 và 2 của hệ thứ hai. Toàn ánh: ảnh của $\varphi$ chứa $z'$ và đóng với $s'$.
3. Quy nạp theo $n$: $\varphi(m + s(n)) = s'(\varphi(m + n)) = s'(\varphi(m) + \varphi(n)) = \varphi(m) + s'(\varphi(n)) = \varphi(m) + \varphi(s(n))$. Với tích, làm theo cùng cách, có dùng các tổng.
:::

::: hint exr:nq-ordered-field-contains-q
1. Nếu $1 < 0$, cộng $-1$ để được $0 < -1$, nên $0 \leq (-1)(-1) = 1$, mâu thuẫn với $1 < 0$.
2. Chứng minh bằng quy nạp rằng $\iota(m + n) = \iota(m) + \iota(n)$, rồi rằng $\iota(mn) = \iota(m)\iota(n)$ và $\iota(n) \geq 0$. Nếu $m < n$ thì $n = m + s(k)$, và $\iota(n) = \iota(m) + \iota(k) + 1 > \iota(m)$.
3. Nếu $a + d = b + c$ thì $\iota(a) + \iota(d) = \iota(b) + \iota(c)$, nên $\iota(a) - \iota(b) = \iota(c) - \iota(d)$. Nếu $ad = bc$ với $b, d \neq 0$ thì $\iota(b), \iota(d) \neq 0$ theo tính đơn ánh trên $\mathbb{Z}$, và $\iota(a)\iota(b)^{-1} = \iota(c)\iota(d)^{-1}$.
:::
