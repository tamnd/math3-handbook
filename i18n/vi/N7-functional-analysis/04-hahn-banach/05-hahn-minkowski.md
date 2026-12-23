---
title: Phiếm hàm Minkowski
source: content/N7-functional-analysis/04-hahn-banach/05-hahn-minkowski.md
source_hash: "5b4f746e"
translator: agent
reviewed_by: ""
---

Dạng hình học của định lý Hahn-Banach tách các tập lồi bằng các siêu phẳng. Để đi tới nó từ dạng giải tích, ta cần một phiếm hàm dưới tuyến tính được dựng từ một tập lồi. Minkowski đã tìm ra nó: đo mỗi vectơ bằng hệ số phóng to tập hợp cho tới khi tập chứa vectơ đó.

## Tập hút và tập cân

::: definition def:hahn-absorbing (Tập hút và tập cân)
Cho $C$ là một tập con của một không gian vectơ thực $X$. Tập $C$ là **hút** nếu với mỗi $x \in X$ có một $t > 0$ với $x \in t C$. Tập $C$ là **cân** nếu $\lambda C \subseteq C$ với mỗi số thực $\lambda$ thỏa $|\lambda| \le 1$.
:::

::: lean def:hahn-absorbing
:::

Một tập hút chứa $0$, như trường hợp $x = 0$ cho thấy. Cho $C$ lồi và hút. Nếu $x \in t C$ và $s \ge t$, thì $x/s = (t/s)(x/t) + (1 - t/s) \, 0$ là một tổ hợp lồi của hai điểm của $C$, nên $x \in s C$. Do đó tập các $t > 0$ với $x \in t C$ là một khoảng chạy tới $\infty$. Một tập lồi với $0 \in C$ là cân khi và chỉ khi $C = -C$.

Trong một không gian định chuẩn, mỗi tập $C$ chứa một hình cầu $B(0, r)$ là hút, vì $x \in t C$ với $t > \lVert x \rVert/r$. Hình cầu đơn vị của một chuẩn là lồi, hút và cân. Một tam giác trong $\mathbb{R}^2$ chứa $0$ ở bên trong là lồi và hút, nhưng không cân. Một đoạn thẳng có trung điểm $0$ trong $\mathbb{R}^2$ là lồi và cân, nhưng không hút.

## Phiếm hàm Minkowski

::: definition def:hahn-gauge (Phiếm hàm Minkowski)
Cho $C$ là một tập con lồi và hút của một không gian vectơ thực $X$. **Phiếm hàm Minkowski** của $C$ là
$$ p_C(x) = \inf \{ t > 0 : x \in t C \} . $$
Nó cũng được gọi là cỡ của $C$.
:::

::: lean def:hahn-gauge
:::

::: proposition prop:hahn-gauge (Các tính chất của phiếm hàm Minkowski)
Cho $C$ là một tập con lồi và hút của một không gian vectơ thực $X$.

1. Phiếm hàm $p_C$ dưới tuyến tính, và $p_C \ge 0$.
2. $\{ x : p_C(x) < 1 \} \subseteq C \subseteq \{ x : p_C(x) \le 1 \}$.
3. Cho $X$ là một không gian định chuẩn, và cho $C$ mở với $B(0, r) \subseteq C$. Khi đó $p_C(x) \le \lVert x \rVert/r$, bất đẳng thức $|p_C(x) - p_C(y)| \le \lVert x - y \rVert/r$ đúng, và $C = \{ x : p_C(x) < 1 \}$.
4. Nếu $C$ cân, thì $p_C$ là một nửa chuẩn.
5. Nếu $C$ là hình cầu đơn vị mở hoặc đóng của một chuẩn, thì $p_C$ là chuẩn đó.
:::

::: proof
1. Mỗi $x$ nằm trong $t C$ với mọi $t$ đủ lớn, nên $p_C(x)$ là một số thực $\ge 0$. Với $s > 0$, $x \in t C$ khi và chỉ khi $s x \in s t C$, nên $p_C(s x) = s \, p_C(x)$. Ngoài ra $p_C(0) = 0$, vì $0 \in t C$ với mỗi $t > 0$. Cho $x, y \in X$ và $\varepsilon > 0$. Theo nhận xét sau @def:hahn-absorbing, $x \in s C$ với $s = p_C(x) + \varepsilon$ và $y \in t C$ với $t = p_C(y) + \varepsilon$. Khi đó
$$ x + y = (s + t) \Big( \frac{s}{s + t} \cdot \frac{x}{s} + \frac{t}{s + t} \cdot \frac{y}{t} \Big) \in (s + t) C , $$
vì $C$ lồi. Vậy $p_C(x + y) \le p_C(x) + p_C(y) + 2 \varepsilon$ với mỗi $\varepsilon > 0$.
2. Nếu $p_C(x) < 1$, thì $x \in t C$ với một $t < 1$ nào đó, và do đó $x \in 1 \cdot C$. Nếu $x \in C$, thì $t = 1$ thuộc tập trong định nghĩa, nên $p_C(x) \le 1$.
3. Với $s > \lVert x \rVert/r$, vectơ $x/s$ nằm trong $B(0, r) \subseteq C$, nên $p_C(x) \le s$. Do đó $p_C(x) \le \lVert x \rVert/r$. Theo phần 1, $p_C(x) \le p_C(y) + p_C(x - y) \le p_C(y) + \lVert x - y \rVert/r$, và điều tương tự đúng khi đổi chỗ $x$ và $y$. Cho $x \in C$. Vì $C$ mở, $(1 + \varepsilon) x \in C$ với một $\varepsilon > 0$ nào đó. Khi đó $p_C(x) \le 1/(1 + \varepsilon) < 1$. Cùng với phần 2, $C = \{ p_C < 1 \}$.
4. Nếu $C$ cân, thì $-C = C$, nên $p_C(-x) = p_C(x)$. Cùng với phần 1, $p_C(t x) = |t| \, p_C(x)$ với mọi số thực $t$, và $p_C$ là một nửa chuẩn.
5. Với hình cầu mở, $x \in t C$ khi và chỉ khi $\lVert x \rVert < t$. Với hình cầu đóng, $x \in t C$ khi và chỉ khi $\lVert x \rVert \le t$. Trong cả hai trường hợp, infimum của các $t > 0$ này là $\lVert x \rVert$.
:::

