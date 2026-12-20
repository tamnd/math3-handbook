---
title: Lời giải
source: content/T4-elliptic-curves/05-two-descent/solutions.md
source_hash: "4ca99fbc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tdsc-map
1. $-12 = -3 \cdot 2^2$ là $-3$, $50 = 2 \cdot 5^2$ là 2, và $-1/8 = -8/8^2$ là $-2$.
2. $T_1 + T_2 = T_3$, nên $\delta(T_1 + T_2) = \delta(T_3) = (-6, -12) = (-6, -3)$. Tích là $(-1, -6)(6, 2) = (-6, -12)$, cùng một lớp. 3. $\delta$ chỉ phụ thuộc vào $x$, và $-P = (x, -y)$ có cùng $x$.
:::

::: answer chk:tdsc-candidates
1. Các tích là $(e_1 - e_2)(e_1 - e_3) = -1$ và $(e_2 - e_1)(e_2 - e_3) = 2$. Vậy $d_1 \in \{1, -1\}$ và $d_2 \in \{\pm 1, \pm 2\}$. 2. $16 = 2^{r + 2}$, nên $r = 2$. 3. Các phương trình là $v^2 - u^2 = t^2$ và $u^2 + w^2 = t^2$. Điểm $(u, v, w, t) = (0, 1, 1, 1)$ nằm trên phủ, và nó đi tới $T_1 = (0, 0)$.
:::

::: answer chk:tdsc-local
1. Trong $\mathbb{Q}_2$ chỉ 17 là bình phương: $3 \equiv 3$ và $-1 \equiv 7 \pmod 8$, và 6 có định giá lẻ. Trong $\mathbb{Q}_3$ không số nào là bình phương: 2 và $-1 \equiv 2$ không phải là bình phương modulo 3, và 3 có định giá lẻ.
2. Không. Phương trình đầu là $-u^2 - v^2 = 2t^2$, trên $\mathbb{R}$ nó buộc $u = v = t = 0$, và khi đó phương trình thứ hai cho $w = 0$. Điều này khớp với phép thử $d_1d_2 > 0$. 3. Các phương trình là thuần nhất, nên có thể nhân một điểm với một lũy thừa của $p$.
:::

::: answer chk:tdsc-examples
1. $\delta(T_1) = (-100, -10) = (-1, -10)$, $\delta(T_2) = (10, 200) = (10, 2)$, và $\delta(T_3) = (-10, -20) = (-10, -5)$.
2. $(-4)^3 + 100 = 36 = 6^2$. Tiếp tuyến tại $(-4, 6)$ có hệ số góc $(48 - 25)/12 = 23/12$, nên $x(2P) = 529/144 + 8 = 1681/144$. Đây là $c^2/4$ với $c = 41/6$, cạnh huyền của tam giác có các cạnh góc vuông $3/2$ và $20/3$, có diện tích 5.
3. $18^3 - 36 \cdot 18 = 5184 = 72^2$, và $\delta(18, 72) = (18, 12) = (2, 3)$.
:::

::: answer chk:tdsc-isogeny
1. Đường cong đi cặp là $y^2 = x^3 - 20x$, và $\bar{\alpha}(\bar{T}) = -20$, tức là $-5$. 2. Các lớp $-1$ và $-7$: với chúng, cả hai số hạng của $dM^4 + (7/d)e^4$ đều âm. 3. $2^r = 2 \cdot 2/4 = 1$, nên $r = 0$.
:::

::: answer chk:tdsc-selmer
1. Ở đây $32 = 2^{s+2}$, nên $s = 3$, và điểm cho $f \geq 1$. Vậy $r$ là 1, 2 hoặc 3. 2. Một điểm hữu tỉ của một phủ là một điểm trên $\mathbb{R}$ và trên mọi $\mathbb{Q}_p$. 3. Với $x = 0$ và $z = 1$, $4y^3 = -5$, và $y = -(5/4)^{1/3}$ là số thực.
:::

## Bài tập

::: solution exr:tdsc-image-origin
Ở đây $\delta(0, 0) = ((e_1 - e_2)(e_1 - e_3), \, 0 - 1) = (-1, -1)$. Tiếp theo $\delta(1, 0) = (1, (e_2 - e_1)(e_2 - e_3)) = (1, 2)$, và $\delta(-1, 0) = (-1, -2)$. Tích là $(1, 4)$, tức là $(1, 1)$ modulo các bình phương, như $T_1 + T_2 + T_3 = O$ đòi hỏi.
:::

