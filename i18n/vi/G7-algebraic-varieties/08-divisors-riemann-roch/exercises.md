---
title: "Bài tập"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/exercises.md
source_hash: "69aba3ed"
translator: agent
reviewed_by: ""
---

::: exercise exr:cdiv-line-function {level=1}
Cho $f = (t^2 - 1)/t^3$ trên $\mathbb{P}^1$.

1. Tìm $\operatorname{div} f$ nếu $\operatorname{char} k \ne 2$, và nếu $\operatorname{char} k = 2$.
2. Những hàm $g \in k(t)$ nào có ước $2\operatorname{div} f + [0] - [\infty]$?
:::

::: exercise exr:cdiv-line-spaces {level=1}
Cho $D$ là một ước trên $\mathbb{P}^1$. Tìm một cơ sở của $L(D)$, và chứng tỏ rằng $l(D) = \max(0, \deg D + 1)$. Không dùng định lý nào về giống.
:::

::: exercise exr:cdiv-quintic {level=1}
Cho $C$ là một đường cong phẳng trơn bậc $5$, và cho $H$ là một thiết diện đường thẳng. Theo @thm:cdiv-plane-genus giống bằng $6$, và $2H$ là một ước chính tắc.

1. Tìm $l(mH)$ với mọi $m \in \mathbb{Z}$, bằng cách đếm các dạng và bằng định lý Riemann-Roch.
2. Với mỗi $p \in C$ hãy tìm một hàm trên $C$ có bậc $4$ từ hai đường thẳng đi qua $p$.
:::

::: exercise exr:cdiv-line-differentials {level=1}
Cho $t$ là tọa độ của $\mathbb{P}^1$, trong đặc số bất kỳ.

1. Tìm ước của $dt$. Chứng tỏ rằng mọi vi phân hữu tỉ khác không trên $\mathbb{P}^1$ đều có một cực điểm.
2. Tìm mọi vi phân hữu tỉ có nhiều nhất các cực điểm đơn tại $0$, $1$ và $\infty$ và không có cực điểm nào khác.
:::

::: exercise exr:cdiv-inequivalent {level=2}
Cho $C$ là một đường cong xạ ảnh trơn có giống $g \ge 1$. Theo @cor:cdiv-one-pole hai điểm khác nhau của $C$ không bao giờ tương đương tuyến tính. Nhưng các tổng và các bội của điểm có thể tương đương.

1. Cho $p, q, r$ là ba điểm khác nhau của $C$ với $p + q \sim 2r$. Chứng tỏ rằng $k(C)$ là một mở rộng bậc $2$ của một trường $k(f)$, và $r$ là một điểm phân nhánh của $f$.
2. Cho $\operatorname{char} k = 0$, và cho $p \ne q$ là các điểm của $C$ với $np \sim nq$ với một $n \ge 1$ nào đó. Chọn $f$ với $\operatorname{div} f = np - nq$. Chứng tỏ rằng $n \ge 2$, và tổng các $e_s - 1$ lấy trên mọi điểm $s \ne p, q$ bằng $2g$ với cấu xạ $f$.
:::

::: exercise exr:cdiv-two-projections {level=2}
Cho $C$ là đường cong xạ ảnh $y^2 = x^3 - x$ với $\operatorname{char} k \ne 2$. Hàm $x$ là một cấu xạ $C \to \mathbb{P}^1$ bậc $2$ với bốn điểm rẽ nhánh $0, 1, -1, \infty$, như trong @ex:cdiv-double-covering.

1. Hàm $y$ cũng là một cấu xạ $C \to \mathbb{P}^1$. Tìm bậc, các điểm rẽ nhánh và mọi chỉ số phân nhánh của nó. Kết quả phụ thuộc vào việc $\operatorname{char} k = 3$ hay không.
2. Kiểm tra @eq:cdiv-hurwitz cho $y$ trong đặc số $0$. Công thức có đúng cho $y$ trong đặc số $3$ không?
:::

