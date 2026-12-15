---
title: Lời giải
source: content/F1-proofs/10-cardinality/solutions.md
source_hash: "4c33ca1f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:card-same-size
1. $n \mapsto n - 1$. Hàm ngược của nó là $n \mapsto n + 1$.
2. $f(x) = 4x + 3$, với hàm ngược $f^{-1}(y) = \frac{y - 3}{4}$. Cả hai đều là hàm tuyến tính tăng, và $f(0) = 3$, $f(1) = 7$.
3. $k(3) = \frac{3}{1 + 3} = \frac34$ và $h(-\frac12) = \frac{-1/2}{1 - 1/2} = -1$. Kiểm tra: $k(-1) = \frac{-1}{1 + 1} = -\frac12$.
:::

::: answer chk:card-finite
1. Trường hợp 2. Ở đó $f(k) = n + 1$ với một $k \leq n + 1$ nào đó. Vì $k \neq n + 2$ và $f$ là đơn ánh, nên $f(n + 2) \neq f(k) = n + 1$.
2. Bồ câu là 13 người và chuồng là 12 tháng. Một hàm từ một tập 13 phần tử tới một tập 12 phần tử không là đơn ánh, nên có hai người cùng tháng sinh.
3. Hàm $n \mapsto n^2$ từ $\mathbb{N}$ tới tập này là đơn ánh, vì $n^2 = m^2$ với $n, m \geq 0$ cho $n = m$. Theo @prop:card-nat-infinite, tập này vô hạn.
:::

::: answer chk:card-countable
1. $\pi(2, 5) = T(7) + 5 = 28 + 5 = 33$. Với vị trí 20: $T(5) = 15 \leq 20 < 21 = T(6)$, nên $d = 5$, $n = 20 - 15 = 5$ và $m = 0$. Cặp đó là $(0, 5)$.
2. $\frac57 \leftarrow \frac52 \leftarrow \frac32 \leftarrow \frac12 \leftarrow \frac11$. Một phân số nhỏ hơn 1 là một con trái, nên cha của nó là $\frac{a}{b - a}$. Một phân số lớn hơn 1 là một con phải, với cha là $\frac{a - b}{b}$.
3. Hàm $n \mapsto 2n + 1$ là một song ánh từ $\mathbb{N}$ tới các số lẻ dương. Một lý do khác: tập này là một tập con của $\mathbb{N}$ (@cor:card-subset-countable).
:::

::: answer chk:card-unions
1. Phòng $\pi(3, 2) = T(5) + 2 = 17$.
2. $c(a_1, a_2, a_3) = 2^{a_1 + 1} 3^{a_2 + 1} 5^{a_3 + 1}$, nên $a_1 + 1 = 2$, $a_2 + 1 = 4$ và $a_3 + 1 = 1$. Danh sách là $(1, 3, 0)$.
3. Đó là $\mathbb{Q} \times \mathbb{Q}$, một tích của hai tập đếm được (@prop:card-product-countable).
:::

::: answer chk:card-diagonal
1. Đường chéo là $f(0)_0 = 1$, $f(1)_1 = 0$, $f(2)_2 = 1$. Lật từng số: $d$ bắt đầu bằng $(0, 1, 0)$.
2. $(1, 0, 0, 1, 0, 0, 1)$. Các vị trí 0, 3 và 6 là bội của 3.
3. Có. Một dãy bằng 0 kể từ một vị trí nào đó được cho bởi một danh sách hữu hạn các số 0 và 1, gồm các số hạng của nó tới số 1 cuối cùng. Các danh sách hữu hạn các số tự nhiên lập thành một tập đếm được (@prop:card-finite-sequences), nên các dãy này cũng vậy.
:::

