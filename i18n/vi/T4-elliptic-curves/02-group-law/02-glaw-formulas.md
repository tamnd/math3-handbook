---
title: Các công thức
source: content/T4-elliptic-curves/02-group-law/02-glaw-formulas.md
source_hash: "4aab643c"
translator: agent
reviewed_by: ""
---

Điểm thứ ba của một đường thẳng đến từ tổng các nghiệm của một đa thức bậc ba, nên tọa độ của $P + Q$ chỉ dùng bốn phép toán của trường.

## Dạng rút gọn

Cho $P_1 = (x_1, y_1)$ và $P_2 = (x_2, y_2)$ nằm trên $y^2 = x^3 + ax + b$, với $P_2 \neq -P_1$. Khi đó đường thẳng qua chúng là $y = \lambda x + \nu$ với
$$ \lambda = \frac{y_2 - y_1}{x_2 - x_1} \quad (x_1 \neq x_2), \qquad \lambda = \frac{3x_1^2 + a}{2y_1} \quad (P_1 = P_2) , $$
công thức thứ hai có được nhờ đạo hàm hàm ẩn, và $\nu = y_1 - \lambda x_1$. Thay đường thẳng vào phương trình. Đa thức bậc ba $x^3 + ax + b - (\lambda x + \nu)^2 = x^3 - \lambda^2 x^2 + \dots$ có các nghiệm $x_1$, $x_2$ và tọa độ $x$ của điểm thứ ba, $x_3$, và tổng của chúng là $\lambda^2$. Điểm thứ ba là $(x_3, \lambda x_3 + \nu)$, và tổng là điểm đối xứng của nó:
$$ x_3 = \lambda^2 - x_1 - x_2 , \qquad y_3 = -(\lambda x_3 + \nu) = \lambda(x_1 - x_3) - y_1 . $$ {#eq:glaw-short-add}
Khi $P_1 = P_2$, nghiệm $x_1$ là nghiệm kép, và $x_3 = \lambda^2 - 2x_1$.

::: example ex:glaw-three-p (Điểm 3P trên đường cong y^2 = x^3 - 2)
Trên $y^2 = x^3 - 2$, cho $P = (3, 5)$ và $2P = (129/100, -383/1000)$, như ở phần mở đầu chương. Dây cung qua hai điểm này có hệ số góc
$$ \lambda = \frac{-383/1000 - 5}{129/100 - 3} = \frac{-5383/1000}{-171/100} = \frac{5383}{1710} , $$
và $\nu = 5 - 3\lambda = -2533/570$. Khi đó @eq:glaw-short-add cho
$$ 3P = \left( \frac{164323}{29241}, \ -\frac{66234835}{5000211} \right) . $$
Các mẫu số là $29241 = 171^2$ và $5000211 = 171^3$. Các tử số tăng nhanh, và Chương 4 đo sự tăng trưởng này bằng độ cao.
:::

## Dạng đầy đủ

Trong đặc số 2, đường cong $y^2 = x^3 + ax + b$ luôn kỳ dị, và trong đặc số 2 hoặc 3 ta cần thêm các số hạng. Dạng đầy đủ, mà @sec:glaw-weierstrass nghiên cứu, là
$$ y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6 . $$ {#eq:glaw-long}
Với $x$ có trọng số 2 và $y$ có trọng số 3, hệ số $a_i$ có trọng số $i$. Đường cong có chuẩn dẫn 37, $y^2 + y = x^3 - x$, có $a_3 = 1$, $a_4 = -1$ và các hệ số còn lại bằng 0.

Luật nhóm được định nghĩa như trước, và các đường thẳng qua $O$ vẫn là các đường thẳng đứng. Một đường thẳng đứng $x = x_1$ cắt đường cong tại hai nghiệm của $y^2 + (a_1x_1 + a_3)y - (x_1^3 + a_2x_1^2 + a_4x_1 + a_6)$. Tổng của chúng là $-a_1x_1 - a_3$, nên phép lấy đối xứng trở thành $(x, y) \mapsto (x, -y - a_1x - a_3)$.

::: proposition prop:glaw-formulas (Các công thức cộng)
Cho $E$ là đường cong không kỳ dị @eq:glaw-long trên $K$, và cho $P_1 = (x_1, y_1)$ và $P_2 = (x_2, y_2)$ là các điểm của $E(K)$.

1. $-P_1 = (x_1, -y_1 - a_1x_1 - a_3)$.
2. Nếu $x_1 = x_2$ và $y_1 + y_2 + a_1x_2 + a_3 = 0$ thì $P_1 + P_2 = O$.
3. Ngược lại, đặt
$$ \lambda = \frac{y_2 - y_1}{x_2 - x_1} , \quad \nu = \frac{y_1x_2 - y_2x_1}{x_2 - x_1} \quad \text{if } x_1 \neq x_2 , $$
$$ \lambda = \frac{3x_1^2 + 2a_2x_1 + a_4 - a_1y_1}{2y_1 + a_1x_1 + a_3} , \quad \nu = \frac{-x_1^3 + a_4x_1 + 2a_6 - a_3y_1}{2y_1 + a_1x_1 + a_3} \quad \text{if } x_1 = x_2 . $$
Khi đó $P_1 + P_2 = (x_3, y_3)$ với
$$ x_3 = \lambda^2 + a_1\lambda - a_2 - x_1 - x_2 , \qquad y_3 = -(\lambda + a_1)x_3 - \nu - a_3 . $$
:::

::: proof
Phần 1 là phép tính ở trên, và phần 2 suy ra từ nó.

Với phần 3 khi $x_1 \neq x_2$, đường thẳng $y = \lambda x + \nu$ đi qua $P_1$ và $P_2$. Nếu $x_1 = x_2$ thì $P_2 = P_1$ theo phần 2, và $2y_1 + a_1x_1 + a_3 \neq 0$. Với $F$ là hiệu hai vế của @eq:glaw-long, tiếp tuyến tại $P_1$ có hệ số góc $-F_x/F_y$, chính là $\lambda$ trong phát biểu. Phương trình của đường cong biến $y_1 - \lambda x_1$ thành $\nu$ trong phát biểu.

Trong cả hai trường hợp, thay $y = \lambda x + \nu$ vào $F$. Kết quả là $-x^3 + (\lambda^2 + a_1\lambda - a_2)x^2 + \dots$, với các nghiệm $x_1$, $x_2$ và $x_3 = \lambda^2 + a_1\lambda - a_2 - x_1 - x_2$, và $P_1 * P_2 = (x_3, \lambda x_3 + \nu)$. Theo phần 1, điểm đối xứng của nó là $(x_3, -\lambda x_3 - \nu - a_1x_3 - a_3)$, và đó là $P_1 + P_2$.
:::

Với $a_1 = a_2 = a_3 = 0$, $a_4 = a$ và $a_6 = b$, mệnh đề cho lại @eq:glaw-short-add.

::: example ex:glaw-37a-multiples (Các bội đầu tiên trên đường cong có chuẩn dẫn 37)
Trên $y^2 + y = x^3 - x$, cho $P = (0, 0)$. Tiếp tuyến tại $P$ có $\lambda = -1$ và $\nu = 0$, nên $x_3 = 1$ và $y_3 = 1 - 0 - 1 = 0$, và $2P = (1, 0)$. Dây cung qua $P$ và $2P$ là $y = 0$, nên $x_3 = -1$ và $y_3 = -1$, và $3P = (-1, -1)$. @exr:glaw-37a-multiples tiếp tục đến $6P = (6, 14)$.
:::

Trên $\mathbb{F}_2$, đường cong $y^2 + y = x^3$ không kỳ dị, và các điểm $O$, $(0, 0)$, $(0, 1)$ của nó tạo thành một nhóm cyclic cấp 3.

## Thuật toán

Mệnh đề trên là một thuật toán chỉ dùng một phép nghịch đảo trong $K$.

::: algorithm alg:glaw-add (Phép cộng trên dạng đầy đủ)
Đầu vào: các hệ số $a_1, \dots, a_6$ và hai điểm $P_1, P_2$ của $E(K)$.
1. nếu $P_1 = O$ thì trả về $P_2$; nếu $P_2 = O$ thì trả về $P_1$
2. nếu $x_1 = x_2$ và $y_2 = -y_1 - a_1x_1 - a_3$ thì trả về $O$
3. nếu $x_1 = x_2$ thì $\lambda, \nu \gets$ các giá trị của tiếp tuyến trong @prop:glaw-formulas
4. ngược lại $\lambda, \nu \gets$ các giá trị của dây cung
5. $x_3 \gets \lambda^2 + a_1\lambda - a_2 - x_1 - x_2$
6. $y_3 \gets -(\lambda + a_1)x_3 - \nu - a_3$
7. trả về $(x_3, y_3)$
:::

Gói `ellcurve` chạy thuật toán này trên $\mathbb{Q}$ với các phân số chính xác và trên $\mathbb{F}_p$. Trên $\mathbb{Z}/n\mathbb{Z}$ với $n$ là hợp số, phép nghịch đảo có thể thất bại và để lộ một ước của $n$, và Chương 7 biến điều này thành phương pháp của Lenstra.

```go file=examples/T4/ellcurve/ellcurve.go region=add
var num, den, nu E // the line through P and Q is y = (num x + nu)/den
if f.Equal(P.X, Q.X) {
    if f.Equal(Q.Y, c.Neg(P).Y) {
        return c.O(), nil // Q = -P: the line is vertical
    }
    // Q = P: the tangent, of slope (3x^2 + 2a2 x + a4 - a1 y)/(2y + a1 x + a3)
    x, y := P.X, P.Y
    xx := f.Mul(x, x)
    num = f.Add(f.Mul(f.Int(3), xx), f.Mul(f.Int(2), f.Mul(c.A2, x)))
    num = f.Sub(f.Add(num, c.A4), f.Mul(c.A1, y))
    den = f.Add(f.Add(f.Mul(f.Int(2), y), f.Mul(c.A1, x)), c.A3)
    nu = f.Add(f.Neg(f.Mul(xx, x)), f.Mul(c.A4, x))
    nu = f.Sub(f.Add(nu, f.Mul(f.Int(2), c.A6)), f.Mul(c.A3, y))
} else {
    // the chord, of slope (y2 - y1)/(x2 - x1)
    num = f.Sub(Q.Y, P.Y)
    den = f.Sub(Q.X, P.X)
    nu = f.Sub(f.Mul(P.Y, Q.X), f.Mul(Q.Y, P.X))
}
inv, err := f.Inv(den)
if err != nil {
    return c.O(), err
}
lam := f.Mul(num, inv)
nu = f.Mul(nu, inv)
// x3 = lam^2 + a1 lam - a2 - x1 - x2 and y3 = -(lam + a1) x3 - nu - a3
x3 := f.Sub(f.Add(f.Mul(lam, lam), f.Mul(c.A1, lam)), f.Add(c.A2, f.Add(P.X, Q.X)))
y3 := f.Sub(f.Neg(f.Mul(f.Add(lam, c.A1), x3)), f.Add(nu, c.A3))
```

Phương thức `Mul` tìm $nP$ trong khoảng $2\log_2 n$ bước bằng cách nhân đôi lặp lại.

## Cùng quy tắc trên các số phức

N5 đã gặp luật nhóm dưới dạng phép cộng trên một xuyến. Ánh xạ $z \mapsto (\wp(z), \wp'(z))$ biến $\mathbb{C}/\Lambda$ lên $y^2 = 4x^3 - g_2x - g_3$ (@prop:ell-torus-curve). Phép thế $y = 2Y$ cho một dạng rút gọn, và một hệ số góc $m$ trở thành $\lambda = m/2$. Vậy @eq:glaw-short-add nói rằng
$$ x_3 = \frac{m^2}{4} - x_1 - x_2 , \qquad m = \frac{\wp'(z) - \wp'(w)}{\wp(z) - \wp(w)} , $$
với $x_1 = \wp(z)$ và $x_2 = \wp(w)$, trong đó $\wp(z) \neq \wp(w)$. Theo @thm:ell-addition, $x_3 = \wp(z + w)$. Dấu của $y$ cũng khớp: điểm thứ ba của đường thẳng là $\Phi(-z - w)$, và điểm đối xứng của nó là $\Phi(z + w)$ vì $\wp'$ là hàm lẻ. Vậy ánh xạ biến $z + w$ thành tổng của các điểm (@eq:ell-group-law).

::: check chk:glaw-formulas
1. Trên $y^2 = x^3 + 1$, hãy dùng @eq:glaw-short-add để cộng $(2, 3)$ và $(-1, 0)$.
2. Trên $y^2 + y = x^3 - x$, hãy tìm $-(1, 0)$ và $-(-1, -1)$.
3. Trên dạng đầy đủ, khi nào một điểm $(x_1, y_1)$ có cấp 2?
:::
