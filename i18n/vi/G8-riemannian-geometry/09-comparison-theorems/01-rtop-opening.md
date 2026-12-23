---
title: "Bản lề trong các mặt phẳng mô hình"
source: content/G8-riemannian-geometry/09-comparison-theorems/01-rtop-opening.md
source_hash: "ffc54d9f"
translator: agent
reviewed_by: ""
---

## Các mặt phẳng mô hình

Với $k \in \mathbb{R}$, ta định nghĩa $M_k^2$ như sau. Nó là mặt cầu bán kính $\frac{1}{\sqrt{k}}$ nếu $k > 0$, là mặt phẳng $\mathbb{R}^2$ nếu $k = 0$, và là mặt phẳng hyperbolic với mêtric nhân với $\frac{1}{|k|}$ nếu $k < 0$. Nó đầy đủ, đơn liên và có độ cong hằng $k$. Quanh mỗi điểm, mêtric của nó là $dr^2 + \mathrm{sn}_k(r)^2 d\theta^2$, với $\mathrm{sn}_k$ từ @eq:rmet-sn. Đặt $D_k = \frac{\pi}{\sqrt{k}}$ với $k > 0$ và $D_k = \infty$ trong các trường hợp khác. Đây là đường kính của $M_k^2$. Ta dùng thêm hai hàm:
$$ \mathrm{cs}_k = \mathrm{sn}_k' , \qquad \mathrm{md}_k(r) = \int_0^r \mathrm{sn}_k(s) \, ds . $$ {#eq:rtop-md}
Vậy $\mathrm{cs}_1 = \cos$, $\mathrm{cs}_0 = 1$, $\mathrm{cs}_{-1} = \cosh$. Hơn nữa $\mathrm{md}_1(r) = 1 - \cos r$, $\mathrm{md}_0(r) = \frac{r^2}{2}$ và $\mathrm{md}_{-1}(r) = \cosh r - 1$. Lấy tích phân của $\mathrm{sn}_k'' = -k \, \mathrm{sn}_k$. Kết quả là
$$ \mathrm{cs}_k' = -k \, \mathrm{sn}_k , \qquad \mathrm{cs}_k + k \, \mathrm{md}_k = 1 . $$ {#eq:rtop-cs}
Vì $\mathrm{sn}_k > 0$ trên $(0, D_k)$, hàm $\mathrm{md}_k$ tăng ngặt trên $[0, D_k]$.

::: definition def:rtop-hinge (Bản lề)
Một **bản lề trắc địa** trong một đa tạp Riemann là một cặp đường trắc địa $\gamma \colon [0, a] \to M$ và $c \colon [0, b] \to M$ có tốc độ đơn vị, xuất phát từ cùng một điểm $q$. Góc của nó là góc $\alpha \in [0, \pi]$ giữa $\gamma'(0)$ và $c'(0)$, và khoảng cách giữa hai đầu mút của nó là $d(\gamma(a), c(b))$. Với $0 \le a, b \le D_k$, gọi $\operatorname{side}_k(a, b, \alpha)$ là khoảng cách giữa hai đầu mút của một bản lề trong $M_k^2$ có các cạnh $a$, $b$ và góc $\alpha$.
:::

Số $\operatorname{side}_k(a, b, \alpha)$ không phụ thuộc bản lề. Lý do là các phép quay của $M_k^2$ quanh một điểm tác động bắc cầu lên các hướng tại đó, và các phép đẳng cự tác động bắc cầu lên các điểm (@prop:rmet-models-symmetric).

