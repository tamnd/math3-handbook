---
title: "Trường hàm"
source: content/G6-riemann-surfaces/08-algebraic-curves/02-acrv-function-field.md
source_hash: "3a407a62"
translator: agent
reviewed_by: ""
---

## Một trường các hàm

::: definition def:acrv-function-field (Trường hàm)
Cho $X$ là một mặt Riemann compact. **Trường hàm của một mặt Riemann** $X$ là tập $\mathcal{M}(X)$ các hàm phân hình trên $X$, với phép cộng và phép nhân các hàm.
:::

::: lean def:acrv-function-field
:::

Đây là một trường. Nếu $f \neq 0$ thì các không điểm của $f$ cô lập theo @prop:rsurf-identity, nên $1/f$ là một hàm phân hình. Các hằng số lập thành một trường con $\mathbb{C}$ của $\mathcal{M}(X)$. Theo @prop:rsurf-sphere-functions, $\mathcal{M}(\mathbb{P}^1) = \mathbb{C}(z)$, trường các thương của $\mathbb{C}[z]$ (@def:idom-field-of-fractions).

Cho $f \in \mathcal{M}(X)$ không là hằng. Hàm này nhận mọi giá trị trong $\mathbb{C}$ (@prop:rsurf-onto), nên $q(f) \neq 0$ với mỗi đa thức khác không $q$. Do đó $r \mapsto r(f)$ là một đồng cấu đơn ánh từ $\mathbb{C}(t)$ vào $\mathcal{M}(X)$. Ảnh của nó là trường $\mathbb{C}(f)$ các biểu thức hữu tỉ của $f$. Ta so sánh $\mathcal{M}(X)$ với $\mathbb{C}(f)$.

Hàm $f$ là một ánh xạ chỉnh hình $X \to \mathbb{P}^1$ có bậc $n$ nào đó. Mọi thớ, trừ hữu hạn thớ, gồm $n$ điểm khác nhau (@thm:brc-degree). Một hàm thứ hai $h$ có $n$ giá trị trên một thớ như vậy. Thứ tự của các giá trị này không xác định, nhưng các hàm đối xứng của chúng thì xác định (@fig:acrv-fibre).

::: figure fig:acrv-fibre {fig=g6-acrv-fibre width=0.72}
Một hàm $f$ bậc $3$. Ba điểm $p_1, p_2, p_3$ nằm trên $t$ được đánh dấu trên mặt ở phía trên, và $h$ có một giá trị tại mỗi điểm. Tổng và các hàm đối xứng khác của ba giá trị chỉ phụ thuộc vào $t$. Tại điểm rẽ nhánh $t_0$, hai lá gặp nhau.
:::

::: lemma lem:acrv-symmetric (Các hàm đối xứng trên một thớ) {lean="none: chứng minh dùng các thớ của một ánh xạ chỉnh hình bậc n, và Mathlib không có bậc của một ánh xạ như vậy"}
Cho $X$ là một mặt Riemann compact, cho $f \in \mathcal{M}(X)$ có bậc $n \geq 1$, và cho $h \in \mathcal{M}(X)$. Với $t \in \mathbb{C}$ nằm ngoài một tập hữu hạn, gọi $c_j(t)$ là hàm đối xứng sơ cấp thứ $j$ của các giá trị $h(p_1), \dots, h(p_n)$ tại các điểm của $f^{-1}(t)$.

