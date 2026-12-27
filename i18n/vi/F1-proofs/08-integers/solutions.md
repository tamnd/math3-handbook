---
title: Lời giải
source: content/F1-proofs/08-integers/solutions.md
source_hash: "9111a7d6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:div-integers
1. Với các số tự nhiên, quy tắc 5 không đúng: không có số tự nhiên $-1$. Với các số hữu tỉ, quy tắc 8 không đúng: tập các số hữu tỉ dương không có phần tử nhỏ nhất.
2. $(a + b)^2 = (a + b)a + (a + b)b$ theo quy tắc 3 (cùng với quy tắc 1 để đưa thừa số sang bên trái). Lại theo các quy tắc 1 và 3, biểu thức này bằng $a^2 + ba + ab + b^2$. Quy tắc 1 cho $ba = ab$, và quy tắc 2 cho phép ta nhóm $ab + ab$. Cuối cùng $ab + ab = ab \cdot 1 + ab \cdot 1 = ab(1 + 1) = 2ab$ theo các quy tắc 4 và 3.
3. $(b + d) - (a + c) = (b - a) + (d - c)$ theo các quy tắc 1, 2 và 5. Cả $b - a$ và $d - c$ đều dương hoặc bằng 0. Nếu cả hai đều dương, tổng dương theo quy tắc 6. Nếu một trong hai số bằng 0, tổng bằng số còn lại. Vậy tổng dương hoặc bằng 0, nghĩa là $a + c \leq b + d$.
:::

::: answer chk:div-divides
1. Đúng, vì $20 = (-4)(-5)$. Sai, vì $-4 = 20k$ đòi hỏi $0 < \lvert k \rvert < 1$. Đúng, vì $0 = 0 \cdot 0$.
2. 18: 1, 2, 3, 6, 9, 18. 30: 1, 2, 3, 5, 6, 10, 15, 30. Các ước chung: 1, 2, 3, 6.
3. Nếu $b = ak$ thì $b^2 = a^2 k^2$.
4. $a = 2$, $b = 1$, $c = 1$.
:::

::: answer chk:div-division
1. $100 = 14 \cdot 7 + 2$, nên $q = 14$ và $r = 2$. $-100 = (-15) \cdot 7 + 5$, nên $q = -15$ và $r = 5$.
2. Cách chọn $q = -\lvert a \rvert$ cho $a - qb = a + \lvert a \rvert b$, và số này không nhỏ hơn $a + \lvert a \rvert \geq 0$. Với $a = -7$ và $b = 5$: $q = -7$ cho $-7 + 35 = 28 \geq 0$, nên $28 \in S$.
3. Nếu $n \bmod 2 = 0$ thì $n = 2k$ và $n(n + 1) = 2k(n + 1)$. Nếu $n \bmod 2 = 1$ thì $n + 1 = 2k + 2 = 2(k + 1)$, và $n(n + 1) = 2n(k + 1)$. Trong cả hai trường hợp, tích là một bội của 2.
:::

::: answer chk:div-gcd
1. Các ước của 36 là 1, 2, 3, 4, 6, 9, 12, 18, 36, và ước lớn nhất chia hết 84 là 12. Bằng thuật toán: $84 = 2 \cdot 36 + 12$ và $36 = 3 \cdot 12 + 0$, nên ước chung lớn nhất là 12.
2. $13 = 0 \cdot 21 + 13$, nên vòng đầu tiên biến $(13, 21)$ thành $(21, 13)$. Nó đổi chỗ hai số và tốn thêm một phép chia.
3. Tám phép chia trên $(55, 34)$: các số dư là 21, 13, 8, 5, 3, 2, 1, 0. Ba phép chia trên $(55, 33)$: các số dư là 22, 11, 0.
4. $n + 1 = 1 \cdot n + 1$, nên $\gcd(n + 1, n) = \gcd(n, 1) = 1$ theo @lem:gcd-step.
:::

