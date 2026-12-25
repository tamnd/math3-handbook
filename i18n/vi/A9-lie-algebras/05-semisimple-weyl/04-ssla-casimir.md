---
title: "Phần tử Casimir"
source: content/A9-lie-algebras/05-semisimple-weyl/04-ssla-casimir.md
source_hash: "6fd80eb8"
translator: agent
reviewed_by: ""
---

Ta nhân mỗi vectơ của một cơ sở với vectơ đối ngẫu của nó rồi cộng các tích. Kết quả là một toán tử trên mỗi môđun.

## Định nghĩa

::: definition def:ssla-casimir (Phần tử Casimir)
Cho $L$ là một đại số Lie hữu hạn chiều trên một trường $k$, với một dạng song tuyến bất biến, đối xứng và không suy biến $\beta$. Cho $x_1, \dots, x_d$ là một cơ sở của $L$, và $y_1, \dots, y_d$ là cơ sở đối ngẫu của nó dưới $\beta$. Khi $L$ tác động lên một môđun $W$, **phần tử Casimir** của $\beta$ là toán tử
$$ c_\beta = \sum_{i=1}^{d} (x_i)_W(y_i)_W . $$
Với $L$ nửa đơn trên $\mathbb{C}$ và một môđun trung thành $V$, ta viết $c_V$ cho phần tử Casimir của dạng vết $\beta_V$.
:::

::: lean def:ssla-casimir
:::

Toán tử này không phụ thuộc vào cơ sở. Cho $x'_i = \sum_j P_{ij}x_j$ là một cơ sở khác, với cơ sở đối ngẫu $y'_i = \sum_l R_{il}y_l$. Khi đó $\delta_{ij} = \beta(x'_i, y'_j) = \sum_l P_{il}R_{jl}$, nên $PR^T = I$, và khi đó $P^TR = I$. Vậy
$$ \sum_i x'_iy'_i = \sum_{j,l}\left(\sum_i P_{ij}R_{il}\right)x_jy_l = \sum_j x_jy_j . $$
Nó có phụ thuộc vào dạng: với $t \neq 0$ cơ sở đối ngẫu dưới $t\beta$ là $t^{-1}y_i$, nên $c_{t\beta} = t^{-1}c_\beta$. Các tích $x_iy_i$ là tích của các toán tử trên $W$. Chúng không phải là các móc, và $c_\beta$ nói chung không phải là tác động của một phần tử của $L$.

::: algorithm alg:ssla-casimir (Ma trận của phần tử Casimir)
Đầu vào: các ma trận $X_1, \dots, X_d$ của một cơ sở của $L$ trên một môđun $W$, và ma trận $Q$ của @alg:ssla-dual-basis. Đầu ra: ma trận của $c_\beta$ trên $W$.

1. bắt đầu với $C = 0$.
2. với mỗi $i$, tính $Y = \sum_j Q_{ij}X_j$ và cộng $X_iY$ vào $C$.
3. trả về $C$.
:::

```go file=examples/A9/casimir/casimir.go region=casimir
c := algebras.Zero(n, n)
for i := range w {
    y := algebras.Zero(n, n) // the matrix of y_i on w
    for j := range w {
        scaledAdd(y, w[j], q[i][j])
    }
    c = algebras.Add(c, algebras.Mul(w[i], y), 1)
}
return c
```

## Nó giao hoán với tác động

::: proposition prop:ssla-casimir-commutes (Phần tử Casimir giao hoán với $L$) {lean="none: Mathlib has no Casimir element of a module of a semisimple Lie algebra"}
Cho $L$ và $\beta$ như trong @def:ssla-casimir, trên một trường $k$. Khi đó $x_Wc_\beta = c_\beta x_W$ khi $L$ tác động lên một môđun $W$ bất kỳ, với mọi $x \in L$.
:::

::: proof
Với các toán tử, $[a, bc] = abc - bca = [a, b]c + b[a, c]$. Cho $[x, x_i] = \sum_j a_{ij}x_j$. Theo @lem:ssla-dual-action, $[x, y_i] = -\sum_j a_{ji}y_j$. Ta viết $x$ cho $x_W$. Khi đó
$$ [x, c_\beta] = \sum_i [x, x_i]y_i + \sum_i x_i[x, y_i] = \sum_{i,j} a_{ij}x_jy_i - \sum_{i,j} a_{ji}x_iy_j . $$
Khi ta đổi tên $i$ và $j$ cho nhau trong tổng thứ hai, nó trở thành tổng thứ nhất. Vậy hiệu bằng $0$.
:::

Vậy $c_\beta$ là một đồng cấu môđun trên $L$ từ $W$ đến $W$. Hạt nhân, ảnh và các không gian riêng của nó là các môđun con.

