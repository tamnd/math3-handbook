---
title: Các số dựng được tạo thành một trường
source: content/A5-galois-theory/03-ruler-compass/02-rcc-field.md
source_hash: "bfc76b9c"
translator: agent
reviewed_by: ""
---

S16 đã chỉ ra rằng bốn phép tính và phép khai căn bậc hai biến các độ dài dựng được thành các độ dài dựng được (@thm:cns-field). Trước hết ta mở rộng điều này cho các số phức. Sau đó ta chứng minh chiều ngược lại: một bước dùng thước và compa không bao giờ làm được gì hơn việc khai một căn bậc hai.

## Tổng, tích và căn bậc hai

::: proposition prop:rcc-field (Các số dựng được tạo thành một trường) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Các số dựng được tạo thành một trường con của $\mathbb{C}$. Nếu $z$ là dựng được, thì cả hai căn bậc hai của $z$ và số phức liên hợp $\bar z$ cũng dựng được.
:::

::: proof
Trước hết cho $a$ và $b$ là các số thực dựng được. Nếu cả hai đều dương, thì $a + b$, $ab$, $a/b$ và $\sqrt a$ là các độ dài dựng được theo @thm:cns-field, và $\lvert a - b\rvert$ cũng vậy. Điểm $-a$ là điểm thứ hai mà đường tròn tâm 0 đi qua $a$ cắt trục thực. Vậy dấu không tốn gì, và các số thực dựng được tạo thành một trường con của $\mathbb{R}$ trong đó mọi phần tử dương có một căn bậc hai dựng được.

Bây giờ cho $z = a + bi$ và $w = c + di$ là dựng được, với $a, b, c, d$ thực. Theo @prop:rcc-coordinates, $a, b, c, d$ là dựng được. Các số
$$ z \pm w = (a \pm c) + (b \pm d)i, \qquad zw = (ac - bd) + (ad + bc)i, \qquad \frac1z = \frac{a}{a^2 + b^2} - \frac{b}{a^2 + b^2}\,i $$
có các tọa độ dựng được, nên chúng dựng được, và $\bar z = a - bi$ cũng vậy. Với căn bậc hai, cho $r = \sqrt{a^2 + b^2}$, một số thực dựng được. Đặt
$$ x = \sqrt{\frac{r + a}{2}}, \qquad y = \pm\sqrt{\frac{r - a}{2}} , $$
với dấu của $y$ bằng dấu của $b$ (dấu nào cũng được nếu $b = 0$). Cả hai biểu thức dưới dấu căn đều không âm, vì $r \geq \lvert a\rvert$, nên $x$ và $y$ là dựng được. Khi đó $x^2 - y^2 = a$ và $(2xy)^2 = r^2 - a^2 = b^2$ với $2xy$ cùng dấu với $b$, nên $(x + iy)^2 = a + bi$. Căn bậc hai còn lại là $-(x + iy)$.
:::

@fig:rcc-square-root cho thấy hai căn bậc hai trong mặt phẳng. Căn thực là phép dựng của S16 (@prop:cns-root) đặt trên các trục. Căn phức chia đôi góc và lấy căn bậc hai của độ dài, đó chính là công thức trên ở dạng cực.

::: figure fig:rcc-square-root {fig=a5-rcc-square-root width=0.95}
Trái: đường tròn có đường kính từ $-a$ tới 1 cắt trục ảo tại $i\sqrt a$, ở đây với $a = 2.5$. Đây là tam giác vuông của @prop:cns-root. Phải: một căn bậc hai của $z = re^{i\varphi}$ là $\sqrt r\,e^{i\varphi/2}$, được tạo ra bằng cách chia đôi góc và lấy căn bậc hai của độ dài.
:::

Mọi số hữu tỉ đều dựng được, vì $\mathbb{Q}$ là trường con nhỏ nhất của $\mathbb{C}$. Các số như $\sqrt{2 + \sqrt 3}$, $\sqrt[4]{5} = \sqrt{\sqrt 5}$ và $\sqrt{1 + i}$ cũng vậy.

## Một bước thêm vào nhiều nhất một căn bậc hai