::: solution exr:tdsc-divisors
Các ước của 2 là $\pm 1$, $\pm 2$, và các ước của 6 là $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$. Có $4 \cdot 8 = 32$ ứng viên. Một nửa trong số đó có $d_1d_2 > 0$, vì đổi dấu $d_2$ hoán đổi hai nửa. Vậy có 16 ứng viên qua được.
:::

::: solution exr:tdsc-real-conic
Điểm $(x, y) = (0, 1)$ là hữu tỉ, nên phương trình thứ nhất giải được trên $\mathbb{Q}$ và trên $\mathbb{R}$. Ở phương trình thứ hai, $2x^2 + y^2 = -1$ có vế trái dương, nên không có nghiệm thực.
:::

::: solution exr:tdsc-covering-x3-x
Với $d_1 = 1$ và $d_2 = 2$, các phương trình là $u^2 - 2v^2 = t^2$ và $u^2 - 2w^2 = -t^2$. Với $v = 0$, phương trình đầu cho $u = t$, và khi đó $2w^2 = 2t^2$. Vậy $(u, v, w, t) = (1, 0, 1, 1)$ là một điểm. Nó đi tới $(e_1 + d_1u^2, d_1d_2uvw) = (1, 0) = T_2$, và quả thật $\delta(T_2) = (1, 2)$.
:::

::: solution exr:tdsc-lean-mod8
`ZMod 8` là một kiểu hữu hạn với đẳng thức quyết định được, nên `decide` kiểm tra tám giá trị.

```lean
import Mathlib.Data.ZMod.Basic

/-- 3 is not a square modulo 8. -/
example : ∀ x : ZMod 8, x ^ 2 ≠ 3 := by decide

/-- The squares modulo 8 are 0, 1 and 4. -/
example : ∀ x : ZMod 8, x ^ 2 = 0 ∨ x ^ 2 = 1 ∨ x ^ 2 = 4 := by decide

/-- 2 is not a square modulo 8. -/
example : ∀ x : ZMod 8, x ^ 2 ≠ 2 := by decide
```

Sự kiện thứ nhất là trường hợp $p = 2$ của @prop:tdsc-local-test cho đơn vị 3. Danh sách các bình phương đứng sau mọi lập luận về tính chẵn lẻ của @prop:tdsc-n2-n3 và @prop:tdsc-n6. Sự kiện thứ ba kết thúc lập luận cho $C_{1,2}$ của $y^2 = x^3 - 4x$ trong @sec:tdsc-local.
:::

::: solution exr:tdsc-x3-4x-isogeny
Ở đây $a = 0$ và $b = -4$, nên các ứng viên cho $\alpha$ là $\pm 1$, $\pm 2$. Tất cả đều được chạm tới: $\alpha(T) = -4 \equiv -1$, $\alpha(2, 0) = 2$, $\alpha(-2, 0) = -2$. Đường cong đi cặp có $\bar{a} = 0$ và $\bar{b} = 16$, nên nó là $y^2 = x^3 + 16x$, và $\bar{\alpha}(\bar{T}) = 16 \equiv 1$. Với $d < 0$, biểu thức bậc bốn $dM^4 + (16/d)e^4$ âm. Với $d = 2$, phương trình là $N^2 = 2M^4 + 8e^4$. Khi đó $N = 2N_1$ và $2N_1^2 = M^4 + 4e^4$, nên $M = 2M_1$ chẵn. Điều này cho $N_1^2 = 8M_1^4 + 2e^4$, nên $N_1 = 2N_2$ và $2N_2^2 = 4M_1^4 + e^4$. Vậy $e$ chẵn, trái với $\gcd(M, e) = 1$. Vậy $\bar{\alpha}$ có ảnh $\{1\}$ và $2^r = 4 \cdot 1/4 = 1$, nên $r = 0$.
:::

