---
title: "Các vòng và tác dụng của chúng"
source: content/G16-symplectic-geometry/10-non-squeezing/05-nsqz-loops.md
source_hash: "c0df3ea7"
translator: agent
reviewed_by: ""
---

Một quỹ đạo có chu kỳ $1$ là một vòng. Mục này chuyển việc tìm quỹ đạo thành việc tìm một điểm tới hạn của một hàm trên một không gian các vòng. Ta dùng các tổng Fourier, để không gian có số chiều hữu hạn.

## Tổng Fourier

Với $v, w \in \mathbb{C}^n$, cho $\langle v, w\rangle = \operatorname{Re}\sum_j v_j\overline{w_j}$. Đây là tích trong thông thường của $\mathbb{R}^{2n}$. Một *vòng* là một ánh xạ liên tục $x \colon \mathbb{R} \to \mathbb{C}^n$ với $x(t + 1) = x(t)$. Mọi tích phân theo $t$ trong chương này lấy từ $0$ đến $1$. Ta viết
$$ \lVert x \rVert_2 = \Bigl(\int |x(t)|^2\,dt\Bigr)^{1/2} , \qquad c_k(x) = \int e^{2\pi ikt}x(t)\,dt \in \mathbb{C}^n . $$ {#eq:nsqz-coefficients}
Với $N \ge 1$, cho $E_N$ là không gian các tổng
$$ x(t) = \sum_{|k| \le N} x_k e^{-2\pi ikt} , \qquad x_k \in \mathbb{C}^n . $$ {#eq:nsqz-fourier-sum}
Dấu trừ hợp với dòng $e^{-2\pi it}z$ của $\pi|z|^2$: các quỹ đạo của hàm này chỉ có số hạng $k = 1$. Số chiều thực của $E_N$ là $2n(2N + 1)$. Các hàm $e^{-2\pi ikt}$ trực chuẩn đối với tích phân, nên $c_k(x) = x_k$ và
$$ \int \langle x, y\rangle\,dt = \sum_{|k| \le N}\langle x_k, y_k\rangle \qquad (x, y \in E_N) . $$ {#eq:nsqz-parseval}

Tách $E_N = E_N^+ \oplus E^0 \oplus E_N^-$ thành các tổng với $k > 0$, các vòng hằng, và các tổng với $k < 0$. Ta viết $x = x^+ + x^0 + x^-$. Ta cần một chuẩn thứ hai, có tính đến các tần số:
$$ \lVert x \rVert^2 = |x_0|^2 + 2\pi\sum_{k \ne 0}|k|\,|x_k|^2 . $$ {#eq:nsqz-norm}
Nó đến từ tích trong $(x, y) = \langle x_0, y_0\rangle + 2\pi\sum_{k \ne 0}|k|\langle x_k, y_k\rangle$. Ba phần của $E_N$ trực giao với nhau đối với tích trong này và đối với tích phân. Ngoài ra $\lVert x \rVert_2 \le \lVert x \rVert$.

Với một vòng liên tục $y$, cho $P_Ny = \sum_{|k| \le N}c_k(y)e^{-2\pi ikt}$. Đây là phép chiếu trực giao lên $E_N$ đối với tích phân: $\int\langle P_Ny, w\rangle = \int\langle y, w\rangle$ với $w \in E_N$, và $\lVert P_Ny \rVert_2 \le \lVert y \rVert_2$.

## Tác dụng

Cho $K \colon \mathbb{R}^{2n} \to \mathbb{R}$ là trơn. *Tác dụng* của một vòng trơn $x = q + ip$ là
$$ \Phi(x) = \int_x\lambda - \int K(x(t))\,dt , \qquad \lambda = \sum_j p_j\,dq_j . $$ {#eq:nsqz-functional}
Đây là phiếm hàm của nguyên lý tác dụng tối thiểu, với các dấu của cuốn sách này. Cho $\Phi_N$ là hạn chế của $\Phi$ lên $E_N$.

::: lemma lem:nsqz-action (Phần bậc hai và các điểm tới hạn) {lean="none: planned for the Lean file of this chapter"}
1. Với mỗi vòng trơn, $\int_x\lambda = \frac12\int\langle ix', x\rangle\,dt$. Với $x \in E_N$, đây là
$$ \int_x\lambda = \pi\sum_{|k| \le N}k\,|x_k|^2 = \tfrac12\lVert x^+ \rVert^2 - \tfrac12\lVert x^- \rVert^2 . $$ {#eq:nsqz-quadratic-part}
2. Với các vòng trơn $x$ và $y$ ta có
$$ \frac{d}{ds}\Phi(x + sy)\Big|_{s = 0} = \int\langle ix' - \nabla K(x),\ y\rangle\,dt . $$ {#eq:nsqz-first-variation}
Vậy đạo hàm này bằng $0$ với mọi $y$ khi và chỉ khi $x' = X_K(x)$.
3. Một điểm $x \in E_N$ là một điểm tới hạn của $\Phi_N$ khi và chỉ khi
$$ ix' = P_N\bigl(\nabla K(x)\bigr) . $$ {#eq:nsqz-approximate}
:::

::: proof
*Phần 1.* Ta có $ix' = -p' + iq'$, nên $\langle ix', x\rangle = \sum_j(q_j'p_j - p_j'q_j)$. Vì $\int(q_jp_j)'\,dt = 0$, tích phân của $-p_j'q_j$ bằng tích phân của $q_j'p_j$. Vậy $\frac12\int\langle ix', x\rangle = \sum_j\int p_jq_j'\,dt$. Với $x \in E_N$, vòng $ix'$ có các hệ số $2\pi kx_k$, và @eq:nsqz-parseval cho $\frac12\sum 2\pi k|x_k|^2$.

*Phần 2.* Dạng toàn phương $\frac12\int\langle ix', x\rangle$ ứng với dạng song tuyến tính $\frac12\int\langle ix', y\rangle$. Dạng này đối xứng. Thật vậy, tích phân từng phần cho $\int\langle iy', x\rangle = -\int\langle iy, x'\rangle = \int\langle y, ix'\rangle$. Vậy đạo hàm của dạng toàn phương theo hướng $y$ là $\int\langle ix', y\rangle$. Đạo hàm của $\int K(x + sy)$ là $\int\langle\nabla K(x), y\rangle$, vì $K$ là trơn và các vòng bị chặn. Nếu kết quả bằng $0$ với mọi $y$, hãy lấy $y = ix' - \nabla K(x)$. Khi đó $ix' = \nabla K(x)$, nghĩa là $x' = -i\nabla K(x) = X_K(x)$.

*Phần 3.* Điểm $x$ là tới hạn đối với $\Phi_N$ nếu @eq:nsqz-first-variation bằng $0$ với mọi $y \in E_N$. Điều này nói rằng hình chiếu $P_N(ix' - \nabla K(x))$ bằng $0$, và $P_N(ix') = ix'$.
:::

Vậy một điểm tới hạn của $\Phi_N$ là một *quỹ đạo xấp xỉ*: nó thỏa mãn phương trình nếu bỏ qua các số hạng Fourier có $|k| > N$. Với $K = 0$, hàm $\Phi_N$ là một dạng toàn phương. Nó dương trên $E_N^+$ và âm trên $E_N^-$, và cả hai không gian này có số chiều $2nN$. Đây là một yên ngựa trong nhiều chiều, và không giá trị lớn nhất hay nhỏ nhất nào giúp được ta.

::: example ex:nsqz-three-loops (Ba đường tròn)
Cho $n = 1$. Các vòng $e^{-2\pi it}$, $e^{2\pi it}$ và $e^{-4\pi it}$ chạy trên đường tròn đơn vị. Các số $k$ của chúng là $1$, $-1$ và $2$, và các tích phân $\int_x\lambda$ của chúng là $\pi$, $-\pi$ và $2\pi$. Vòng thứ nhất chạy theo chiều kim đồng hồ trong mặt phẳng $(q, p)$, như một quỹ đạo của $\pi|z|^2$. Tích phân $\int p\,dq$ là diện tích được bao quanh nếu vòng chạy theo chiều kim đồng hồ, và một vòng đi quanh hai lần tính diện tích này hai lần. @fig:nsqz-fourier cho thấy các vòng.
:::

::: figure fig:nsqz-fourier {fig=g16-nsqz-fourier width=0.95}
Các vòng có tần số nhỏ và tần số lớn trên các đường tròn bán kính $1$, cùng với các tích phân của $p\,dq$ trên chúng. (a) $k = 1$. (b) $k = -1$, chiều ngược lại. (c) $k = 2$, được vẽ thành một đường cong kép. Các chấm là các điểm tại các thời điểm $0$, $\frac18$ và $\frac14$.
:::

## Gradient

Gradient của $\Phi_N$ đối với tích trong của chuẩn @eq:nsqz-norm là vectơ $\nabla\Phi_N(x) \in E_N$ thỏa mãn $(\nabla\Phi_N(x), y) = d\Phi_N(x)y$ với mọi $y \in E_N$. Đặt $b_k = c_k(\nabla K(x))$. Theo @eq:nsqz-first-variation và @eq:nsqz-parseval, $d\Phi_N(x)y = \sum\langle 2\pi kx_k - b_k, y_k\rangle$. Ta so sánh các hệ số:
$$ \nabla\Phi_N(x)_k = \operatorname{sgn}(k)\,x_k - \frac{b_k}{2\pi|k|} \quad (k \ne 0) , \qquad \nabla\Phi_N(x)_0 = -b_0 . $$ {#eq:nsqz-gradient}
Gradient là $x^+ - x^-$ cộng với một số hạng đến từ $K$, nhỏ khi $|k|$ lớn. Đây là lý do vì sao chuẩn @eq:nsqz-norm hợp với bài toán.

## Lũy thừa bậc bốn

Ở gần một điểm mà tại đó $K$ triệt tiêu đến một cấp cao, phần bậc hai phải thắng $\int K(x)$ trên $E_N^+$. Để có điều này, ta cần một cận của $\int|x|^4$ theo chuẩn, với một hằng số không phụ thuộc vào $N$. Một cận như vậy cho giá trị lớn nhất $\max|x(t)|$ không tồn tại. Với $n = 1$ và $x_k = \frac1k$ khi $1 \le k \le N$, ta có $x(0) = \sum\frac1k$ và $\lVert x \rVert^2 = 2\pi\sum\frac1k$. Vậy thương $x(0)/\lVert x \rVert$ không bị chặn theo $N$. Lũy thừa bậc bốn cư xử tốt hơn.

::: lemma lem:nsqz-l4 (Lũy thừa bậc bốn) {lean="none: planned for the Lean file of this chapter"}
Cho $N \ge 1$ và $x \in E_N^+$. Khi đó
$$ \int|x(t)|^4\,dt \le \Bigl(\sum_{k = 1}^{N}k\,|x_k|^2\Bigr)^2 . $$ {#eq:nsqz-l4}
:::

::: proof
*Một tọa độ.* Cho $n = 1$. Bình phương $x^2$ là tổng của các số hạng $d_se^{-2\pi ist}$ với $2 \le s \le 2N$, trong đó $d_s = \sum_{k + l = s}x_kx_l$. Trong các tổng như vậy, $k$ và $l$ ít nhất là $1$ và nhiều nhất là $N$. Bất đẳng thức Cauchy-Schwarz cho các tích của $1/\sqrt{kl}$ và $\sqrt{kl}\,x_kx_l$ cho
$$ |d_s|^2 \le \Bigl(\sum_{k + l = s}\frac1{kl}\Bigr)\sum_{k + l = s}kl\,|x_k|^2|x_l|^2 . $$ {#eq:nsqz-weighted-cs}
Thừa số thứ nhất nhiều nhất là $1$. Thật vậy, $\frac1{kl} = \frac1s(\frac1k + \frac1l)$, nên tổng trên mọi $k, l \ge 1$ với $k + l = s$ là $\frac2s\bigl(1 + \frac12 + \dots + \frac1{s - 1}\bigr)$. Biểu thức trong ngoặc nhiều nhất là $\frac s2$: nó bằng $1$ với $s = 2$ và bằng $\frac32$ với $s = 3$. Khi $s \ge 3$ tăng thêm $1$, biểu thức trong ngoặc tăng thêm $\frac1s \le \frac12$. Vậy theo @eq:nsqz-parseval
$$ \int|x|^4 = \int|x^2|^2 = \sum_s|d_s|^2 \le \sum_{k, l}kl\,|x_k|^2|x_l|^2 = \Bigl(\sum_k k|x_k|^2\Bigr)^2 . $$

*Nhiều tọa độ.* Cho $x = (x^1, \dots, x^n)$, trong đó chỉ số trên bây giờ đánh số các tọa độ, và cho $S_j = \sum_k k|x_k^j|^2$. Khi đó $|x|^2 = \sum_j|x^j|^2$ là một tổng các hàm liên tục. Theo bất đẳng thức tam giác cho chuẩn $\lVert \cdot \rVert_2$ và theo phần thứ nhất,
$$ \lVert\, |x|^2\, \rVert_2 \le \sum_j\lVert\, |x^j|^2\, \rVert_2 = \sum_j\Bigl(\int|x^j|^4\Bigr)^{1/2} \le \sum_jS_j = \sum_k k|x_k|^2 . $$
Bình phương của điều này là @eq:nsqz-l4.
:::

Hằng số $1$ trong @eq:nsqz-l4 không thể nhỏ hơn, vì vòng $e^{-2\pi it}$ cho $1$ ở cả hai vế. Trên $E_N^+$, tổng ở vế phải là $\lVert x \rVert^2/2\pi$. Chương trình dưới đây lưu một vòng dưới dạng bảng các hệ số của nó. Phép thử lấy $10^4$ tổng ngẫu nhiên với $n = 1$ và $n = 2$ và không tìm thấy thương nào lớn hơn $1$. Nó cũng so sánh @eq:nsqz-gradient với các tỉ số sai phân.

```go file=examples/G16/squeezing/squeezing.go region=loops
// Loop holds the coefficients x_k of the sum of x_k exp(-2 pi i k t):
// Loop[j][k+N] belongs to the coordinate j and to |k| <= N.
type Loop [][]complex128

// Action is the integral of p dq, the sum of pi k |x_k|^2.
func (x Loop) Action() float64 {
    s := 0.0
    for _, c := range x {
        for i, v := range c {
            k := float64(i - len(c)/2)
            s += math.Pi * k * real(v*cmplx.Conj(v))
        }
    }
    return s
}

// Fourth is the integral of |x|^4, exact for more than 4N samples.
func (x Loop) Fourth(samples int) float64 {
    s := 0.0
    for i := 0; i < samples; i++ {
        r := 0.0
        for _, v := range x.At(float64(i) / float64(samples)) {
            r += real(v * cmplx.Conj(v))
        }
        s += r * r / float64(samples)
    }
    return s
}
```

::: check chk:nsqz-loops
1. Tìm $\int_x\lambda$ và $\lVert x \rVert^2$ với $x(t) = 3 + 2e^{-2\pi it} + e^{2\pi it}$, trong đó $n = 1$.
2. Tính cả hai vế của @eq:nsqz-l4 với $x(t) = e^{-2\pi it} + e^{-4\pi it}$.
3. Tìm mọi điểm tới hạn của $\Phi_N$ với $K(z) = \pi|z|^2$ và $n = 1$. Tác dụng của chúng là bao nhiêu?
4. @eq:nsqz-l4 có đúng trên $E_N^-$ hay không, nếu ta thay $k$ bằng $|k|$?
:::
