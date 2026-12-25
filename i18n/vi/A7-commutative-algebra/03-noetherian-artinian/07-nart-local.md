---
title: "Vành địa phương Artin"
source: content/A7-commutative-algebra/03-noetherian-artinian/07-nart-local.md
source_hash: "5e014760"
translator: agent
reviewed_by: ""
---

Định lý cấu trúc đưa việc nghiên cứu các vành Artin về trường hợp địa phương. A6 đã định nghĩa vành địa phương (A6, @def:flen-local-ring), và ta đặt tên cho trường hợp đang xét.

::: definition def:nart-artinian-local (Vành địa phương Artin)
Một **vành địa phương Artin** là một vành vừa Artin vừa địa phương. Ta viết nó là $(A, \mathfrak{m}, k)$, với iđêan tối đại $\mathfrak{m}$ và trường thặng dư $k = A/\mathfrak{m}$.
:::

::: lean def:nart-artinian-local
:::

Trong một vành địa phương Artin, $\mathfrak{m}$ là iđêan nguyên tố duy nhất, theo @prop:nart-primes-maximal. Vậy $\mathfrak{m}$ là căn lũy linh, mọi phần tử của $\mathfrak{m}$ đều lũy linh, và mọi phần tử nằm ngoài $\mathfrak{m}$ đều khả nghịch.

