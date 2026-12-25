---
title: "Lời giải"
source: content/T8-diophantine-approximation/08-roth/solutions.md
source_hash: "3d2c47c2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drot-opening
1. Sai số là $\frac{29}{23} - \sqrt[3]2 = 9.485\cdot10^{-4}$, và $\log(1/(9.485\cdot10^{-4}))/\log23 = 2.22$ (giá trị chính xác hơn là $2.2199\ldots$). Ở đây $a_4 = 1$ và $q_3 = 23$, nên cận $2 + \log a_4/\log q_3$ là $2$. Số mũ lớn hơn một chút, vì sai số là $1/(tq_3^2)$ với $a_4 < t < a_4 + 2$, và $\log t$ không nhỏ so với $\log23$.
2. Đa thức tối tiểu nguyên bản của $\frac{\sqrt2}3$ là $9x^2 - 2$, nên $a = 9$. Khi đó $a\alpha = 3\sqrt2$, với đa thức tối tiểu $x^2 - 18$.
3. Có: chỉ có hữu hạn nghiệm. Nếu $q^{\varepsilon/2} \geq 10$, thì $10q^{-2-\varepsilon} \leq q^{-2-\varepsilon/2}$, và ta áp dụng định lý với $\frac\varepsilon2$. Với mỗi $q$ còn lại, có hữu hạn $p$.
:::

::: answer chk:drot-index
1. Giá trị tại $(1, 1, 1)$ là $0$, và $\partial_{(1,0,0)}$ cho $x_2x_3$ với giá trị $1$. Vậy chỉ số là $1$.
2. Ít nhất $\frac m2 - \frac1{d_1}$, theo quy tắc 3 của @prop:drot-index-rules.
3. Lấy $P = (x_1 - \beta_1)^{d_1}\cdots(x_m - \beta_m)^{d_m}$. Nó có một hệ số Taylor khác không duy nhất tại $\beta$, với trọng số $1 + \dots + 1 = m$.
:::

::: answer chk:drot-counting
1. Có $1 + 2 + 3 + 4 = 10$ điểm trong số $25$ điểm. Điều kiện là $\frac{i_1}4 + \frac{i_2}4 \leq \frac34 = 1 - 2\varepsilon$, nên $\varepsilon = \frac18$. Cận là $e^{-4/64}\cdot25 = e^{-1/16}\cdot25 \approx 23.5$.
2. Ta cần $m \geq 50\log6 = 89.58\ldots$, nên $m \geq 90$.
3. Nó thay tổng của các $e^{ty_i}$ bằng tổng của các $\cosh(ty_i)$. Các số hạng bậc lẻ triệt tiêu, và cận là bậc hai theo $t$ với $t$ nhỏ. Nếu không có bước này, số mũ sẽ có một số hạng bậc nhất theo $t$.
:::

::: answer chk:drot-polynomial
1. Từ $\alpha^3 = 2$, ta được $\alpha^4 = 2\alpha$ và $\alpha^5 = 2\alpha^2$. Hệ số lớn nhất là $2$. Vì $H(f) = 2$, cận của @eq:drot-powers là $3^4 = 81$ và $3^5 = 243$.
2. Với $\sqrt[3]2$, ta có $f = x^3 - 2$, $H(f) = 2$ và $c = 12$. Với $\frac{1+\sqrt5}2$, ta có $f = x^2 - x - 1$, $H(f) = 1$ và $c = 8$.
3. Cả hai nhân tử bằng không tại điểm này, và mỗi nhân tử có một đạo hàm cấp một khác không tại đó. Vậy mỗi nhân tử có chỉ số $\frac12$, và tích có chỉ số $1$ theo quy tắc 2. Tính trực tiếp: $(x - y)(xy - 2) = x^2y - xy^2 - 2x + 2y$, và $\partial_{(2,0)}$ cho $y$ với giá trị $\sqrt2 \neq 0$, có trọng số $\frac22 = 1$.
:::

::: answer chk:drot-small-value
1. Đa thức $f$ bất khả quy và có bậc $n \geq 2$, nên nó không có nghiệm hữu tỉ. Chứng minh nói rằng $q^nf(p/q)$ là một số nguyên khác không, nên $\lvert f(p/q)\rvert \geq q^{-n}$. Đây là cận dưới trong chứng minh của Liouville.
2. Ở đây $q_1^{d_1} = 10^{12}$ và $q_1^{(1+\eta)d_1} = 10^{14}$. Vậy $12 \leq 4d_2 \leq 14$ và $12 \leq 12d_3 \leq 14$. Nghiệm là $d_2 = 3$ và $d_3 = 1$.
3. Nó là $\frac12 - \frac1{12} - \frac13\bigl(\frac{13}{12}\bigr)^2 = \frac{180 - 169}{432} = \frac{11}{432}$.
:::

