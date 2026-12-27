---
title: "Hình Hartogs"
source: content/N15-several-complex-variables/02-hartogs-extension/02-hart-figure.md
source_hash: "466d7b9c"
translator: agent
reviewed_by: ""
---

Ta bắt đầu trong song đĩa $\Delta^2$. Lấy hai số $a$ và $b$ nằm giữa 0 và 1, và bỏ khỏi $\Delta^2$ một tập lớn hơn một điểm rất nhiều.

::: definition def:hart-figure (Hình Hartogs) {lean="none: thư viện không có định nghĩa này"}
Cho $0 < a, b < 1$. Khi đó **hình Hartogs** ứng với các số này là
$$ H = \{ (z, w) \in \Delta^2 : \lvert z \rvert < a \ \text{ hoặc } \ \lvert w \rvert > b \} . $$ {#eq:hart-figure}
Trong $\Delta^n$ với $n \ge 2$, hình Hartogs là tập mọi $(z', w) \in \Delta^{n-1} \times \Delta$ có $\lvert z' \rvert_\infty < a$ hoặc $\lvert w \rvert > b$.
:::

@fig:hart-figure cho thấy $H$ trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Phần còn thiếu được cho bởi $a \le \lvert z \rvert < 1$ và $\lvert w \rvert \le b$. Theo @eq:hsev-volume, phần này có thể tích $\pi^2 (1 - a^2) b^2$, còn song đĩa có thể tích $\pi^2$. Với $a = 0.1$ và $b = 0.9$, khoảng 80 phần trăm song đĩa bị thiếu.

::: figure fig:hart-figure {fig=n15-hart-figure width=0.95 panels=2}
Bên trái: hình Hartogs ứng với $a = b = \frac12$ trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Đường nét đứt ở độ cao $c$ biểu diễn các đường tròn lấy tích phân, mỗi $z$ có một đường tròn. Bên phải: mặt phẳng của $w$ ứng với một $z$ có $\lvert z \rvert \ge a$. Ta biết hàm trong hình vành khăn, và tích phân trên đường tròn $\lvert \zeta \rvert = c$ cho ta giá trị tại $w$.
:::

## Thác triển

Với $z$ cố định, đường tròn $\lvert \zeta \rvert = c$ với $b < c < 1$ là tập con của lát cắt của $H$. Vậy ta có thể viết ra tích phân Cauchy với mỗi $z \in \Delta$, kể cả khi $f(z, \cdot)$ không xác định trên toàn bộ đĩa. Ta chứng minh điều này ở một dạng mà các mục sau cần đến. Đĩa gồm mọi $z$ trở thành một miền $D$, và đĩa nhỏ $\lvert z \rvert < a$ trở thành một phần mở $D_0$ bất kỳ của miền này.

::: theorem thm:hart-figure (Thác triển từ một hình Hartogs) {lean="none: thư viện không có định lý này; bài tập Lean của chương này có bước đầu tiên"}
Cho $n \ge 2$, cho $D \subseteq \mathbb{C}^{n-1}$ là một miền, $D_0 \subseteq D$ là một tập mở khác rỗng, và $0 \le b < R \le \infty$. Đặt
$$ H = \{ (z', w) \in D \times \mathbb{C} : \lvert w \rvert < R \text{ và } ( z' \in D_0 \text{ hoặc } \lvert w \rvert > b ) \} . $$ {#eq:hart-general}
Mỗi $f \in \mathcal{O}(H)$ có đúng một thác triển $F \in \mathcal{O}(D \times D(0, R))$, trong đó $D(0, \infty) = \mathbb{C}$. Với $z' \in D$ và $\lvert w \rvert < c$, trong đó $b < c < R$, thác triển này là
$$ F(z', w) = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = c} \frac{f(z', \zeta)}{\zeta - w} \, d\zeta . $$ {#eq:hart-integral}
Nói riêng, mỗi hàm chỉnh hình trên hình Hartogs trong $\Delta^n$ thác triển được lên $\Delta^n$.
:::

::: proof
*Tích phân là một hàm chỉnh hình.* Cố định $c$ với $b < c < R$, và gọi $F_c(z', w)$ là tích phân đó với $z' \in D$ và $\lvert w \rvert < c$. Mọi điểm $(z', \zeta)$ có $\lvert \zeta \rvert = c$ đều thuộc $H$. Hàm dưới dấu tích phân liên tục theo $(z', w, \zeta)$, nên $F_c$ liên tục, theo @thm:mct-parameter-continuity. Theo @prop:cif-integral-holomorphic, $F_c$ chỉnh hình theo từng biến $z_1, \ldots, z_{n-1}, w$. Vậy $F_c \in \mathcal{O}(D \times D(0, c))$, theo @thm:hsev-equivalent.

*Tích phân không phụ thuộc vào đường tròn.* Cho $b < c < c' < R$ và $\lvert w \rvert < c$. Với $z'$ cố định, hàm $\zeta \mapsto f(z', \zeta) / (\zeta - w)$ chỉnh hình trên hình vành khăn $\max(b, \lvert w \rvert) < \lvert \zeta \rvert < R$. Theo @thm:laur-laurent, tích phân của hàm này trên một đường tròn $\lvert \zeta \rvert = s$ trong hình vành khăn đó không phụ thuộc vào $s$. Vậy $F_c = F_{c'}$ ở nơi cả hai cùng xác định. Kết hợp tất cả các hàm này lại, ta được một hàm $F \in \mathcal{O}(D \times D(0, R))$.

*Hàm $F$ là một thác triển của $f$.* Cho $z' \in D_0$. Khi đó $f(z', \cdot)$ chỉnh hình trên toàn bộ đĩa $D(0, R)$, và @thm:cif-integral-formula cho ta $F(z', w) = f(z', w)$. Vậy $F = f$ trên $D_0 \times D(0, R)$. Phần còn lại của $H$ là tập con của $H_1 = D \times \{ b < \lvert w \rvert < R \}$. Tập này là tích của hai miền, nên là một miền. Trên phần mở của tập này có $z' \in D_0$, ta có $F = f$. Theo @thm:hsev-identity, $F = f$ trên $H_1$, và do đó trên toàn bộ $H$.

*Chỉ có một thác triển.* Tập $D \times D(0, R)$ là một miền, và $H$ là một phần mở khác rỗng của tập này. Lại dùng @thm:hsev-identity. Với khẳng định cuối cùng, lấy $D = \Delta^{n-1}$, $D_0 = P(0, (a, \ldots, a))$ và $R = 1$.
:::

Chứng minh chỉ cần đến đĩa nhỏ $\lvert z \rvert < a$ một lần: với $z$ trong đĩa này, ta có $F = f$. Không có đĩa này, tích phân vẫn cho ta một hàm chỉnh hình, nhưng hàm này không nhất thiết là một thác triển của $f$. Với $f = \frac1w$ trên hình vành khăn, tích phân bằng 0.

Thác triển không làm tăng cận của hàm. Giả sử $\lvert f \rvert \le M$ trên $H$. Với $z'$ cố định, giá trị lớn nhất của $\lvert F(z', \cdot) \rvert$ trên $\lvert w \rvert \le c$ đạt được trên đường tròn $\lvert w \rvert = c$, và đường tròn này là tập con của $H$. Vậy $\lvert F \rvert \le M$.

::: example ex:hart-circle (Tám, mười sáu và ba mươi hai điểm)
Cho $f(z, w) = \frac{e^{zw}}{2 - z - w}$ trên hình Hartogs ứng với $a = b = \frac12$. Điểm $(0.8, 0.3)$ không thuộc $H$. Ta chỉ dùng các giá trị của $f$ tại các điểm $(0.8, \zeta)$ với $\zeta$ trên đường tròn $\lvert \zeta \rvert = 0.6$. Với $\zeta_k = 0.6 \, e^{2\pi i k / N}$ và $d\zeta = i \zeta \, dt$, tích phân @eq:hart-integral trở thành tổng
$$ F_N(z, w) = \frac1N \sum_{k=0}^{N-1} f(z, \zeta_k) \, \frac{\zeta_k}{\zeta_k - w} . $$ {#eq:hart-sum}
Công thức của $f$ cũng có nghĩa tại $(0.8, 0.3)$, và cho ta $e^{0.24} / 0.9 = 1.412499$. Đây là giá trị của thác triển.

| $N$ | $F_N(0.8, 0.3)$ | sai số |
|---|---|---|
| 8 | 1.429418 | $1.7 \cdot 10^{-2}$ |
| 16 | 1.412565 | $6.6 \cdot 10^{-5}$ |
| 32 | 1.412499 | $1.0 \cdot 10^{-9}$ |

Như trong @prop:cif-trapezoid-error, hai tỉ số quyết định sai số. Cực điểm của nhân cho ta $\lvert w \rvert / c = 0.3 / 0.6 = \frac12$. Hàm $\zeta \mapsto f(0.8, \zeta)$ có cực điểm tại $\zeta = 1.2$, và từ đó ta được $0.6 / 1.2 = \frac12$. Vậy ta dự đoán các sai số giảm như $2^{-N}$, sai khác một thừa số hằng.
:::

```go file=examples/N15/hartogs/hartogs.go region=extend
// Extend returns the sum for Cauchy's integral of f(z, .) at w.
// It uses N points on the circle of radius c around 0.
func Extend(f Func, c float64, N int, z, w complex128) complex128 {
    var sum complex128
    for k := 0; k < N; k++ {
        t := cmplx.Rect(c, 2*math.Pi*float64(k)/float64(N))
        sum += f(z, t) * t / (t - w)
    }
    return sum / complex(float64(N), 0)
}
```

## Điểm và vỏ cầu

Với một lỗ tròn, bán kính của đường tròn phải thay đổi theo $z'$. @fig:hart-shell cho thấy điều này đối với một vỏ cầu.

::: figure fig:hart-shell {fig=n15-hart-shell width=0.6}
Vỏ cầu $r < \lvert (z, w) \rvert < R$ trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Ba hình Hartogs mảnh được tô đậm hơn, và mỗi hình có các độ cao riêng cho các đường tròn. Hình Hartogs ở bên phải là tập con của vỏ cầu, và thác triển từ hình này lấp đầy một dải của lỗ. Hình Hartogs tiếp theo dùng dải này, và cứ thế tiếp tục sang trái.
:::

::: corollary cor:hart-isolated (Không có điểm cô lập, không có lỗ trong vỏ cầu) {lean="none: thư viện không có hệ quả này"}
Cho $n \ge 2$.

1. Cho $0 \le r < R \le \infty$. Mỗi hàm chỉnh hình trên vỏ cầu $S = \{ z \in \mathbb{C}^n : r < \lvert z \rvert < R \}$ có đúng một thác triển chỉnh hình lên hình cầu $B(0, R)$, trong đó $B(0, \infty) = \mathbb{C}^n$.
2. Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $a \in \Omega$. Mỗi $f \in \mathcal{O}(\Omega \setminus \{a\})$ có đúng một thác triển trong $\mathcal{O}(\Omega)$. Vậy một hàm chỉnh hình không có điểm kỳ dị cô lập nào.
3. Cho $f \in \mathcal{O}(\Omega)$ và $f(a) = 0$. Khi đó $a$ không phải là một không điểm cô lập của $f$.
:::

::: proof
*Phần 1.* Với $z' \in \mathbb{C}^{n-1}$ có $\lvert z' \rvert < R$, gọi $J(z')$ là khoảng gồm mọi $c > 0$ thỏa mãn $r^2 < \lvert z' \rvert^2 + c^2 < R^2$. Khoảng này khác rỗng. Với $c \in J(z')$, các điểm $(z', \zeta)$ có $\lvert \zeta \rvert = c$ đều thuộc $S$. Với $\lvert w \rvert < c$, gọi $F(z', w)$ là tích phân @eq:hart-integral. Như trong chứng minh trước, tích phân này không phụ thuộc vào $c \in J(z')$. Với mỗi $w$ thỏa mãn $\lvert z' \rvert^2 + \lvert w \rvert^2 < R^2$, có một $c \in J(z')$ với $c > \lvert w \rvert$. Vậy $F$ xác định trên $B(0, R)$. Nếu $c \in J(z')$, thì $c \in J(\tilde z')$ với mọi $\tilde z'$ gần $z'$. Vậy ở gần mỗi điểm, ta có thể dùng cùng một $c$, và $F$ chỉnh hình như trước.

Với $r < \lvert z' \rvert < R$, hàm $f(z', \cdot)$ chỉnh hình trên toàn bộ đĩa $\lvert w \rvert^2 < R^2 - \lvert z' \rvert^2$, và $F = f$ trên đĩa này theo công thức Cauchy. Các điểm này tạo thành một phần mở khác rỗng của $S$. Vỏ cầu liên thông, nên $F = f$ trên $S$. Hình cầu liên thông, nên chỉ có một thác triển.

*Phần 2.* Chọn $\varepsilon > 0$ sao cho $B(a, \varepsilon) \subseteq \Omega$. Phần 1 với $r = 0$ và $R = \varepsilon$, dời đến tâm $a$, cho phép thác triển $f$ lên $B(a, \varepsilon)$. Giá trị tại $a$ là giới hạn của $f$ tại $a$, nên giá trị này là duy nhất.

*Phần 3.* Giả sử $f$ không có không điểm nào khác trong $B(a, \varepsilon) \subseteq \Omega$. Theo phần 2, hàm $\frac1f$ trên $B(a, \varepsilon) \setminus \{a\}$ có một thác triển $g$. Khi đó $fg = 1$ ở ngoài $a$, và theo tính liên tục, đẳng thức này cũng đúng tại $a$. Nhưng $f(a) g(a) = 0$.
:::

Với $n = 1$, cả ba phần đều sai: lấy $\frac1z$ và $z$. Chứng minh hỏng ở chỗ “với $r < \lvert z' \rvert < R$”, vì không có biến $z'$ nào có thể rời khỏi lỗ.

::: check chk:hart-figure
1. Cho $a = b$. Với $a$ nào thì phần còn thiếu của hình Hartogs có thể tích lớn nhất, và phần này chiếm bao nhiêu phần thể tích của $\Delta^2$?
2. Hàm $\frac{1}{z - \frac34}$ chỉnh hình với $\lvert z \rvert < \frac12$. Vì sao hàm này không mâu thuẫn với @thm:hart-figure khi $a = \frac12$?
3. Tính tích phân @eq:hart-integral cho $f(z, w) = \frac zw + w^2$ trên tập $\frac12 < \lvert w \rvert < 1$. Tích phân này có cho ta một thác triển của $f$ không?
:::
