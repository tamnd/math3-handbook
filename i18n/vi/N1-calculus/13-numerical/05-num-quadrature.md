---
title: Công thức hình thang và công thức Simpson
source: content/N1-calculus/13-numerical/05-num-quadrature.md
source_hash: "92b698c5"
translator: agent
reviewed_by: ""
---

Phần lớn các tích phân không có công thức. Một tổng Riemann (@def:riemann-integral) cho một số từ hữu hạn giá trị của $f$, nhưng nó hội tụ chậm. Với $\int_1^2 dx/x = \ln 2$, tổng Riemann trái với $n$ phần bằng nhau có sai số $2.5 \cdot 10^{-3}$ khi $n = 100$ và $2.5 \cdot 10^{-4}$ khi $n = 1000$: thêm một chữ số tốn gấp mười lần số giá trị.

Trong mục này, $[a, b]$ được chia thành $n$ đoạn con có cùng độ rộng $h = (b - a)/n$, với các nút $x_k = a + kh$ và các giá trị $f_k = f(x_k)$ với $k = 0, \ldots, n$.

::: definition def:trapezoidal-rule (Công thức hình thang)
**Công thức hình thang** với $n$ đoạn con là
$$ T_n(f) = h \Bigl( \frac{f_0}{2} + f_1 + f_2 + \cdots + f_{n-1} + \frac{f_n}{2} \Bigr) . $$ {#eq:num-trapezoid}
:::

::: lean def:trapezoidal-rule
:::

Trên mỗi đoạn con, công thức thay $f$ bằng một dây cung, và diện tích dưới dây cung là hình thang $h(f_{k-1} + f_k)/2$. Với $f(x) = 1/x$ trên $[1, 2]$,
$$ T_2 = \frac12 \Bigl( \frac12 + \frac23 + \frac14 \Bigr) = \frac{17}{24} = 0.70833 , \qquad T_4 = \frac{1171}{1680} = 0.69702 , $$
và $\ln 2 = 0.69315$. Cả hai đều quá lớn, và @fig:num-trapezoid cho thấy lý do: đồ thị của $1/x$ lồi, nên mỗi dây cung nằm phía trên nó.

::: figure fig:num-trapezoid {fig=n1-trapezoid width=0.9}
Công thức hình thang cho $\int_1^2 dx/x$. (a) $T_2 = 17/24$. (b) $T_4 = 1171/1680$. Các dây cung nằm phía trên đồ thị lồi, nên cả hai tổng đều lớn hơn $\ln 2$. (c) Trọng số $w(t) = (t - c)(t - d)/2$ của @lem:num-trapezoid-panel trên một đoạn con $[c, d]$: nó bằng 0 tại hai đầu và âm ở giữa.
:::

**Công thức trung điểm** dùng giá trị của $f$ tại trung điểm của mỗi đoạn con thay cho các giá trị tại hai đầu mút của nó,
$$ M_n(f) = h \sum_{k=1}^n f\bigl(a + (k - \tfrac12) h\bigr) , $$
và @exr:num-midpoint chỉ ra rằng với $f$ lồi, công thức này cho giá trị nằm dưới tích phân, còn $T_n$ nằm trên tích phân.

Sai số trên một đoạn con có một công thức chính xác.

::: lemma lem:num-trapezoid-panel (Sai số trên một đoạn con)
Cho $f''$ liên tục trên $[c, d]$, đặt $h = d - c$ và $w(t) = (t - c)(t - d)/2$. Khi đó
$$ \int_c^d f(t)\,dt - \frac{h}{2} \bigl( f(c) + f(d) \bigr) = \int_c^d w(t) f''(t)\,dt , \qquad \int_c^d w(t)\,dt = -\frac{h^3}{12} . $$
:::

::: proof
Trọng số có $w(c) = w(d) = 0$, $w'(t) = t - (c + d)/2$ và $w'' = 1$. Lấy tích phân từng phần (@thm:integration-by-parts) hai lần, ta được
$$ \int_c^d w f'' = \bigl[ w f' \bigr]_c^d - \int_c^d w' f' = -\bigl[ w' f \bigr]_c^d + \int_c^d f = -\frac{h}{2} \bigl( f(d) + f(c) \bigr) + \int_c^d f , $$
vì $w'(d) = h/2$ và $w'(c) = -h/2$. Với công thức thứ hai, đổi biến $t = c + sh$: $\int_c^d w = \tfrac{h^3}{2} \int_0^1 s(s - 1)\,ds = -\tfrac{h^3}{12}$.
:::

::: lean lem:num-trapezoid-panel
:::

::: theorem thm:trapezoidal-error (Sai số của công thức hình thang)
Cho $f''$ liên tục trên $[a, b]$ với $\lvert f''(x) \rvert \le M_2$ với mọi $x$. Khi đó
$$ \Bigl\lvert T_n(f) - \int_a^b f \Bigr\rvert \le \frac{(b - a) h^2}{12} M_2 . $$ {#eq:num-trapezoid-error}
Nếu $f'' \ge 0$ trên $[a, b]$ thì $T_n(f) \ge \int_a^b f$.
:::

::: proof
Áp dụng @lem:num-trapezoid-panel cho mỗi đoạn con rồi cộng lại. Trên mỗi đoạn con, $w \le 0$, nên $\lvert \int w f'' \rvert \le M_2 \int \lvert w \rvert = M_2 h^3/12$ theo @thm:integral-properties. $n$ đoạn con cho $n M_2 h^3/12 = (b - a) h^2 M_2/12$. Nếu $f'' \ge 0$, mỗi $\int w f''$ không vượt quá 0, nên tích phân không vượt quá $T_n(f)$.
:::

::: lean thm:trapezoidal-error
:::

Sai số có cấp $h^2$. Với $1/x$ trên $[1, 2]$, ta có $f''(x) = 2/x^3 \le 2$, nên cận là $h^2/6$, và $n \ge 409$ đoạn con làm cận này nhỏ hơn $10^{-6}$.

::: algorithm alg:trapezoid (Công thức hình thang)
1. cho $f$, một khoảng $[a, b]$ và một số đoạn con $n \ge 1$
2. đặt $h = (b - a)/n$ và $s = (f(a) + f(b))/2$
3. với $k = 1, \ldots, n - 1$
4. | cộng $f(a + kh)$ vào $s$
5. trả về $h s$
:::

::: lean alg:trapezoid
:::

Một parabol đi qua ba điểm cho kết quả tốt hơn một dây cung. Trên đoạn con kép $[c - h, c + h]$, gọi $q$ là đa thức bậc không quá 2 trùng với $f$ tại $c - h$, $c$ và $c + h$. Một phép tính ngắn (@exr:num-exactness) cho
$$ \int_{c-h}^{c+h} q(t)\,dt = \frac{h}{3} \bigl( f(c - h) + 4 f(c) + f(c + h) \bigr) . $$ {#eq:num-simpson-panel}
Vế phải cũng chính xác với $f(t) = (t - c)^3$: cả hai vế bằng 0, vì hàm này lẻ quanh $c$. Vậy công thức chính xác với mọi đa thức bậc ba. Cộng trên các đoạn con kép ta được công thức tiếp theo.

::: definition def:simpson-rule (Công thức Simpson)
Với một số chẵn $n$ đoạn con, **công thức Simpson** là
$$ S_n(f) = \frac{h}{3} \bigl( f_0 + 4 f_1 + 2 f_2 + 4 f_3 + \cdots + 2 f_{n-2} + 4 f_{n-1} + f_n \bigr) , $$ {#eq:num-simpson}
với trọng số 4 tại các nút lẻ và trọng số 2 tại các nút chẵn nằm trong $(a, b)$.
:::

::: lean def:simpson-rule
:::

Với $1/x$ trên $[1, 2]$, $n = 2$ và $h = \tfrac12$, $S_2 = \tfrac16 (1 + \tfrac83 + \tfrac12) = \tfrac{25}{36} = 0.69444$, với sai số $1.3 \cdot 10^{-3}$ từ ba giá trị của $f$. @fig:num-simpson vẽ các parabol trên một khoảng dài hơn.

::: figure fig:num-simpson {fig=n1-simpson-parabolas width=0.85}
Công thức Simpson cho $\int_{1/2}^{5/2} dx/x = \ln 5 = 1.6094$. (a) Một parabol đi qua ba điểm của đồ thị; nó lệch khỏi đồ thị tới $0.24$, và $S_2 = 76/45 = 1.6889$. (b) Hai parabol; chúng lệch khỏi đồ thị ít hơn $0.1$, và $S_4 = 1.6222$.
:::

::: theorem thm:simpson-error (Sai số của công thức Simpson)
Cho $f$ có đạo hàm đến cấp bốn trên $[a, b]$, với $\lvert f^{(4)}(x) \rvert \le M_4$ với mọi $x$, và cho $n$ chẵn. Khi đó
$$ \Bigl\lvert S_n(f) - \int_a^b f \Bigr\rvert \le \frac{(b - a) h^4}{180} M_4 . $$ {#eq:num-simpson-error}
:::

::: proof
Lấy một đoạn con kép $[c - h, c + h]$, và với $0 \le t \le h$ đặt
$$ G(t) = \int_{c-t}^{c+t} f - \frac{t}{3} \bigl( f(c - t) + 4 f(c) + f(c + t) \bigr) . $$
Khi đó $G(h)$ là sai số của @eq:num-simpson-panel. Lấy đạo hàm ba lần, dùng @thm:ftc-first cho tích phân, ta được $G(0) = G'(0) = G''(0) = 0$ và
$$ G'''(t) = -\frac{t}{3} \bigl( f'''(c + t) - f'''(c - t) \bigr) . $$
Theo @thm:mean-value, $\lvert f'''(c + t) - f'''(c - t) \rvert \le 2t M_4$, nên $\lvert G'''(t) \rvert \le \tfrac23 t^2 M_4$. Vì $f'''$ khả vi, $G'''$ liên tục, và @thm:ftc-second cho $G''(t) = \int_0^t G'''$, nên $\lvert G''(t) \rvert \le \tfrac29 t^3 M_4$. Lấy tích phân thêm hai lần, ta được $\lvert G'(t) \rvert \le \tfrac1{18} t^4 M_4$ và $\lvert G(t) \rvert \le \tfrac1{90} t^5 M_4$. $n/2$ đoạn con kép cho nhiều nhất $\tfrac{n}{2} \cdot \tfrac{h^5}{90} M_4 = \tfrac{(b - a) h^4}{180} M_4$.
:::

::: lean thm:simpson-error
:::

Với $1/x$ trên $[1, 2]$, $f^{(4)}(x) = 24/x^5 \le 24$, và cận là $2h^4/15$. Chỉ cần $n = 20$ là cận đã nhỏ hơn $10^{-6}$, so với 409 đoạn con của công thức hình thang. @exr:num-simpson-sharp chứng minh rằng không thể làm hằng số $\tfrac1{180}$ nhỏ hơn.

::: algorithm alg:simpson (Công thức Simpson)
1. cho $f$, một khoảng $[a, b]$ và một số chẵn $n \ge 2$ đoạn con
2. đặt $h = (b - a)/n$ và $s = f(a) + f(b)$
3. với $k = 1, \ldots, n - 1$
4. | cộng $4 f(a + kh)$ vào $s$ nếu $k$ lẻ, và $2 f(a + kh)$ nếu $k$ chẵn
5. trả về $h s/3$
:::

::: lean alg:simpson
:::

Hàm Go cho công thức hình thang làm theo thuật toán.

```go file=examples/N1/quadrature/quadrature.go region=trapezoid
h := (b - a) / float64(n)
s := (f(a) + f(b)) / 2
for k := 1; k < n; k++ {
    s += f(a + float64(k)*h)
}
return h * s
```

Với $\int_1^2 dx/x$, phép thử in ra $n$, rồi $T_n$ và sai số của nó, rồi $S_n$ và sai số của nó:

```text
n=2  0.7083333333  1.5e-02  0.6944444444  1.3e-03
n=4  0.6970238095  3.9e-03  0.6932539683  1.1e-04
n=8  0.6941218504  9.7e-04  0.6931545307  7.4e-06
n=16  0.6933912022  2.4e-04  0.6931476528  4.7e-07
n=32  0.6932082083  6.1e-05  0.6931472103  3.0e-08
```

Các sai số giảm theo các hệ số khoảng 4 và 16 ở mỗi dòng, như @fig:num-quadrature-errors cho thấy.

::: figure fig:num-quadrature-errors {fig=n1-quadrature-errors width=0.7}
Sai số của $T_n$ và $S_n$ cho $\int_1^2 dx/x$, theo thang lôgarit, với $n$ từ 1 đến 128. Các đường nét đứt là các cận $h^2/6$ của @thm:trapezoidal-error và $2h^4/15$ của @thm:simpson-error. Mỗi lần nhân đôi $n$ chia sai số của công thức hình thang cho khoảng 4 và sai số của công thức Simpson cho khoảng 16.
:::

::: pitfall pit:num-smoothness (Các cận sai số cần đạo hàm)
Các cấp $h^2$ và $h^4$ đến từ các cận của $f''$ và $f^{(4)}$. Với $\int_0^1 \sqrt x\,dx = \tfrac23$, các đạo hàm không bị chặn gần 0. Sai số của $T_n$ với $n = 4, 16, 64$ là $-2.3 \cdot 10^{-2}$, $-3.1 \cdot 10^{-3}$, $-4.0 \cdot 10^{-4}$, và sai số của $S_n$ giảm theo cùng cách: cấp là $h^{1.5}$ cho cả hai công thức. Một phép đổi biến như $x = s^2$ thường loại bỏ được vấn đề này.
:::

::: check chk:num-quadrature
1. Tính $T_2$ và $S_2$ cho $\int_0^2 x^3\,dx = 4$. Giá trị nào chính xác, và vì sao?
2. @eq:num-trapezoid-error đòi hỏi bao nhiêu đoạn con để tính $\int_0^1 e^{-x^2}\,dx$ với sai số không quá $10^{-4}$? Dùng $\lvert f'' \rvert \le 2$ trên $[0, 1]$.
3. Với $f(x) = \sin x$ trên $[0, \pi]$, có $T_n(f) \ge \int_a^b f$ không?
:::
