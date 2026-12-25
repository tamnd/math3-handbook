---
title: "Các phần tử khả nghịch cơ bản và số điều chỉnh"
source: content/T2-algebraic-number-theory/07-unit-theorem/04-unth-regulator.md
source_hash: "10ab5157"
translator: agent
reviewed_by: ""
---

## Các hệ phần tử khả nghịch cơ bản

Định lý Dirichlet cho một cơ sở của $\Lambda_K$. Phát biểu theo các phần tử khả nghịch, nó nói điều sau.

::: corollary cor:unth-fundamental (Các phần tử khả nghịch cơ bản tồn tại)
Có các phần tử khả nghịch $\varepsilon_1, \dots, \varepsilon_r$ của $K$ sao cho mọi phần tử khả nghịch $u$ của $K$ có đúng một cách viết
$$ u = \zeta\,\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}, \qquad \zeta \in \mu_K, \quad k_1, \dots, k_r \in \mathbb{Z} . $$
Các phần tử khả nghịch $\varepsilon_1, \dots, \varepsilon_r$ có tính chất này khi và chỉ khi $\operatorname{Log}_K(\varepsilon_1), \dots, \operatorname{Log}_K(\varepsilon_r)$ sinh ra $\Lambda_K$.
:::

::: lean cor:unth-fundamental
:::

Chứng minh là @exr:unth-fundamental. Những phần tử khả nghịch như vậy tạo thành một **hệ phần tử khả nghịch cơ bản** của $K$. Với $r = 1$ và một trường có một phép nhúng thực, có đúng bốn cách chọn, $\pm\varepsilon$ và $\pm\varepsilon^{-1}$. Ta lấy một phép nhúng thực cố định và gọi phần tử lớn hơn $1$ là *phần tử khả nghịch cơ bản* của trường. Nó là phần tử khả nghịch nhỏ nhất lớn hơn $1$. Với $r \geq 2$ có vô hạn hệ: cùng với $\varepsilon_1, \varepsilon_2$ thì $\varepsilon_1\varepsilon_2^k, \varepsilon_2$ cũng là một hệ.

Vậy ta tìm một số mà mọi hệ đều có chung. Với một dàn, đó là thể tích của một ô (@prop:geon-bases). Ở đây dàn nằm trong $H$ chứ không trong $\mathbb{R}^r$, nên ta bỏ đi một tọa độ. Phát biểu tiếp theo nói rằng bỏ tọa độ nào cũng như nhau.

::: proposition prop:unth-regulator (Một số cho mọi hệ)
Cho $r \geq 1$, cho $\varepsilon_1, \dots, \varepsilon_r$ là các phần tử khả nghịch của $K$, và cho $M$ là ma trận $r \times (r + 1)$ có các hàng $\operatorname{Log}_K(\varepsilon_1), \dots, \operatorname{Log}_K(\varepsilon_r)$.

1. Nếu ta xóa một cột của $M$ thì giá trị tuyệt đối của định thức của ma trận $r \times r$ còn lại không phụ thuộc vào cột đó.
2. Với một hệ phần tử khả nghịch cơ bản, số này dương, và nó như nhau với mọi hệ.
3. Nó bằng $1/\sqrt{r+1}$ nhân thể tích của ô của $\operatorname{Log}_K(\varepsilon_1), \dots, \operatorname{Log}_K(\varepsilon_r)$ trong không gian Euclid $H$.
:::

::: lean prop:unth-regulator
:::

Chứng minh là @exr:unth-regulator. Phần 1 chỉ dùng việc các phần tử của mỗi hàng có tổng bằng $0$. @fig:unth-regulator cho thấy phần 2.

::: definition def:unth-regulator (Số điều chỉnh)
Ta gọi **số điều chỉnh của một trường số** $K$, viết là $R_K$, là số của phần 2 của @prop:unth-regulator đối với một hệ phần tử khả nghịch cơ bản. Với $r = 0$ ta đặt $R_K = 1$.
:::