::: answer chk:card-cantor
1. $1 \notin f(1) = \varnothing$, nên $1 \in D$. Và $2 \in f(2)$, nên $2 \notin D$. Do đó $D = \{1\}$, không phải $f(1)$ cũng không phải $f(2)$.
2. Mỗi $n$ nằm trong $f(n) = \{0, \dots, n\}$, nên $D = \varnothing$. Mỗi giá trị $f(n)$ đều chứa 0, nên $\varnothing$ không là giá trị nào.
3. Ánh xạ bao hàm $n \mapsto n$ từ $\mathbb{N}$ tới $\mathbb{Q}$ là đơn ánh.
:::

::: answer chk:card-sb
1. $h(6) = 7$ vì 6 chẵn, và $h(7) = 6$ vì 7 lẻ.
2. $g(B)$ là tập các số chẵn, nên $C_0$ là tập các số lẻ. Khi đó $C_1 = g(f(C_0)) = \{4m \mid m \text{ lẻ}\}$ và $C_2 = \{16m \mid m \text{ lẻ}\}$.
3. Ánh xạ bao hàm $\mathbb{N} \to \mathbb{Z}$, và hàm từ $\mathbb{Z}$ tới $\mathbb{N}$ cho bởi $n \mapsto 2n$ với $n \geq 0$ và $n \mapsto -2n - 1$ với $n < 0$.
:::

::: answer chk:card-ch
1. Cỡ $\aleph_0$ của $\mathbb{N}$ và cỡ của continuum, tức là cỡ của $\mathbb{R}$, cũng là cỡ của $\mathcal{P}(\mathbb{N})$. Giả thuyết nói rằng không có cỡ nào nằm ngặt giữa hai cỡ đó.
2. Hợp đếm được của các tập đếm được (@prop:card-countable-union) đã dùng tiên đề chọn đếm được. Định lý Cantor và định lý Schröder-Bernstein không cần tiên đề chọn.
:::

::: answer chk:card-lean
1. Giá trị là 5. Dòng `invFun m := m.1 / 2` tính nó: $10 / 2 = 5$.
2. Đó là $d_n$, phần lật của phần tử đường chéo $f(n)_n$, nên $d_n = 1 - f(n)_n$, với 0 và 1 thay cho `false` và `true`.
3. Mục tiêu là `False`, với giả thiết `hf` rằng `f` là toàn ánh.
:::

## Bài tập

::: solution exr:card-explicit-bijections
1. $n \mapsto n + 5$, với hàm ngược $m \mapsto m - 5$.
2. $n \mapsto 3n$, với hàm ngược $m \mapsto m / 3$.
3. $n \mapsto 2n + 1$, với hàm ngược $m \mapsto \frac{m - 1}{2}$. Mỗi số nguyên lẻ $m$ cho một số nguyên $\frac{m - 1}{2}$.
4. $x \mapsto 3x + 2$, với hàm ngược $y \mapsto \frac{y - 2}{3}$.
5. $(a, b) \mapsto 2(a - 1) + b$. Hàm ngược gửi $k$ tới $(\lceil k/2 \rceil, 2 - (k \bmod 2))$, trong đó $\lceil x \rceil$ là số nguyên nhỏ nhất không nhỏ hơn $x$. Viết thành bảng: $1 \mapsto (1, 1)$, $2 \mapsto (1, 2)$, $3 \mapsto (2, 1)$, $4 \mapsto (2, 2)$, $5 \mapsto (3, 1)$, $6 \mapsto (3, 2)$.

Trong mỗi trường hợp, hợp hai hàm theo cả hai thứ tự và kiểm tra rằng bạn được hàm đồng nhất.
:::

::: solution exr:card-finite-or-not
1. Hữu hạn, với 32 phần tử $0, 1, \dots, 31$, vì $31^2 = 961$ và $32^2 = 1024$.
2. Vô hạn đếm được. Nó là một tập con của $\mathbb{N}$, và nó vô hạn theo định lý Euclid (@thm:infinitely-many-primes).
3. Vô hạn đếm được. Nó là một tập con của $\mathbb{Q}$, và $n \mapsto \frac{1}{n + 1}$ là một đơn ánh từ $\mathbb{N}$ vào nó.
4. Không đếm được. Xem @exr:card-irrationals-uncountable.
5. Hữu hạn, với $2^{10} = 1024$ phần tử.
6. Vô hạn đếm được. Một từ là một danh sách hữu hạn các chữ cái, nên áp dụng được @prop:card-finite-sequences, và các từ a, aa, aaa, cứ thế tiếp tục, cho thấy tập này vô hạn.
7. Không đếm được, theo @cor:card-power-nat-uncountable.
:::

