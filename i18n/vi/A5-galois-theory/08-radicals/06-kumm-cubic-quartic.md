---
title: Lại phương trình bậc ba và bậc bốn
source: content/A5-galois-theory/08-radicals/06-kumm-cubic-quartic.md
source_hash: "3b14d44a"
translator: agent
reviewed_by: ""
---

Chứng minh của tiêu chuẩn Galois xây một công thức từ một dây chuyền nhóm con. Với phương trình bậc ba, dây chuyền là $S_3 \supset A_3 \supset 1$, và với phương trình bậc bốn, nó là $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$. Mục này đi theo cả hai dây chuyền và tìm lại các công thức của Cardano và Ferrari, với mỗi bước của công thức ứng với một bước của nhóm.

## Phương trình bậc ba

Cho $f = x^3 + px + q$ có các nghiệm phân biệt $x_1, x_2, x_3$. Các đa thức đối xứng sơ cấp (@def:splf-symmetric) của chúng là $e_1 = 0$, $e_2 = p$ và $e_3 = -q$. Đặt
$$ \delta = (x_1 - x_2)(x_1 - x_3)(x_2 - x_3) . $$
Một hoán vị của các nghiệm nhân $\delta$ với dấu của nó. Vậy $\delta$ được $A_3$ giữ cố định và đổi dấu dưới các chuyển vị.

::: theorem thm:kumm-cubic (Phương trình bậc ba qua các giải thức)
Cho $K$ có đặc số 0, và cho $f = x^3 + px + q \in K[x]$ có các nghiệm phân biệt $x_1, x_2, x_3$ trong một trường chứa $\omega$. Đặt
$$ r_1 = x_1 + \omega x_2 + \omega^2 x_3, \qquad r_2 = x_1 + \omega^2 x_2 + \omega x_3 . $$
Khi đó:

1. $r_1 r_2 = -3p$, $\ r_1^3 + r_2^3 = -27q$ và $r_1^3 - r_2^3 = 3(\omega - \omega^2)\delta$;
2. $\delta^2 = -4p^3 - 27q^2$, nằm trong $K$;
3. $x_1 = (r_1 + r_2)/3$, $\ x_2 = (\omega^2 r_1 + \omega r_2)/3$ và $x_3 = (\omega r_1 + \omega^2 r_2)/3$.
:::

::: proof
1. Khai triển và dùng $\omega + \omega^2 = -1$,
$$ r_1 r_2 = x_1^2 + x_2^2 + x_3^2 - (x_1x_2 + x_1x_3 + x_2x_3) = e_1^2 - 3e_2 = -3p , $$
vì $e_1 = 0$ và $e_2 = p$. Tiếp theo $r_1 + r_2 = 2x_1 - x_2 - x_3 = 3x_1$, nên
$$ r_1^3 + r_2^3 = (r_1 + r_2)^3 - 3r_1r_2(r_1 + r_2) = 27x_1^3 + 27px_1 = -27q . $$
Với hiệu, $r_1^3 - r_2^3 = (r_1 - r_2)(r_1 - \omega r_2)(r_1 - \omega^2 r_2)$, và
$$ r_1 - r_2 = (\omega - \omega^2)(x_2 - x_3), \quad r_1 - \omega r_2 = (1 - \omega)(x_1 - x_2), \quad r_1 - \omega^2 r_2 = (1 - \omega^2)(x_1 - x_3) . $$
Vì $(1 - \omega)(1 - \omega^2) = 2 - \omega - \omega^2 = 3$, tích là $3(\omega - \omega^2)\delta$.
2. Từ phần 1, $(r_1^3 - r_2^3)^2 = (r_1^3 + r_2^3)^2 - 4(r_1r_2)^3 = 729q^2 + 108p^3$. Ngoài ra $(\omega - \omega^2)^2 = \omega^2 - 2 + \omega = -3$, nên $(r_1^3 - r_2^3)^2 = -27\delta^2$. Chia cho $-27$ được $\delta^2 = -27q^2 - 4p^3$.
3. Tổng $r_1 + r_2$ là $3x_1$. Hai công thức còn lại suy ra theo cùng cách từ $1 + \omega + \omega^2 = 0$ và $x_1 + x_2 + x_3 = 0$.
:::

::: lean thm:kumm-cubic
:::

Định lý cho công thức Cardano với $u = r_1/3$ và $v = r_2/3$: khi đó $uv = -p/3$ và $u^3 + v^3 = -q$, như trong @prop:kumm-cardano. Nó cũng cho thấy mỗi bước của công thức là một bước của nhóm (@fig:kumm-cubic). Giả sử $f$ bất khả quy trên $K$ với nhóm $S_3$, và cho $L$ là trường phân rã của nó.

