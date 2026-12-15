---
title: Bài tập
source: content/F1-proofs/08-integers/exercises.md
source_hash: "bdf0d34c"
translator: agent
reviewed_by: ""
---

::: exercise exr:div-gcd-by-hand {level=1}
Với mỗi cặp số, hãy tính ước chung lớn nhất bằng @alg:euclid, rồi tìm các số nguyên $x$ và $y$ với $ax + by = \gcd(a, b)$ bằng thuật toán mở rộng. Hãy kiểm tra mỗi đáp số.

1. $a = 84$, $b = 60$.
2. $a = 1001$, $b = 221$.
3. $a = 377$, $b = 233$. (Đây là các số Fibonacci; hãy đếm số phép chia.)
:::

::: exercise exr:div-division-practice {level=1}
1. Hãy tìm thương và số dư của $a$ khi chia cho $b$ với $(a, b) = (47, 6)$, $(-47, 6)$, $(0, 6)$ và $(6, 47)$.
2. Với $b < 0$, có duy nhất $q$ và $r$ với $a = qb + r$ và $0 \leq r < \lvert b \rvert$. Hãy chứng minh điều này từ @thm:division-algorithm, và tìm $q$ và $r$ với $a = 47$ và $b = -6$.
:::

::: exercise exr:div-true-false {level=1}
Đúng hay sai? Hãy chứng minh mỗi mệnh đề đúng từ @def:divides, và đưa ra một phản ví dụ cho mỗi mệnh đề sai.

1. Nếu $a \mid b$ thì $a \mid bc$ với mỗi số nguyên $c$.
2. Nếu $a \mid b + c$ thì $a \mid b$ hoặc $a \mid c$.
3. Nếu $a \mid b$ và $c \mid d$ thì $ac \mid bd$.
4. Nếu $a \mid c$ và $b \mid c$ thì $ab \mid c$.
5. Nếu $a^2 \mid b^2$ thì $a \leq b$.
:::

::: exercise exr:div-bases-convert {level=1}
1. Hãy viết 100 trong cơ số 2, cơ số 5 và cơ số 16.
2. Hãy đổi $(2101)_3$, $(777)_8$ và $(BEEF)_{16}$ sang cơ số 10.
3. Hãy cộng $(1011)_2 + (111)_2$ trong cơ số 2, từng chữ số một và có nhớ, rồi kiểm tra tổng trong cơ số 10.
:::

::: exercise exr:int-order-proofs {level=1}
Hãy chứng minh các phần 1, 2 và 4 của @prop:int-order-rules từ các quy tắc của @def:integers và @def:int-order.
:::

::: exercise exr:div-gcd-scaling {level=2}
Cho $a$ và $b$ là các số nguyên không đồng thời bằng 0, và đặt $d = \gcd(a, b)$.

1. Hãy chứng minh rằng $\gcd(ka, kb) = k \gcd(a, b)$ với mỗi số nguyên $k \geq 1$. Hãy dùng @thm:bezout và @cor:div-divides-gcd.
2. Hãy chứng minh rằng $\gcd(a/d, b/d) = 1$.
3. Hãy tính $\gcd(4200, 3600)$ bằng phần 1, không dùng thuật toán Euclid.
:::

::: exercise exr:div-fibonacci-coprime {level=2}
Cho $F_n$ là các số Fibonacci của @def:fibonacci.

1. Hãy chứng minh bằng quy nạp rằng $\gcd(F_{n+1}, F_n) = 1$ với mỗi $n \geq 1$.
2. Hãy chứng minh rằng @alg:euclid thực hiện đúng $n$ phép chia trên cặp $(F_{n+2}, F_{n+1})$ với mỗi $n \geq 1$.
:::

::: exercise exr:div-remainders {level=2}
1. Hãy chứng minh rằng bình phương của mỗi số nguyên lẻ chia cho 8 dư 1.
2. Hãy chứng minh rằng $n^3 - n$ chia hết cho 6 với mỗi số nguyên $n$, bằng cách xét các trường hợp của $n \bmod 6$, hoặc bằng một lập luận ngắn hơn với @cor:div-coprime-product.
3. Hãy chứng minh rằng không có số nguyên nào có dạng $8k + 7$ là tổng của ba số chính phương. (Trước hết hãy tìm các số dư của các số chính phương khi chia cho 8.)
:::

