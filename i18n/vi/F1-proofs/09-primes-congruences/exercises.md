---
title: Bài tập
source: content/F1-proofs/09-primes-congruences/exercises.md
source_hash: "8240a9fc"
translator: agent
reviewed_by: ""
---

::: exercise exr:pc-compute-mod {level=1}
1. Hãy tìm số dư của 1234 và của $-1234$ theo môđun 9 và theo môđun 11.
2. Hãy tìm mọi $x$ với $0 \leq x < 13$ và $5x \equiv 3 \pmod{13}$. Hãy dùng nghịch đảo của 5 theo môđun 13.
3. Hãy chứng minh rằng $6x \equiv 4 \pmod{9}$ vô nghiệm.
4. Hãy tìm $2^{50} \bmod 7$ theo hai cách: dùng $2^3 \equiv 1$, và dùng @alg:modpow.
:::

::: exercise exr:pc-last-digits {level=1}
1. Hãy tìm chữ số tận cùng của $7^{2026}$ và của $2^{2026}$.
2. Hãy chứng minh rằng $3^{100}$ tận cùng bằng hai chữ số 01. Hãy làm việc theo môđun 100, và bắt đầu từ $3^{10} = 59049$.
3. $2^{2026} + 1$ có chia hết cho 5 không? Cho 3 thì sao?
:::

::: exercise exr:pc-factor {level=1}
1. Hãy tìm các phân tích ra thừa số nguyên tố của 2310, 4096 và 9999.
2. Hãy dùng @prop:pc-divisors để đếm số ước dương của mỗi số.
3. Hãy tìm $\gcd(2310, 9999)$ và $\operatorname{lcm}(2310, 9999)$ từ các phân tích, và kiểm tra ước chung lớn nhất bằng thuật toán Euclid.
:::

::: exercise exr:pc-sieve-hand {level=1}
Hãy chạy sàng Eratosthenes bằng tay trên các số từ 100 đến 150. Bạn cần gạch bỏ theo những số nguyên tố nào, và vì sao chúng là đủ? Hãy liệt kê các số nguyên tố bạn tìm được. Những số nào trong đoạn này bị gạch lần đầu bởi 11?
:::

::: exercise exr:pc-n5-n {level=2}
1. Hãy chứng minh rằng $n^5 \equiv n \pmod{2}$, $\pmod{3}$ và $\pmod{5}$ với mỗi số nguyên $n$.
2. Hãy suy ra rằng $30 \mid n^5 - n$ với mỗi số nguyên $n$.
3. Hãy chứng minh theo cùng cách đó rằng $42 \mid n^7 - n$.
:::

::: exercise exr:pc-4k3 {level=2}
1. Hãy chứng minh rằng một tích các số có dạng $4k + 1$ cũng có dạng $4k + 1$.
2. Hãy chứng minh rằng có vô hạn số nguyên tố có dạng $4k + 3$. Cho trước các số nguyên tố $p_1, \dots, p_r$ như vậy, hãy xét $N = 4 p_1 \cdots p_r - 1$.
3. Vì sao cùng ý tưởng đó không dùng được cho các số nguyên tố có dạng $4k + 1$?
:::

::: exercise exr:pc-div-tests {level=2}
Cho $n$ có các chữ số thập phân $d_k \dots d_1 d_0$.

1. Hãy chứng minh rằng $n \equiv d_k + \dots + d_1 + d_0 \pmod{3}$, và phát biểu một dấu hiệu chia hết cho 3.
2. Hãy chứng minh rằng $n \equiv d_0 - d_1 + d_2 - \dots + (-1)^k d_k \pmod{11}$, và phát biểu một dấu hiệu chia hết cho 11.
3. Hãy dùng các dấu hiệu đó cho 918082. Số này có chia hết cho 3, cho 9, cho 11 không?
:::

::: exercise exr:pc-lean-euclid {level=2 lean=true}
Sau đây là chứng minh của Euclid cho @thm:infinitely-many-primes trong Lean, với hai chỗ trống. Với mỗi $n$, nó tìm một số nguyên tố $p > n$, cụ thể là thừa số nguyên tố nhỏ nhất `(n.factorial + 1).minFac` của $n! + 1$.

```lean
theorem exists_prime_gt (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hp : (n.factorial + 1).minFac.Prime := by
    sorry
  refine ⟨(n.factorial + 1).minFac, ?_, hp⟩
  by_contra h
  push_neg at h
  -- now h : (n.factorial + 1).minFac ≤ n
  sorry
```