- Bước thứ nhất thêm $\delta = \sqrt{-4p^3 - 27q^2}$. Nó được $A_3$ giữ cố định và không được nhóm nào lớn hơn giữ cố định, nên $K(\delta) = L^{A_3}$.
- Bước thứ hai thêm $\omega$, và bước thứ ba thêm căn bậc ba $r_1$ của $(-27q + 3(\omega - \omega^2)\delta)/2$. Phép quay $(1\,2\,3)$ gửi $r_1$ thành $\omega^2 r_1$, một bước Kummer với nhóm $A_3 \cong \mathbb{Z}/3$.
- Khi đó $r_2 = -3p/r_1$ khi $p \neq 0$, và phần 3 cho cả ba nghiệm.

::: figure fig:kumm-cubic {fig=a5-kumm-cubic width=0.95}
Trái: dây chuyền $S_3 \supset A_3 \supset 1$. Phải: tháp $K \subset K(\delta) \subset L$ của một phương trình bậc ba có nhóm $S_3$. Cạnh mỗi bước là phần của công thức Cardano mà bước đó đảm nhận: căn bậc hai $\delta$ của $-4p^3 - 27q^2$, rồi, sau khi thêm $\omega$, căn bậc ba $r_1$ của $(-27q + 3(\omega - \omega^2)\delta)/2$, chạm tới $L(\omega)$.
:::

Phần 2 giải quyết câu hỏi về dấu của @sec:kumm-radicals. Trong $\mathbb{C}$ với $\omega = (-1 + i\sqrt 3)/2$, căn bậc hai $d$ của công thức Cardano là $(r_1^3 - r_2^3)/54 = i\delta/(6\sqrt 3)$. Nếu $p, q$ thực và ba nghiệm thực và phân biệt thì $\delta$ thực và khác 0. Vậy $q^2/4 + p^3/27 = d^2 = -\delta^2/108 < 0$, và công thức phải đi qua các số phức. Với $x^3 - 15x - 4$, $\delta^2 = 13500 - 432 = 13068$ và $q^2/4 + p^3/27 = -121$.

## Phương trình bậc bốn

Cho $f = x^4 + px^2 + qx + r$ có các nghiệm phân biệt $x_1, x_2, x_3, x_4$, để $e_1 = 0$, $e_2 = p$, $e_3 = -q$ và $e_4 = r$. Các tổng theo cặp
$$ s_1 = x_1 + x_2, \qquad s_2 = x_1 + x_3, \qquad s_3 = x_1 + x_4 $$
đóng vai trò của các giải thức. Vì $x_1 + x_2 + x_3 + x_4 = 0$, tổng còn lại trong mỗi cặp là $-s_i$.

::: theorem thm:kumm-quartic (Phương trình bậc bốn qua một phương trình bậc ba)
Cho $K$ có đặc số 0, và cho $f = x^4 + px^2 + qx + r \in K[x]$ có các nghiệm phân biệt $x_1, \dots, x_4$. Đặt $\theta_i = -s_i^2$, để $\theta_1 = (x_1 + x_2)(x_3 + x_4)$, $\theta_2 = (x_1 + x_3)(x_2 + x_4)$ và $\theta_3 = (x_1 + x_4)(x_2 + x_3)$. Khi đó:

1. $\theta_1, \theta_2, \theta_3$ phân biệt, và chúng là các nghiệm của đa thức bậc ba
$$ R(z) = z^3 - 2pz^2 + (p^2 - 4r)z + q^2 ; $$
2. $s_1s_2s_3 = -q$;
3. $x_1 = (s_1 + s_2 + s_3)/2$, $x_2 = (s_1 - s_2 - s_3)/2$, $x_3 = (-s_1 + s_2 - s_3)/2$ và $x_4 = (-s_1 - s_2 + s_3)/2$;
4. mọi hoán vị trong $V_4 = \{e, (1\,2)(3\,4), (1\,3)(2\,4), (1\,4)(2\,3)\}$ giữ cố định mỗi $\theta_i$, và $S_4$ hoán vị các $\theta_i$ qua một đồng cấu toàn ánh $S_4 \to S_3$ có hạt nhân $V_4$.
:::

