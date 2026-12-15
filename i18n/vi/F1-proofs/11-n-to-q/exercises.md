---
title: Bài tập
source: content/F1-proofs/11-n-to-q/exercises.md
source_hash: "cf7e3609"
translator: agent
reviewed_by: ""
---

::: exercise exr:nq-peano-or-not {level=1}
Với mỗi tập có một phần tử đầu $z$ và một bước $s$ dưới đây, hãy xét xem nó có phải là một hệ Peano (@def:peano-system) không. Nếu không, hãy nêu từng tiên đề không đúng và giải thích lý do.

1. Các lũy thừa của 2, $\{1, 2, 4, 8, \dots\}$, với $z = 1$ và $s(x) = 2x$.
2. $\mathbb{Z}$ với $z = 0$ và $s(n) = n + 1$.
3. $\mathbb{N}$ với $z = 0$ và $s(n) = n + 2$.
4. Tập $\{0\}$ với $z = 0$ và $s(0) = 0$.
5. $\mathbb{N}$ với $z = 1$ và $s(n) = n + 1$.
:::

::: exercise exr:nq-compute-recursion {level=1}
1. Tính $2 + 3$ và $3 \cdot 2$ từ @eq:nq-add và @eq:nq-mul, từng bước một, như trong @sec:nat-arithmetic. Viết mỗi số dưới dạng một số liền sau, chẳng hạn $3 = s(2)$, khi bạn cần.
2. Định lý đệ quy (@thm:recursion-theorem) với $X = \mathbb{N}$, $a = 3$ và $g(x) = x^2$ cho một hàm $f$. Tính $f(0)$, $f(1)$, $f(2)$ và $f(3)$, và tìm một công thức cho $f(n)$.
3. Định lý cho hàm $f$ nào với $X = \{0, 1\}$, $a = 0$ và $g(x) = 1 - x$? Hãy mô tả tập các $n$ với $f(n) = 1$.
:::

::: exercise exr:nq-add-assoc {level=1}
Chứng minh rằng $(k + m) + n = k + (m + n)$ với mọi $k, m, n \in \mathbb{N}$. Dùng quy nạp theo $n$ và chỉ dùng @eq:nq-add. Sau đó chứng minh $s(n) = n + 1$ và $n + 1 = 1 + n$ từ các kết quả của @sec:nat-arithmetic.
:::

::: exercise exr:nq-pairs-compute {level=1}
Tính toán với các đại diện, và cho mỗi kết quả dưới dạng một số nguyên thông thường hoặc một phân số ở dạng tối giản.

1. $[(3, 7)] + [(5, 1)]$ và $[(3, 7)] \cdot [(5, 1)]$ trong $\mathbb{Z}$.
2. $-[(4, 9)]$, và số nguyên $x$ với $x + [(6, 2)] = [(1, 8)]$.
3. $\frac23 + \frac{-1}{6}$ và $\frac{3}{-4} \cdot \frac{8}{9}$ trong $\mathbb{Q}$, bằng @eq:nq-rat-ops.
4. Nghịch đảo của $\frac{-4}{6}$, và một cặp $(a, b)$ với $b > 0$ trong lớp của nó.
:::

::: exercise exr:nq-decimals-compute {level=1 compute=true}
1. Dùng phép chia dài để tìm khai triển thập phân của $\frac{1}{13}$, $\frac37$ và $\frac{1}{12}$. Đánh dấu khối lặp lại.
2. Viết $0.\overline{36}$ và $0.1\overline{6}$ dưới dạng phân số tối giản.
3. Dùng hàm `Expand` của @sec:rationals để tìm mọi $q$ với $3 \leq q \leq 50$ mà khối của $\frac{1}{q}$ có $q - 1$ chữ số, độ dài lớn nhất mà @prop:nq-decimal-repeats cho phép. Các số này có điểm gì chung?
:::

::: exercise exr:nq-lean-add-assoc {level=1 lean=true}
Trong khung cảnh của @sec:numbers-in-lean, hãy hoàn thành chứng minh rằng phép cộng trên `MyNat` có tính kết hợp:

```lean
theorem add_assoc' (a b c : MyNat) : add (add a b) c = add a (add b c) := by
  induction c with
  | zero => sorry
  | succ k ih => sorry
```

So sánh các bước với chứng minh của bạn cho @exr:nq-add-assoc.
:::

::: exercise exr:nq-mul-comm {level=2}
Chứng minh các phần 1, 3 và 4 của @prop:nq-mul-rules. Với phần 3, dùng quy nạp theo $n$, và dùng phần 1 trong bước quy nạp.
:::

::: exercise exr:nq-int-order {level=2}
Với các số nguyên, cho $[(a, b)] \leq [(c, d)]$ nghĩa là $a + d \leq b + c$, như trong @sec:integer-pairs.

