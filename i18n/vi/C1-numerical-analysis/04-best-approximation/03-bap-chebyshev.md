---
title: Đa thức Chebyshev
source: content/C1-numerical-analysis/04-best-approximation/03-bap-chebyshev.md
source_hash: "25777257"
translator: agent
reviewed_by: ""
---

Công thức sai số của Chương 3 (@thm:itp-error) chứa đa thức nút $\ell(x) = (x - x_0) \cdots (x - x_n)$, một đa thức monic bậc $n + 1$. Để cận nhỏ với mọi hàm trơn $f$, ta nên chọn các nút sao cho $\lVert \ell \rVert_\infty$ nhỏ nhất có thể. Vậy ta hỏi: đa thức monic bậc $n$ nào có chuẩn max nhỏ nhất trên $[-1, 1]$? @fig:bap-monic so sánh hai ứng viên bậc 5.

::: figure fig:bap-monic {fig=c1-bap-monic width=0.75}
Hai đa thức monic bậc 5 trên $[-1, 1]$. Đa thức $x(x^2 - 1)(x^2 - \frac{1}{4})$ với các không điểm cách đều (màu đen) đạt $0.1135$ ở gần hai đầu. Đa thức $2^{-4} T_5$ (màu nhấn) nằm giữa các đường nét đứt $\pm \frac{1}{16}$ và chạm chúng tại sáu điểm (các chấm), luân phiên.
:::

Câu trả lời là đa thức thứ hai, một đa thức Chebyshev được co giãn. N3 gặp các đa thức này trong chứng minh định lý Weierstrass (@def:sw-chebyshev-polynomial); ở đây ta cần đại số của chúng.

## Định nghĩa và hệ thức truy hồi