1. Mỗi $c_j$ là một hàm hữu tỉ của $t$, và trong $\mathcal{M}(X)$ ta có
$$ h^n - c_1(f) \, h^{n - 1} + c_2(f) \, h^{n - 2} - \dots + (-1)^n c_n(f) = 0 . $$ {#eq:acrv-characteristic}
2. Nếu mọi cực điểm của $h$ đều là cực điểm của $f$ thì mỗi $c_j$ là một đa thức. Nếu thêm nữa $h/f$ bị chặn gần các cực điểm của $f$ thì $\deg c_j \leq j$.
:::

::: proof
Cho $B \subset \mathbb{P}^1$ là tập hữu hạn gồm $\infty$, các điểm rẽ nhánh của $f$ và ảnh của các cực điểm của $h$. Cho $t_1 \notin B$. Theo @thm:rsurf-local-normal-form, $f$ có một nghịch đảo chỉnh hình $s_i$ từ một đĩa quanh $t_1$ vào một lân cận của mỗi điểm $p_i$ trong $n$ điểm nằm trên $t_1$. Với $t$ gần $t_1$, các điểm $s_i(t)$ khác nhau, nên chúng là toàn bộ thớ. Vậy $c_j$ là một đa thức của các hàm chỉnh hình $h \circ s_i$, và nó chỉnh hình trên $\mathbb{P}^1 \setminus B$.

*Các điểm hữu hạn của $B$.* Cho $t_0 \in B$, $t_0 \neq \infty$. Với một $N \geq 0$ nào đó, hàm $(f - t_0)^N h$ bị chặn bởi một số $M$ trên một lân cận $U$ của $f^{-1}(t_0)$. Tập $f(X \setminus U)$ compact và không chứa $t_0$. Vậy với $t$ gần $t_0$, toàn bộ thớ nằm trong $U$, và tại đó $|h(p_i)| \leq M |t - t_0|^{-N}$. Do đó $|c_j(t)| \leq \binom{n}{j} M^j |t - t_0|^{-jN}$. Theo @thm:laur-riemann-removable, $c_j$ có nhiều nhất một cực điểm tại $t_0$.

*Điểm $\infty$.* Tương tự, $h/f^N$ bị chặn gần các cực điểm của $f$ với một $N \geq 0$ nào đó, và $|c_j(t)| \leq \binom{n}{j} M^j |t|^{jN}$ khi $|t|$ lớn. Vậy $c_j$ phân hình trên $\mathbb{P}^1$, và nó là hàm hữu tỉ (@prop:rsurf-sphere-functions). Tại một điểm $p$ với $f(p) \notin B$, số $h(p)$ là một nghiệm của $\prod_i (T - h(p_i))$, và đó chính là @eq:acrv-characteristic tại $p$. Vế trái của @eq:acrv-characteristic là một hàm phân hình triệt tiêu ngoài một tập hữu hạn, nên nó bằng $0$.

*Phần 2.* Nếu $h$ không có cực điểm nào nằm trên $t_0 \in \mathbb{C}$, ta có thể lấy $N = 0$, và $c_j$ bị chặn gần $t_0$. Vậy $c_j$ không có cực điểm trong $\mathbb{C}$ và là một đa thức. Nếu $h/f$ bị chặn gần các cực điểm của $f$ thì $N = 1$ dùng được tại $\infty$, và $|c_j(t)| \leq \binom{n}{j} M^j |t|^j$ cho $\deg c_j \leq j$.
:::

Vậy mỗi $h$ thỏa mãn một phương trình đa thức bậc $n$ trên $\mathbb{C}(f)$. Điều này chưa chặn được số chiều của $\mathcal{M}(X)$ trên $\mathbb{C}(f)$, vì các lũy thừa của một hàm $h$ không nhất thiết sinh ra cả trường. Để làm việc đó, ta cần một hàm nhận $n$ giá trị khác nhau trên một thớ.

::: lemma lem:acrv-values (Các giá trị khác nhau tại các điểm cho trước) {lean="none: chứng minh cần các hàm phân hình tách các điểm, vốn đến từ phân tích Hodge mà Mathlib không có"}
Cho $p_1, \dots, p_m$ là các điểm khác nhau của một mặt Riemann compact $X$. Có một $w \in \mathcal{M}(X)$ chỉnh hình tại mọi $p_i$ và nhận $m$ giá trị khác nhau tại đó.
:::

::: proof
Gọi $g$ là giống của $X$. Lấy một điểm $q$ khác các $p_i$, và đặt $D = (2g + 1) q$. Các hàm trong $L(D)$ chỉnh hình tại các $p_i$. Với $i \neq j$, phần 3 của @prop:rroc-large-degree cho $l(D - p_i - p_j) = l(D) - 2$. Bỏ đi một điểm làm số chiều giảm nhiều nhất $1$, nên $l(D - p_j) = l(D) - 1$. Do đó có một hàm trong $L(D)$ triệt tiêu tại $p_j$ nhưng không triệt tiêu tại $p_i$. Vậy $\ell_{ij}(w) = w(p_i) - w(p_j)$ là một dạng tuyến tính khác $0$ trên $L(D)$. Tích của hữu hạn dạng $\ell_{ij}$ với $i < j$ là một tích các đa thức khác không theo các tọa độ của $L(D)$. Đó là một đa thức khác không, nên nó khác $0$ tại một $w \in L(D)$ nào đó. Hàm $w$ này có các giá trị cần tìm.
:::

Ta sẽ dùng lại bước cuối: hữu hạn dạng tuyến tính khác không trên một không gian vectơ hữu hạn chiều trên $\mathbb{C}$ có một điểm chung tại đó không dạng nào triệt tiêu.

## Bậc của mở rộng

::: theorem thm:acrv-finite-extension (Trường hàm là một mở rộng hữu hạn) {lean="none: chứng minh dùng bậc của một ánh xạ chỉnh hình và các hàm tách các điểm, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact, và cho $f \in \mathcal{M}(X)$ có bậc $n \geq 1$. Khi đó $[\mathcal{M}(X) : \mathbb{C}(f)] = n$. Nếu $w \in \mathcal{M}(X)$ nhận $n$ giá trị hữu hạn khác nhau tại các điểm của một thớ $f^{-1}(t_1)$ với $t_1 \in \mathbb{C}$ thì $1, w, \dots, w^{n - 1}$ là một cơ sở. Một hàm $w$ như vậy tồn tại.
:::

::: proof
*Sự tồn tại.* Cho $t_1 \in \mathbb{C}$ không là điểm rẽ nhánh, và áp dụng @lem:acrv-values cho thớ của nó.

*Tính độc lập.* Cho $w$ như trong định lý. Có $n$ điểm khác nhau nằm trên $t_1$, nên $f$ là một tọa độ địa phương tại mỗi điểm. Do tính liên tục, với $t$ gần $t_1$, $n$ giá trị của $w$ trên $f^{-1}(t)$ vẫn khác nhau. Giả sử $\sum_{k < n} b_k(f) w^k = 0$, trong đó các $b_k \in \mathbb{C}(t)$ không đồng thời bằng $0$. Với một $t$ nào đó gần $t_1$, các số $b_k(t)$ hữu hạn và không đồng thời bằng $0$. Đa thức $\sum_k b_k(t) T^k$ có bậc nhỏ hơn $n$ và triệt tiêu tại $n$ số khác nhau, mâu thuẫn.

*Tính sinh.* Cho $h \in \mathcal{M}(X)$. Với $t$ nằm ngoài một tập hữu hạn và $f^{-1}(t) = \{ p_1, \dots, p_n \}$, đặt
$$ T_k(t) = \sum_{i = 1}^n w(p_i)^k , \qquad S_k(t) = \sum_{i = 1}^n h(p_i) \, w(p_i)^k . $$
Đây là các hàm $c_1$ của @lem:acrv-symmetric cho $w^k$ và $h w^k$, nên chúng là hàm hữu tỉ. Ta tìm các hàm hữu tỉ $b_0, \dots, b_{n - 1}$ của $t$ sao cho
$$ \sum_{k = 0}^{n - 1} T_{j + k} \, b_k = S_j , \qquad j = 0, \dots, n - 1 . $$ {#eq:acrv-cramer}
Ma trận của hệ là $V^T V$ với $V = (w(p_i)^k)$. Vậy định thức của nó là bình phương của một định thức Vandermonde, $\prod_{i < j} (w(p_i) - w(p_j))^2$, và số này khác $0$ với $t$ gần $t_1$. Do đó @eq:acrv-cramer có một nghiệm duy nhất trong $\mathbb{C}(t)$. Ngoài một tập hữu hạn các $t$, đặt $r_i = \sum_k b_k(t) w(p_i)^k - h(p_i)$. Khi đó @eq:acrv-cramer nói rằng $\sum_i r_i w(p_i)^j = 0$ với mọi $j < n$, tức là $V^T r = 0$. Vậy $r = 0$, và $h = \sum_k b_k(f) w^k$ ngoài một tập hữu hạn, do đó trên cả $X$.
:::

Ở đây bậc là số chiều của @def:fld-extension-degree. Vậy số lá của $f$ là bậc của một mở rộng trường.

::: theorem thm:acrv-primitive (Hai hàm và một phương trình) {lean="none: chứng minh dùng sự kiện trường hàm là một mở rộng hữu hạn, điều này dựa trên bậc của một ánh xạ chỉnh hình mà Mathlib không có"}
Cho $f$, $n$ và $w$ như trong @thm:acrv-finite-extension. Khi đó $\mathcal{M}(X) = \mathbb{C}(f, w)$. Có một đa thức bất khả quy $P \in \mathbb{C}[x, y]$, duy nhất sai khác một nhân tử hằng, sao cho $P(f, w) = 0$. Đa thức này có bậc $n$ theo $y$. Mọi $R \in \mathbb{C}[x, y]$ với $R(f, w) = 0$ đều là bội của $P$, và $x \mapsto f$, $y \mapsto w$ cho một đẳng cấu
$$ \mathbb{C}(x)[y]/(P) \cong \mathcal{M}(X) . $$ {#eq:acrv-field-quotient}
:::

::: proof
Khẳng định thứ nhất suy ra từ cơ sở. Theo @eq:acrv-characteristic với $h = w$, có một $Q \in \mathbb{C}(x)[y]$ với hạng tử cao nhất $y^n$ và $Q(f, w) = 0$. Nếu $Q = AB$ với các nhân tử có bậc theo $y$ nhỏ hơn $n$ thì $A(f, w) B(f, w) = 0$ trong một trường, nên một nhân tử bằng $0$. Điều này mâu thuẫn với tính độc lập của $1, \dots, w^{n - 1}$. Vậy $Q$ bất khả quy trong $\mathbb{C}(x)[y]$. Theo @prop:pring-content-fraction, $Q = c P$ với $c \in \mathbb{C}(x)$ và $P$ nguyên bản trong $\mathbb{C}[x][y]$, và $P$ bất khả quy trong $\mathbb{C}[x, y]$ theo @prop:pring-irreducible-over-fraction-field.

Cho $R \in \mathbb{C}[x, y]$ với $R(f, w) = 0$. Phép chia cho $Q$ trong $\mathbb{C}(x)[y]$ để lại một phần dư có bậc nhỏ hơn $n$ và triệt tiêu tại $(f, w)$, nên phần dư bằng $0$. Do đó $P$ chia hết $R$ trong $\mathbb{C}(x)[y]$, và trong $\mathbb{C}[x, y]$ theo @lem:pring-divides-primitive. Nếu $R$ bất khả quy thì nó là một hằng số nhân với $P$. Cùng phép chia đó cho thấy hạt nhân của $\mathbb{C}(x)[y] \to \mathcal{M}(X)$ là $(P)$, và ánh xạ là toàn ánh nhờ cơ sở.
:::

::: example ex:acrv-fields (Ba trường)
Trên $y^2 = x^5 - 1$, hàm $x$ có bậc $2$, và $y$ nhận hai giá trị $\pm \sqrt{t^5 - 1}$ trên một $t$ tổng quát. Vậy $\mathcal{M}(X) = \mathbb{C}(x) + \mathbb{C}(x) \, y$. Trên $\mathbb{C}/\Lambda$, lấy $f = \wp$ và $w = \wp'$, một hàm lẻ: điều này cho lại @thm:ell-rational-in-wp. Trên đường bậc bốn Klein, $1, y, y^2$ là một cơ sở của $\mathcal{M}(X)$ trên $\mathbb{C}(x)$.
:::

Hàm $w$ phải tách các điểm của một thớ. Trên $y^2 = x^5 - 1$, các hàm $f = x$ và $w = x^2$ thỏa mãn $w = f^2$, và chúng chỉ sinh ra $\mathbb{C}(x)$.

## Tìm phương trình

Nếu $f$ và $w$ có các cực điểm tại cùng một điểm, phương trình có thể tìm bằng đại số tuyến tính, như trong hai ví dụ đầu của Mục 8.1.

::: algorithm alg:acrv-relation (Các hệ thức giữa hai hàm có một cực điểm) {lean="none: chứng minh rằng phương pháp đúng là một lập luận dài về cấp cực của các khai triển Laurent cắt cụt, và nó không có trong Mathlib"}
Đầu vào: một số nguyên $N \geq 0$, và các hàm $f$ và $w$ trên một mặt Riemann compact, có cực điểm cấp $a, b \geq 1$ tại $p$ và không có cực điểm nào khác. Chúng được cho bởi $N + 1$ hệ số đầu tiên của chuỗi Laurent của chúng trong một bản đồ có tâm tại $p$, kể từ $z^{-a}$ và $z^{-b}$.

Đầu ra: các đơn thức $f^i w^j$ với $a i + b j \leq N$, và một cơ sở của các hệ thức tuyến tính giữa chúng.

1. Liệt kê các đơn thức $f^i w^j$ với $a i + b j \leq N$ theo cấp cực điểm.
2. Với mỗi đơn thức, tính các hệ số của $z^{-N}, \dots, z^{-1}, z^0$ trong chuỗi Laurent của nó.
3. Gọi $A$ là ma trận có một cột gồm $N + 1$ hệ số cho mỗi đơn thức. Xuất một cơ sở của hạt nhân của $A$, bằng rút gọn hàng.
:::

*Tính đúng đắn.* Chuỗi $z^{ai + bj} f^i w^j$ được biết đến số hạng $z^N$, nên các hệ số ở bước 2 là chính xác. Một hệ thức tuyến tính cho một vectơ trong hạt nhân. Ngược lại, gọi $h$ là tổ hợp của các đơn thức với các hệ số của một vectơ trong hạt nhân. Cực điểm của nó tại $p$ có cấp nhiều nhất $N$, và các hệ số cho đến số hạng hằng đều bằng $0$. Vậy $h$ chỉnh hình trên $X$ với $h(p) = 0$, và $h = 0$ theo @thm:rsurf-compact-constant. Hàm `Relations` làm việc với các số hữu tỉ chính xác. Một `Series` chứa cấp cực điểm và các hệ số, và `Monomials` thực hiện bước 1.

```go file=examples/G6/curves/curves.go region=relation
// Relations returns the monomials of pole order at most n and a basis of the
// linear relations between them. Each series needs n + 1 coefficients.
func Relations(f, g Series, n int) ([]Monomial, [][]*big.Rat, error) {
    if f.Pole < 1 || g.Pole < 1 || len(f.C) <= n || len(g.C) <= n {
        return nil, nil, errors.New("curves: no pole or too few coefficients")
    }
    ms := Monomials(f.Pole, g.Pole, n)
    rows := make([][]*big.Rat, n+1) // rows[k] holds the coefficients of z^(k-n)
    for k := range rows {
        rows[k] = make([]*big.Rat, len(ms))
    }
    for c, m := range ms {
        s := power(f.C, m.I, power(g.C, m.J, one(n)))
        shift := n - f.Pole*m.I - g.Pole*m.J
        for k := range rows {
            rows[k][c] = new(big.Rat)
            if k >= shift {
                rows[k][c].Set(s[k-shift])
            }
        }
    }
    return ms, kernel(rows, len(ms)), nil
}
```

Với $\wp$ và $\wp'$, ta có $a = 2$, $b = 3$, $N = 6$, và @prop:ell-wp-laurent cho bảy hệ số của mỗi chuỗi:
$$ \wp = z^{-2} (1 + 3 G_4 z^4 + 5 G_6 z^6 + \cdots) , \qquad \wp' = z^{-3} (-2 + 6 G_4 z^4 + 20 G_6 z^6 + \cdots) . $$ {#eq:acrv-wp-series}
Hạt nhân có số chiều $1$, và đầu ra là $\wp'^2 - 4 \wp^3 + 60 G_4 \wp + 140 G_6 = 0$. Với $G_4 = \frac{1}{15}$ và $G_6 = 0$, hệ thức này là $\wp'^2 = 4 \wp^3 - 4 \wp$. Trên $y^2 = x^5 - 1$ có một bản đồ $s$ tại $\infty$ với $x = s^{-2}$ và $y = s^{-5} (1 - s^{10})^{1/2} = s^{-5} (1 - \frac{1}{2} s^{10} - \cdots)$. Với $N = 10$, đầu ra là một hệ thức duy nhất $y^2 - x^5 + 1 = 0$. Với $N = 9$, không có hệ thức nào.

::: check chk:acrv-function-field
1. Tìm $c_1$ và $c_2$ của @lem:acrv-symmetric cho $f = x$ và $h = x + y$ trên $y^2 = x^5 - 1$.
2. Cho $X = \mathbb{P}^1$ và $f = z^2$. Tìm $[\mathcal{M}(X) : \mathbb{C}(f)]$, một hàm $w$ và đa thức $P$ ứng với nó.
3. Trên $y^2 = x^5 - 1$, bậc $[\mathcal{M}(X) : \mathbb{C}(y)]$ bằng bao nhiêu?
:::
