---
title: "Bài tập"
source: content/C9-cryptography/10-learning-with-errors/exercises.md
source_hash: "0e379a9b"
translator: agent
reviewed_by: ""
---

::: exercise exr:latw-two-bases {level=1}
Chỉ ra rằng các hàng $(23, 14)$, $(37, 23)$ và các hàng $(4, 1)$, $(1, 3)$ là hai cơ sở của dàn xuyên suốt $L = \{(x, y) \in \mathbb{Z}^2 : y \equiv 3x \pmod{11}\}$. Tìm ma trận nguyên $U$ với $\det U = \pm 1$ đưa cơ sở thứ hai về cơ sở thứ nhất, như trong @prop:latw-bases.
:::

::: exercise exr:latw-dual {level=1}
Cho $B$ là ma trận có các hàng $(1, 3)$ và $(3, -2)$.

1. Tính $D = (B^{-1})^{\mathsf T}$, và kiểm tra rằng các hàng của $D$ nằm trong $\frac{1}{11}\{(u, v) \in \mathbb{Z}^2 : u + 3v \equiv 0 \pmod{11}\}$.
2. Quay hai hàng của $B$ một góc vuông và chia chúng cho $11$. Chỉ ra rằng bạn được một cơ sở của $L^*$.
3. Chứng minh sự kiện tổng quát của @sec:latw-opening: với một dàn $L$ trong $\mathbb{R}^2$, dàn $L$ quay một góc vuông rồi chia cho $\det L$ chính là $L^*$.
:::

::: exercise exr:latw-regev-decrypt {level=1}
Lấy khóa của @ex:latw-regev-small: $q = 29$, $n = 2$ và bí mật $s = (5, 11)$. Giải mã các bản mã $(u, v) = ((23, 21), 12)$ và $(u, v) = ((25, 27), 17)$. Mỗi bản mã được tạo từ một vectơ $x$ có hai thành phần bằng $1$. Tìm $x$ từ $u$ và các cột của $A$, và tìm tổng lỗi $E$ trong mỗi trường hợp.
:::

::: exercise exr:latw-no-errors {level=1}
Cho $q = 11$ và $n = 2$. Hai mẫu không có lỗi là $a = (5, 1)$ với $b = 7$ và $a = (2, 8)$ với $b = 3$.

1. Tìm bí mật $s$ bằng phép khử theo môđun $11$.
2. Bây giờ các giá trị là $b = 6$ và $b = 4$, với các lỗi trong $\{-1, 0, 1\}$. Làm lại phép khử đó. Kết quả cách $s$ của bạn bao xa, và vì sao một lỗi có độ lớn $1$ lại đẩy kết quả đi xa như vậy?
:::

::: exercise exr:latw-shortest {level=2}
Chứng minh @cor:latw-shortest. Áp dụng định lý Minkowski cho một hình lập phương, và giải thích cách bạn xử lý bất đẳng thức ngặt trong định lý.
:::

::: exercise exr:latw-regev-correct {level=2}
Chứng minh @prop:latw-regev-correct. Trước hết chỉ ra rằng $c \equiv E + \mu \frac{q-1}{2} \pmod q$. Sau đó xét riêng $\mu = 0$ và $\mu = 1$, và trong trường hợp $\mu = 1$ xét thêm dấu của $E$. Giải thích vì sao trường hợp $E = -130$ với $q = 521$ của @sec:latw-regev cho kết quả giải mã sai.
:::

::: exercise exr:latw-ajtai-hash {level=2}
Chứng minh @prop:latw-ajtai-hash. Với $A = (1, 2, 4, 7)$ và $q = 11$ như trong @ex:latw-sis, tìm hai đầu vào khác nhau $x, x' \in \{0, 1\}^4$ với $f_A(x) = f_A(x')$, khác với hai cặp của ví dụ.
:::

::: exercise exr:latw-transference {level=2}
Chứng minh rằng $\lambda_1(L)\, \lambda_1(L^*) \le n$ với mọi dàn $L$ có hạng đầy đủ trong $\mathbb{R}^n$. Tính cả hai vế cho dàn xuyên suốt.
:::

