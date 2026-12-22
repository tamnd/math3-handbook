---
title: "Tính toán trong một đa tạp Hadamard"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/09-chad-computing.md
source_hash: "0f525e5a"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{H}^2$, mọi khoảng cách đều có công thức dạng đóng. Ta dùng mặt hyperboloid với dạng $\langle p, q \rangle_L = p_1 q_1 + p_2 q_2 - p_3 q_3$ và $\cosh d(p, q) = -\langle p, q \rangle_L$ (@ex:rmet-hyperbolic-distance). Với các điểm gần nhau, công thức này làm mất mọi chữ số có nghĩa, vì $\cosh d - 1 \approx \frac{1}{2} d^2$. Dạng của hiệu thì tốt hơn: $\langle p - q, p - q \rangle_L = 2 \cosh d - 2 = 4 \sinh^2 \frac{d}{2}$.

## Tam giác

Đặt $z = (0, 0, 1)$, và cho $x$ và $y$ cách nó các khoảng $a$ và $b$, với góc $\gamma$ giữa chúng. Khi đó $-\langle x, y \rangle_L$ là
$$ \cosh c = \cosh a \cosh b - \sinh a \sinh b \cos \gamma . $$ {#eq:chad-law}
Trừ $\cosh(a - b)$ ở cả hai vế và dùng $\cosh u - 1 = 2 \sinh^2 \frac{u}{2}$ và $1 - \cos \gamma = 2 \sin^2 \frac{\gamma}{2}$. Kết quả chỉ có các số hạng dương:
$$ \sinh^2 \tfrac{c}{2} = \sinh^2 \tfrac{a - b}{2} + \sinh a \sinh b \sin^2 \tfrac{\gamma}{2} . $$ {#eq:chad-half}
Để tính góc, đặt $s = \frac{1}{2}(a + b + c)$. Từ @eq:chad-law ta được $2 \sin^2 \frac{\gamma}{2} \sinh a \sinh b = \cosh c - \cosh(a - b) = 2 \sinh(s - a) \sinh(s - b)$. Theo cùng cách đó, $2 \cos^2 \frac{\gamma}{2} \sinh a \sinh b = \cosh(a + b) - \cosh c = 2 \sinh s \sinh(s - c)$. Thương là
$$ \tan^2 \tfrac{\gamma}{2} = \frac{\sinh(s - a) \sinh(s - b)}{\sinh s \sinh(s - c)} . $$ {#eq:chad-tangent}
Trong mặt phẳng, cũng công thức này đúng khi bỏ các chữ $\sinh$.

::: algorithm alg:chad-triangle (Tam giác hyperbolic)
Đầu vào: hai cạnh $a, b > 0$ và góc $\gamma \in (0, \pi)$ giữa chúng.

1. Tính $c$ từ @eq:chad-half.
2. Tính hai góc còn lại từ @eq:chad-tangent, với các chữ được đổi chỗ.
3. Với tam giác so sánh, dùng dạng phẳng của @eq:chad-tangent với cùng $a, b, c$.
:::

```go file=examples/G8/hadamard/hadamard.go region=triangle
// ThirdSide returns the side opposite the angle gamma between the sides a and b.
func ThirdSide(a, b, gamma float64) float64 {
    u, v := math.Sinh((a-b)/2), math.Sin(gamma/2)
    return 2 * math.Asinh(math.Sqrt(u*u+math.Sinh(a)*math.Sinh(b)*v*v))
}

// Angles returns the angles opposite the sides a, b, c, which satisfy the strict triangle inequalities. With f = sinh
// they belong to the hyperbolic triangle, and with f(x) = x to the plane triangle.
func Angles(f func(float64) float64, a, b, c float64) [3]float64 {
    s := (a + b + c) / 2
    fs, fa, fb, fc := f(s), f(s-a), f(s-b), f(s-c)
    half := func(x, y, z float64) float64 { return 2 * math.Atan(math.Sqrt(y*z/(fs*x))) }
    return [3]float64{half(fa, fb, fc), half(fb, fc, fa), half(fc, fa, fb)}
}
```

Với $a = b = 1$ và $\gamma = 60°$, chương trình cho $c = 1.11633$. Một phép thử lấy $1000$ bộ ba điểm ngẫu nhiên, bỏ qua $16$ bộ gần như nằm trên một đường trắc địa, và lấy mười dây cung trong mỗi tam giác còn lại. Nó kiểm tra rằng không góc nào và không dây cung nào lớn hơn góc hoặc dây cung tương ứng trong tam giác so sánh.

## Tâm của một tập hữu hạn

Tâm trong @prop:chad-ball là điểm mà tại đó khoảng cách lớn nhất là nhỏ nhất. Hàm $F$ không trơn, nhưng một quy tắc đơn giản vẫn hội tụ: đi về phía một điểm xa nhất, với các bước ngày càng nhỏ.

::: algorithm alg:chad-centre (Quy tắc điểm xa nhất)
Đầu vào: một tập hữu hạn $A \subset H$ khác rỗng, một điểm $c_1 \in H$, và một sai số $\varepsilon > 0$.

1. Gọi $R$ là khoảng cách lớn nhất từ $c_1$ đến một điểm của $A$.
2. Với $i = 1, 2, \dots$, tìm một điểm $a_i$ của $A$ xa $c_i$ nhất. Gọi $c_{i+1}$ là điểm ở phần $\frac{1}{i + 1}$ của đường trắc địa từ $c_i$ đến $a_i$.
3. Dừng ngay khi $i \ge (R/\varepsilon)^2$, và trả về $c_i$.
:::

::: proposition prop:chad-rate (Sai số)
Cho $c$ là tâm và $r$ là bán kính của $A$. Các điểm của @alg:chad-centre thỏa mãn
$$ d(c_i, c)^2 \le \frac{d(c_1, c)^2 + (i - 1) r^2}{i^2} . $$ {#eq:chad-rate}
Vậy điểm được trả về có $d(c_i, c) \le \varepsilon$. Nếu $c_1 \in A$, thì $d(c_i, c)^2 \le r^2/i$.
:::

::: proof
Đặt $e_i = d(c_i, c)$ và $t = \frac{1}{i + 1}$. Ta có $d(c, a_i) \le r$, và $d(c_i, a_i)^2 = F(c_i) \ge r^2 + e_i^2$ theo @eq:chad-centre. Vậy @eq:chad-cat0 cho điểm $c$ và đường trắc địa từ $c_i$ đến $a_i$ cho
$$ e_{i+1}^2 \le (1 - t) e_i^2 + t r^2 - t(1 - t)(r^2 + e_i^2) = (1 - t)^2 e_i^2 + t^2 r^2 . $$
Nhân với $(i + 1)^2$. Khi đó $(i + 1)^2 e_{i+1}^2 \le i^2 e_i^2 + r^2$, và tổng theo $i$ là @eq:chad-rate. Theo @eq:chad-centre, $r^2 + e_1^2 \le F(c_1) = R^2$. Vậy $e_i^2 \le \frac{R^2}{i}$, và số này không quá $\varepsilon^2$ khi dừng. Nếu $c_1 \in A$, thì $e_1 \le r$.
:::

```go file=examples/G8/hadamard/hadamard.go region=walk
// Farthest returns the index of a point of A with the greatest distance from c, and this distance.
func Farthest(A []Point, c Point) (k int, r float64) {
    for i, a := range A {
        if d := Dist(c, a); d > r {
            k, r = i, d
        }
    }
    return k, r
}

// Walk returns c and the next n steps of the farthest point rule for A. The step i goes the
// fraction 1/(i+1) of the way to a farthest point of A.
func Walk(A []Point, c Point, n int) []Point {
    out := []Point{c}
    for i := 1; i <= n; i++ {
        k, _ := Farthest(A, c)
        c = Along(c, A[k], 1/float64(i+1))
        out = append(out, c)
    }
    return out
}
```

Quy tắc chỉ cần các khoảng cách và các đường trắc địa, nên nó dùng được trong mỗi đa tạp Hadamard mà ta biết các đối tượng này. Với sai số $\varepsilon$, nó cần khoảng $(R/\varepsilon)^2$ bước. Hàm `Walk` nhận số bước làm đầu vào. Trong @fig:chad-centre (b), sai số thật nhỏ hơn cận rất nhiều, nhưng nó vẫn giảm chậm. Trong $\mathbb{H}^2$ còn có một phương pháp hữu hạn.

::: proposition prop:chad-support (Các điểm xác định hình cầu)
Cho $A \subset \mathbb{H}^2$ hữu hạn và có ít nhất hai điểm. Khi đó có hai hoặc ba điểm của $A$ có cùng hình cầu nhỏ nhất với $A$.
:::

::: proof
Cho $c$ là tâm và $r > 0$ là bán kính. Với mỗi $a \in A$ có $d(c, a) = r$, cho $u_a$ là vectơ đơn vị tại $c$ hướng về $a$. Giả sử $0$ không nằm trong bao lồi của các vectơ này, và cho $w \ne 0$ là điểm của bao lồi gần $0$ nhất. Theo @eq:chad-projection trong $T_c\mathbb{H}^2$, ta có $|u_a|^2 \ge |w|^2 + |w - u_a|^2$, nên $\langle w, u_a \rangle \ge |w|^2 > 0$ với mọi vectơ đó. Theo biến phân bậc nhất, các khoảng cách đến các điểm này giảm nếu $c$ di chuyển theo hướng $w$, còn các điểm khác vẫn ở các khoảng cách nhỏ hơn $r$. Điều này mâu thuẫn với cách chọn $c$.

Vậy $0$ nằm trong bao lồi. Bao lồi này là một đoạn thẳng hoặc một đa giác có các đỉnh trong số các vectơ $u_a$. Một đa giác có thể được cắt thành các tam giác có cùng các đỉnh đó. Vậy $0$ là một tổ hợp của hai hoặc ba vectơ trong số đó với các hệ số dương. Một vectơ thì không đủ, vì $|u_a| = 1$. Cho $S$ là tập gồm hai hoặc ba điểm này. Với $z \ne c$, đặt $w = \exp_c^{-1}(z)$. Có một $a \in S$ với $\langle w, u_a \rangle \le 0$, và khi đó $d(z, a)^2 \ge d(z, c)^2 + r^2 > r^2$ theo @thm:chad-cosine. Vậy $c$ cũng là tâm của $S$, với cùng bán kính.
:::

Với hai điểm, tâm là trung điểm, tức là $p + q$ chia cho độ dài của nó. Tâm $x$ của ba điểm $p, q, s$ trên biên thỏa mãn $\langle x, p \rangle_L = \langle x, q \rangle_L = \langle x, s \rangle_L$. Vậy $x$ là một bội của vectơ trực giao với $p - q$ và $p - s$ đối với dạng $\langle , \rangle_L$. Hàm `Ball` của gói chương trình bắt đầu với một tập $S$ gồm một điểm của $A$. Trong mỗi vòng, nó thêm vào $S$ một điểm của $A$ xa tâm của $S$ nhất, rồi chỉ giữ lại hai hoặc ba điểm xác định hình cầu. Hình cầu cũ không chứa điểm mới, nên bán kính tăng trong mỗi vòng. Do đó không tập $S$ nào lặp lại, và phương pháp dừng. Trong @exr:chad-hundred-centres, bạn so sánh phương pháp này với @alg:chad-centre.

::: check chk:chad-computing
1. Điều gì xảy ra với $\gamma$ trong @eq:chad-tangent nếu $c$ tiến đến $a + b$?
2. Với $R = 1$ và $\varepsilon = 0.01$, @alg:chad-centre cần bao nhiêu bước?
3. Cho $A$ có hai điểm, và cho $c_1$ là một trong hai điểm đó. Điểm $c_2$ có phải là tâm không? Còn $c_3$ thì sao?
:::
