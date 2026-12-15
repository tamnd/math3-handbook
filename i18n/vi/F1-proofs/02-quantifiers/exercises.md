---
title: Bài tập
source: content/F1-proofs/02-quantifiers/exercises.md
source_hash: "745764d3"
translator: agent
reviewed_by: ""
---

::: exercise exr:quant-truth-values {level=1}
Hãy cho biết giá trị chân lý của mỗi mệnh đề. Với một mệnh đề đúng có $\exists$, hãy đưa ra một phần tử chứng. Với một mệnh đề sai có $\forall$, hãy đưa ra một phản ví dụ.

1. $\forall n \in \mathbb{N}, \; n^2 \ge 0$.
2. $\exists n \in \mathbb{N}, \; n + 5 = 2$.
3. $\exists x \in \mathbb{Z}, \; x + 5 = 2$.
4. $\forall x \in \mathbb{R}, \; x^2 + 1 > 0$.
5. $\forall n \in \mathbb{N}, \; n^2 + n$ là số chẵn.
6. $\exists x \in \mathbb{Q}, \; x^2 = \tfrac94$.
7. $\forall x \in \mathbb{R}, \; |x| = x$.
:::

::: exercise exr:quant-truth-sets {level=1}
Miền là các số tự nhiên từ 1 đến 12. Hãy cho biết tập chân lý của mỗi vị từ.

1. $x$ là ước của 12.
2. $x^2 > 50$.
3. $x$ là số chẵn và $x$ là ước của 12.
4. $x$ là số lẻ hoặc $x > 9$.
5. $x^2 - 7x + 12 = 0$.
6. Nếu $x$ là số chẵn thì $x > 6$.
:::

::: exercise exr:quant-symbols {level=1}
Hãy viết mỗi câu bằng ký hiệu. Hãy nói rõ miền của mỗi chữ.

1. Mọi số nguyên đều là số chẵn hoặc số lẻ.
2. Có một số thực bằng bình phương của chính nó.
3. Không có số tự nhiên nào là số âm.
4. Mỗi số thực dương đều có một căn bậc hai.
5. Có một số tự nhiên nhỏ nhất.
6. Không phải mọi số nguyên tố đều là số lẻ.
:::

::: exercise exr:quant-negate-words {level=1}
Hãy phủ định mỗi câu. Hãy viết phủ định bằng lời thường, với chữ “không” đẩy vào trong xa hết mức có thể.

1. Mọi học sinh trong phòng đều có điện thoại.
2. Có một chuyến tàu khởi hành trước 7 giờ.
3. Với mỗi số nguyên $n$, $n^2 \ge n$.
4. Có một số thực $x$ sao cho $x^2 = -1$.
5. Mọi số chẵn lớn hơn 2 đều là tổng của hai số nguyên tố.
6. Ngày nào cũng có mưa ở một nơi nào đó trong nước.
:::

::: exercise exr:quant-lean-read {level=1 lean=true}
Sau đây là bốn dòng Lean.

```lean
example : ∃ n : ℕ, n + n = 10 := ⟨5, rfl⟩
example : ∀ n : ℕ, 0 + n = n := fun n => Nat.zero_add n
example (h : ∀ x : ℤ, x * 0 = 0) : (7 : ℤ) * 0 = 0 := h 7
example : ∃ n : ℕ, n * n = 10 := ⟨3, rfl⟩
```

1. Hãy viết mệnh đề của mỗi dòng bằng các ký hiệu của sách này.
2. Trong mỗi dòng có $\exists$, hãy chỉ ra phần tử chứng. Trong dòng thứ ba, hãy cho biết chứng minh `h` được áp dụng cho đối tượng nào.
3. Lean bác bỏ một dòng. Đó là dòng nào, và vì sao không có phần tử chứng nào khác sửa được nó?
:::

::: exercise exr:quant-nested-truth {level=2}
Hãy cho biết giá trị chân lý của mỗi mệnh đề, kèm một lý do: một phần tử chứng, một quy tắc cho Người chứng minh, hoặc một nước đi thắng cho Người hoài nghi.

1. $\forall x \in \mathbb{N}, \; \exists y \in \mathbb{N}, \; y > x$.
2. $\exists x \in \mathbb{N}, \; \forall y \in \mathbb{N}, \; y \ge x$.
3. $\exists x \in \mathbb{Z}, \; \forall y \in \mathbb{Z}, \; y \ge x$.
4. $\forall x, y \in \mathbb{Q}, \; x < y \Rightarrow \exists z \in \mathbb{Q}, \; x < z < y$.
5. $\forall x \in \mathbb{Z}, \; \exists y \in \mathbb{Z}, \; x = 2y \vee x = 2y + 1$.
6. $\forall x \in \mathbb{Q}, \; x \ne 0 \Rightarrow \exists y \in \mathbb{Q}, \; xy = 1$.
7. $\forall x \in \mathbb{Z}, \; x \ne 0 \Rightarrow \exists y \in \mathbb{Z}, \; xy = 1$.
8. $\exists x \in \mathbb{R}, \; \forall y \in \mathbb{R}, \; xy = y$.
:::