Chiều ngược lại cần một trường ghi lại các tọa độ. Với một trường con $F$ của $\mathbb{R}$, ta nói một điểm nằm trên $F$ khi cả hai tọa độ của nó thuộc $F$.

::: proposition prop:rcc-new-point-degree (Một điểm mới có bậc 1 hoặc 2) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Cho $F$ là một trường con của $\mathbb{R}$, và giả sử mọi điểm ta đã có đều nằm trên $F$. Khi đó một điểm tạo ra sau thêm một bước nằm trên $F(\sqrt d)$ với một $d \in F$ nào đó, $d \geq 0$. Đặc biệt $[F(\sqrt d) : F]$ bằng 1 hoặc 2.
:::

::: proof
Đường thẳng qua hai điểm $(x_1, y_1)$ và $(x_2, y_2)$ nằm trên $F$ có phương trình
$$ (y_2 - y_1)(x - x_1) - (x_2 - x_1)(y - y_1) = 0 , $$
có dạng $ax + by = c$ với $a, b, c \in F$. Một đường tròn có tâm $(p, q)$ nằm trên $F$ và bán kính bằng khoảng cách giữa hai điểm nằm trên $F$ có $r^2 \in F$. Phương trình của nó $x^2 + y^2 - 2px - 2qy + (p^2 + q^2 - r^2) = 0$ có các hệ số thuộc $F$. Bây giờ xét ba trường hợp của @fig:rcc-moves.

Hai đường thẳng cắt nhau tại một điểm cho hai phương trình tuyến tính với hệ số thuộc $F$. Quy tắc Cramer giải chúng trong $F$, nên điểm đó nằm trên $F$ và lấy $d = 1$ là được.

Một đường thẳng $ax + by = c$ và một đường tròn. Giả sử $b \neq 0$; trường hợp $a \neq 0$ cũng vậy khi đổi chỗ $x$ và $y$. Thế $y = (c - ax)/b$ vào phương trình của đường tròn. Ta được $Ax^2 + Bx + C = 0$ với $A, B, C \in F$ và $A = 1 + a^2/b^2 \neq 0$. Một nghiệm thực là
$$ x = \frac{-B \pm \sqrt d}{2A}, \qquad d = B^2 - 4AC \geq 0 , $$
nên $x$ và sau đó $y$ thuộc $F(\sqrt d)$.

Hai đường tròn. Trừ hai phương trình của chúng cho nhau. Các số hạng $x^2 + y^2$ triệt tiêu và còn lại một phương trình tuyến tính trên $F$. Hai đường tròn có tâm khác nhau, vì các đường tròn cùng tâm hoặc trùng nhau hoặc không cắt nhau. Vậy phương trình tuyến tính không tầm thường, và nó là đường thẳng qua các giao điểm của chúng. Các điểm đó là giao điểm của đường thẳng này với một trong hai đường tròn, đó là trường hợp trước.

Cuối cùng, $\sqrt d$ là một nghiệm của $x^2 - d \in F[x]$. Vậy $[F(\sqrt d) : F] \leq 2$, với dấu bằng đúng khi $\sqrt d \notin F$.
:::

## Tháp mở rộng bậc hai

Một phép dựng là một chuỗi các bước, và mỗi bước tạo ra một mở rộng bậc 1 hoặc 2. Các bước bậc 1 không thay đổi gì, và các bước còn lại tạo thành một chuỗi các mở rộng bậc 2.

::: definition def:rcc-quadratic-tower (Tháp mở rộng bậc hai)
Một **tháp mở rộng bậc hai** là một chuỗi các trường con của $\mathbb{C}$
$$ \mathbb{Q} = K_0 \subset K_1 \subset \dots \subset K_n $$
với $[K_i : K_{i-1}] = 2$ với $i = 1, \dots, n$. Theo công thức tháp, $[K_n : \mathbb{Q}] = 2^n$.
:::

::: lean def:rcc-quadratic-tower
:::

Một mở rộng bậc 2 luôn được tạo ra bởi một căn bậc hai, miễn là $2 \neq 0$ trong trường. Cho $[L : K] = 2$ và lấy $\alpha \in L \setminus K$. Khi đó $L = K(\alpha)$, và $\alpha$ có một đa thức tối tiểu $x^2 + bx + c$ trên $K$. Hoàn thành bình phương, $(\alpha + b/2)^2 = b^2/4 - c$. Vậy $L = K(\sqrt d)$ với $d = b^2/4 - c \in K$, trong đó $\sqrt d$ ký hiệu $\alpha + b/2$.

