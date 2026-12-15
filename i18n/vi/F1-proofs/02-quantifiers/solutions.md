---
title: Lời giải
source: content/F1-proofs/02-quantifiers/solutions.md
source_hash: "d77828d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:quant-predicates
1. Trên $\mathbb{N}$: 0, 1, 2, 3. Trên $\mathbb{Z}$: $-3, -2, -1, 0, 1, 2, 3$.
2. $P(x) \wedge Q(x)$: 6, 8, 10. Phép kéo theo $P(x) \Rightarrow Q(x)$ chỉ sai khi $x$ chẵn và $x \le 4$, tức là với 2 và 4. Vậy tập chân lý của nó là 1, 3, 5, 6, 7, 8, 9, 10.
3. Có. Nó cho một mệnh đề với mỗi cặp số thực, và mỗi mệnh đề như vậy đều đúng. Vậy tập chân lý gồm mọi cặp.
:::

::: answer chk:quant-for-all-exists
1. (a) Đúng: $n + 1 > n$ với mỗi $n$. (b) Sai: $1^2 = 1$ và $2^2 = 4$, còn bình phương của các số nguyên khác bằng 0 hoặc ít nhất là 4. (c) Sai: với $x = \tfrac12$ ta có $x^3 = \tfrac18 < \tfrac12$. (d) Đúng, với phần tử chứng $x = \tfrac23$.
2. $P(1) \vee P(2) \vee P(3) \vee P(4)$, trong đó $P(x)$ là “$x^2 = x + 2$”. Các mệnh đề là $1 = 3$, $4 = 4$, $9 = 5$ và $16 = 6$. Mệnh đề thứ hai đúng, nên phép “hoặc” đúng, với phần tử chứng 2.
3. $\forall n \in \mathbb{Z}, \; n \text{ lẻ} \Rightarrow n^2 \text{ lẻ}$.
4. Chữ $y$ bị ràng buộc, còn $x$ thì không. Câu này nói $x + y > y$ với mỗi số thực $y$, tức là $x > 0$. Vậy câu này đúng với các số thực $x > 0$, và chỉ với các số đó.
:::

::: answer chk:quant-negation
1. (a) $\exists x \in \mathbb{R}, \; x^2 \le 0$. (b) $\forall n \in \mathbb{N}, \; n^2 \ne 2n$. (c) $\exists x > 0, \; \forall y > 0, \; y \ge x$.
2. (a) Phủ định đúng, với phần tử chứng $x = 0$. (b) Mệnh đề đã cho đúng, với phần tử chứng $n = 2$ (hoặc $n = 0$). (c) Mệnh đề đã cho đúng: với $x > 0$, Người chứng minh đáp lại bằng $y = \tfrac{x}{2}$.
3. “Có một học sinh trong lớp chưa đọc cuốn sách nào của Tolstoy.”
:::

::: answer chk:quant-nested
1. (a) Đúng, với phần tử chứng $x = 0$. (b) Sai: với $y = 0$ không có số tự nhiên $x < 0$ nào. (c) Đúng: Người chứng minh đáp lại bằng $y = x^2$. (d) Sai: một $y$ không thể vừa bằng $0^2$ vừa bằng $1^2$.
2. Ta cần $\tfrac1n < 0.003$, tức là $n > 333.3\ldots$ Vậy $N = 334$ thắng.
3. $\exists x \in \mathbb{R}, \; \forall y \in \mathbb{R}, \; y^2 \ne x$. Phủ định đúng: $x = -1$ là một phần tử chứng, vì không có bình phương nào của một số thực là số âm.
:::

::: answer chk:quant-unique
1. Sự tồn tại: $5 \cdot 3 - 2 = 13$. Tính duy nhất: nếu $5b - 2 = 13$ và $5c - 2 = 13$, thì $5b = 5c$, nên $b = c$.
2. Mệnh đề thứ nhất đúng: 0 là số nguyên duy nhất có $x^2 < 1$. Mệnh đề thứ hai sai: $-1$, 0 và 1 đều có $x^2 < 2$.
3. Hoặc không có số tự nhiên $n$ nào có $P(n)$, hoặc có hai số tự nhiên khác nhau cùng có tính chất $P$.
:::

::: answer chk:quant-lean
1. $\forall x \in \mathbb{Z}, \; \exists y \in \mathbb{Z}, \; y > x$. Nó đúng: Người chứng minh đáp lại bằng $y = x + 1$.
2. Phần tử chứng là 4.
3. `∀ n, ∃ m, n < m`.
:::

## Bài tập