::: proof
1. Nhóm các nghiệm thành $\{x_1, x_2\}$ và $\{x_3, x_4\}$, và cho $s = s_1$, $a = x_1x_2$ và $b = x_3x_4$. Khi đó
$$ f = (x^2 - sx + a)(x^2 + sx + b) = x^4 + (a + b - s^2)x^2 + s(a - b)x + ab , $$
nên $p = a + b - s^2$, $q = s(a - b)$ và $r = ab$. Do đó đẳng thức $s^2(a + b)^2 - s^2(a - b)^2 = 4abs^2$ trở thành
$$ s^2(p + s^2)^2 - q^2 = 4rs^2 . $$
Với $t = s^2 = -\theta_1$, đây là $t^3 + 2pt^2 + (p^2 - 4r)t - q^2 = 0$, tức là $R(\theta_1) = 0$. Các cách nhóm khác cho $R(\theta_2) = R(\theta_3) = 0$. Tiếp theo, khai triển cho
$$ \theta_1 - \theta_2 = -(x_1 - x_4)(x_2 - x_3) , $$
và tương tự các hiệu khác là tích của các hiệu nghiệm. Vậy các $\theta_i$ phân biệt, và chúng là ba nghiệm của đa thức bậc ba monic $R$.
2. Vì $x_2 + x_3 + x_4 = -x_1$, khai triển cho $s_1s_2s_3 = x_1(x_2x_3 + x_2x_4 + x_3x_4) + x_2x_3x_4 = e_3 = -q$.
3. Chẳng hạn $s_1 - s_2 - s_3 = x_2 - x_1 - x_3 - x_4 = 2x_2$. Các công thức khác tương tự.
4. Mỗi $\theta_i$ chỉ phụ thuộc vào một cách chia $\{1, 2, 3, 4\}$ thành hai cặp, và có ba cách chia như vậy. Một hoán vị của bốn chỉ số hoán vị ba cách chia, và điều này cho một đồng cấu $S_4 \to S_3$. Mỗi phần tử của $V_4$ ánh xạ mọi cách chia vào chính nó. Chuyển vị $(1\,2)$ đổi chỗ cách chia thứ hai và thứ ba, và $(2\,3)$ đổi chỗ cách chia thứ nhất và thứ hai. Vậy ảnh là toàn bộ $S_3$, và hạt nhân có $24/6 = 4$ phần tử, nên nó là $V_4$.
:::

::: lean thm:kumm-quartic
:::

Các số $x_1x_2 + x_3x_4 = p - \theta_1$, và hai số tương tự, là các nghiệm của một đa thức bậc ba mà Chương 10 gọi là giải thức bậc ba. Nó khác $R$ bởi phép dịch $z \mapsto p - z$, và @exr:kumm-lagrange-quartic tìm ra nó.

Định lý cho một tháp căn đi theo dây chuyền $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$ (@fig:kumm-quartic). Giả sử $f$ có nhóm $S_4$, với trường phân rã $L$.

- Giải đa thức bậc ba $R$ theo @thm:kumm-cubic. Bước căn bậc hai của nó thêm tích các hiệu $\theta_i - \theta_j$, là một tích của sáu hiệu $x_i - x_j$ theo chứng minh của phần 1. Tích này được $A_4$ giữ cố định. Sau $\omega$, bước căn bậc ba của nó chạm tới một trường chứa $K(\theta_1, \theta_2, \theta_3) = L^{V_4}$.
- Thêm $s_1 = \sqrt{-\theta_1}$. Nó được $(1\,2)(3\,4)$ giữ cố định, phần tử sinh ra một nhóm con $\mathbb{Z}/2$ của $V_4$.
- Thêm $s_2 = \sqrt{-\theta_2}$. Khi đó $s_3 = -q/(s_1s_2)$ khi $q \neq 0$, và phần 3 cho các nghiệm.

::: figure fig:kumm-quartic {fig=a5-kumm-quartic width=0.95}
Trái: dây chuyền $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$ với các chỉ số 2, 3, 2, 2. Phải: tháp trường tương ứng của một phương trình bậc bốn có nhóm $S_4$. Cạnh mỗi bước là phần của phương pháp mà bước đó đảm nhận: một căn bậc hai và một căn bậc ba để giải đa thức bậc ba $R$, rồi các căn bậc hai $s_1$ và $s_2$.
:::

