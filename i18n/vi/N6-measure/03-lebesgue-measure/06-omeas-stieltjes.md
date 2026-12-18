---
title: Độ đo Lebesgue-Stieltjes
source: content/N6-measure/03-lebesgue-measure/06-omeas-stieltjes.md
source_hash: "00fac2ec"
translator: agent
reviewed_by: ""
---

Một hàm tăng $F$ có thể gán cho khoảng $(a, b]$ trọng lượng $F(b) - F(a)$, như trong tích phân Riemann-Stieltjes của N3. Ở chỗ $F$ phẳng, các khoảng không nặng gì cả, còn ở chỗ $F$ nhảy, một điểm duy nhất mang trọng lượng. Mục này biến những trọng lượng như vậy thành độ đo. @fig:omeas-stieltjes vẽ một hàm $F$ gồm một phần trơn và hai bước nhảy, cùng với độ đo mà nó cho.

::: figure fig:omeas-stieltjes {fig=n6-omeas-stieltjes width=0.95}
Trái: $F(x) = \frac14\big(1 - \cos\frac{\pi x}{3}\big) + 0.3\,[x \ge 1] + 0.2\,[x \ge 2]$ trên $[0, 3]$, với $F = 0$ trước $0$ và $F = 1$ sau $3$. Tại mỗi bước nhảy, chấm đặc là $F(x)$ và chấm rỗng là giới hạn bên trái. Phải: độ đo $\mu_F$, gồm mật độ $F'(x) = \frac{\pi}{12} \sin\frac{\pi x}{3}$ trên $(0, 3)$ cùng với các khối lượng điểm $0.3$ tại $1$ và $0.2$ tại $2$.
:::

Với hàm $F$ này, khoảng $(0.5, 2]$ nhận
$$ \mu_F((0.5, 2]) = F(2) - F(0.5) = 0.875 - 0.0335 = 0.8415. $$
Các khối lượng điểm đóng góp $0.5$ trong số đó. Khoảng $(0.5, 2)$ bỏ lỡ khối lượng tại $2$ và nhận $0.6415$.

## Tính liên tục phải