::: solution exr:quant-truth-values
1. Đúng: một bình phương không bao giờ âm.
2. Sai: $n + 5 \ge 5 > 2$ với mỗi số tự nhiên $n$.
3. Đúng, với phần tử chứng $x = -3$.
4. Đúng: $x^2 \ge 0$, nên $x^2 + 1 \ge 1 > 0$.
5. Đúng: $n^2 + n = n(n + 1)$, và một trong hai số liên tiếp là số chẵn.
6. Đúng, với phần tử chứng $x = \tfrac32$.
7. Sai, với phản ví dụ $x = -1$: $|-1| = 1 \ne -1$.
:::

::: solution exr:quant-truth-sets
1. 1, 2, 3, 4, 6, 12.
2. 8, 9, 10, 11, 12, vì $7^2 = 49$ và $8^2 = 64$.
3. 2, 4, 6, 12.
4. 1, 3, 5, 7, 9, 10, 11, 12.
5. 3, 4, vì $x^2 - 7x + 12 = (x - 3)(x - 4)$.
6. Phép kéo theo chỉ sai với các số chẵn $x \le 6$, tức là 2, 4 và 6. Vậy tập chân lý là 1, 3, 5, 7, 8, 9, 10, 11, 12.
:::

::: solution exr:quant-symbols
1. $\forall n \in \mathbb{Z}, \; n \text{ chẵn} \vee n \text{ lẻ}$.
2. $\exists x \in \mathbb{R}, \; x^2 = x$.
3. $\neg \exists n \in \mathbb{N}, \; n < 0$, hoặc với cùng nghĩa đó $\forall n \in \mathbb{N}, \; n \ge 0$.
4. $\forall x \in \mathbb{R}, \; x > 0 \Rightarrow \exists y \in \mathbb{R}, \; y^2 = x$.
5. $\exists m \in \mathbb{N}, \; \forall n \in \mathbb{N}, \; m \le n$.
6. $\neg \forall p \in \mathbb{N}, \; p \text{ nguyên tố} \Rightarrow p \text{ lẻ}$.
:::

::: solution exr:quant-negate-words
1. Có một học sinh trong phòng không có điện thoại.
2. Mọi chuyến tàu đều khởi hành lúc 7 giờ hoặc muộn hơn.
3. Có một số nguyên $n$ sao cho $n^2 < n$. (Phủ định này sai: mệnh đề đã cho đúng.)
4. Với mỗi số thực $x$, $x^2 \ne -1$.
5. Có một số chẵn lớn hơn 2 không phải là tổng của hai số nguyên tố.
6. Có một ngày mà không nơi nào trong nước có mưa.
:::

::: solution exr:quant-lean-read
1. Bốn mệnh đề là $\exists n \in \mathbb{N}, \; n + n = 10$; $\forall n \in \mathbb{N}, \; 0 + n = n$; mệnh đề $7 \cdot 0 = 0$ trong $\mathbb{Z}$, với giả thiết $\forall x \in \mathbb{Z}, \; x \cdot 0 = 0$; và $\exists n \in \mathbb{N}, \; n \cdot n = 10$.
2. Phần tử chứng của dòng thứ nhất là 5. Trong dòng thứ ba, `h` được áp dụng cho số nguyên 7. Phần tử chứng của dòng cuối là 3.
3. Lean bác bỏ dòng cuối, vì $3 \cdot 3 = 9 \ne 10$. Không phần tử chứng nào khác thỏa mãn: $3^2 = 9 < 10 < 16 = 4^2$, nên không có số tự nhiên nào có bình phương bằng 10, và mệnh đề sai.
:::

::: solution exr:quant-nested-truth
1. Đúng. Người chứng minh đáp lại bằng $y = x + 1$.
2. Đúng, với phần tử chứng $x = 0$: mỗi số tự nhiên đều lớn hơn hoặc bằng 0.
3. Sai. Với mỗi $x$, Người hoài nghi đáp lại bằng $y = x - 1$, và $x - 1 \ge x$ sai.
4. Đúng. Với $x < y$, Người chứng minh đáp lại bằng $z = \frac{x + y}{2}$, một số hữu tỉ nằm giữa $x$ và $y$.
5. Đúng. Nếu $x$ chẵn, $x = 2y$ với một số nguyên $y$. Nếu $x$ lẻ, $x - 1$ chẵn, nên $x = 2y + 1$ với một số nguyên $y$.
6. Đúng. Với $x \ne 0$, Người chứng minh đáp lại bằng $y = \frac1x$, một số hữu tỉ.
7. Sai. Người hoài nghi chọn $x = 2$. Khi đó $xy = 2y$ là số chẵn với mỗi số nguyên $y$, nên $xy \ne 1$.
8. Đúng, với phần tử chứng $x = 1$: $1 \cdot y = y$ với mỗi $y$.
:::

