---
title: "Ba hay bốn"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/06-genf-examples.md
source_hash: "ce018f95"
translator: agent
reviewed_by: ""
---

Trên $T^2$ hai định lý cho ba và bốn điểm bất động. Mục này cho các ánh xạ có đúng các số này, và nó tìm các điểm bất động của một chuyển động lớn bằng một chương trình.

## Ba điểm tới hạn

Một hàm trên $T^2$ chỉ có các điểm tới hạn không suy biến thì có ít nhất bốn điểm tới hạn. Hàm $\cos 2\pi x + \cos 2\pi y$ có đúng bốn điểm. Để có ba, ta cần một điểm tới hạn suy biến. Cho
$$ f(x, y) = \sin \pi x \, \sin \pi y \, \sin \pi(x + y) . $$ {#eq:genf-three}
Nếu $x$ hoặc $y$ thay đổi $1$ đơn vị thì hai trong các thừa số đổi dấu. Vậy $f$ là một hàm trên $T^2$. Theo công thức sin của một tổng
$$ \partial_xf = \pi\sin \pi y \, \sin \pi(2x + y) , \qquad \partial_yf = \pi\sin \pi x \, \sin \pi(x + 2y) . $$ {#eq:genf-three-gradient}

::: example ex:genf-three (Ba điểm tới hạn)
*Có đúng ba điểm.* Cho cả hai đạo hàm bằng $0$. Nếu $\sin \pi y = 0$ thì $\sin \pi(x + 2y) = \sin \pi x$, nên $\sin^2 \pi x = 0$ và điểm này là $(0, 0)$. Điều tương tự đúng nếu $\sin \pi x = 0$. Trong trường hợp còn lại $2x + y$ và $x + 2y$ là các số nguyên. Vậy $x - y$ và $3x$ là các số nguyên, và các điểm là $(\frac13, \frac13)$ và $(\frac23, \frac23)$. Tại đó $f$ có các giá trị $\pm\frac38\sqrt3 = \pm.6495$. Đây là giá trị lớn nhất và giá trị nhỏ nhất của hàm.

*Điểm $(0, 0)$.* Ở gần $0$ ta có $f \approx \pi^3xy(x + y)$. Ba đường thẳng $x = 0$, $y = 0$ và $x + y = 0$ cắt lân cận thành sáu hình quạt, và $f$ dương và âm xen kẽ trên các hình quạt đó. Vậy $0$ là một điểm yên ngựa với ba thung lũng và ba sống núi, như trong @fig:genf-three. Một phép đổi biến tuyến tính đưa ba đường thẳng này đến ba đường thẳng tạo với nhau các góc bằng nhau. Ở đó dạng bậc ba là một bội của phần ảo của $(x + iy)^3$. Tại góc $\theta$, gradient của nó có hướng $\frac\pi2 - 2\theta$ hoặc hướng ngược lại, nên nó quay một góc $-4\pi$ dọc theo một đường tròn quanh $0$. *Chỉ số của trường*, tức là số vòng quay, bằng $-2$. Nó bằng $1$ tại điểm cực đại và tại điểm cực tiểu. Tổng $-2 + 1 + 1 = 0$ là đặc trưng Euler của mặt xuyến. Tại một điểm yên ngựa không suy biến, chỉ số của trường bằng $-1$, nên điểm yên ngựa này làm phần việc của hai điểm.
:::

::: figure fig:genf-three {fig=g16-genf-three width=0.95}
Hàm @eq:genf-three với ba điểm tới hạn. (a) Các đường mức của nó trên hình vuông $[-\frac12, \frac12]^2$, liền nét nơi $f > 0$ và nét đứt nơi $f < 0$. Các đường thẳng $f = 0$ gặp nhau tại điểm yên ngựa ở tâm. Các chấm đánh dấu điểm cực đại và điểm cực tiểu. (b) Gradient của $f$ ở gần $0$. Dọc theo một đường tròn quanh $0$, mũi tên quay hai vòng theo chiều ngược lại.
:::

::: proposition prop:genf-three (Đúng ba điểm bất động) {lean="none: Mathlib has no flows of Hamiltonian fields on the torus"}
Cho $0 < \varepsilon \le \frac15$, và cho $\varphi$ là dòng của $\varepsilon f$ trên $T^2$ tại thời điểm $1$, với $f$ từ @eq:genf-three. Khi đó $\varphi$ có đúng ba điểm bất động, đó là các điểm tới hạn của $f$. Chúng co rút được, và $(0, 0)$ suy biến.
:::

::: proof
Các điểm tới hạn là các quỹ đạo hằng. Cho $z(t)$ là phép nâng lên $\mathbb{R}^2$ của quỹ đạo của một điểm bất động. Theo @eq:genf-three-gradient độ dài của trường nhiều nhất là $\sqrt2\,\pi\varepsilon \le .89$. Vậy $z(1) - z(0)$ là một vectơ nguyên có độ dài nhỏ hơn $1$, và nó bằng $0$. Quỹ đạo này đóng trong mặt phẳng.

Các đạo hàm cấp hai của $f$ là $2\pi^2\sin \pi y\cos \pi(2x + y)$, $2\pi^2\sin \pi x\cos \pi(x + 2y)$ và $\pi^2\sin 2\pi(x + y)$, trong đó đạo hàm cuối là đạo hàm hỗn hợp. Vậy tổng các giá trị tuyệt đối trên mỗi hàng của ma trận của chúng nhiều nhất là $3\pi^2$, và số này chặn chuẩn của ma trận. Trường của $\varepsilon f$ có hằng số Lipschitz $L = 3\pi^2\varepsilon \le 5.93 < 2\pi$. Theo phần 1 của @exr:hflw-small-period mỗi quỹ đạo đóng không phải là một điểm có chu kỳ ít nhất là $2\pi/L > 1$. Vậy $z(t)$ là hằng.

Tại $(0, 0)$ mọi đạo hàm cấp hai của $f$ đều bằng $0$. Vậy phần tuyến tính của dòng tại đó là ánh xạ đồng nhất.
:::

Vậy cận $2n + 1$ của @thm:genf-arnold-torus là tốt nhất với $n = 1$. Điều này không mâu thuẫn với @thm:genf-nondegenerate-torus, vì một điểm là suy biến. Với dòng của $\varepsilon(\cos 2\pi x + \cos 2\pi y)$ với $0 < \varepsilon < 1/\pi^2$, @sec:hflw-opening đã tìm thấy đúng bốn điểm bất động. Chúng không suy biến, vì dòng tuyến tính tại mỗi điểm có tần số hoặc tốc độ $4\pi^2\varepsilon < 4 < 2\pi$. Tích của $n$ ánh xạ như vậy có $4^n$ điểm bất động trên $T^{2n}$, nên $4^n$ là tốt nhất với mọi $n$. Với $2n + 1$, ta chỉ chứng tỏ được điều này trên $T^2$.

## Các điểm bất động thuộc những lớp khác

::: example ex:genf-other-classes (Các quỹ đạo đi quanh mặt xuyến)
Cho $H = g(y)$ trên $T^2$. Dòng tại thời điểm $1$ là $(x, y) \mapsto (x + g'(y), y)$. Các điểm với $g'(y) = 0$ là các điểm bất động co rút được. Các điểm mà $g'(y)$ là một số nguyên $k \ne 0$ cũng bất động, nhưng quỹ đạo của chúng đi $k$ lần quanh mặt xuyến. Với $g = \frac3{4\pi}\sin 2\pi y$ ta có $g' = \frac32\cos 2\pi y$. Có hai đường tròn gồm các điểm bất động co rút được, tại $y = \frac14$ và $y = \frac34$. Bốn đường tròn với $\cos 2\pi y = \pm\frac23$ gồm các điểm bất động khác. Nếu $|g'| < 1$ thì không có điểm nào khác, nên không định lý nào có thể chặn dưới số các điểm đó.
:::

## Một chương trình cho các chuyển động lớn

Với các tích của các phép trượt, mỗi bước có một hàm $V_j$ tường minh. Gói `examples/G16/fixedpoints` tính $\mathcal{A}$ cùng với gradient @eq:genf-gradient và ma trận Hesse của nó. Đây là tác dụng rời rạc:

```go file=examples/G16/fixedpoints/fixedpoints.go region=action
// Action returns the discrete action of the closed broken path with the
// corners (x[j], y[j]), j = 0, ..., N-1.
func Action(steps []Step, x, y []float64) float64 {
    a := 0.0
    for j, s := range steps {
        k := (j + 1) % len(steps)
        a += y[j]*(x[k]-x[j]) - s(x[k], y[j]).V
    }
    return a
}
```

Chương trình bắt đầu phương pháp Newton tại các đường ứng với các điểm của một lưới.

Với chuyển động của @fig:genf-mixing có biên độ $a$ và lưới gồm $24^2$ điểm, chương trình tìm được:

| $a$ | $.1$ | $.2$ | $.3$ | $.4$ |
| --- | --- | --- | --- | --- |
| số điểm bất động co rút được tìm thấy | $4$ | $4$ | $12$ | $14$ |

Ở đây $n = 1$ và $N = 2$, nên các cận cho các chỉ số $1$, $2$, $3$ là $1$, $2$, $1$. Với $a = .4$ chương trình tìm được một điểm có chỉ số $0$, ba điểm có chỉ số $1$, sáu điểm có chỉ số $2$ và bốn điểm có chỉ số $3$. Tổng đan dấu $1 - 3 + 6 - 4$ bằng $0$. Chương trình không chứng minh rằng không có điểm nào khác. Định lý cho cận dưới với mọi chuyển động.

::: check chk:genf-examples
1. Chứng tỏ rằng $f(-x, -y) = -f(x, y)$ với hàm @eq:genf-three. Điều này nói gì về hai điểm cực trị?
2. Với những $c > 0$ nào thì dòng của $\frac{c}{2\pi}\sin 2\pi y$ tại thời điểm $1$ có các điểm bất động không co rút được?
3. Giả sử tổng đan dấu của các số điểm bất động, xếp theo chỉ số, bằng $0$. Vì sao khi đó số các điểm bất động là chẵn? Vì sao @prop:genf-three không mâu thuẫn với điều này?
:::
