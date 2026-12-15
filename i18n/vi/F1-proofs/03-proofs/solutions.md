---
title: Lời giải
source: content/F1-proofs/03-proofs/solutions.md
source_hash: "e1745b4e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pf-what
1. Không dòng nào gọi tên giả thiết đó, nhưng dòng nào cũng dùng nó: mỗi luật mà ta viện dẫn đúng với mọi số thực, nên nó đúng với $a$ và $b$. Với các số nguyên, cùng chứng minh đó vẫn dùng được, vì các luật đó cũng đúng với các số nguyên.
2. Không. Nó kiểm tra ba cặp, còn mệnh đề nói về vô số cặp. Các lần kiểm tra cho một phỏng đoán, không cho một chứng minh.
3. Giả thiết là “tam giác có một góc vuông”. Kết luận là “hai góc còn lại của nó có tổng bằng $90°$”.
:::

::: answer chk:pf-direct
1. $-11 = 2 \cdot (-6) + 1$, nên nhân chứng là $k = -6$. $100 = 2 \cdot 50$, nên nhân chứng là $k = 50$.
2. Cho $m = 2k$ và $n = 2l + 1$ với các số nguyên $k$ và $l$. Khi đó $m + n = 2(k + l) + 1$, và $k + l$ là một số nguyên, nên $m + n$ là số lẻ.
3. Bước cuối cùng: nhân chứng $k + l + 1$ phải là một số nguyên, vì @def:even đòi hỏi một số nguyên $k$. Với một nhân chứng không phải là số nguyên, bước này không chứng minh được gì, như ví dụ không hợp lệ với $\frac12$ cho thấy.
:::

::: answer chk:pf-contrapositive
1. Mệnh đề phản đảo là “nếu $n$ chẵn thì $n^2$ chẵn”. Chứng minh: nếu $n = 2k$ thì $n^2 = 2(2k^2)$.
2. Mệnh đề phản đảo là “nếu $m$ chẵn hoặc $n$ chẵn thì $mn$ chẵn”. Chứng minh chia trường hợp: nếu $m = 2k$ thì $mn = 2(kn)$; nếu $n = 2l$ thì $mn = 2(ml)$.
3. Mệnh đề thứ hai là mệnh đề đảo của mệnh đề thứ nhất, không phải mệnh đề phản đảo của nó, nên chứng minh của mệnh đề thứ nhất không chứng minh được nó. Mệnh đề thứ hai đúng, nhưng nó cần chứng minh riêng: nếu $n + 1 = 2k + 1$ thì $n = 2k$.
:::

::: answer chk:pf-contradiction
1. Giả sử $r$ là số hữu tỉ dương nhỏ nhất. Khi đó $\frac{r}{2}$ là số hữu tỉ dương, và $\frac{r}{2} < r$. Điều này mâu thuẫn với cách chọn $r$.
2. Ở bước cuối cùng: “$p$ và $q$ đều chẵn” là một mâu thuẫn chỉ vì ta đã chọn $p$ và $q$ không cùng chẵn.
3. Từ $p^2 = 4q^2$ ta được $p$ chẵn, $p = 2k$, và khi đó $4k^2 = 4q^2$, nên $q^2 = k^2$. Điều này không chỉ ra rằng $q$ chẵn, nên không có mâu thuẫn. Thật vậy, $\sqrt4 = 2 = \frac21$ là số hữu tỉ.
:::

::: answer chk:pf-cases
1. Nếu $n = 2k$ thì $n^2 + n + 1 = 2(2k^2 + k) + 1$. Nếu $n = 2k + 1$ thì $n^2 + n + 1 = 4k^2 + 6k + 3 = 2(2k^2 + 3k + 1) + 1$. Trong cả hai trường hợp, số đó là số lẻ.
2. Hai trường hợp. Nếu $x \ge 0$ thì $|x| = x \ge x$. Nếu $x < 0$ thì $|x| = -x > 0 > x$. Mỗi số thực thuộc một trong hai trường hợp đó.
3. Không. $4444447 = 4 \cdot 1111111 + 3$ có dạng $4j + 3$, và nó tận cùng bằng chữ số 7. Mỗi sự kiện trong hai sự kiện đó đều cho thấy nó không phải là số chính phương.
:::