::: proposition prop:rtop-cosines (Định lý côsin)
Cho $0 \le a, b \le D_k$ và $\alpha \in [0, \pi]$. Khi đó $c = \operatorname{side}_k(a, b, \alpha)$ thỏa mãn
$$ \mathrm{md}_k(c) = \mathrm{md}_k(a - b) + \mathrm{sn}_k(a) \, \mathrm{sn}_k(b) \, (1 - \cos\alpha) . $$ {#eq:rtop-cosines}
Cho $0 < a, b < D_k$. Khi $\alpha$ đi từ $0$ đến $\pi$, số $c$ tăng ngặt từ $|a - b|$ đến $\min(a + b, 2D_k - a - b)$.
:::

::: proof
Cho $k = 1$ và cho $q$ là một vectơ đơn vị. Theo @prop:rgeo-model-geodesics, hai đầu mút là $x = \cos a \, q + \sin a \, u$ và $y = \cos b \, q + \sin b \, w$, với các vectơ đơn vị $u, w \perp q$ và $\langle u, w \rangle = \cos\alpha$. Vậy
$$ \cos c = \langle x, y \rangle = \cos a \cos b + \sin a \sin b \cos\alpha = \cos(a - b) - \sin a \sin b \, (1 - \cos\alpha) . $$
Đây là khẳng định. Với $k = -1$, dùng $\cosh c = -\langle x, y \rangle$ trong $\mathbb{R}^{n,1}$ và cùng phép tính đó. Với $k = 0$, đó là định lý côsin của mặt phẳng, chia cho $2$. Nếu ta nhân mêtric với $\frac{1}{|k|}$, thì các độ dài được nhân với $|k|^{-1/2}$, và cả hai vế của @eq:rtop-cosines được nhân với $\frac{1}{|k|}$. Điều này cho các giá trị $k$ khác.

Vế phải tăng ngặt theo $\alpha$, nên $c$ cũng vậy. Với $\alpha = 0$, ta được $c = |a - b|$. Với $\alpha = \pi$, vế phải là $\mathrm{md}_k(a + b)$, theo công thức cộng. Nếu $a + b \le D_k$, thì $c = a + b$. Nếu không, $c = 2D_k - a - b$, vì $\mathrm{md}_k$ đối xứng quanh $D_k$ khi $k > 0$.
:::

Vậy với các cạnh $a, b \in (0, D_k)$ cho trước, mỗi số $c$ với $|a - b| \le c \le \min(a + b, 2D_k - a - b)$ ứng với đúng một góc, và ta gọi góc đó là $\angle_k(a, b, c)$. Đó là góc đối diện với cạnh $c$ trong tam giác của $M_k^2$ có các cạnh $a, b, c$.

Bây giờ cho đầu mút của cạnh $b$ chuyển động. Với $a$ và $\alpha$ cố định, hàm $\hat{y}(t) = \mathrm{md}_k(\operatorname{side}_k(a, t, \alpha))$ là
$$ \hat{y}(t) = \mathrm{md}_k(a - t) + \mathrm{sn}_k(a) (1 - \cos\alpha) \, \mathrm{sn}_k(t) . $$ {#eq:rtop-model-side}
Theo @eq:rtop-cs, nó là nghiệm của
$$ \hat{y}'' + k \hat{y} = 1 , \qquad \hat{y}(0) = \mathrm{md}_k(a) , \qquad \hat{y}'(0) = -\mathrm{sn}_k(a) \cos\alpha . $$ {#eq:rtop-model-ode}
Vậy trong mặt phẳng mô hình, khoảng cách từ một điểm, đo bằng $\mathrm{md}_k$ dọc theo một đường trắc địa, thỏa mãn một phương trình tuyến tính có hệ số hằng.

## Một chương trình cho mọi $k$

Với các cạnh nhỏ, @eq:rtop-cosines là một hiệu của hai số gần bằng nhau. Phương trình $\mathrm{md}_k(r) = 2 \, \mathrm{sn}_k(\frac{r}{2})^2$ loại bỏ hiệu này: nó cho
$$ \mathrm{sn}_k(\tfrac{c}{2})^2 = \mathrm{sn}_k(\tfrac{a - b}{2})^2 + \mathrm{sn}_k(a) \, \mathrm{sn}_k(b) \sin^2 \tfrac{\alpha}{2} . $$ {#eq:rtop-half}
Ta giải nó theo góc bằng $\mathrm{sn}_k(x)^2 - \mathrm{sn}_k(y)^2 = \mathrm{sn}_k(x + y) \, \mathrm{sn}_k(x - y)$.

::: algorithm alg:rtop-model (Bản lề và tam giác trong các mặt phẳng mô hình)
Đầu vào: số $k$, và hai cạnh $a$, $b$ với góc $\alpha$, hoặc ba cạnh $a$, $b$, $c$.

1. Để tìm cạnh thứ ba, tính $s = \mathrm{sn}_k(\frac{c}{2})$ từ @eq:rtop-half, rồi nghịch đảo hàm $\mathrm{sn}_k$ trên $[0, \frac{D_k}{2}]$.
2. Để tìm góc đối diện với $c$, tính $\sin^2 \frac{\alpha}{2} = \dfrac{\mathrm{sn}_k(\frac{c + a - b}{2}) \, \mathrm{sn}_k(\frac{c - a + b}{2})}{\mathrm{sn}_k(a) \, \mathrm{sn}_k(b)}$.
:::

```go file=examples/G8/comparison/model.go region=model

// Sn returns sn_k(t).
func Sn(k, t float64) float64 {
    switch r := math.Sqrt(math.Abs(k)); {
    case k > 0:
        return math.Sin(r*t) / r
    case k < 0:
        return math.Sinh(r*t) / r
    }
    return t
}

// Side returns side_k(a, b, g) for sides a, b of at most D_k.
func Side(k, a, b, g float64) float64 {
    u, v := Sn(k, (a-b)/2), math.Sin(g/2)
    s := math.Sqrt(u*u + Sn(k, a)*Sn(k, b)*v*v) // s = Sn(k, c/2)
    switch r := math.Sqrt(math.Abs(k)); {
    case k > 0:
        return 2 / r * math.Asin(min(1, r*s))
    case k < 0:
        return 2 / r * math.Asinh(r*s)
    }
    return 2 * s
}

// Angle returns the angle opposite c in the model triangle with the sides a, b, c.
func Angle(k, a, b, c float64) float64 {
    q := Sn(k, (c+a-b)/2) * Sn(k, (c-a+b)/2) / (Sn(k, a) * Sn(k, b))
    return 2 * math.Asin(math.Sqrt(max(0, min(1, q))))
}
```

::: example ex:rtop-hinges (Bản lề có các cạnh $1$, $1$ và góc $60°$)
Chương trình cho các khoảng cách giữa hai đầu mút $0.86851$, $1$ và $1.11633$ với $k = 1, 0, -1$, như trong @fig:rtop-opening. Với tam giác có ba cạnh $1$, nó cho các góc $69.465°$, $60°$ và $52.643°$. Vậy độ cong dương đưa hai đầu mút của một bản lề lại gần nhau, và làm cho các góc của một tam giác lớn lên.
:::

Bây giờ giả sử trên một đa tạp ta chỉ biết $K \ge k$. Có phải khoảng cách giữa hai đầu mút của mỗi bản lề không lớn hơn khoảng cách tương ứng trong $M_k^2$ không? Các trường Jacobi không biết gì về các điểm cắt, nên điều này không rõ ràng với các cạnh dài. Ta bắt đầu với các đường trắc địa ở gần nhau.

::: check chk:rtop-opening
1. Tìm $\operatorname{side}_1(\frac{\pi}{2}, \frac{\pi}{2}, \alpha)$ và $\operatorname{side}_1(\pi, t, \alpha)$.
2. Tính $\angle_0(3, 4, 5)$. Góc $\angle_1$ của các cạnh $0.3$, $0.4$, $0.5$ lớn hơn hay nhỏ hơn?
3. Kiểm tra @eq:rtop-model-ode với $k = 0$ bằng định lý côsin.
:::