1. Chứng minh rằng quan hệ này xác định tốt: nếu $(a, b) \sim (a', b')$ và $(c, d) \sim (c', d')$ thì $a + d \leq b + c$ đúng khi và chỉ khi $a' + d' \leq b' + c'$.
2. Chứng minh rằng nó là một thứ tự toàn phần trên $\mathbb{Z}$.
3. Chứng minh rằng $x \leq y$ kéo theo $x + w \leq y + w$ với mọi số nguyên $x, y, w$.
:::

::: exercise exr:nq-minus-times-minus {level=2}
1. Chỉ dùng các quy tắc 1 và 2 của @prop:nq-int-rules, hãy chứng minh rằng $x \cdot 0 = 0$, $(-x) y = -(xy)$ và $(-x)(-y) = xy$ với mọi số nguyên $x, y$.
2. Cho $\odot$ là một phép nhân bất kỳ trên $\mathbb{Z}$ mà các quy tắc 1 và 2 của @prop:nq-int-rules đúng với nó, với $\odot$ thay cho tích. Giả sử $\odot$ khớp với tích của $\mathbb{N}$ trên bản sao của $\mathbb{N}$: $m \odot n = mn$ với mọi $m, n \in \mathbb{N}$. Chứng minh rằng $x \odot y = xy$ với mọi số nguyên $x$ và $y$.
3. Giải thích phần 2 nói gì về quy tắc “âm nhân âm thành dương”.
:::

::: exercise exr:nq-rat-order {level=2}
Với các số hữu tỉ có mẫu số dương $b, d > 0$, cho $\frac{a}{b} \leq \frac{c}{d}$ nghĩa là $ad \leq bc$, như trong @sec:rationals.

1. Chứng minh rằng quan hệ này xác định tốt. Dùng sự kiện $u \leq v$ và $w > 0$ kéo theo $uw \leq vw$ trong $\mathbb{Z}$, và điều ngược lại.
2. Chứng minh rằng $x \leq y$ kéo theo $x + w \leq y + w$, và $0 \leq x$ và $0 \leq y$ kéo theo $0 \leq xy$.
3. Chứng minh rằng $\frac{a}{b} > 0$ đúng khi và chỉ khi $a$ và $b$ cùng dấu.
:::

::: exercise exr:nq-dense {level=2}
1. Cho $x < y$ là các số hữu tỉ. Chứng minh rằng $x < \frac{x + y}{2} < y$.
2. Suy ra rằng có vô số số hữu tỉ nằm giữa $x$ và $y$.
3. Chứng minh rằng không có số hữu tỉ $x > 0$ nào là số hữu tỉ dương nhỏ nhất.
4. Chứng minh rằng với mỗi số hữu tỉ $x > 0$, có một số tự nhiên $n$ với $\frac{1}{n + 1} < x$.
:::

::: exercise exr:nq-lean-succ-mul {level=2 lean=true}
Trong khung cảnh của @sec:numbers-in-lean, với `mul` được định nghĩa như ở đó, hãy hoàn thành chứng minh:

```lean
theorem succ_mul (m n : MyNat) : mul (succ m) n = add (mul m n) n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    show add (mul (succ m) k) (succ m) = add (add (mul m k) m) (succ k)
    sorry
```

Dùng `ih`, `add_succ`, `add_assoc` và `add_comm`. Đây là phần nào của @prop:nq-mul-rules?
:::

::: exercise exr:nq-decimals-rational {level=3}
1. Cho $x = 0.\overline{b_1 b_2 \cdots b_l}$, một số thập phân có khối $l$ chữ số lặp lại từ vị trí đầu tiên. Gọi $B$ là số tự nhiên có các chữ số $b_1 b_2 \cdots b_l$. Chứng minh rằng $x = \frac{B}{10^l - 1}$. Bạn có thể dùng $(10^l - 1) x = B$, như trong ví dụ $0.\overline{27}$ của @sec:rationals.
2. Mở rộng điều này cho một số thập phân $0.a_1 \cdots a_k \overline{b_1 \cdots b_l}$ lặp lại từ vị trí $k + 1$.
3. Suy ra rằng một số thực là hữu tỉ khi và chỉ khi khai triển thập phân của nó lặp lại. Công thức của phần 1 cho gì với $0.\overline{9}$?
:::

::: exercise exr:nq-gap-three {level=3}
Đặt $B = \{q \in \mathbb{Q} : q^2 < 3\}$.

1. Chứng minh rằng không có số hữu tỉ nào có bình phương bằng 3.
2. Tìm một ánh xạ $M(b)$ giống ánh xạ $N$ của @sec:gaps-in-q, và chứng minh hai đẳng thức thay cho @eq:nq-newton.
3. Chứng minh rằng $B$ không có cận trên nhỏ nhất trong $\mathbb{Q}$.
4. Bắt đầu từ 2 và áp dụng $M$ ba lần. Kết quả gần $\sqrt3$ đến mức nào?
:::