::: exercise exr:latw-primal {level=2}
Chứng minh @prop:latw-primal. Với (a), dùng $q\mathbb{Z}^m \subseteq \Lambda_q(A)$ và đếm các lớp.
:::

::: exercise exr:latw-regev-numbers {level=2}
1. Cho $n = 4$, $q = 97$ và $m = 20$, với các lỗi trong $\{-1, 0, 1\}$. Chỉ ra rằng lược đồ của Regev luôn giải mã đúng, và rằng cận @eq:latw-leftover không cho biết điều gì.
2. Với $n = 4$ và $q = 97$, tìm $m$ nhỏ nhất để @eq:latw-leftover không vượt quá $2^{-20}$. Chỉ ra rằng không có $m$ nào cho cả cận này lẫn bảo đảm của @prop:latw-regev-correct với các lỗi trong $\{-1, 0, 1\}$.
3. Lấy phần (b) của @thm:latw-regev-worst-case với $n = 256$ và số nguyên tố $q = 65537$. Tính $\alpha$, $\alpha q$ và $m$ nhỏ nhất khi $c$ gần $0$. So sánh độ rộng $\alpha q \sqrt m$ của nhiễu với $q/4$, và kiểm tra điều kiện $\alpha q > 2\sqrt n$ của phần (a).
:::

::: exercise exr:latw-quadratic-form {level=3}
Dàn xuyên suốt chứa điểm $(1, 3)$, và $2 \cdot 1^2 + 3^2 = 11$.

1. Chỉ ra rằng $2x^2 + y^2$ là một bội của $11$ với mọi $(x, y)$ trong dàn xuyên suốt.
2. Áp dụng định lý Minkowski cho elip $2x^2 + y^2 < 22$ để chỉ ra rằng $11 = 2x^2 + y^2$ với các số nguyên $x$ và $y$ nào đó.
3. Cho $p$ là một số nguyên tố lẻ sao cho $-2$ là một số chính phương theo môđun $p$. Chứng minh rằng $p = 2x^2 + y^2$ với các số nguyên $x$ và $y$ nào đó.
:::

::: exercise exr:latw-babai {level=3}
Giả sử cơ sở của @alg:latw-babai thỏa mãn $\lvert b_{i+1}^* \rvert^2 \ge \frac12 \lvert b_i^* \rvert^2$ với mọi $i$, như một cơ sở rút gọn LLL thỏa mãn theo @eq:latw-lll-decay. Chứng minh rằng đầu ra $w$ thỏa mãn $\lvert t - w \rvert \le 2^{n/2} \operatorname{dist}(t, L)$. Hãy so sánh các hệ số của $w$ với các hệ số của một điểm gần nhất $v$, và xét chỉ số lớn nhất mà tại đó chúng khác nhau.
:::

::: exercise exr:latw-normal-form {level=3}
Chứng minh @prop:latw-normal-form. Sau đó chỉ ra cách một thuật toán giải đầu vào $(A', b')$ có bí mật ngắn cho lại bí mật ban đầu $s$, và phép biến đổi này tốn bao nhiêu mẫu.
:::

::: exercise exr:latw-subset-sum {level=3}
Cho $q$ là một số nguyên tố với $q > 2^{n^2}$, cho $s \in \{0, 1\}^n$, và cho một mẫu của LWE không có lỗi gồm $a \in \mathbb{Z}_q^n$ phân phối đều và $b = \langle s, a \rangle \bmod q$. Cho $K$ là một số nguyên lớn, và cho $L \subset \mathbb{Z}^{n+2}$ có các hàng cơ sở $(e_i, 0, K a_i)$ với $i = 1, \ldots, n$, $(0, 1, K b)$ và $(0, 0, K q)$.