::: answer chk:div-bezout
1. Các phép chia là $21 = 13 + 8$, $13 = 8 + 5$, $8 = 5 + 3$, $5 = 3 + 2$ và $3 = 2 + 1$. Thuật toán mở rộng cho $x = 5$ và $y = -8$: $105 - 104 = 1$.
2. $\gcd(6, 15) = 3$. Vì $3 \mid 9$, phương trình thứ nhất có nghiệm, chẳng hạn $x = -6$, $y = 3$. Vì $3 \nmid 10$, phương trình thứ hai không có nghiệm (@prop:div-linear-solvable).
3. $\gcd(21, 6) = 3$, nên $\operatorname{lcm}(21, 6) = 126 / 3 = 42$.
4. Cho $d$ là một ước chung của $a$ và $a + b$. Khi đó $d \mid (a + b) - a = b$, nên $d$ là một ước chung của $a$ và $b$, và $d \mid 1$. Vậy $\gcd(a, a + b) = 1$.
:::

::: answer chk:div-bases
1. $45 = (101101)_2 = (140)_5$.
2. $(2101)_3$: $2 \to 2 \cdot 3 + 1 = 7 \to 7 \cdot 3 + 0 = 21 \to 21 \cdot 3 + 1 = 64$. $(777)_8$: $7 \to 63 \to 511$.
3. $2^{20} = (1 0 \dots 0)_2$ với hai mươi chữ số 0, nên có 21 chữ số. $2^{20} = 4^{10}$, nên có 11 chữ số trong cơ số 4.
:::

## Bài tập

::: solution exr:div-gcd-by-hand
1. $84 = 60 + 24$, $60 = 2 \cdot 24 + 12$, $24 = 2 \cdot 12$. Vậy ước chung lớn nhất là 12, và $84 \cdot (-2) + 60 \cdot 3 = -168 + 180 = 12$.
2. $1001 = 4 \cdot 221 + 117$, $221 = 117 + 104$, $117 = 104 + 13$, $104 = 8 \cdot 13$. Vậy ước chung lớn nhất là 13, và $1001 \cdot 2 + 221 \cdot (-9) = 2002 - 1989 = 13$.
3. Mọi thương trừ thương cuối cùng đều bằng 1, và các số dư chạy xuống dọc theo các số Fibonacci 144, 89, 55, ..., 1, 0. Thuật toán thực hiện 12 phép chia, ước chung lớn nhất là 1, và $377 \cdot 89 - 233 \cdot 144 = 33553 - 33552 = 1$.
:::

::: solution exr:div-division-practice
1. $47 = 7 \cdot 6 + 5$; $-47 = (-8) \cdot 6 + 1$; $0 = 0 \cdot 6 + 0$; $6 = 0 \cdot 47 + 6$.
2. Áp dụng @thm:division-algorithm cho $a$ và $\lvert b \rvert = -b > 0$: có duy nhất $q'$ và $r$ với $a = q' (-b) + r$ và $0 \leq r < \lvert b \rvert$. Đặt $q = -q'$. Khi đó $a = qb + r$. Nếu cũng có $a = q_1 b + r_1$ với $0 \leq r_1 < \lvert b \rvert$, thì $a = (-q_1)(-b) + r_1$, và tính duy nhất trong định lý cho $-q_1 = q'$ và $r_1 = r$. Với $a = 47$ và $b = -6$: $47 = (-7)(-6) + 5$, nên $q = -7$ và $r = 5$.
:::

::: solution exr:div-true-false
1. Đúng. Nếu $b = ak$ thì $bc = a(kc)$.
2. Sai: $2 \mid 1 + 1$, nhưng $2 \nmid 1$.
3. Đúng. Nếu $b = ak$ và $d = cl$ thì $bd = (ac)(kl)$.
4. Sai: $4 \mid 12$ và $6 \mid 12$, nhưng $24 \nmid 12$. Hãy so sánh với @cor:div-coprime-product, hệ quả này cần $\gcd(a, b) = 1$.
5. Sai: $a = 5$ và $b = 0$ cho $25 \mid 0$, và $a = 2$, $b = -2$ cho $4 \mid 4$. Mệnh đề đúng với $a$ và $b$ dương, theo @prop:divides-rules phần 4 và @prop:int-order-rules.
:::