::: solution exr:card-pairing-compute
1. $\pi(5, 2) = T(7) + 2 = 30$ và $\pi(0, 10) = T(10) + 10 = 65$.
2. $T(9) = 45 \leq 50 < 55 = T(10)$, nên $d = 9$, $n = 5$, $m = 4$: cặp $(4, 5)$. Và $T(44) = 990 \leq 1000 < 1035 = T(45)$, nên $d = 44$, $n = 10$, $m = 34$: cặp $(34, 10)$.
3. $T(d) \leq p$ nghĩa là $d^2 + d \leq 2p$, tức là $4d^2 + 4d + 1 \leq 8p + 1$, tức là $(2d + 1)^2 \leq 8p + 1$. Cả hai vế đều dương, nên điều này tương đương với $2d + 1 \leq \sqrt{8p + 1}$, hay $d \leq (\sqrt{8p + 1} - 1)/2$. Đường chéo của $p$ là số $d$ lớn nhất với $T(d) \leq p$, chính là phần nguyên của vế phải. Với $p = 1000$: $\sqrt{8001} \approx 89.45$, và $(89.45 - 1)/2 \approx 44.2$, nên $d = 44$.
4. Trong Python: `d = (math.isqrt(8*p + 1) - 1) // 2`, rồi `n = p - d*(d + 1)//2` và `m = d - n`. Phép lấy căn bậc hai nguyên cho $\lfloor \sqrt{8p + 1} \rfloor$, và vì $2d + 1$ là một số nguyên, nên $2d + 1 \leq \sqrt{8p+1}$ đúng khi và chỉ khi $2d + 1 \leq \lfloor \sqrt{8p+1} \rfloor$. Vậy công thức chính xác với mọi $p$.
:::

::: solution exr:card-pigeonhole-apply
1. Bồ câu là 367 người, và chuồng là nhiều nhất 366 ngày trong năm.
2. Chuồng là năm cặp $\{1, 10\}$, $\{2, 9\}$, $\{3, 8\}$, $\{4, 7\}$ và $\{5, 6\}$, và mỗi số đi vào cặp của nó. Sáu số trong năm chuồng: có hai số nằm trong cùng một cặp, và tổng của chúng là 11.
3. Chuồng là bốn số dư $0, 1, 2, 3$ khi chia cho 4. Có hai trong năm số nguyên có cùng số dư, nên hiệu của chúng là một bội của 4.
4. Chuồng là năm mươi cặp $\{1, 2\}, \{3, 4\}, \dots, \{99, 100\}$. Có hai trong 51 số nằm trong cùng một cặp, nên chúng là hai số liên tiếp.
:::

::: solution exr:card-diagonal-list
1. Đường chéo là $0, 1, 0, 0, 1$, nên $d$ bắt đầu bằng $1, 0, 1, 1, 0$.
2. $d$ khác $f(0)$ tại vị trí 0, khác $f(1)$ tại vị trí 1, khác $f(2)$ tại vị trí 0, khác $f(3)$ tại vị trí 3, và khác $f(4)$ tại vị trí 1. Chứng minh bảo đảm có một chỗ khác tại vị trí $k$, nhưng có thể có một chỗ khác sớm hơn.
3. Không. Danh sách mới vẫn là một danh sách các dãy, nên @thm:cantor-diagonal áp dụng được cho nó, và đường chéo đã lật của chính nó bị thiếu. Thêm từng dãy một không bao giờ làm cho danh sách đầy đủ.
:::

