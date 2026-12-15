---
title: Bài tập
source: content/F1-proofs/03-proofs/exercises.md
source_hash: "2d5b7f1f"
translator: agent
reviewed_by: ""
---

::: exercise exr:pf-parity-facts {level=1}
Cho $m$ và $n$ là các số nguyên. Hãy chứng minh mỗi mệnh đề sau từ @def:even và @def:odd.

1. Nếu $m$ chẵn thì $mn$ chẵn.
2. Nếu $m$ chẵn và $n$ lẻ thì $m + n$ lẻ.
3. Nếu $n$ lẻ thì $n + 1$ chẵn.
4. Nếu $m$ và $n$ lẻ thì $m - n$ chẵn.
5. Nếu $n$ chẵn thì $-n$ chẵn.
:::

::: exercise exr:pf-odd-square {level=1}
Hãy chứng minh trực tiếp, không dùng @prop:pf-odd-product, rằng bình phương của một số nguyên lẻ là số lẻ. Sau đó chứng minh rằng $n^2 + 3n$ là số chẵn với mỗi số nguyên lẻ $n$.
:::

::: exercise exr:sum-of-two-evens {level=1 lean=true}
Hãy chỉ ra rằng tổng của hai số nguyên chẵn là số chẵn. Trước hết hãy viết chứng minh trên giấy. Sau đó hoàn thành chứng minh Lean dưới đây. Hãy dùng đoạn mã thứ nhất của @sec:proofs-in-lean làm mẫu.

```lean
example : ∀ m n : ℤ, Even m → Even n → Even (m + n) := by
  intro m n hm hn
  sorry
```

Nhắc lại rằng Mathlib viết `Even m` là “có một `r` sao cho `m = r + r`”.
:::

::: exercise exr:pf-write-contrapositive {level=1}
Hãy viết mệnh đề phản đảo của mỗi mệnh đề sau. Sau đó cho biết dạng nào trong hai dạng dễ chứng minh hơn, và chứng minh nó.

1. Nếu $n^2$ lẻ thì $n$ lẻ.
2. Nếu $3n + 1$ chẵn thì $n$ lẻ.
3. Cho $x$ là một số thực. Nếu $x^2 + x < 0$ thì $x < 0$.
:::

::: exercise exr:pf-find-counterexamples {level=1}
Hãy đưa ra một phản ví dụ cho mỗi mệnh đề sau.

1. Với mỗi số tự nhiên $n$, số $2^n + 1$ là số nguyên tố.
2. Với mọi số nguyên $a$ và $b$, nếu $a$ là ước của $b^2$ thì $a$ là ước của $b$.
3. Với mỗi số thực $x > 0$, $\frac1x \le x$.
4. Mỗi số chẵn lớn hơn 2 là tổng của hai số nguyên tố khác nhau.
:::

::: exercise exr:pf-lean-change-line {level=1 lean=true}
Sau đây là đoạn mã thứ nhất của @sec:proofs-in-lean.

```lean
example : ∀ m n : ℤ, Odd m → Odd n → Even (m + n) := by
  intro m n hm hn
  rcases hm with ⟨k, hk⟩
  rcases hn with ⟨l, hl⟩
  exact ⟨k + l + 1, by omega⟩
```

Hãy thay đổi phát biểu và một dòng khác để chứng minh chỉ ra rằng:

1. hiệu $m - n$ của hai số nguyên lẻ là số chẵn;
2. số $m + n + 4$ là số chẵn khi $m$ và $n$ lẻ.
:::

::: exercise exr:pf-sqrt-three {level=2}
Hãy chứng minh rằng không có số hữu tỉ $x$ nào sao cho $x^2 = 3$. Trước hết hãy chứng minh rằng nếu $n^2$ là một bội của 3 thì $n$ là một bội của 3. Hãy dùng mệnh đề phản đảo và các trường hợp $n = 3k + 1$ và $n = 3k + 2$.
:::

::: exercise exr:pf-sqrt-six {level=2}
Hãy chứng minh rằng không có số hữu tỉ $x$ nào sao cho $x^2 = 6$.
:::

::: exercise exr:pf-two-and-three {level=2}
Hãy chứng minh rằng không có các số nguyên dương $a$ và $b$ nào sao cho $2^a = 3^b$.
:::

::: exercise exr:pf-squares-mod-three {level=2}
Hãy chứng minh rằng bình phương của mỗi số nguyên có dạng $3j$ hoặc $3j + 1$ với một số nguyên $j$. Từ đó suy ra rằng không có số nguyên nào có dạng $3j + 2$ là số chính phương.
:::

