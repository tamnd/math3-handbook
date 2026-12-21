---
title: "Tam giác và điểm"
source: content/T4-elliptic-curves/11-congruent-numbers/02-cnum-curve.md
source_hash: "a925ba08"
translator: agent
reviewed_by: ""
---

Chương 5 đã gửi một tam giác có diện tích $n$ tới một điểm của đường cong $y^2 = x^3 - n^2x$ (@sec:tdsc-examples). Mục này đưa ra ánh xạ theo chiều ngược lại, và nhờ đó biến câu hỏi “$n$ có là số đồng dư không?” thành câu hỏi “hạng của đường cong này có dương không?”.

::: definition def:cnum-curve (Đường cong số đồng dư)
Cho $n \geq 1$ là một số nguyên. Ta gọi đường cong sau đây là **đường cong số đồng dư** của $n$:
$$ E_n : y^2 = x^3 - n^2x = (x + n)\,x\,(x - n) . $$
:::

Ở đây $a = -n^2$ và $b = 0$, nên $4a^3 + 27b^2 = -4n^6 \neq 0$ và $E_n$ là một đường cong eliptic trên $\mathbb{Q}$, với $j = 1728$. Các điểm cấp 2 của nó là $T_1 = (0, 0)$, $T_2 = (n, 0)$ và $T_3 = (-n, 0)$, như trong Chương 3 (@prop:tors-order-two). Với một số hữu tỉ $k \neq 0$, phép co giãn $(x, y) \mapsto (k^2x, k^3y)$ là một phép đổi biến chấp nhận được (@def:glaw-change) từ $E_n$ sang $y^2 = x^3 - n^2k^4x$. Vậy nó là một đẳng cấu nhóm $E_n(\mathbb{Q}) \cong E_{nk^2}(\mathbb{Q})$ với các số nguyên $k$, khớp với phép co giãn các tam giác trong @sec:cnum-problem.

## Song ánh

Cho $\mathcal{T}_n$ là tập các bộ ba $(a, b, c) \in \mathbb{Q}^3$ với $a^2 + b^2 = c^2$ và $ab = 2n$. Các dấu được phép tùy ý. Vậy một tam giác có diện tích $n$ với các cạnh góc vuông $a \neq b$ cho tám bộ ba: $(\pm a, \pm b, \pm c)$ với hai cạnh góc vuông cùng dấu, và các bộ ba tương tự khi đổi chỗ hai cạnh góc vuông.

