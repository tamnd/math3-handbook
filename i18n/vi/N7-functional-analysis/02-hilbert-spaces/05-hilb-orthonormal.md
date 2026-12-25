---
title: Cơ sở trực chuẩn
source: content/N7-functional-analysis/02-hilbert-spaces/05-hilb-orthonormal.md
source_hash: "ccddbdc9"
translator: agent
reviewed_by: ""
---

Trong $\ell^2$, các vectơ đơn vị $e_1, e_2, \ldots$ là trực chuẩn, và mỗi $x \in \ell^2$ là tổng $\sum_k x_k e_k$, với $x_k = \langle e_k, x \rangle$. Với $x = (2^{-k})_{k \ge 1}$, tổng riêng $S_N = \sum_{k \le N} 2^{-k} e_k$ có sai số
$$ \lVert x - S_N \rVert^2 = \sum_{k > N} 4^{-k} = \frac{4^{-N}}{3} , $$
và sai số này tiến tới $0$. Bỏ $e_1$ đi thì hệ vẫn trực chuẩn, nhưng tổng bình phương các hệ số của $x$ giảm xuống còn $\frac{1}{12} < \lVert x \rVert^2$. Mục này chỉ ra những hệ trực chuẩn nào khai triển được mọi vectơ, và rằng mỗi không gian Hilbert đều có một hệ như vậy.

## Bất đẳng thức Bessel và chuỗi

Một họ $(e_i)_{i \in I}$ trong một không gian tích trong là [[orthonormal|trực chuẩn]] nếu $\langle e_i, e_j \rangle$ bằng $1$ khi $i = j$ và bằng $0$ khi $i \ne j$. Với các số $t_i \ge 0$, tổng $\sum_{i \in I} t_i$ là cận trên đúng của các tổng trên các tập con hữu hạn của $I$. Nếu tổng này hữu hạn, thì có không quá đếm được $t_i$ khác không, vì với mỗi $n$ chỉ có hữu hạn $t_i$ lớn hơn $\frac1n$.

::: proposition prop:hilb-bessel (Bất đẳng thức Bessel cho các họ)
Cho $(e_i)_{i \in I}$ là một họ trực chuẩn trong một không gian tích trong $H$. Với mỗi $x \in H$,
$$ \sum_{i \in I} |\langle e_i, x \rangle|^2 \le \lVert x \rVert^2 . $$
Vậy có không quá đếm được số $\langle e_i, x \rangle$ khác không.
:::

::: proof
Với mỗi tập hữu hạn $F \subseteq I$, danh sách $(e_i)_{i \in F}$ là trực chuẩn, và @prop:cip-bessel cho $\sum_{i \in F} |\langle e_i, x \rangle|^2 \le \lVert x \rVert^2$. Chứng minh của @prop:cip-bessel cũng đúng cho vô hướng thực. Lấy cận trên đúng theo $F$.
:::

::: lean prop:hilb-bessel
:::

Tiếp theo ta tính tổng của chuỗi $\sum c_k e_k$ trong một không gian Hilbert.

::: lemma lem:hilb-series (Chuỗi trực giao)
Cho $(e_k)_{k \ge 1}$ là một dãy trực chuẩn trong một không gian Hilbert $H$, và $(c_k)$ là một dãy vô hướng. Chuỗi $\sum_k c_k e_k$ hội tụ trong $H$ khi và chỉ khi $\sum_k |c_k|^2 < \infty$. Khi đó $\lVert \sum_k c_k e_k \rVert^2 = \sum_k |c_k|^2$, và tổng không thay đổi nếu các số hạng được sắp theo một thứ tự khác.
:::

::: proof
Đặt $S_n = \sum_{k \le n} c_k e_k$. Theo định lý Pythagoras, $\lVert S_n - S_m \rVert^2 = \sum_{m < k \le n} |c_k|^2$ với $m < n$. Vậy $(S_n)$ là một dãy Cauchy khi và chỉ khi $\sum |c_k|^2 < \infty$. Vì $H$ đầy đủ, một dãy Cauchy thì hội tụ. Bình phương chuẩn của tổng là giới hạn của $\lVert S_n \rVert^2 = \sum_{k \le n} |c_k|^2$.

