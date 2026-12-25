---
title: Giải bằng căn thức
source: content/A5-galois-theory/08-radicals/01-kumm-radicals.md
source_hash: "40c60d0e"
translator: agent
reviewed_by: ""
---

Các nghiệm của $x^2 + bx + c$ là $(-b \pm \sqrt{b^2 - 4c})/2$. Mỗi nghiệm đến từ các hệ số qua bốn phép toán trường và một căn bậc hai. Mục này tìm một công thức cùng loại cho đa thức bậc ba, rồi làm chính xác cụm từ “bằng căn thức”.

## Công thức Cardano

Phép thế $x = y - a/3$ biến $x^3 + ax^2 + bx + c$ thành một đa thức bậc ba theo $y$ không có số hạng bậc hai. Vậy chỉ cần giải một đa thức bậc ba thu gọn $x^3 + px + q$. Thử $x = u + v$. Vì $(u + v)^3 = u^3 + v^3 + 3uv(u + v)$,
$$ x^3 + px + q = u^3 + v^3 + q + (3uv + p)(u + v) . $$
Chọn $u$ và $v$ với $uv = -p/3$. Khi đó số hạng cuối biến mất, và ta cần $u^3 + v^3 = -q$. Vậy các lập phương $u^3$ và $v^3$ có tổng $-q$ và tích $-p^3/27$. Chúng là hai nghiệm của đa thức bậc hai $z^2 + qz - p^3/27$, mà công thức nghiệm bậc hai giải được.

::: proposition prop:kumm-cardano (Công thức Cardano)
Cho $p, q \in \mathbb{C}$, không đồng thời bằng 0. Chọn một căn bậc hai $d$ của $q^2/4 + p^3/27$ với $-q/2 + d \neq 0$, và một căn bậc ba $u$ của $-q/2 + d$. Đặt $v = -p/(3u)$. Khi đó các nghiệm của $x^3 + px + q$, tính cả bội, là
$$ u + v, \qquad \omega u + \omega^2 v, \qquad \omega^2 u + \omega v . $$
:::

::: proof
Việc chọn $d$ là làm được. Nếu $d = 0$ và $-q/2 + d = 0$ thì $q = 0$ và $p^3 = 27d^2 = 0$, trái với giả thiết. Nếu $d \neq 0$ thì hai giá trị $-q/2 \pm d$ khác nhau, nên một trong hai khác 0.

Vì $(-q/2 + d)(-q/2 - d) = q^2/4 - d^2 = -p^3/27$, ta được $v^3 = -p^3/(27u^3) = -q/2 - d$. Vậy $u^3 + v^3 = -q$ và $uv = -p/3$. Tiếp theo, khai triển vế phải với $\omega^3 = 1$ và $1 + \omega + \omega^2 = 0$ chứng minh đẳng thức
$$ a^3 + b^3 + c^3 - 3abc = (a + b + c)(a + \omega b + \omega^2 c)(a + \omega^2 b + \omega c) . $$
Đặt $a = -x$, $b = u$ và $c = v$. Vế trái trở thành $-x^3 + u^3 + v^3 + 3uvx = -(x^3 + px + q)$. Vế phải là $(-x + u + v)(-x + \omega u + \omega^2 v)(-x + \omega^2 u + \omega v)$. Nhân cả hai vế với $-1$ cho
$$ x^3 + px + q = (x - (u + v))(x - (\omega u + \omega^2 v))(x - (\omega^2 u + \omega v)) . $$
:::

::: lean prop:kumm-cardano
:::

Ba biểu thức của @prop:kumm-cardano là **công thức Cardano**. Viết ra đầy đủ, nghiệm thứ nhất là
$$ x = \sqrt[3]{-\frac q2 + \sqrt{\frac{q^2}{4} + \frac{p^3}{27}}} + \sqrt[3]{-\frac q2 - \sqrt{\frac{q^2}{4} + \frac{p^3}{27}}} , $$
trong đó hai căn bậc ba phải có tích bằng $-p/3$. Thuật toán dưới đây đi theo mệnh đề. Nó chọn căn bậc ba thứ hai từ căn thứ nhất, như chứng minh đã làm.