::: proposition prop:nart-local-length (Độ dài của một vành địa phương Artin)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Artin. Khi đó $\mathfrak{m}^n = 0$ với một $n$ nào đó, mỗi $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ là một $k$-không gian vectơ hữu hạn chiều, và
$$ \ell(A) = \sum_{i = 0}^{n - 1} \dim_k \mathfrak{m}^i/\mathfrak{m}^{i + 1} . $$ {#eq:nart-local-length}
:::

::: proof
Áp dụng @cor:nart-artinian-radical với $r = 1$, ta được $\mathfrak{m}^n = 0$. Áp dụng chứng minh của @lem:nart-chain-length cho $\mathfrak{m}_1 = \dots = \mathfrak{m}_n = \mathfrak{m}$. Các thương của xích $A \supseteq \mathfrak{m} \supseteq \dots \supseteq \mathfrak{m}^n = 0$ là các không gian $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$, hữu hạn chiều vì $A$ là Artin. Một $k$-không gian vectơ có số chiều $d$ có độ dài $d$ như một $A$-môđun, vì các $A$-môđun con của nó chính là các không gian con của nó. Độ dài cộng tính dọc theo xích (A6, @thm:flen-length-additive).
:::

::: lean prop:nart-local-length
:::

::: example ex:nart-local-small (Các vành địa phương Artin nhỏ)
1. Vành $k[x]/(x^n)$ có $\mathfrak{m} = (x)$, mỗi $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ có số chiều $1$ khi $i < n$, và độ dài $n$. Các iđêan của nó lập thành một xích (@exr:nart-chain).
2. Vành $\mathbb{Z}/p^n$ có $\mathfrak{m} = (p)$, trường thặng dư $\mathbb{F}_p$ và độ dài $n$.
3. Vành $k[x, y]/(x, y)^2$ có $\mathfrak{m} = (x, y)$ với $\mathfrak{m}^2 = 0$, và độ dài $1 + 2 = 3$. Vì $\mathfrak{m}^2 = 0$, mọi không gian con của $\mathfrak{m}$ đều là iđêan. Vậy các đường thẳng $(ax + by)$ cho vô hạn iđêan khi $k$ vô hạn (@exr:nart-square-zero).
4. Vành $k[x, y]/(x^2, y) \cong k[x]/(x^2)$ có độ dài $2$.
:::

Các vành 3 và 4 là những điểm béo trong mặt phẳng: chúng có một điểm, là gốc tọa độ, cùng thêm một ít chỗ quanh điểm đó. Đối ngẫu của $\mathfrak{m}/\mathfrak{m}^2$ là không gian các hướng mà theo đó điểm là dày. Vành 3 dày theo mọi hướng, còn vành 4 chỉ dày dọc theo trục $x$ (@fig:nart-fat-points).

::: figure fig:nart-fat-points {fig=a7-nart-fat-points width=0.95}
Hai điểm béo tại gốc tọa độ. Với $k[x, y]/(x, y)^2$, không gian $\mathfrak{m}/\mathfrak{m}^2$ có cơ sở $x, y$, và điểm là dày theo mọi hướng. Với $k[x, y]/(x^2, y)$, không gian đó có cơ sở $x$, và điểm chỉ dày dọc theo trục $x$.
:::

::: example ex:nart-length-four (Một vành có độ dài $4$)
Cho $A = k[x, y]/(x^2, xy, y^3)$, vành của @fig:nart-staircase. Iđêan nguyên tố duy nhất của nó là $\mathfrak{m} = (x, y)$, vì $x$ và $y$ lũy linh. Ở đây $\mathfrak{m}/\mathfrak{m}^2$ có cơ sở $x, y$. Không gian $\mathfrak{m}^2/\mathfrak{m}^3$ có cơ sở $y^2$, vì $x^2 = xy = 0$, và $\mathfrak{m}^3 = 0$. Vậy $\ell(A) = 1 + 2 + 1 = 4$. Đó cũng là số đơn thức nằm ngoài iđêan, và các đơn thức này lập thành một cơ sở của $A$ (A4, @prop:noeth-standard-basis).
:::

::: algorithm alg:nart-length (Độ dài của $k[x_1, \dots, x_n]/I$ với một iđêan đơn thức)
Đầu vào: các vectơ số mũ của các đơn thức sinh ra một iđêan thực sự $I$ của $k[x_1, \dots, x_n]$. Đầu ra: $\ell(k[x_1, \dots, x_n]/I)$, hoặc câu trả lời rằng độ dài là vô hạn.

1. Với mỗi $i$, tìm $b_i$ nhỏ nhất sao cho $x_i^{b_i}$ có trong các phần tử sinh. Nếu một $x_i$ nào đó không có lũy thừa như vậy, thì độ dài là vô hạn.
2. Đếm các đơn thức $x^a$ với $a_i < b_i$ cho mọi $i$ mà không phần tử sinh nào chia hết.
:::

```go file=examples/A7/artinian/artinian.go region=length
bound := make([]int, n) // x_i^bound[i] is the least power of x_i in I
for _, g := range gens {
    for i := 0; i < n; i++ {
        pure := g[i] > 0
        for j := 0; j < n; j++ {
            pure = pure && (j == i || g[j] == 0)
        }
        if pure && (bound[i] == 0 || g[i] < bound[i]) {
            bound[i] = g[i]
        }
    }
}
total := 1
for _, b := range bound {
    if b == 0 {
        return 0, false // no power of this variable lies in I
    }
    total *= b
}
count := 0
m := make([]int, n)
for c := 0; c < total; c++ { // every monomial with m[i] < bound[i]
    for i, r := 0, c; i < n; i++ {
        m[i], r = r%bound[i], r/bound[i]
    }
    standard := true
    for _, g := range gens {
        divides := true
        for i := 0; i < n; i++ {
            divides = divides && g[i] <= m[i]
        }
        standard = standard && !divides
    }
    if standard {
        count++
    }
}
```

Số đếm được là một độ dài vì vành là địa phương với trường thặng dư $k$. Khi mỗi $x_i$ có một lũy thừa nằm trong $I$, iđêan nguyên tố duy nhất là $(x_1, \dots, x_n)$, và @prop:nart-finite-algebra dưới đây cho $\ell = \dim_k$. Các bài kiểm thử tìm được $4$ cho $(x^2, xy, y^3)$, $3$ cho $(x, y)^2$ và $12$ cho $(x^3, y^4)$. Với $(x^2, xy)$, chúng báo độ dài vô hạn, như với đường thẳng có điểm nhúng.

## Đại số hữu hạn chiều trên một trường

::: proposition prop:nart-finite-algebra (Đại số hữu hạn chiều trên một trường)
Cho $A$ là một $k$-đại số hữu hạn chiều trên một trường $k$. Khi đó $A$ là Artin, và với các iđêan tối đại $\mathfrak{m}_1, \dots, \mathfrak{m}_r$ của nó,
$$ \dim_k A = \sum_{i = 1}^{r} \ell(A_{\mathfrak{m}_i}) \, [A/\mathfrak{m}_i : k] . $$ {#eq:nart-finite-algebra}
Đặc biệt, $r \le \dim_k A$.
:::

::: lean prop:nart-finite-algebra
:::

Khẳng định thứ nhất là A4, @prop:noeth-artinian-examples. Với công thức, @thm:nart-structure tách $A$ thành các vành địa phương $A_{\mathfrak{m}_i}$, với các trường thặng dư $A/\mathfrak{m}_i$. Một dãy hợp thành của $A_{\mathfrak{m}_i}$ có $\ell(A_{\mathfrak{m}_i})$ thương, mỗi thương là một bản sao của $A/\mathfrak{m}_i$. Chi tiết là @exr:nart-finite-algebra.

Với $\mathbb{Q}[x]/(x^4 - 1)$, công thức trở thành $4 = 1 \cdot 1 + 1 \cdot 1 + 1 \cdot 2$. Với vành của @ex:nart-spec-eight, nó trở thành $8 = 3 \cdot 1 + 1 \cdot 1 + 2 \cdot 2$. Đây là các độ dài của @fig:nart-spec-artinian.

Kết quả cuối cùng đặt các điều kiện của chương cạnh nhau (@fig:nart-map).

::: corollary cor:nart-discrete (Vành Artin và phổ của chúng)
Với một vành Noether $A$, các điều sau tương đương.

1. Vành $A$ là Artin.
2. Vành $A$ có hữu hạn iđêan nguyên tố, và tất cả chúng đều tối đại.
3. Tập $\operatorname{Spec} A$ hữu hạn và rời rạc.
:::

::: proof
Phần 1 suy ra phần 2 theo @prop:nart-primes-maximal và @prop:nart-finite-maximal. Phần 2 suy ra phần 3 theo lập luận sau @cor:nart-artinian-radical. Nếu phần 3 đúng, thì mọi điểm $\mathfrak{p}$ đều đóng, nên $V(\mathfrak{p}) = \{\mathfrak{p}\}$ theo @eq:prsp-closure-point. Không có iđêan nguyên tố nào chứa thực sự $\mathfrak{p}$, nên $\mathfrak{p}$ là tối đại. Khi đó @thm:nart-akizuki cho phần 1.
:::

::: lean cor:nart-discrete
:::

::: figure fig:nart-map {fig=a7-nart-map width=0.95}
Các điều kiện của chương. Theo định lý Akizuki, một vành Artin cũng chính là một vành Noether có số chiều $0$. Cùng với @lem:nart-chain-length, nó là một vành có độ dài hữu hạn, và theo định lý cấu trúc, nó là một tích hữu hạn của các vành địa phương Artin.
:::

Không có điều kiện Noether, phần 3 không suy ra phần 1: vành $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ có phổ gồm một điểm. Phổ cũng không thấy các phần tử lũy linh; chính các độ dài của các vành địa phương đo chúng.

::: check chk:nart-local
1. Tìm $\ell(A)$ và số chiều của các $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ với $A = k[x, y]/(x^2, y^2)$.
2. Vành $\mathbb{F}_2[x, y]/(x, y)^2$ có bao nhiêu iđêan?
3. Một $\mathbb{Q}$-đại số có số chiều $3$ có một iđêan tối đại với trường thặng dư $\mathbb{Q}(\sqrt[3]{2})$. Vành đó có thể là gì?
:::