::: exercise exr:cdiv-bound {level=2}
Chứng minh @prop:cdiv-bound: nếu $\deg D \ge -1$ thì $l(D) \le \deg D + 1$, và $l(D)$ hữu hạn với mọi $D$. Sau đó chứng tỏ: nếu $l(D) = \deg D + 1$ đúng với một ước $D$ có $\deg D \ge 1$ thì $C \cong \mathbb{P}^1$.
:::

::: exercise exr:cdiv-third-point {level=2}
1. Cho $C$ là đường cong $y^2 = x^3 - x$, $\operatorname{char} k \ne 2$, và cho $q = (a, b)$ là một điểm của $C$ với $a \ne 0$. Tìm điểm thứ ba $r$ trên đường thẳng đi qua $p = (0, 0)$ và $q$. Với những $q$ nào thì $r = q$?
2. Cho $C$ là một đường bậc ba phẳng trơn bất kỳ. Cho $p, q \in C$, và cho $r$ là điểm thứ ba trên đường thẳng của chúng, hay trên tiếp tuyến nếu $p = q$. Chứng tỏ rằng $|p + q|$ gồm các ước $p' + q'$ sao cho $p' + q' + r$ là một thiết diện đường thẳng.
:::

::: exercise exr:cdiv-genus-two {level=2}
Cho $C$ là một đường cong giống $2$.

1. Chứng tỏ rằng $C$ có một cấu xạ bậc $2$ tới $\mathbb{P}^1$.
2. Chứng tỏ rằng cấu xạ này là duy nhất: nếu $f_1$ và $f_2$ là các hàm bậc $2$ trên $C$ thì $f_2 = (a + bf_1)/(c + df_1)$ với $a, b, c, d \in k$.
3. Nó có bao nhiêu điểm rẽ nhánh trong đặc số $0$?
:::

::: exercise exr:cdiv-embedding {level=3}
Chứng minh @prop:cdiv-embedding. *Gợi ý:* dùng các hàm trong $L(D - p)$ mà không nằm trong $L(D - p - q)$, và @lem:cdiv-closed-embedding.
:::

::: exercise exr:cdiv-genus-one-cubic {level=3}
Cho $C$ là một đường cong giống $1$ và $O \in C$. Chỉ dùng các số $l(nO)$ và các kết quả cho đến hết Mục 8.7.