::: solution exr:card-lean-pigeonhole
```lean
example (f : Fin 10 → Fin 9) : ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```

Phần `by simp` chứng minh `Fintype.card (Fin 9) < Fintype.card (Fin 10)`, tức là $9 < 10$. Phát biểu này nói: nếu 10 con bồ câu đậu trong 9 chuồng, thì có hai con bồ câu khác nhau $x$ và $y$ đậu trong cùng một chuồng.
:::

::: solution exr:card-finite-subsets
1. $b(\{0, 2, 3\}) = 1 + 4 + 8 = 13$. Và $100 = 64 + 32 + 4 = 2^6 + 2^5 + 2^2$, nên $S = \{2, 5, 6\}$.
2. Mỗi số tự nhiên có đúng một cách viết trong hệ cơ số 2, dưới dạng tổng của các lũy thừa khác nhau của 2. Sự tồn tại cho thấy $b$ là toàn ánh, và tính duy nhất cho thấy $b$ là đơn ánh. Hàm ngược gửi $m$ tới tập các vị trí của các chữ số 1 của $m$ trong hệ cơ số 2.
3. Theo phần 2, tập $F$ là đếm được. Nếu tập $I$ các tập con vô hạn cũng đếm được, thì $\mathcal{P}(\mathbb{N}) = F \cup I$ sẽ đếm được theo @prop:card-union-two. Điều này mâu thuẫn với @cor:card-power-nat-uncountable.
:::

::: solution exr:card-interval-bijection
1. Với $0 < x < 1$, giá trị $\frac{x}{1 - x}$ là dương. Với $y > 0$, phương trình $y = \frac{x}{1 - x}$ cho $x = \frac{y}{1 + y}$, nằm trong $(0, 1)$. Vậy $y \mapsto \frac{y}{1 + y}$ là hàm ngược, và hàm đã cho là một song ánh theo @thm:bijective-iff-inverse.
2. Với $0 < x < 1$, $\frac1x > 1$. Hàm $y \mapsto \frac1y$ từ $(1, \infty)$ tới $(0, 1)$ là hàm ngược của nó, vì $\frac{1}{1/x} = x$.
3. $x \mapsto e^x$, với hàm ngược $y \mapsto \ln y$.
4. Phần 1 cho $(0, 1) \approx (0, \infty)$, và phần 3 cho $\mathbb{R} \approx (0, \infty)$. Theo tính đối xứng và tính bắc cầu, $(0, 1) \approx \mathbb{R}$. Một song ánh tường minh là $x \mapsto \ln \frac{x}{1 - x}$.
:::

::: solution exr:card-union-finite
1. Cho $f \colon A \to \{1, \dots, m\}$ và $g \colon B \to \{1, \dots, n\}$ là các song ánh. Đặt $h(a) = f(a)$ với $a \in A$, và $h(b) = m + g(b)$ với $b \in B$. Vì $A$ và $B$ rời nhau, điều này định nghĩa một hàm duy nhất trên $A \cup B$. Hàm ngược của nó gửi $k \leq m$ tới $f^{-1}(k)$ và $k > m$ tới $g^{-1}(k - m)$.
2. $A$ và $B \setminus A$ rời nhau, với hợp là $A \cup B$. Ngoài ra $B$ là hợp rời của $A \cap B$ và $B \setminus A$. Theo phần 1, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \setminus A \rvert$ và $\lvert B \rvert = \lvert A \cap B \rvert + \lvert B \setminus A \rvert$. Trừ hai đẳng thức.
3. Nếu $\lvert B \rvert = 0$, thì $B = \varnothing$, và $A \times B = \varnothing$. Giả sử công thức đúng với các tập có $n$ phần tử, và cho $\lvert B \rvert = n + 1$. Chọn $b \in B$ và đặt $B' = B \setminus \{b\}$. Khi đó $A \times B$ là hợp rời của $A \times B'$ và $A \times \{b\}$, hai tập có $\lvert A \rvert n$ và $\lvert A \rvert$ phần tử. Theo phần 1, $\lvert A \times B \rvert = \lvert A \rvert (n + 1)$.
:::