Những hàm nào có thể cho một độ đo? Giả sử $\mu$ là một độ đo trên các tập Borel, hữu hạn trên các tập bị chặn, và $\mu((a, b]) = F(b) - F(a)$ với mọi $a < b$. Khi đó $F$ tăng. Các khoảng $(a, b + \frac1n]$ giảm tới $(a, b]$, nên theo tính liên tục từ trên $F(b + \frac1n) \to F(b)$: $F$ liên tục phải. Các khoảng $(b - \frac1n, b]$ giảm tới $\{b\}$, nên
$$ \mu(\{b\}) = F(b) - F(b-), $$ {#eq:omeas-atom}
là độ lớn bước nhảy của $F$ tại $b$. Các điều kiện này là tất cả những gì ta cần.

::: definition def:omeas-stieltjes (Độ đo Lebesgue-Stieltjes)
Cho $F : \mathbb{R} \to \mathbb{R}$ tăng và liên tục phải. Một **độ đo Lebesgue-Stieltjes** của $F$ là một độ đo $\mu_F$ trên các tập Borel của $\mathbb{R}$ với
$$ \mu_F((a, b]) = F(b) - F(a) \quad \text{với mọi } a < b. $$ {#eq:omeas-stieltjes}
:::

## Sự tồn tại và tính duy nhất

::: theorem thm:omeas-stieltjes (Độ đo Lebesgue-Stieltjes)
1. Với mọi hàm tăng liên tục phải $F : \mathbb{R} \to \mathbb{R}$ có đúng một độ đo Borel $\mu_F$ thỏa @eq:omeas-stieltjes. Hai hàm như vậy $F$ và $G$ cho cùng một độ đo khi và chỉ khi $F - G$ là hằng số.
2. Mọi độ đo Borel $\mu$ trên $\mathbb{R}$ hữu hạn trên các tập bị chặn đều là $\mu_F$ với hàm phân phối của nó
$$ F_\mu(x) = \mu((0, x]) \text{ với } x \ge 0, \qquad F_\mu(x) = -\mu((x, 0]) \text{ với } x < 0. $$ {#eq:omeas-distribution-function}
:::

Chứng minh định nghĩa $\mu_0$ trên đại số tập hợp $\mathcal{A}$ của @sec:omeas-extension rồi mở rộng nó. Chỉ có tính cộng tính đếm được của $\mu_0$ là cần chứng minh, và đó là chuỗi khoảng của @thm:omeas-interval với $F$ thay cho độ dài.

::: proof
*Tiền độ đo.* Mở rộng $F$ bởi $F(\infty) = \lim_{x \to \infty} F(x)$ và $F(-\infty) = \lim_{x \to -\infty} F(x)$, các giới hạn này tồn tại trong $[-\infty, \infty]$ vì $F$ tăng. Với một hợp rời $A = \bigcup_{i=1}^{p} (a_i, b_i]$ đặt $\mu_0(A) = \sum_i (F(b_i) - F(a_i))$. Tổng trên một phép cắt của $(a, b]$ rút gọn liên tiếp thành $F(b) - F(a)$, và hai cách viết $A$ có một cách làm mịn chung, nên $\mu_0$ được định nghĩa tốt và cộng tính hữu hạn.

*Tính cộng tính đếm được.* Cho $(a, b] = \bigcup_j (a_j, b_j]$, một hợp rời, trước hết với $a, b$ hữu hạn. Với mỗi $n$, $n$ mảnh đầu tiên rời nhau và nằm trong $(a, b]$, nên tính cộng tính hữu hạn cho $\sum_{j \le n} (F(b_j) - F(a_j)) \le F(b) - F(a)$, và qua giới hạn $\sum_j \mu_0((a_j, b_j]) \le \mu_0((a, b])$.

Với bất đẳng thức kia, cố định $\varepsilon > 0$. Ở đây ta dùng tính liên tục phải. Chọn $\delta > 0$ với $F(a + \delta) - F(a) < \varepsilon$, và với mỗi $j$ chọn $\eta_j > 0$ với $F(b_j + \eta_j) - F(b_j) < \varepsilon 2^{-j}$. Các khoảng mở $(a_j, b_j + \eta_j)$ phủ khoảng compact $[a + \delta, b]$, nên hữu hạn khoảng trong số đó đã phủ được. Như trong chứng minh của @thm:omeas-interval, chọn từ chúng một chuỗi $(\alpha_1, \beta_1), \dots, (\alpha_N, \beta_N)$ với $\alpha_1 < a + \delta$, $\beta_N > b$ và $\alpha_{i+1} < \beta_i$. Vì $F$ tăng, $F(\beta_i) - F(\alpha_{i+1}) \ge 0$ và
$$ F(b) - F(a + \delta) \le F(\beta_N) - F(\alpha_1) \le \sum_{i=1}^{N} \big(F(\beta_i) - F(\alpha_i)\big) \le \sum_{j} \big(F(b_j + \eta_j) - F(a_j)\big). $$
Tổng cuối không vượt quá $\sum_j (F(b_j) - F(a_j)) + \varepsilon$. Với cách chọn $\delta$,
$$ \mu_0((a, b]) = F(b) - F(a) < \sum_j \mu_0((a_j, b_j]) + 2\varepsilon. $$
Cho $\varepsilon \to 0$. Nếu $a = -\infty$ hoặc $b = \infty$, áp dụng trường hợp bị chặn cho $(a, b] \cap (-n, n] = \bigcup_j (a_j, b_j] \cap (-n, n]$ và cho $n \to \infty$; vế trái tiến tới $F(b) - F(a)$. Một tập tổng quát của $\mathcal{A}$ là một hợp rời hữu hạn của các khoảng, và các phân tích đếm được của nó tách thành các phân tích của từng khoảng. Vậy $\mu_0$ là một tiền độ đo. Nó $\sigma$-hữu hạn, vì $\mu_0((-n, n]) = F(n) - F(-n) < \infty$.

*Mở rộng.* Theo @thm:omeas-extension, $\mu_0$ mở rộng thành một độ đo trên $\sigma(\mathcal{A})$, tức là trên các tập Borel, và cách mở rộng là duy nhất. Mọi độ đo Borel thỏa @eq:omeas-stieltjes đều trùng với $\mu_0$ trên $\mathcal{A}$, nên nó chính là cách mở rộng này. Cộng một hằng số vào $F$ không làm thay đổi $\mu_0$. Nếu $\mu_F = \mu_G$ thì $F(x) - F(0) = G(x) - G(0)$ với mọi $x$, nhờ các khoảng $(0, x]$ hoặc $(x, 0]$.

*Phần 2.* $F_\mu$ tăng và liên tục phải, như ở đầu mục này, và $F_\mu(b) - F_\mu(a) = \mu((a, b])$ trong mỗi trường hợp $0 \le a$, $a < 0 \le b$ và $b < 0$. Theo tính duy nhất ở phần 1, $\mu = \mu_{F_\mu}$.
:::

## Ví dụ

::: example ex:omeas-stieltjes-examples
1. $F(x) = x$ cho độ đo Lebesgue trên các tập Borel, theo @cor:omeas-length-unique.
2. $F = 1_{[0, \infty)}$ cho độ đo Dirac $\delta_0$: theo @eq:omeas-atom nó gán cho điểm $0$ khối lượng $1$, và $\mu_F((a, b]) = 0$ với mọi khoảng không chứa $0$.
3. $F(x) = \lfloor x \rfloor$ cho độ đo đếm trên $\mathbb{Z}$: mỗi số nguyên có khối lượng $1$ và các khoảng mở $(n, n + 1)$ có khối lượng $0$.
4. Nếu $F$ có đạo hàm liên tục $f \ge 0$ thì $\mu_F((a, b]) = \int_a^b f$. Chương 6 chỉ ra rằng $B \mapsto \int_B f \, dm$ là một độ đo. Nó trùng với $\mu_F$ trên các khoảng $(a, b]$, nên hai độ đo bằng nhau trên mọi tập Borel (@prop:salg-sigma-finite-uniqueness).
:::

Hàm Cantor cho một ví dụ thuộc loại mới. Mở rộng hàm Cantor $c$ của N3 (@prop:bv-cantor-function) bởi $0$ bên trái $0$ và bởi $1$ bên phải $1$. Nó tăng và liên tục, nên nó có một độ đo Lebesgue-Stieltjes $\mu_c$. @fig:omeas-cantor-measure vẽ $c$ và cách $\mu_c$ rải khối lượng của nó.

::: figure fig:omeas-cantor-measure {fig=n6-omeas-cantor-measure width=0.95}
Trái: hàm Cantor $c$. Phải: khối lượng của $\mu_c$ ở bước $4$. Mỗi khoảng trong $16$ khoảng của $C_4$, có độ dài $\frac1{81}$, nhận khối lượng $\frac1{16}$, nên các cột mật độ trung bình có chiều cao $\frac{81}{16}$. Các khe hở nhận khối lượng $0$. Ở bước $n$ các cột có chiều cao $(3/2)^n$ và tổng bề rộng $(2/3)^n$.
:::

::: proposition prop:omeas-cantor-measure
Độ đo $\mu_c$ không có nguyên tử, gán cho tập Cantor $C$ độ đo $1$, và gán cho phần bù của nó độ đo $0$. Vậy $\mu_c$ và độ đo Lebesgue sống trên các tập rời nhau: $\mu_c(\mathbb{R} \setminus C) = 0$ và $m(C) = 0$.
:::

::: proof
Hàm $c$ liên tục, nên theo @eq:omeas-atom không điểm nào có khối lượng dương. Phần bù của $C$ là một hợp đếm được của các khoảng mở trên đó $c$ là hằng số: các phần ba ở giữa bị bỏ đi, và các nửa đường thẳng $(-\infty, 0)$ và $(1, \infty)$. Với một khoảng mở $(a, b)$ trên đó $c$ là hằng số, $\mu_c((a, b)) = c(b-) - c(a) = 0$. Vậy $\mu_c(\mathbb{R} \setminus C) = 0$, và $\mu_c(C) = c(1) - c(0) = 1$. Và $m(C) = 0$ theo @prop:omeas-cantor.
:::

Vậy $\mu_c$ không phải là một tổng các khối lượng điểm, cũng không được cho bởi một mật độ, vì tích phân trên tập không $C$ bằng $0$ (Chương 5). Chương 9 và 10 tách mọi độ đo Lebesgue-Stieltjes thành ba phần như vậy: các khối lượng điểm, một phần có mật độ, và một phần giống $\mu_c$.

## Tính $\mu_F$ trên một hợp các khoảng

Nếu các khoảng $(a_i, b_i]$ chồng lên nhau, tổng $\sum_i (F(b_i) - F(a_i))$ đếm phần chồng hai lần, nên trước hết ta gộp chúng lại.

::: example ex:omeas-stieltjes-merge
Đặt $F(x) = \frac{x}{2}$ trên $[0, 1)$, $F = \frac34$ trên $[1, 2)$, $F(x) = \frac34 + \frac{x - 2}{4}$ trên $[2, 3)$, với $F = 0$ trước $0$ và $F = 1$ từ $3$ trở đi. Nó nhảy một lượng $\frac14$ tại $1$. Lấy hợp $(\frac12, \frac32] \cup (0, 1]$. Tổng thô là $(F(\frac32) - F(\frac12)) + (F(1) - F(0)) = \frac12 + \frac34 = \frac54$, tổng này đếm $(\frac12, 1]$, cùng với nguyên tử tại $1$, hai lần. Hợp là $(0, \frac32]$, có độ đo $F(\frac32) - F(0) = \frac34$.
:::

::: algorithm alg:omeas-stieltjes (Độ đo Lebesgue-Stieltjes của một hợp hữu hạn các khoảng)
1. cho $F$ và các khoảng $(a_1, b_1], \dots, (a_p, b_p]$
2. bỏ các khoảng rỗng và sắp xếp các khoảng còn lại theo $a_i$
3. đặt $s = 0$ và $i = 1$
4. khi $i \le p$
5. | đặt $(a, b) = (a_i, b_i)$ và $j = i + 1$
6. | khi $j \le p$ và $a_j \le b$: đặt $b = \max(b, b_j)$ và $j = j + 1$
7. | đặt $s = s + F(b) - F(a)$ và $i = j$
8. trả về $s$
:::

Gói Go `outer` chạy các bước này với phân số chính xác. Các bài kiểm thử của nó kiểm tra @ex:omeas-stieltjes-merge và $\mu_F((\frac12, 3]) = 3$ với $F = \lfloor x \rfloor$.

::: check chk:omeas-stieltjes
1. Với hàm $F$ của @fig:omeas-stieltjes, tìm $\mu_F(\{1\})$, $\mu_F([1, 2))$ và $\mu_F((2, \infty))$.
2. Vì sao $F$ phải liên tục phải mà không phải liên tục trái, khi ta dùng các khoảng $(a, b]$?
3. Tìm một hàm tăng liên tục phải $F$ với $\mu_F = \delta_0 + \delta_1 + m|_{[0,1]}$, trong đó $m|_{[0,1]}(B) = m(B \cap [0, 1])$.
:::