::: theorem thm:cnum-triangles-points (Tam giác và điểm)
Cho $n \geq 1$ là một số nguyên. Ánh xạ
$$ (a, b, c) \mapsto (x, y) = \left( \frac{nb}{c - a}, \ \frac{2n^2}{c - a} \right) $$ {#eq:cnum-to-point}
là một song ánh từ $\mathcal{T}_n$ lên tập các điểm $(x, y) \in E_n(\mathbb{Q})$ với $y \neq 0$. Ánh xạ ngược của nó là
$$ (x, y) \mapsto (a, b, c) = \left( \frac{x^2 - n^2}{y}, \ \frac{2nx}{y}, \ \frac{x^2 + n^2}{y} \right) . $$ {#eq:cnum-to-triangle}
Bộ ba dương khi và chỉ khi $y > 0$ và $x > n$. Hơn nữa, điểm $2(x, y)$ có hoành độ $x$ là $c^2/4$.
:::

::: proof
Ánh xạ được xác định. Vì $ab = 2n \neq 0$, ta có $b \neq 0$, nên $c^2 - a^2 = b^2 \neq 0$ và $c \neq a$. Đặt $x$ và $y$ như trong @eq:cnum-to-point. Vì $b^2 = (c - a)(c + a)$,
$$ x^2 - n^2 = n^2 \, \frac{b^2 - (c - a)^2}{(c - a)^2} = n^2 \, \frac{(c + a) - (c - a)}{c - a} = \frac{2an^2}{c - a} . $$
Vậy $x(x^2 - n^2) = 2abn^3/(c - a)^2 = 4n^4/(c - a)^2 = y^2$, nhờ $ab = 2n$. Điểm này nằm trên $E_n$, và $y \neq 0$.

Ánh xạ ngược được xác định. Cho $(x, y) \in E_n(\mathbb{Q})$ với $y \neq 0$, và định nghĩa $(a, b, c)$ bởi @eq:cnum-to-triangle. Khi đó
$$ a^2 + b^2 = \frac{(x^2 - n^2)^2 + 4n^2x^2}{y^2} = \frac{(x^2 + n^2)^2}{y^2} = c^2 , \qquad ab = \frac{2nx(x^2 - n^2)}{y^2} = 2n . $$

Hai ánh xạ là ngược của nhau. Bắt đầu từ $(x, y)$. Khi đó $c - a = 2n^2/y$, nên $2n^2/(c - a) = y$ và $nb/(c - a) = n \cdot (2nx/y) \cdot y/(2n^2) = x$. Bắt đầu từ $(a, b, c)$ và điểm $(x, y)$ của nó. Bước đầu tiên đã cho $x^2 - n^2 = 2an^2/(c - a) = ay$, nên $(x^2 - n^2)/y = a$. Tiếp theo, $2nx/y = 2n \cdot nb/(2n^2) = b$. Cuối cùng, $(x^2 + n^2)/y = a + 2n^2/y = a + (c - a) = c$.

Các dấu. Nếu $y > 0$, thì $c > 0$, và $b > 0$ khi và chỉ khi $x > 0$, còn $a > 0$ khi và chỉ khi $x^2 > n^2$. Vậy cả ba dương khi và chỉ khi $x > n$. Nếu $a, b, c > 0$, thì $c > a$, nên $y > 0$.

Phép nhân đôi. Theo @eq:tors-double-x với $a = -n^2$ và $b = 0$, điểm $2(x, y)$ có hoành độ $x$ là $(x^2 + n^2)^2/(4y^2) = c^2/4$.
:::

Vậy điểm của Chương 5, $(c^2/4, c(a^2 - b^2)/8)$, gấp đôi điểm của @eq:cnum-to-point. Ánh xạ mới chia đôi nó.

Lấy $n = 6$. Bộ ba $(3, 4, 5)$ cho $(6 \cdot 4/2, \ 72/2) = (12, 36)$. Bộ ba $(-3, -4, 5)$ cho $(-24/8, \ 72/8) = (-3, 9)$, điểm $P$ ở phần mở đầu của Chương 5 (@fig:tdsc-opening). Tám bộ ba của tam giác 3, 4, 5 cho tám điểm:

| Bộ ba | Điểm | Bộ ba | Điểm |
| --- | --- | --- | --- |
| $(3, 4, 5)$ | $(12, 36)$ | $(3, 4, -5)$ | $(-3, -9)$ |
| $(4, 3, 5)$ | $(18, 72)$ | $(4, 3, -5)$ | $(-2, -8)$ |
| $(-3, -4, 5)$ | $(-3, 9)$ | $(-3, -4, -5)$ | $(12, -36)$ |
| $(-4, -3, 5)$ | $(-2, 8)$ | $(-4, -3, -5)$ | $(18, -72)$ |

Các công thức cộng @eq:glaw-short-add cho $P + T_1 = (12, 36)$, $P + T_2 = (-2, -8)$ và $P + T_3 = (18, -72)$. Vậy tám điểm là $\pm P$ và $\pm(P + T_i)$, tức lớp ghép $\pm P + E_6[2]$. @fig:cnum-bijection vẽ hai ánh xạ.

::: figure fig:cnum-bijection {fig=t4-cnum-bijection width=0.95}
Trái: tam giác có các cạnh góc vuông $a = 3$, $b = 4$ và cạnh huyền $c = 5$, diện tích 6. Phải: đường cong $y^2 = x^3 - 36x$ với điểm $(12, 36)$. Mũi tên phía trên là ánh xạ @eq:cnum-to-point, $x = nb/(c - a)$ và $y = 2n^2/(c - a)$. Mũi tên phía dưới là ánh xạ ngược @eq:cnum-to-triangle.
:::

Sáu số đồng dư không có ước chính phương đầu tiên, với một điểm và các cạnh của tam giác mà điểm đó cho (giá trị tuyệt đối, cạnh góc vuông ngắn hơn đứng trước):

| $n$ | Điểm của $E_n$ | Các cạnh góc vuông | Cạnh huyền |
| --- | --- | --- | --- |
| 5 | $(-4, 6)$ | $3/2$, $20/3$ | $41/6$ |
| 6 | $(-2, 8)$ | $3$, $4$ | $5$ |
| 7 | $(25, 120)$ | $35/12$, $24/5$ | $337/60$ |
| 13 | $(-36/25, 1938/125)$ | $780/323$, $323/30$ | $106921/9690$ |
| 14 | $(112, 1176)$ | $8/3$, $21/2$ | $65/6$ |
| 15 | $(60, 450)$ | $4$, $15/2$ | $17/2$ |

## Thuật toán

::: algorithm alg:cnum-triangle (Tam giác và điểm)
Đầu vào: một số nguyên $n \geq 1$, và một bộ ba $(a, b, c)$ hoặc một điểm $(x, y)$, dưới dạng số hữu tỉ chính xác.
1. Sang điểm: kiểm tra $a^2 + b^2 = c^2$, $ab = 2n$ và $c \neq a$
2. | trả về $(nb/(c - a), \ 2n^2/(c - a))$
3. Sang tam giác: kiểm tra $y \neq 0$
4. | trả về $((x^2 - n^2)/y, \ 2nx/y, \ (x^2 + n^2)/y)$
:::

Gói `examples/T4/congruent` làm cả hai việc với `math/big.Rat`, nên không có phép làm tròn nào.

```go file=examples/T4/congruent/congruent.go region=triangle
// Point maps a triple with a^2 + b^2 = c^2, ab = 2n and c != a to the point
// (nb/(c - a), 2n^2/(c - a)) of E_n.
func Point(n int64, t Triangle) (x, y *big.Rat, err error) {
    if !t.Valid(n) || t.A.Cmp(t.C) == 0 {
        return nil, nil, ErrNotTriangle
    }
    d := sub(t.C, t.A)
    return quo(mul(rat(n), t.B), d), quo(rat(2*n*n), d), nil
}

// ToTriangle maps a point (x, y) of E_n with y != 0 to the triple
// ((x^2 - n^2)/y, 2nx/y, (x^2 + n^2)/y).
func ToTriangle(n int64, x, y *big.Rat) (Triangle, error) {
    if y.Sign() == 0 {
        return Triangle{}, ErrNotTriangle
    }
    x2, n2 := mul(x, x), rat(n*n)
    return Triangle{quo(sub(x2, n2), y), quo(mul(rat(2*n), x), y), quo(add(x2, n2), y)}, nil
}

```

## Số đồng dư và hạng

::: theorem thm:cnum-congruent-rank (Số đồng dư và hạng)
Cho $n \geq 1$ là một số nguyên. Khi đó $n$ là một số đồng dư khi và chỉ khi [[rank-of-elliptic-curve|hạng của đường cong eliptic]] $E_n(\mathbb{Q})$ dương.
:::

::: proof
Giả sử hạng dương, và cho $P$ là một điểm có cấp vô hạn. Khi đó $P$ không phải là $O$ hay một điểm cấp 2, nên $P = (x, y)$ với $y \neq 0$. Theo @thm:cnum-triangles-points, nó cho một bộ ba $(a, b, c) \in \mathcal{T}_n$, và $|a|$, $|b|$, $|c|$ là các cạnh của một tam giác vuông có diện tích $|ab|/2 = n$.

Ngược lại, giả sử $n$ là số đồng dư. Viết $n = mk^2$ với $m$ không có ước chính phương. Khi đó $m$ là số đồng dư, và $E_m(\mathbb{Q}) \cong E_n(\mathbb{Q})$, nên ta có thể giả sử $n$ không có ước chính phương. Cho $(a, b, c)$ là một tam giác có diện tích $n$. Quy đồng mẫu số rồi chia cho ước chung lớn nhất, ta được $(a, b, c) = q(A, B, C)$ với $q > 0$ hữu tỉ và $(A, B, C)$ là một bộ ba Pythagore nguyên thủy. Trong một bộ ba nguyên thủy, $C$ lẻ và $AB/2$ là một số nguyên (@thm:dio-pythagorean). Viết $q = r/s$ ở dạng tối giản. Khi đó
$$ ns^2 = r^2 \cdot \frac{AB}{2} , $$
nên $r^2$ chia hết $ns^2$, và vì $\gcd(r, s) = 1$, $r^2$ chia hết $n$. Vì $n$ không có ước chính phương, $r = 1$ và $c = C/s$.

Cho $P$ là điểm của $(a, b, c)$ theo @thm:cnum-triangles-points. Khi đó $y(P) \neq 0$, nên $2P \neq O$, và $x(2P) = c^2/4 = C^2/(4s^2)$. Đây không phải là một số nguyên, vì $C$ lẻ. Theo định lý Nagell-Lutz (@thm:tors-nagell-lutz), một điểm có cấp hữu hạn trên $y^2 = x^3 - n^2x$ có tọa độ nguyên. Vậy $2P$ có cấp vô hạn, và hạng dương.
:::

Vậy 5, 6 và 7 cho các đường cong có hạng dương. Theo chiều ngược lại, @prop:tdsc-x3-minus-x và @prop:tdsc-n2-n3 cho hạng 0 với $n = 1$, 2, 3. Với $n = 6$, chứng minh cho $2P$ với $x(2P) = 25/4$, không phải số nguyên, và đó chính là lập luận của Chương 5 gói trong một dòng. @exr:cnum-congruent-rank-proof đưa ra một chứng minh thứ hai qua định lý về phần xoắn của mục sau.

::: check chk:cnum-curve
1. Hãy tìm điểm của $E_6$ cho bởi bộ ba $(4, 3, 5)$, và đối chiếu nó với bảng.
2. Điểm $(-4, 6)$ nằm trên $E_5$. Hãy tìm bộ ba của nó, và kiểm tra rằng diện tích của nó bằng 5.
3. Vì sao định lý Nagell-Lutz không trực tiếp loại điểm nguyên $(-3, 9)$ của $E_6$ ra khỏi phần xoắn?
:::