Cho $s$ và $s'$ là tổng của chuỗi theo hai thứ tự. Với mỗi $j$, $\langle e_j, s \rangle = c_j = \langle e_j, s' \rangle$, do tính liên tục của tích trong. Vậy $s - s' \perp e_j$ với mọi $j$. Cả $s$ và $s'$ đều là giới hạn của các tổ hợp hữu hạn của các $e_k$, nên do tính liên tục $\langle s - s', s \rangle = \langle s - s', s' \rangle = 0$. Do đó $\lVert s - s' \rVert^2 = \langle s - s', s \rangle - \langle s - s', s' \rangle = 0$.
:::

::: lean lem:hilb-series
:::

Vậy với một họ $(e_i)_{i \in I}$ và $\sum_{i \in I} |c_i|^2 < \infty$, tổng $\sum_{i \in I} c_i e_i$ trên đếm được các $c_i$ khác không là có nghĩa.

## Hệ trực chuẩn đầy đủ

::: definition def:hilb-complete-system (Hệ trực chuẩn đầy đủ)
Một họ trực chuẩn $(e_i)_{i \in I}$ trong một không gian Hilbert $H$ là một **hệ trực chuẩn đầy đủ** nếu vectơ duy nhất trực giao với mọi $e_i$ là $0$.
:::

::: lean def:hilb-complete-system
:::

Theo @prop:hilb-perp-perp, họ là đầy đủ khi và chỉ khi các tổ hợp hữu hạn của các $e_i$ trù mật trong $H$. Các tên gọi khác là cơ sở trực chuẩn và cơ sở Hilbert, dù hầu hết các vectơ là tổng vô hạn của các $e_i$. Trong $\ell^2$, các vectơ đơn vị tạo thành một hệ trực chuẩn đầy đủ: nếu $\langle e_k, x \rangle = x_k = 0$ với mọi $k$, thì $x = 0$. Họ $e_2, e_3, \ldots$ không đầy đủ, vì $e_1$ trực giao với nó.

::: theorem thm:hilb-parseval (Đẳng thức Parseval)
Cho $(e_i)_{i \in I}$ là một họ trực chuẩn trong một không gian Hilbert $H$. Các khẳng định sau là tương đương.

1. Họ là đầy đủ.
2. Mỗi $x \in H$ là tổng $x = \sum_{i \in I} \langle e_i, x \rangle e_i$.
3. Mỗi $x \in H$ có $\lVert x \rVert^2 = \sum_{i \in I} |\langle e_i, x \rangle|^2$.
4. Mọi $x, y \in H$ có $\langle x, y \rangle = \sum_{i \in I} \overline{\langle e_i, x \rangle} \, \langle e_i, y \rangle$.
:::

::: proof
Giả sử có 1, và cho $x \in H$. Theo @prop:hilb-bessel và @lem:hilb-series, tổng $y = \sum_i \langle e_i, x \rangle e_i$ tồn tại. Với mỗi $j$, tính liên tục của tích trong cho $\langle e_j, y \rangle = \langle e_j, x \rangle$. Vậy $x - y$ trực giao với mọi $e_j$, và $x = y$. Đây là 2.

Giả sử có 2. Cho $S_n$ và $T_n$ là các tổng riêng của chuỗi của $x$ và $y$, trên cùng các tập chỉ số hữu hạn tăng dần chứa các hệ số khác không của cả hai. Khi đó $\langle S_n, T_n \rangle$ là một tổng hữu hạn của các tích $\overline{\langle e_i, x \rangle} \langle e_i, y \rangle$, và nó tiến tới $\langle x, y \rangle$. Đây là 4. Khẳng định 3 là 4 với $y = x$. Cuối cùng, giả sử có 3, và cho $x$ trực giao với mọi $e_i$. Khi đó $\lVert x \rVert^2 = 0$, nên họ là đầy đủ.
:::

::: lean thm:hilb-parseval
:::

Đẳng thức trong phần 3, và dạng của nó trong phần 4, là **đẳng thức Parseval**. Phần 2 là khai triển của $x$, với các hệ số Fourier $\langle e_i, x \rangle$ của A1.