::: definition def:bap-chebyshev-t (Đa thức Chebyshev)
Với $n \ge 0$, đa thức Chebyshev $T_n$ là hàm trên $[-1, 1]$ với
$$ T_n(\cos \theta) = \cos n\theta \qquad (0 \le \theta \le \pi) . $$ {#eq:bap-chebyshev-t}
:::

::: lean def:bap-chebyshev-t
:::

Vậy $T_0 = 1$ và $T_1 = x$. Đồng nhất thức $\cos (n + 1)\theta + \cos (n - 1)\theta = 2 \cos \theta \cos n\theta$ cho hệ thức truy hồi
$$ T_{n + 1}(x) = 2x \, T_n(x) - T_{n - 1}(x) \qquad (n \ge 1) . $$ {#eq:bap-chebyshev-rec}
Bằng quy nạp, $T_n$ là một đa thức bậc $n$ với hệ số cao nhất $2^{n - 1}$ khi $n \ge 1$, và $T_n$ chẵn hay lẻ theo $n$. Các đa thức đầu tiên là
$$ T_2 = 2x^2 - 1 , \qquad T_3 = 4x^3 - 3x , \qquad T_4 = 8x^4 - 8x^2 + 1 . $$
Hệ thức truy hồi cũng là cách tính $T_0(x), \dots, T_n(x)$ tại một điểm:

```go file=examples/C1/approx/approx.go region=chebyshev-recurrence
t := make([]float64, n+1)
t[0] = 1
if n > 0 {
    t[1] = x
}
for k := 1; k < n; k++ {
    t[k+1] = 2*x*t[k] - t[k-1]
}
return t
```

Phép kiểm thử của gói kiểm tra $T_n(\cos \theta) = \cos n\theta$ đến $10^{-13}$ với $n \le 20$ tại năm góc.

## Không điểm, cực trị và tính trực giao

Từ @eq:bap-chebyshev-t, $T_n$ có $n$ không điểm
$$ \xi_j = \cos \frac{(2j - 1)\pi}{2n} \qquad (j = 1, \dots, n) , $$ {#eq:bap-chebyshev-zeros}
và trên $[-1, 1]$ nó đạt các giá trị cực trị $\pm 1$ tại $n + 1$ điểm $\eta_j = \cos(j\pi/n)$, $j = 0, \dots, n$, với $T_n(\eta_j) = (-1)^{j}$. Các $\eta_j$ là các điểm Chebyshev của Chương 3 (@def:itp-chebyshev-points). @fig:bap-chebyshev-t cho thấy $T_1, \dots, T_5$ cùng các không điểm và cực trị của $T_5$.

::: figure fig:bap-chebyshev-t {fig=c1-bap-chebyshev-t width=0.75}
Các đa thức Chebyshev $T_1, \dots, T_4$ (màu xám) và $T_5$ (màu nhấn) trên $[-1, 1]$. Các vòng tròn rỗng là năm không điểm của $T_5$ và các chấm là sáu điểm cực trị của nó, nơi nó nhận các giá trị $\pm 1$ với dấu xen kẽ.
:::

Phép thế $x = \cos \theta$, $dx = -\sin \theta \, d\theta$, biến hàm trọng $(1 - x^2)^{-1/2}$ thành $d\theta$:
$$ \int_{-1}^{1} \frac{T_j(x) T_k(x)}{\sqrt{1 - x^2}} \, dx = \int_0^{\pi} \cos j\theta \cos k\theta \, d\theta = \begin{cases} 0 , & j \ne k , \\ \pi/2 , & j = k \ge 1 , \\ \pi , & j = k = 0 . \end{cases} $$ {#eq:bap-chebyshev-orth}
Vậy các $T_k$ là các đa thức trực giao với hàm trọng $(1 - x^2)^{-1/2}$ trên $(-1, 1)$, và @eq:bap-chebyshev-rec là hệ thức truy hồi ba số hạng của chúng (@thm:bap-three-term) nếu không kể phép co giãn. Các không điểm @eq:bap-chebyshev-zeros là thực, đơn và nằm trong $(-1, 1)$, như @prop:bap-zeros-real dự đoán.

Bên ngoài $[-1, 1]$, định nghĩa bằng côsin không còn dùng được, nhưng đa thức vẫn được xác định. Với $\lvert x \rvert \ge 1$,
$$ T_n(x) = \frac{1}{2} \Bigl( \bigl( x + \sqrt{x^2 - 1} \bigr)^{n} + \bigl( x - \sqrt{x^2 - 1} \bigr)^{n} \Bigr) , $$ {#eq:bap-chebyshev-outside}
vì cả hai vế thỏa mãn hệ thức truy hồi với cùng $T_0$ và $T_1$. Vậy $T_n(1.1) \approx \frac{1}{2} (1.558)^{n}$: bên ngoài khoảng, đa thức tăng theo hàm mũ. Chương 8 dùng sự tăng trưởng này để chặn sai số của phương pháp gradient liên hợp.

## Tính chất cực tiểu

::: theorem thm:bap-chebyshev-minimal (Tính chất cực tiểu của đa thức Chebyshev) {lean="none: Mathlib có các đa thức Chebyshev, nhưng không có tính chất cực tiểu của chúng trong chuẩn cực đại"}
Cho $n \ge 1$. Mọi đa thức monic $p$ bậc $n$ thỏa mãn
$$ \max_{-1 \le x \le 1} \lvert p(x) \rvert \ge 2^{1 - n} , $$
với dấu bằng khi $p = 2^{1 - n} T_n$.
:::

::: proof
Đa thức $t = 2^{1 - n} T_n$ là monic và $\lVert t \rVert_\infty = 2^{1 - n}$. Giả sử một đa thức monic $p$ có $\lVert p \rVert_\infty < 2^{1 - n}$, và đặt $q = t - p$. Vì cả hai đều monic, $\deg q \le n - 1$. Tại các điểm cực trị, $t(\eta_j) = (-1)^{j} 2^{1 - n}$ và $\lvert p(\eta_j) \rvert < 2^{1 - n}$, nên $q(\eta_j)$ khác không và có dấu $(-1)^{j}$. Các dấu xen kẽ tại $n + 1$ điểm $\eta_0 > \eta_1 > \dots > \eta_n$, nên theo định lý giá trị trung gian, $q$ có một không điểm trong mỗi khoảng trong $n$ khoảng giữa chúng. Một đa thức bậc không quá $n - 1$ có $n$ không điểm thì bằng $0$, nên $t = p$, mâu thuẫn với $\lVert p \rVert_\infty < \lVert t \rVert_\infty$.
:::

Định lý nói rằng $2^{1 - n} T_n$ là một đa thức monic có chuẩn nhỏ nhất. Nó là đa thức duy nhất như vậy: @sec:bap-minimax chỉ ra rằng xấp xỉ tốt nhất theo chuẩn max là duy nhất, và $x^{n} - 2^{1 - n} T_n$ là xấp xỉ tốt nhất của $x^{n}$ từ $\mathcal{P}_{n - 1}$. Trên một khoảng $[a, b]$, phép thế $x = \frac{a + b}{2} + \frac{b - a}{2} s$ cho chuẩn nhỏ nhất $2 \bigl( \frac{b - a}{4} \bigr)^{n}$.

Với đa thức nút, định lý cho $\lVert \ell \rVert_\infty \ge 2^{-n}$ với mọi $n + 1$ nút trong $[-1, 1]$. Dấu bằng xảy ra với các không điểm của $T_{n + 1}$, khi đó $\ell = 2^{-n} T_{n + 1}$. Với các nút này, @thm:itp-error cho
$$ \lVert f - p_n \rVert_\infty \le \frac{\lVert f^{(n + 1)} \rVert_\infty}{2^{n} (n + 1)!} , $$ {#eq:bap-chebyshev-nodes}
cận tốt nhất có dạng này. Các điểm cực trị $\eta_j$ của Chương 3 cho $\lVert \ell \rVert_\infty \le 2^{1 - n}$, kém hơn không quá 2 lần, tức là mất không quá một bit. Với các nút cách đều, $\lVert \ell \rVert_\infty$ lớn hơn một thừa số tăng theo hàm mũ của $n$; với $n = 4$, thừa số đó đã là $0.1135/0.0625 = 1.8$. Một phản ví dụ: định lý chỉ nói về chuẩn max. Theo chuẩn 2 trên $[-1, 1]$ với $w = 1$, đa thức monic có chuẩn nhỏ nhất là một bội của đa thức Legendre $P_n$, theo @prop:bap-unique-2-norm.

::: pitfall pit:bap-chebyshev-leading
Bản thân đa thức $T_n$ không phải là monic: hệ số cao nhất của nó là $2^{n - 1}$. Khẳng định "$T_n$ là đa thức nhỏ nhất trên $[-1, 1]$" là sai khi phát biểu như vậy, vì $\lVert T_n \rVert_\infty = 1$ và đa thức không nhỏ hơn. Tính chất cực tiểu so sánh các đa thức monic, hay tương đương, các đa thức có cùng hệ số cao nhất.
:::

::: check chk:bap-chebyshev
1. Tính $T_5$ từ @eq:bap-chebyshev-rec và kiểm tra $T_5(\cos \frac{\pi}{5}) = -1$.
2. Giá trị nhỏ nhất của $\lVert p \rVert_\infty$ trên $[0, 2]$ trong các đa thức monic $p$ bậc 3 là bao nhiêu?
3. Dùng @eq:bap-chebyshev-nodes để chặn sai số khi nội suy $\sin$ tại 6 không điểm của $T_6$ trên $[-1, 1]$.
:::
