---
title: "Trở lại với các miền Reinhardt"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/07-dhol-reinhardt.md
source_hash: "07686844"
translator: agent
reviewed_by: ""
---

Chương 2 thác triển các hàm trên một số miền Reinhardt $\Omega$ lên một miền lớn hơn $\hat\Omega$. Miền $\hat\Omega$ có phải là điểm dừng không? Và mỗi miền Reinhardt đầy đủ, lồi lôgarit có phải là miền hội tụ của một chuỗi lũy thừa không? Các bao trả lời cả hai câu hỏi. Đối với các miền Reinhardt, chỉ cần các đơn thức là đủ để chặn một bao.

::: theorem thm:dhol-reinhardt (Miền Reinhardt đầy đủ) {lean="none: thư viện không có định lý này"}
Đối với một miền Reinhardt đầy đủ $\Omega \subseteq \mathbb{C}^n$, các phát biểu sau tương đương.

1. Miền $\Omega$ là một miền chỉnh hình.
2. Miền $\Omega$ lồi lôgarit.
3. Miền $\Omega$ là miền hội tụ của một chuỗi lũy thừa $\sum_\nu c_\nu z^\nu$.
:::

::: proof
**Từ (1) suy ra (2).** Miền $\Omega$ đầy đủ nên chứa 0. Theo @thm:hart-reinhardt, mỗi $f \in \mathcal{O}(\Omega)$ thác triển được lên miền $\hat\Omega$ ở @eq:hart-hull, và miền này lồi lôgarit. Nếu $\hat\Omega \ne \Omega$ thì $V = \hat\Omega$ và $W = \Omega$ chỉ ra rằng $\Omega$ không là miền chỉnh hình. Vậy $\Omega = \hat\Omega$.

**Từ (2) suy ra (1).** Ta chỉ ra rằng $\Omega$ lồi chỉnh hình. Cho $K \subset \Omega$ là tập compact khác rỗng.