::: exercise exr:div-gcd-sum {level=2}
Hãy chứng minh rằng $\gcd(a, b) = \gcd(a, b + ka)$ với mọi số nguyên $a$, $b$ và $k$. Sau đó hãy tính $\gcd(n, 2n + 1)$ và $\gcd(2n + 1, 3n + 1)$ với mỗi số nguyên $n \geq 1$.
:::

::: exercise exr:div-lean-division {level=2 lean=true}
Trong Lean, thương và số dư của các số nguyên là `a / b` và `a % b`. Mathlib chứng minh `Int.mul_ediv_add_emod a b : b * (a / b) + a % b = a`, `Int.emod_nonneg a : b ≠ 0 → 0 ≤ a % b` và `Int.emod_lt_of_pos a : 0 < b → a % b < b`. Hãy dùng chúng để chứng minh nửa về sự tồn tại của @thm:division-algorithm:

```lean
theorem div_alg (a b : ℤ) (hb : 0 < b) :
    ∃ q r : ℤ, a = q * b + r ∧ 0 ≤ r ∧ r < b := by
  sorry
```

Hãy đưa ra các nhân chứng bằng `refine ⟨a / b, a % b, ?_, ?_, ?_⟩`, và đóng mục tiêu thứ nhất bằng `linear_combination`.
:::

::: exercise exr:div-steps-compute {level=2 compute=true}
Hãy dùng hàm Go `GCD` ở @sec:gcd, hàm này cũng trả về số phép chia.

1. Với mỗi $n \leq 100$, hãy tìm số phép chia lớn nhất trên các cặp $a > b \geq 1$ với $a \leq n$, và kiểm tra rằng nó tăng lên đúng tại các số Fibonacci, như ở @fig:gcd-steps-cost.
2. Hãy tìm số phép chia trung bình trên mọi cặp $1 \leq b < a \leq N$ với $N = 100$, 1000 và 10000. Nó tăng theo $N$ như thế nào?
3. Với $a = 10^{18}$, hãy tìm một $b < a$ làm cho thuật toán cần nhiều phép chia nhất mà bạn tìm được, và so sánh với cận của @prop:div-euclid-halving.
:::

::: exercise exr:div-lame {level=3}
Bài tập này chứng minh định lý Lamé. Cho $F_n$ là các số Fibonacci.

1. Giả sử @alg:euclid thực hiện $n \geq 1$ phép chia trên một cặp $a > b \geq 1$. Hãy chứng minh bằng quy nạp theo $n$ rằng $b \geq F_{n+1}$ và $a \geq F_{n+2}$.
2. Hãy dùng $F_{n+5} > 10 F_n$ với $n \geq 2$ để chỉ ra rằng số phép chia không vượt quá năm lần số chữ số thập phân của $b$.
:::

::: exercise exr:div-all-solutions {level=3}
Cho $a$ và $b$ là các số nguyên không đồng thời bằng 0, đặt $d = \gcd(a, b)$, và cho $(x_0, y_0)$ là một nghiệm nguyên của $ax + by = c$.

1. Hãy chứng minh rằng các nghiệm nguyên chính là các cặp $x = x_0 + (b/d) t$, $y = y_0 - (a/d) t$ với $t \in \mathbb{Z}$. Hãy dùng @exr:div-gcd-scaling và @lem:div-coprime-divides.
2. Hãy tìm mọi nghiệm nguyên của $3x + 5y = 1$ và của $252x + 198y = 36$.
3. Hãy tìm mọi nghiệm với $x, y \geq 0$ của $7x + 11y = 100$.
:::