1. Chỉ ra rằng $(s, -1, 0) \in L$, với độ dài không vượt quá $\sqrt{n + 1}$.
2. Chỉ ra rằng với mỗi $y \in \mathbb{Z}^n$ cố định có $0 < \max_i \lvert y_i \rvert < q$, xác suất theo $a$ để $\langle y, a \rangle \equiv 0 \pmod q$ là $1/q$.
3. Đặt $R = 2^{(n+1)/2} \sqrt{n+1}$. Chỉ ra rằng, trừ một khả năng có xác suất không vượt quá $(2R + 1)^{n+1}/q$, mọi vectơ của $L$ có độ dài không vượt quá $R$ và thành phần cuối bằng $0$ đều là một bội nguyên của $(s, -1, 0)$.
4. Kết luận rằng với $n$ lớn và $K > R$, @alg:latw-lll tìm được $s$ với hầu hết các $a$.
:::

::: exercise exr:latw-many-bits {level=3}
Cho $S \in \mathbb{Z}_q^{\ell \times n}$ là một ma trận các bí mật, và cho khóa công khai là $(A, B)$ với $B = SA + E \bmod q$, trong đó $E \in \mathbb{Z}^{\ell \times m}$ có các phần tử rút từ $\chi$. Để mã hóa $\mu \in \{0, 1\}^\ell$, rút $x \in \{0, 1\}^m$ và gửi $u = A x^{\mathsf T}$ và $v = B x^{\mathsf T} + \mu^{\mathsf T} \frac{q-1}{2}$.

1. Viết phép giải mã, và chứng minh rằng phép giải mã trả về $\mu$ khi mỗi hàng của $E$ thỏa mãn điều kiện của @prop:latw-regev-correct.
2. Cố định hai thông điệp $\mu_0 \ne \mu_1$. Chứng minh một cận giống @thm:latw-regev-secure cho hai thông điệp này, với $2\ell$ thuật toán cho dạng quyết định của LWE, mỗi thuật toán ứng với một hàng của $B$ và một thông điệp, và với số hạng phần dư ứng với $\lvert Y \rvert = q^{n + \ell}$.
3. Cho $n = 4$, $q = 521$ và $\ell = 4$. Tìm $m$ nhỏ nhất để số hạng phần dư không vượt quá $2^{-20}$, và kiểm tra rằng lược đồ vẫn luôn giải mã đúng với các lỗi trong $\{-1, 0, 1\}$.
4. So sánh độ dài của khóa và của một bản mã với $\ell$ bản sao của lược đồ của @def:latw-regev.
:::

::: exercise exr:latw-search-decision {level=3}
1. Trong @thm:latw-search-decision, cho $n = 4$, $q = 97$, $m = 20$, $\varepsilon = 0.1$ và $\delta = 0.01$. Tính $N$, số lần chạy $\mathcal{D}$ và số mẫu.
2. Chứng minh cộng một $t$ mới, phân phối đều, vào bí mật trong mỗi lô. Hãy đưa ra một bộ phân biệt mà với nó chứng minh thất bại nếu không có $t$.
3. Cho $q = 16$. Bước nào của chứng minh thất bại, và với những phỏng đoán $g$ nào?
:::

::: exercise exr:latw-ajtai {level=4 source=ajtai1996}
Hãy điền đầy đủ kế hoạch của @thm:latw-ajtai được nêu sau định lý. Cho $L$ có cơ sở $B$ và cho $S$ là một tập gồm $n$ vectơ độc lập của $L$, tất cả có độ dài không vượt quá $\ell$. Rút $v_1, \ldots, v_m$ từ $D_{L, s}$, và cho $a_i = v_i B^{-1} \bmod q$ là các cột của $A$.

1. Chỉ ra rằng một nghiệm $z$ của SIS với $A$ cho vectơ $w = \frac1q \sum_i z_i v_i$ của $L$, với $\lvert w \rvert \le \beta \sqrt m \max_i \lvert v_i \rvert / q$.
2. Chỉ ra rằng $A$ cách phân phối đều không quá $m \varepsilon/(1 - \varepsilon)$ khi $s \ge q\, \eta_\varepsilon(L)$.
3. Thừa nhận rằng $S$ cho phép lấy mẫu từ $D_{L, s}$ với mọi $s \ge \ell \sqrt{\ln n}$, và rằng các mẫu có độ dài không vượt quá $s \sqrt n$, trừ một khả năng có xác suất không đáng kể. Với những $q$ nào thì $\lvert w \rvert \le \ell/2$?
4. Giải thích vì sao các bước chỉ dừng lại khi $\ell$ không vượt quá $\beta \cdot \mathrm{poly}(n)\, \lambda_n(L)$, bằng @eq:latw-smoothing-upper. Ta còn phải chứng minh điều gì để các vectơ mới $w$ sinh ra $\mathbb{R}^n$?
:::