::: answer chk:drot-lemma
1. Lấy $J_1 = (0, 0)$, $J_2 = (1, 0)$ và $J_3 = (0, 1)$. Các hàng là $(1, x, x^2 + y)$, $(0, 1, 2x)$ và $(0, 0, 1)$, và định thức là $1$.
2. Ta có $P = (x_1 + 2) + (x_1 + 2)x_2$, nên $P_0 = P_1 = x_1 + 2$. Do đó $l = 1$, $\varphi_1 = x_1 + 2$ và $\psi_1 = 1 + x_2$.
3. Giả thiết 1 cho phép $\omega \leq 10^{-2}$. Với $\omega = \frac1{100}$, cận là $10\,\omega^{1/2} = 1$.
:::

::: answer chk:drot-proof
1. Ta cần $m > 144\log4 = 199.62\ldots$, nên $m = 200$ là lựa chọn nhỏ nhất.
2. Giả thiết 1 của @prop:drot-index-at-fractions cần $\lvert\alpha - p_h/q_h\rvert < q_h^{-2-\varepsilon}$ với mọi $h$. Một số nguyên không phải là mẫu số của một nghiệm thì không cho phân số nào như vậy.
3. Bước 5: cùng với bước 4, nó cần $m$ nghiệm, và mỗi nghiệm phải ở rất xa sau nghiệm trước.
:::

::: answer chk:drot-places
1. Định lý Roth là trường hợp $S = T = \emptyset$ và $\mu = \nu = 1$. Với các mẫu số $10^n$, lấy $S = \emptyset$, $T = \{2, 5\}$, $\mu = 1$ và $\nu = 0$. Số mũ là $1 + \varepsilon$.
2. Ta có $e^{-16.3} \approx 8.3\cdot10^{-8}$, và $\lVert(3/2)^{163}\rVert \approx 0.0045$ lớn hơn nhiều.
3. Với $c > 2$. Sai số của tổng riêng có mẫu số $q$ vào khoảng $q^{-c}$, và định lý Roth cần một số mũ lớn hơn $2$.
:::

::: answer chk:drot-beyond
1. Đó là $a_{35} = 534$. Ước lượng là $2 + \log534/\log q_{34} = 2.1627\ldots$.
2. Với một phân số hội tụ, $\lvert\alpha - p_n/q_n\rvert > 1/((a_{n+1} + 2)q_n^2)$. Nếu $a_{n+1} \leq (\log q_n)^3$, thì vế phải ít nhất là $1/(((\log q_n)^3 + 2)q_n^2)$. Vậy mọi $k > 3$ đều dùng được với mọi $n$ đủ lớn.
3. Liên phân số của nó không kết thúc: mỗi $a_{n+1} = \lfloor q_n^{1/10}\rfloor$ ít nhất là $1$.
:::

## Bài tập

::: solution exr:drot-quadratic
Gọi $f = ax^2 + bx + e \in \mathbb{Z}[x]$ là đa thức tối tiểu nguyên bản của $\alpha$ với $a \geq 1$, và gọi $\alpha'$ là nghiệm kia. Cho $p/q$ là một phân số với $q \geq 1$.

