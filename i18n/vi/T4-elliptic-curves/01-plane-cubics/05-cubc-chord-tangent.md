---
title: Quy tắc dây cung và tiếp tuyến
source: content/T4-elliptic-curves/01-plane-cubics/05-cubc-chord-tangent.md
source_hash: "fc2cc75c"
translator: agent
reviewed_by: ""
---

Trên một đường bậc ba không kỳ dị, mọi đường thẳng qua hai điểm đều có một điểm thứ ba. Trên $\mathbb{Q}$ điểm này vẫn hữu tỉ, và cùng với $O$ nó cho một phép cộng, mà Chương 2 chứng minh là một luật nhóm.

## Điểm thứ ba

::: lemma lem:cubc-no-line (Một đường bậc ba không kỳ dị không chứa đường thẳng nào)
Cho $C : F = 0$ là một đường bậc ba phẳng không kỳ dị trên $K$. Khi đó không có đường thẳng nào nằm trong $C$, và $F$ không có nhân tử bậc 1 nào trên $\overline{K}$.
:::

::: proof
Giả sử đường thẳng $Z = 0$, sau một phép đổi tọa độ trên $\overline{K}$, nằm trong $C$; phép đổi tọa độ giữ cho $C$ không kỳ dị, vì gradient biến đổi theo một ma trận khả nghịch. Khi đó $F(X, Y, 0)$ bằng không trên tập vô hạn $\mathbb{P}^1(\overline{K})$, nên nó bằng 0 và $F = ZG$ với $G$ bậc 2. Đường thẳng $Z = 0$ cắt cônic $G = 0$ tại một điểm $R$ nào đó trên $\overline{K}$: hoặc đường thẳng nằm trong cônic, hoặc @thm:cubc-line-cubic cho hai điểm. Tại $R$, quy tắc tích cho $\nabla F(R) = G(R)\nabla Z + Z(R)\nabla G(R) = 0$, nên $R$ là một điểm kỳ dị của $C$.
:::

Cho $P$ và $Q$ là các điểm của một đường bậc ba không kỳ dị $C$, và $L$ là đường thẳng qua chúng, hoặc tiếp tuyến tại $P$ nếu $P = Q$. Theo bổ đề và @thm:cubc-line-cubic, $L$ cắt $C$ tại ba điểm tính cả bội, và $P$ cùng $Q$ chiếm hai trong số đó.

::: definition def:cubc-chord-tangent (Quy tắc dây cung và tiếp tuyến)
Cho $C$ là một đường bậc ba phẳng không kỳ dị và $L$ là đường thẳng qua các điểm $P$ và $Q$ của $C$, hoặc tiếp tuyến tại $P$ nếu $P = Q$. Liệt kê các điểm mà $L$ cắt $C$ trên $\overline{K}$, mỗi điểm lặp lại số lần bằng bội giao của nó, thành $P$, $Q$, $R$. Điểm $P * Q$ là điểm thứ ba $R$. Nếu $C$ là một đường bậc ba Weierstrass với điểm $O = [0 : 1 : 0]$ của nó, thì $P + Q = O * (P * Q)$. Phép dựng $P * Q$ và $P + Q$ là **quy tắc dây cung và tiếp tuyến**.
:::

Nếu đường thẳng tiếp xúc tại $P$ và $Q \neq P$ thì $P * Q = P$. Nếu $P$ là một điểm uốn thì $P * P = P$. Phép toán này đối xứng, $P * Q = Q * P$, và $P * (P * Q) = Q$, vì cùng một đường thẳng đi qua cả ba điểm.

## Điểm hữu tỉ vẫn hữu tỉ

::: theorem thm:cubc-rational-third (Điểm thứ ba là hữu tỉ)
Cho $C$ là một đường bậc ba phẳng không kỳ dị trên $K$, và cho $P$ và $Q$ là các điểm của $C$ có tọa độ trong $K$. Khi đó $P * Q$ có tọa độ trong $K$. Nếu $C$ là một đường bậc ba Weierstrass thì $P + Q$ cũng có tọa độ trong $K$.
:::

Chứng minh là @exr:cubc-rational-third-proof. Khi thu hẹp lên đường thẳng, vốn có phương trình trên $K$, $F$ là một dạng bậc ba hai biến trên $K$ với hai nghiệm đã biết, và chia cho chúng còn lại một nhân tử tuyến tính trên $K$. Vậy với $K = \mathbb{Q}$, quy tắc này là một phép toán trên $C(\mathbb{Q})$.

## Các công thức cho đường bậc ba Weierstrass