::: lean def:unth-regulator
:::

::: figure fig:unth-regulator {fig=t2-unth-regulator width=0.72}
Một dàn các phần tử khả nghịch có hạng $2$ trong mặt phẳng của hai tọa độ đầu, với trường của $a^3 + a^2 - 2a - 1 = 0$. Hai ô ứng với các hệ $a, 1 + a$ và $a, a(1 + a)$. Chúng có hình dạng khác nhau và cùng diện tích, là số điều chỉnh $0.525\ldots$.
:::

Số điều chỉnh đo các phần tử khả nghịch lớn đến đâu. Với một trường bậc hai thực, nó là $\log\varepsilon$, chẳng hạn $0.881\ldots$ với $\mathbb{Q}(\sqrt2)$. Nó cũng đo các nhóm con. Nếu $\eta_1, \dots, \eta_r$ là các phần tử khả nghịch và định thức của các lôgarit của chúng, sau khi xóa một cột, là $D \neq 0$ thì các phần tử khả nghịch này và $\mu_K$ sinh ra một nhóm con của $\mathcal{O}_K^{\times}$ có chỉ số hữu hạn
$$ [\mathcal{O}_K^{\times} : \mu_K\langle\eta_1, \dots, \eta_r\rangle] = \frac{\lvert D\rvert}{R_K} . $$ {#eq:unth-index}
@exr:unth-finite-index yêu cầu chứng minh. Vậy một cận dưới cho $R_K$ cho một cận trên cho chỉ số. Đây là cách thường dùng để chứng minh rằng các phần tử khả nghịch là cơ bản.

::: algorithm alg:unth-regulator (Định thức của một hệ phần tử khả nghịch)
Đầu vào: một đa thức monic bất khả quy $f$ của $\mathbb{Z}[x]$ với một nghiệm $a$, và $r$ phần tử khả nghịch của $\mathbb{Q}(a)$ viết thành đa thức của $a$. Đầu ra: giá trị tuyệt đối của định thức của @prop:unth-regulator dưới dạng một số dấu phẩy động. Nó là $R_K$ khi các phần tử khả nghịch là cơ bản, và là $0$, sai khác do làm tròn, khi chúng phụ thuộc.

```go file=examples/T2/units/units.go region=regulator
// Log returns the logarithmic embedding of the element u(a) of Q(a), where a
// is a root of f. The real embeddings come first.
func Log(f, u []int64) []float64 {
    var v []float64
    re, im := Roots(f)
    for _, x := range re {
        v = append(v, math.Log(cmplx.Abs(eval(u, complex(x, 0)))))
    }
    for _, z := range im {
        v = append(v, 2*math.Log(cmplx.Abs(eval(u, z))))
    }
    return v
}

// Regulator returns the absolute value of the determinant of the logarithms
// of r units, without the last coordinate. Here r is the unit rank.
func Regulator(f []int64, units ...[]int64) float64 {
    r, d := len(units), 1.0
    m := make([][]float64, r)
    for i, u := range units {
        m[i] = Log(f, u)
    }
    for c := range r { // elimination with the largest pivot
        p := c
        for i := c; i < r; i++ {
            if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
                p = i
            }
        }
        m[c], m[p] = m[p], m[c]
        if m[c][c] == 0 {
            return 0
        }
        d *= m[c][c]
        for i := c + 1; i < r; i++ {
            q := m[i][c] / m[c][c]
            for j := c; j < r; j++ {
                m[i][j] -= q * m[c][j]
            }
        }
    }
    return math.Abs(d)
}
```
:::

::: lean alg:unth-regulator
:::

Chương trình bỏ đi phép nhúng cuối. Nó dùng các nghiệm $a_1, \dots, a_{r_1}$ của $f$ là số thực, và sau đó một nghiệm từ mỗi cặp nghiệm phức.

## Một trường bậc ba có hai phần tử khả nghịch cơ bản

::: example ex:unth-real-cubic (Trường có biệt thức 49)
Cho $a$ là một nghiệm của $f = x^3 + x^2 - 2x - 1$ và $K = \mathbb{Q}(a)$. Các nghiệm là $a_1 = 1.246\ldots$, $a_2 = -0.445\ldots$ và $a_3 = -1.801\ldots$. Biệt thức của $f$ là $49$, nên $\mathcal{O}_K = \mathbb{Z}[a]$ hoặc chỉ số là $7$, và trong trường hợp thứ hai $d_K$ sẽ là $1$, trái với @thm:geon-ramified-prime. Vậy $d_K = 49$.

Các phần tử khả nghịch $a$ và $1 + a$ có các lôgarit
$$ \begin{aligned} \operatorname{Log}_K(a) &= (0.220\ldots, -0.809\ldots, 0.588\ldots), \\ \operatorname{Log}_K(1 + a) &= (0.809\ldots, -0.588\ldots, -0.220\ldots) . \end{aligned} $$
Cùng những số ấy xuất hiện, và đây không phải là ngẫu nhiên. Số $a^2 - 2$ lại là một nghiệm của $f$, nên $\sigma(a) = a^2 - 2$ xác định một tự đẳng cấu $\sigma$ của $K$. Nó hoán vị vòng quanh các nghiệm, $a_1 \mapsto a_2 \mapsto a_3 \mapsto a_1$. Từ $(1 + a)(a^2 - 2) = a^3 + a^2 - 2a - 2 = -1$ ta được
$$ 1 + a = -1/\sigma(a), \qquad \operatorname{Log}_K(1 + a) = -\operatorname{Log}_K(\sigma(a)) . $$
Định thức sau khi xóa cột thứ ba là $(0.220\ldots)(-0.588\ldots) + (0.809\ldots)^2 = 0.525\ldots$. Đây là $R_K$ nếu $a$ và $1 + a$ là cơ bản.
:::

Chúng là cơ bản, và tính đối xứng cho một chứng minh. Tự đẳng cấu $\sigma$ hoán vị vòng quanh ba tọa độ của $\operatorname{Log}_K$. Trên mặt phẳng $H$, đây là một phép quay $\rho$ góc $120^\circ$. Vậy dàn các phần tử khả nghịch có một đối xứng bậc ba, và @fig:unth-lattice cho thấy nó.

::: figure fig:unth-lattice {fig=t2-unth-lattice width=0.72}
Dàn các phần tử khả nghịch của trường bậc ba có biệt thức $49$ trong mặt phẳng $H$. Một phép quay góc $120^\circ$ biến nó thành chính nó. Sáu vectơ ngắn nhất ứng với $\pm a$, $\pm(1 + a)$, $\pm a(1 + a)^{-1}$ và các nghịch đảo của chúng. Ô được tô có diện tích $\sqrt3R_K$ với $R_K = 0.525\ldots$.
:::

::: proposition prop:unth-real-cubic (Các phần tử khả nghịch $a$ và $1 + a$ là cơ bản) {lean="none: chứng minh rằng hai phần tử khả nghịch là cơ bản cần cận Artin và các phép tính số tường minh, mà Mathlib không có"}
Mọi phần tử khả nghịch của trường $K$ trong @ex:unth-real-cubic là $\pm a^k(1 + a)^l$ với $k, l \in \mathbb{Z}$. Vậy $R_K = 0.525\ldots$.
:::

::: proof
Cho $v$ là một vectơ khác không ngắn nhất của $\Lambda_K$. Các vectơ $v$ và $\rho v$ sinh ra một dàn $\Lambda' \subseteq \Lambda_K$ chia $H$ thành các tam giác đều cạnh $\lvert v\rvert$. Mọi điểm của $H$ có khoảng cách nhiều nhất là $\lvert v\rvert/\sqrt3 < \lvert v\rvert$ tới một đỉnh của tam giác chứa nó. Nếu một vectơ của $\Lambda_K$ không nằm trong $\Lambda'$ thì hiệu của nó với một đỉnh như vậy sẽ là một vectơ khác không của $\Lambda_K$ ngắn hơn $v$. Vậy $\Lambda_K = \Lambda'$, và ô của nó có diện tích $\frac{\sqrt3}2\lvert v\rvert^2$.

Bây giờ cho $w = \operatorname{Log}_K(a)$. Các vectơ $\operatorname{Log}_K(a)$ và $\operatorname{Log}_K(1 + a) = -\operatorname{Log}_K(\sigma(a))$ sinh ra dàn của $w$ và ảnh quay của nó, với một ô có diện tích $\frac{\sqrt3}2\lvert w\rvert^2$. Theo @prop:geon-index, chỉ số của nó trong $\Lambda_K$ là $m = \lvert w\rvert^2/\lvert v\rvert^2$. Các lôgarit ở trên cho $\lvert w\rvert^2 = 1.050\ldots$. Giả sử rằng $m \geq 2$. Khi đó $v = \operatorname{Log}_K(\eta)$ với một phần tử khả nghịch $\eta$ có $\lvert v\rvert^2 \leq 0.526$.

Vì $v \neq 0$ nên $\eta$ không phải là $\pm1$. Vậy $\eta$ không hữu tỉ, và nó có bậc $3$. Biệt thức của $\mathbb{Z}[\eta]$ là một bội dương của $d_K$ (@thm:nrmd-index), nên nó ít nhất là $49$. Ta chứng tỏ rằng nó quá nhỏ cho điều này. Cho $\eta_1, \eta_2, \eta_3$ là các liên hợp và $l_i = \log\lvert\eta_i\rvert$. Hai trong các liên hợp có cùng dấu, chẳng hạn $\eta_1$ và $\eta_2$. Khi đó
$$ \lvert\eta_1 - \eta_2\rvert = 2e^{(l_1+l_2)/2}\Bigl\lvert\sinh\frac{l_1-l_2}2\Bigr\rvert, \qquad \lvert\eta_i - \eta_3\rvert \leq 2e^{(l_i+l_3)/2}\cosh\frac{l_i-l_3}2 \quad (i = 1, 2) . $$
Tích của ba nhân tử lũy thừa là $e^{l_1+l_2+l_3} = 1$. Hơn nữa $(l_i - l_j)^2 \leq 2(l_i^2 + l_j^2) \leq 2\lvert v\rvert^2$, nên $\frac12\lvert l_i - l_j\rvert \leq t$ với $t = \sqrt{0.526/2} = 0.512\ldots$. Do đó
$$ 49 \leq \prod_{i<j}(\eta_i - \eta_j)^2 \leq 64\sinh^2t\,\cosh^4t = 30.4\ldots , $$
một mâu thuẫn. Vậy $m = 1$, và $\operatorname{Log}_K(a)$, $\operatorname{Log}_K(1 + a)$ sinh ra $\Lambda_K$. Phần còn lại là @cor:unth-fundamental, vì $\mu_K = \{1, -1\}$.
:::

::: check chk:unth-regulator
1. Tìm số điều chỉnh của $\mathbb{Q}(\sqrt3)$, có phần tử khả nghịch cơ bản là $2 + \sqrt3$. Chỉ số của nhóm $\{\pm(7 + 4\sqrt3)^k\}$ trong nhóm các phần tử khả nghịch là bao nhiêu?
2. Cho $\varepsilon_1, \varepsilon_2$ là một hệ phần tử khả nghịch cơ bản. Với những số nguyên $k, l$ nào thì $\varepsilon_1^k\varepsilon_2, \varepsilon_1^l\varepsilon_2$ là một hệ phần tử khả nghịch cơ bản?
3. Tính định thức của $\operatorname{Log}_K(a)$, $\operatorname{Log}_K(1 + a)$ trong @ex:unth-real-cubic sau khi xóa cột thứ nhất.
:::