::: solution exr:div-bases-convert
1. $100 = (1100100)_2 = (400)_5 = (64)_{16}$.
2. $(2101)_3 = 64$, $(777)_8 = 511$, $(BEEF)_{16} = 11 \cdot 4096 + 14 \cdot 256 + 14 \cdot 16 + 15 = 48879$.
3. $(1011)_2 + (111)_2 = (10010)_2$. Trong cơ số 10: $11 + 7 = 18 = 16 + 2$.
:::

::: solution exr:int-order-proofs
*Phần 1.* $c - a = (c - b) + (b - a)$, một tổng của hai số nguyên dương, nên nó dương theo quy tắc 6.

*Phần 2.* $(b + c) - (a + c) = b - a$, và số này dương.

*Phần 4.* $b - a$ dương, và $-c$ dương theo quy tắc 7. Theo quy tắc 6, tích của chúng $(b - a)(-c) = ac - bc$ dương, nên $bc < ac$.
:::

::: solution exr:div-gcd-scaling
1. Đặt $d = \gcd(a, b)$ và $e = \gcd(ka, kb)$. Số $kd$ chia hết $ka$ và $kb$, nên $kd \leq e$. Theo @thm:bezout, $d = ax + by$, nên $kd = (ka)x + (kb)y$. Vì $e$ chia hết $ka$ và $kb$, nó chia hết $kd$, nên $e \leq kd$ theo @prop:divides-rules phần 4. Do đó $e = kd$.
2. Viết $a = d a'$ và $b = d b'$. Phần 1 với $k = d$ cho $d = \gcd(a, b) = d \gcd(a', b')$, nên $\gcd(a', b') = 1$.
3. $4200 = 600 \cdot 7$ và $3600 = 600 \cdot 6$, nên ước chung lớn nhất là $600 \gcd(7, 6) = 600$.
:::

::: solution exr:div-fibonacci-coprime
1. Với $n = 1$: $\gcd(F_2, F_1) = \gcd(1, 1) = 1$. Bước quy nạp: $F_{n+2} = 1 \cdot F_{n+1} + F_n$, nên $\gcd(F_{n+2}, F_{n+1}) = \gcd(F_{n+1}, F_n) = 1$ theo @lem:gcd-step và giả thiết quy nạp.
2. Với $n = 1$, cặp là $(2, 1)$, và $2 = 2 \cdot 1 + 0$ là một phép chia. Cho $n \geq 2$. Khi đó $0 < F_n < F_{n+1}$, nên phép chia đầu tiên là $F_{n+2} = 1 \cdot F_{n+1} + F_n$, và nó để lại cặp $(F_{n+1}, F_n)$. Theo giả thiết quy nạp với $n - 1$, cặp này cần thêm $n - 1$ phép chia. Tổng cộng là $n$.
:::

::: solution exr:div-remainders
1. Viết $n = 2k + 1$. Khi đó $n^2 = 4k(k + 1) + 1$. Một trong hai số $k$ và $k + 1$ là số chẵn, nên $8 \mid 4k(k + 1)$.
2. $n^3 - n = (n - 1)n(n + 1)$. Một trong hai số nguyên liên tiếp là số chẵn, nên 2 chia hết tích. Theo thuật toán chia, $n = 3q + r$ với $r \in \{0, 1, 2\}$, và khi đó $3$ chia hết $n$, $n - 1$ hoặc $n + 1$. Vậy 3 chia hết tích. Vì $\gcd(2, 3) = 1$, @cor:div-coprime-product cho $6 \mid n^3 - n$.
3. Với $n = 8q + r$, số dư của $n^2$ bằng số dư của $r^2$, và $r^2$ với $r = 0, \dots, 7$ cho các số dư 0, 1, 4, 1, 0, 1, 4, 1. Một tổng của ba số lấy từ $\{0, 1, 4\}$ là một trong các số 0, 1, 2, 3, 4, 5, 6, 8, 9 hoặc 12. Khi chia cho 8, các số này có số dư lần lượt là 0, 1, 2, 3, 4, 5, 6, 0, 1 và 4. Số dư 7 không bao giờ xuất hiện.
:::

