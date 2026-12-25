---
title: "Không gian L(D)"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/03-divl-spaces.md
source_hash: "24cf3fb9"
translator: agent
reviewed_by: ""
---

Một ước có thể đóng vai một danh sách các quyền cho phép: tại mỗi điểm, nó nói một cực điểm được phép tệ đến đâu, hay một không điểm phải cao đến đâu.

## Định nghĩa và các tính chất đầu tiên

::: definition def:divl-space (Không gian L(D))
Cho $D$ là một ước trên mặt Riemann compact $X$. **Không gian Riemann-Roch** của $D$ là
$$ L(D) = \{ f : f \text{ là một hàm phân hình khác không trên } X \text{ với } \operatorname{div} f + D \geq 0 \} \cup \{ 0 \} . $$ {#eq:divl-space}
Số chiều của nó như một không gian vectơ phức được ký hiệu là $l(D)$.
:::

::: lean def:divl-space
:::

Cho $D = \sum_p n_p \, p$. Một hàm $f \neq 0$ nằm trong $L(D)$ nếu $\operatorname{ord}_p f \geq - n_p$ với mỗi $p$. Tại nơi $n_p > 0$, ta cho phép một cực điểm cấp không quá $n_p$. Tại nơi $n_p < 0$, ta đòi một không điểm cấp ít nhất $- n_p$. Tại mọi điểm khác, $f$ phải chỉnh hình. Vì $\operatorname{ord}_p(f + g) \geq \min(\operatorname{ord}_p f, \operatorname{ord}_p g)$ khi $f$, $g$ và $f + g$ khác $0$, nên $L(D)$ là một không gian vectơ. Nếu $D \leq E$ thì $L(D) \subseteq L(E)$. Với $D = 0$, nó gồm các hàm chỉnh hình, nên $L(0) = \mathbb{C}$ và $l(0) = 1$.

::: theorem thm:divl-dimension-bound (Các cận đầu tiên cho l(D)) {lean="none: chứng minh cần sự kiện một ước chính có bậc 0, điều này dựa trên bậc của một ánh xạ chỉnh hình mà Mathlib không có"}
Cho $D$ và $E$ là các ước trên mặt Riemann compact $X$.

1. Nếu $D \sim E$ thì $l(D) = l(E)$.
2. Nếu $\deg D < 0$ thì $L(D) = 0$.
3. Với mỗi điểm $p$, $L(D - p)$ là một không gian con của $L(D)$, và $\dim L(D)/L(D - p) \leq 1$.
4. Nếu $\deg D \geq 0$ thì $l(D) \leq \deg D + 1$.
:::

::: proof
1. Cho $D = E + \operatorname{div} h$. Với $f \neq 0$ ta có $\operatorname{div}(f h) + E = \operatorname{div} f + D$. Vậy $f \mapsto f h$ ánh xạ $L(D)$ vào $L(E)$, và phép chia cho $h$ là ánh xạ ngược.
2. Nếu $f \in L(D)$ khác $0$ thì $0 \leq \deg(\operatorname{div} f + D) = \deg D$ theo @thm:divl-principal-degree.
3. Đặt $n = D(p)$ và cho $z$ là một bản đồ có tâm tại $p$. Gần $p$, mỗi $f \in L(D)$ có dạng $c z^{-n} + (\text{các lũy thừa cao hơn của } z)$, với một số $c = c(f)$ có thể bằng $0$. Ánh xạ $f \mapsto c(f)$ tuyến tính, và hạt nhân của nó là $L(D - p)$. Vậy không gian thương có số chiều không quá $1$.
4. Đặt $d = \deg D$, và chọn một điểm $p$ bất kỳ. Theo phần 2, $L(D - (d + 1) p) = 0$. Theo phần 3, mỗi bước trong $d + 1$ bước đi từ $D - (d + 1) p$ đến $D$ làm số chiều tăng thêm không quá $1$. Vậy $l(D) \leq d + 1$, và đặc biệt $L(D)$ có số chiều hữu hạn.
:::

Vậy $l(D)$ chỉ phụ thuộc vào lớp của $D$. Cận trong phần 4 đạt được trên mặt cầu. Theo @exr:divl-dimension-equality, trên mọi mặt khác, không có ước bậc dương nào đạt cận đó.

## Mặt cầu

::: proposition prop:divl-sphere-spaces (Các không gian trên mặt cầu) {lean="none: các không gian L(D) trên mặt cầu Riemann cần mặt cầu như một đa tạp phức, mà Mathlib không có"}
Với $n \geq 0$, không gian $L(n \infty)$ trên $\mathbb{P}^1$ gồm các đa thức bậc không quá $n$. Với mỗi ước $D$ trên $\mathbb{P}^1$ có bậc $d \geq 0$, ta có $l(D) = d + 1$.
:::

::: proof
Một hàm trong $L(n \infty)$ là hàm hữu tỉ không có cực điểm trong $\mathbb{C}$, nên nó là một đa thức. Cấp của nó tại $\infty$ bằng trừ bậc của nó. Điều này chứng minh khẳng định thứ nhất, và $l(n \infty) = n + 1$. Theo @prop:divl-sphere-classes, $D \sim d \, \infty$. Bây giờ ta dùng phần 1 của @thm:divl-dimension-bound.
:::

## Xuyến

::: proposition prop:divl-torus-spaces (Các không gian trên một xuyến) {lean="none: chứng minh cần phép đếm các không điểm và các cực điểm của một hàm eliptic, mà Mathlib không có"}
Cho $X = \mathbb{C}/\Lambda$.

1. Ta có $L(0) = L([0]) = \mathbb{C}$. Với $n \geq 2$, các hàm $1, \wp, \wp', \dots, \wp^{(n - 2)}$ lập thành một cơ sở của $L(n [0])$. Vậy $l(n [0]) = n$ với $n \geq 1$.
2. Với mỗi ước $D$ bậc $n \geq 1$, ta có $l(D) = n$. Nếu $\deg D = 0$ thì $l(D) = 1$ khi $D$ là ước chính, và $l(D) = 0$ trong trường hợp ngược lại.
:::

::: proof
1. Một hàm trong $L([0])$ có nhiều nhất một cực điểm đơn, nên nó là hằng số theo @cor:ell-no-order-one. Cho $n \geq 2$. Hàm $\wp^{(k)}$ có một cực điểm cấp $k + 2$ tại $[0]$ và không có cực điểm nào khác. Vậy $n$ hàm đó nằm trong $L(n [0])$, và chúng độc lập tuyến tính, vì cấp của chúng tại $[0]$ khác nhau. Cho $f \in L(n [0])$ có một cực điểm cấp $m \geq 2$ tại $[0]$. Trừ đi một bội của $\wp^{(m - 2)}$ sẽ hạ cấp của cực điểm. Sau hữu hạn bước, cực điểm có cấp không quá $1$, và phần còn lại là hằng số. Vậy các hàm đó sinh ra $L(n [0])$.
2. Cho $n \geq 1$, và chọn $b \in \mathbb{C}/\Lambda$ với $n b = S(D)$. Khi đó $D - n [b]$ có bậc $0$ và tổng $0$, nên $D \sim n [b]$ theo @prop:divl-torus-classes. Ánh xạ $f(z) \mapsto f(z + b)$ là một đẳng cấu $L(n [b]) \to L(n [0])$, nên $l(D) = n$. Bây giờ cho $\deg D = 0$, và cho $f \in L(D)$ khác không. Khi đó $\operatorname{div} f + D$ là ước hữu hiệu bậc $0$, nên nó bằng $0$, và $D = \operatorname{div}(1/f)$ là ước chính. Trong trường hợp đó $l(D) = l(0) = 1$.
:::

Trên xuyến, $l(D) = \deg D$ khi bậc dương, ít hơn một so với trên mặt cầu.

## Mặt siêu eliptic

Cho $h$ là một đa thức bậc $2g + 1$ có các nghiệm phân biệt, với $g \geq 1$, và cho $X$ là mặt compact $y^2 = h(x)$ giống $g$. Mặt này có một điểm $\infty$ duy nhất nằm trên $x = \infty$. Trong các bản đồ @eq:sdf-hyperelliptic-charts, hàm $v$ là một bản đồ tại đó, $u = 1/x$ có cấp $2$ và $y = v/u^{g + 1}$ có cấp $1 - 2(g + 1)$. Vậy
$$ \operatorname{ord}_\infty x = -2 , \qquad \operatorname{ord}_\infty y = -(2g + 1) . $$ {#eq:divl-hyperelliptic-orders}

::: proposition prop:divl-hyperelliptic-basis (Các hàm chỉ có cực điểm ở vô cực) {lean="none: chứng minh cần cấp của x và y tại các điểm của y² = h(x), đọc trong các bản đồ mà Mathlib không có"}
Cho $X$ là mặt $y^2 = h(x)$ với $\deg h = 2g + 1$. Các hàm phân hình trên $X$ không có cực điểm ngoài $\infty$ là các hàm $a(x) + b(x) \, y$ với $a$ và $b$ là đa thức. Với $n \geq 0$, các hàm
$$ x^i y^j , \qquad i \geq 0 , \quad j \in \{ 0, 1 \} , \quad 2i + (2g + 1) j \leq n , $$ {#eq:divl-hyperelliptic-basis}
lập thành một cơ sở của $L(n \infty)$.
:::

::: proof
Đặt $\sigma(x, y) = (x, -y)$, ánh xạ này mở rộng thành một ánh xạ song chỉnh hình của $X$ với $\sigma(\infty) = \infty$. Cho $f$ là một hàm phân hình không có cực điểm ngoài $\infty$. Khi đó $A = \frac{1}{2} (f + f \circ \sigma)$ và $B = \frac{1}{2} (f - f \circ \sigma)$ không có cực điểm ngoài $\infty$, và $f = A + B$, $A \circ \sigma = A$, $B \circ \sigma = - B$.

*Phần $A$ là một đa thức theo $x$.* Với $t \in \mathbb{C}$, các điểm có $x = t$ được $\sigma$ hoán đổi, nên $A$ nhận cùng một giá trị $a(t)$ tại các điểm đó. Tại nơi $h(t) \neq 0$, hàm $x$ là một bản đồ, nên $a$ chỉnh hình gần $t$. Gần một nghiệm $t_0$ của $h$, hàm $a$ bị chặn. Lý do là $A$ liên tục tại điểm nằm trên $t_0$, và $x$ là một phủ rẽ nhánh, nên các điểm nằm trên $t$ dần tới điểm đó khi $t \to t_0$. Theo định lý Riemann về điểm kỳ dị bỏ được, $a$ chỉnh hình trên $\mathbb{C}$. Vì $A$ có nhiều nhất một cực điểm tại $\infty$, ta có $|a(t)| \leq C |t|^m$ khi $|t|$ lớn, với một $C$ và một $m$ nào đó. Vậy $a$ là một đa thức, theo các ước lượng Cauchy.

*Phần $B$ bằng $b(x) \, y$.* Tại một điểm có $y = 0$ ta có $B = B \circ \sigma = - B$, nên $B$ triệt tiêu ở đó, còn $y$ có một không điểm đơn. Vậy $B/y$ không có cực điểm ngoài $\infty$. Hàm này bất biến dưới $\sigma$, nên theo phần đầu nó là một đa thức $b(x)$.

*Cơ sở.* Theo @eq:divl-hyperelliptic-orders, $x^i$ có cấp chẵn $-2i$ tại $\infty$ và $x^i y$ có cấp lẻ $-2i - 2g - 1$. Vậy các hàm $x^i y^j$ với $j \leq 1$ có cấp khác nhau tại $\infty$. Do đó cấp của một tổ hợp tuyến tính là cấp nhỏ nhất trong các cấp của các số hạng của nó. Một tổ hợp nằm trong $L(n \infty)$ đúng khi mỗi số hạng của nó nằm trong đó. Cùng sự kiện đó chứng tỏ các hàm này độc lập tuyến tính.
:::

@fig:divl-pole-orders đếm các hàm này với $g = 2$, tức là với $y^2 = x^5 - 1$. Các cấp cực điểm có thể có tại $\infty$ là $2i + 5j$, tức là $0, 2, 4, 5, 6, 7, \dots$, còn các cấp $1$ và $3$ không xuất hiện. Vậy
$$ l(n \infty) = 1, 1, 2, 2, 3, 4, 5 \qquad \text{với } n = 0, 1, \dots, 6 . $$ {#eq:divl-genus-two-dimensions}

::: figure fig:divl-pole-orders {fig=g6-divl-pole-orders width=0.85}
Các hàm $x^i y^j$ trên $y^2 = x^5 - 1$ được vẽ thành các điểm $(i, j)$, bên cạnh mỗi điểm là cấp $2i + 5j$ của cực điểm tại $\infty$. Đường xiên là $2i + 5j = 7$. Sáu điểm nằm trên đường đó và bên trái nó là cơ sở $1, x, x^2, x^3, y, xy$ của $L(7 \infty)$.
:::

Với $n = 3$, cận của @thm:divl-dimension-bound là $4$, nhưng $l(3 \infty) = 2$. Với $n \geq 2g - 1$, cơ sở @eq:divl-hyperelliptic-basis có $n + 1 - g$ phần tử, nên cận kia lớn hơn đúng $g$. @exr:divl-compute kiểm tra điều này với $g = 2$, và Chương 6 giải thích nó trên mọi mặt compact.

::: algorithm alg:divl-basis (Một cơ sở của $L(n \infty)$ trên $y^2 = h(x)$)
Đầu vào: giống $g \geq 1$ của mặt $y^2 = h(x)$ với $\deg h = 2g + 1$, và một số nguyên $n$.

Đầu ra: các cặp $(i, j)$ sao cho các hàm $x^i y^j$ lập thành một cơ sở của $L(n \infty)$, theo thứ tự tăng dần của cấp cực điểm $2i + (2g + 1) j$ tại $\infty$.

1. Với $m = 0, 1, \dots, n$: nếu $m$ chẵn, xuất $(m/2, 0)$.
2. Nếu $m$ lẻ và $m \geq 2g + 1$, xuất $((m - 2g - 1)/2, 1)$.
:::

::: lean alg:divl-basis
:::

Ở bước 2, không có cặp nào được xuất với các số lẻ $m < 2g + 1$. Đó là $g$ số $1, 3, \dots, 2g - 1$, các khoảng trống trong danh sách các cấp cực điểm. Hàm `Basis` của gói Go `divisors` thực hiện thuật toán này.

```go file=examples/G6/divisors/divisors.go region=basis
// Monomial is the function x^I y^J on a surface y^2 = h(x).
type Monomial struct{ I, J int }

// Pole returns the order of the pole of m at oo when deg h = 2g + 1.
func (m Monomial) Pole(g int) int { return 2*m.I + (2*g+1)*m.J }

// Basis returns the functions x^i y^j that form a basis of L(n oo) on
// y^2 = h(x) with deg h = 2g + 1, by increasing order of the pole.
func Basis(g, n int) []Monomial {
    var b []Monomial
    for m := 0; m <= n; m++ {
        if m%2 == 0 {
            b = append(b, Monomial{m / 2, 0})
        } else if m >= 2*g+1 {
            b = append(b, Monomial{(m - 2*g - 1) / 2, 1})
        }
    }
    return b
}
```

## Tìm không điểm bằng chuẩn

Với một hàm $f = a(x) + b(x) \, y \neq 0$, chuẩn $N = f \cdot (f \circ \sigma) = a^2 - b^2 h$ là một đa thức theo $x$. Nó định vị các không điểm của $f$. Giả sử $a$ và $b$ không có nghiệm chung, và cho $r$ là một nghiệm bội $k$ của $N$. Nếu $b(r) = 0$ thì $a(r)^2 = N(r) = 0$, điều này bị loại trừ. Vậy $b(r) \neq 0$, và trên $x = r$, hàm $f$ triệt tiêu tại điểm $P = (r, - a(r)/b(r))$ và không ở đâu khác. Nếu $h(r) \neq 0$ thì $f(\sigma(P)) \neq 0$ và $x - r$ có cấp $1$ tại $P$, nên $\operatorname{ord}_P f = \operatorname{ord}_P N(x) = k$. Nếu $h(r) = 0$ thì $\sigma(P) = P$ và $x - r$ có cấp $2$ tại $P$, nên $2 \operatorname{ord}_P f = 2k$ và một lần nữa $\operatorname{ord}_P f = k$. Trong cả hai trường hợp, $P$ là một không điểm cấp $k$.

::: algorithm alg:divl-divisor (Ước của một hàm) {lean="none: thư viện này chỉ có cấp của các hàm của x, chưa có trường hợp a + b y"}
Đầu vào: một hàm hữu tỉ $p/q$ trên $\mathbb{P}^1$ với các đa thức khác không $p$ và $q$, hoặc một hàm $a(x) + b(x) \, y \neq 0$ trên $y^2 = h(x)$, trong đó $\deg h = 2g + 1$ và $h$ có các nghiệm phân biệt. Mọi hệ số đều hữu tỉ.

Đầu ra: ước, dưới dạng một danh sách các điểm kèm cấp.

1. Với $p/q$: chia $p$ và $q$ cho ước chung lớn nhất của chúng. Xuất các nghiệm của $p$ kèm bội của chúng, các nghiệm của $q$ kèm bội lấy dấu âm, và $\infty$ kèm cấp $\deg q - \deg p$.
2. Với $a + b y$: cho $G$ là ước chung lớn nhất của $a$ và $b$, và $a = G a_1$, $b = G b_1$.
3. Với mỗi nghiệm $r$ bội $m$ của $G$: nếu $h(r) \neq 0$, cộng $m$ vào cấp tại cả hai điểm $(r, \pm \sqrt{h(r)})$. Nếu $h(r) = 0$, cộng $2m$ vào cấp tại $(r, 0)$.
4. Với mỗi nghiệm $r$ bội $k$ của $N_1 = a_1^2 - b_1^2 h$: cộng $k$ vào cấp tại $(r, - a_1(r)/b_1(r))$.
5. Xuất các điểm của bước 3 và bước 4 kèm cấp của chúng, và $\infty$ kèm cấp $- \max(2 \deg a, \, 2 \deg b + 2g + 1)$, trong đó đa thức nào bằng không thì được bỏ ra khỏi phép lấy cực đại.
:::

Chương trình tính các ước chung lớn nhất và các bội một cách chính xác, và chỉ tính các nghiệm bằng số. Chẳng hạn, hàm $f = x - 1 + y$ trên $y^2 = x^5 - 1$ có chuẩn
$$ (x - 1)^2 - x^5 + 1 = - (x - 1)(x^4 + x^3 + x^2 + 2) . $$
Vậy $f$ có các không điểm đơn tại $Q_0 = (1, 0)$ và tại bốn điểm $(r, 1 - r)$ với $r^4 + r^3 + r^2 + 2 = 0$, và một cực điểm cấp $5$ tại $\infty$.

::: check chk:divl-spaces
1. Tìm cơ sở của $L(2 [0])$ và của $L(\infty - [1])$ trên $\mathbb{P}^1$.
2. Trên một xuyến, cho $a \neq 0$. Tìm một hàm sinh ra không gian $L([a] + [-a] - 2 [0])$.
3. Trên $y^2 = x^5 - 1$, tìm $l(2 \infty - P_+)$ và $l(2 \infty - P_+ - P_-)$.
:::