Cho $K$ là một trường với $2 \neq 0$ và $C : y^2 = x^3 + ax + b$ với $-4a^3 - 27b^2 \neq 0$, và cho $P = (x_1, y_1)$ và $Q = (x_2, y_2)$ là các điểm afin của $C$.

Theo @ex:cubc-weierstrass-infinity, đường thẳng qua $O$ và $(x_0, y_0)$ là đường thẳng đứng $x = x_0$. Vậy $O * (x_0, y_0) = (x_0, -y_0)$, ảnh phản xạ qua trục $x$. Theo @ex:cubc-o-flex, $O * O = O$. Bây giờ đến các trường hợp afin.

1. Nếu $x_1 = x_2$ và $y_1 = -y_2$, đường thẳng qua $P$ và $Q$ là thẳng đứng, hoặc với $P = Q$ và $y_1 = 0$ thì tiếp tuyến là thẳng đứng. Khi đó $P * Q = O$ và $P + Q = O * O = O$.
2. Trong trường hợp còn lại, cho $\lambda$ là hệ số góc của đường thẳng: $\lambda = (y_2 - y_1)/(x_2 - x_1)$ nếu $x_1 \neq x_2$, và $\lambda = (3x_1^2 + a)/(2y_1)$ nếu $P = Q$. Khi đó
$$ x_3 = \lambda^2 - x_1 - x_2 , \qquad y_3 = y_1 + \lambda(x_3 - x_1) , $$
và $P * Q = (x_3, y_3)$ và $P + Q = (x_3, -y_3)$.

Trong trường hợp 2, đường thẳng $y = \lambda x + \nu$ cho $x^3 + ax + b - (\lambda x + \nu)^2$, có tổng các nghiệm bằng $\lambda^2$; hệ số góc của tiếp tuyến là $-f_x/f_y$ (@thm:cubc-singular-test).

Vậy $P + O = O * (O * P) = P$, và $-P = O * P$ có $P + (-P) = O * O = O$.

Với phương trình tổng quát $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$, cùng lập luận đó cho $x_3 = \lambda^2 + a_1\lambda - a_2 - x_1 - x_2$, cùng $y_3$, và $O * (x_0, y_0) = (x_0, -y_0 - a_1x_0 - a_3)$.

::: example ex:cubc-e4-multiples (Các bội trên đường cong thứ tư)
Cho $P = (0, 0)$ trên $y^2 + y = x^3 - x$. Tại $P$, $f_x = f_y = 1$, nên tiếp tuyến là $y = -x$ với $\lambda = -1$. Vậy $x_3 = 1$, $y_3 = -1$, và $2P = O * (1, -1) = (1, 0)$ theo phép phản xạ $(x_0, y_0) \mapsto (x_0, -y_0 - 1)$. Dây cung qua $P = (0, 0)$ và $2P = (1, 0)$ là $y = 0$, cắt đường cong tại các điểm có $x^3 - x = 0$. Vậy $P * 2P = (-1, 0)$ và $3P = O * (-1, 0) = (-1, -1)$. @exr:cubc-e4-multiples tiếp tục tới $4P = (2, -3)$ và $5P = (1/4, -5/8)$.
:::

Trên $y^2 = x^3 + 17$, các điểm $(-2, 3)$ và $(-1, 4)$ cho $\lambda = 1$, $x_3 = 1 + 2 + 1 = 4$ và $y_3 = 3 + 6 = 9$ (@fig:cubc-chord-tangent).

::: figure fig:cubc-chord-tangent {fig=t4-cubc-chord-tangent width=0.8}
Quy tắc dây cung và tiếp tuyến trên $y^2 = x^3 + 17$. Đường thẳng qua $P = (-2, 3)$ và $Q = (-1, 4)$ cắt đường cong thêm một lần nữa tại $P * Q = (4, 9)$. Đường thẳng đứng qua $P * Q$, vốn đi qua $O$, cắt đường cong tại $P + Q = (4, -9)$.
:::

## Tính điểm thứ ba

Gói tính điểm thứ ba bằng một quy tắc chung cho dây cung và tiếp tuyến, không cần hệ số góc.

