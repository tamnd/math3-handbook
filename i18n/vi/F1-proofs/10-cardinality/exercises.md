---
title: Bài tập
source: content/F1-proofs/10-cardinality/exercises.md
source_hash: "c7599faf"
translator: agent
reviewed_by: ""
---

::: exercise exr:card-explicit-bijections {level=1}
Cho một song ánh giữa mỗi cặp tập sau, và cho hàm ngược của nó. Kiểm tra rằng hai hàm là ngược của nhau.

1. $\mathbb{N}$ và $\{5, 6, 7, \dots\}$.
2. $\mathbb{N}$ và tập $\{0, 3, 6, 9, \dots\}$ các bội của 3 trong $\mathbb{N}$.
3. $\mathbb{Z}$ và tập các số nguyên lẻ.
4. $[0, 1]$ và $[2, 5]$.
5. $\{1, 2, 3\} \times \{1, 2\}$ và $\{1, 2, 3, 4, 5, 6\}$.
:::

::: exercise exr:card-finite-or-not {level=1}
Xét xem mỗi tập sau là hữu hạn, vô hạn đếm được hay không đếm được. Nêu lý do ngắn gọn, dùng một kết quả của chương khi có thể.

1. $\{n \in \mathbb{N} \mid n^2 < 1000\}$.
2. Tập các số nguyên tố.
3. Tập các số hữu tỉ trong $[0, 1]$.
4. Tập các số vô tỉ trong $[0, 1]$.
5. $\mathcal{P}(\{1, 2, \dots, 10\})$.
6. Tập mọi từ có độ dài hữu hạn viết bằng các chữ cái từ a tới z.
7. $\mathcal{P}(\mathbb{N})$.
:::

::: exercise exr:card-pairing-compute {level=1 compute=true}
Cho $\pi(m, n) = T(m + n) + n$ là hàm ghép cặp Cantor của @prop:card-pairing, với $T(d) = d(d + 1)/2$.

1. Tính $\pi(5, 2)$ và $\pi(0, 10)$.
2. Tìm các cặp ở vị trí 50 và 1000.
3. Chứng minh rằng $T(d) \leq p$ khi và chỉ khi $2d + 1 \leq \sqrt{8p + 1}$. Suy ra đường chéo chứa vị trí $p$ là $d = \big\lfloor (\sqrt{8p + 1} - 1)/2 \big\rfloor$, trong đó $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$.
4. Viết một chương trình tính hàm ngược của $\pi$ bằng công thức này. Dùng một phép lấy căn bậc hai nguyên, như `math/big` trong Go hay `math.isqrt` trong Python, để không có sai số làm tròn. Đối chiếu nó với `Unpair` của @alg:pairing với $p = 0, 1, \dots, 10^5$.
:::

::: exercise exr:card-pigeonhole-apply {level=1}
Dùng nguyên lý chuồng bồ câu (@cor:card-pigeonhole). Trong mỗi phần, hãy chỉ rõ đâu là bồ câu và đâu là chuồng.

1. Trong mỗi nhóm 367 người, có hai người cùng ngày sinh.
2. Chọn sáu số khác nhau từ $\{1, 2, \dots, 10\}$. Chứng minh rằng có hai số trong đó có tổng bằng 11.
3. Trong năm số nguyên bất kỳ, có hai số có hiệu là một bội của 4.
4. Chọn 51 số khác nhau từ $\{1, 2, \dots, 100\}$. Chứng minh rằng có hai số trong đó là hai số liên tiếp.
:::

::: exercise exr:card-diagonal-list {level=1}
Một danh sách các dãy gồm các số 0 và 1 bắt đầu như sau. Chỉ năm số hạng đầu tiên của mỗi dãy được ghi ra.

| | | | | | |
| --- | --- | --- | --- | --- | --- |
| $f(0)$ | 0 | 0 | 0 | 0 | 0 |
| $f(1)$ | 1 | 1 | 1 | 1 | 1 |
| $f(2)$ | 0 | 1 | 0 | 1 | 0 |
| $f(3)$ | 1 | 0 | 1 | 0 | 1 |
| $f(4)$ | 1 | 1 | 0 | 0 | 1 |

1. Viết năm số hạng đầu tiên của dãy $d$ trong @thm:cantor-diagonal.
2. Với mỗi $k \leq 4$, tìm vị trí đầu tiên mà ở đó $d$ khác $f(k)$.
3. Một người bạn của bạn thêm $d$ vào danh sách thành một hàng mới ở đầu và dời các hàng khác xuống. Danh sách mới có chứa mọi dãy không? Giải thích.
:::