Với một họ đầy đủ, định lý và @lem:hilb-series cùng nói rằng ánh xạ $x \mapsto (\langle e_i, x \rangle)_{i \in I}$ là một song ánh tuyến tính từ $H$ lên $\ell^2(I)$, không gian các họ $(c_i)_{i \in I}$ với $\sum |c_i|^2 < \infty$. Nó bảo toàn tích trong, theo phần 4. Một ánh xạ như vậy là unita, như trong A2.

## Mỗi không gian Hilbert có một hệ đầy đủ

::: proposition prop:hilb-zorn (Sự tồn tại của hệ đầy đủ)
Mỗi họ trực chuẩn trong một không gian Hilbert $H$ là một phần của một hệ trực chuẩn đầy đủ. Nói riêng, mỗi không gian Hilbert $H \ne \{0\}$ có một hệ trực chuẩn đầy đủ.
:::

::: proof
Cho $\mathcal{E}$ là một tập trực chuẩn trong $H$. Sắp thứ tự các tập trực chuẩn chứa $\mathcal{E}$ theo quan hệ bao hàm. Hợp của một xích các tập như vậy là trực chuẩn, vì hai vectơ bất kỳ của nó nằm trong cùng một tập của xích. Theo bổ đề Zorn (@thm:fld-zorn) có một tập trực chuẩn tối đại $\mathcal{B} \supseteq \mathcal{E}$. Nếu có $x \ne 0$ trực giao với toàn bộ $\mathcal{B}$, thì $\mathcal{B} \cup \{ x / \lVert x \rVert \}$ sẽ là một tập trực chuẩn lớn hơn. Vậy $\mathcal{B}$ là đầy đủ. Với $H \ne \{0\}$, bắt đầu với $\mathcal{E} = \{ x / \lVert x \rVert \}$ với một $x \ne 0$ nào đó.
:::

::: lean prop:hilb-zorn
:::

Chứng minh không cho công thức nào. Trong thực hành, một hệ đầy đủ đến từ quá trình Gram-Schmidt. Cho $x_1, x_2, \ldots$ là các vectơ độc lập tuyến tính có các tổ hợp hữu hạn trù mật trong $H$. Quá trình Gram-Schmidt (@alg:cip-gram-schmidt) cho một dãy trực chuẩn $(e_n)$ với $\operatorname{span}\{e_1, \dots, e_n\} = \operatorname{span}\{x_1, \dots, x_n\}$ với mọi $n$. Vậy các tổ hợp hữu hạn của các $e_n$ trù mật, và $(e_n)$ là đầy đủ.

## Các đa thức Legendre

Lấy $x^0, x^1, x^2, \ldots$ trong $L^2[-1, 1]$. Quá trình Gram-Schmidt không chia chuẩn cho các đa thức trực giao $v_0, v_1, v_2, \ldots$, trong đó $v_n$ là $x^n$ cộng các số hạng bậc thấp hơn. Các đa thức bậc nhỏ hơn $n$ là bao tuyến tính của $v_0, \dots, v_{n-1}$, nên $v_n$ trực giao với mỗi đa thức đó. Tính chất này xác định $v_n$ sai khác một vô hướng. Cho $w$ có bậc không quá $n$ và trực giao với các đa thức bậc nhỏ hơn $n$, và cho $c$ là hệ số của $x^n$ trong đa thức đó. Khi đó $w - c v_n$ có bậc nhỏ hơn $n$ và trực giao với chính nó, nên $w = c v_n$.

Đa thức $v_n$ đổi dấu tại $n$ điểm của $(-1, 1)$. Nếu nó chỉ đổi dấu tại $t_1, \dots, t_k$ với $k < n$, thì $v_n (x - t_1) \cdots (x - t_k)$ sẽ có một dấu không đổi và tích phân khác không, trái với $v_n \perp (x - t_1) \cdots (x - t_k)$. Vậy mọi nghiệm của $v_n$ nằm trong $(-1, 1)$, và $v_n(1) > 0$. Đa thức Legendre $P_n$ là $v_n / v_n(1)$. Ô bên trái của @fig:hilb-legendre vẽ $P_0, \dots, P_5$. Chẳng hạn, $v_2 = x^2 - \frac13$ cho $P_2 = \frac12 (3 x^2 - 1)$, và hàm Go dưới đây cho $P_4 = \frac18 (35 x^4 - 30 x^2 + 3)$. Các chuẩn là $\lVert P_n \rVert^2 = \frac{2}{2n + 1}$. Xem thêm N4 và C1, nơi công thức Rodrigues cho các chuẩn này và một hệ thức truy hồi (@thm:frob-legendre-orthogonal, @eq:frob-legendre-norm, @eq:bap-legendre).