::: solution exr:tdsc-x3-9x-isogeny
Các ứng viên cho $\alpha$ là $\pm 1$, $\pm 3$, và tất cả đều được chạm tới: $\alpha(T) = -9 \equiv -1$, $\alpha(3, 0) = 3$, $\alpha(-3, 0) = -3$. Trên $y^2 = x^3 + 36x$, $\bar{\alpha}(\bar{T}) = 36 \equiv 1$, và các lớp âm thất bại ở phép thử thực. Với $d = 3$, $N^2 = 3M^4 + 12e^4$ cho $N = 3N'$ và $3N'^2 = M^4 + 4e^4$. Vì các lũy thừa bậc bốn đồng dư 0 hoặc 1 modulo 3, 3 chia hết $M$ và $e$. Với $d = 6$, $N^2 = 6M^4 + 6e^4$ làm cho 3 chia hết $N$, rồi chia hết $M^4 + e^4$, và lại chia hết $M$ và $e$. Với $d = 2$, $N^2 = 2M^4 + 18e^4$ cho $N = 2N_1$ và $2N_1^2 = M^4 + 9e^4$. Vậy $M$ và $e$ cùng lẻ, $M^4 + 9e^4 \equiv 10 \pmod{16}$, và $N_1^2 \equiv 5 \pmod 8$, điều này không thể. Vậy $2^r = 4 \cdot 1/4$, và $r = 0$, như trong @prop:tdsc-n2-n3.
:::

::: solution exr:tdsc-grid-36
(a) Một ô thất bại ở phép thử thực khi $d_1d_2 < 0$, điều này xảy ra với 32 trong 64 ô. (b) $x = 18$ cho $18^3 - 648 = 72^2$ và $\delta = (18, 12) = (2, 3)$. $x = 12$ cho $1728 - 432 = 36^2$ và $\delta = (12, 6) = (3, 6)$. $x = -2$ cho $-8 + 72 = 8^2$ và $\delta = (-2, -8) = (-2, -2)$. (c) $(2, 1) = (2, 3)(1, 3)$ modulo các bình phương. Nếu $(2, 1)$ được chạm tới thì $(1, 3) = (2, 1)(2, 3)$ cũng vậy, vì ảnh là một nhóm. Chứng minh của @prop:tdsc-n6 cho thấy $C_{1,3}$ không có điểm 2-adic.
:::

::: solution exr:tdsc-x3-5x
Với $d < 0$, cả hai số hạng của $dM^4 + (5/d)e^4$ đều âm, nên $\alpha$ có ảnh $\{1, 5\}$, với $5 = \alpha(T)$. Trên $y^2 = x^3 - 20x$, $\bar{\alpha}(\bar{T}) = -20 \equiv -5$, và $(-4, 4)$ là một điểm, vì $-64 + 80 = 16$, với $\bar{\alpha} = -4 \equiv -1$. Vậy ảnh của $\bar{\alpha}$ chứa $\{1, -1, 5, -5\}$, và lớp ghép còn lại chứa 2. Với $d = 2$, phương trình bậc bốn là $N^2 = 2M^4 - 10e^4$. Nếu 5 không chia hết $M$ thì $N^2 \equiv 2M^4 \equiv 2 \pmod 5$, nhưng các bình phương modulo 5 là 0, 1 và 4. Nếu 5 chia hết $M$ thì nó chia hết $N$, rồi 25 chia hết $10e^4$, và 5 chia hết $e$. Vậy $2^r = 2 \cdot 4/4 = 2$ và $r = 1$. Điểm $(1/4, 9/8)$ không nguyên, nên nó có cấp vô hạn theo @thm:tors-nagell-lutz.
:::

::: solution exr:tdsc-n7
$25^3 - 49 \cdot 25 = 15625 - 1225 = 14400 = 120^2$. Khi đó $\delta(25, 120) = (25, 18) = (1, 2)$. Ở đây $4a^3 + 27b^2 = 4 \cdot (-49)^3 = -470596$, và $120^2 = 14400$ không chia hết số này, vì $470596/14400$ không phải là số nguyên. Vậy $(25, 120)$ không phải là điểm xoắn, và $E_7$ có hạng ít nhất là 1. Theo Chương 11, một điểm có $y \neq 0$ cho một tam giác, nên 7 là số đồng dư; tam giác có các cạnh $35/12$, $24/5$ và $337/60$ có diện tích 7.
:::

::: solution exr:tdsc-congruent-table
Phép thử `TestCongruentTable` của `examples/T4/descent` chạy @alg:tdsc-rank với cả 31 số $n \leq 50$ không có ước chính phương. Hạng Selmer bằng 1 với $n = 5$, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 37, 38, 39, 46, 47, và bằng 2 với $n = 17$, 34, 41. Nó bằng 0 với 11 số còn lại. Với $B = 100$, chương trình tìm được $f = s$ trừ tại $n = 17$, 23, 37 và 47, nơi $f = 0$.