Ferrari tìm ra phương pháp này năm 1540 dưới một dạng khác. Hoàn thành bình phương:
$$ \Big(x^2 + \frac p2 + m\Big)^2 = 2mx^2 - qx + \Big(\frac p2 + m\Big)^2 - r . $$
Vế phải là một bình phương theo $x$ khi biệt thức của nó bằng 0, $q^2 = 8m((p/2 + m)^2 - r)$. Chia cho 8 được
$$ m^3 + pm^2 + \frac{p^2 - 4r}{4}m - \frac{q^2}{8} = 0 , $$
chính là đa thức bậc ba $R$ qua phép đổi biến $m = -\theta/2$. Lấy một nghiệm $m \neq 0$ của nó, và đặt $s = \sqrt{2m}$ và $t = q/(2s)$. Khi đó vế phải là $(sx - t)^2$, và phương trình bậc bốn tách thành hai phương trình bậc hai,
$$ x^2 - sx + \frac p2 + m + t = 0, \qquad x^2 + sx + \frac p2 + m - t = 0 . $$
Ở đây $s^2 = 2m = -\theta$, nên $s$ là một trong các tổng theo cặp. Nếu $q = 0$ thì phương trình bậc bốn là một phương trình bậc hai theo $x^2$ và không cần đến đa thức bậc ba.

::: algorithm alg:kumm-ferrari (Phương pháp Ferrari)
1. giải đa thức bậc ba $m^3 + pm^2 + \frac{p^2 - 4r}{4}m - \frac{q^2}{8}$ và lấy nghiệm $m$ có môđun lớn nhất của nó
2. đặt $s \gets \sqrt{2m}$
3. nếu $s \neq 0$, đặt $t \gets q/(2s)$, và nếu không thì $t \gets \sqrt{p^2/4 - r}$
4. trả về các nghiệm của $x^2 - sx + (p/2 + m + t)$ và của $x^2 + sx + (p/2 + m - t)$
:::

```go file=examples/A5/radicals/radicals.go region=ferrari
// the resolvent cubic 8m^3 + 8pm^2 + (2p^2 - 8r)m - q^2 = 0
ms := Cubic(p, (p*p-4*r)/4, -q*q/8)
m := ms[0]
for _, x := range ms[1:] {
    if cmplx.Abs(x) > cmplx.Abs(m) {
        m = x // a root m != 0, the largest one for accuracy
    }
}
s := cmplx.Sqrt(2 * m)
var t complex128 // then y^4 + py^2 + qy + r = (y^2 + p/2 + m)^2 - (sy - t)^2
if s != 0 {
    t = q / (2 * s)
} else {
    t = cmplx.Sqrt(p*p/4 - r) // q = 0, a quadratic in y^2
}
y := [4]complex128{}
// y^2 - sy + (p/2 + m + t) = 0 and y^2 + sy + (p/2 + m - t) = 0
y[0], y[1] = quadratic(-s, p/2+m+t)
y[2], y[3] = quadratic(s, p/2+m-t)
```

Nghiệm có môđun lớn nhất khác 0 trừ khi $p = q = r = 0$. Chọn nó tránh việc chia cho một $s$ nhỏ.

::: example ex:kumm-ferrari (Một phương trình bậc bốn bằng phương pháp Ferrari)
Lấy $x^4 - 2x^2 - 8x - 3$, nên $p = -2$, $q = -8$ và $r = -3$. Đa thức bậc ba của @thm:kumm-quartic là
$$ R(z) = z^3 + 4z^2 + 16z + 64 = (z + 4)(z^2 + 16) , $$
với các nghiệm $-4$ và $\pm 4i$. Lấy $\theta_1 = -4$, nên $s_1 = 2$, và $\theta_2 = -4i$, nên $s_2 = \sqrt 2(1 + i)$. Khi đó $s_3 = -q/(s_1s_2) = 8/(2\sqrt 2(1 + i)) = \sqrt 2(1 - i)$. Phần 3 cho
$$ x_1 = 1 + \sqrt 2, \quad x_2 = 1 - \sqrt 2, \quad x_3 = -1 + i\sqrt 2, \quad x_4 = -1 - i\sqrt 2 . $$
Theo dạng của Ferrari, $m = -\theta_1/2 = 2$, $s = 2$ và $t = -2$. Hai phương trình bậc hai là $x^2 - 2x - 1$ và $x^2 + 2x + 3$, và tích của chúng là đa thức bậc bốn ban đầu.
:::

Tệp kiểm thử của gói kiểm tra @ex:kumm-bombelli và @ex:kumm-ferrari. Nó cũng so sánh các công thức với các nghiệm tìm bằng phương pháp Newton trên một số đa thức bậc ba và bậc bốn, đó là @exr:kumm-compute-formulas.

::: check chk:kumm-cubic-quartic
1. Tính $\delta^2$ cho $x^3 - 3x + 1$, và kiểm tra rằng nó là một bình phương trong $\mathbb{Q}$. Điều này nói gì về nhóm?
2. Tìm đa thức bậc ba $R$ của @thm:kumm-quartic cho $x^4 + 4x^2 + 2$, và các nghiệm của nó.
3. Những phần tử nào của $S_4$ giữ cố định $s_1 = x_1 + x_2$?
:::