::: proposition prop:ssla-casimir-scalar (Vô hướng của phần tử Casimir) {lean="none: Mathlib has no Casimir element of a module of a semisimple Lie algebra"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và cho $V$ là một môđun trung thành hữu hạn chiều trên $L$.

1. Vết của $c_V$ trên $V$ là $\dim L$.
2. Nếu $V$ bất khả quy, thì $c_V$ tác động lên $V$ như số $\dim L/\dim V$.
:::

::: proof
1. Vết là $\sum_i \operatorname{tr}(x_iy_i) = \sum_i \beta_V(x_i, y_i) = \dim L$.
2. Cho $\lambda$ là một trị riêng của $c_V$. Không gian riêng của nó là một môđun con và khác $0$, nên nó là $V$. Vậy $c_V = \lambda \operatorname{id}$, và $\lambda \dim V = \dim L$ theo phần 1.
:::

Chứng minh của phần 2 dùng ý tưởng của [[schur-lemma|bổ đề Schur]], và nó cần một trị riêng trong $\mathbb{C}$. Với mọi $\beta$ bất biến không suy biến, cùng lập luận chỉ ra rằng $c_\beta$ tác động lên mỗi môđun bất khả quy như một số.

## Các giá trị cho $\mathfrak{sl}_2$ và $\mathfrak{sl}_3$

::: example ex:ssla-casimir-sl2 (Phần tử Casimir của $\mathfrak{sl}_2$)
Lấy dạng $\operatorname{tr}(xy)$ của $\mathbb{C}^2$. Theo @ex:ssla-dual-sl2 phần tử Casimir của nó là
$$ c = ef + \tfrac12h^2 + fe, $$
toán tử của @prop:sltw-c-central. Trên $V(m)$ nó là một số (@prop:sltw-c-scalar). Ta tìm lại số này trên $v_0$: $efv_0 = mv_0$, $\tfrac12h^2v_0 = \tfrac12m^2v_0$ và $fev_0 = 0$. Vậy
$$ c = \tfrac12m(m + 2) \quad \text{trên } V(m) . $$
Trên $V(1)$ đây là $\tfrac32 = \dim L/\dim V$. Dạng Killing là $4\operatorname{tr}(xy)$, nên phần tử Casimir của nó là $\tfrac14c$, với giá trị $\tfrac18m(m + 2)$ trên $V(m)$. Trên môđun phụ hợp $V(2)$ nó là $1$, như @prop:ssla-casimir-scalar nói, vì $\dim L = \dim V$ ở đó.

Với dạng của chính $V(m)$, $c_{V(m)} = 3/(m + 1)$. Điều này khớp với @eq:ssla-trace-vm: ta có $\tfrac12m(m + 2)$ chia cho $\tfrac16m(m + 1)(m + 2)$.
:::

Các số $\tfrac12m(m + 2)$ khác nhau với các $m \ge 0$ khác nhau (@fig:ssla-casimir-values). Vậy một toán tử phân biệt được các môđun bất khả quy của $\mathfrak{sl}_2$.

::: figure fig:ssla-casimir-values {fig=a9-ssla-casimir-values width=0.85}
Giá trị của phần tử Casimir của $\mathfrak{sl}_2$ trên $V(m)$ với $m = 0, \dots, 6$. Các chấm trên là các giá trị $\tfrac12m(m + 2)$ cho dạng vết của $\mathbb{C}^2$. Các chấm dưới là các giá trị $\tfrac18m(m + 2)$ cho dạng Killing. Giá trị trên $V(2)$ là $4$ cho dạng thứ nhất và $1$ cho dạng thứ hai.
:::

::: example ex:ssla-casimir-sl3 (Phần tử Casimir của $\mathfrak{sl}_3$)
Lấy $\operatorname{tr}(xy)$ trên $\mathbb{C}^3$ và các cơ sở đối ngẫu của @ex:ssla-dual-sl3. Trên $\mathbb{C}^3$,
$$ c = \sum_{i \neq j} E_{ij}E_{ji} + \tfrac13H_1(2H_1 + H_2) + \tfrac13H_2(H_1 + 2H_2) . $$
Tổng thứ nhất là $2I$, vì mỗi $E_{ii}$ đến từ hai $j$. Hai số hạng tiếp theo là $\tfrac13\operatorname{diag}(2, 1, 0)$ và $\tfrac13\operatorname{diag}(0, 1, 2)$, với tổng $\tfrac23I$. Vậy $c = \tfrac83I$, tức $\dim L/\dim V = 8/3$.

Trên môđun phụ hợp, phần tử Casimir của $\kappa$ là $1$ theo @prop:ssla-casimir-scalar. Vì $\kappa = 6\operatorname{tr}(xy)$ (@prop:kill-sl-n), phần tử Casimir của $\operatorname{tr}(xy)$ là $6$ ở đó.
:::

::: example ex:ssla-casimir-tensor (Các tích tensor của $\mathfrak{sl}_3$)
Cho $V = \mathbb{C}^3$ với cơ sở chính tắc $e_1, e_2, e_3$, và giữ dạng $\operatorname{tr}(xy)$. Ma trận của $c$ trên $V \otimes V$ có trị riêng $\tfrac{20}{3}$ sáu lần và $\tfrac83$ ba lần. Các không gian riêng là các môđun con. Chúng là các tensor đối xứng và các tensor phản đối xứng, vì $c = \tfrac{14}{3} + 2\tau$ với $\tau(v \otimes w) = w \otimes v$. Trên $V \otimes V^*$ các trị riêng là $6$, tám lần, và $0$ một lần. Các không gian riêng là các môđun con $\mathfrak{sl}_3$ và $\mathbb{C}\operatorname{id}$ của $\mathfrak{gl}(V) \cong V \otimes V^*$. Gói `examples/A9/casimir` tính các số này.
:::

Vậy phần tử Casimir tách các môđun con bất khả quy mà trên đó nó có các giá trị khác nhau. Mục tiếp theo dùng điều này.

::: check chk:ssla-casimir
1. Với những $V(m)$ nào phần tử Casimir của dạng Killing của $\mathfrak{sl}_2$ bằng $3$?
2. Cho $W$ là một môđun tầm thường trên $L$. $c_\beta$ là gì trên $W$?
3. Tính $ef + \tfrac12h^2 + fe$ trên $v_m \in V(m)$ không dùng mệnh đề, và so sánh.
:::