::: solution exr:quant-negate-nested
1. $\exists x \in \mathbb{R}, \; \forall y \in \mathbb{R}, \; x + y \ne 1$. Mệnh đề đã cho đúng: Người chứng minh đáp lại bằng $y = 1 - x$.
2. $\forall M \in \mathbb{R}, \; \exists n \in \mathbb{N}, \; n > M$. Phủ định đúng: với mỗi $M$, có một số tự nhiên lớn hơn $M$. Vậy các số tự nhiên không có cận trên.
3. $\exists \varepsilon > 0, \; \forall \delta > 0, \; \delta \ge \varepsilon$. Mệnh đề đã cho đúng: Người chứng minh đáp lại bằng $\delta = \frac{\varepsilon}{2}$.
4. $\exists x \in \mathbb{Z}, \; x \text{ chẵn} \wedge \forall y \in \mathbb{Z}, \; x \ne 4y$. Phủ định đúng, với phần tử chứng $x = 2$: nó là số chẵn, và $4y = 2$ không có nghiệm nguyên.
:::

::: solution exr:quant-condition
1. $\forall x, \; x > 0 \Rightarrow x^2 > x$. Sai, với phản ví dụ $x = 1$: $1 > 0$, nhưng $1^2 = 1$ không lớn hơn 1.
2. $\exists x, \; x < 0 \wedge x^2 = 4$. Đúng, với phần tử chứng $x = -2$.
3. Lấy $x = 0$. Giả thiết $0 > 100$ sai, nên phép kéo theo đúng, và 0 là một phần tử chứng. Mệnh đề này dùng sai phép nối cho câu “có một $x > 100$ có $x^2 < 0$”, câu này là $\exists x, \; x > 100 \wedge x^2 < 0$ và nó sai.
4. Với $x = 0$, phần $x > 0$ sai, nên phép “và” sai, và 0 là một phản ví dụ. Mệnh đề này nói rằng mỗi số nguyên đều dương. Mệnh đề muốn nói là $\forall x, \; x > 0 \Rightarrow x^2 > 0$, và nó đúng.
:::

::: solution exr:quant-finite-domain
1. $\bigl(P(1,1) \vee P(1,2) \vee P(1,3)\bigr) \wedge \bigl(P(2,1) \vee P(2,2) \vee P(2,3)\bigr) \wedge \bigl(P(3,1) \vee P(3,2) \vee P(3,3)\bigr)$. Phần thứ ba sai, vì không có $y$ nào trong miền lớn hơn 3. Vậy mệnh đề sai.
2. $\bigl(P(1,1) \wedge P(2,1) \wedge P(3,1)\bigr) \vee \bigl(P(1,2) \wedge P(2,2) \wedge P(3,2)\bigr) \vee \bigl(P(1,3) \wedge P(2,3) \wedge P(3,3)\bigr)$. Mỗi phần có một mệnh đề sai, lần lượt là $P(1,1)$, $P(2,2)$ và $P(3,3)$, nên mệnh đề sai.
3. Với “$x \le y$”, cả hai mệnh đề đều đúng. Ở câu 2, phần cuối đúng, vì $1 \le 3$, $2 \le 3$ và $3 \le 3$. Theo @prop:exists-forall-implies-forall-exists, mệnh đề ở câu 1 khi đó cũng đúng, và ở đây $y = 3$ dùng được cho mỗi $x$.
:::

::: solution exr:quant-unique-proofs
1. Đúng. Sự tồn tại: $3 \cdot 3 - 7 = 2$. Tính duy nhất: nếu $3b - 7 = 2$ và $3c - 7 = 2$, thì $3b = 3c$, nên $b = c$.
2. Đúng. Sự tồn tại: $1 - 2 + 1 = 0$. Tính duy nhất: $x^2 - 2x + 1 = (x - 1)^2$, và một bình phương bằng 0 chỉ khi số đó bằng 0. Vậy mỗi nghiệm đều có $x - 1 = 0$, tức là $x = 1$.
3. Sai: 0 và 1 là hai nghiệm khác nhau.
4. Đúng. Sự tồn tại: $0 + 0 = 0$. Tính duy nhất: từ $n + n = n$, trừ $n$ ở cả hai vế, ta được $n = 0$. Vậy mỗi nghiệm đều bằng 0.
:::