::: algorithm alg:kumm-cardano (Công thức Cardano)
1. đặt $d$ là một căn bậc hai của $q^2/4 + p^3/27$
2. đặt $u$ là một căn bậc ba của $-q/2 + d$, và nếu $u = 0$, là một căn bậc ba của $-q/2 - d$
3. nếu $u \neq 0$, đặt $v \gets -p/(3u)$, còn không thì $v \gets 0$
4. trả về $u + v$, $\omega u + \omega^2 v$, $\omega^2 u + \omega v$
:::

```go file=examples/A5/radicals/radicals.go region=cardano
d := cmplx.Sqrt(q*q/4 + p*p*p/27) // the square root in the formula
u := Cbrt(-q/2 + d)
if cmplx.Abs(u) < 1e-12 {
    u = Cbrt(-q/2 - d) // use the other sign when this cube root is 0
}
var v complex128
if u != 0 {
    v = -p / (3 * u) // choose v so that uv = -p/3
}
w := Omega
return [3]complex128{u + v, w*u + w*w*v, w*w*u + w*v}
```

::: example ex:kumm-bombelli (Ba nghiệm thực từ các căn bậc ba phức)
Lấy $x^3 - 15x - 4$, nên $p = -15$ và $q = -4$. Khi đó $q^2/4 + p^3/27 = 4 - 125 = -121$, và $d = 11i$. Một căn bậc ba của $2 + 11i$ là $u = 2 + i$, vì
$$ (2 + i)^3 = 8 + 12i - 6 - i = 2 + 11i . $$
Khi đó $v = 15/(3(2 + i)) = 5/(2 + i) = 2 - i$, và nghiệm thứ nhất là $u + v = 4$. Vì $v = \bar u$ và $\omega^2 = \bar\omega$, hai nghiệm còn lại là $2\operatorname{Re}(\omega u) = -2 - \sqrt 3$ và $2\operatorname{Re}(\omega^2 u) = -2 + \sqrt 3$.
:::

Cả ba nghiệm đều là số thực, nhưng công thức đi tới chúng qua các số phức $2 \pm 11i$. Điều này xảy ra với mọi đa thức bậc ba có ba nghiệm thực phân biệt: khi đó $q^2/4 + p^3/27 < 0$, như @sec:kumm-cubic-quartic chỉ ra. Khi đa thức bậc ba bất khả quy, tên cũ của trường hợp này là casus irreducibilis, và @exr:kumm-casus chứng minh rằng khi đó không công thức nào chỉ dùng căn thức thực tránh được nó.

::: pitfall pit:kumm-pair-roots (Các căn bậc ba phải được ghép cặp)
Mỗi căn bậc ba trong công thức viết ra có ba giá trị, cho chín tổng. Chỉ ba trong số đó là nghiệm. Với $x^3 - 15x - 4$, tổng $(2 + i) + \omega(2 - i)$ không phải số thực, nên nó không phải là nghiệm. Điều kiện $uv = -p/3$ chọn ra các cặp đúng.
:::

## Mở rộng căn

Một công thức bằng căn thức dựng đáp số của nó theo từng bước. Mỗi bước lấy một căn bậc $n$ của một phần tử đã dựng. Với $x^3 + px + q$ trên một trường $K \subseteq \mathbb{C}$, các bước là
$$ K \subseteq K(d) \subseteq K(d, \omega) \subseteq K(d, \omega, u) , $$
với $d^2 \in K$, $\omega^3 = 1 \in K$ và $u^3 = -q/2 + d \in K(d)$. Ở đây $d$ được chọn như trong @prop:kumm-cardano, nên $u \neq 0$ trừ khi $p = q = 0$. Khi $u \neq 0$, cả ba nghiệm của đa thức bậc ba nằm trong trường cuối cùng, vì $v = -p/(3u)$. Khi $p = q = 0$, nghiệm duy nhất là 0.

::: definition def:kumm-radical-extension (Mở rộng căn)
Cho $K$ là một trường có đặc số 0. Một **tháp căn** trên $K$ là một dây chuyền các trường
$$ K = K_0 \subseteq K_1 \subseteq \dots \subseteq K_r $$
với $K_i = K_{i-1}(\alpha_i)$ và $\alpha_i^{n_i} \in K_{i-1}$ với một số nguyên $n_i \geq 1$ nào đó, với mỗi $i$. Một mở rộng $L/K$ là một **mở rộng căn** khi $L = K_r$ với một tháp căn nào đó trên $K$.
:::