Nâng cận lấp được 23, 37 và 47. Với $n = 23$, cặp $(1, 2)$ cần $u = 205/17$, nên $B = 205$ là đủ, và điểm có $x = 42025/289$. Với $n = 37$, cặp $(-1, -1)$ được chạm tới tại $u = 42/145$, và với $n = 47$, cặp $(1, 2)$ được chạm tới tại $u = 4105/511$. Không cận nào lấp được $n = 17$. Ở đó Ш$[2]$ có cấp 4, như trong @sec:tdsc-selmer, và hạng bằng 0.
:::

::: solution exr:tdsc-torsion-index
Theo định lý Mordell (@thm:mord-mordell) và @thm:fab-structure, $E(\mathbb{Q}) \cong T \times \mathbb{Z}^r$ với $T$ hữu hạn. Khi đó $E(\mathbb{Q})/2E(\mathbb{Q}) \cong T/2T \times (\mathbb{Z}/2\mathbb{Z})^r$. Phép nhân với 2 trên $T$ có hạt nhân $T[2]$ và ảnh $2T$, nên $|T/2T| = |T|/|2T| = |T[2]|$. Mọi điểm có $2P = O$ là một điểm xoắn, nên $|T[2]| = t$. Một đường cong có một điểm hữu tỉ cấp 2 có $t = 2$, nên $|E(\mathbb{Q})/2E(\mathbb{Q})| = 2^{r+1}$.
:::

::: solution exr:tdsc-doubling
Tịnh tiến $x$ sao cho $e_1 = 0$. Khi đó $f(x) = x^3 + ax^2 + bx$ với $a = -(e_2 + e_3)$ và $b = e_2e_3 = (e_1 - e_2)(e_1 - e_3)$. Tiếp tuyến tại $P$ có hệ số góc $\lambda = f'(x)/(2y)$, và $x(2P) = \lambda^2 - a - 2x$. Vậy
$$ 4y^2\,x(2P) = (3x^2 + 2ax + b)^2 - 4(x^3 + ax^2 + bx)(2x + a) = x^4 - 2bx^2 + b^2 = (x^2 - b)^2 . $$
Tịnh tiến ngược lại cho công thức. Vậy $x(2P) - e_1$ là một bình phương, hoặc bằng 0 khi $2P = T_1$, trường hợp mà giá trị đặc biệt $\varphi_1(T_1) = b$ là một bình phương vì $x^2 = b$. Tại $P = (-3, 9)$, $(x - e_1)^2 - (e_1 - e_2)(e_1 - e_3) = 9 + 36 = 45$, và $45^2/(4 \cdot 81) = 25/4 = x(2P)$.
:::

::: solution exr:tdsc-rational-roots
Nếu $y^2 = \prod (x - e_i)$ thì $(c^3y)^2 = \prod (c^2x - c^2e_i)$, nên $(c^2x, c^3y)$ nằm trên $E' : Y^2 = \prod (X - c^2e_i)$. Các nghiệm $c^2e_i = c(ce_i)$ là số nguyên. Ánh xạ có nghịch đảo $(X, Y) \mapsto (X/c^2, Y/c^3)$, và nó là một phép đổi biến chấp nhận được, nên nó là một đẳng cấu nhóm. Bây giờ $c^2x - c^2e_i = c^2(x - e_i)$, và các giá trị đặc biệt thay đổi một thừa số $c^4$. Cả hai đều cho cùng các lớp modulo bình phương, nên $\delta'$ của ảnh bằng $\delta$ của điểm. Vậy $\delta(E(\mathbb{Q})) = \delta'(E'(\mathbb{Q}))$ là hữu hạn, và $E(\mathbb{Q}) \cong E'(\mathbb{Q})$ có hạng cho bởi @thm:tdsc-rank-formula.
:::

::: solution exr:tdsc-odd-classes
(a) Viết $\xi = p^k\epsilon$. Theo @prop:tdsc-local-test, lớp của $\xi$ chỉ phụ thuộc vào $k$ modulo 2 và vào việc $\epsilon$ có là bình phương modulo $p$ hay không. Nếu không, thì $\epsilon/c$ là bình phương, nên $\epsilon$ có lớp của $c$. Vậy các lớp là lớp của 1, $c$, $p$ và $cp$, và chúng phân biệt. (b) Lấy $c = 2$. Các số 10, 15 và $1/5$ có định giá lẻ, nên chúng không phải là bình phương. $-1 \equiv 4 = 2^2$ và $6 \equiv 1 \pmod 5$, nên $-1$ và 6 là bình phương. (c) $-1$ là một đơn vị, nên nó là bình phương trong $\mathbb{Q}_p$ đúng khi nó là bình phương modulo $p$. Theo @thm:qres-euler-criterion, điều này đúng khi và chỉ khi $(-1)^{(p-1)/2} = 1$, tức là khi $p \equiv 1 \pmod 4$.
:::