::: exercise exr:card-lean-pigeonhole {level=1 lean=true}
Hoàn thành chứng minh trong Lean với Mathlib:

```lean
example (f : Fin 10 → Fin 9) : ∃ x y, x ≠ y ∧ f x = f y := by
  sorry
```

Dùng bổ đề của @sec:cardinality-in-lean. Nói bằng lời phát biểu này có nghĩa gì với 10 con bồ câu và 9 chuồng.
:::

::: exercise exr:card-finite-subsets {level=2}
Cho $F$ là tập các tập con hữu hạn của $\mathbb{N}$.

1. Với một tập hữu hạn $S \subseteq \mathbb{N}$, đặt $b(S) = \sum_{n \in S} 2^n$, với $b(\varnothing) = 0$. Tính $b(\{0, 2, 3\})$, và tìm tập $S$ với $b(S) = 100$.
2. Chứng minh rằng $b \colon F \to \mathbb{N}$ là một song ánh. (Dùng cách viết một số trong hệ cơ số 2.)
3. Suy ra rằng tập các tập con vô hạn của $\mathbb{N}$ là không đếm được.
:::

::: exercise exr:card-interval-bijection {level=2}
1. Chứng minh rằng $x \mapsto \frac{x}{1 - x}$ là một song ánh từ $(0, 1)$ tới $(0, \infty)$, và tìm hàm ngược của nó.
2. Chứng minh rằng $x \mapsto \frac1x$ là một song ánh từ $(0, 1)$ tới $(1, \infty)$.
3. Cho một song ánh từ $\mathbb{R}$ tới $(0, \infty)$.
4. Dùng các phần 1 và 3 cùng @prop:card-equinumerous-equivalence để đưa ra một chứng minh thứ hai của $(0, 1) \approx \mathbb{R}$, khác với @ex:card-interval-line.
:::

::: exercise exr:card-union-finite {level=2}
1. Cho $A$ và $B$ là các tập hữu hạn rời nhau với $\lvert A \rvert = m$ và $\lvert B \rvert = n$. Dựng một song ánh từ $A \cup B$ tới $\{1, \dots, m + n\}$, và suy ra $\lvert A \cup B \rvert = m + n$.
2. Với các tập hữu hạn bất kỳ $A$ và $B$, chứng minh rằng $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$. (Viết $A \cup B$ thành hợp của hai tập rời nhau $A$ và $B \setminus A$.)
3. Chứng minh rằng $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$ bằng quy nạp theo $\lvert B \rvert$.
:::

::: exercise exr:card-equinumerous-power {level=2}
Cho $h \colon A \to B$ là một song ánh.

1. Chứng minh rằng $S \mapsto h(S)$ là một song ánh từ $\mathcal{P}(A)$ tới $\mathcal{P}(B)$. (Tìm hàm ngược của nó.)
2. Chứng minh rằng $(a, a') \mapsto (h(a), h(a'))$ là một song ánh từ $A \times A$ tới $B \times B$.
3. Suy ra $\mathcal{P}(\mathbb{Q}) \approx \mathcal{P}(\mathbb{N})$ và $\mathbb{Q} \times \mathbb{Q} \approx \mathbb{N}$.
:::

::: exercise exr:card-calkin-wilf-compute {level=2}
Dùng cây Calkin-Wilf của @fig:calkin-wilf-tree.

1. Viết 16 phân số của tầng thứ năm, từ trái sang phải.
2. Cha của $\frac ab$ là $\frac{a}{b - a}$ nếu $a < b$, và là $\frac{a - b}{b}$ nếu $a > b$. Giải thích vì sao, và lần theo các cha của $\frac37$ lên tới gốc.
3. Viết đường đi từ gốc xuống $\frac37$ thành một từ gồm các chữ L (con trái) và R (con phải). Đọc từ đó như một số trong hệ cơ số 2, với L là 0 và R là 1. So sánh số đó với vị trí của $\frac37$ trong tầng của nó, đếm từ 0 ở bên trái.
4. $\frac37$ xuất hiện ở vị trí nào trong danh sách tất cả các số hữu tỉ dương, đếm từ 1?
:::

::: exercise exr:card-irrationals-uncountable {level=2}
1. Chứng minh rằng tập $\mathbb{R} \setminus \mathbb{Q}$ các số vô tỉ là không đếm được. (Nếu nó đếm được, @prop:card-union-two sẽ nói gì về $\mathbb{R}$?)
2. Chứng minh rằng mỗi khoảng $(a, b)$ với $a < b$ chứa không đếm được số vô tỉ.
3. Một số thực là đại số nếu nó là nghiệm của một đa thức khác không với hệ số nguyên, và là siêu việt nếu ngược lại. Thừa nhận kết quả của @exr:card-algebraic-countable. Chứng minh rằng có các số siêu việt.
:::