::: answer chk:pf-counterexamples
1. $a = 1$ và $b = -1$: khi đó $a^2 = b^2 = 1$, nhưng $a \ne b$.
2. Không: 4 không phải là số nguyên tố, nên nó không thỏa giả thiết. Số 2 là một phản ví dụ: nó là số nguyên tố và là số chẵn.
3. Có. Đó là một mệnh đề có “tồn tại”, nên một nhân chứng là đủ để chứng minh nó: $n = 40$ cho $1681 = 41 \cdot 41$.
:::

::: answer chk:pf-lean
1. Ngữ cảnh là `m n k l : ℤ`, `hk : m = 2 * k + 1` và `hl : n = 2 * l + 1`. Mục tiêu là `⊢ Even (m + n)`.
2. Dòng cuối trở thành `exact ⟨k - l, by omega⟩`, vì $m - n = 2k - 2l = (k - l) + (k - l)$.
3. Định lý `Odd.mul` có hai giả thiết, mỗi giả thiết cho một thừa số của tích. Với `n * n`, cả hai giả thiết đều là `Odd n`.
:::

## Bài tập

::: solution exr:pf-parity-facts
1. Cho $m = 2k$. Khi đó $mn = 2(kn)$, và $kn$ là một số nguyên.
2. Cho $m = 2k$ và $n = 2l + 1$. Khi đó $m + n = 2(k + l) + 1$.
3. Cho $n = 2k + 1$. Khi đó $n + 1 = 2(k + 1)$.
4. Cho $m = 2k + 1$ và $n = 2l + 1$. Khi đó $m - n = 2(k - l)$.
5. Cho $n = 2k$. Khi đó $-n = 2(-k)$.
:::

::: solution exr:pf-odd-square
Cho $n = 2k + 1$. Khi đó $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, là số lẻ.

Với phần thứ hai, $n^2 + 3n = n(n + 3)$. Với $n = 2k + 1$ ta được $n + 3 = 2(k + 2)$, nên $n(n + 3) = 2(2k + 1)(k + 2)$ là số chẵn.
:::

::: solution exr:sum-of-two-evens
Trên giấy: cho $m = 2a$ và $n = 2b$ với các số nguyên $a$ và $b$. Khi đó $m + n = 2(a + b)$ là số chẵn. Trong Lean:

```lean
example : ∀ m n : ℤ, Even m → Even n → Even (m + n) := by
  intro m n hm hn
  rcases hm with ⟨r, hr⟩
  rcases hn with ⟨s, hs⟩
  exact ⟨r + s, by omega⟩
```

Ở đây `hr : m = r + r` và `hs : n = s + s`, và `omega` chứng minh $m + n = (r + s) + (r + s)$.
:::

::: solution exr:pf-write-contrapositive
1. Mệnh đề phản đảo: nếu $n$ chẵn thì $n^2$ chẵn. Dạng này dễ hơn. Chứng minh: nếu $n = 2k$ thì $n^2 = 2(2k^2)$.
2. Mệnh đề phản đảo: nếu $n$ chẵn thì $3n + 1$ lẻ. Dạng này dễ hơn. Chứng minh: nếu $n = 2k$ thì $3n + 1 = 2(3k) + 1$.
3. Mệnh đề phản đảo: nếu $x \ge 0$ thì $x^2 + x \ge 0$. Dạng này dễ hơn. Chứng minh: $x^2 \ge 0$ và $x \ge 0$, nên tổng ít nhất bằng 0.
:::

::: solution exr:pf-find-counterexamples
1. $n = 3$: $2^3 + 1 = 9 = 3 \cdot 3$. (Các giá trị với $n = 0, 1, 2$ là 2, 3 và 5, đều là số nguyên tố.)
2. $a = 4$ và $b = 2$: 4 là ước của $b^2 = 4$, nhưng 4 không phải là ước của 2.
3. $x = \frac12$: khi đó $\frac1x = 2 > \frac12$.
4. $4$: chỉ có hai cách viết 4 thành tổng của hai số nguyên dương là $1 + 3$ và $2 + 2$. Số 1 không phải là số nguyên tố, còn $2 + 2$ dùng một số nguyên tố hai lần.
:::