*Một tập compact chứa $K$.* Theo @lem:hart-tori, mỗi $z \in K$ có một $\rho \in \lvert \Omega \rvert^*$ sao cho $\rho_j > \lvert z_j \rvert$ với mọi $j$. Vậy các đa đĩa $P(0, \rho)$ thuộc loại này phủ $K$. Hữu hạn đa đĩa trong số đó là đủ, với các bộ bán kính $\rho^1, \ldots, \rho^N$. Đặt $s^i = (\log \rho^i_1, \ldots, \log \rho^i_n)$, và gọi $S$ là bao lồi của $s^1, \ldots, s^N$. Tập này compact, và theo (2) là tập con của $\log \lvert \Omega \rvert$. Đặt
$$ L = \{ z \in \mathbb{C}^n : \text{có } s \in S \text{ sao cho } \lvert z_j \rvert \le e^{s_j} \text{ với mọi } j \} . $$ {#eq:dhol-log-compact}
Đây là ảnh của tập compact $S \times \overline{\Delta}^n$ qua ánh xạ liên tục $(s, \omega) \mapsto (e^{s_j} \omega_j)_j$, nên $L$ compact. Ta có $K \subseteq L$, và $L \subseteq \Omega$ vì $\Omega$ đầy đủ.

*Một đơn thức cho mỗi điểm ở ngoài.* Cho $a \in \Omega \setminus L$. Ta tìm một đa chỉ số $\nu$ với $\lvert a^\nu \rvert > \max_K \lvert z^\nu \rvert$. Gọi $J$ là tập mọi $j$ có $a_j \ne 0$. Tập này khác rỗng, vì $0 \in L$. Trong $\mathbb{R}^J$, đặt $x = (\log \lvert a_j \rvert)_{j \in J}$ và
$$ A = \{ (s_j - t_j)_{j \in J} : s \in S , \ t_j \ge 0 \text{ với } j \in J \} . $$
Tập $A$ lồi, và đóng vì là tổng của một tập compact và một tập đóng. Tập này không chứa $x$: nếu trái lại thì $\lvert a_j \rvert \le e^{s_j}$ với $j \in J$, còn với các $j$ khác thì bất đẳng thức này đúng vì $a_j = 0$, nên $a \in L$. Theo @cor:hahn-closed-convex có $\lambda \in \mathbb{R}^J$ với $\sup_{y \in A} \lambda \cdot y < \lambda \cdot x$. Nếu có một $\lambda_j$ âm thì supremum bằng $\infty$. Vậy $\lambda_j \ge 0$ với mọi $j \in J$. Nói riêng,
$$ \sum_{j \in J} \lambda_j s^i_j < \sum_{j \in J} \lambda_j \log \lvert a_j \rvert , \qquad i = 1, \ldots, N . $$ {#eq:dhol-separate}
Đây là hữu hạn bất đẳng thức ngặt, nên chúng vẫn đúng nếu ta thay đổi $\lambda$ một chút thành các số hữu tỉ $\lambda_j \ge 0$. Nhân với một mẫu số chung. Khi đó các $\lambda_j = \nu_j$ là các số nguyên với $\nu_j \ge 0$. Đặt $\nu_j = 0$ với $j \notin J$. Theo @eq:dhol-separate, $(\rho^i)^\nu < \lvert a^\nu \rvert$ với mọi $i$. Mỗi $z \in K$ thuộc một trong các đa đĩa $P(0, \rho^i)$, nên $\lvert z^\nu \rvert \le (\rho^i)^\nu$. Suy ra $\max_K \lvert z^\nu \rvert < \lvert a^\nu \rvert$ và $a \notin \hat K_\Omega$.

Vậy $\hat K_\Omega \subseteq L$, và $\hat K_\Omega$ compact theo @prop:dhol-hull. Theo @thm:dhol-cartan-thullen, $\Omega$ là một miền chỉnh hình.

**Từ (1) suy ra (3).** Theo @thm:dhol-cartan-thullen, $\Omega$ là miền tồn tại của một $f \in \mathcal{O}(\Omega)$ nào đó. Theo @thm:hart-laurent, chuỗi Laurent của $f$ là một chuỗi lũy thừa, vì $0 \in \Omega$, và chuỗi này hội tụ tới $f$ trên $\Omega$. Gọi $G$ là miền hội tụ của chuỗi. Miền $G$ chứa $\Omega$. Theo @prop:hart-log-convex, $G$ liên thông và tổng $g$ chỉnh hình trên $G$. Nếu $G \ne \Omega$ thì $V = G$, $W = \Omega$ và $g$ chỉ ra rằng $\Omega$ không là miền tồn tại của $f$. Vậy $G = \Omega$.

**Từ (3) suy ra (2).** Đây là @prop:hart-log-convex.
:::

Bây giờ câu hỏi thứ nhất đã có lời giải đáp. Cho $\Omega$ là một miền Reinhardt cắt mỗi mặt phẳng $z_j = 0$. Miền $\hat\Omega$ ở @thm:hart-reinhardt đầy đủ và lồi lôgarit. Theo định lý, miền này là một miền chỉnh hình, và có một $F \in \mathcal{O}(\hat\Omega)$ dừng lại ở toàn bộ biên của $\hat\Omega$. Vậy hạn chế của $F$ trên $\Omega$ thác triển được lên $\hat\Omega$ và không thể đi xa hơn.

Chứng minh cũng là một phương pháp. Để thấy rằng một điểm nằm ngoài một bao, ta tìm một đơn thức.

```go file=examples/N15/hulls/hulls.go region=separate
// Separate looks for a monomial z^j w^k with 1 <= j+k <= deg that is
// larger at the point a than on each of the tori in K.
func Separate(K []Radii, a Radii, deg int) (j, k int, ok bool) {
    for d := 1; d <= deg; d++ {
        for k := 0; k <= d; k++ {
            top := 0.0
            for _, r := range K {
                top = math.Max(top, monomial(r, d-k, k))
            }
            if monomial(a, d-k, k) > top {
                return d - k, k, true
            }
        }
    }
    return 0, 0, false
}
```

Cho $\Omega$ là bao ở @ex:hart-bidiscs, cho bởi $\lvert z \rvert, \lvert w \rvert, \lvert zw \rvert < 2$. Cho $K$ là hợp của hai hình xuyến có các bộ bán kính $(1, 1.9)$ và $(1.9, 1)$. Đối với điểm $(1.5, 1.5)$, chương trình tìm được $zw$, vì $2.25 > 1.9$. Điểm $(1.3, 1.4)$ thuộc tập $L$ ứng với hai hình xuyến này. Vậy không có đơn thức nào tách được điểm đó, và chương trình không tìm thấy đơn thức nào.

## Bốn hình ảnh

Trong @fig:dhol-reinhardt, ba tập là lồi và một tập thì không.

::: figure fig:dhol-reinhardt {fig=n15-dhol-reinhardt width=0.95 panels=4}
Các tập $\log \lvert \Omega \rvert$ của bốn miền Reinhardt đầy đủ, với $s = \log \lvert z \rvert$ và $t = \log \lvert w \rvert$. Từ trái sang phải: hình cầu, ellipsoid $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$, phần $\lvert zw \rvert < 2$ của song đĩa bán kính 2, và miền $\lvert z \rvert < 1$ hoặc $\lvert w \rvert < 1$.
:::

::: example ex:dhol-ellipsoid (Các ellipsoid)
Cho $p_1, \ldots, p_n > 0$ và $E = \{ z : \sum_j \lvert z_j \rvert^{p_j} < 1 \}$. Đây là một miền Reinhardt đầy đủ, và $\log \lvert E \rvert$ là tập mọi $s \in \mathbb{R}^n$ có $\sum_j e^{p_j s_j} < 1$. Hàm ở vế trái của bất đẳng thức là hàm lồi, nên tập này lồi. Vậy $E$ là một miền chỉnh hình với mọi số mũ. Với $p_1 = 2$ và $p_2 = 4$, miền này là ellipsoid trong @fig:dhol-reinhardt. Với $p_1 = p_2 = \frac12$, miền này không lồi: các điểm $(0.9, 0)$ và $(0, 0.9)$ thuộc miền, nhưng trung điểm của chúng thì không, vì $2 \sqrt{0.45} \approx 1.34$.
:::

::: example ex:dhol-corner (Một miền không có hàm nào)
Cho $\Omega = \{ (z, w) : \lvert z \rvert < 1 \text{ hoặc } \lvert w \rvert < 1 \}$. Tập $\log \lvert \Omega \rvert$ là hợp của hai nửa mặt phẳng $s < 0$ và $t < 0$. Bao lồi của tập này là $\mathbb{R}^2$: điểm $(s, t)$ là trung điểm của $(2s + c, -c)$ và $(-c, 2t + c)$, và cả hai điểm này thuộc hợp khi $c > 0$. Vậy $\hat\Omega = \mathbb{C}^2$. Mỗi hàm chỉnh hình trên $\Omega$ là hạn chế của một hàm nguyên, và chuỗi lũy thừa của nó hội tụ trên $\mathbb{C}^2$.
:::

::: example ex:dhol-series (Một chuỗi lũy thừa cho miền thứ ba)
Bao của hai song đĩa trong @ex:hart-bidiscs là $G = \{ \lvert z \rvert < 2, \lvert w \rvert < 2, \lvert zw \rvert < 2 \}$. Chuỗi lũy thừa
$$ \sum_{k \ge 0} \Bigl( \frac z2 \Bigr)^k + \sum_{k \ge 0} \Bigl( \frac w2 \Bigr)^k + \sum_{k \ge 0} \Bigl( \frac{zw}{2} \Bigr)^k $$ {#eq:dhol-three}
hội tụ tại đúng các điểm của $G$: tổng các giá trị tuyệt đối gồm ba chuỗi hình học có công bội $\frac{\lvert z \rvert}2$, $\frac{\lvert w \rvert}2$ và $\frac{\lvert zw \rvert}2$. Tổng của chuỗi, $\frac{2}{2 - z} + \frac{2}{2 - w} + \frac{2}{2 - zw}$, là một hàm hữu tỉ. Hàm này thác triển được qua hầu hết các điểm biên của $G$. Vậy $G$ là miền hội tụ của chuỗi này, nhưng không là miền tồn tại của tổng của chuỗi. Theo định lý, có một chuỗi khác có cả hai tính chất.
:::

Định lý cần một miền đầy đủ. Tập $\Delta^2 \setminus \{0\}$ có cùng ảnh trong mặt phẳng lôgarit như $\Delta^2$, và ảnh này lồi. Nhưng $\Delta^2 \setminus \{0\}$ không là miền chỉnh hình, theo @ex:dhol-center.

::: check chk:dhol-reinhardt
1. Miền $\{ (z, w) : \lvert z \rvert^2 \lvert w \rvert < 1 \}$ có lồi lôgarit không? Nêu một chuỗi lũy thừa có miền hội tụ này.
2. Trong chứng minh từ (2) suy ra (1), vì sao ta không thể chọn $\lambda$ hữu tỉ ngay từ đầu?
3. Phát biểu nào trong chứng minh sai đối với $\Omega = \Delta^2 \setminus \{0\}$?
:::
