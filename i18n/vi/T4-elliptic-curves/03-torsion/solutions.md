---
title: Lời giải
source: content/T4-elliptic-curves/03-torsion/solutions.md
source_hash: "0127572f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tors-points
1. Tọa độ $y$ của nó bằng 0, nên nó có cấp 2 theo @prop:tors-order-two. 2. Đa thức bậc ba $x^3 - 2$ có một nghiệm thực, $\sqrt[3]{2}$, và nghiệm này vô tỉ. Vậy không có điểm cấp 2 nào trên $\mathbb{Q}$ và có một điểm cấp 2 trên $\mathbb{R}$. 3. Với $a = -1$ và $b = 0$, @eq:tors-psi3 cho $\psi_3 = 3x^4 - 6x^2 - 1$.
:::

::: answer chk:tors-division
1. Theo phần 1 của @prop:tors-division-recursion, $(5^2 - 1)/2 = 12$. 2. Trong đặc số khác 2, $2y = 0$ nghĩa là $y = 0$, và một điểm $P \neq O$ với $y = 0$ có cấp 2 theo @prop:tors-order-two. 3. $E[5]$ có 25 điểm. Một điểm là $O$. Không điểm nào có $y = 0$, vì một điểm như vậy có cấp 2, và 2 không chia hết 5. Vậy 24 điểm có $y \neq 0$, hai điểm nằm trên mỗi nghiệm trong 12 nghiệm của $\psi_5$.
:::

::: answer chk:tors-nagell-lutz
1. Ở đây $D = 27 \cdot 4 = 108 = 2^2 \cdot 3^3$. Các $y \geq 0$ với $y = 0$ hoặc $y^2 \mid 108$ là 0, 1, 2, 3 và 6. 2. Không có hệ số nguyên thì kết luận sai. Trên $y^2 = x^3 + 1/64$, điểm $(1/2, 3/8)$ có cấp 6, và các tọa độ của nó không nguyên. 3. Tiếp tuyến tại $(1, 3)$ có hệ số góc $3/6 = 1/2$, nên $x(2P) = 1/4 - 2 = -7/4$. Số này không nguyên, nên $2P$ có cấp vô hạn theo @thm:tors-nagell-lutz, và $P$ cũng vậy.
:::