::: solution exr:pf-lean-change-line
1. Đổi phát biểu thành `Even (m - n)` và dòng cuối thành `exact ⟨k - l, by omega⟩`.
2. Đổi phát biểu thành `Even (m + n + 4)` và dòng cuối thành `exact ⟨k + l + 3, by omega⟩`, vì $m + n + 4 = 2k + 2l + 6 = 2(k + l + 3)$.
:::

::: solution exr:pf-sqrt-three
Trước hết là bổ đề, chứng minh bằng phản đảo: nếu $n$ không phải là bội của 3 thì $n^2$ không phải là bội của 3. Phép chia có dư cho $n = 3k + 1$ hoặc $n = 3k + 2$. Trong trường hợp thứ nhất, $n^2 = 3(3k^2 + 2k) + 1$. Trong trường hợp thứ hai, $n^2 = 9k^2 + 12k + 4 = 3(3k^2 + 4k + 1) + 1$. Một số $3i + 1$ không phải là một bội $3j$ của 3: nếu không thì $3(j - i) = 1$ và $j - i = \frac13$.

Bây giờ giả sử $x = \frac{p}{q}$ và $x^2 = 3$. Giản ước các thừa số 3, để $p$ và $q$ không cùng là bội của 3. Khi đó $p^2 = 3q^2$, nên 3 là ước của $p^2$, và theo bổ đề, $p = 3k$. Khi đó $9k^2 = 3q^2$, nên $q^2 = 3k^2$, và theo bổ đề, 3 là ước của $q$. Cả hai số đều là bội của 3, và đó là một mâu thuẫn.
:::

::: solution exr:pf-sqrt-six
Giả sử $x = \frac{p}{q}$ với $p$ và $q$ không cùng chẵn, và $x^2 = 6$. Khi đó $p^2 = 6q^2 = 2(3q^2)$ là số chẵn, nên $p$ chẵn theo @prop:square-even-iff. Viết $p = 2k$. Khi đó $4k^2 = 6q^2$, nên $2k^2 = 3q^2$. Vậy $3q^2$ là số chẵn. Nếu $q$ lẻ thì $q^2$ lẻ và $3q^2$ lẻ, theo @prop:pf-odd-product. Vậy $q$ chẵn. Cả $p$ và $q$ đều chẵn, một mâu thuẫn.
:::

::: solution exr:pf-two-and-three
Cho $a$ và $b$ là các số nguyên dương. Khi đó $2^a = 2 \cdot 2^{a-1}$ là số chẵn. Số $3^b$ là tích của $b$ thừa số 3, và mỗi thừa số là số lẻ. Theo @prop:pf-odd-product, dùng lặp lại nhiều lần, $3^b$ là số lẻ. Theo @prop:even-or-odd, không số nguyên nào vừa chẵn vừa lẻ, nên $2^a \ne 3^b$.

Điều kiện “dương” là cần thiết: với $a = b = 0$, cả hai vế đều bằng 1.
:::

::: solution exr:pf-squares-mod-three
Ba trường hợp, theo phép chia có dư cho 3. Nếu $n = 3k$ thì $n^2 = 3(3k^2)$. Nếu $n = 3k + 1$ thì $n^2 = 3(3k^2 + 2k) + 1$. Nếu $n = 3k + 2$ thì $n^2 = 3(3k^2 + 4k + 1) + 1$.

Bây giờ giả sử $3j + 2 = n^2$. Khi đó $3j + 2 = 3i$ hoặc $3j + 2 = 3i + 1$ với một số nguyên $i$. Vậy $3(i - j) = 2$ hoặc $3(i - j) = 1$. Cả hai đều không thể xảy ra, vì khi đó $i - j$ sẽ bằng $\frac23$ hoặc $\frac13$.
:::

::: solution exr:pf-fourth-powers
Như ở @ex:pf-last-digit, chữ số tận cùng của $m^2$ chỉ phụ thuộc vào chữ số tận cùng của $m$. Theo ví dụ đó, chữ số tận cùng của $n^2$ là 0, 1, 4, 5, 6 hoặc 9. Mà $n^4 = (n^2)^2$, nên chữ số tận cùng của nó là chữ số tận cùng của $0^2$, $1^2$, $4^2$, $5^2$, $6^2$ hoặc $9^2$. Các số này là 0, 1, 16, 25, 36 và 81, với các chữ số tận cùng 0, 1, 6, 5, 6 và 1. Vậy $n^4$ tận cùng bằng 0, 1, 5 hoặc 6.
:::

