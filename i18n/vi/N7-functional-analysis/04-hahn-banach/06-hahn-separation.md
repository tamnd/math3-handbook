---
title: Tách các tập lồi
source: content/N7-functional-analysis/04-hahn-banach/06-hahn-separation.md
source_hash: "42435267"
translator: agent
reviewed_by: ""
---

Cho $X$ là một không gian định chuẩn. Với $f \in X^*$, $f \ne 0$, và một số thực $c$, tập $H = \{ x : f(x) = c \}$ là một siêu phẳng đóng. Nó cắt $X$ thành hai nửa không gian $f \le c$ và $f \ge c$. Siêu phẳng tách hai tập $A$ và $B$ nếu $f \le c$ trên $A$ và $f \ge c$ trên $B$. Nó tách ngặt hai tập đó nếu $\sup_A f < c < \inf_B f$. Mục này chứng minh rằng các tập lồi rời nhau có thể được tách, dưới một điều kiện mở hoặc một điều kiện compact. Công cụ là phiếm hàm Minkowski.

## Một điểm và một tập lồi mở

::: lemma lem:hahn-point-open (Một điểm nằm ngoài một tập lồi mở)
Cho $C$ là một tập con lồi mở khác rỗng của một không gian định chuẩn $X$, và cho $x_0 \in X$ với $x_0 \notin C$. Khi đó có một $f \in X^*$ với $f(x) < f(x_0)$ với mọi $x \in C$.
:::

::: proof
Chọn $c_0 \in C$. Khẳng định cho $C - c_0$ và $x_0 - c_0$ cho khẳng định cho $C$ và $x_0$, vì $f(x - c_0) < f(x_0 - c_0)$ nghĩa là $f(x) < f(x_0)$. Vậy ta có thể giả sử $0 \in C$. Vì $C$ mở nên $B(0, r) \subseteq C$ với một $r > 0$ nào đó. Đặt $p = p_C$ là phiếm hàm Minkowski của $C$. Theo @prop:hahn-gauge, $p$ dưới tuyến tính, $p(x) \le \lVert x \rVert / r$, và $C = \{ p < 1 \}$.

Bây giờ $x_0 \ne 0$, vì $0 \in C$. Đặt $M = \mathbb{R} x_0$ và $g(t x_0) = t$. Vì $x_0 \notin C$ nên $p(x_0) \ge 1$. Với $t > 0$ điều này cho $g(t x_0) = t \le t \, p(x_0) = p(t x_0)$. Với $t \le 0$ ta có $g(t x_0) = t \le 0 \le p(t x_0)$. Vậy $g \le p$ trên $M$. Theo @thm:hahn-dominated, có một $f$ tuyến tính trên $X$ với $f = g$ trên $M$ và $f \le p$. Khi đó $f(x) \le \lVert x \rVert/r$ và $-f(x) = f(-x) \le \lVert x \rVert/r$, nên $f \in X^*$. Với $x \in C$ ta được $f(x) \le p(x) < 1 = f(x_0)$.
:::

::: lean lem:hahn-point-open
:::

## Hai tập lồi

::: theorem thm:hahn-separation-open (Tách, khi một tập mở)
Cho $A$ và $B$ là hai tập con lồi khác rỗng rời nhau của một không gian định chuẩn $X$, và cho $A$ mở. Khi đó có một $f \in X^*$ và một số thực $c$ với
$$ f(a) < c \le f(b) \qquad \text{với mọi } a \in A , \ b \in B . $$
:::

::: proof
Đặt $C = A - B = \{ a - b : a \in A, \ b \in B \}$. Tập này lồi, vì $A$ và $B$ lồi. Nó mở, vì nó là hợp của các tập mở $A - b$ theo $b \in B$. Nó khác rỗng, và $0 \notin C$, vì $A \cap B = \emptyset$. Theo @lem:hahn-point-open với $x_0 = 0$, có một $f \in X^*$ với $f(a - b) < 0$, tức là $f(a) < f(b)$, với mọi $a \in A$ và $b \in B$.

Đặt $c = \sup_A f$. Khi đó $c$ hữu hạn, và $f(a) \le c \le f(b)$. Ngoài ra $f \ne 0$, nên $f(z) = 1$ với một $z$ nào đó. Với $a \in A$, điểm $a + s z$ nằm trong $A$ với một $s > 0$ nào đó, vì $A$ mở. Vậy $f(a) < f(a) + s = f(a + s z) \le c$.
:::

::: lean thm:hahn-separation-open
:::

@thm:hahn-separation-open là **định lý tách Hahn-Banach**. @fig:hahn-separation minh họa nó trong mặt phẳng.

::: figure fig:hahn-separation {fig=n7-hahn-separation width=0.55}
Một đĩa mở $A$, vẽ với biên nét đứt, và một tam giác đóng $B$. Đường thẳng $f = c$ với $f(x, y) = x + 0.3 y$ và $c = 0.25$ tách chúng: $f < c$ trên $A$ và $f > c$ trên $B$.
:::