::: theorem thm:rcc-tower (Dựng được nghĩa là một tháp căn bậc hai) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Một số phức $z$ là dựng được đúng khi có một tháp mở rộng bậc hai $\mathbb{Q} = K_0 \subset \dots \subset K_n$ với $z \in K_n$.
:::

::: proof
Cho $z = x + iy$ là dựng được, được tạo ra bởi một phép dựng có các điểm mới theo thứ tự là $P_1, \dots, P_m$, với $P_m = z$. Đặt $F_0 = \mathbb{Q}$, và cho $F_j$ là trường sinh trên $F_{j-1}$ bởi các tọa độ của $P_j$. Mỗi $F_j$ là một trường con của $\mathbb{R}$. Các điểm $0, 1, P_1, \dots, P_{j-1}$ nằm trên $F_{j-1}$, nên theo @prop:rcc-new-point-degree, $[F_j : F_{j-1}]$ bằng 1 hoặc 2. Bỏ đi các bước bậc 1. Phần còn lại là một tháp mở rộng bậc hai với đỉnh $F_m \subset \mathbb{R}$, và $x, y \in F_m$. Vì $F_m \subset \mathbb{R}$, trường $F_m(i)$ có bậc 2 trên $F_m$. Nó chứa $z$, nên nó kéo dài tháp thành một tháp có $z$ ở đỉnh.

Ngược lại, ta chứng minh bằng quy nạp theo $i$ rằng mọi phần tử của $K_i$ đều dựng được. Với $i = 0$ điều này đúng theo @prop:rcc-field, vì $K_0 = \mathbb{Q}$. Cho $i \geq 1$. Theo nhận xét trước định lý, $K_i = K_{i-1}(\sqrt d)$ với $d \in K_{i-1}$. Theo giả thiết quy nạp $d$ là dựng được, và $\sqrt d$ cũng vậy theo @prop:rcc-field. Mọi phần tử của $K_i$ có dạng $a + b\sqrt d$ với $a, b \in K_{i-1}$, nên nó dựng được theo @prop:rcc-field.
:::

Vậy các số dựng được tạo thành trường con nhỏ nhất của $\mathbb{C}$ đóng với phép khai căn bậc hai. @fig:rcc-tower đi theo một tháp lên ba tầng, với một điểm mới ở mỗi tầng.

::: figure fig:rcc-tower {fig=a5-rcc-tower width=0.95}
Trái: tháp $\mathbb{Q} \subset \mathbb{Q}(\sqrt 3) \subset \mathbb{Q}(\sqrt 3, \sqrt{2 + \sqrt 3}) \subset \mathbb{Q}(\sqrt 3, \sqrt{2 + \sqrt 3}, i)$, với bậc 2 ở mỗi bước. Phải: một điểm mới ở mỗi tầng: $\sqrt 3$, rồi $\sqrt{2 + \sqrt 3} = 2\cos 15^\circ$, rồi $e^{i\pi/12}$ trên đường tròn đơn vị.
:::

::: example ex:rcc-tower-15 (Góc 15 độ)
Theo công thức góc chia đôi, $\cos^2 15^\circ = \frac{1 + \cos 30^\circ}{2} = \frac{2 + \sqrt 3}{4}$. Vậy $2\cos 15^\circ = \sqrt{2 + \sqrt 3}$, và $2\sin 15^\circ = \sqrt{2 - \sqrt 3} = 1/\sqrt{2 + \sqrt 3}$, vì tích của hai biểu thức dưới dấu căn bằng 1. Lấy $K_1 = \mathbb{Q}(\sqrt 3)$ và $K_2 = K_1(\sqrt{2 + \sqrt 3})$. Vì $\sqrt{2 + \sqrt 3} = (\sqrt 6 + \sqrt 2)/2$, trường $K_2$ là $\mathbb{Q}(\sqrt 2, \sqrt 3)$, có bậc 4 trên $\mathbb{Q}$ (@ex:fext-degrees). Vậy $[K_2 : K_1] = 2$. Khi đó $K_3 = K_2(i)$ chứa $e^{i\pi/12} = \cos 15^\circ + i\sin 15^\circ$, và góc $15^\circ$ là dựng được.
:::