::: exercise exr:card-no-universal-set {level=2}
Giả sử có một tập $V$ chứa mọi tập như một phần tử.

1. Chứng minh rằng $\mathcal{P}(V) \subseteq V$.
2. Dùng phép nhúng $\mathcal{P}(V) \to V$ để dựng một hàm toàn ánh từ $V$ tới $\mathcal{P}(V)$.
3. Kết luận bằng @thm:cantor-power-set rằng không có tập $V$ nào như vậy.
4. Viết tập $D$ trong chứng minh định lý Cantor cho toàn ánh của bạn ở phần 2, và so sánh nó với tập Russell của @thm:russell.
:::

::: exercise exr:card-lean-cantor {level=2 lean=true}
Chứng minh `diagonal` của @sec:cardinality-in-lean dùng được cho mọi kiểu thay cho `ℕ`. Hoàn thành chứng minh:

```lean
example {α : Type} (f : α → α → Bool) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨a, ha⟩ := hf (fun x => !f x x)
  sorry
```

Sau đó giải thích vì sao kết quả này, với $\alpha = \mathbb{N}$, chính là @thm:cantor-diagonal, và vì sao, với $\alpha$ bất kỳ, nó là một dạng của @thm:cantor-power-set.
:::

::: exercise exr:card-closed-open-interval {level=3}
1. Cho một song ánh từ $[0, 1]$ tới $(0, 1)$. (Dời các điểm $0, 1, \frac12, \frac13, \frac14, \dots$ như cách các vị khách của khách sạn Hilbert chuyển phòng, và giữ nguyên mọi điểm khác.)
2. Cho một song ánh từ $[0, 1)$ tới $(0, 1)$.
3. Cho $A$ là một tập vô hạn và $a \in A$. Giả sử $A$ có một tập con vô hạn đếm được. Chứng minh rằng $A \setminus \{a\} \approx A$.
:::

::: exercise exr:card-functions-uncountable {level=3}
Cho $\mathbb{N}^{\mathbb{N}}$ là tập mọi hàm từ $\mathbb{N}$ tới $\mathbb{N}$.

1. Chứng minh bằng một lập luận đường chéo rằng $\mathbb{N}^{\mathbb{N}}$ không đếm được. (Từ một danh sách $f_0, f_1, \dots$, dựng $g$ với $g(n) \neq f_n(n)$.)
2. Đưa ra một chứng minh thứ hai bằng một đơn ánh từ $\{0, 1\}^{\mathbb{N}}$.
3. Chứng minh rằng tập các hàm tăng ngặt $\mathbb{N} \to \mathbb{N}$ là không đếm được. (Liên hệ một hàm như vậy với tập giá trị của nó, và dùng @exr:card-finite-subsets.)
4. Chứng minh rằng tập các hàm $\mathbb{N} \to \mathbb{N}$ bằng 0 kể từ một vị trí nào đó là đếm được.
:::

::: exercise exr:card-infinite-countable-subset {level=3}
Cho $A$ là một tập vô hạn.

1. Dựng một dãy đơn ánh $a_0, a_1, a_2, \dots$ gồm các phần tử của $A$: chọn $a_0 \in A$, và chọn $a_{n+1}$ trong $A \setminus \{a_0, \dots, a_n\}$. Giải thích vì sao tập này không bao giờ rỗng.
2. Suy ra $A$ có một tập con vô hạn đếm được. Phần 1 dùng tiên đề nào?
3. Chứng minh rằng $A$ cùng lực lượng với một tập con thực sự của chính nó. (Dời mỗi $a_n$ tới $a_{n+1}$, như trong khách sạn Hilbert.) Đây là chiều đảo của @prop:card-finite-proper-subset.
:::

::: exercise exr:card-divisor-pigeonhole {level=3}
Cho $n \geq 1$, và chọn $n + 1$ số khác nhau từ $\{1, 2, \dots, 2n\}$.

1. Viết mỗi số được chọn dưới dạng $2^k m$ với $k \in \mathbb{N}$ và $m$ lẻ. $m$ có thể nhận bao nhiêu giá trị?
2. Chứng minh rằng có một số được chọn chia hết một số được chọn khác.
3. Chỉ ra rằng $n$ số là không đủ: tìm $n$ số trong $\{1, \dots, 2n\}$ mà không số nào chia hết một số khác.
4. Chứng minh rằng có hai số được chọn không có ước chung nào lớn hơn 1.
:::

::: exercise exr:card-lean-odd {level=3 lean=true}
Làm theo `evenEquiv` của @sec:cardinality-in-lean và hoàn thành song ánh giữa $\mathbb{N}$ và các số tự nhiên lẻ:

```lean
def oddEquiv : ℕ ≃ {n : ℕ // Odd n} where
  toFun n := ⟨2 * n + 1, odd_two_mul_add_one n⟩
  invFun m := m.1 / 2
  left_inv n := by
    sorry
  right_inv m := by
    sorry
```

Trong Mathlib, `Odd n` nghĩa là `∃ k, n = 2 * k + 1`. Tính `(oddEquiv 4).1` và `oddEquiv.symm ⟨11, by decide⟩` bằng tay, rồi kiểm tra chúng bằng `#eval`.
:::

::: exercise exr:card-algebraic-countable {level=4 source=cantor1874}
Một số thực là đại số nếu nó là nghiệm của một đa thức khác không với hệ số nguyên. Năm 1874, Cantor chứng minh rằng các số đại số lập thành một tập đếm được, và nhờ vậy tìm ra một chứng minh mới cho sự tồn tại của các số siêu việt [@cantor1874].

1. Chứng minh rằng một đa thức bậc $k \geq 1$ có nhiều nhất $k$ nghiệm thực. (Dùng định lý về nhân tử: nếu $p(r) = 0$, thì $p(x) = (x - r) q(x)$ với một đa thức $q$ bậc $k - 1$.)
2. Dùng @ex:card-polynomials và @prop:card-countable-union để chứng minh rằng tập các số đại số là đếm được.
3. Cantor không dùng một danh sách các đa thức. Ông gán cho mỗi đa thức $c_0 + c_1 x + \dots + c_k x^k$ với $c_k \neq 0$ độ cao $N = k + \lvert c_0 \rvert + \lvert c_1 \rvert + \dots + \lvert c_k \rvert$. Chứng minh rằng với mỗi $N$ chỉ có hữu hạn đa thức có độ cao $N$, và đưa ra một chứng minh thứ hai cho phần 2 nhờ sự kiện này.
4. Liệt kê các đa thức có độ cao không quá 3, và các số đại số mà chúng cho.
:::

::: exercise exr:card-plane-line {level=4 source=cantor1878}
Năm 1877, Cantor phát hiện ra rằng một hình vuông không có nhiều điểm hơn một cạnh của nó, và viết cho Dedekind: “Tôi thấy điều đó, nhưng tôi không tin”. Ông công bố chứng minh năm 1878 [@cantor1878]. Đặt $Q = (0, 1) \times (0, 1)$.

1. Cho một đơn ánh từ $(0, 1)$ tới $Q$.
2. Viết mỗi $x \in (0, 1)$ dưới dạng số thập phân $0.x_1 x_2 x_3 \dots$ không kết thúc bằng toàn chữ số 9. Đặt $g(x, y) = 0.x_1 y_1 x_2 y_2 x_3 y_3 \dots$, trong đó các chữ số của $x$ và $y$ xen kẽ nhau. Chứng minh rằng $g$ là một đơn ánh từ $Q$ tới $(0, 1)$.
3. Chứng minh rằng $g$ không là toàn ánh. (Xét số $0.191919\dots$.)
4. Suy ra $Q \approx (0, 1)$, và từ đó $\mathbb{R} \times \mathbb{R} \approx \mathbb{R}$.
:::

## Cùng trao đổi

- Khách sạn Hilbert đã kín phòng, nhưng vẫn nhận thêm được một khách mới. Hãy giải thích cho một người bạn tính chất nào của các tập hữu hạn không còn đúng ở đây, và tìm chỗ trong @sec:finite-sets mà ở đó các tập hữu hạn hành xử khác đi.
- Năm 1638, Galileo nhận thấy các số chính phương có thể ghép cặp với mọi số tự nhiên, và ông kết luận rằng “ít hơn”, “bằng” và “nhiều hơn” không áp dụng được cho các tập vô hạn. Cantor giữ lại các từ đó và cho chúng một nghĩa mới. Hãy thảo luận với một người bạn xem ai đúng, và một định nghĩa tốt của “cùng cỡ” cần làm được những gì.
- Hầu hết các số thực không có một mô tả hữu hạn nào (@sec:diagonal-argument). Những số như vậy có tồn tại theo cùng nghĩa với $\sqrt 2$ hay $\pi$ không? Hãy trao đổi xem “tồn tại” có nghĩa là gì trong một chứng minh.
- Giả thuyết continuum không chứng minh được cũng không bác bỏ được từ các tiên đề thông thường. Nó đúng hay sai, hay câu hỏi này rỗng nghĩa? Hãy gom các lý lẽ cho mỗi quan điểm.