Định lý không cần tính compact, và hai tập có thể có khoảng cách $0$. Chẳng hạn, nửa mặt phẳng mở $y < 0$ và nửa mặt phẳng đóng $y \ge 0$ được tách bởi $f(x, y) = y$ và $c = 0$, nhưng không tách ngặt.

## Tách ngặt

::: theorem thm:hahn-separation-strict (Tách ngặt)
Cho $A$ và $B$ là hai tập con lồi khác rỗng rời nhau của một không gian định chuẩn $X$, cho $A$ đóng, và cho $B$ compact. Khi đó có một $f \in X^*$ với $\sup_A f < \inf_B f$.
:::

::: proof
Hàm $d(x) = \operatorname{dist}(x, A)$ có $|d(x) - d(y)| \le \lVert x - y \rVert$, nên nó liên tục. Nó dương trên $B$, vì $A$ đóng và $A \cap B = \emptyset$. Theo định lý giá trị cực trị (@thm:mcont-extreme-value), $d$ có giá trị nhỏ nhất $2 \delta > 0$ trên tập compact $B$.

Đặt $U = A + B(0, \delta)$ là tập các điểm $a + u$ với $a \in A$ và $\lVert u \rVert < \delta$. Tập này mở, vì là hợp của các hình cầu mở. Nó lồi, vì là tổng của hai tập lồi. Nó rời $B$, vì mỗi điểm của $U$ có khoảng cách $< \delta$ tới $A$. Theo @thm:hahn-separation-open, có $f \in X^*$ và $c$ với $f(a) + f(u) < c \le f(b)$ với mọi $a \in A$, $\lVert u \rVert < \delta$ và $b \in B$. Như trong chứng minh đó, $f \ne 0$. Cận trên đúng của $f(u)$ trên $\lVert u \rVert < \delta$ là $\delta \lVert f \rVert$. Vậy $\sup_A f \le c - \delta \lVert f \rVert < c \le \inf_B f$.
:::

::: lean thm:hahn-separation-strict
:::

Cả hai điều kiện của định lý đều quan trọng. @fig:hahn-strict cho thấy một trường hợp mà chúng thỏa, và một trường hợp hai tập đóng mà không đường thẳng nào tách ngặt được.

::: figure fig:hahn-strict {fig=n7-hahn-strict width=0.95}
Bên trái: tập lồi đóng $y \ge \frac12 (x + 0.4)^2 + 0.8$ và một đĩa compact. Một dải có độ rộng dương nằm giữa chúng, đi qua hai điểm gần nhau nhất. Bên phải: các tập lồi đóng $x y \ge 1$ với $x > 0$, và $y \le 0$. Chúng rời nhau, nhưng khoảng cách giữa chúng là $0$, và chỉ có đường thẳng $y = 0$ tách chúng.
:::

Trong hình bên phải của @fig:hahn-strict, cho $f(x, y) = \alpha x + \beta y$ bị chặn trên trên nửa mặt phẳng $y \le 0$. Khi đó $\alpha = 0$ và $\beta \ge 0$. Vậy $\sup f = 0$ trên nửa mặt phẳng, và $\inf f = 0$ trên tập kia, dọc theo các điểm $(x, 1/x)$ khi $x \to \infty$. Do đó không phiếm hàm nào tách ngặt hai tập này.

::: corollary cor:hahn-closed-convex (Tập lồi đóng)
Cho $A$ là một tập con lồi đóng khác rỗng của một không gian định chuẩn $X$, và cho $x_0 \in X$ với $x_0 \notin A$. Khi đó có một $f \in X^*$ với $\sup_A f < f(x_0)$. Vậy $A$ là giao của các nửa không gian đóng $\{ f \le c \}$ chứa nó.
:::

::: proof
Áp dụng @thm:hahn-separation-strict cho $A$ và tập compact $B = \{ x_0 \}$. Mỗi nửa không gian đóng chứa $A$ đều chứa giao đó. Ngược lại, một điểm $x_0 \notin A$ nằm ngoài nửa không gian $\{ f \le \sup_A f \}$, vốn chứa $A$.
:::

::: lean cor:hahn-closed-convex
:::

## Khi phép tách thất bại

Không thể bỏ tính mở hoặc tính đóng, ngay cả với một không gian con.

::: example ex:hahn-dense-subspace (Một không gian con trù mật)
Trong $\ell^2$, không gian con $c_{00}$ lồi và trù mật, và $x_0 = (1, \frac12, \frac13, \ldots)$ không thuộc $c_{00}$. Giả sử $f \in (\ell^2)^*$ và $f \le c$ trên $c_{00}$. Khi đó $f = 0$ trên $c_{00}$, vì nếu không thì $f(t y)$ không bị chặn theo $t$ với một $y \in c_{00}$ nào đó. Theo tính trù mật, $f = 0$ trên $\ell^2$. Vậy không siêu phẳng đóng nào tách $c_{00}$ khỏi $x_0$. Tập $c_{00}$ không mở cũng không đóng.
:::

Cũng không thể bỏ tính lồi. @fig:hahn-not-convex cho thấy hai cặp tập rời nhau trong mặt phẳng mà không đường thẳng nào tách được. Trong cặp bên trái, một đĩa nằm trong lỗ của một vành khuyên. Trong cặp bên phải, hai cái lược có răng cài vào nhau.