1. Hãy lấp chỗ trống thứ nhất bằng `Nat.minFac_prime : n ≠ 1 → n.minFac.Prime`. Bạn cần $n! + 1 \neq 1$, điều này suy ra từ `Nat.factorial_pos n` và `omega`.
2. Hãy lấp chỗ trống thứ hai. Mathlib có `Nat.Prime.dvd_factorial : p.Prime → (p ∣ n ! ↔ p ≤ n)`, `Nat.minFac_dvd n : n.minFac ∣ n` và `Nat.dvd_add_right : k ∣ m → (k ∣ m + n ↔ k ∣ n)`. Hãy chỉ ra rằng số nguyên tố đó chia hết 1, và suy ra một mâu thuẫn từ `hp.one_lt`.
3. Hãy viết mỗi bước của chứng minh Lean thành một câu của chứng minh trong @sec:infinitely-many-primes.
:::

::: exercise exr:pc-rsa-compute {level=2 compute=true}
Hãy dùng gói Go của @sec:rsa với $p = 101$, $q = 113$ và $e = 3$.

1. Hãy tìm $n$, $\varphi(n)$ và $d$.
2. Hãy kiểm tra rằng phép giải mã hoàn tác phép mã hóa với mọi tin nhắn $0 \leq m < n$.
3. Hãy đếm các tin nhắn có $m^e \bmod n = m$, những tin nhắn mà phép mã hóa không che giấu được. Hãy giải thích vì sao 0, 1 và $n - 1$ luôn nằm trong số đó.
4. Hãy thử $e = 5$ với cùng các số nguyên tố đó. Điều gì trục trặc, và vì sao?
:::

::: exercise exr:pc-sqrt-irrational {level=2}
1. Cho $p$ là một số nguyên tố. Hãy chứng minh rằng $\sqrt{p}$ là số vô tỉ, bằng cách đếm các thừa số $p$ ở hai vế của $a^2 = p b^2$.
2. Hãy chứng minh rằng $\sqrt{n}$ là số vô tỉ với mỗi số tự nhiên $n$ không phải là số chính phương.
3. Hãy chứng minh rằng $\sqrt[3]{2}$ là số vô tỉ.
:::

::: exercise exr:pc-wilson {level=3}
Cho $p$ là một số nguyên tố. Hãy chứng minh định lý Wilson: $(p - 1)! \equiv -1 \pmod{p}$.

1. Hãy kiểm tra nó với $p = 2, 3, 5, 7$.
2. Hãy chứng minh rằng $a^2 \equiv 1 \pmod{p}$ chỉ khi $a \equiv 1$ hoặc $a \equiv -1$.
3. Hãy ghép mỗi số trong $2, 3, \dots, p - 2$ với nghịch đảo của nó theo môđun $p$, và hoàn tất chứng minh.
4. Hãy chứng minh chiều đảo: nếu $n \geq 2$ và $(n - 1)! \equiv -1 \pmod{n}$, thì $n$ là số nguyên tố.
:::

::: exercise exr:pc-divisor-count {level=3}
Cho $n = p_1^{a_1} \cdots p_r^{a_r}$, gọi $\tau(n)$ là số các ước dương của $n$, và $\sigma(n)$ là tổng của chúng.

1. Hãy chứng minh rằng $\tau(n) = (a_1 + 1) \cdots (a_r + 1)$.
2. Hãy chứng minh rằng $\tau(n)$ lẻ khi và chỉ khi $n$ là số chính phương. Hãy đưa ra một chứng minh thứ hai bằng cách ghép mỗi ước $d$ với $n / d$.
3. Hãy chứng minh rằng $\sigma(n) = \prod_i (1 + p_i + \dots + p_i^{a_i})$, và tính $\sigma(28)$.
4. Hãy tìm số $n$ nhỏ nhất với $\tau(n) = 12$.
:::

::: exercise exr:pc-necklace-proof {level=3}
Hãy viết đầy đủ chứng minh bằng cách đếm cho $a^p \equiv a \pmod{p}$ ở @sec:fermat-euler. Một chuỗi là một danh sách $(c_0, \dots, c_{p-1})$ các màu, và phép xoay nó đi $k$ cho $(c_k, c_{k+1}, \dots, c_{k-1})$, với các chỉ số lấy theo môđun $p$.

1. Hãy chứng minh rằng quan hệ “chuỗi này là một phép xoay của chuỗi kia” là một quan hệ tương đương.
2. Giả sử phép xoay đi $k$ với $0 < k < p$ giữ nguyên một chuỗi. Hãy chứng minh rằng phép xoay đi $1$ cũng giữ nguyên chuỗi đó, nên chuỗi chỉ dùng một màu. Hãy dùng một nghịch đảo của $k$ theo môđun $p$.
3. Hãy suy ra rằng mỗi lớp của một chuỗi có từ hai màu trở lên có đúng $p$ chuỗi, và hoàn tất chứng minh.
4. Chứng minh dùng điều kiện $p$ là số nguyên tố ở đâu? Hãy tìm một chuỗi 4 hạt chỉ có 2 phép xoay.
:::