::: algorithm alg:hilb-gram-schmidt (Gram-Schmidt trên các đơn thức)
1. cho $n$
2. với $k = 0, \dots, n$
3. | đặt $w = x^k$
4. | với $j = 0, \dots, k - 1$
5. | | đặt $w = w - \frac{\langle v_j, w \rangle}{\langle v_j, v_j \rangle} v_j$
6. | đặt $v_k = w$
7. trả về $v_0, \dots, v_n$
:::

Các tích trong $\langle x^i, x^j \rangle$ là phân số, nên hàm Go làm việc với phân số chính xác. Một đa thức là danh sách các hệ số của nó, từ hệ số tự do trở lên.

```go file=examples/N7/hilbert/hilbert.go region=gram-schmidt
for k := 0; k <= n; k++ {
    w := make([]*big.Rat, k+1) // w = x^k
    for i := range w {
        w[i] = new(big.Rat)
    }
    w[k].SetInt64(1)
    for _, u := range v {
        c := new(big.Rat).Quo(Inner(u, w), Inner(u, u))
        for i := range u { // w = w - c u
            w[i].Sub(w[i], new(big.Rat).Mul(c, u[i]))
        }
    }
    v = append(v, w)
}
```

::: proposition prop:hilb-legendre (Hệ Legendre là đầy đủ)
Các hàm $q_n = v_n / \lVert v_n \rVert$, $n \ge 0$, tạo thành một hệ trực chuẩn đầy đủ của $L^2[-1, 1]$.
:::

::: proof
Các $v_n$ trực giao, nên các $q_n$ trực chuẩn. Bao tuyến tính của $q_0, \dots, q_n$ là bao tuyến tính của $1, x, \dots, x^n$, nên các tổ hợp hữu hạn của các $q_n$ là các đa thức. Cho $f \in L^2[-1, 1]$ và $\varepsilon > 0$. Theo @thm:lsp-dense có một hàm liên tục $g$ trên $[-1, 1]$ với $\lVert f - g \rVert_2 < \varepsilon$. Lấy $g$ có giá compact trong $\mathbb{R}$ rồi thu hẹp nó về $[-1, 1]$. Theo định lý Weierstrass (@thm:sw-weierstrass) có một đa thức $p$ với $|g - p| < \varepsilon$ trên $[-1, 1]$, nên $\lVert g - p \rVert_2 \le \sqrt2 \, \varepsilon$. Vậy các đa thức trù mật, và hệ là đầy đủ.
:::

::: lean prop:hilb-legendre
:::

Từ các chuẩn của các $P_n$, ta có $q_n = \sqrt{(2n + 1)/2} \, P_n$.

::: example ex:hilb-legendre-abs (Chuỗi Legendre của $|x|$)
Cho $f(x) = |x|$. Hệ số của nó theo $P_n$ là $a_n = \langle P_n, f \rangle / \lVert P_n \rVert^2 = \frac{2n + 1}{2} \int_{-1}^{1} P_n f$. Vì $f$ chẵn, $a_n = 0$ với $n$ lẻ. Chẳng hạn
$$ a_0 = \frac12 \int_{-1}^{1} |x| \, dx = \frac12 , \qquad a_2 = \frac52 \cdot 2 \int_0^1 \frac{3 x^3 - x}{2} \, dx = \frac58 . $$
Vậy hình chiếu lên các đa thức bậc không quá $2$ là $\frac12 + \frac58 \cdot \frac12 (3 x^2 - 1) = \frac{3}{16} + \frac{15}{16} x^2$, chính là $p$ của @ex:hilb-best-quadratic, mà không cần giải hệ tuyến tính nào. Các hệ số tiếp theo là $a_4 = -\frac{3}{16}$, $a_6 = \frac{13}{128}$, $a_8 = -\frac{17}{256}$ và $a_{10} = \frac{49}{1024}$.