Nếu $\lvert\alpha - p/q\rvert \geq 1$, thì $\lvert\alpha - p/q\rvert \geq 1/q^2$. Nếu không, $\lvert p/q - \alpha'\rvert < 1 + \lvert\alpha - \alpha'\rvert$. Số $q^2f(p/q) = ap^2 + bpq + eq^2$ là một số nguyên, và nó khác $0$, vì $f$ không có nghiệm hữu tỉ. Do đó
$$ \frac1{q^2} \leq \Bigl\lvert f\Bigl(\frac pq\Bigr)\Bigr\rvert = a\,\Bigl\lvert\frac pq - \alpha\Bigr\rvert\,\Bigl\lvert\frac pq - \alpha'\Bigr\rvert \leq a\,(1 + \lvert\alpha - \alpha'\rvert)\,\Bigl\lvert\frac pq - \alpha\Bigr\rvert . $$
Trong cả hai trường hợp, $\lvert\alpha - p/q\rvert > c/q^2$ với $c = \frac1{2a(1 + \lvert\alpha - \alpha'\rvert)}$.

Bây giờ cho $p/q$ thỏa mãn @eq:drot-roth. Khi đó $c/q^2 < q^{-2-\varepsilon}$, nên $q^\varepsilon < 1/c$ và $q < c^{-1/\varepsilon}$. Với mỗi $q$ trong số hữu hạn này, có hữu hạn $p$. Cận này của $q$ là hữu hiệu.
:::

::: solution exr:drot-index-example
Với $u = x - 1$ và $v = y - 1$, đa thức là đơn thức duy nhất $u^2v$. Vậy hệ số Taylor khác không duy nhất tại $(1, 1)$ ứng với $J = (2, 1)$, và chỉ số là $\frac2{d_1} + \frac1{d_2}$. Nó bằng $1 + 1 = 2$ với $d = (2, 1)$, bằng $2 + 1 = 3$ với $d = (1, 1)$ và bằng $\frac23 + \frac13 = 1$ với $d = (3, 3)$.
:::

::: solution exr:drot-three-power
Với $K \geq 0$, đặt $q_K = 2^{3^K}$ và $p_K = \sum_{k\leq K}2^{3^K - 3^k}$. Khi đó
$$ q_K^{-3} = 2^{-3^{K+1}} < \xi - \frac{p_K}{q_K} = \sum_{k>K}2^{-3^k} < 2\cdot2^{-3^{K+1}} = 2q_K^{-3} . $$

*Siêu việt.* Các chữ số nhị phân của $\xi$ là số một ở đúng các vị trí $3^k$, và khoảng cách giữa chúng tăng dần. Vậy khai triển không tuần hoàn từ bất kỳ chỗ nào trở đi, và $\xi$ vô tỉ. Với $q_K \geq 4$, ta có $2q_K^{-3} \leq q_K^{-5/2}$. Vậy vô hạn phân số khác nhau $p_K/q_K$ thỏa mãn @eq:drot-roth với $\varepsilon = \frac12$. Theo @thm:drot-roth, số $\xi$ không phải là số đại số.

*Không phải là số Liouville.* Cho $r/s$ là một phân số với $s \geq 2$. Ta chứng tỏ rằng $\lvert\xi - r/s\rvert \geq \frac1{16s^3}$. Gọi $K \geq 0$ là số nguyên nhỏ nhất với $q_K^2 \geq 4s$. Vì $q_0^2 = 4 < 4s$, ta có $K \geq 1$, và $q_{K-1}^2 < 4s$. Vậy $q_K = q_{K-1}^3 < (4s)^{3/2} = 8s^{3/2}$.

Nếu $r/s \neq p_K/q_K$, thì $\lvert r/s - p_K/q_K\rvert \geq 1/(sq_K)$, và $2q_K^{-3} \leq \frac1{2sq_K}$ theo cách chọn $K$. Vậy
$$ \Bigl\lvert\xi - \frac rs\Bigr\rvert \geq \frac1{sq_K} - \frac2{q_K^3} \geq \frac1{2sq_K} > \frac1{16s^{5/2}} . $$
Nếu $r/s = p_K/q_K$, ta dùng sự kiện $p_K$ lẻ, vì chỉ số hạng cuối $2^0$ của nó là lẻ. Vậy $p_K/q_K$ là phân số tối giản, $s \geq q_K$, và $\lvert\xi - r/s\rvert > q_K^{-3} \geq s^{-3}$.

Theo định nghĩa của số Liouville, với mỗi $n$ sẽ có một phân số với $s \geq 2$ và $\lvert\xi - r/s\rvert < s^{-n}$. Với $n = 7$, điều này sẽ cho $s^4 < 16$, và điều đó sai với $s \geq 2$. Vậy $\xi$ không phải là một số Liouville, và định lý Liouville không chứng tỏ được rằng nó siêu việt.
:::

::: solution exr:drot-epsilon-zero
Với $\varepsilon = 0$, bất đẳng thức là $\lvert\alpha - p/q\rvert < 1/q^2$. Theo @prop:cfr-dirichlet, mọi số vô tỉ đều có vô hạn phân số với tính chất này. Vậy định lý với $\varepsilon = 0$ là sai với mọi số vô tỉ đại số $\alpha$.
:::

::: solution exr:drot-thue-equation
Đặt $\beta = \sqrt[4]2$. Đa thức $x^4 - 2$ bất khả quy theo tiêu chuẩn Eisenstein với số nguyên tố $2$, nên $\beta$ là một số đại số bậc $4$.

Nếu $y = 0$, thì $x^4 = x$, nên $x = 0$ hoặc $x = 1$. Bây giờ cho $(x, y)$ là một nghiệm với $y \neq 0$, và đặt $q = \lvert y\rvert$ và $t = x/y$.

*Trước hết, $\lvert x\rvert < 2q$.* Nếu $\lvert x\rvert \geq 2q$, thì $2y^4 \leq \frac18x^4$ và $\lvert y\rvert \leq \frac12\lvert x\rvert$. Vậy $\frac78x^4 \leq \lvert x + y\rvert \leq \frac32\lvert x\rvert$, và $\lvert x\rvert^3 \leq \frac{12}7$. Điều này cho $\lvert x\rvert \leq 1$, trái với $\lvert x\rvert \geq 2$.

*Tiếp theo, $t$ gần $\beta$ hoặc $-\beta$.* Chia cho $y^4$, ta được $\lvert t^4 - 2\rvert = \lvert x + y\rvert/q^4 < 3/q^3$. Ta có $t^4 - 2 = (t^2 + \sqrt2)(t - \beta)(t + \beta)$. Nhân tử thứ nhất ít nhất là $\sqrt2$, và số lớn hơn trong hai số $\lvert t - \beta\rvert$ và $\lvert t + \beta\rvert$ ít nhất là $\beta$. Vậy số nhỏ hơn nhỏ hơn $\frac3{\sqrt2\,\beta\,q^3} < \frac2{q^3}$. Do đó một trong các phân số $x/y$ và $-x/y$, viết là $p/q$, thỏa mãn
$$ \Bigl\lvert\beta - \frac pq\Bigr\rvert < \frac2{q^3} \leq \frac1{q^{5/2}} \qquad\text{với } q \geq 4 . $$
Theo @thm:drot-roth với $\varepsilon = \frac12$, chỉ có hữu hạn cặp $(p, q)$ với $q \geq 4$ thỏa mãn điều này, và mỗi cặp đến từ hữu hạn $(x, y)$. Với $q < 4$, ta có $\lvert x\rvert < 2q$, nên cũng chỉ có hữu hạn nghiệm loại này.

Chứng minh không cho cận nào cho $\lvert y\rvert$. Một phép tìm kiếm với $\lvert x\rvert, \lvert y\rvert \leq 400$ chỉ thấy $(0, 0)$ và $(1, 0)$.
:::

::: solution exr:drot-almost-all
Định lý Khinchin nói rằng: cho $\psi$ là một hàm dương không tăng trên các số nguyên dương. Nếu $\sum\psi(q)$ phân kỳ, thì với hầu mọi $\alpha$, $\lvert\alpha - p/q\rvert < \psi(q)/q$ có vô hạn nghiệm. Nếu tổng này hội tụ, thì với hầu mọi $\alpha$, chỉ có hữu hạn nghiệm.

Trước hết, lấy $\psi(q) = \frac1{q\log q}$ với $q \geq 2$ và $\psi(1) = \psi(2)$. Hàm này không tăng, và $\sum\psi(q)$ phân kỳ theo tiêu chuẩn tích phân, vì $\int\frac{dt}{t\log t} = \log\log t$. Vậy với hầu mọi $\alpha$, vô hạn cặp $(p, q)$ thỏa mãn $\lvert\alpha - p/q\rvert < 1/(q^2\log q)$. Nếu $\alpha$ vô tỉ, thì chỉ có hữu hạn cặp cho cùng một phân số, vì vế phải dần đến $0$. Vậy có vô hạn phân số thỏa mãn bất đẳng thức này.

Bây giờ lấy $\psi(q) = \frac1{q(\log q)^{1+\varepsilon}}$ với $q \geq 2$ và $\psi(1) = \psi(2)$. Chuỗi hội tụ, vì $\int\frac{dt}{t(\log t)^{1+\varepsilon}} = -\frac1{\varepsilon(\log t)^\varepsilon}$ bị chặn với $t \geq 2$. Vậy với hầu mọi $\alpha$, chỉ có hữu hạn nghiệm. Với hợp trên mọi $\varepsilon > 0$, lấy $\varepsilon = 1, \frac12, \frac13, \dots$: hợp đếm được của các tập có độ đo $0$ có độ đo $0$.
:::

::: solution exr:drot-count-one
Đặt $x = (\frac12 - \varepsilon)d \geq 0$. Các số nguyên $i$ với $0 \leq i \leq x$ là $0, 1, \dots, \lfloor x\rfloor$, nên có $\lfloor x\rfloor + 1 \leq x + 1$ số như vậy. Ta khẳng định rằng $x + 1 \leq (1 - 2\varepsilon^2)(d + 1)$. Hiệu của hai vế là
$$ (1 - 2\varepsilon^2)(d + 1) - \Bigl(\frac12 - \varepsilon\Bigr)d - 1 = d\Bigl(\frac12 + \varepsilon - 2\varepsilon^2\Bigr) - 2\varepsilon^2 . $$
Biểu thức trong ngoặc là $\frac12 + \varepsilon(1 - 2\varepsilon) \geq 0$, và $d \geq 1$. Vậy hiệu này ít nhất là $\frac12 + \varepsilon - 4\varepsilon^2 = \frac12(1 - 2\varepsilon)(1 + 4\varepsilon) \geq 0$. Dùng $1 - u \leq e^{-u}$ với $u = 2\varepsilon^2$, ta thấy số các số nguyên đó không quá $e^{-2\varepsilon^2}(d + 1)$.

Chứng minh Lean theo cùng các bước. Tập được lọc là một tập con của tập các số nhỏ hơn $\lfloor x\rfloor + 1$.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp

example (d : ℕ) (hd : 1 ≤ d) (ε : ℝ) (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2) :
    (((Finset.range (d + 1)).filter (fun i : ℕ => (i : ℝ) ≤ (1 / 2 - ε) * d)).card : ℝ)
      ≤ Real.exp (-2 * ε ^ 2) * (d + 1) := by
  have hd' : (1 : ℝ) ≤ d := by exact_mod_cast hd
  have hx : 0 ≤ (1 / 2 - ε) * (d : ℝ) :=
    mul_nonneg (by linarith) (by linarith)
  have hsub : (Finset.range (d + 1)).filter (fun i : ℕ => (i : ℝ) ≤ (1 / 2 - ε) * d)
      ⊆ Finset.range (⌊(1 / 2 - ε) * (d : ℝ)⌋₊ + 1) := by
    intro i hi
    have h := (Finset.mem_filter.mp hi).2
    exact Finset.mem_range.mpr (Nat.lt_succ_of_le (Nat.le_floor h))
  have hcard := Finset.card_le_card hsub
  rw [Finset.card_range] at hcard
  have hcard' : (((Finset.range (d + 1)).filter
      (fun i : ℕ => (i : ℝ) ≤ (1 / 2 - ε) * d)).card : ℝ)
      ≤ (⌊(1 / 2 - ε) * (d : ℝ)⌋₊ : ℝ) + 1 := by exact_mod_cast hcard
  have hfloor := Nat.floor_le hx
  have hexp := Real.add_one_le_exp (-2 * ε ^ 2)
  have hb : 0 ≤ 1 / 2 + ε - 2 * ε ^ 2 := by nlinarith
  have hc : 0 ≤ 1 / 2 + ε - 4 * ε ^ 2 := by nlinarith
  have hkey : (1 / 2 - ε) * (d : ℝ) + 1 ≤ (-2 * ε ^ 2 + 1) * (d + 1) := by
    nlinarith [mul_nonneg hb (sub_nonneg.mpr hd')]
  have hmul := mul_le_mul_of_nonneg_right hexp (by linarith : (0 : ℝ) ≤ (d : ℝ) + 1)
  linarith
```
:::

::: solution exr:drot-chebyshev
Đặt $w(I) = \sum_hi_h/d_h$ và $u_h(I) = i_h/d_h - \frac12$, nên $w - \frac m2 = \sum_hu_h$. Ta chặn $\sum_{I\in B}(w(I) - \frac m2)^2$. Với $h \neq h'$, tổng của $u_hu_{h'}$ trên hộp chứa thừa số $\sum_{i=0}^{d_h}(\frac i{d_h} - \frac12) = 0$. Vậy chỉ còn lại các bình phương. Với $d = d_h$,
$$ \frac1{d+1}\sum_{i=0}^d\Bigl(\frac id - \frac12\Bigr)^2 = \frac{2d + 1}{6d} - \frac14 = \frac{d + 2}{12d} \leq \frac14 . $$
Do đó $\sum_{I\in B}(w(I) - \frac m2)^2 \leq \frac m4N$. Mỗi điểm với $w(I) \leq \frac m2 - \varepsilon m$ đóng góp ít nhất $\varepsilon^2m^2$ vào tổng này. Vậy có không quá $\frac{m}{4\varepsilon^2m^2}N = \frac N{4\varepsilon^2m}$ điểm như vậy.

Điều này đủ cho định lý Roth. Bổ đề chỉ được dùng trong @prop:drot-polynomial, ở đó số phương trình $M$ phải không quá $\frac N2$. Bây giờ $M \leq \frac{nN}{4\varepsilon^2m}$, và số này không quá $\frac N2$ nếu $m \geq \frac n{2\varepsilon^2}$. Điều kiện này thay cho @eq:drot-m. Phần còn lại của chứng minh chỉ dùng việc $m$ được cố định từ $\varepsilon$ và $\alpha$ trước các phân số. Với $n$ lớn, $m$ này lớn hơn giá trị có $\log(2n)$, nên các hằng số của bổ đề Roth kém hơn.
:::

::: solution exr:drot-expansion
Viết $P = \sum_Ip_Ix^I$ trên hộp. Theo @eq:drot-divided-monomial,
$$ \partial_JP(r) = \sum_{I\geq J}p_I\binom IJ\prod_h\Bigl(\frac{p_h}{q_h}\Bigr)^{i_h - j_h} . $$
Vì $0 \leq i_h - j_h \leq d_h$, mỗi tích trở thành một số nguyên sau khi nhân với $q_1^{d_1}\cdots q_m^{d_m}$. Vậy $q_1^{d_1}\cdots q_m^{d_m}\partial_JP(r)$ là một số nguyên.

Với cận, ta có $\lvert r_h\rvert^{i_h-j_h} \leq \max(1, \lvert r_h\rvert)^{d_h}$ và $\lvert p_I\rvert \leq H(P)$. Vậy $\lvert\partial_JP(r)\rvert$ không quá $H(P)\prod_h\max(1, \lvert r_h\rvert)^{d_h}$ nhân với
$$ \sum_{I\in B}\binom IJ = \prod_{h=1}^m\,\sum_{i=0}^{d_h}\binom i{j_h} = \prod_{h=1}^m\binom{d_h+1}{j_h+1} \leq 2^{d_1+\dots+d_m} . $$
Đẳng thức thứ hai là tổng dọc theo một đường chéo của tam giác Pascal. Bất đẳng thức đúng vì $\binom{d+1}{j+1} = \binom dj + \binom d{j+1}$ là tổng của hai phần tử khác nhau của hàng $d$, mà tổng của cả hàng là $2^d$.

Cận này tốt hơn cận $2^D\cdot2^DH(P)$ mà chứng minh của @prop:drot-index-at-fractions dùng, nhưng sự khác nhau đó không quan trọng ở đấy.
:::

::: solution exr:drot-derivative-index
Với $P = x^2 + y$ và $d = (2, 2)$, trọng số của hai hạng tử là $1$ và $\frac12$, nên $\operatorname{ind}P = \frac12$. Cho $J = (1, 0)$. Khi đó $\partial_JP = 2x$ có chỉ số $\frac12$, nhưng quy tắc 3 chỉ cho $\frac12 - \frac12 = 0$. Đạo hàm đã làm mất hạng tử $y$ có trọng số nhỏ nhất.

Với một biến, cho $P = (x - \beta)^kR$ với $R(\beta) \neq 0$ và $k \geq j$. Vậy $P = \sum_{i\geq k}a_i(x - \beta)^i$ với $a_k \neq 0$, và
$$ \partial_jP = \sum_{i\geq k}\binom ija_i(x - \beta)^{i-j} . $$
Hệ số của hạng tử thấp nhất là $\binom kja_k$. Nó khác $0$, vì $k \geq j$ và đặc số là $0$. Vậy chỉ số là $\frac{k-j}d = \operatorname{ind}P - \frac jd$.
:::

::: solution exr:drot-wronskian-three
Lấy $J_1 = (0, 0)$, $J_2 = (1, 0)$ và $J_3 = (0, 1)$. Với $x$, $y$ và $xy$, các hàng là $(x, y, xy)$, $(1, 0, y)$ và $(0, 1, x)$, và
$$ \det = x(0\cdot x - y\cdot1) - y(1\cdot x - y\cdot0) + xy(1\cdot1 - 0\cdot0) = -xy - xy + xy = -xy \neq 0 . $$
Với bộ ba thứ hai, $(x + y) + (x - y) - 2x = 0$, nên các đa thức phụ thuộc tuyến tính trên $\mathbb{Q}$. Theo phần đầu của chứng minh của @lem:drot-wronskian, mọi định thức Wronski suy rộng đều là $0$.
:::

::: solution exr:drot-char-p
Cho $K$ có đặc số $p$, và lấy $k = 1$, $\varphi_1 = 1$ và $\varphi_2 = x^p$. Chúng độc lập tuyến tính trên $K$. Một định thức Wronski suy rộng có $J_1 = 0$ và $J_2 \in \{0, 1\}$. Với $J_2 = 0$, hai hàng bằng nhau, nên định thức là $0$. Với $J_2 = 1$, hàng thứ hai là $(0, px^{p-1}) = (0, 0)$, và định thức cũng là $0$. Vậy mọi định thức Wronski suy rộng đều là $0$, mặc dù các đa thức độc lập.

Chứng minh hỏng ở bước 1. Dãy không tăng từ $W_0$ đến $W_1$, nhưng nó lại tăng ở $W_p$, vì $\partial^{(p)}x^p = 1$. Ở đó, thừa số $j'_h + 1 = p$ bằng $0$ trong $K$.
:::

::: solution exr:drot-lemma-one
Đa thức $qx - p$ là nguyên bản, vì $\gcd(p, q) = 1$. Theo bổ đề Gauss (@thm:pring-gauss-lemma), lũy thừa $(qx - p)^k$ của nó là nguyên bản. Vậy lũy thừa này là ước của $P$ trong $\mathbb{Z}[x]$ (@lem:pring-divides-primitive), và $P = (qx - p)^kR$ với $R \in \mathbb{Z}[x]$, $R \neq 0$. Hệ số cao nhất của $P$ là $q^k$ nhân với hệ số cao nhất của $R$. Vậy $q^k \leq H(P)$.

Đây là bổ đề Roth với $m = 1$. Cho $P$ có bậc không quá $d_1$, $H(P) \leq q_1^{\omega d_1}$ và một không điểm cấp $k$ tại $p_1/q_1$ với $q_1 > 1$. Khi đó $q_1^k \leq q_1^{\omega d_1}$, nên $k \leq \omega d_1$, và chỉ số $k/d_1$ không quá $\omega$.

Bây giờ cho $P = (qx - p)^k$ với $0 \leq p \leq q$. Hệ số của $x^i$ có giá trị tuyệt đối $\binom kiq^ip^{k-i}$. Tổng của các số này là $(q + p)^k \leq (2q)^k$, nên $H(P) \leq (2q)^k$, và $i = k$ cho $H(P) \geq q^k$.
:::

::: solution exr:drot-ten-power
Đặt $n_k = \lfloor2.5^k\rfloor$ và $\xi = \sum_{k\geq1}10^{-n_k}$. Các số $n_k$ tăng ngặt, và $n_{k+1} - n_k \to \infty$. Các chữ số thập phân của $\xi$ là số một ở các vị trí $n_k$ và là số không ở các vị trí khác. Vậy chúng không tuần hoàn từ bất kỳ chỗ nào trở đi, và $\xi$ vô tỉ.

Đặt $q = 10^{n_K}$ và $p = q\sum_{k\leq K}10^{-n_k}$. Khi đó $n_{K+1} > 2.5^{K+1} - 1 \geq 2.5\,n_K - 1$, và
$$ 0 < \xi - \frac pq < 2\cdot10^{-n_{K+1}} < 20\,q^{-5/2} \leq q^{-9/4} \qquad\text{khi } q^{1/4} \geq 20 . $$
Đây là vô hạn phân số khác nhau. Vậy $\xi$ là siêu việt theo @thm:drot-roth với $\varepsilon = \frac14$.

Với $1.5$ thay cho $2.5$, sai số ít nhất là $10^{-n_{K+1}} \geq 10^{-1.5(n_K+1)} = 10^{-1.5}q^{-1.5}$. Với $q$ lớn, số này lớn hơn $q^{-2}$, nên các phân số này không thỏa mãn @eq:drot-roth. Tuy vậy, tổng này vẫn là siêu việt, theo định lý Ridout với $T = \{2, 5\}$, như trong chứng minh của @cor:drot-lacunary.
:::

::: solution exr:drot-tower
Đặt $\delta = \varepsilon/4$. Theo @thm:dcfr-exponent và $\mu(\alpha) = 2$, ta có $a_{n+1} \leq q_n^\delta$ với mọi $n$ đủ lớn. Vì $q_{n-1} \leq q_n$ và $q_n^\delta \geq 1$,
$$ q_{n+1} = a_{n+1}q_n + q_{n-1} \leq (a_{n+1} + 1)q_n \leq 2q_n^{1+\delta} \leq q_n^{1+2\delta} \qquad\text{khi } q_n^\delta \geq 2 . $$
Cho điều này đúng với mọi $n \geq n_0$, với $q_{n_0} > e$. Bằng quy nạp, $\log q_n \leq (1 + 2\delta)^{n-n_0}\log q_{n_0}$. Do đó
$$ \log\log q_n \leq (n - n_0)\log(1 + 2\delta) + \log\log q_{n_0} \leq 2\delta n + \log\log q_{n_0} . $$
Vì $2\delta = \frac\varepsilon2$, vế phải không quá $\varepsilon n$ với $n \geq \frac2\varepsilon\log\log q_{n_0}$.
:::

::: solution exr:drot-decreasing-degrees
Cho $0 < \omega < \frac1{100}$, cho $p/q$ là một phân số tối giản với $q \geq 64^{1/\omega}$, và cho $p_1/q_1 = p_2/q_2 = p/q$. Đặt $d_1 = d_2 = d$ và $P = (x_1 - x_2)^d$. Ta kiểm tra các giả thiết của @thm:drot-roth-lemma với $m = 2$.

- Giả thiết 1 là $0 < \omega \leq 10^{-2}$, và nó đúng.
- Giả thiết 3 đúng: $q_2^{d_2} = q_1^{d_1}$ và $q^\omega \geq 64$.
- Giả thiết 4 đúng: $H(P) = \max_i\binom di \leq 2^d \leq 64^d \leq q^{\omega d}$.

Giả thiết 2 sai, vì $d_2 = d_1 > \omega d_1$. Với $u = x_1 - \frac pq$ và $v = x_2 - \frac pq$, ta có $P = (u - v)^d$. Mọi hạng tử $u^iv^{d-i}$ có trọng số $\frac id + \frac{d-i}d = 1$. Vậy chỉ số của $P$ tại $(\frac pq, \frac pq)$ là $1$. Nhưng kết luận của bổ đề sẽ là $\operatorname{ind}P \leq 10\sqrt\omega < 1$. Vậy bổ đề sai nếu không có giả thiết 2.
:::

::: hint exr:drot-window
Với hai nghiệm $q < q'$, dùng @lem:dsie-gap với $\tau = 2 + \varepsilon$.
:::

::: solution exr:drot-window
*Một cửa sổ.* Cho $Q \geq 4^{1/\varepsilon}$, và cho $p/q \neq p'/q'$ là hai nghiệm tối giản với $Q \leq q \leq q'$. Theo @lem:dsie-gap với $\tau = 2 + \varepsilon$,
$$ q' > \tfrac12q^{1+\varepsilon} \geq q^{1+\varepsilon/2} , $$
vì $q^{\varepsilon/2} \geq Q^{\varepsilon/2} \geq 2$. Vậy các nghiệm khác nhau có mẫu số khác nhau. Gọi $q^{(1)} < \dots < q^{(s)}$ là các mẫu số trong $[Q, Q^k]$, với $s \geq 1$. Khi đó $q^{(s)} \geq Q^{(1+\varepsilon/2)^{s-1}}$, và $q^{(s)} \leq Q^k$ cho $(1 + \frac\varepsilon2)^{s-1} \leq k$. Vậy $s \leq 1 + \log k/\log(1 + \frac\varepsilon2)$.

*Số cửa sổ.* Cho $\alpha$ là một số nguyên đại số bậc $n$, và thực hiện các lựa chọn 1 đến 3 của Mục 8.7. Gọi $B$ là số nguyên nhỏ nhất với $B^\eta \geq C_1$ và $B^\omega \geq c^2$. Ta xét các nghiệm tối giản với $q \geq B$. Nếu có nghiệm như vậy, gọi $p_1/q_1$ là nghiệm có mẫu số nhỏ nhất. Nếu $p_h/q_h$ đã được chọn và có một nghiệm với $q > q_h^{2/\omega}$, gọi $p_{h+1}/q_{h+1}$ là nghiệm như vậy có mẫu số nhỏ nhất.

Quá trình này dừng ở một $p_s/q_s$ với $s \leq m - 1$. Nếu không, ta được $p_1/q_1, \dots, p_m/q_m$ như trong bước 4 và bước 5, và với các bậc của bước 6, chứng minh của @thm:drot-roth cho một mâu thuẫn. Bây giờ cho $p/q$ là một nghiệm tối giản bất kỳ với $q \geq B$. Khi đó $q \geq q_1$. Gọi $h$ là chỉ số lớn nhất với $q_h \leq q$. Nếu $q > q_h^{2/\omega}$, thì $p_{h+1}/q_{h+1}$ tồn tại và $q_{h+1} \leq q$, trái với cách chọn $h$. Vậy $q$ nằm trong cửa sổ $[q_h, q_h^{2/\omega}]$, và có không quá $m - 1$ cửa sổ.

*Gộp lại.* Nếu ngoài ra $B \geq 4^{1/\varepsilon}$, thì số nghiệm với $q \geq B$ không quá
$$ (m - 1)\Bigl(1 + \frac{\log(2/\omega)}{\log(1 + \varepsilon/2)}\Bigr) . $$
Mọi số ở đây tính được từ $\varepsilon$ và $f$, và có hữu hạn $q < B$, với không quá hai $p$ cho mỗi số đó. Điều này chứng minh @thm:drot-davenport-roth cho các số nguyên đại số. Ta vẫn không biết các cửa sổ nằm ở đâu.
:::

::: solution exr:drot-cube-root-compute
Bắt đầu với $f_0 = x^3 - 2$. Ở mỗi bước, $a$ là phần nguyên của nghiệm lớn hơn $1$, và đa thức tiếp theo là $-x^3f(a + 1/x)$. Với một đa thức bậc ba có hệ số cao nhất dương và có đúng một nghiệm thực lớn hơn $1$, $a$ là số nguyên cuối cùng với $f(a) < 0$.

- $f_0(1) = -1$ và $f_0(2) = 6$, nên $a_0 = 1$. Từ $f_0(1 + y) = y^3 + 3y^2 + 3y - 1$, ta được $f_1 = x^3 - 3x^2 - 3x - 1$.
- $f_1(3) = -10$ và $f_1(4) = 3$, nên $a_1 = 3$. Từ $f_1(3 + y) = y^3 + 6y^2 + 6y - 10$, ta được $f_2 = 10x^3 - 6x^2 - 6x - 1$.
- $f_2(1) = -3$ và $f_2(2) = 43$, nên $a_2 = 1$. Từ $f_2(1 + y) = 10y^3 + 24y^2 + 12y - 3$, ta được $f_3 = 3x^3 - 12x^2 - 24x - 10$.

Bước tiếp theo có $f_3(5) = -55$ và $f_3(6) = 62$, nên $a_3 = 5$. Chương trình cho $40$ thương riêng
$$ \begin{aligned} [1;\ &3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14, 1, 10, 2, 1, 4, 12, 2, 3, 2, \\ &1, 3, 4, 1, 1, 2, 14, 3, 12, 1, 15, 3, 1, 4, 534, 1, 1, 5, 1, \dots] . \end{aligned} $$

Theo @thm:dcfr-exponent, số mũ của $p_n/q_n$ gần với $2 + \log a_{n+1}/\log q_n$ nếu $a_{n+1}$ lớn. Với $q_2 = 4$ và $a_3 = 5$, số này là $3.16$, và số mũ đúng là $3.33$. Với $q_{12} = 76504$ và $a_{13} = 10$, nó là $2.2047\ldots$ so với $2.2155\ldots$, và với $q_{34}$ và $a_{35} = 534$, cả hai bắt đầu bằng $2.1627$. Trong phạm vi này, số $\log a_{n+1}/\log q_n$ chỉ lớn hơn $0.3$ với $n = 2$, $5$, $8$ và $10$. Vậy các thương riêng lớn ngày càng ít quan trọng khi $q_n$ tăng, như định lý Roth nói về giới hạn.
:::