::: solution exr:card-equinumerous-power
1. Đặt $H(S) = h(S)$ với $S \subseteq A$, và $K(T) = h^{-1}(T)$ với $T \subseteq B$, ảnh qua hàm ngược. Khi đó $K(H(S)) = h^{-1}(h(S)) = S$, vì mỗi phần tử $h(s)$ quay về $s$. Tương tự, $H(K(T)) = T$. Vậy $H$ là một song ánh.
2. Hàm $(b, b') \mapsto (h^{-1}(b), h^{-1}(b'))$ là hàm ngược của nó.
3. Lấy một song ánh $h \colon \mathbb{Q} \to \mathbb{N}$ (@thm:rationals-countable). Phần 1 cho $\mathcal{P}(\mathbb{Q}) \approx \mathcal{P}(\mathbb{N})$. Phần 2 cho $\mathbb{Q} \times \mathbb{Q} \approx \mathbb{N} \times \mathbb{N}$, và $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ theo @prop:card-pairing.
:::

::: solution exr:card-calkin-wilf-compute
1. $\frac15, \frac54, \frac47, \frac73, \frac38, \frac85, \frac57, \frac72, \frac27, \frac75, \frac58, \frac83, \frac37, \frac74, \frac45, \frac51$.
2. Một con trái $\frac{a}{a + b}$ nhỏ hơn 1, và một con phải $\frac{a + b}{b}$ lớn hơn 1. Vậy với $\frac ab$ có $a < b$, cha $\frac{a'}{b'}$ thỏa $a' = a$ và $a' + b' = b$, tức là cha bằng $\frac{a}{b - a}$. Trường hợp $a > b$ cũng vậy, với con phải. Các cha của $\frac37$ là $\frac34$, $\frac31$, $\frac21$ và $\frac11$.
3. Từ gốc: $\frac21$ là một con phải, $\frac31$ là một con phải, $\frac34$ là một con trái và $\frac37$ là một con trái. Từ đó là RRLL, tức là $1100$ trong hệ cơ số 2, nghĩa là 12. Trong phần 1, phân số $\frac37$ nằm ở vị trí 12, đếm từ 0.
4. Bốn tầng đầu có $1 + 2 + 4 + 8 = 15$ phân số, nên $\frac37$ là phân số thứ $15 + 13 = 28$.
:::

::: solution exr:card-irrationals-uncountable
1. $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$. Nếu cả hai phần đều đếm được, thì $\mathbb{R}$ sẽ đếm được theo @prop:card-union-two, mâu thuẫn với @ex:card-reals-uncountable.
2. Hàm $x \mapsto a + (b - a) x$ là một song ánh từ $(0, 1)$ tới $(a, b)$, nên $(a, b)$ không đếm được. Các số hữu tỉ của nó lập thành một tập đếm được, nên theo lập luận của phần 1, các số vô tỉ của nó lập thành một tập không đếm được.
3. Nếu mọi số thực đều là số đại số, thì $\mathbb{R}$ sẽ đếm được. Vậy có một số thực siêu việt, và theo lập luận của phần 1, các số siêu việt thậm chí lập thành một tập không đếm được.
:::

::: solution exr:card-no-universal-set
1. Mỗi tập con $S$ của $V$ là một tập, nên $S \in V$.
2. $V$ không rỗng, vì $\varnothing \in V$. Đặt $r(x) = x$ nếu $x$ là một tập con của $V$, và $r(x) = \varnothing$ trong trường hợp còn lại. Khi đó $r \colon V \to \mathcal{P}(V)$, và $r(S) = S$ với mỗi $S \in \mathcal{P}(V)$, nên $r$ là toàn ánh. Nó là một nghịch đảo trái của phép nhúng, như trong @prop:left-inverse-injective.
3. @thm:cantor-power-set nói rằng không có hàm $V \to \mathcal{P}(V)$ nào là toàn ánh. Vậy $V$ không tồn tại.
4. $D = \{x \in V \mid x \notin r(x)\}$. Với mỗi tập $x$ là một tập con của $V$, mà theo phần 1 thì đó là mọi tập, ta có $r(x) = x$, nên $D = \{x \mid x \notin x\}$. Đây là tập Russell. Chứng minh của Cantor áp dụng cho tập của mọi tập cho ra nghịch lý Russell, và đó là cách Russell tìm ra nó.
:::