::: exercise exr:pc-lean-congr {level=3 lean=true}
Cuốn sách định nghĩa đồng dư theo cách riêng, rồi nối nó với `Int.ModEq` của Mathlib, viết là `a ≡ b [ZMOD n]`:

```lean
def Congr (n a b : ℤ) : Prop := n ∣ b - a

theorem congr_iff_modEq (n a b : ℤ) : Congr n a b ↔ a ≡ b [ZMOD n] := by
  sorry

theorem Congr.add {n a b c d : ℤ} (h1 : Congr n a b) (h2 : Congr n c d) :
    Congr n (a + c) (b + d) := by
  sorry

theorem Congr.mul {n a b c d : ℤ} (h1 : Congr n a b) (h2 : Congr n c d) :
    Congr n (a * c) (b * d) := by
  sorry
```

1. Hãy chứng minh `congr_iff_modEq` bằng `Int.modEq_iff_dvd : a ≡ b [ZMOD n] ↔ n ∣ b - a`.
2. Hãy chứng minh `Congr.add`. Hãy tách các nhân chứng ra bằng `obtain ⟨k, hk⟩ := h1`, và đóng mục tiêu bằng `linear_combination`.
3. Hãy chứng minh `Congr.mul` theo cùng cách đó. Bạn cần nhân chứng nào? Hãy so sánh với chứng minh của @prop:pc-congruence-arithmetic.
:::

::: exercise exr:pc-phi-formula {level=3}
1. Hãy chứng minh rằng $\varphi(n) = n \prod_{p \mid n} (1 - 1/p)$, trong đó tích chạy qua các số nguyên tố chia hết $n$.
2. Hãy tìm mọi $n$ với $\varphi(n) = 4$.
3. Hãy chứng minh rằng $\varphi(n)$ chẵn với mỗi $n \geq 3$.
4. Hãy kiểm tra rằng $\sum_{d \mid 12} \varphi(d) = 12$, trong đó $d$ chạy qua các ước dương của 12. Hãy giải thích điều này bằng cách xếp các phân số $1/12, 2/12, \dots, 12/12$ theo mẫu số của chúng khi đã tối giản.
:::

::: exercise exr:pc-zagier {level=4 source=zagier1990}
Cho $p = 4k + 1$ là một số nguyên tố. Bài tập này chứng minh rằng $p = x^2 + y^2$ với các số tự nhiên $x$ và $y$ nào đó, bằng một lập luận của Zagier. Đặt
$$ S = \{ (x, y, z) \in \mathbb{N}^3 : x, y, z \geq 1, \; x^2 + 4yz = p \} . $$

1. Hãy chứng minh rằng $S$ hữu hạn.
2. Định nghĩa $f$ trên $S$ bởi
$$ f(x, y, z) = \begin{cases} (x + 2z, \, z, \, y - x - z) & \text{nếu } x < y - z, \\ (2y - x, \, y, \, x - y + z) & \text{nếu } y - z < x < 2y, \\ (x - 2y, \, x - y + z, \, y) & \text{nếu } x > 2y. \end{cases} $$
Hãy chứng minh rằng ba trường hợp phủ hết $S$, rằng $f$ ánh xạ $S$ vào $S$, và rằng $f(f(s)) = s$ với mỗi $s \in S$.
3. Hãy chứng minh rằng $f$ có đúng một điểm bất động, đó là $(1, 1, k)$.
4. Một phép đối hợp ghép cặp các điểm mà nó không giữ cố định. Hãy suy ra rằng $S$ có một số lẻ phần tử.
5. Hãy dùng phép đối hợp $g(x, y, z) = (x, z, y)$ để tìm một điểm với $y = z$, và hoàn tất chứng minh.
6. Hãy tìm điểm đó với $p = 13$ và với $p = 29$.
:::

## Cùng trao đổi

- Euclid đã chứng minh rằng có vô hạn số nguyên tố, nhưng không chỉ ra cách tìm số tiếp theo. Một chứng minh rằng một thứ gì đó tồn tại có kém hữu ích hơn một chứng minh tìm ra nó không?
- Các số nguyên theo môđun $n$ có phép cộng và phép nhân riêng. $\mathbb{Z}_7$ giống $\mathbb{Q}$ ở những điểm nào, và $\mathbb{Z}_{10}$ khác nó ở những điểm nào?
- RSA chỉ an toàn nếu việc phân tích ra thừa số là khó, và chưa ai chứng minh được điều đó. Ta có nên tin một hệ thống dựa trên một niềm tin không? Điều gì sẽ thay đổi nếu ai đó tìm ra một cách nhanh để phân tích ra thừa số?
- Lý thuyết số từ lâu được xem là phần thuần túy nhất của toán học, không có ứng dụng. Ngày nay định lý Fermat chạy trong mỗi chiếc điện thoại. Điều này cho bạn biết gì về việc nên học phần toán học nào?