::: figure fig:hahn-not-convex {fig=n7-hahn-not-convex width=0.95}
Bên trái: một vành khuyên và một đĩa nằm trong lỗ của nó. Bên phải: hai cái lược có răng cài vào nhau. Trong mỗi cặp, hai tập rời nhau và đóng, nhưng không đường thẳng nào để mỗi tập nằm ở một phía. Trong mỗi cặp, ít nhất một trong hai tập không lồi.
:::

## Tính một đường thẳng tách

Trong mặt phẳng, cho $P$ và $Q$ là các tập hữu hạn. Bao lồi của chúng là các đa giác compact. Hai bao lồi rời nhau đúng khi $0$ không thuộc tập $K$ các hiệu $x - y$, với $x$ trong bao lồi của $P$ và $y$ trong bao lồi của $Q$. Tập $K$ là bao lồi của tập hữu hạn $D = P - Q$. Gọi $z$ là điểm của $K$ gần $0$ nhất.

Nếu $0 \notin K$ thì $z$ nằm trên biên của $K$, nên nằm trên một đoạn thẳng nối hai điểm của $D$. Với mỗi $k \in K$, đoạn thẳng từ $z$ đến $k$ nằm trong $K$, nên $\lvert z + \lambda (k - z) \rvert^2 \ge \lvert z \rvert^2$ với $0 \le \lambda \le 1$. Đạo hàm tại $\lambda = 0$ cho $\langle z, k \rangle \ge \lvert z \rvert^2$. Ngược lại, nếu $\langle z, s \rangle \ge \lvert z \rvert^2 > 0$ với mỗi $s \in D$ thì điều đó cũng đúng trên $K$, và $0 \notin K$. Khi đó $f(x) = \langle z, x \rangle$ có $f(p) - f(q) \ge \lvert z \rvert^2$ với $p \in P$ và $q \in Q$. Đây là chứng minh của @thm:hahn-separation-strict được làm cụ thể: $\lvert z \rvert$ là khoảng cách giữa hai bao lồi.

::: algorithm alg:hahn-separate (Một đường thẳng giữa hai tập hữu hạn trong mặt phẳng)
1. cho các tập hữu hạn $P$ và $Q$ trong $\mathbb{R}^2$
2. gọi $D$ là tập các hiệu $p - q$ với $p \in P$ và $q \in Q$
3. gọi $z$ là điểm gần $0$ nhất trên mọi đoạn thẳng $[s, t]$ với $s, t \in D$
4. nếu $z = 0$, hoặc $\langle z, s \rangle < \lvert z \rvert^2$ với một $s \in D$ nào đó, trả về rằng các bao lồi giao nhau
5. gọi $c$ là trung điểm của $\min_P \langle z, p \rangle$ và $\max_Q \langle z, q \rangle$, rồi trả về $f(x) = \langle z, x \rangle$ và $c$
:::

```go file=examples/N7/hahnbanach/hahnbanach.go region=separate
var diff []Vec
for _, pi := range p {
    for _, qj := range q {
        diff = append(diff, sub(pi, qj))
    }
}
z = diff[0]
for _, s := range diff {
    for _, t := range diff {
        if w := nearestOnSegment(s, t); dot(w, w) < dot(z, z) {
            z = w
        }
    }
}
zz := dot(z, z)
for _, s := range diff {
    if dot(z, s) < zz*(1-1e-12) {
        return z, 0, false // z is not the nearest point: 0 is in the hull
    }
}
if zz == 0 {
    return z, 0, false
}
minP, maxQ := math.Inf(1), math.Inf(-1)
for _, pi := range p {
    minP = math.Min(minP, dot(z, pi))
}
for _, qj := range q {
    maxQ = math.Max(maxQ, dot(z, qj))
}
return z, (minP + maxQ) / 2, true
```

Phép kiểm tra ở bước 4 dùng một dung sai tương đối $10^{-12}$, vì $z$ được tính bằng dấu phẩy động. Với $P = \{ (0, 0), (1, 0) \}$ và $Q = \{ (0, 2), (1, 2) \}$, chương trình trả về $z = (0, -2)$ và $c = -2$. Vậy $f(x, y) = -2 y$, và đường thẳng $f = c$ là $y = 1$, nằm giữa hai đoạn thẳng. Với hai đoạn thẳng cắt nhau $P = \{ (0, 0), (2, 2) \}$ và $Q = \{ (0, 2), (2, 0) \}$, chương trình báo rằng các bao lồi giao nhau. Với $m$ điểm trong $D$, chương trình xét khoảng $m^2$ đoạn thẳng.

::: check chk:hahn-separation
1. Tìm mọi $c$ để đường thẳng $2 x + y = c$ tách đĩa đơn vị mở khỏi điểm $(2, 1)$.
2. Chứng minh rằng hai tập con lồi đóng khác rỗng rời nhau của $\mathbb{R}$ luôn tách ngặt được. Vì sao điều này sai trong $\mathbb{R}^2$?
3. Trong chứng minh của @thm:hahn-separation-strict, ta dùng tính compact của $B$ ở đâu?
:::