::: solution exr:quant-limit-game
1. Ta cần $\frac{1}{n + 1} < 0.01$, tức là $n + 1 > 100$. Vậy $N = 100$ thắng.
2. Ta cần $\frac3n < 0.01$, tức là $n > 300$. Vậy $N = 301$ thắng.
3. Quy tắc: chọn một số tự nhiên $N > \frac{3}{\varepsilon}$. Khi đó với mỗi $n \ge N$, ta có $n > \frac3\varepsilon$, nên $\frac3n < \varepsilon$, và $|a_n - 0| < \varepsilon$.
4. Người hoài nghi chọn $\varepsilon = 1$. Với mỗi chỉ số $N$, Người hoài nghi đáp lại bằng $n = N$ (hoặc $n = 1$ khi $N = 0$). Khi đó $|b_n| = 1 + \frac1n > 1$, nên $|b_n| < 1$ không đúng. Vậy mệnh đề “$b_n$ dần tới 0” sai.
:::

::: solution exr:quant-lean-push-neg
Sau `push Not`, mục tiêu thứ nhất là `∃ n, n * n = 16`. Một chứng minh là cặp `⟨4, rfl⟩`. Mục tiêu thứ hai là `∀ n, n + 1 ≠ 0`, và các dòng `intro n` và `omega` chứng minh nó.

```lean
example : ¬ ∀ n : ℕ, n * n ≠ 16 := by
  push Not
  exact ⟨4, rfl⟩

example : ¬ ∃ n : ℕ, n + 1 = 0 := by
  push Not
  intro n
  omega
```
:::

::: hint exr:quant-distribute
Với các phần 1 và 2, hãy chỉ ra rằng mỗi vế sai khi và chỉ khi vế kia sai. Với phần 3, hãy lấy các số nguyên, $P(x)$ là “$x$ là số chẵn” và $Q(x)$ là “$x$ là số lẻ”. Với phần 4, hãy dùng cùng các vị từ đó. Trong mỗi cặp, mệnh đề dạng $\forall P \vee \forall Q$, hoặc dạng $\exists (P \wedge Q)$, kéo theo mệnh đề còn lại.
:::

::: hint exr:quant-unique-forms
Từ dạng thứ nhất sang dạng thứ hai: phần tử chứng $x$ cho sự tồn tại, và hai đối tượng $b$ và $c$ có tính chất đó đều bằng $x$. Từ dạng thứ hai sang dạng thứ nhất: lấy phần tử chứng $x$ của phần đầu, và áp dụng phần sau cho $b = y$ và $c = x$.
:::

::: hint exr:quant-bounded
1. Với mỗi $x$, Người chứng minh có thể chọn $M = |f(x)|$, một số phụ thuộc vào $x$. Trong “$f$ bị chặn”, một $M$ phải dùng được cho mọi $x$. Hãy so sánh người quản lý và người dọn phòng.
2. $\forall M, \; \exists x, \; |f(x)| > M$: không có số nào chặn được mọi giá trị.
3. Với một $M$ cho trước, hãy thử $x = |M| + 1$.
4. $1 + x^2 \ge 1$.
:::

::: hint exr:quant-unique-numbers
1. Sự tồn tại: $e = 1$. Tính duy nhất: nếu cả $e$ và $e'$ đều thỏa mãn, hãy đặt $x = 1$ vào tính chất của $e$, và so sánh $e \cdot 1$ với tính chất của $e'$. Hoặc đặt $x = e'$ vào tính chất này và $x = e$ vào tính chất kia.
2. Sự tồn tại: $b = -a$. Tính duy nhất: nếu $a + b = 0$ và $a + b' = 0$, hãy trừ hai đẳng thức.
3. Sự tồn tại: $x = \frac{c - b}{a}$. Tính duy nhất: như ở @ex:quant-unique-linear.
4. $\forall a \in \mathbb{R}, \; \exists! \, b \in \mathbb{R}, \; a + b = 0$. Khi đổi thứ tự, một $b$ sẽ phải dùng được cho mỗi $a$.
:::

::: hint exr:quant-prenex
1. Nếu $S$ đúng, cả hai vế đều nói $\forall x \, P(x)$. Nếu $S$ sai, vế trái sai. Vế phải cũng sai, vì $D$ có một đối tượng $a$, và $P(a) \wedge S$ sai. Việc miền không rỗng là quan trọng với $\forall$ đi cùng $\wedge$ và với $\exists$ đi cùng $\vee$.
2. Hãy dùng $A \Rightarrow S \equiv \neg A \vee S$ và quy tắc đổi lượng từ. Trên miền rỗng, vế trái là $S$ còn vế phải sai.
3. $\exists x \, \exists y \, (P(x) \Rightarrow Q(y))$, với một miền không rỗng.
4. Hãy dựng công thức từng bước một. Ở mỗi bước, hãy đổi tên các chữ bị ràng buộc để không có hai lượng từ nào dùng chung một chữ, và đưa các lượng từ ra ngoài bằng các quy tắc của các phần 1 và 2 và quy tắc đổi lượng từ.
:::