::: solution exr:card-lean-cantor
```lean
example {α : Type} (f : α → α → Bool) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨a, ha⟩ := hf (fun x => !f x x)
  have h := congrFun ha a
  simp at h
```

Các dòng này là các dòng của `diagonal`, với `α` thay cho `ℕ`. Với $\alpha = \mathbb{N}$, một hàm `ℕ → Bool` là một dãy các số 0 và 1, nên `f` là một danh sách các dãy, và kết quả chính là @thm:cantor-diagonal. Với $\alpha$ bất kỳ, một hàm $\alpha \to$ `Bool` là hàm chỉ thị của một tập con của $\alpha$, như trong @sec:diagonal-argument. Vậy `f` gán một tập con cho mỗi phần tử của $\alpha$, và kết quả nói rằng không có cách gán nào như vậy chạm tới mọi tập con. Đường chéo đã lật `fun x => !f x x` là hàm chỉ thị của tập $D$ của Cantor.
:::

::: hint exr:card-closed-open-interval
1. Đặt $h(0) = \frac12$, $h(1) = \frac13$, $h(\frac1n) = \frac{1}{n + 2}$ với $n \geq 2$, và $h(x) = x$ với mọi $x$ khác. Các điểm $0, 1, \frac12, \frac13, \dots$ đóng vai các vị khách, và mỗi điểm chuyển đi hai phòng. Kiểm tra rằng $h$ là đơn ánh và mỗi điểm của $(0, 1)$ đều là một giá trị.
2. Dùng cùng ý tưởng với $0 \mapsto \frac12$ và $\frac1n \mapsto \frac{1}{n + 1}$ với $n \geq 2$.
3. Cho $c_0, c_1, \dots$ là các phần tử của một tập con vô hạn đếm được, được chọn với $c_0 = a$. (Nếu $a$ không nằm trong tập con đó, hãy thêm nó vào.) Gửi $c_n$ tới $c_{n+1}$ và giữ nguyên mọi phần tử khác. Đây là một song ánh từ $A$ tới $A \setminus \{a\}$.
:::

::: hint exr:card-functions-uncountable
1. Đặt $g(n) = f_n(n) + 1$. Khi đó $g(n) \neq f_n(n)$, nên $g \neq f_n$ với mỗi $n$.
2. Một dãy các số 0 và 1 là một hàm $\mathbb{N} \to \mathbb{N}$ với các giá trị 0 và 1, nên phép nhúng là một đơn ánh. Một tập con của một tập đếm được là đếm được.
3. Một hàm tăng ngặt $f$ được xác định bởi tập giá trị $f(\mathbb{N})$ của nó, là một tập con vô hạn của $\mathbb{N}$. Mỗi tập con vô hạn là tập giá trị của một hàm tăng ngặt: liệt kê các phần tử của nó theo thứ tự tăng dần. Theo @exr:card-finite-subsets, các tập con vô hạn lập thành một tập không đếm được.
4. Một hàm như vậy được cho bởi danh sách hữu hạn các giá trị của nó, tới giá trị khác 0 cuối cùng, nên áp dụng được @prop:card-finite-sequences.
:::

