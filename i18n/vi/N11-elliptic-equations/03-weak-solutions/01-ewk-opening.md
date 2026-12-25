---
title: "Một bức tường bằng hai vật liệu"
source: content/N11-elliptic-equations/03-weak-solutions/01-ewk-opening.md
source_hash: "aaffdd8a"
translator: agent
reviewed_by: ""
---

## Thông lượng nhiệt là ẩn tốt hơn

Gọi $u(x)$ là nhiệt độ trong một bức tường ở trạng thái dừng, tại độ sâu $x \in (0, 1)$. Định luật Fourier nói rằng thông lượng nhiệt là $q = -A u'$, trong đó $A(x) > 0$ là độ dẫn nhiệt của vật liệu. Ở trạng thái dừng, lượng nhiệt đi vào mỗi lát bằng lượng nhiệt đi ra khỏi lát đó. Vậy $q$ có cùng một giá trị ở khắp nơi. Nếu $A$ và $u'$ thuộc lớp $C^1$, đây là phương trình $-(A u')' = 0$.

::: example ex:ewk-wall (Hai lớp)
Cho $A = 1$ trên $(0, \frac12)$ và $A = 4$ trên $(\frac12, 1)$, với $u(0) = 1$ và $u(1) = 0$. Trong một lớp có bề dày $w$, nhiệt độ giảm $\frac{qw}{A}$. Cộng lại, ta được
$$ 1 = q \Big( \frac{1/2}{1} + \frac{1/2}{4} \Big) = \frac58 \, q , \qquad q = 1.6 . $$
Tại chỗ nối, nhiệt độ là $1 - 0.8 = 0.2$. Độ dốc là $-1.6$ ở bên trái và $-0.4$ ở bên phải (@fig:ewk-opening).
:::

Các số $\frac wA$ cộng lại với nhau như các điện trở mắc nối tiếp. Đó là toàn bộ phép tính cho một bức tường có số lớp tùy ý.

::: algorithm alg:ewk-layers (Một bức tường nhiều lớp)
Đầu vào: các bề dày $w_i$ và các độ dẫn nhiệt $A_i$ của các lớp, và nhiệt độ ở hai đầu. Đầu ra: thông lượng $q$ và nhiệt độ tại các chỗ nối. Cộng các nhiệt trở $\frac{w_i}{A_i}$. Thông lượng là hiệu của hai nhiệt độ ở hai đầu chia cho tổng này. Trong mỗi lớp, nhiệt độ giảm $q \, \frac{w_i}{A_i}$.
:::

```go file=examples/N11/fem/fem.go region=layers
// Layers returns the flux through a wall of layers with the given widths and
// conductivities, and the temperatures at the ends of the layers.
func Layers(width, cond []float64, left, right float64) (float64, []float64) {
    resistance := 0.0
    for i := range width {
        resistance += width[i] / cond[i]
    }
    flux := (left - right) / resistance
    temp := []float64{left}
    for i := range width {
        temp = append(temp, temp[i]-flux*width[i]/cond[i])
    }
    return flux, temp
}
```

Theo nghĩa nào thì $u$ là nghiệm của phương trình $-(A u')' = 0$? Tại $x = \frac12$, cả $A$ lẫn $u'$ đều không có giá trị, nên nghĩa cổ điển không còn dùng được. Có hai ý tưởng giúp ta.

1. *Đòi hỏi phương trình đúng trong mỗi lớp và thêm một điều kiện tại chỗ nối.* Điều kiện đó là $u$ và $A u'$ liên tục. Cách này dùng được cho hai lớp. Nó không dùng được nếu $A$ chỉ đo được, vì khi đó không có chỗ nối nào.
2. *Thử phương trình.* Nhân với một hàm thử $\varphi$ rồi tích phân từng phần:
$$ \int_0^1 A u' \varphi' \, dx = 0 \qquad \text{với mọi } \varphi \in C_c^\infty(0, 1) . $$ {#eq:ewk-wall}
Cách này cần một đạo hàm của $u$, không cần đạo hàm nào của $A$, và không cần nói gì về các chỗ nối.

Hàm $u$ của @ex:ewk-wall thỏa mãn @eq:ewk-wall, vì $A u' = -1.6$ là hằng số và $\int_0^1 \varphi' \, dx = 0$. Ngược lại, @eq:ewk-wall nói rằng đạo hàm yếu của $A u'$ bằng $0$, nên thông lượng là hằng số theo @prop:esb-constant. Điều kiện tại chỗ nối đã nằm sẵn trong ý tưởng thứ hai. Ta không phải thêm nó vào.

::: check chk:ewk-opening
1. Ta đặt thêm một lớp thứ ba có bề dày $1$ và độ dẫn nhiệt $2$ vào sau bức tường của @ex:ewk-wall, và giữ nguyên nhiệt độ ở hai phía ngoài. Hãy tìm thông lượng mới.
2. Hàm $u$ nào là nghiệm của bài toán nếu ta viết phương trình thành $-A u'' = 0$ trong cả hai lớp, và đòi hỏi $u$ thuộc lớp $C^1$? Hàm này sai ở chỗ nào?
3. Cho $A$ đo được với $1 \le A \le 4$ trên $(0, 1)$. Hãy tìm một công thức cho nghiệm của @eq:ewk-wall trong $H^1(0, 1)$ với $u(0) = 1$ và $u(1) = 0$.
:::