::: answer chk:tors-proof
1. Vì $3/40 = 3/(2^3 \cdot 5)$ nên $v_2 = -3$ và $v_5 = -1$. 2. Tọa độ $x = 129/100$ của nó có $v_2(x) = v_5(x) = -2$ và $v_p(x) \geq 0$ với mọi $p$ khác. Vậy $2P$ nằm trong $E(2)$ và $E(5)$, ở mức 1, và không nằm trong $E(p)$ nào khác. 3. Vì $pQ = O$ nên $t(pQ) = 0$. Phần 2 cho $0 \equiv p\,t(Q) \pmod{p^{5k'}}$, nên $v(p\,t(Q)) = 1 + k'$ ít nhất là $5k'$.
:::

::: answer chk:tors-reduction
1. $\Delta = -16 \cdot 1728 = -2^{10} \cdot 3^3$, nên phương trình có rút gọn tốt tại mọi $p \geq 5$. 2. Tại 2, $v_2(\Delta) = 16$, và phép đổi biến $x = 4x'$, $y = 8y'$ cho $y'^2 = x'^3 + 1$ với $v_2(\Delta') = 4$. Vậy nó không tối tiểu tại 2. Tại 3, $v_3(\Delta) = 3 < 12$, nên nó tối tiểu. 3. Ở đây $4a^3 + 27b^2 = 432 = 2^4 \cdot 3^3$, nên được phép lấy 5 và 7. Cấp của phần xoắn chia hết $\gcd(6, 3) = 3$. Các điểm $(0, \pm 2)$ có cấp 3, nên $E(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/3\mathbb{Z}$.
:::

::: answer chk:tors-mazur
1. Không tồn tại điểm cấp 11, theo @thm:tors-mazur. Cấp 12 có xuất hiện, như hàng $\mathbb{Z}/12\mathbb{Z}$ của bảng cho thấy. 2. Với $c = 0$, $2P = (b, bc) = (b, 0)$, và $-2P = (b, 0)$ theo @prop:tors-tate-normal-form. Vậy $2P = -2P$ và $4P = O$. 3. Định lý nói rằng các điểm xoắn có tọa độ nguyên, chứ không nói chiều ngược lại. Ở đây $y^2 = 25$ không chia hết $D = 7803$, nên định lý chỉ ra rằng $(2, 5)$ có cấp vô hạn.
:::

## Bài tập

::: solution exr:tors-order-two-x3-4x
Vì $x^3 - 4x = x(x - 2)(x + 2)$ nên các điểm cấp 2 là $(0, 0)$, $(2, 0)$ và $(-2, 0)$, theo @prop:tors-order-two. Cả ba nghiệm đều hữu tỉ, nên $E(\mathbb{Q})[2] = E[2] \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.
:::

::: solution exr:tors-two-three-finite
Tiếp tuyến tại $P = (2, 3)$ có hệ số góc $\lambda = 12/6 = 2$. Vậy $x(2P) = 4 - 4 = 0$ và $y(2P) = 2(2 - 0) - 3 = 1$, và $2P = (0, 1)$. Dây cung qua $(2, 3)$ và $(0, 1)$ có hệ số góc 1, nên $x(3P) = 1 - 2 - 0 = -1$ và $y(3P) = 1 \cdot (2 + 1) - 3 = 0$. Vậy $3P = (-1, 0)$ có cấp 2, và $6P = O$. Vì $2P \neq O$ và $3P \neq O$ nên $P$ có cấp 6. Phù hợp với @thm:tors-nagell-lutz, $y^2 = 9$ chia hết 27.
:::

::: solution exr:tors-delta-x3-8
$\Delta = -16 \cdot 27 \cdot 64 = -27648 = -2^{10} \cdot 3^3$. Phương trình có rút gọn xấu tại 2 và 3. Cả hai định giá đều nhỏ hơn 12, nên phương trình tối tiểu tại 2 và tại 3. Khi đó mọi phương trình của đường cong với các hệ số $p$-nguyên có $v_p(\Delta) \geq 10$ tại $p = 2$ và $v_p(\Delta) \geq 3$ tại $p = 3$. Vậy không phương trình nào có $p \nmid \Delta$, và đường cong có rút gọn xấu tại 2 và tại 3.
:::

::: solution exr:tors-lean-bound
Mỗi phát biểu là một phép tính đóng với các số nhỏ, và `decide` tính được nó. Trên $\mathbb{Z}$, quan hệ chia hết cũng quyết định được. Danh sách được dựng bởi `List.range 28`, chạy qua $0, \dots, 27$.

```lean
import Mathlib.Data.Int.GCD

/-- The bound of Nagell-Lutz on y^2 = x^3 + 1, with a = 0 and b = 1. -/
example : 3 ^ 2 ∣ 4 * 0 ^ 3 + 27 * 1 ^ 2 := by decide

example : (3 : ℤ) ^ 2 ∣ 4 * 0 ^ 3 + 27 * 1 ^ 2 := by decide

/-- The candidates y > 0 with y^2 dividing 27 are 1 and 3. -/
example : (List.range 28).filter (fun y => 0 < y ∧ 27 % (y * y) = 0) = [1, 3] := by decide
```
:::

::: solution exr:tors-x3-minus-2
Ở đây $D = 108 = 2^2 \cdot 3^3$. Với $y = 0$, $x^3 = 2$ không có nghiệm nguyên. Các $y > 0$ với $y^2 \mid 108$ là 1, 2, 3 và 6, chúng đòi hỏi $x^3 = 3$, 6, 11 hoặc 38. Không số nào là lập phương. Vậy không điểm afin nào qua được phép thử, và $E(\mathbb{Q})_{\mathrm{tors}} = \{O\}$. Nói riêng, $(3, 5)$ có cấp vô hạn. Nó cũng trượt phép thử một cách trực tiếp, vì 25 không chia hết 108. Các số nguyên tố 5 và 7 không chia hết $2D$, và các số đếm là 6 và 7, với gcd bằng 1, điều này xác nhận kết quả.
:::

::: solution exr:tors-x3-plus-4
Ở đây $D = 432 = 2^4 \cdot 3^3$, nên được phép lấy 5 và 7. Các số đếm là $\#\tilde{E}(\mathbb{F}_5) = 6$ và $\#\tilde{E}(\mathbb{F}_7) = 3$, nên cấp của phần xoắn chia hết 3. Các điểm $(0, \pm 2)$ có cấp 3, vì $\psi_3 = 3x(x^3 + 16)$ triệt tiêu tại $x = 0$ (@prop:tors-order-three-flex). Vậy $E(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/3\mathbb{Z}$.

Số nguyên tố 3 chia hết $D$. Theo mod 3, đường cong là $y^2 = x^3 + 1 = (x + 1)^3$, đường cong này kỳ dị tại $(-1, 0)$. Nó có 4 điểm kể cả $\tilde{O}$, và $\gcd(6, 3, 4) = 1$ sẽ gợi ý sai rằng phần xoắn tầm thường.
:::

::: solution exr:tors-psi3-general
(a) $\psi_3' = 12x^3 + 12ax + 12b = 12f$.

(b) Một nghiệm bội $x_0$ có $\psi_3(x_0) = \psi_3'(x_0) = 0$, nên $f(x_0) = 0$, vì $12 \neq 0$. Khi đó $\psi_3(x_0) = 2f(x_0)f''(x_0) - f'(x_0)^2 = -f'(x_0)^2$, nên cũng có $f'(x_0) = 0$. Vậy $x_0$ là một nghiệm kép của $f$, điều mà @prop:cubc-weierstrass-smooth loại trừ. Vì $\psi_3$ có bậc 4 và hệ số cao nhất $3 \neq 0$, nó có bốn nghiệm phân biệt.

(c) Tại mỗi nghiệm $x_0$, $f(x_0) \neq 0$ theo (b). Vậy có hai giá trị $y$ phân biệt với $y^2 = f(x_0)$, vì $2 \neq 0$. Theo @prop:tors-order-three-flex, tám điểm $(x_0, y)$ chính là các điểm cấp 3.
:::

::: solution exr:tors-37a
(a) Với $Y^2 = X^3 - 16X + 16$, $4a^3 + 27b^2 = -16384 + 6912 = -9472 = -2^8 \cdot 37$. Được phép lấy các số nguyên tố 3, 5 và 7, với các số đếm 7, 8 và 9. Gcd của chúng bằng 1, nên dạng rút gọn có phần xoắn tầm thường. Phép đổi biến $X = 4x$, $Y = 8y + 4$ là chấp nhận được, nên nó cho một đẳng cấu nhóm (@def:glaw-change và đoạn văn ngay sau), và 37a cũng có phần xoắn tầm thường.

(b) Mọi dạng rút gọn có $\Delta = -16(4a^3 + 27b^2)$, một số chẵn, và @thm:tors-reduction-injective cần $p$ lẻ. Phương trình dạng đầy đủ có $\Delta = 37$, một số lẻ.

(c) Các số đếm của $y^2 + y = x^3 - x$ là 5 tại $p = 2$ và 7 tại $p = 3$. Phần xoắn có cấp lẻ được nhúng vào một nhóm cấp 5, và phần xoắn có cấp nguyên tố cùng nhau với 3 được nhúng vào một nhóm cấp 7. Một số nguyên tố $\ell$ chia hết cấp của phần xoắn sẽ chia hết 5 nếu $\ell \neq 2$, và chia hết 7 nếu $\ell \neq 3$. Không số nguyên tố nào làm được cả hai, nên phần xoắn tầm thường.
:::

::: solution exr:tors-x3-plus-4x
Ở đây $D = 4 \cdot 64 = 256 = 2^8$. Với $y = 0$, $x(x^2 + 4) = 0$ cho $x = 0$. Với $y \in \{1, 2, 4, 8, 16\}$, ta cần $x^3 + 4x = y^2$, điều này buộc $x \geq 0$. Các giá trị của $x^3 + 4x$ với $x = 0, \dots, 7$ là 0, 5, 16, 39, 80, 145, 240, 371. Chỉ có $y = 4$, $x = 2$ là phù hợp. Vậy các ứng viên là $(0, 0)$ và $(2, \pm 4)$.

Tiếp tuyến tại $(2, 4)$ có hệ số góc $16/8 = 2$, nên $x(2P) = 4 - 4 = 0$ và $y(2P) = 2 \cdot 2 - 4 = 0$. Vậy $2(2, 4) = (0, 0)$, có cấp 2, và $(2, 4)$ có cấp 4. Phần xoắn là $\{O, (2, 4), (0, 0), (2, -4)\} \cong \mathbb{Z}/4\mathbb{Z}$.
:::

::: solution exr:tors-order-five
Các hệ số là $[0, -1, -1, 0, 0]$, nên $b_2 = -4$, $b_4 = 0$, $b_6 = 1$, $b_8 = -1$, và $\Delta = -16 \cdot (-1) - 27 = -11$. Với $b = c = 1$, @prop:tors-tate-normal-form cho $2P = (1, 1)$, $3P = (1, 0)$ và $-P = (0, 1)$. Vì $3P = (1, 0) = -2P$ nên $5P = O$. Tính trực tiếp bằng dây cung và tiếp tuyến: phần tử đối của $(x, y)$ là $(x, 1 - y)$. Tiếp tuyến tại $P = (0, 0)$ là $y = 0$, đường này cắt đường cong tại nơi $x^2(x - 1) = 0$, nên $P * P = (1, 0)$ và $2P = (1, 1)$. Dây cung qua $P$ và $2P$ là $y = x$, đường này cắt đường cong tại nơi $x(x - 1)^2 = 0$. Vậy $P * 2P = (1, 1)$ và $3P = (1, 0)$. Tiếp tuyến tại $2P$ cũng là $y = x$, với điểm thứ ba là $P$, nên $2P * 2P = P$ và $4P = -P = (0, 1)$. Do đó $5P = O$, và $P$ có cấp 5.
:::

::: solution exr:tors-mordell-table
Phép thử `TestMordellTable` của `examples/T4/torsion` chạy @alg:tors-nagell-lutz trên cả 200 giá trị. Nó tìm được $\mathbb{Z}/6\mathbb{Z}$ với $k = 1, 64$, và $\mathbb{Z}/3\mathbb{Z}$ với $k = 4, 9, 16, 25, 36, 49, 81, 100$. Nó tìm được $\mathbb{Z}/2\mathbb{Z}$ với $k = -64, -27, -8, -1, 8, 27$, và phần xoắn tầm thường với 184 giá trị còn lại.

Một điểm cấp 3 tồn tại đúng khi $k$ là một số chính phương. Ở đây $\psi_3 = 3x^4 + 12kx = 3x(x^3 + 4k)$. Nghiệm $x = 0$ cho $y^2 = k$, hữu tỉ đúng khi $k$ chính phương. Các nghiệm khác cần $x^3 = -4k$, nên $k = -2e^3$ với $x = 2e$, và khi đó $y^2 = -3k = 6e^3$. Với $|k| \leq 100$, $e \in \{\pm 1, \pm 2, \pm 3\}$, và $6e^3$ không bao giờ là số chính phương. Các $k$ lớn hơn có thể dùng họ này: $k = -432$ có $(12, \pm 36)$ cấp 3. Các điểm cấp 2 đến từ các lập phương $k = m^3$, với $(-m, 0)$. Các giá trị $k = 1$ và $k = 64$ vừa là số chính phương vừa là lập phương, điều này cho cấp 6.
:::

::: solution exr:tors-levels
(a) Cho $Q \in E(p)$ có mức $j \geq 1$. Theo các phần 1 và 2 và quy nạp, $t(mQ) \equiv m\,t(Q) \pmod{p^{5j}}$. Nếu $p \nmid m$ thì $v(m\,t(Q)) = j < 5j$, nên $v(t(mQ)) = j$. Do đó $t(mQ) \neq 0$, nên $mQ \neq O$, và $mQ$ có mức $j$. Với $m = p$, $v(p\,t(Q)) = j + 1 < 5j$, nên $pQ \neq O$ có mức $j + 1$. Viết $n = p^em$ với $p \nmid m$. Khi đó $p^eP$ có mức $k + e$ theo quy nạp theo $e$, và $nP = m(p^eP)$ có mức $k + e$.

(b) Nếu $P \in E(p)$, $P \neq O$, có cấp hữu hạn $n$ thì $nP = O$, trái với (a).

(c) Với $P = (3, 5)$ trên $y^2 = x^3 - 2$, $2P$ có mức 1 tại $p = 2$ và $p = 5$. Tại $p = 2$, (a) cho mức $1 + v_2(n/2) = v_2(n)$ của $nP = (n/2)(2P)$ với $n$ chẵn. Mức đó là 1, 2, 1, 3, 1, 2 với $n = 2, 4, \dots, 12$, như trong hình. Tại $p = 5$, nó cho $1 + v_5(n/2)$, bằng 2 tại $n = 10$ và bằng 1 tại các $n$ chẵn khác. Các bội lẻ nằm ngoài $E(p)$: nếu $nP \in E(p)$ với $n$ lẻ thì $P = nP - \frac{n - 1}{2}(2P) \in E(p)$, điều này sai.
:::

::: solution exr:tors-filtration-proof
(a) Lấy đạo hàm $s = t^3 + ats^2 + bs^3$: $s' = 3t^2 + as^2 + 2atss' + 3bs^2s'$. Vậy hệ số góc là $s' = (3t^2 + as^2)/(1 - 2ats - 3bs^2)$. Với $t_1 = t_2 = t$ và $s_1 = s_2 = s$, $V = 3t^2 + as^2$ và $U = 1 - 2ats - 3bs^2$.

(b) Với $P \in E(p^k)$, $v(t(P)) \geq k$, nên $t(P) \in p^k\mathbb{Z}_{(p)}$. Theo phần 2, ánh xạ $P \mapsto t(P) + p^{5k}\mathbb{Z}_{(p)}$ là một đồng cấu. Hạt nhân của nó là tập các $P$ với $v(t(P)) \geq 5k$, tức là $E(p^{5k})$. Vậy nó cảm sinh một đồng cấu đơn ánh trên $E(p^k)/E(p^{5k})$.

(c) Vì $k + 1 \leq 5k$, ta hợp thành ánh xạ của (b) với phép chiếu xuống $p^k\mathbb{Z}_{(p)}/p^{k+1}\mathbb{Z}_{(p)}$. Hạt nhân là $E(p^{k+1})$. Đích đẳng cấu với $\mathbb{Z}/p\mathbb{Z}$ qua $r \mapsto r/p^k \bmod p$, vì $\mathbb{Z}_{(p)}/p\mathbb{Z}_{(p)} \cong \mathbb{Z}/p\mathbb{Z}$.
:::

::: solution exr:tors-reduction-proof
(a) Hai bộ ba có gcd bằng 1 của $P$ sai khác nhau một thừa số hữu tỉ $u/w$ tối giản. Khi đó $w$ chia hết $u$ nhân với mỗi thành phần của bộ ba thứ nhất, nên $w = \pm 1$, và tương tự $u = \pm 1$. Vậy hai bộ ba sai khác nhau về dấu, và các rút gọn của chúng cho cùng một điểm. Các thặng dư không đồng thời bằng 0, vì gcd bằng 1. Phương trình xạ ảnh $F(X, Y, Z) = 0$ có hệ số nguyên, nên $\tilde{F}(\tilde{X}, \tilde{Y}, \tilde{Z}) = 0$.

(b) Một điểm hữu tỉ cấp 2 là $(e, 0)$ với $f(e) = 0$. Nghiệm hữu tỉ $e$ của đa thức bậc ba nguyên đơn khởi $f$ là một số nguyên, nên $(e, 0)$ rút gọn thành $(\tilde{e}, 0)$. Điểm này nằm trên $\tilde{E}$, khác $\tilde{O}$, và có $y = 0$. Vì $\tilde{E}$ không kỳ dị và $p \neq 2$, nó có cấp 2 theo @prop:tors-order-two. Với hai nghiệm, $(e_1 - e_2)^2$ chia hết biệt thức $\prod_{i < j}(e_i - e_j)^2 = -(4a^3 + 27b^2)$ của $f$, mà $p$ không chia hết biệt thức này. Vậy $e_1 \not\equiv e_2 \pmod p$, và các rút gọn là phân biệt.
:::

::: solution exr:tors-order-nonzero-y
(a) Nếu $y = 0$ thì $-P = (x, -y) = P$, nên $2P = O$ và cấp nhiều nhất là 2.

(b) Theo @fig:tors-tate-normal, các bội của $P = (0, 0)$ trên $E(4, 2)$ là $(4, 8)$, $(2, 2)$, $(2, 4)$, $(4, 0)$, $(0, 4)$, $O$. Vậy $(4, 0) = 5P$, có cấp $7/\gcd(5, 7) = 7$, và nó có $y = 0$. Trên một dạng đầy đủ, $-(x, y) = (x, -y - a_1x - a_3)$, nên cấp 2 nghĩa là $2y + a_1x + a_3 = 0$. Với $(4, 0)$, đại lượng này là $0 - 4 - 4 = -8 \neq 0$.

(c) Theo @thm:tors-nagell-lutz, $y = 0$ hoặc $y^2 \mid D$. Một $D$ không có ước chính phương thì không có ước chính phương nào khác 1, nên $y \in \{0, \pm 1\}$. Với $y^2 = x^3 + x + 1$, $D = 31$. Với $y = 0$, $x^3 + x + 1$ không có nghiệm nguyên, vì $\pm 1$ cho 3 và $-1$. Với $y = \pm 1$, $x^3 + x = 0$ cho $x = 0$. Tiếp tuyến tại $(0, 1)$ có hệ số góc $1/2$, nên $x(2P) = 1/4$, không nguyên. Vậy $2P$, và cùng với nó là $P = (0, 1)$, có cấp vô hạn, và $(0, -1)$ cũng vậy. Phần xoắn tầm thường.
:::

::: solution exr:tors-psi-degree
Đặt $d_n = (n^2 - 1)/2$ với $n$ lẻ và $d_n = (n^2 - 4)/2$ với $n$ chẵn. Ta chứng tỏ rằng $q_n$ có bậc $d_n$ và hệ số cao nhất $n$. Với $n \leq 4$, điều này đúng theo định nghĩa: $q_1 = 1$, $q_2 = 2$, $q_3 = 3x^4 + \cdots$, $q_4 = 4x^6 + \cdots$.

Trường hợp $m = 2k + 1 \geq 5$ lẻ. Nếu $k$ chẵn, hai tích là $f^2q_{k+2}q_k^3$ và $q_{k-1}q_{k+1}^3$, có bậc $6 + d_{k+2} + 3d_k = 2k^2 + 2k$ và $d_{k-1} + 3d_{k+1} = 2k^2 + 2k$. Nếu $k$ lẻ, chúng là $q_{k+2}q_k^3$ và $f^2q_{k-1}q_{k+1}^3$, một lần nữa cả hai có bậc $2k^2 + 2k = d_m$. Trong cả hai trường hợp, các hệ số cao nhất là $(k + 2)k^3$ và $(k - 1)(k + 1)^3$, có hiệu là $2k + 1 = m$.

Trường hợp $m = 2k \geq 6$ chẵn. Biểu thức trong ngoặc có các tích $q_{k+2}q_{k-1}^2$ và $q_{k-2}q_{k+1}^2$. Với $k$ chẵn hay lẻ, mỗi tích có bậc $d_{k+2} + 2d_{k-1} = d_{k-2} + 2d_{k+1}$, và cộng thêm $d_k$ được $2k^2 - 2 = d_m$. Các hệ số cao nhất là $(k + 2)(k - 1)^2 = k^3 - 3k + 2$ và $(k - 2)(k + 1)^2 = k^3 - 3k - 2$, có hiệu là 4. Vậy $q_m$ có hệ số cao nhất $k \cdot 4/2 = 2k = m$. Ở mọi bước, hệ số cao nhất là $m \neq 0$ trong $\mathbb{Z}$, nên bậc đúng bằng $d_m$.
:::

::: solution exr:tors-lutz
(a) @lem:tors-denominators dùng $v(x^3) = 3v(x)$, $v(a), v(b) \geq 0$, quy tắc tính $v$ của một tổng, và $v(y) \in \mathbb{Z}$. Tất cả đều đúng trong $\mathbb{Q}_p$ với $a, b \in \mathbb{Z}_p$. Trong @thm:tors-filtration, Bước 1 dùng các quy tắc này và việc chia cho một phần tử khả nghịch $U$ giữ nguyên định giá. Bước 2 dùng tổng các nghiệm của một đa thức bậc ba trên một trường và @exr:glaw-collinear-sum, bài tập này đúng trên mọi trường. Bước 3 dùng cùng các quy tắc. Bước 4 dùng $v_p(n)$ với các số nguyên $n$, đại lượng này như nhau trong $\mathbb{Q}_p$. Vậy mỗi bước đều đúng cho các điểm của $E(\mathbb{Q}_p)$.

(b) Một điểm có cấp hữu hạn với $v_p(x) < 0$ nằm trong $E(p)$ theo bổ đề, trái với phần 3. Vậy $v_p(x) \geq 0$, và khi đó $v_p(y) \geq 0$.

(c) Một điểm của $E(\mathbb{Q})$ có cấp hữu hạn là một điểm của $E(\mathbb{Q}_p)$ có cấp hữu hạn với mỗi $p$. Vậy $v_p(x) \geq 0$ và $v_p(y) \geq 0$ với mọi $p$, điều này làm cho $x$ và $y$ là các số nguyên. Mỗi số nguyên tố được xử lý trong trường $\mathbb{Q}_p$ riêng của nó, và không cần lập luận toàn cục nào.
:::

::: solution exr:tors-mazur-list
(a) Nếu $P$ có cấp 4 và $Q$ có cấp 3 thì $P + Q$ có cấp 12. Trong mười lăm nhóm, chỉ $\mathbb{Z}/12\mathbb{Z}$ có một phần tử cấp 12. Nhóm $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ có số mũ 6.

(b) Phần xoắn chứa $E[2] \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, nên nó không cyclic, và cấp của nó chia hết cho 4 và cho 3. Nhóm duy nhất như vậy trong danh sách là $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$.

(c) Các cấp trong danh sách là 1 tới 10 và 12 với các nhóm cyclic, và 4, 8, 12, 16 với các nhóm còn lại. Vậy cấp nhiều nhất là 16. Một cấp xác định nhóm, trừ khi nó xuất hiện hai lần, điều này xảy ra với 4 ($\mathbb{Z}/4\mathbb{Z}$ hoặc $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$), 8 ($\mathbb{Z}/8\mathbb{Z}$ hoặc $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$) và 12 ($\mathbb{Z}/12\mathbb{Z}$ hoặc $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$).
:::