::: exercise exr:latw-peikert {level=4 source=peikert2009}
Bài tập này trình bày chi tiết phép thử của @sec:latw-worst-case. Cho $M$ là một dàn có hạng đầy đủ trong $\mathbb{R}^n$, và cho $\mathcal{O}$ giải $\mathrm{BDD}_d$ trên $M$.

1. Cho $P$ là ô của một cơ sở của $M$. Chỉ ra rằng $\mathcal{O}'(x) = \mathcal{O}(x \bmod P) + (x - x \bmod P)$ cũng giải $\mathrm{BDD}_d$, và rằng $\mathcal{O}'(x + u) = \mathcal{O}'(x) + u$ với mọi $u \in M$.
2. Phép thử rút $z$ theo phân phối đều từ hình cầu bán kính $d$ tâm $0$, và chấp nhận nếu $\mathcal{O}'(z) = 0$. Chỉ ra rằng phép thử luôn chấp nhận khi $\lambda_1(M) > 2d$.
3. Cho $u \in M$ khác $0$. Chỉ ra rằng các phân phối đều trên các hình cầu bán kính $d$ tâm $0$ và tâm $-u$ có khoảng cách biến phân toàn phần không vượt quá $n \lvert u \rvert/(2d)$. Hãy dùng hình cầu bán kính $d - \lvert u \rvert/2$ tâm $-u/2$.
4. Chỉ ra rằng phép thử chấp nhận với xác suất không vượt quá $\frac12 + \frac{n \lvert u \rvert}{4d}$. Kết luận rằng phép thử phân biệt được trường hợp $\lambda_1(M) \le d/n$ với trường hợp $\lambda_1(M) > 2d$.
5. Giải thích bằng lời vì sao, khi kết hợp với @prop:latw-bdd-lwe cho $L = M^*$, phép thử cần một môđun $q$ vào khoảng $2^{n/2}$.
:::

::: exercise exr:latw-nonce-compute {level=2 compute=true}
Hãy lập trình @alg:latw-nonce-attack, hoặc dùng gói Go của chương. Dùng đường cong của @ex:latw-nonce.

1. Với các số dùng một lần nhỏ hơn $K = 256$, chạy $200$ lần thử với mỗi $m$ từ $4$ đến $10$, và so sánh tỉ lệ thành công của bạn với bảng của @ex:latw-nonce.
2. Làm lại với $K = 128$ (biết ba bit) và với $K = 512$ (biết một bit). Mỗi trường hợp cần bao nhiêu chữ ký để có tỉ lệ thành công ít nhất $95$ phần trăm?
3. So sánh các con số của bạn với số đếm các vectơ ngắn sai $1020\, (K/1021)^m$, và giải thích kết quả với $K = 512$.
:::

::: exercise exr:latw-lean {level=2 lean=true}
Chứng minh trong Lean rằng một tập lồi đối xứng trong mặt phẳng có diện tích lớn hơn $44 = 4 \det L$ chứa một điểm khác không của dàn xuyên suốt. Đưa dàn xuyên suốt về $\mathbb{Z}^2$ bằng ánh xạ tuyến tính $(x, y) \mapsto (x, (y - 3x)/11)$, ánh xạ này chia các diện tích cho $11$, và dùng dạng của định lý Minkowski trong Mathlib, `exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`.

```lean
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
import Mathlib.Algebra.Module.ZLattice.Basic

open MeasureTheory in
example (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 44 < volume C) :
    ∃ p : Fin 2 → ℤ, p ≠ 0 ∧ (11 : ℤ) ∣ p 1 - 3 * p 0 ∧
      (fun i => (p i : ℝ)) ∈ C := by
  sorry
```
:::