::: exercise exr:quant-negate-nested {level=2}
Hãy phủ định mỗi mệnh đề bằng ký hiệu, với chữ “không” đẩy vào đến cuối. Sau đó hãy xác định mệnh đề nào đúng, mệnh đề đã cho hay phủ định của nó.

1. $\forall x \in \mathbb{R}, \; \exists y \in \mathbb{R}, \; x + y = 1$.
2. $\exists M \in \mathbb{R}, \; \forall n \in \mathbb{N}, \; n \le M$.
3. $\forall \varepsilon > 0, \; \exists \delta > 0, \; \delta < \varepsilon$, trên $\mathbb{R}$.
4. $\forall x \in \mathbb{Z}, \; x \text{ chẵn} \Rightarrow \exists y \in \mathbb{Z}, \; x = 4y$.
:::

::: exercise exr:quant-condition {level=2}
Miền là $\mathbb{Z}$.

1. Hãy viết $\forall x > 0, \; x^2 > x$ không dùng dạng viết tắt, và xác định xem nó có đúng không.
2. Hãy viết $\exists x < 0, \; x^2 = 4$ không dùng dạng viết tắt, và xác định xem nó có đúng không.
3. Hãy giải thích vì sao $\exists x, \; x > 100 \Rightarrow x^2 < 0$ đúng, mặc dù không có số nguyên $x > 100$ nào có $x^2 < 0$.
4. Hãy giải thích vì sao $\forall x, \; x > 0 \wedge x^2 > 0$ sai, mặc dù mỗi số nguyên $x > 0$ đều có $x^2 > 0$.
:::

::: exercise exr:quant-finite-domain {level=2}
Miền là các số 1, 2, 3, và $P(x, y)$ là “$x < y$”.

1. Hãy viết $\forall x \, \exists y \, P(x, y)$ bằng “và”, “hoặc” và chín mệnh đề $P(a, b)$, không dùng lượng từ. Mệnh đề đó có đúng không?
2. Hãy làm như vậy với $\exists y \, \forall x \, P(x, y)$.
3. Hãy trả lời lại các câu 1 và 2 với vị từ “$x \le y$”.
:::

::: exercise exr:quant-unique-proofs {level=2}
Hãy chứng minh hoặc bác bỏ mỗi mệnh đề. Với một chứng minh, hãy viết tách riêng sự tồn tại và tính duy nhất.

1. $\exists! \, x \in \mathbb{R}, \; 3x - 7 = 2$.
2. $\exists! \, x \in \mathbb{R}, \; x^2 - 2x + 1 = 0$.
3. $\exists! \, x \in \mathbb{Z}, \; x^2 = x$.
4. $\exists! \, n \in \mathbb{N}, \; n + n = n$.
:::

::: exercise exr:quant-limit-game {level=2}
Hãy chơi trò chơi giới hạn ở @sec:nested-quantifiers với vai Người chứng minh.

1. Với $a_n = \frac{1}{n + 1}$ và $\varepsilon = 0.01$, hãy tìm một chỉ số $N$ sao cho $|a_n| < \varepsilon$ với mỗi $n \ge N$.
2. Với $a_n = \frac{3}{n}$ và $\varepsilon = 0.01$, hãy tìm một $N$ như vậy.
3. Với $a_n = \frac3n$, hãy đưa ra một quy tắc tìm $N$ từ một $\varepsilon > 0$ tùy ý, và chứng minh rằng quy tắc đó thắng.
4. Bây giờ hãy chơi với vai Người hoài nghi. Hãy chỉ ra rằng $b_n = 1 + \frac1n$ không dần tới 0: hãy đưa ra một $\varepsilon > 0$ mà với nó mỗi chỉ số $N$ đều thua.
:::

::: exercise exr:quant-lean-push-neg {level=2 lean=true}
Hãy thay mỗi `sorry` bằng một chứng minh, và thử câu trả lời của bạn trong trình soạn thảo trên web. Sau `push Not`, hãy viết mục tiêu mới ra trước khi đi tiếp.

```lean
example : ¬ ∀ n : ℕ, n * n ≠ 16 := by
  push Not
  sorry

example : ¬ ∃ n : ℕ, n + 1 = 0 := by
  push Not
  sorry
```

Hãy dùng một cặp cho mục tiêu có `∃`, và các dòng `intro n` và `omega` cho mục tiêu có `∀`.
:::

::: exercise exr:quant-distribute {level=3}
Cho $P(x)$ và $Q(x)$ là các vị từ trên một miền $D$.

1. Hãy chứng minh rằng $\forall x \, (P(x) \wedge Q(x))$ và $\forall x \, P(x) \wedge \forall x \, Q(x)$ có cùng giá trị chân lý.
2. Hãy chứng minh rằng $\exists x \, (P(x) \vee Q(x))$ và $\exists x \, P(x) \vee \exists x \, Q(x)$ có cùng giá trị chân lý.
3. Hãy chỉ ra rằng $\forall x \, (P(x) \vee Q(x))$ và $\forall x \, P(x) \vee \forall x \, Q(x)$ có thể có giá trị chân lý khác nhau. Mệnh đề nào trong hai mệnh đề kéo theo mệnh đề kia?
4. Hãy làm như vậy với $\exists x \, (P(x) \wedge Q(x))$ và $\exists x \, P(x) \wedge \exists x \, Q(x)$.
:::