## Đọc một tháp từ một công thức

Một công thức gồm các căn bậc hai lồng nhau cho một tháp: liệt kê các căn bậc hai từ trong ra ngoài. Mỗi căn thuộc trường sinh bởi các căn đứng trước nó, nên mỗi bước có bậc 1 hoặc 2. Gói `construct` làm việc này.

::: algorithm alg:rcc-tower-check (Tháp của một căn bậc hai lồng nhau)
1. duyệt biểu thức từ trong ra ngoài
2. | tại mỗi căn bậc hai $\sqrt r$, bỏ qua nó nếu $r$ là bình phương của một số hữu tỉ hoặc đã gặp trước đó
3. | ngược lại thêm $r$ vào danh sách
4. trả về danh sách $r_1, \dots, r_k$ và cận $2^k$
:::

```go file=examples/A5/construct/construct.go region=tower
// Tower lists the radicands of the square roots that e needs, inner ones
// first, so that the i-th square root lies in the field generated over Q by
// the ones before it. A radicand that is the square of a rational number
// needs no step, and a radicand met twice is listed once. The degree of e
// over Q divides 2^k, where k is the length of the list.
func Tower(e Expr) []string {
    var out []string
    seen := map[string]bool{}
    var walk func(Expr)
    walk = func(e Expr) {
        switch x := e.(type) {
        case Bin:
            walk(x.L)
            walk(x.R)
        case Sqrt:
            walk(x.X)
            if n, ok := x.X.(Num); ok && rationalSquareRoot(n.R) {
                return
            }
            if s := x.X.String(); !seen[s] {
                seen[s] = true
                out = append(out, s)
            }
        }
    }
    walk(e)
    return out
}

// DegreeBound returns 2^k for the k steps of Tower(e).
func DegreeBound(e Expr) int { return 1 << len(Tower(e)) }

```

Trường $\mathbb{Q}(\sqrt{r_1}, \dots, \sqrt{r_k})$ xây theo thứ tự này là đỉnh của một chuỗi trong đó mỗi bước có bậc 1 hoặc 2. Vậy bậc của số đó trên $\mathbb{Q}$ chia hết $2^k$. Nó có thể nhỏ hơn, vì một căn bậc hai trong danh sách có thể đã thuộc trường đứng trước nó.

::: example ex:rcc-gauss-17 (Công thức của Gauss cho đa giác đều 17 cạnh)
Năm 1796, Gauss tìm ra rằng
$$ 16\cos\frac{2\pi}{17} = -1 + \sqrt{17} + \sqrt{34 - 2\sqrt{17}} + 2\sqrt{17 + 3\sqrt{17} - \sqrt{34 - 2\sqrt{17}} - 2\sqrt{34 + 2\sqrt{17}}} . $$
@alg:rcc-tower-check liệt kê bốn biểu thức dưới dấu căn: $17$, $34 - 2\sqrt{17}$, $34 + 2\sqrt{17}$ và biểu thức dài. Vậy cận là $2^4 = 16$, và phép thử `TestTowerHeptadecagon` kiểm tra giá trị tới chín chữ số. Bậc thực sự là 8. Tích của căn bậc hai thứ hai và thứ ba là $\sqrt{34^2 - 4 \cdot 17} = 8\sqrt{17}$, nên căn thứ ba thuộc trường của hai căn đầu. Chương 7 giải thích công thức này đến từ đâu.
:::

::: check chk:rcc-field
1. Viết $\sqrt{i}$ và $\sqrt{-3 + 4i}$ ở dạng $x + iy$ bằng công thức của @prop:rcc-field.
2. Một đường thẳng qua hai điểm nằm trên $F$ và đường tròn $x^2 + y^2 = 2$ cắt nhau. Các giao điểm của $y = x$ và đường tròn này nằm trên trường nào?
3. Cho một tháp mở rộng bậc hai có đỉnh chứa $\sqrt{1 + \sqrt 2}$.
:::