Hình chiếu $p_n$ lên các đa thức bậc không quá $n$ có $\lVert f - p_n \rVert^2 = \frac23 - \sum_{k \le n} a_k^2 \lVert P_k \rVert^2$, theo @thm:hilb-decomposition. Vậy
$$ \lVert f - p_0 \rVert^2 = \frac23 - \frac14 \cdot 2 = \frac16 , \qquad \lVert f - p_2 \rVert^2 = \frac16 - \frac{25}{64} \cdot \frac25 = \frac{1}{96} . $$
Cùng các bước đó cho $\frac{1}{384}$ với $n = 4$ và $\frac{147}{524288}$ với $n = 10$, nên $\lVert f - p_{10} \rVert \approx 0.0167$. Theo @thm:hilb-parseval, các sai số tiến tới $0$.
:::

Hai ô còn lại của @fig:hilb-legendre vẽ các hình chiếu $p_2$, $p_4$ và $p_{10}$, và các sai số với $n = 0, 2, \dots, 10$. Sai số lớn nhất gần góc nhọn của $|x|$ tại $0$.

::: figure fig:hilb-legendre {fig=n7-hilb-legendre width=0.95}
Trái: các đa thức Legendre $P_0, \dots, P_5$ trên $[-1, 1]$. Đa thức $P_n$ có $n$ nghiệm trong $(-1, 1)$, và $P_n(1) = 1$. Giữa: hàm $|x|$ (màu đen) và các hình chiếu $p_2$, $p_4$ và $p_{10}$ của nó lên các đa thức bậc không quá $2$, $4$ và $10$. Phải: sai số $\lVert |x| - p_n \rVert_2$ với $n = 0, 2, \dots, 10$, từ $\frac{1}{\sqrt 6} \approx 0.408$ giảm xuống $0.0167$.
:::

## Không gian Hilbert khả li

Một không gian Hilbert có một tập con đếm được trù mật (@def:mtop-separable) là một **không gian Hilbert khả li**. Các không gian $\mathbb{K}^n$, $\ell^2$ và $L^2[-1, 1]$ là khả li.

::: theorem thm:hilb-separable (Không gian Hilbert khả li)
Cho $H$ là một không gian Hilbert. Khi đó $H$ khả li khi và chỉ khi nó có một hệ trực chuẩn đầy đủ đếm được. Trong trường hợp này có một ánh xạ unita từ $H$ lên $\mathbb{K}^n$ với một $n$ nào đó, hoặc lên $\ell^2$.
:::

::: lean thm:hilb-separable
:::

@exr:hilb-separable đưa ra chứng minh. Một chiều áp dụng quá trình Gram-Schmidt cho một dãy trù mật. Chiều kia dùng các tổ hợp hữu hạn của các $e_k$ với hệ số hữu tỉ.

Vậy sai khác một ánh xạ unita, chỉ có một không gian Hilbert khả li số chiều vô hạn, đó là $\ell^2$. Các không gian $L^2[-1, 1]$, $L^2[0, 1]$ và $H_0^1$ đều là các bản sao của $\ell^2$. Với $H_0^1$, ánh xạ $f \mapsto f'$ là một phép đẳng cự vào $L^2[0, 1]$, nên $H_0^1$ khả li.

::: check chk:hilb-orthonormal
1. Chuỗi $\sum_k \frac1k e_k$ có hội tụ trong $\ell^2$ không? Chuỗi $\sum_k \frac{1}{\sqrt k} e_k$ có hội tụ không?
2. Hãy tìm hệ số của $P_1$ trong chuỗi Legendre của $e^x$ trên $[-1, 1]$.
3. Cho $(e_k)$ là một hệ trực chuẩn đầy đủ, và $x = \sum_k c_k e_k$, $y = \sum_k d_k e_k$. Hãy đưa ra một công thức cho $\lVert x - y \rVert^2$ theo các $c_k$ và các $d_k$.
:::