::: solution exr:div-gcd-sum
Nếu $d \mid a$ và $d \mid b$ thì $d \mid b + ka$. Nếu $d \mid a$ và $d \mid b + ka$ thì $d \mid (b + ka) - ka = b$. Vậy hai cặp có cùng các ước chung, và cùng ước chung lớn nhất. Khi đó $\gcd(n, 2n + 1) = \gcd(n, 1) = 1$, và $\gcd(2n + 1, 3n + 1) = \gcd(2n + 1, n) = \gcd(1, n) = 1$.
:::

::: solution exr:div-lean-division
```lean
theorem div_alg (a b : ℤ) (hb : 0 < b) :
    ∃ q r : ℤ, a = q * b + r ∧ 0 ≤ r ∧ r < b := by
  refine ⟨a / b, a % b, ?_, ?_, ?_⟩
  · have h := Int.mul_ediv_add_emod a b
    linear_combination -h
  · exact Int.emod_nonneg a hb.ne'
  · exact Int.emod_lt_of_pos a hb
```

Mục tiêu thứ nhất là $a = (a / b) b + a \bmod b$. Nó chỉ khác `h` ở thứ tự của một tích và thứ tự hai vế, và `linear_combination -h` kiểm tra rằng hiệu của hai đẳng thức bằng 0 bằng các phép tính trong vành. Mục tiêu thứ hai cần $b \neq 0$, và `hb.ne'` cho điều đó.
:::

::: solution exr:div-steps-compute
1. Số phép chia lớn nhất tăng thêm một tại $a = 2, 3, 5, 8, 13, 21, 34, 55, 89$, và đạt 9 với $a \leq 100$, như ở @fig:gcd-steps-cost.
2. Khoảng 3.5 với $N = 100$, 5.4 với $N = 1000$ và 7.3 với $N = 10000$. Trung bình tăng khoảng 1.9 mỗi khi $N$ nhân lên 10 lần, nên nó tăng như một hằng số nhân với $\log N$.
3. Một $b$ tốt nằm gần $a / \varphi$, trong đó $\varphi = (1 + \sqrt{5})/2$, vì khi đó các thương bằng 1 trong nhiều vòng. Tìm kiếm gần $b = 618033988749894848$ cho $b = 618033988749894611$ với 67 phép chia. @prop:div-euclid-halving chặn số phép chia bởi khoảng $2 \log_2 10^{18} \approx 120$, và định lý Lamé (@exr:div-lame) chặn bởi $5 \cdot 18 = 90$. Cặp số Fibonacci $(F_{87}, F_{86})$, cả hai đều nhỏ hơn $10^{18}$, cần 85 phép chia.
:::

::: hint exr:div-lame
1. Với $n = 1$: $b \geq 1 = F_2$ và $a > b$, nên $a \geq 2 = F_3$. Ở bước quy nạp, phép chia đầu tiên $a = qb + r$ để lại cặp $(b, r)$, cặp này cần $n - 1$ phép chia. Vậy $b \geq F_{n+1}$ và $r \geq F_n$, và $a \geq b + r$ vì $q \geq 1$.
2. Nếu $b$ có $k$ chữ số thì $F_{n+1} \leq b < 10^k$. Áp dụng $F_{m+5} > 10 F_m$ nhiều lần, bắt đầu từ $F_7 = 13 > 10$, để chỉ ra $F_{5k+2} > 10^k$. Vậy $n + 1 < 5k + 2$.
:::