::: lean def:kumm-radical-extension
:::

Chẳng hạn, $\mathbb{Q}(\sqrt[3]{2}, \omega)$ là mở rộng căn trên $\mathbb{Q}$, với $\alpha_1 = \omega$, $n_1 = 3$, $\alpha_2 = \sqrt[3]{2}$ và $n_2 = 3$. Trường $\mathbb{Q}(\sqrt{1 + \sqrt 2})$ là mở rộng căn, với $\alpha_1 = \sqrt 2$ và $\alpha_2 = \sqrt{1 + \sqrt 2}$. Một mở rộng căn không nhất thiết chuẩn tắc: $\mathbb{Q}(\sqrt[3]{2})$ là mở rộng căn nhưng không chuẩn tắc trên $\mathbb{Q}$.

Ta có thể lấy mỗi $n_i$ là số nguyên tố. Nếu $\alpha^{ab} \in K$ thì $\beta = \alpha^b$ có $\beta^a \in K$, và $\alpha^b = \beta \in K(\beta)$. Vậy bước $K \subseteq K(\alpha)$ tách thành $K \subseteq K(\beta) \subseteq K(\beta, \alpha)$ với các số mũ $a$ và $b$. Lặp lại việc này tách mọi số mũ thành các thừa số nguyên tố của nó.

::: definition def:kumm-solvable-radicals (Giải được bằng căn thức)
Cho $K$ là một trường có đặc số 0. Một đa thức $f \in K[x]$ **giải được bằng căn thức** trên $K$ khi có một mở rộng căn $R/K$ và một trường phân rã $L$ của $f$ trên $K$ với $L \subseteq R$.
:::

::: lean def:kumm-solvable-radicals
:::

Tháp ở trên cho thấy mọi đa thức bậc ba trên một trường con của $\mathbb{C}$ đều giải được bằng căn thức. Định nghĩa chỉ đòi hỏi các nghiệm nằm trong một mở rộng căn. Bản thân trường phân rã không nhất thiết là mở rộng căn, như cạm bẫy tiếp theo cho thấy.

::: pitfall pit:kumm-contained (Giải được không có nghĩa là trường phân rã là mở rộng căn)
Các nghiệm của $x^3 - 3x + 1$ là $a_k = 2\cos(2\pi k/9)$ với $k = 1, 2, 4$, và $a_1^2 - 2 = a_2$, $a_2^2 - 2 = a_4$. Vậy trường phân rã là $L = \mathbb{Q}(a_1)$, có bậc 3 và nằm trong $\mathbb{R}$. Nó nằm trong mở rộng căn $\mathbb{Q}(\omega, \zeta)$ với $\zeta = e^{2\pi i/9}$ và $\zeta^3 = \omega$, vì $a_1 = \zeta + \zeta^{-1}$. Nhưng $L$ không phải là mở rộng căn trên $\mathbb{Q}$. Trong một tháp căn có đỉnh $L$, tích các bậc bằng 3. Vậy một bước có bậc 3 và các bước khác có bậc 1, và bước đó là $\mathbb{Q} \subseteq \mathbb{Q}(\beta) = L$ với $\beta^n \in \mathbb{Q}$. Các liên hợp của $\beta$ là nghiệm của $x^n - \beta^n$, nên chúng có dạng $\eta\beta$ với $\eta^n = 1$. Chúng nằm trong $L \subseteq \mathbb{R}$, vì $L$ là một trường phân rã. Những liên hợp thực chỉ có thể là $\pm\beta$. Vậy $\beta$ có không quá hai liên hợp, trái với bậc 3.
:::

::: check chk:kumm-radicals
1. Giải $x^3 + 6x - 20$ bằng công thức Cardano. Chứng tỏ rằng $1 + \sqrt 3$ là một căn bậc ba của $10 + 6\sqrt 3$.
2. Viết ra một tháp căn trên $\mathbb{Q}$ có đỉnh chứa $\sqrt{2} + \sqrt[3]{1 + \sqrt 5}$.
3. $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có phải là một mở rộng căn của $\mathbb{Q}$ không? Nó có chuẩn tắc không?
:::