::: lean prop:hahn-gauge
:::

Phần 3 nói rằng biên của một tập lồi mở $C$ là tập mức $p_C = 1$. Với một vectơ $x$ có $p_C(x) > 0$, tia từ $0$ qua $x$ rời khỏi $C$ tại điểm $x/p_C(x)$. Vậy $p_C(x)$ là độ dài của $x$ khi lấy đơn vị là đoạn trên tia đi từ $0$ tới biên.

::: example ex:hahn-gauge-triangle (Cỡ của một tam giác)
Cho $C$ là tam giác trong $\mathbb{R}^2$ có các đỉnh $(-1, -1)$, $(2, -1)$ và $(-1, 2)$. Nó là tập các $(x, y)$ với $x \ge -1$, $y \ge -1$ và $x + y \le 1$. Khi đó $t C$ được cho bởi $x \ge -t$, $y \ge -t$ và $x + y \le t$, nên
$$ p_C(x, y) = \max(-x, -y, x + y) . $$
Giá trị lớn nhất này không bao giờ âm. Với $v = (1, \frac12)$ ta được $p_C(v) = \frac32$, và tia từ $0$ qua $v$ rời khỏi $C$ tại $v/p_C(v) = (\frac23, \frac13)$, trên cạnh $x + y = 1$. Với $-v$ ta được $p_C(-v) = 1$, nên $p_C$ không chẵn, và nó không phải là một nửa chuẩn. @fig:hahn-gauge vẽ ba tập mức.
:::

::: figure fig:hahn-gauge {fig=n7-hahn-gauge width=0.5}
Tam giác $C$ có các đỉnh $(-1, -1)$, $(2, -1)$ và $(-1, 2)$ là tập mức dưới $p_C \le 1$. Các tập mức $p_C = \frac12$ và $p_C = \frac32$ là biên của các tam giác $\frac12 C$ và $\frac32 C$. Điểm $v = (1, \frac12)$ nằm trên $p_C = \frac32$, và tia từ $0$ qua $v$ gặp biên của $C$ tại $(\frac23, \frac13)$.
:::

## Tính cỡ của một đa giác

Phương pháp của @ex:hahn-gauge-triangle dùng được cho mọi đa giác lồi chứa $0$ ở bên trong. Mỗi cạnh từ một đỉnh $v$ tới đỉnh tiếp theo $w$, theo thứ tự ngược chiều kim đồng hồ, nằm trên một đường thẳng $\langle a, x \rangle = b$. Ở đây $a = (w_2 - v_2, v_1 - w_1)$ là một vectơ pháp tuyến hướng ra ngoài $C$, và $b = \langle a, v \rangle > 0$, vì $0$ nằm bên trong. Đa giác là tập nơi $\langle a_i, x \rangle \le b_i$ với mỗi cạnh $i$, và $t C$ là tập nơi $\langle a_i, x \rangle \le t b_i$. Vậy $p_C(x) = \max_i \langle a_i, x \rangle / b_i$, và số này $\ge 0$.

::: algorithm alg:hahn-gauge (Cỡ của một đa giác lồi)
1. cho các đỉnh $v_1, \dots, v_N$ của một đa giác lồi $C$, theo thứ tự ngược chiều kim đồng hồ quanh một điểm $0$ bên trong $C$, và một điểm $x$
2. với mỗi $i$, gọi $w$ là đỉnh sau $v = v_i$, đặt $a_i = (w_2 - v_2, v_1 - w_1)$ và $b_i = \langle a_i, v \rangle$
3. trả về số lớn nhất trong $0$ và các số $\langle a_i, x \rangle / b_i$
:::

```go file=examples/N7/hahnbanach/hahnbanach.go region=gauge
g := 0.0
n := len(corners)
for i := range corners {
    v, w := corners[i], corners[(i+1)%n]
    a := Vec{w[1] - v[1], v[0] - w[0]} // the outer normal of the edge
    b := dot(a, v)                     // b > 0 since 0 is inside
    g = math.Max(g, dot(a, x)/b)
}
return g
```

Với tam giác của @ex:hahn-gauge-triangle, ba cạnh cho $(a_i, b_i) = ((0, -3), 3)$, $((3, 3), 3)$ và $((-3, 0), 3)$. Vậy chương trình tính $\max(-y, x + y, -x)$, như trong ví dụ. Số $0$ ở bước 3 không thay đổi gì khi $0$ nằm bên trong $C$. Nó chỉ bảo vệ chương trình khỏi một danh sách đỉnh không bao quanh $0$.

::: check chk:hahn-minkowski
1. Tìm phiếm hàm Minkowski của đĩa bán kính $2$ tâm $0$ trong $\mathbb{R}^2$, và của nửa mặt phẳng $\{ (x, y) : x < 1 \}$.
2. Với tam giác của @ex:hahn-gauge-triangle, tìm $p_C(-2, 3)$, và điểm mà tia từ $0$ qua $(-2, 3)$ rời khỏi $C$.
3. Đĩa mở bán kính $1$ tâm $(\frac12, 0)$ có hút trong $\mathbb{R}^2$ không? Nó có cân không?
:::