::: algorithm alg:cubc-third (Điểm thứ ba của một đường thẳng với một đường bậc ba)
1. đầu vào: một đa thức bậc ba $f(x, y)$ trên $\mathbb{Q}$ và các điểm afin $P$, $Q$ trên đường cong
2. nếu $P \neq Q$ thì đặt $d = Q - P$, ngược lại đặt $d = (-f_y(P), f_x(P))$, và dừng với một lỗi nếu $d = 0$
3. tính $g(t) = f(P + td)$ tại $t = 0, 1, 2, 3$
4. tìm các hệ số $c_3$ và $c_2$ của $t^3$ và $t^2$ trong $g$ từ các sai phân của bốn giá trị này
5. nếu $c_3 = c_2 = 0$ thì dừng với một lỗi, vì đường thẳng nằm trên đường cong; nếu chỉ có $c_3 = 0$ thì điểm thứ ba là điểm $[d_1 : d_2 : 0]$ ở vô cực
6. ngược lại, đặt $t_3 = -c_2/c_3 - 1$ cho một dây cung và $t_3 = -c_2/c_3$ cho một tiếp tuyến
7. trả về $P + t_3 d$
:::

Nghiệm thứ ba của $g$ bằng $-c_2/c_3$ trừ đi các nghiệm đã biết, là 0 và 1 hoặc 0 hai lần. Các giá trị là `math/big.Rat` chính xác:

```go file=examples/T4/cubic/cubic.go region=third
// Third returns the third point P * Q in which the line through the affine
// points P and Q, or the tangent at P if P = Q, meets the curve f = 0.
func Third(f Cubic, P, Q Point) (Point, error) {
    if P.IsInf() || Q.IsInf() {
        return Point{}, ErrInfinite
    }
    for _, R := range []Point{P, Q} {
        if v, _, _ := f.at(R.X, R.Y); v.Sign() != 0 {
            return Point{}, ErrOnCurve
        }
    }
    tangent := P.Equal(Q)
    var dx, dy *big.Rat
    if tangent {
        _, fx, fy := f.at(P.X, P.Y)
        if fx.Sign() == 0 && fy.Sign() == 0 {
            return Point{}, ErrSingular
        }
        dx, dy = new(big.Rat).Neg(fy), fx // the tangent f_x(x - a) + f_y(y - b) = 0
    } else {
        dx, dy = new(big.Rat).Sub(Q.X, P.X), new(big.Rat).Sub(Q.Y, P.Y)
    }
    var g [4]*big.Rat // g(0), g(1), g(2), g(3)
    for t := range 4 {
        x := new(big.Rat).Add(P.X, new(big.Rat).Mul(rat(int64(t)), dx))
        y := new(big.Rat).Add(P.Y, new(big.Rat).Mul(rat(int64(t)), dy))
        g[t], _, _ = f.at(x, y)
    }
    // finite differences: 6 c3 = g(3) - 3g(2) + 3g(1) - g(0), 2 c2 + 6 c3 = g(2) - 2g(1) + g(0)
    d3 := new(big.Rat).Sub(g[3], new(big.Rat).Mul(rat(3), g[2]))
    d3.Add(d3, new(big.Rat).Mul(rat(3), g[1])).Sub(d3, g[0])
    d2 := new(big.Rat).Sub(g[2], new(big.Rat).Mul(rat(2), g[1]))
    d2.Add(d2, g[0])
    c3 := new(big.Rat).Quo(d3, rat(6))
    c2 := new(big.Rat).Quo(new(big.Rat).Sub(d2, d3), rat(2))
    if c3.Sign() == 0 {
        if c2.Sign() == 0 {
            return Point{}, ErrLine // g has the roots 0, 1 or 0, 0 and degree < 2
        }
        return Point{dx, dy, rat(0)}, nil // the third point is at infinity
    }
    t3 := new(big.Rat).Neg(new(big.Rat).Quo(c2, c3)) // the sum of the roots
    if !tangent {
        t3.Sub(t3, rat(1))
    }
    x := new(big.Rat).Add(P.X, new(big.Rat).Mul(t3, dx))
    y := new(big.Rat).Add(P.Y, new(big.Rat).Mul(t3, dy))
    return Affine(x, y), nil
}
```

Các phép thử kiểm tra tiếp tuyến tại $(3, 5)$ trên đường cong thứ nhất, cho $(129/100, 383/1000)$, và điểm $(4, 9)$ của hình vẽ. `Add` hợp `Third` với $O * R$. Phép toán $+$ giao hoán với phần tử không $O$; nó cũng kết hợp, và đó là định lý của Chương 2.

::: check chk:cubc-chord-tangent
1. Trên $y^2 = x^3 + 1$, tìm $(0, 1) * (2, 3)$ và $(0, 1) + (2, 3)$.
2. Trên $y^2 = x^3 - x$, tìm $(0, 0) + (0, 0)$ và $(1, 0) + (-1, 0)$.
3. Chứng minh rằng $P * Q = P$ khi đường thẳng qua $P$ và $Q \neq P$ tiếp xúc với đường cong tại $P$.
:::