1. Chứng tỏ rằng có các hàm $x$ và $y$ chỉ có cực điểm tại $O$, với các cấp $2$ và $3$, và thỏa mãn
$$ y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6 , \qquad a_i \in k . $$ {#eq:cdiv-weierstrass}
2. Chứng tỏ rằng $[1 : x : y]$ là một đẳng cấu từ $C$ lên đường bậc ba phẳng có phương trình này.
3. Cho $\operatorname{char} k \ne 2$. Chứng tỏ rằng $C$ đẳng cấu với bao đóng xạ ảnh của một đường cong $y^2 = h(x)$, trong đó $h$ có bậc $3$ và chỉ có nghiệm đơn.
:::

::: exercise exr:cdiv-cubic-classes {level=3}
Cho $C$ là một đường cong giống $1$ và $O \in C$.

1. Chứng tỏ rằng $p \mapsto [p - O]$ là một song ánh từ $C$ lên $\operatorname{Cl}^0(C)$. Vậy $C$ nhận cấu trúc của một nhóm abel với phần tử không là $O$.
2. Cho $C$ là một đường bậc ba phẳng trơn, và cho $3O$ là một thiết diện đường thẳng. Chứng tỏ rằng $p + q + r = 0$ trong nhóm này khi và chỉ khi ước $p + q + r$ là một thiết diện đường thẳng.
3. Cho $C$ là $y^2 = x^3 - x$ với $\operatorname{char} k \ne 2$ và $O = [0 : 1 : 0]$. Tìm $-p$ với $p = (a, b)$, và mọi $p$ với $p + p = 0$.
:::

::: exercise exr:cdiv-lueroth {level=3}
Cho $C$ và $C'$ là các đường cong xạ ảnh trơn có giống $g$ và $g'$.

1. Cho $g \ge 1$. Chứng tỏ rằng không có cấu xạ $C \to \mathbb{P}^1$ nào có bậc $1$, trong mọi đặc số.
2. Cho $\operatorname{char} k = 0$, và cho $C \to C'$ là một cấu xạ khác hằng. Chứng tỏ rằng $g \ge g'$. Vậy không có cấu xạ khác hằng nào từ $\mathbb{P}^1$ tới một đường cong có giống dương.
3. Cho $\operatorname{char} k = 0$, và cho $M$ là một trường với $k \subsetneq M \subseteq k(t)$. Chứng tỏ rằng $M = k(s)$ với một $s \in k(t)$ nào đó.
:::

::: exercise exr:cdiv-gaps {level=3}
Cho $C$ có giống $g$ và $p \in C$. Một số $n \ge 1$ là một *khoảng trống* tại $p$ nếu trên $C$ không có hàm nào có một cực điểm cấp $n$ tại $p$ và không có cực điểm nào khác.

1. Chứng tỏ rằng có đúng $g$ khoảng trống tại $p$, và mọi khoảng trống đều nhiều nhất là $2g - 1$.
2. Cho $C$ là một đường bậc bốn phẳng trơn, và giả sử tiếp tuyến tại $p$ cắt $C$ tại $p$ với bội $m \in \{ 2, 3, 4 \}$. Tìm các khoảng trống tại $p$ với mỗi $m$.
:::

::: exercise exr:cdiv-clifford {level=4 source=hartshorne1977}
Cho $K$ là một ước chính tắc trên một đường cong giống $g$. Cho $D$ là một ước với $l(D) \ge 1$ và $l(K - D) \ge 1$. Chứng minh cận Clifford $l(D) \le \frac{1}{2}\deg D + 1$.

1. Chứng tỏ rằng $([f], [f']) \mapsto [ff']$ là một cấu xạ từ $\mathbb{P}^r \times \mathbb{P}^s$ tới $\mathbb{P}^{g - 1}$, trong đó $r = l(D) - 1$ và $s = l(K - D) - 1$. Chứng tỏ rằng các thớ của nó hữu hạn.
2. Suy ra $l(D) + l(K - D) \le g + 1$, và chứng minh cận đã nêu.
3. Cho $\operatorname{char} k \ne 2$, và cho $C$ là mô hình trơn của $y^2 = h(x)$, trong đó $h$ có bậc $2m + 1 \ge 3$ và chỉ có nghiệm đơn. Chứng tỏ rằng cận trở thành đẳng thức với $D = 2jO$ khi $0 \le j \le m - 1$.
:::

::: exercise exr:cdiv-tate {level=4 source=tate1968}
Trong bài tập này bạn chứng minh định lý thặng dư trong mọi đặc số. Cho $V$ là một không gian vectơ trên $k(C)$ và $A \subseteq V$ là một không gian con trên $k$. Ta gọi $A$ là *ổn định* nếu $(fA + A)/A$ có số chiều hữu hạn trên $k$ với mọi $f \in k(C)$. Chọn một phép chiếu $k$-tuyến tính $\pi : V \to A$ và đặt $T_f(a) = \pi(fa)$ với $a \in A$. Một ánh xạ tuyến tính $X : A \to A$ có ảnh với số chiều hữu hạn thì có vết. Đó là vết của $X$ trên bất kỳ không gian con nào có số chiều hữu hạn và chứa ảnh.

1. Chứng tỏ rằng $[T_f, T_g] = T_fT_g - T_gT_f$ có ảnh với số chiều hữu hạn. Đặt $R_A(f, g) = \operatorname{Tr}[T_f, T_g]$, và chứng tỏ rằng nó không phụ thuộc vào $\pi$. Chứng tỏ rằng $R_A = R_{A'}$ với các $A \subseteq A'$ ổn định có $\dim_k A'/A < \infty$.
2. Cho $A$ và $B$ ổn định. Chứng tỏ rằng $A \cap B$ và $A + B$ ổn định, và $R_A + R_B = R_{A \cap B} + R_{A + B}$.
3. Cho $V = k(C)$, $A = \mathcal{O}_{C,p}$, và cho $t$ là một phần tử đơn trị hóa tại $p$. Chứng tỏ rằng $R_A(f, g)$ là hệ số của $t^{-1}$ trong chuỗi Laurent của $f \, dg/dt$. *Gợi ý:* trước hết xét $f = t^i$ và $g = t^j$.
4. Suy ra rằng thặng dư trong @def:cdiv-residue không phụ thuộc vào $t$ trong mọi đặc số.
5. Cho $V = \mathcal{R}$, $A = \mathcal{R}(0)$ và $B = k(C)$. Chứng minh $\sum_p\operatorname{Res}_p\omega = 0$ với mọi vi phân hữu tỉ $\omega$.
:::

::: exercise exr:cdiv-count-points {level=2 compute=true}
Cho $p > 3$ là một số nguyên tố. Với $a, b \in \mathbb{F}_p$, cho $n(a, b)$ là số các điểm của $y^2 = x^3 + ax + b$ có tọa độ trong $\mathbb{F}_p$, tính cả điểm $O$.

1. Viết một chương trình tìm $n(a, b)$ cho mọi đường bậc ba trơn có dạng này trên $\mathbb{F}_{13}$. Mỗi số xuất hiện bao nhiêu lần? Các số này cách $p + 1 = 14$ bao xa?
2. Chứng tỏ rằng có $p^2 - p$ cặp $(a, b)$ cho một đường bậc ba trơn.
3. Cho $c \in \mathbb{F}_p$ không là bình phương. Chứng tỏ rằng $n(a, b) + n(c^2a, c^3b) = 2p + 2$. Điều này nói lên gì về bảng và về giá trị trung bình?
:::

::: exercise exr:cdiv-lean {level=2 lean=true}
Cho $R$ là một vành định giá rời rạc với trường các thương $M$, và cho $t$ là một phần tử đơn trị hóa. Chứng minh rằng mọi $f \in M$ khác không là tích của một phần tử khả nghịch của $R$ với một lũy thừa $t^n$, trong đó $n \in \mathbb{Z}$. Sau đó chứng minh điều này bằng Lean. Trong Mathlib một phần tử đơn trị hóa là một phần tử bất khả quy, và `IsDiscreteValuationRing.eq_unit_mul_pow_irreducible` xét các phần tử của `R`.

```lean
import Mathlib.RingTheory.DiscreteValuationRing.Basic

example {R M : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
    [Field M] [Algebra R M] [IsFractionRing R M] {t : R} (ht : Irreducible t)
    {f : M} (hf : f ≠ 0) :
    ∃ (n : ℤ) (u : Rˣ), f = algebraMap R M u * algebraMap R M t ^ n := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao trên $y^2 = x^3 - x$ không có hàm nào chỉ có một cực điểm đơn duy nhất, mặc dù trên đường thẳng thì có.
- Thảo luận với nhóm của bạn: giống được định nghĩa ở đây như một độ hụt, như số điều kiện trên các phần chính, và như số chiều của một không gian vi phân. Bạn sẽ dùng cách nào trong ba cách để tính giống của một đường cong cho trước?
- Dạy lại ý chính bằng lời của bạn: vì sao một không gian hàm thứ hai, $L(K - D)$, xuất hiện trong công thức cho số chiều của $L(D)$?
- Dự án: lấy các đường cong $y^2 = x^5 + ax + b$ trên $\mathbb{F}_p$ với một vài số nguyên tố nhỏ và đếm các điểm của chúng như trong @exr:cdiv-count-points, tính cả điểm $O$. So với các đường bậc ba, khoảng cách tới $p + 1$ như thế nào?