::: exercise exr:nq-recursion-parameter {level=3}
Cho $X$ là một tập, cho $a \in X$, và cho $h \colon \mathbb{N} \times X \to X$ là một hàm.

1. Chứng minh rằng có đúng một hàm $f \colon \mathbb{N} \to X$ với $f(0) = a$ và $f(s(n)) = h(n, f(n))$ với mỗi $n$. Áp dụng @thm:recursion-theorem cho tập $Y = \mathbb{N} \times X$, phần tử đầu $(0, a)$ và bước $g(n, x) = (s(n), h(n, x))$.
2. Dùng phần 1 để định nghĩa $n!$.
3. Các số Fibonacci thỏa mãn $F_0 = 0$, $F_1 = 1$ và $F_{n + 2} = F_{n + 1} + F_n$. Hãy chọn một tập $Y$, một phần tử đầu và một bước sao cho @thm:recursion-theorem cho các cặp $(F_n, F_{n + 1})$.
:::

::: exercise exr:nq-lean-add-cancel {level=3 lean=true}
Trong khung cảnh của @sec:numbers-in-lean, hãy chứng minh luật giản ước bên phải:

```lean
theorem add_right_cancel' (m n k : MyNat) (h : add m k = add n k) : m = n := by
  sorry
```

Dùng quy nạp theo `k`. Lean tạo ra bổ đề `MyNat.succ.inj : succ a = succ b → a = b` từ định nghĩa của `MyNat`. Bổ đề này biểu diễn tiên đề nào của @def:peano-system?
:::

::: exercise exr:nq-peano-unique {level=4 source=dedekind1888}
Cho $(P, z, s)$ và $(P', z', s')$ là hai hệ Peano.

1. Dùng @thm:recursion-theorem để có một hàm $\varphi \colon P \to P'$ với $\varphi(z) = z'$ và $\varphi(s(n)) = s'(\varphi(n))$.
2. Chứng minh rằng $\varphi$ là một song ánh.
3. Chứng minh rằng $\varphi$ giữ nguyên tổng và tích: $\varphi(m + n) = \varphi(m) + \varphi(n)$ và $\varphi(mn) = \varphi(m) \varphi(n)$, trong đó mỗi hệ có số học của @sec:nat-arithmetic.

Vậy hai hệ Peano bất kỳ chỉ khác nhau ở tên gọi các phần tử. Dedekind đã chứng minh điều này năm 1888.
:::

::: exercise exr:nq-ordered-field-contains-q {level=4}
Cho $F$ là một trường sắp thứ tự: một trường có một thứ tự toàn phần sao cho $x \leq y$ kéo theo $x + w \leq y + w$, và $0 \leq x$ và $0 \leq y$ kéo theo $0 \leq xy$.

1. Chứng minh rằng $0 < 1$ trong $F$.
2. Định nghĩa $\iota \colon \mathbb{N} \to F$ bằng đệ quy, với $\iota(0) = 0$ và $\iota(s(n)) = \iota(n) + 1$. Chứng minh rằng $\iota$ giữ nguyên tổng, tích và thứ tự, và nó là đơn ánh.
3. Mở rộng $\iota$ lên $\mathbb{Z}$ bởi $\iota([(a, b)]) = \iota(a) - \iota(b)$, rồi lên $\mathbb{Q}$ bởi $\iota(\frac{a}{b}) = \iota(a) \, \iota(b)^{-1}$. Chứng minh rằng cả hai quy tắc đều xác định tốt, và ánh xạ $\mathbb{Q} \to F$ là đơn ánh và giữ nguyên tổng, tích và thứ tự.

Vậy mỗi trường sắp thứ tự đều chứa một bản sao của $\mathbb{Q}$. Nói riêng, $\mathbb{R}$ cũng vậy.
:::

## Cùng trao đổi

- Các tiên đề Peano không nói gì về việc một số là gì. Chúng chỉ nói các số liên kết với nhau như thế nào. Số 3 là một đối tượng, hay là một vị trí trong một chuỗi? Hãy thảo luận với một người bạn xem @exr:nq-peano-unique có giải quyết được câu hỏi này không.
- Quy tắc “âm nhân âm thành dương” thường được dạy như một sự thật. Sau @exr:nq-minus-times-minus, bạn sẽ giải thích nó cho một học sinh nhỏ tuổi hơn như thế nào, mà không dùng các cặp?
- Trong chương này, số hữu tỉ $\frac12$ là một tập gồm vô số cặp, còn trong Lean nó là một cặp đã rút gọn. Cả hai cho cùng một số học. Bạn thích cách mô tả nào hơn, và vì sao?
- Các số hữu tỉ có lỗ hổng, vậy mà mỗi phép đo trong thực tế đều cho một số hữu tỉ. Vậy rốt cuộc vì sao ta cần số thực? Hãy thu thập các lý lẽ ủng hộ và phản đối.
