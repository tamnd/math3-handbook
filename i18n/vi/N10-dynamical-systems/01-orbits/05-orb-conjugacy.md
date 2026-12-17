---
title: Liên hợp
source: content/N10-dynamical-systems/01-orbits/05-orb-conjugacy.md
source_hash: "e45f0516"
translator: agent
reviewed_by: ""
---

Hai ánh xạ có thể là cùng một ánh xạ nhìn qua các hệ tọa độ khác nhau. Khi đó mọi phát biểu về các quỹ đạo của ánh xạ này là một phát biểu về các quỹ đạo của ánh xạ kia. Mục này làm chính xác ý tưởng đó, và chỉ ra rằng ánh xạ lều, ánh xạ logistic với $\mu = 4$ và ánh xạ nhân đôi, theo nghĩa này, gần như là cùng một ánh xạ.

## Các ánh xạ liên hợp

::: definition def:orb-conjugacy (Liên hợp)
Cho $f \colon X \to X$ và $g \colon Y \to Y$ là các ánh xạ liên tục của các không gian mêtric. Một phép đồng phôi $h \colon X \to Y$ với
$$ h \circ f = g \circ h $$ {#eq:orb-conjugacy}
là một **liên hợp của ánh xạ** từ $f$ tới $g$, và khi đó $f$ và $g$ là các ánh xạ liên hợp. Một ánh xạ liên tục $h$ từ $X$ lên $Y$ thỏa @eq:orb-conjugacy là một **nửa liên hợp** từ $f$ tới $g$.
:::

Phương trình @eq:orb-conjugacy nói rằng hình vuông các ánh xạ giao hoán: đi từ $X$ tới $Y$ bằng $h$ rồi đi một bước bằng $g$ cũng giống như đi một bước bằng $f$ rồi đi bằng $h$. Vậy $g = h \circ f \circ h^{-1}$, và $g$ là $f$ được viết trong tọa độ $y = h(x)$. Theo quy nạp, $h \circ f^n = g^n \circ h$ với mọi $n \ge 0$, vì $h \circ f^{n+1} = h \circ f \circ f^n = g \circ h \circ f^n$. N4 dùng cùng ý tưởng này cho dòng, với một liên hợp tô pô biến các quỹ đạo của một dòng thành các quỹ đạo của dòng kia. Khi có một nửa liên hợp từ $f$ tới $g$, $g$ được gọi là một thừa số của $f$. Khi đó $g$ là một bản sao đơn giản hóa của $f$, trong đó một số điểm của $X$ đã được gộp lại.

::: theorem thm:orb-conjugacy-keeps (Những gì một liên hợp giữ lại)
Cho $h$ là một liên hợp từ $f \colon X \to X$ tới $g \colon Y \to Y$, và cho $x \in X$. Khi đó:

1. $h$ biến quỹ đạo thuận của $x$ lên quỹ đạo thuận của $h(x)$;
2. $x$ là một điểm tuần hoàn có chu kỳ nguyên tố $n$ của $f$ khi và chỉ khi $h(x)$ là một điểm như vậy của $g$, và $h$ biến $\operatorname{Per}_n(f)$ một đối một lên $\operatorname{Per}_n(g)$;
3. $h(\omega(x)) = \omega(h(x))$;
4. một điểm bất động $p$ của $f$ là điểm hút, hoặc điểm đẩy, khi và chỉ khi $h(p)$ là điểm hút, hoặc điểm đẩy, của $g$;
5. quỹ đạo thuận của $x$ trù mật trong $X$ khi và chỉ khi quỹ đạo thuận của $h(x)$ trù mật trong $Y$.
:::

::: proof
Với 1, $h(f^n(x)) = g^n(h(x))$ với mọi $n$. Với 2, vì $h$ là đơn ánh, $f^n(x) = x$ đúng khi và chỉ khi $h(f^n(x)) = h(x)$, tức là $g^n(h(x)) = h(x)$. Vậy $x$ và $h(x)$ có cùng các chu kỳ, và cùng chu kỳ nhỏ nhất. Với 5, một phép đồng phôi biến bao đóng của một tập lên bao đóng của ảnh của nó, nên nó biến tập trù mật thành tập trù mật, và nghịch đảo của nó cũng vậy. Phần 3 và 4 là @exr:orb-conjugacy-keeps.
:::

Một liên hợp chỉ là một phép đồng phôi, và nó không nhất thiết giữ đạo hàm. Các ánh xạ $x \mapsto 2x$ và $x \mapsto 3x$ của $(0, \infty)$ liên hợp với nhau qua một ánh xạ lũy thừa (@exr:orb-power-conjugacy), mặc dù đạo hàm của chúng khác nhau. Nếu $h$ là một vi phôi, các nhân tử của các chu trình được giữ lại. Thật vậy, lấy đạo hàm $h \circ f^n = g^n \circ h$ tại một điểm $x$ chu kỳ $n$ cho
$$ h'(x) \, (f^n)'(x) = (g^n)'(h(x)) \, h'(x) , $$
và $h'(x) \ne 0$. Vậy một liên hợp trơn là một quan hệ mạnh hơn, và chỉ một con số như một nhân tử cũng có thể chứng minh rằng hai ánh xạ không liên hợp trơn.

Một nửa liên hợp giữ lại ít hơn. Nó biến quỹ đạo thành quỹ đạo và điểm tuần hoàn thành điểm tuần hoàn, nhưng chu kỳ nguyên tố có thể giảm, vì hai điểm của một quỹ đạo có thể có cùng ảnh. Nó biến một quỹ đạo trù mật lên một quỹ đạo trù mật, vì $h(\overline{A}) \subseteq \overline{h(A)}$ và $h$ là toàn ánh.

## Ánh xạ lều và ánh xạ logistic

::: proposition prop:orb-tent-logistic (Lều và logistic)
Ánh xạ $h(x) = \sin^2(\pi x / 2)$ là một liên hợp từ ánh xạ lều $T$ tới ánh xạ logistic $L(x) = 4x(1 - x)$ trên $[0, 1]$.
:::

::: proof
Hàm $h$ tăng từ $h(0) = 0$ tới $h(1) = 1$, nên nó là một phép đồng phôi của $[0, 1]$. Với mọi $\theta$,
$$ L(\sin^2 \theta) = 4 \sin^2 \theta \cos^2 \theta = \sin^2(2\theta) . $$
Với $\theta = \pi x / 2$ điều này cho $L(h(x)) = \sin^2(\pi x)$. Với $x \le \frac12$ ta có $h(T(x)) = \sin^2(\pi x)$. Với $x \ge \frac12$ ta có $h(T(x)) = \sin^2(\pi (1 - x)) = \sin^2(\pi x)$. Vậy $h \circ T = L \circ h$.
:::

@fig:orb-tent-logistic vẽ ba ánh xạ và theo một điểm đi vòng quanh hình vuông. Với @thm:orb-conjugacy-keeps, mọi điều ta biết về ánh xạ lều chuyển sang $L$. Theo @sec:orb-periodic, $L$ có đúng $2^n$ điểm tuần hoàn chu kỳ $n$, với cùng các số $2, 2, 6, 12, 30, 54, \ldots$ điểm có chu kỳ nguyên tố $n$, và chúng trù mật trong $[0, 1]$. Chúng là các điểm $h(x)$ với $x$ là các điểm tuần hoàn của $T$. Ví dụ, điểm bất động $\frac23$ của $T$ đi tới $h(\frac23) = \sin^2(\pi/3) = \frac34$, đó là điểm bất động $1 - 1/\mu$ của $L$. Chu trình $2$ điểm $\{ \frac25, \frac45 \}$ của $T$ đi tới chu trình $2$ điểm $\{ \sin^2(\pi/5), \sin^2(2\pi/5) \} = \{ 0.3455, 0.9045 \}$ của $L$. Ta không hề giải phương trình bậc $4$ $L^2(x) = x$.

::: figure fig:orb-tent-logistic {fig=n10-orb-tent-logistic panels=3 width=1.0}
Liên hợp của @prop:orb-tent-logistic. (a) Ánh xạ lều $T$. (b) Phép đồng phôi $h(x) = \sin^2(\pi x / 2)$. (c) Ánh xạ logistic $L(x) = 4x(1 - x)$. Điểm $x = 0.3$ đi tới $T(x) = 0.6$, và tới $h(x) = 0.2061$; khi đó $L(h(x)) = h(T(x)) = 0.6545$.
:::

Các quỹ đạo của $L$ cũng thừa hưởng sự bất ổn định của ánh xạ lều. Ánh xạ lều nhân đôi các khoảng cách nhỏ, và $h$ thay đổi chúng theo một hệ số bị chặn ở xa hai đầu mút. Vậy hai quỹ đạo gần nhau của $L$ tách xa nhau nhanh, như trong hình (c) của @fig:orb-opening, nơi $\mu = 3.9$ gần $4$.

## Ánh xạ nhân đôi như một phủ

Ánh xạ lều là một thừa số của ánh xạ nhân đôi của đường tròn. Cho $k(x) = 1 - |2x - 1|$, công thức của $T$, giờ được đọc như một ánh xạ từ đường tròn $\mathbb{R}/\mathbb{Z}$ tới $[0, 1]$. Nó liên tục trên đường tròn, vì $k(x) \to 0 = k(0)$ khi $x \to 1$, và $k(x) = k(1 - x)$, nên nó là hai đối một, trừ tại $0$ và $\frac12$.

::: example ex:orb-tent-factor
Ta kiểm tra rằng $k \circ D = T \circ k$ trên $[0, 1)$. Với $x \le \frac12$ cả hai vế đều là $T(2x)$. Với $x > \frac12$ ta có $D(x) = 2x - 1$ và $k(x) = 2 - 2x = 1 - (2x - 1)$, và $T(1 - y) = T(y)$. Vậy $k$ là một nửa liên hợp từ $D$ tới $T$, nó gộp các điểm $x$ và $1 - x$. Hợp thành với $h$, nó cho nửa liên hợp $x \mapsto h(k(x)) = \sin^2(\pi x)$ từ $D$ tới $L$.
:::

Trong mặt phẳng, đường tròn là đường tròn đơn vị và ánh xạ nhân đôi là $z \mapsto z^2$, ánh xạ này nhân đôi góc. Ánh xạ $\sin^2(\pi x) = \frac12 (1 - \cos 2\pi x)$ chiếu điểm có góc $2\pi x$ lên trục hoành rồi đổi tỉ lệ. Khi đó đồng nhất thức $\cos 2\phi = 2 \cos^2 \phi - 1$ nói rằng hình chiếu của $z^2$ chỉ phụ thuộc vào hình chiếu của $z$, và đây là nửa liên hợp. Ánh xạ nhân đôi dễ nghiên cứu hơn $L$, vì các chữ số nhị phân của nó dịch chuyển (@eq:orb-doubling-binary). Chương 8 làm điều này chính xác bằng động lực học ký hiệu.

Phương pháp Newton cho $x^2 + 1$ cũng là ánh xạ nhân đôi dưới một dạng khác. Ánh xạ của nó là $N(x) = \frac12 (x - 1/x)$, và đồng nhất thức
$$ N(\cot \theta) = \frac{\cot^2 \theta - 1}{2 \cot \theta} = \cot 2\theta $$
nói rằng $x = \cot(\pi \theta)$ biến $N$ thành phép nhân đôi $\theta$. Hình (b) của @fig:orb-newton cho thấy một quỹ đạo, lang thang trên đường thẳng mà không dừng lại. @exr:orb-newton-doubling biến đồng nhất thức này thành một liên hợp.

::: check chk:orb-conjugacy
1. Tìm các điểm bất động của $L$ từ các điểm bất động $0$ và $\frac23$ của $T$ và từ $h$.
2. $x \mapsto 2x$ trên $\mathbb{R}$ có liên hợp với $x \mapsto x/2$ không? (Gợi ý: so sánh điểm bất động $0$ của hai ánh xạ.)
3. Hai ánh xạ liên hợp của $[0, 1]$ có cùng số điểm bất động. Điều đó có còn đúng với hai ánh xạ liên hệ với nhau bởi một nửa liên hợp không?
:::