::: hint exr:div-all-solutions
1. Nếu $(x, y)$ là một nghiệm thì $a(x - x_0) = -b(y - y_0)$. Chia cho $d$, và dùng $\gcd(a/d, b/d) = 1$ cùng với @lem:div-coprime-divides để được $(b/d) \mid x - x_0$.
2. Với $3x + 5y = 1$: $x = 2 + 5t$, $y = -1 - 3t$. Với phương trình thứ hai, nhân $252 \cdot 4 - 198 \cdot 5 = 18$ với 2.
3. Một nghiệm là $x = 8$, $y = 4$. Nghiệm tổng quát là $x = 8 + 11t$, $y = 4 - 7t$, và chỉ có $t = 0$ cho $x, y \geq 0$.
:::

::: hint exr:div-gcd-of-powers
1. $2^m - 1 = 2^r (2^{qn} - 1) + (2^r - 1)$, và $2^n - 1$ chia hết $2^{qn} - 1 = (2^n)^q - 1$ theo tổng cấp số nhân của @prop:finite-geometric-sum.
2. Theo phần 1 và @lem:gcd-step, bổ đề này đúng với mọi $q$ và $r$ thỏa mãn $a = qb + r$, ta có $\gcd(2^m - 1, 2^n - 1) = \gcd(2^n - 1, 2^r - 1)$. Đây chính là các bước của thuật toán Euclid trên $(m, n)$. Hãy dùng quy nạp mạnh theo $n$.
3. $2^{12} - 1 = 4095$.
:::

::: hint exr:div-balanced-ternary
Mỗi số nguyên $n$ có dạng $n = 3q + d$ với $d \in \{-1, 0, 1\}$, theo đúng một cách. Hãy chứng minh sự tồn tại bằng quy nạp mạnh theo $\lvert n \rvert$, vì $\lvert q \rvert < \lvert n \rvert$ khi $\lvert n \rvert \geq 2$. $10 = 9 + 1$ có các chữ số $1, 0, 1$, và $-10$ có các chữ số $-1, 0, -1$. Trên cân, chữ số 1 là một quả cân đặt ở đĩa bên kia, và chữ số $-1$ là một quả cân đặt ở đĩa có đồ vật. Với các quả cân 1, 3, 9 và 27 gam, bạn cân được mọi số tự nhiên gam từ 1 đến 40.
:::

::: hint exr:div-lean-gcd
```lean
theorem euclidGcd_eq_gcd (a b : ℕ) : euclidGcd a b = Nat.gcd a b := by
  induction a, b using euclidGcd.induct with
  | case1 a => simp [euclidGcd]
  | case2 a b hb ih =>
    rw [euclidGcd]
    simp only [hb, ↓reduceDIte]
    rw [ih, Nat.gcd_comm a b, Nat.gcd_rec b a, Nat.gcd_comm]
```

Dòng `decreasing_by` chứng minh rằng thuật toán dừng: số thứ hai giảm sau mỗi lần gọi, và đó là nửa đầu của @thm:euclid-algorithm.
:::

::: hint exr:div-frobenius
1. Giả sử $ab - a - b = ax + by$ với $x, y \geq 0$. Khi đó $ab = a(x + 1) + b(y + 1)$. Vậy $a \mid b(y + 1)$, và @lem:div-coprime-divides cho $a \mid y + 1$, nên $y + 1 \geq a$. Tương tự, $x + 1 \geq b$. Khi đó $ab \geq ab + ab$, điều này sai.
2. Chọn nghiệm với $0 \leq x \leq b - 1$. Khi đó $by = n - ax > (ab - a - b) - a(b - 1) = -b$, nên $y > -1$.
3. Với $0 \leq n \leq ab - a - b$, hãy chỉ ra rằng đúng một trong hai số $n$ và $ab - a - b - n$ là trả được. Với @ex:ind-stamps, $a = 4$ và $b = 5$, các số không trả được là 1, 2, 3, 6, 7 và 11: có sáu số, và $3 \cdot 4 / 2 = 6$.
:::