::: exercise exr:quant-unique-forms {level=3}
Cho $P(x)$ là một vị từ. Hãy chứng minh rằng mệnh đề ở @def:unique-existence,
$$ \exists x \, \bigl( P(x) \wedge \forall y \, (P(y) \Rightarrow y = x) \bigr) , $$
có cùng giá trị chân lý với dạng thứ hai ở @sec:unique-existence,
$$ \exists x \, P(x) \; \wedge \; \forall b \, \forall c \, \bigl( P(b) \wedge P(c) \Rightarrow b = c \bigr) . $$
:::

::: exercise exr:quant-bounded {level=3}
Một hàm $f$ từ $\mathbb{R}$ tới $\mathbb{R}$ là bị chặn khi $\exists M \in \mathbb{R}, \; \forall x \in \mathbb{R}, \; |f(x)| \le M$.

1. Hãy chỉ ra rằng $\forall x \in \mathbb{R}, \; \exists M \in \mathbb{R}, \; |f(x)| \le M$ đúng với mỗi hàm $f$. Vì sao điều này không làm cho mỗi hàm đều bị chặn?
2. Hãy viết phủ định của “$f$ bị chặn” bằng ký hiệu và bằng lời.
3. Hãy chứng minh rằng $f(x) = x^2$ không bị chặn.
4. Hãy chứng minh rằng $f(x) = \frac{1}{1 + x^2}$ bị chặn.
:::

::: exercise exr:quant-unique-numbers {level=3}
Hãy chứng minh mỗi mệnh đề tồn tại duy nhất sau đây về các số thực.

1. Có đúng một số thực $e$ sao cho $e \cdot x = x$ với mỗi số thực $x$.
2. Với mỗi số thực $a$, có đúng một số thực $b$ sao cho $a + b = 0$.
3. Với mỗi $a \ne 0$ và mọi $b$ và $c$, có đúng một số thực $x$ sao cho $ax + b = c$.
4. Hãy viết mệnh đề ở mục 2 bằng ký hiệu. Nó có còn đúng không khi $\forall a$ và $\exists! \, b$ đổi chỗ cho nhau?
:::

::: exercise exr:quant-prenex {level=4 source=enderton2001}
Một công thức ở dạng chuẩn tắc prenex khi mọi lượng từ của nó đều đứng ở đầu, như trong $\forall x \, \exists y \, (P(x) \Rightarrow Q(y))$. Cho $P(x)$ là một vị từ trên một miền $D$ có ít nhất một đối tượng, và cho $S$ là một mệnh đề trong đó chữ $x$ không xuất hiện.

1. Hãy chứng minh rằng $\forall x \, P(x) \wedge S$ và $\forall x \, (P(x) \wedge S)$ có cùng giá trị chân lý, và điều đó vẫn đúng với $\exists$ và với $\vee$.
2. Hãy chứng minh rằng $(\forall x \, P(x)) \Rightarrow S$ và $\exists x \, (P(x) \Rightarrow S)$ có cùng giá trị chân lý. Bạn cần $D$ không rỗng ở chỗ nào?
3. Hãy tìm một dạng chuẩn tắc prenex của $\forall x \, P(x) \Rightarrow \exists y \, Q(y)$.
4. Hãy giải thích vì sao mỗi công thức được dựng từ các vị từ bằng $\neg$, $\wedge$, $\vee$, $\Rightarrow$ và các lượng từ đều có một công thức tương đương ở dạng chuẩn tắc prenex.

Dạng chuẩn tắc prenex là một bước tiêu chuẩn trong logic toán [@enderton2001, Chapter 2].
:::

## Cùng thảo luận

- Hãy giải thích cho một người bạn sự khác nhau giữa người quản lý và người dọn phòng ở phần mở đầu. Hãy tìm một cặp câu thường ngày khác chỉ khác nhau ở thứ tự của “mỗi” và “có một”.
- Hãy tìm ba định nghĩa trong sách giáo khoa phổ thông của bạn, chẳng hạn “một số là số chẵn” hay “một tam giác là tam giác cân”. Chúng ẩn chứa những lượng từ nào?
- Hãy chơi trò chơi giới hạn với một bạn cùng học, cho $a_n = \frac1n$ và cho $b_n = (-1)^n$. Ai thắng mỗi trò chơi, và người thắng quyết định các nước đi như thế nào?
- “All that glitters is not gold” (“mọi thứ lấp lánh đều không phải là vàng”). Hãy thảo luận xem câu tục ngữ này muốn nói gì và các chữ của nó nói gì, rồi viết cả hai bằng ký hiệu.
- Hãy thảo luận với một bạn cùng học vì sao “với mọi $x$” trên miền rỗng là đúng. Điều này có khớp với việc một phép kéo theo có giả thiết sai thì đúng một cách hiển nhiên ở Chương 1 không?