::: hint exr:card-infinite-countable-subset
1. Nếu $A \setminus \{a_0, \dots, a_n\}$ rỗng, thì $A = \{a_0, \dots, a_n\}$ sẽ hữu hạn. Các phần tử khác nhau, vì mỗi phần tử mới tránh các phần tử cũ.
2. $n \mapsto a_n$ là một song ánh từ $\mathbb{N}$ tới $\{a_0, a_1, \dots\}$. Phần 1 thực hiện vô hạn lần chọn mà không có quy tắc nào, nên nó dùng tiên đề chọn, ở một dạng gọi là tiên đề chọn phụ thuộc. Không có tiên đề chọn, một số mô hình của lý thuyết tập hợp chứa các tập vô hạn không có tập con vô hạn đếm được nào.
3. Đặt $h(a_n) = a_{n+1}$, và $h(x) = x$ với mỗi $x$ không nằm trong dãy. Khi đó $h$ là một song ánh từ $A$ tới $A \setminus \{a_0\}$.
:::

::: hint exr:card-divisor-pigeonhole
1. Phần lẻ $m$ nằm trong $\{1, 3, 5, \dots, 2n - 1\}$, một tập có $n$ phần tử.
2. Có hai số được chọn có cùng phần lẻ: $2^k m$ và $2^l m$ với $k < l$. Số thứ nhất chia hết số thứ hai.
3. $\{n + 1, n + 2, \dots, 2n\}$. Thương của hai số trong đó lớn hơn 1 và nhỏ hơn 2.
4. Dùng $n$ cặp $\{1, 2\}, \{3, 4\}, \dots, \{2n - 1, 2n\}$ làm chuồng. Hai số liên tiếp không có ước chung nào lớn hơn 1.
:::

::: hint exr:card-lean-odd
Cả hai chứng minh đều làm theo `evenEquiv`. Với `left_inv`, mục tiêu là `(2 * n + 1) / 2 = n`, sau `show`, và `omega` chứng minh nó. Với `right_inv`, bắt đầu bằng `obtain ⟨k, hk⟩ := m.2` và `ext`, rồi `show 2 * (m.1 / 2) + 1 = m.1` và `omega`. Các giá trị là `(oddEquiv 4).1 = 9` và `oddEquiv.symm ⟨11, by decide⟩ = 5`.
:::

::: hint exr:card-algebraic-countable
1. Quy nạp theo $k$. Một đa thức bậc 1 có một nghiệm. Nếu $p$ bậc $k + 1$ có một nghiệm $r$, thì các nghiệm còn lại là nghiệm của $q$.
2. Với mỗi đa thức $p \neq 0$, tập các nghiệm thực của nó là hữu hạn. Các đa thức lập thành một tập đếm được, nên các số đại số là một hợp đếm được của các tập hữu hạn.
3. Mỗi $\lvert c_i \rvert \leq N$ và $k \leq N$, nên có nhiều nhất $N (2N + 1)^{N + 1}$ đa thức có độ cao $N$. Liệt kê các nghiệm của các đa thức độ cao 1, rồi độ cao 2, và cứ thế, bỏ qua các nghiệm lặp lại. Cách này không dùng tiên đề chọn.
4. Độ cao nhỏ nhất là 2, cho $x$ và $-x$. Độ cao 3 cho $\pm 2x$, $\pm x \pm 1$ và $\pm x^2$. Các nghiệm là $0$, $1$ và $-1$.
:::

::: hint exr:card-plane-line
1. $x \mapsto (x, \frac12)$.
2. Nếu $g(x, y) = g(x', y')$, hãy so sánh các chữ số ở các vị trí lẻ và ở các vị trí chẵn. Biểu diễn thập phân của $g(x, y)$ không kết thúc bằng toàn chữ số 9, nên nó là biểu diễn thập phân duy nhất như vậy của số đó.
3. Nếu $0.1919\dots = g(x, y)$, thì mọi chữ số của $y$ đều là 9.
4. Dùng @thm:schroeder-bernstein với các phần 1 và 2. Sau đó $\mathbb{R} \times \mathbb{R} \approx (0, 1) \times (0, 1)$, như trong phần 2 của @exr:card-equinumerous-power.
:::