::: exercise exr:pf-fourth-powers {level=2}
Hãy chứng minh rằng lũy thừa bậc bốn $n^4$ của một số nguyên $n$ tận cùng bằng chữ số 0, 1, 5 hoặc 6. Hãy dùng một chứng minh vét cạn, như ở @ex:pf-last-digit.
:::

::: exercise exr:pf-find-the-error {level=2}
Mỗi “chứng minh” sau có một lỗi. Hãy tìm lỗi đó, và cho biết khẳng định có đúng không.

1. Khẳng định: tích của hai số nguyên lẻ là một số chính phương. Chứng minh: cho $m = 2k + 1$ và $n = 2k + 1$. Khi đó $mn = (2k + 1)^2$, là một số chính phương.
2. Khẳng định: nếu $n^2$ là một bội của 4 thì $n$ là một bội của 4. Chứng minh: nếu $n = 4k$ thì $n^2 = 16k^2 = 4(4k^2)$.
3. Khẳng định: với mỗi số nguyên $n$, $n^2 \ge n$. Chứng minh: với $n = 0, 1, 2, 3$ ta được $0 \ge 0$, $1 \ge 1$, $4 \ge 2$ và $9 \ge 3$.
:::

::: exercise exr:pf-lean-parity {level=2 lean=true}
Hãy hoàn thành mỗi chứng minh Lean sau. Hãy dùng `rcases` để tách một giả thiết ra, `exact` với một nhân chứng, và `omega` hoặc `ring` cho đẳng thức.

```lean
example (n : ℤ) (h : Odd n) : Odd (n + 2) := by
  sorry

example (n : ℤ) (h : Even n) : Even (n * n) := by
  sorry

example (n : ℤ) : Odd (2 * n + 7) := by
  sorry
```
:::

::: exercise exr:pf-sqrt2-plus-sqrt3 {level=3}
Hãy chứng minh rằng $\sqrt2 + \sqrt3$ là số vô tỉ. Bạn có thể dùng @thm:no-rational-square-two và @exr:pf-sqrt-six.
:::

::: exercise exr:pf-four-consecutive {level=3}
Hãy chứng minh rằng tích của bốn số nguyên liên tiếp cộng thêm một là một số chính phương: $n(n + 1)(n + 2)(n + 3) + 1$ là một số chính phương với mỗi số nguyên $n$. Trước hết hãy tìm số chính phương đó với $n = 1, 2, 3$.
:::

::: exercise exr:pf-sum-of-two-squares {level=3}
Hãy chứng minh rằng không có số nguyên nào có dạng $4j + 3$ là tổng của hai bình phương của các số nguyên.
:::

::: exercise exr:pf-primes-six {level=3}
Hãy chứng minh rằng mỗi số nguyên tố lớn hơn 3 có dạng $6k + 1$ hoặc $6k + 5$ với một số nguyên $k$. Mệnh đề đảo có đúng không?
:::

::: exercise exr:pf-irrational-power {level=4 source=jarden1953}
Hãy chứng minh rằng có các số vô tỉ $a$ và $b$ sao cho $a^b$ là số hữu tỉ. Hãy xét số $\sqrt2^{\sqrt2}$. Nó là số hữu tỉ hoặc là số vô tỉ. Trong mỗi trường hợp, hãy tìm $a$ và $b$.

Sau đó hãy giải thích vì sao chứng minh không cho bạn biết trường hợp nào trong hai trường hợp đó xảy ra. Một chứng minh loại này chỉ ra rằng một đối tượng tồn tại mà không đưa ra đối tượng đó.
:::

## Cùng thảo luận

- Hãy giải thích cho một người bạn vì sao một triệu lần kiểm tra không chứng minh được rằng tổng của hai số lẻ là số chẵn, còn các chấm ở phần mở đầu thì chứng minh được.
- Hãy tìm một mệnh đề trong một cuốn sách giáo khoa phổ thông mà bạn có thể chứng minh cả trực tiếp lẫn bằng phản đảo. Bạn thích chứng minh nào hơn, và vì sao?
- Một số nhà toán học chỉ chấp nhận một chứng minh sự tồn tại khi nó đưa ra được đối tượng. Hãy thảo luận về @exr:pf-irrational-power từ góc nhìn này.
- Một chứng minh vét cạn bằng máy tính có thể có hàng triệu trường hợp. Bạn có tin một chứng minh như vậy không? Bạn muốn kiểm tra những gì?
- Hãy thảo luận với một người bạn: một mệnh đề chưa có chứng minh nào được biết và một mệnh đề sai khác nhau ở chỗ nào?