::: solution exr:tdsc-alpha-first
Ở đây $e_1 = 0$, nên $\varphi_1(P) = x - e_1 = x = \alpha(P)$ với $P \neq O, T_1$. Ngoài ra $\alpha(O) = 1 = \varphi_1(O)$, và $\alpha(T_1) = b = -n^2 = (e_1 - e_2)(e_1 - e_3) = \varphi_1(T_1)$. Vậy $\alpha$ là thành phần thứ nhất của $\delta$, và ảnh của nó là tập các thành phần thứ nhất của $\delta(E(\mathbb{Q}))$. Với $n = 6$, các thành phần thứ nhất của tám cặp của @prop:tdsc-n6 là 1, $-1$, 6, $-6$, $-3$, 3, $-2$, 2. Đây là tám lớp tìm được cho $\alpha$ trong @sec:tdsc-isogeny.
:::

::: solution exr:tdsc-selmer-cubic-local
Trên $\mathbb{R}$, $(0, -(5/4)^{1/3}, 1)$ là một điểm. Trên $\mathbb{Q}_2$, đặt $x = y = 1$ và $g(z) = 5z^3 + 7$. Khi đó $g(1) = 12$ chẵn và $g'(1) = 15$ lẻ, nên @thm:zn-hensel nâng $z = 1$ thành một nghiệm trong $\mathbb{Z}_2$. Trên $\mathbb{Q}_5$, đặt $y = 1$, $z = 0$ và $g(x) = 3x^3 + 4$. Khi đó $g(3) = 85 \equiv 0 \pmod 5$ và $g'(3) = 81$ nguyên tố cùng nhau với 5, nên $x = 3$ nâng được.

Trên $\mathbb{Q}_3$, đạo hàm của $g(y) = 4y^3 + 5$ là $12y^2$, luôn chia hết cho 3, nên không áp dụng ngay được nâng nghiệm Hensel. Nhưng $g(7) = 1377 = 3^4 \cdot 17$. Đặt $y = 7 + 3s$. Khi đó $g(7 + 3s) = 9h(s)$ với
$$ h(s) = 12s^3 + 84s^2 + 196s + 153 . $$
Ở đây $h(0) = 153 = 9 \cdot 17$ và $h'(0) = 196$ nguyên tố cùng nhau với 3, nên $s = 0$ nâng được thành một nghiệm trong $\mathbb{Z}_3$, và $(0, 7 + 3s, 1)$ là một điểm.
:::

::: solution exr:tdsc-quartic-model
(a) Đặt $t = 1$ và $v = 3 + m(u - 1)$. Thế vào $v^2 - 3u^2 = 6$ và chia cho $u - 1$ cho $u - 1 = 6(1 - m)/(m^2 - 3)$. Với $m = M/N$, điều này cho
$$ u = M^2 - 6MN + 3N^2 , \quad v = -3M^2 + 6MN - 9N^2 , \quad t = M^2 - 3N^2 , $$
và có thể kiểm tra rằng $v^2 - 3u^2 = 6t^2$ đồng nhất. (b) Khi đó $w^2 = 2t^2 - u^2$, khai triển ra thành
$$ w^2 = M^4 + 12M^3N - 54M^2N^2 + 36MN^3 + 9N^4 . $$
(c) Tại $(M, N) = (1, 0)$, $w = \pm 1$ và $(u, v, t) = (1, -3, 1)$. Ánh xạ $(x, y) = (-3u^2/t^2, \, 3uvw/t^3)$ cho $(-3, \mp 9)$, tức là các điểm $\mp P$. Tại $(M, N) = (1, 5)$, biểu thức bậc bốn bằng $8836 = 94^2$, với $(u, v, t) = (46, -198, -74)$. Điều này cho $x = -3(23/37)^2 = -1587/1369$, hoành độ của $3P$. Cả hai ảnh đều có $\delta = (-3, -1)$, vì $3P = P + 2P$.
:::