::: exercise exr:div-gcd-of-powers {level=3}
1. Hãy chứng minh rằng nếu $m = qn + r$ thì $2^m - 1 = (2^n - 1) \cdot s + (2^r - 1)$ với một số nguyên $s$.
2. Hãy suy ra rằng $\gcd(2^m - 1, 2^n - 1) = 2^{\gcd(m, n)} - 1$ với $m, n \geq 1$, bằng cách làm theo thuật toán Euclid trên các số mũ.
3. Hãy tính $\gcd(2^{36} - 1, 2^{24} - 1)$.
:::

::: exercise exr:div-balanced-ternary {level=3}
Hãy chứng minh rằng mỗi số nguyên $n$, kể cả số âm, viết được theo đúng một cách dưới dạng $n = \sum_{i=0}^{k} d_i 3^i$ với $d_i \in \{-1, 0, 1\}$ và $d_k \neq 0$ khi $n \neq 0$. Hãy dùng thuật toán chia với các số dư $-1, 0, 1$ thay cho $0, 1, 2$. Hãy viết 10 và $-10$ dưới dạng này. Các biểu diễn này cho biết gì về việc cân đồ vật bằng các quả cân 1, 3, 9 và 27 gam trên một cái cân có hai đĩa?
:::

::: exercise exr:div-lean-gcd {level=3 lean=true}
Sau đây là thuật toán Euclid trong Lean, cùng với chứng minh rằng nó dừng: đối số thứ hai giảm sau mỗi lần gọi.

```lean
def euclidGcd (a b : ℕ) : ℕ :=
  if h : b = 0 then a else euclidGcd b (a % b)
termination_by b
decreasing_by exact Nat.mod_lt a (Nat.pos_of_ne_zero h)

#eval euclidGcd 252 198   -- 18

theorem euclidGcd_eq_gcd (a b : ℕ) : euclidGcd a b = Nat.gcd a b := by
  sorry
```

Hãy chứng minh định lý bằng phép quy nạp đi theo định nghĩa, `induction a, b using euclidGcd.induct`. Trong trường hợp thứ hai, hãy dùng `Nat.gcd_rec`, dạng của @lem:gcd-step trong Mathlib, và `Nat.gcd_comm`. Dòng `decreasing_by` chứng minh phần nào của @thm:euclid-algorithm?
:::

::: exercise exr:div-frobenius {level=4 source=ramirezalfonsin2005}
Cho $a$ và $b$ là các số nguyên tố cùng nhau với $a, b \geq 2$. Một số tự nhiên $n$ là trả được nếu $n = ax + by$ với các số tự nhiên $x$ và $y$, như với các con tem $a$ xu và $b$ xu ở @ex:ind-stamps.

1. Hãy chứng minh rằng $ab - a - b$ không trả được.
2. Hãy chứng minh rằng mỗi $n > ab - a - b$ đều trả được. Hãy bắt đầu từ một nghiệm nguyên của $ax + by = n$, và dùng @exr:div-all-solutions để đưa $x$ vào khoảng $0 \leq x < b$.
3. Hãy chứng minh rằng có đúng $(a - 1)(b - 1)/2$ số tự nhiên không trả được. Hãy ghép cặp $n$ với $ab - a - b - n$.
:::

## Cùng trao đổi

- Các quy tắc của @def:integers cũng đúng với số hữu tỉ. Điều gì trục trặc với thuật toán chia và với ước chung lớn nhất trong $\mathbb{Q}$?
- Chứng minh của @thm:bezout chỉ ra rằng $x$ và $y$ tồn tại, còn thuật toán mở rộng tìm ra chúng. Bạn thích chứng minh nào hơn, và vì sao một nhà toán học có thể muốn có cả hai?
- Vì sao máy tính lưu trữ các số trong cơ số 2 mà không phải trong cơ số 10? Điều gì sẽ thay đổi trong các thuật toán của chương này nếu dùng cơ số 10?
- @prop:div-euclid-halving cho nhiều nhất khoảng $2 \log_2 a$ phép chia, và định lý Lamé cho một cận tốt hơn. Vì sao việc chi phí tăng theo số chữ số, chứ không theo độ lớn của các số, lại quan trọng?