::: solution exr:pf-find-the-error
1. Chứng minh dùng một chữ $k$ cho cả hai số, nên nó chỉ xét trường hợp $m = n$ (@pit:pf-same-letter). Khẳng định sai: $3 \cdot 5 = 15$ không phải là số chính phương.
2. Chứng minh này chứng minh mệnh đề đảo, “nếu $n$ là một bội của 4 thì $n^2$ là một bội của 4”. Khẳng định sai: $n = 2$ cho $n^2 = 4$.
3. Chứng minh chỉ kiểm tra bốn ví dụ. Khẳng định đúng. Chứng minh chia trường hợp: nếu $n \le 0$ thì $n^2 \ge 0 \ge n$. Nếu $n \ge 1$ thì $n^2 = n \cdot n \ge n \cdot 1 = n$.
:::

::: solution exr:pf-lean-parity
```lean
example (n : ℤ) (h : Odd n) : Odd (n + 2) := by
  rcases h with ⟨k, hk⟩
  exact ⟨k + 1, by omega⟩

example (n : ℤ) (h : Even n) : Even (n * n) := by
  rcases h with ⟨k, hk⟩
  exact ⟨k * n, by rw [hk]; ring⟩

example (n : ℤ) : Odd (2 * n + 7) := by
  exact ⟨n + 3, by ring⟩
```

Trong chứng minh thứ hai, `hk : n = k + k`, và mục tiêu là $n \cdot n = kn + kn$. Sau `rw [hk]`, cả hai vế đều là đa thức theo $k$, và `ring` kiểm tra rằng chúng bằng nhau.
:::

::: hint exr:pf-sqrt2-plus-sqrt3
Giả sử $r = \sqrt2 + \sqrt3$ là số hữu tỉ. Bình phương nó lên: $r^2 = 5 + 2\sqrt6$. Giải ra $\sqrt6$, và chỉ ra rằng nó là số hữu tỉ. Sau đó dùng @exr:pf-sqrt-six.
:::

::: hint exr:pf-four-consecutive
Với $n = 1, 2, 3$ bạn được $25$, $121$ và $361$, là bình phương của 5, 11 và 19. Hãy nhân hai thừa số ở ngoài với nhau và hai thừa số ở trong với nhau: $n(n + 3) = n^2 + 3n$ và $(n + 1)(n + 2) = n^2 + 3n + 2$. Đặt $t = n^2 + 3n + 1$. Khi đó tích bằng $(t - 1)(t + 1) = t^2 - 1$.
:::

::: hint exr:pf-sum-of-two-squares
Theo @ex:pf-squares-mod-four, mỗi bình phương có dạng $4j$ hoặc $4j + 1$. Hãy cộng hai số như vậy, trong mọi trường hợp. Tổng có dạng $4j$, $4j + 1$ hoặc $4j + 2$. Sau đó hãy chỉ ra, như ở @prop:even-or-odd, rằng một số nguyên có một trong các dạng này thì không đồng thời có dạng $4i + 3$.
:::

::: hint exr:pf-primes-six
Chia $p$ cho 6: $p = 6k + r$ với $r$ từ 0 đến 5. Hãy chỉ ra rằng $r = 0, 2, 4$ làm cho $p$ chẵn và $r = 3$ làm cho $p$ là một bội của 3. Mệnh đề đảo sai: hãy thử $6 \cdot 4 + 1$.
:::

::: hint exr:pf-irrational-power
Hãy dùng hai trường hợp. Nếu $\sqrt2^{\sqrt2}$ là số hữu tỉ, hãy lấy $a = b = \sqrt2$. Nếu nó là số vô tỉ, hãy lấy $a = \sqrt2^{\sqrt2}$ và $b = \sqrt2$, rồi tính $a^b$ bằng quy tắc $(x^y)^z = x^{yz}$. Chứng minh này là của Dov Jarden (1953) [@jarden1953]. Một định lý khó hơn nhiều chỉ ra rằng $\sqrt2^{\sqrt2}$ là số vô tỉ, nhưng chứng minh ở trên không cần biết điều đó.
:::
