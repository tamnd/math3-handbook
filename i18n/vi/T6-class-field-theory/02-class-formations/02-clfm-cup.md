---
title: "Tích cup ở mọi bậc"
source: content/T6-class-field-theory/02-class-formations/02-clfm-cup.md
source_hash: "8120a890"
translator: agent
reviewed_by: ""
---

Trong mục này $G$ là một nhóm hữu hạn. Với các $G$-môđun $A$ và $B$, môđun $A \otimes B$ là tích tensor trên $\mathbb{Z}$ với tác động $g(a \otimes b) = ga \otimes gb$, như trong @def:grco-cup. Ta mở rộng tích cup của A10 đến các nhóm Tate ở mọi bậc. Một công thức trên giải thức đầy đủ chuẩn cho tích này. Ba tính chất làm cho tích duy nhất, nên sau chứng minh, công thức không còn quan trọng.

## Ánh xạ đường chéo

Ta dùng giải thức đầy đủ $X = X(F)$ của @prop:tcoh-standard, trong đó $F$ là giải thức bar của @thm:grco-bar ở dạng thuần nhất @eq:grco-bar-homogeneous. Ta đặt tên cho các cơ sở của nó trên $\mathbb{Z}$.

- Với $n \geq 0$, nhóm $X_n = F_n$ có cơ sở gồm mọi bộ $x = (x_0, \dots, x_n)$ trong $G^{n+1}$.
- Với $m \geq 1$, nhóm $X_{-m} = F_{m-1}^*$ có cơ sở đối ngẫu. Với $y \in G^m$ ta viết $(y)^* = (y_1, \dots, y_m)^*$ cho hàm tọa độ của bộ $y$ của $F_{m-1}$.

Nhóm tác động lên mọi thành phần từ bên trái. Trên cơ sở đối ngẫu, điều này cho $g(y)^* = (gy)^*$, theo lập luận của @eq:tcoh-dual-basis, vì $G$ hoán vị cơ sở của $F_{m-1}$.

Ta cần ba ký hiệu cho các bộ. Bộ $x^{(k)}$ là $x$ bỏ đi thành phần $x_k$, và với $s = (s_1, \dots, s_r)$, bộ $s^{(l)}$ là $s$ bỏ đi $s_l$. Bộ $\overleftarrow{s} = (s_r, \dots, s_1)$ là $s$ theo thứ tự ngược lại. Với $y \in G^m$, $u \in G$ và $0 \leq k \leq m$, bộ $y \ast_k u = (y_1, \dots, y_k, u, y_{k+1}, \dots, y_m)$ đặt $u$ vào khe sau $k$ thành phần đầu tiên. Một dấu phẩy giữa các bộ nối chúng lại, nên $(x, s) = (x_0, \dots, x_n, s_1, \dots, s_r)$.

Vi phân của $X$ ở các bậc $n \geq 1$ là @eq:grco-bar-homogeneous, $\partial x = \sum_k (-1)^k x^{(k)}$. Tại chỗ nối, $\partial_0 = \varepsilon^*\varepsilon$ gửi $(x_0)$ đến $\varepsilon = \sum_{s \in G} (s)^*$. Ở các bậc âm, $\partial_{-m} = d_m^*$ gửi $(y)^*$ đến hàm $z \mapsto \sum_k (-1)^k (y)^*(z^{(k)})$ trên $G^{m+1}$. Giá trị của hàm này tại $z$ là tổng của các dấu $(-1)^k$ trên các $k$ sao cho $z^{(k)} = y$, tức là sao cho $z = y \ast_k u$ với một $u$ nào đó. Giá trị đó bằng $0$ tại các bộ khác. Vậy
$$ \partial (x_0) = \sum_{s \in G} (s)^* , \qquad \partial (y)^* = \sum_{k=0}^{m} (-1)^k \sum_{u \in G} (y \ast_k u)^* . $$ {#eq:clfm-boundary-dual}

::: lemma lem:clfm-diagonal (Ánh xạ đường chéo của giải thức đầy đủ) {lean="none: Mathlib không có giải thức đầy đủ, nên không có ánh xạ đường chéo trên chúng"}
Với các số nguyên $i$ và $j$, cho $n = i + j$, và định nghĩa một đồng cấu $\Delta_{i,j}\colon X_n \to X_i \otimes X_j$ trên cơ sở bằng các quy tắc sau. Ở đây $x = (x_0, \dots, x_n)$ khi $n \geq 0$, và $x = (y)^*$ với $y \in G^m$, $m = -n$, khi $n < 0$.

1. Nếu $i \geq 0$ và $j \geq 0$: $\Delta_{i,j}(x) = (x_0, \dots, x_i) \otimes (x_i, \dots, x_n)$.
2. Nếu $i \geq 0 > j$ và $n \geq 0$, với $r = -j$: $\Delta_{i,j}(x) = \sum_{s \in G^r} (x, s) \otimes (\overleftarrow{s})^*$.
3. Nếu $i \geq 0 > j$ và $n < 0$: $\Delta_{i,j}(y)^* = \sum_{s \in G^i} (y_1, s) \otimes (\overleftarrow{s}, y)^*$.
4. Nếu $j \geq 0 > i$ và $n \geq 0$, với $r = -i$: $\Delta_{i,j}(x) = \sum_{s \in G^r} (\overleftarrow{s})^* \otimes (s, x)$.
5. Nếu $j \geq 0 > i$ và $n < 0$: $\Delta_{i,j}(y)^* = \sum_{s \in G^j} (y, \overleftarrow{s})^* \otimes (s, y_m)$.
6. Nếu $i < 0$ và $j < 0$: $\Delta_{i,j}(y)^* = (y_1, \dots, y_{-i})^* \otimes (y_{1-i}, \dots, y_m)^*$.

Trong quy tắc 3 với $i = 0$ và trong quy tắc 5 với $j = 0$, tổng có một số hạng, với $s$ là bộ rỗng. Khi đó mỗi $\Delta_{i,j}$ là một đồng cấu của các $G$-môđun, $(\varepsilon \otimes \varepsilon)\Delta_{0,0} = \varepsilon$, và trên $X_{i+j+1}$
$$ \Delta_{i,j}\,\partial = (\partial \otimes 1)\,\Delta_{i+1,j} + (-1)^i (1 \otimes \partial)\,\Delta_{i,j+1} . $$ {#eq:clfm-chain}
:::

Trước chứng minh, đây là phép đánh lại chỉ số làm triệt tiêu các số hạng thừa. Cho $r \geq 1$, $s \in G^r$ và $1 \leq l \leq r$. Đặt $t = s^{(l)}$, $u = s_l$ và $k = r - l$. Trong $\overleftarrow{s}$, thành phần $s_l$ đứng sau $r - l$ thành phần $s_r, \dots, s_{l+1}$, nên $\overleftarrow{s} = \overleftarrow{t} \ast_k u$. Ánh xạ $(s, l) \mapsto (t, u, k)$ là một song ánh từ $G^r \times \{1, \dots, r\}$ lên $G^{r-1} \times G \times \{0, \dots, r-1\}$, và $(-1)^l = (-1)^r(-1)^k$. Vậy với mọi hàm $\Phi$ nhận giá trị trong một nhóm abel
$$ \sum_{s \in G^r} \sum_{l=1}^{r} (-1)^l\, \Phi(s^{(l)}, \overleftarrow{s}) = (-1)^r \sum_{t \in G^{r-1}} \sum_{u \in G} \sum_{k=0}^{r-1} (-1)^k\, \Phi(t, \overleftarrow{t} \ast_k u) . $$ {#eq:clfm-reindex}

::: proof
Nhóm tác động lên mỗi bộ theo từng thành phần, và phép nhân bên trái với $g$ hoán vị $G^r$. Vậy mỗi quy tắc giao hoán với tác động. Ngoài ra $(\varepsilon \otimes \varepsilon)((x_0) \otimes (x_0)) = 1 = \varepsilon(x_0)$.

Với @eq:clfm-chain, cố định $i$, $j$ và một phần tử cơ sở của $X_{n}$, bây giờ với $n = i + j + 1$. Viết $L$ cho vế trái, và $T_1$, $T_2$ cho hai số hạng ở vế phải. Trong mỗi trường hợp ta chỉ ra rằng $T_1 + T_2$ gồm các số hạng của $L$ và các số hạng thừa triệt tiêu nhau. Có sáu trường hợp.

*Trường hợp 1: $i, j \geq 0$.* Ở đây $x = (x_0, \dots, x_n)$ với $n \geq 1$, và
$$ \begin{aligned} T_1 &= \sum_{k=0}^{i+1} (-1)^k (x_0, \dots, x_{i+1})^{(k)} \otimes (x_{i+1}, \dots, x_n) , \\ T_2 &= (-1)^i \sum_{k=0}^{j+1} (-1)^k (x_0, \dots, x_i) \otimes (x_i, \dots, x_n)^{(k)} . \end{aligned} $$
Số hạng $k = i + 1$ của $T_1$ và số hạng $k = 0$ của $T_2$ là $\mp (x_0, \dots, x_i) \otimes (x_{i+1}, \dots, x_n)$, và chúng triệt tiêu nhau. Với $k \leq i$, số hạng $k$ của $T_1$ là $(-1)^k\Delta_{i,j}(x^{(k)})$. Với $k \geq 1$, số hạng $k$ của $T_2$ là $(-1)^{i+k}\Delta_{i,j}(x^{(i+k)})$. Gộp lại, chúng cho $L = \sum_k (-1)^k\Delta_{i,j}(x^{(k)})$.

*Trường hợp 2: $i \geq 0 > j$ và $n \geq 0$.* Cho $r = -j$, nên $i + 1 = n + r$, và $T_1 = \sum_{s \in G^r} \partial(x, s) \otimes (\overleftarrow{s})^*$ theo quy tắc 2. Trong $(x, s)$, thành phần $x_k$ có chỉ số $k$ và $s_l$ có chỉ số $n + l$, nên
$$ \partial(x, s) = \sum_{k=0}^{n} (-1)^k (x^{(k)}, s) + \sum_{l=1}^{r} (-1)^{n+l} (x, s^{(l)}) , $$
trong đó với $n = 0$, tổng thứ nhất là một bộ duy nhất $(s)$. Nếu $n \geq 1$, tổng thứ nhất cho $\sum_k (-1)^k \Delta_{i,j}(x^{(k)}) = L$ theo quy tắc 2. Nếu $n = 0$, thì $\partial x = \sum_v (v)^*$, và quy tắc 3 với $m = 1$ cho $L = \sum_v \sum_{s' \in G^{i}} (v, s') \otimes (\overleftarrow{s}', v)^*$. Tổng thứ nhất cho $\sum_s (s) \otimes (\overleftarrow{s})^*$, và đây là cùng tổng đó, với $s = (v, s')$. Theo @eq:clfm-reindex, tổng thứ hai cho
$$ E = (-1)^{n+r} \sum_{t, u, k} (-1)^k\, (x, t) \otimes (\overleftarrow{t} \ast_k u)^* . $$
Nếu $r \geq 2$, quy tắc 2 cho $\Delta_{i,j+1}(x) = \sum_{t \in G^{r-1}} (x, t) \otimes (\overleftarrow{t})^*$. Theo @eq:clfm-boundary-dual, $T_2 = (-1)^i \sum_{t,u,k} (-1)^k (x, t) \otimes (\overleftarrow{t} \ast_k u)^*$. Vì $i = n + r - 1$, số hạng này là $-E$. Nếu $r = 1$, quy tắc 1 cho $\Delta_{n,0}(x) = x \otimes (x_n)$, nên $T_2 = (-1)^n \sum_u x \otimes (u)^*$. Số hạng này cũng là $-E$, với $t$ là bộ rỗng.

*Trường hợp 3: $i \geq 0 > j$ và $n < 0$.* Ở đây $x = (y)^*$ với $y \in G^m$ và $m = -n$. Theo quy tắc 3 áp dụng cho $\partial(y)^*$,
$$ L = \sum_{k=0}^{m} (-1)^k \sum_{u \in G} \sum_{s \in G^i} (z_1, s) \otimes (\overleftarrow{s}, z)^* , \qquad z = y \ast_k u , $$
và $z_1 = u$ với $k = 0$, $z_1 = y_1$ với $k \geq 1$. Quy tắc 3 cho $\Delta_{i+1,j}(y)^* = \sum_{s \in G^{i+1}} (y_1, s) \otimes (\overleftarrow{s}, y)^*$. Ở đây $\partial(y_1, s) = (s) + \sum_{l=1}^{i+1} (-1)^l (y_1, s^{(l)})$. Với $s = (u, s')$, phần $(s)$ cho các số hạng $k = 0$ của $L$. Theo @eq:clfm-reindex, phần còn lại của $T_1$ là
$$ E = (-1)^{i+1} \sum_{t \in G^i} \sum_{u} \sum_{k=0}^{i} (-1)^k (y_1, t) \otimes (\overleftarrow{t} \ast_k u, y)^* . $$
Quy tắc 3 cho $\Delta_{i,j+1}(y)^* = \sum_{t \in G^i} (y_1, t) \otimes (\overleftarrow{t}, y)^*$. Trong $\partial(\overleftarrow{t}, y)^*$, các khe $k \leq i$ nằm trong $\overleftarrow{t}$ hoặc ở cuối nó, và cho $(\overleftarrow{t} \ast_k u, y)$. Với thừa số $(-1)^i$, các số hạng này của $T_2$ là $-E$. Các khe $k = i + k'$ với $1 \leq k' \leq m$ nằm trong $y$, và cho $(\overleftarrow{t}, y \ast_{k'} u)$ với dấu $(-1)^i(-1)^{i+k'} = (-1)^{k'}$. Đây là các số hạng $k' \geq 1$ của $L$.

*Trường hợp 4: $j \geq 0 > i$ và $n \geq 0$.* Cho $r = -i$, nên $j + 1 = n + r$, và $T_2 = (-1)^r \sum_{s \in G^r} (\overleftarrow{s})^* \otimes \partial(s, x)$ theo quy tắc 4. Trong $(s, x)$, thành phần $s_l$ có chỉ số $l - 1$ và $x_k$ có chỉ số $r + k$, nên
$$ \partial(s, x) = \sum_{l=1}^{r} (-1)^{l-1} (s^{(l)}, x) + \sum_{k=0}^{n} (-1)^{r+k} (s, x^{(k)}) , $$
trong đó với $n = 0$, tổng thứ hai là $(-1)^r (s)$. Nếu $n \geq 1$, tổng thứ hai cho $\sum_k (-1)^k \Delta_{i,j}(x^{(k)}) = L$ theo quy tắc 4. Nếu $n = 0$, nó cho $\sum_s (\overleftarrow{s})^* \otimes (s)$. Với $s = (s', v)$, tổng này là $\sum_v \sum_{s'} (v, \overleftarrow{s}')^* \otimes (s', v)$, tức là $L = \sum_v \Delta_{i,j}(v)^*$ theo quy tắc 5 với $m = 1$. Theo @eq:clfm-reindex, tổng thứ nhất cho
$$ E = -\sum_{t, u, k} (-1)^k\, (\overleftarrow{t} \ast_k u)^* \otimes (t, x) . $$
Nếu $r \geq 2$, quy tắc 4 và @eq:clfm-boundary-dual cho $T_1 = \sum_{t,u,k} (-1)^k (\overleftarrow{t} \ast_k u)^* \otimes (t, x) = -E$. Nếu $r = 1$, quy tắc 1 cho $\Delta_{0,j}(x) = (x_0) \otimes x$, nên $T_1 = \sum_u (u)^* \otimes x = -E$.

*Trường hợp 5: $j \geq 0 > i$ và $n < 0$.* Ở đây $x = (y)^*$ với $y \in G^m$, $m = -n$ và $-i = m + 1 + j$. Theo quy tắc 5 áp dụng cho $\partial(y)^*$,
$$ L = \sum_{k=0}^{m} (-1)^k \sum_{u \in G} \sum_{s \in G^j} (z, \overleftarrow{s})^* \otimes (s, z_{m+1}) , \qquad z = y \ast_k u , $$
và $z_{m+1} = u$ với $k = m$, $z_{m+1} = y_m$ với $k < m$. Vì $i + 1 = -(m + j) < 0$, quy tắc 5 cho $\Delta_{i+1,j}(y)^* = \sum_{t \in G^j} (y, \overleftarrow{t})^* \otimes (t, y_m)$. Trong $\partial(y, \overleftarrow{t})^*$, các khe $k \leq m - 1$ nằm trong $y$, trước $y_m$. Chúng cho các số hạng $k < m$ của $L$. Các khe $k = m + k''$ với $0 \leq k'' \leq j$ cho
$$ E_1 = (-1)^m \sum_{t, u, k''} (-1)^{k''} (y, \overleftarrow{t} \ast_{k''} u)^* \otimes (t, y_m) . $$
Quy tắc 5 cho $\Delta_{i,j+1}(y)^* = \sum_{s \in G^{j+1}} (y, \overleftarrow{s})^* \otimes (s, y_m)$, và $\partial(s, y_m) = \sum_{l=1}^{j+1} (-1)^{l-1} (s^{(l)}, y_m) + (-1)^{j+1}(s)$. Vì $-i = m + j + 1$, phần cuối nhận dấu $(-1)^{m}$. Với $s = (s', u)$, nó cho số hạng $k = m$ của $L$. Theo @eq:clfm-reindex, phần thứ nhất cho $-E_1$.

*Trường hợp 6: $i, j < 0$.* Cho $a = -i$ và $b = -j$. Ở đây $x = (y)^*$ với $m = a + b - 1$, và theo quy tắc 6
$$ L = \sum_{k=0}^{m} (-1)^k \sum_{u \in G} (z_1, \dots, z_a)^* \otimes (z_{a+1}, \dots, z_{m+1})^* , \qquad z = y \ast_k u . $$
Nếu $a \geq 2$, thì $T_1 = \partial(y_1, \dots, y_{a-1})^* \otimes (y_a, \dots, y_m)^*$ cho các số hạng $k \leq a - 1$ của $L$. Nếu $a = 1$, quy tắc 3 cho $\Delta_{0,j}(y)^* = (y_1) \otimes (y)^*$, và $T_1 = \sum_u (u)^* \otimes (y)^*$ là số hạng $k = 0$ của $L$. Nếu $b \geq 2$, thì $T_2 = (-1)^a (y_1, \dots, y_a)^* \otimes \partial(y_{a+1}, \dots, y_m)^*$ cho các số hạng $k = a + k'$ của $L$ với $0 \leq k' \leq b - 1$. Nếu $b = 1$, thì $m = a$, quy tắc 5 cho $\Delta_{i,0}(y)^* = (y)^* \otimes (y_m)$, và $T_2 = (-1)^a \sum_u (y)^* \otimes (u)^*$ là số hạng $k = m$ của $L$. Không có số hạng thừa nào xuất hiện.
:::

Chương trình của chương này có cùng sáu quy tắc. Phép kiểm thử `TestChainMap` kiểm tra @eq:clfm-chain với $-3 \leq i, j \leq 2$ và các nhóm $C_2$, $C_3$, $C_4$ và $S_3$. Nó kiểm tra đẳng thức này tại các phần tử cơ sở có bậc $i + j + 1$ nằm giữa $-3$ và $3$ và có thành phần đầu tiên bằng $1$. Phép kiểm thử `TestEquivariant` kiểm tra rằng các quy tắc giao hoán với tác động, và điều này cho các phần tử cơ sở còn lại.

```go file=examples/T6/cup/cup.go region=diagonal
// Diagonal returns Delta_{i,j}(x) for a basis element x of X_{i+j}. All coefficients are 1.
func (g Group) Diagonal(i, j int, x []int) []Pair {
    n := i + j
    var out []Pair
    switch {
    case i >= 0 && j >= 0: // (g_0..g_i) (x) (g_i..g_n)
        out = append(out, Pair{1, x[:i+1], x[i:]})
    case i < 0 && j < 0: // [g_1..g_p] (x) [g_{p+1}..g_{p+q}]
        out = append(out, Pair{1, x[:-i], x[-i:]})
    case i >= 0 && n >= 0: // j = -q: sum of (x, s) (x) [s reversed] over s in G^q
        for _, s := range Tuples(g.Order(), -j) {
            out = append(out, Pair{1, cat(x, s), reversed(s)})
        }
    case i >= 0: // n < 0: sum of (g_1, s) (x) [s reversed, x] over s in G^i
        for _, s := range Tuples(g.Order(), i) {
            out = append(out, Pair{1, cat(x[:1], s), cat(reversed(s), x)})
        }
    case n >= 0: // i = -p, j >= 0: sum of [s reversed] (x) (s, x) over s in G^p
        for _, s := range Tuples(g.Order(), -i) {
            out = append(out, Pair{1, reversed(s), cat(s, x)})
        }
    default: // i = -p, j >= 0, n < 0: sum of [x, s reversed] (x) (s, g_m) over s in G^j
        for _, s := range Tuples(g.Order(), j) {
            out = append(out, Pair{1, cat(x, reversed(s)), cat(s, x[len(x)-1:])})
        }
    }
    return out
}
```

## Định lý

Với một đối xích $f \in \operatorname{Hom}_G(X_p, A)$ và một đối xích $h \in \operatorname{Hom}_G(X_q, B)$, ta đặt
$$ f \cup h = (f \otimes h) \circ \Delta_{p,q} \in \operatorname{Hom}_G(X_{p+q}, A \otimes B) , \qquad (f \otimes h)(y \otimes z) = f(y) \otimes h(z) . $$ {#eq:clfm-cochain-cup}
Đối xích này là $G$-tuyến tính, vì $f \otimes h$ và $\Delta_{p,q}$ là $G$-tuyến tính. Vi phân của phức $\operatorname{Hom}_G(X, A)$ là $df = f\partial$ (@def:tcoh-tate). Vậy $(f \otimes h)(\partial \otimes 1) = df \otimes h$ và $(f \otimes h)(1 \otimes \partial) = f \otimes dh$, và @eq:clfm-chain với $(i, j) = (p, q)$ cho
$$ d(f \cup h) = df \cup h + (-1)^p\, f \cup dh . $$ {#eq:clfm-leibniz}

```go file=examples/T6/cup/cup.go region=cup
// Cup returns f u h = (f (x) h) o Delta_{i,j}. The coefficients multiply in Z/a (x) Z/b = Z/gcd(a, b).
func (g Group) Cup(f, h Cochain) Cochain {
    m := gcd(f.Mod, h.Mod)
    return Cochain{f.Deg + h.Deg, m, func(x []int) int64 {
        var v int64
        for _, p := range g.Diagonal(f.Deg, h.Deg, x) {
            v = reduce(v+p.C*f.F(p.L)*h.F(p.R), m)
        }
        return v
    }}
}
```

::: theorem thm:clfm-cup (Tích cup trong đối đồng điều Tate) {lean="none: Mathlib không có tích cup trên đối đồng điều Tate tateCohomology của nó, ở bất kỳ bậc nào"}
Có đúng một họ các ánh xạ song tuyến tính
$$ \cup \colon \widehat{H}^p(G, A) \times \widehat{H}^q(G, B) \to \widehat{H}^{p+q}(G, A \otimes B) , $$
một ánh xạ cho mỗi cặp số nguyên $p$, $q$ và mỗi cặp $G$-môđun $A$, $B$, có ba tính chất sau.

1. Các ánh xạ là tự nhiên theo $A$ và theo $B$.
2. Với $p = q = 0$, ánh xạ được cảm sinh bởi $A^G \times B^G \to (A \otimes B)^G$, $(a, b) \mapsto a \otimes b$.
3. Cho $0 \to A' \to A \to A'' \to 0$ là khớp, và giả sử nó vẫn khớp sau $\otimes B$. Khi đó $\delta(a \cup b) = \delta a \cup b$ với $a \in \widehat{H}^p(G, A'')$ và $b \in \widehat{H}^q(G, B)$. Cho $0 \to B' \to B \to B'' \to 0$ là khớp, và giả sử nó vẫn khớp sau $A \otimes$. Khi đó $\delta(a \cup b) = (-1)^p\, a \cup \delta b$ với $a \in \widehat{H}^p(G, A)$ và $b \in \widehat{H}^q(G, B'')$.

Họ này đã duy nhất nếu tính chất 3 chỉ được đòi hỏi với các dãy chẻ ra trên $\mathbb{Z}$. Với $p, q \geq 0$, tích này trùng với tích cup của @def:grco-cup, qua @prop:tcoh-agree và ánh xạ thương $H^0 \to \widehat{H}^0$.
:::

Với tính duy nhất, ta dùng một bổ đề với nhiều biến, vì các quy tắc của tiểu mục tiếp theo cần nó với hai hoặc ba nhân tử và với các nhóm con.

::: lemma lem:clfm-shifting (Tính duy nhất bằng dịch chuyển số chiều) {lean="none: Mathlib không có tích cup trên đối đồng điều Tate để bổ đề có thể áp dụng vào"}
Cho $r \geq 1$, và cho $H_0, H_1, \dots, H_r$ là các nhóm con của $G$. Với mọi số nguyên $p_1, \dots, p_r$ và mọi $G$-môđun $A_1, \dots, A_r$, cho
$$ \mu, \mu' \colon \widehat{H}^{p_1}(H_1, A_1) \times \cdots \times \widehat{H}^{p_r}(H_r, A_r) \to \widehat{H}^{p_1 + \cdots + p_r}(H_0, A_1 \otimes \cdots \otimes A_r) $$
là các ánh xạ cộng tính theo từng biến. Giả sử cả $\mu$ và $\mu'$ đều có các tính chất sau.

1. Chúng tự nhiên theo mỗi $A_k$.
2. Cho $0 \to A_k' \to A_k \to A_k'' \to 0$ là khớp và chẻ ra trên $\mathbb{Z}$, và cho $a_k \in \widehat{H}^{p_k}(H_k, A_k'')$. Khi đó $\delta\mu(\dots, a_k, \dots) = (-1)^{p_1 + \cdots + p_{k-1}} \mu(\dots, \delta a_k, \dots)$. Ở vế trái, $\delta$ thuộc về dãy đã tensor với các $A_l$ khác, và dãy này cũng chẻ ra trên $\mathbb{Z}$.

Nếu ngoài ra $\mu = \mu'$ mỗi khi $p_1 = \cdots = p_r = 0$, thì $\mu = \mu'$.
:::

::: proof
Trước hết, $\widehat{H}^q(H, \mathbb{Z}[G] \otimes M) = 0$ với mọi nhóm con $H$, mọi $G$-môđun $M$ và mọi $q$. Thật vậy, như một $H$-môđun, $\mathbb{Z}[G]$ là tổng trực tiếp của các môđun $\mathbb{Z}[H]t$ trên các lớp kề phải $Ht$, và $h \mapsto ht$ là một đẳng cấu $\mathbb{Z}[H] \cong \mathbb{Z}[H]t$. Vậy $\mathbb{Z}[G] \otimes M$ là một tổng trực tiếp hữu hạn của các môđun $\mathbb{Z}[H] \otimes M$. Đây là các $H$-môđun cảm sinh theo @lem:tcoh-diagonal, và áp dụng @prop:tcoh-induced-trivial cho $H$ ta được khẳng định. Tích tensor của $\mathbb{Z}[G] \otimes M$ với các môđun khác lại có dạng này.

Ta dùng hai dãy từ @prop:tcoh-shift, tensor với $A_k$:
$$ 0 \to A_k \to \mathbb{Z}[G] \otimes A_k \to J_G \otimes A_k \to 0 , \qquad 0 \to I_G \otimes A_k \to \mathbb{Z}[G] \otimes A_k \to A_k \to 0 . $$
Chúng đến từ $0 \to \mathbb{Z} \to \mathbb{Z}[G] \to J_G \to 0$, với $1 \mapsto N_G$, và từ $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$. Các nhóm $J_G$ và $\mathbb{Z}$ là abel tự do, nên hai dãy này chẻ ra trên $\mathbb{Z}$, và các tích tensor của chúng với $A_k$ cũng vậy.

Ta quy nạp theo $\lvert p_1 \rvert + \cdots + \lvert p_r \rvert$. Nếu tổng này bằng $0$, thì $\mu = \mu'$ theo giả thiết. Nếu không, chọn $k$ với $p_k \neq 0$, và đặt $\epsilon = (-1)^{p_1 + \cdots + p_{k-1}}$.

Cho $p_k > 0$. Trong dãy thứ nhất, số hạng giữa không có đối đồng điều Tate trên $H_k$, nên $\delta\colon \widehat{H}^{p_k - 1}(H_k, J_G \otimes A_k) \to \widehat{H}^{p_k}(H_k, A_k)$ là toàn ánh. Viết $a_k = \delta a'$. Khi đó $\mu(\dots, a_k, \dots) = \epsilon\,\delta\mu(\dots, a', \dots)$, và điều tương tự đúng với $\mu'$, với cùng $\delta$. Theo giả thiết quy nạp, $\mu(\dots, a', \dots) = \mu'(\dots, a', \dots)$.

Cho $p_k < 0$. Trong dãy thứ hai, sau khi tensor với các môđun khác, số hạng giữa không có đối đồng điều Tate trên $H_0$. Vậy ánh xạ $\delta$ ở vế trái của tính chất 2 là đơn ánh. Ta có $\delta\mu(\dots, a_k, \dots) = \epsilon\,\mu(\dots, \delta a_k, \dots)$ với $\delta a_k$ ở bậc $p_k + 1$, và $\lvert p_k + 1 \rvert < \lvert p_k \rvert$. Theo giả thiết quy nạp, vế phải không đổi khi thay $\mu$ bằng $\mu'$. Vậy $\delta\mu(\dots, a_k, \dots) = \delta\mu'(\dots, a_k, \dots)$, và $\mu(\dots, a_k, \dots) = \mu'(\dots, a_k, \dots)$.
:::

::: proof
Ta chứng minh @thm:clfm-cup.

*Sự tồn tại.* Theo @eq:clfm-leibniz, tích của hai đối chu trình là một đối chu trình. Tích của một đối chu trình và một đối bờ là một đối bờ: nếu $dh = 0$, thì $df \cup h = d(f \cup h)$, và nếu $df = 0$, thì $f \cup dh = (-1)^p d(f \cup h)$. Vậy @eq:clfm-cochain-cup cảm sinh một ánh xạ song tuyến tính trên đối đồng điều của $\operatorname{Hom}_G(X, -)$, tức là trên $\widehat{H}$.

Tính chất 1 đúng với các đối xích: với các đồng cấu $\varphi\colon A \to A_1$ và $\psi\colon B \to B_1$ ta có $(\varphi f) \cup (\psi h) = (\varphi \otimes \psi)(f \cup h)$.

Tính chất 2. Theo chứng minh của @prop:tcoh-agree, một đối chu trình bậc $0$ là $f = j(a)$ với $a \in A^G$, nên $f(x_0) = a$ với mỗi $x_0 \in G$. Cho $h = j(b)$. Theo quy tắc 1, $(f \cup h)(x_0) = f(x_0) \otimes h(x_0) = a \otimes b$. Vậy $f \cup h = j(a \otimes b)$.

Tính chất 3. Giả sử $0 \to A' \to A \to A'' \to 0$ vẫn khớp sau $\otimes B$. Vì mỗi $X_p$ là tự do, các dãy của các nhóm $\operatorname{Hom}_G(X_p, -)$ là khớp, kể cả với các môđun đã tensor với $B$. Cho $f''$ là một đối chu trình của $a$ và $h$ là một đối chu trình của $b$. Nâng $f''$ lên một đối xích $f$ với giá trị trong $A$. Khi đó $f \cup h$ nâng $f'' \cup h$. Theo @eq:clfm-leibniz, $d(f \cup h) = df \cup h$, và $df$ có giá trị trong $A'$, nơi nó là một đối chu trình của $\delta a$. Vậy $df \cup h$ là một đối chu trình của $\delta a \cup b$, và theo quy tắc cho $\delta$ (nâng lên, áp dụng $d$, kéo về), nó cũng là một đối chu trình của $\delta(a \cup b)$. Ở biến thứ hai, nâng $h''$ lên $h$. Khi đó $d(f \cup h) = (-1)^p f \cup dh$ cho $\delta(a \cup b) = (-1)^p a \cup \delta b$.

Sự trùng khớp. Với $p, q \geq 0$, các đối xích ở các bậc $p$, $q$ và $p + q$ là các đối xích của giải thức bar, và quy tắc 1 là công thức @eq:grco-cup-homogeneous. Vậy hai tích trùng nhau trên các đối xích. Ở bậc $0$, lớp trong $\widehat{H}^0$ là ảnh của lớp trong $H^0$.

*Tính duy nhất.* Các dãy chẻ ra trên $\mathbb{Z}$ vẫn chẻ ra, và do đó vẫn khớp, sau một tích tensor. Vậy một họ thứ hai có các tính chất 1, 2 và 3 với các dãy như vậy thỏa mãn các giả thiết của @lem:clfm-shifting với $r = 2$ và $H_0 = H_1 = H_2 = G$, và với dấu $\epsilon = (-1)^p$ ở biến thứ hai. Bổ đề cho thấy hai họ trùng nhau.
:::

*Không gì phụ thuộc vào các lựa chọn.* Cách dựng đã dùng các đối chu trình, và theo phần tồn tại, tích của các lớp không phụ thuộc vào chúng. Cách dựng cũng dùng một giải thức đầy đủ, $X(F)$. Cho $X'$ là một giải thức đầy đủ khác, và cho $\Phi\colon X \to X'$ như trong @prop:tcoh-independent. Các đẳng cấu $\Phi^*$ là tự nhiên và giao hoán với $\delta$. Ở bậc $0$ chúng tôn trọng phép đồng nhất với $M^G/N_GM$, vì $\Phi^*j'(m) = j'(m)\Phi_0 = m\,\varepsilon'\Phi_0 = j(m)$. Vậy nếu ta chuyển tích sang $X'$ bằng $\Phi^*$, nó vẫn có các tính chất 1, 2 và 3. Theo tính duy nhất, mọi cách dựng một tích có các tính chất này đều cho cùng một tích.

::: pitfall pit:clfm-exact-after-tensor (Dãy phải vẫn khớp)
Tính chất 3 chỉ có nghĩa khi dãy đã tensor là khớp, vì $\delta$ cần một dãy khớp ngắn. Dãy $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ trở thành $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ sau $\otimes \mathbb{Z}/2$, và ánh xạ thứ nhất không phải là đơn ánh. Đây là lý do chứng minh tính duy nhất chỉ dùng các dãy chẻ ra trên $\mathbb{Z}$. Cũng hãy giữ dấu $(-1)^p$ ở biến thứ hai khi $p$ âm: với $p = -1$ dấu này là $-1$.
:::

## Các quy tắc

Ánh xạ hạn chế và ánh xạ đối hạn chế là tự nhiên và giao hoán với $\delta$ theo @prop:tcoh-cor-res, và phép liên hợp cũng vậy theo @prop:tcoh-conjugation. Ở bậc $0$ chúng được cảm sinh bởi phép bao hàm $M^G \subseteq M^H$, bởi chuẩn $N_{G/H} = \sum_{t \in G/H} t \colon M^H \to M^G$, và bởi $m \mapsto gm\colon M^H \to M^{gHg^{-1}}$ (@prop:tcoh-res-cor-low và phần 1 của @prop:tcoh-conjugation). Với một nhóm con $H$ và $g \in G$, ta viết $c_g$ cho ánh xạ liên hợp $\widehat{H}^q(H, M) \to \widehat{H}^q(gHg^{-1}, M)$.

::: proposition prop:clfm-cup-rules (Các quy tắc của tích cup) {lean="none: Mathlib không có tích cup trên đối đồng điều Tate"}
Cho $H$ là một nhóm con của $G$, cho $A$, $B$, $C$ là các $G$-môđun, và cho $a \in \widehat{H}^p(G, A)$, $b \in \widehat{H}^q(G, B)$ và $c \in \widehat{H}^r(G, C)$.

1. $(a \cup b) \cup c = a \cup (b \cup c)$, và $1 \in \widehat{H}^0(G, \mathbb{Z})$ là phần tử đơn vị ở cả hai phía.
2. Cho $t\colon B \otimes A \to A \otimes B$ đổi chỗ các nhân tử. Khi đó $t_*(b \cup a) = (-1)^{pq}\, a \cup b$.
3. $\operatorname{res}(a \cup b) = \operatorname{res}(a) \cup \operatorname{res}(b)$ trong $\widehat{H}^{p+q}(H, A \otimes B)$.
4. Với $a' \in \widehat{H}^p(H, A)$ và $b' \in \widehat{H}^q(H, B)$: $\operatorname{cor}(a' \cup \operatorname{res} b) = \operatorname{cor}(a') \cup b$ và $\operatorname{cor}(\operatorname{res} a \cup b') = a \cup \operatorname{cor}(b')$.
5. Với $g \in G$ và $a'$, $b'$ như trong phần 4: $c_g(a' \cup b') = c_g(a') \cup c_g(b')$.
6. Cho $N$ là một nhóm con chuẩn tắc của $G$, và cho $p, q \geq 0$. Với $x \in H^p(G/N, A^N)$ và $y \in H^q(G/N, B^N)$, ta có $\inf(x \cup y) = \inf(x) \cup \inf(y)$ trong $H^{p+q}(G, A \otimes B)$. Ở đây $x \cup y$ có giá trị trong $A^N \otimes B^N$, nhóm này ánh xạ vào $(A \otimes B)^N$.
:::

::: proof
Mỗi phần từ 1 đến 5 so sánh hai ánh xạ cộng tính theo từng biến. Ta kiểm tra các giả thiết của @lem:clfm-shifting cho cả hai ánh xạ. Mỗi ánh xạ là tự nhiên, nên ta kiểm tra quy tắc cho $\delta$ và bậc $0$.

*Phần 1.* Lấy $r = 3$ và mọi $H_k = G$. Theo tính chất 3 của @thm:clfm-cup, dùng hai lần, $\delta((a \cup b) \cup c)$ là $(\delta a \cup b) \cup c$, $(-1)^p (a \cup \delta b) \cup c$ hoặc $(-1)^{p+q} (a \cup b) \cup \delta c$, khi $\delta$ tác động lên $a$, lên $b$ hoặc lên $c$. Các dấu đó cũng xuất hiện với $a \cup (b \cup c)$. Ở bậc $0$ cả hai vế đều là $a \otimes b \otimes c$. Với phần tử đơn vị, các quy tắc 1, 3 và 5 của @lem:clfm-diagonal cho $\Delta_{0,q}(x) = (x_0) \otimes x$ và $\Delta_{0,q}(y)^* = (y_1) \otimes (y)^*$. Đối chu trình của $1$ là hàm hằng $1$. Vậy $1 \cup h = h$ ngay trên các đối xích, và tương tự $h \cup 1 = h$.

*Phần 2.* Đặt $a \cup' b = (-1)^{pq} t_*(b \cup a)$. Ánh xạ này tự nhiên và bằng $a \otimes b$ ở bậc $0$. Ánh xạ $t$ biến các dãy đã tensor thành nhau, nên $t_*$ giao hoán với $\delta$. Nếu $\delta$ tác động lên $a$, thì
$$ \delta(a \cup' b) = (-1)^{pq} t_*\delta(b \cup a) = (-1)^{pq+q} t_*(b \cup \delta a) = (-1)^{pq+q+(p+1)q}\, \delta a \cup' b = \delta a \cup' b . $$
Nếu $\delta$ tác động lên $b$, thì $\delta(a \cup' b) = (-1)^{pq} t_*(\delta b \cup a) = (-1)^{pq + p(q+1)}\, a \cup' \delta b = (-1)^p\, a \cup' \delta b$. Vậy $\cup'$ có các tính chất của @thm:clfm-cup, và $\cup' = \cup$ theo tính duy nhất.

*Phần 3.* Lấy $H_1 = H_2 = G$ và $H_0 = H$. Vì res giao hoán với $\delta$, cả hai vế đều tuân theo các quy tắc của tính chất 3. Ở bậc $0$ cả hai vế đều là $a \otimes b$.

*Phần 4.* Với công thức thứ nhất, lấy $H_1 = H$, $H_2 = G$ và $H_0 = G$. Nếu $\delta$ tác động lên $b$, thì $\operatorname{cor}(a' \cup \operatorname{res}\delta b) = \operatorname{cor}(a' \cup \delta\operatorname{res} b) = (-1)^p\delta\operatorname{cor}(a' \cup \operatorname{res} b)$, và cùng dấu đó xuất hiện với $\operatorname{cor}(a') \cup \delta b$. Biến $a'$ cũng tương tự. Ở bậc $0$, với $a' \in A^H$ và $b \in B^G$,
$$ N_{G/H}(a' \otimes b) = \sum_{t \in G/H} ta' \otimes tb = \Big(\sum_{t \in G/H} ta'\Big) \otimes b . $$
Công thức thứ hai có cùng chứng minh.

*Phần 5.* Lấy $H_1 = H_2 = H$ và $H_0 = gHg^{-1}$. Ở bậc $0$ cả hai vế đều là $ga' \otimes gb'$.

*Phần 6.* Trên các đối xích không thuần nhất, ánh xạ nâng từ nhóm thương là $\inf(x)(g_1, \dots, g_p) = x(g_1N, \dots, g_pN)$. Trong công thức @eq:grco-cup, phần tử $g_1 \cdots g_p$ tác động lên một giá trị của $y$ trong $B^N$ qua ảnh của nó trong $G/N$. Vậy hai vế của phần 6 trùng nhau ngay trên các đối xích.
:::

## Các bậc thấp và các lớp của các phần tử nhóm

Các công thức tiếp theo mô tả tích của các lớp ở các bậc $-1$, $0$ và $1$. Ở đây một lớp của $\widehat{H}^{-1}(G, B) = \ker(N_G)/I_GB$ được cho bởi một phần tử $b \in B$ với $N_Gb = 0$, như trong @prop:tcoh-agree. Trong phức, lớp này là đối chu trình $\beta$ với $\beta(1)^* = b$, vì phép đồng nhất của @prop:tcoh-agree gửi $\beta$ đến $\beta(1)^*$. Một lớp của $H^1(G, A)$ được cho bởi một đồng cấu chéo $f$. Đối chu trình của nó là $h(x_0, x_1) = x_0 f(x_0^{-1}x_1)$, nên $f(s) = h(1, s)$.

::: lemma lem:clfm-low-degrees (Tích ở các bậc thấp) {lean="none: Mathlib không có tích cup trên đối đồng điều Tate"}
Cho $A$ và $B$ là các $G$-môđun.

1. Giả sử $a \in A^G$ cho một lớp trong $\widehat{H}^0(G, A)$, và $h$ là một đối chu trình của một lớp $b \in \widehat{H}^q(G, B)$. Khi đó đối chu trình $x \mapsto a \otimes h(x)$ biểu diễn $a \cup b$, và $x \mapsto h(x) \otimes a$ biểu diễn $b \cup a$.
2. Cho $b \in B$ với $N_Gb = 0$, và cho $f$ là một đồng cấu chéo $G \to A$. Khi đó trong $\widehat{H}^0$
$$ [f] \cup [b] = \Big[\sum_{s \in G} f(s) \otimes sb\Big] , \qquad [b] \cup [f] = -\Big[\sum_{s \in G} sb \otimes f(s)\Big] . $$ {#eq:clfm-low}
:::

::: proof
*Phần 1.* Các quy tắc 1 và 3 của @lem:clfm-diagonal cho $\Delta_{0,q}(x) = (x_0) \otimes x$ và $\Delta_{0,q}(y)^* = (y_1) \otimes (y)^*$. Đối chu trình của $a$ là hàm hằng $a$. Vậy $(j(a) \cup h)(x) = a \otimes h(x)$. Các quy tắc 1 và 5 cho thứ tự kia.

*Phần 2.* Một lớp bậc $0$ được cho bởi giá trị của đối chu trình của nó tại $(1)$. Theo quy tắc 2 với $n = 0$ và $r = 1$, $\Delta_{1,-1}(1) = \sum_s (1, s) \otimes (s)^*$. Vậy
$$ (h \cup \beta)(1) = \sum_{s} h(1, s) \otimes \beta(s)^* = \sum_s f(s) \otimes s\,\beta(1)^* = \sum_s f(s) \otimes sb . $$
Theo quy tắc 4 với $n = 0$ và $r = 1$, $\Delta_{-1,1}(1) = \sum_s (s)^* \otimes (s, 1)$. Vậy $(\beta \cup h)(1) = \sum_s sb \otimes h(s, 1)$, và $h(s, 1) = s f(s^{-1})$. Từ $0 = f(ss^{-1}) = f(s) + sf(s^{-1})$ ta được $h(s, 1) = -f(s)$.
:::

Bây giờ ta đặt tên cho các lớp của $\widehat{H}^{-2}(G, \mathbb{Z})$. Theo @prop:tcoh-agree và @prop:grco-h1-homology, $\widehat{H}^{-2}(G, \mathbb{Z}) \cong H_1(G, \mathbb{Z}) \cong G^{\mathrm{ab}}$. Với $g \in G$, cho $\bar g \in \widehat{H}^{-2}(G, \mathbb{Z})$ là lớp thuộc về $g$. Đẳng cấu của @prop:grco-h1-homology là đồng cấu nối của $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$, và @prop:tcoh-agree nói rằng các đồng cấu nối trùng nhau. Vậy, với $\delta_I$ là đồng cấu nối của dãy này,
$$ \delta_I(\bar g) = (g - 1) + I_G^2 \in \widehat{H}^{-1}(G, I_G) = I_G/I_G^2 . $$ {#eq:clfm-gbar}
Ở đây $\widehat{H}^{-1}(G, I_G) = I_G/I_G^2$, vì $N_G$ bằng $0$ trên $I_G$.

::: proposition prop:clfm-character-cup (Tích cup với một đặc trưng) {lean="none: Mathlib không có tích cup trên đối đồng điều Tate"}
Cho $n = \lvert G \rvert$, cho $g \in G$, và cho $\chi\colon G \to \mathbb{Q}/\mathbb{Z}$ là một đồng cấu. Khi đó
$$ \bar g \cup \delta\chi = \delta\chi \cup \bar g = n\tilde\chi(g) + n\mathbb{Z} \in \widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n\mathbb{Z} , $$
trong đó $\tilde\chi(g) \in \frac1n\mathbb{Z}$ là một phần tử nâng của $\chi(g)$. Vậy qua $\mathbb{Z}/n\mathbb{Z} \cong \frac1n\mathbb{Z}/\mathbb{Z}$, $k \mapsto \frac kn$, lớp $\bar g \cup \delta\chi$ là $\chi(g)$.
:::

::: proof
Kế hoạch: tính $\bar g \cup \chi \in \widehat{H}^{-1}(G, \mathbb{Q}/\mathbb{Z})$ bằng @eq:clfm-gbar và @eq:clfm-low, rồi áp dụng $\delta$.

Với tác động tầm thường, $I_G(\mathbb{Q}/\mathbb{Z}) = 0$ và $N_G$ là phép nhân với $n$. Vậy $\widehat{H}^{-1}(G, \mathbb{Q}/\mathbb{Z}) = \frac1n\mathbb{Z}/\mathbb{Z}$. Cho $\delta'$ là đồng cấu nối của $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$. Từ bậc $-1$ đến bậc $0$, nó nâng $x$ lên $\tilde x \in \mathbb{Q}$ và áp dụng $N_G$ (@prop:tcoh-agree), nên $\delta'(x) = n\tilde x + n\mathbb{Z}$. Dãy này vẫn khớp sau $\mathbb{Z} \otimes$. Tính chất 3 của @thm:clfm-cup ở biến thứ hai, với dấu $(-1)^{-2} = 1$, cho $\bar g \cup \delta\chi = \delta'(\bar g \cup \chi)$. Vậy chỉ cần chỉ ra rằng $\bar g \cup \chi = \chi(g)$.

Tensor $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ với $\mathbb{Q}/\mathbb{Z}$. Dãy này chẻ ra trên $\mathbb{Z}$, và số hạng giữa của nó không có đối đồng điều Tate. Vậy đồng cấu nối $\delta_I\colon \widehat{H}^{-1}(G, \mathbb{Q}/\mathbb{Z}) \to \widehat{H}^0(G, I_G \otimes \mathbb{Q}/\mathbb{Z})$ của nó là đơn ánh. Ta tính $\delta_I$ trên cả hai phần tử.

Với $x \in \frac1n\mathbb{Z}/\mathbb{Z}$, nâng $x$ lên $1 \otimes x$ và áp dụng $N_G$. Điều này cho $\sum_t t \otimes x = \sum_t (t - 1) \otimes x + 1 \otimes nx = \sum_t (t - 1) \otimes x$. Vậy $\delta_I(x) = [\sum_t (t - 1) \otimes x]$.

Theo tính chất 3 ở biến thứ nhất, @eq:clfm-gbar và @eq:clfm-low,
$$ \delta_I(\bar g \cup \chi) = \delta_I(\bar g) \cup \chi = -\Big[\sum_{s \in G} s(g - 1) \otimes \chi(s)\Big] . $$
Viết $s(g - 1) = (sg - 1) - (s - 1)$, và đặt $t = sg$, nên $\chi(s) = \chi(t) - \chi(g)$. Tổng trở thành
$$ -\sum_t (t - 1) \otimes (\chi(t) - \chi(g)) + \sum_s (s - 1) \otimes \chi(s) = \sum_t (t - 1) \otimes \chi(g) = \delta_I(\chi(g)) . $$
Vì $\delta_I$ là đơn ánh, $\bar g \cup \chi = \chi(g)$. Cuối cùng, phần 2 của @prop:clfm-cup-rules với $(p, q) = (-2, 2)$ cho $\delta\chi \cup \bar g = (-1)^{-4}\,\bar g \cup \delta\chi$, vì $t$ là ánh xạ đồng nhất của $\mathbb{Z} \otimes \mathbb{Z} = \mathbb{Z}$.
:::

Với tầng bậc $n$ trên một trường hữu hạn, với phần tử Frobenius $F$ và $\chi_0(F) = \frac1n$, mệnh đề cho $\bar F \cup \delta\chi_0 = n \cdot \frac1n = 1$. Đây là điều Mục 2.1 đã hứa: ánh xạ $g \mapsto \bar g \cup u$ với $u = \delta\chi_0$ gửi Frobenius đến $1$.

::: example ex:clfm-cup-c4 (Phép ghép cặp cho nhóm cyclic cấp 4)
Cho $G = C_4$ với phần tử sinh $\sigma$, và cho $\chi_b(\sigma) = \frac b4$. Ta muốn lập bảng các giá trị $\overline{\sigma^a} \cup \delta\chi_b \in \mathbb{Z}/4$. Với chương trình, ta cần một đối chu trình cho $\bar g$. Cho $\mathrm{Bar}_g \in \operatorname{Hom}_G(X_{-2}, \mathbb{Z})$ nhận giá trị $1$ tại $(a, b)^*$ khi $b = ag^{-1}$, và $0$ trong các trường hợp khác. Nó bất biến, vì $kb = kag^{-1}$ khi và chỉ khi $b = ag^{-1}$. Nó nâng lên $\Psi\colon X_{-2} \to \mathbb{Z}[G]$ với $\Psi(a, b)^* = a$ khi $b = ag^{-1}$ và $0$ trong các trường hợp khác, và $\Psi$ là $G$-tuyến tính. Theo @eq:clfm-boundary-dual
$$ \Psi\,\partial (1)^* = \sum_s \Psi(s, 1)^* - \sum_s \Psi(1, s)^* = g - 1 , $$
vì chỉ $s = g$ đóng góp vào tổng thứ nhất và chỉ $s = g^{-1}$ đóng góp vào tổng thứ hai. Theo tính $G$-tuyến tính, $\Psi\partial(y)^* = y(g - 1) \in I_G$. Vậy $d\,\mathrm{Bar}_g = \varepsilon\Psi\partial = 0$, và $\mathrm{Bar}_g$ là một đối chu trình với $\delta_I[\mathrm{Bar}_g] = [g - 1]$. Theo @eq:clfm-gbar và tính đơn ánh của $\delta_I$ trên $\widehat{H}^{-2}(G, \mathbb{Z})$, $\mathrm{Bar}_g$ biểu diễn $\bar g$.

```go file=examples/T6/cup/cup.go region=bar
// Bar returns a cochain of degree -2 for the class e-bar in H^-2(G, Z) = G^ab. Its value on [a, b] is 1 when
// b = a e^-1 and 0 otherwise.
func (g Group) Bar(e int) Cochain {
    return Cochain{-2, 0, func(x []int) int64 {
        if x[1] == g.Mul[x[0]][g.Inv[e]] {
            return 1
        }
        return 0
    }}
}
```

Lớp $\delta\chi_b$ có đối chu trình không thuần nhất $(s, t) \mapsto \tilde\chi_b(s) + \tilde\chi_b(t) - \tilde\chi_b(st)$, trong đó $\tilde\chi_b$ nhận giá trị trong $[0, 1)$. Đây là số nhớ khi ta cộng $\chi_b(s)$ và $\chi_b(t)$. Chương trình lập $\mathrm{Bar}_{\sigma^a} \cup \delta\chi_b$ bằng sáu quy tắc và đọc lớp tại $(1)$. Hàng $a$ và cột $b$ của kết quả là

| $\overline{\sigma^a} \cup \delta\chi_b$ | $b = 0$ | $b = 1$ | $b = 2$ | $b = 3$ |
|---|---|---|---|---|
| $a = 0$ | $0$ | $0$ | $0$ | $0$ |
| $a = 1$ | $0$ | $1$ | $2$ | $3$ |
| $a = 2$ | $0$ | $2$ | $0$ | $2$ |
| $a = 3$ | $0$ | $3$ | $2$ | $1$ |

Mỗi ô là $ab \bmod 4 = 4\chi_b(\sigma^a)$, như @prop:clfm-character-cup nói. Phép ghép cặp là hoàn hảo: hàng $1$ liệt kê mỗi lớp một lần. Phép kiểm thử `TestCharacterCup` kiểm tra mệnh đề theo cả hai thứ tự, $\bar g \cup \delta\chi$ và $\delta\chi \cup \bar g$. Nó lấy mọi nhóm cyclic cấp không quá $12$ với mọi đặc trưng của chúng, và $S_3$ với đặc trưng dấu. Vậy nó cũng kiểm tra phần 2 của @prop:clfm-cup-rules ở các bậc $(-2, 2)$ trên các ví dụ này.
:::

## Các nhóm cyclic

Cho $G$ là nhóm cyclic cấp $n$ với một phần tử sinh $\sigma$. Phép nhân với $\sigma - 1$ trên $\mathbb{Z}[G]$ có hạt nhân $\mathbb{Z}N_G$ và ảnh $I_G$, vì $\sigma^k - 1 = (\sigma - 1)(1 + \sigma + \cdots + \sigma^{k-1})$. Vậy ta có hai dãy khớp
$$ 0 \to I_G \to \mathbb{Z}[G] \xrightarrow{\ \varepsilon\ } \mathbb{Z} \to 0 , \qquad 0 \to \mathbb{Z} \xrightarrow{\ N_G\ } \mathbb{Z}[G] \xrightarrow{\ \sigma - 1\ } I_G \to 0 . $$ {#eq:clfm-cyclic-sequences}
Cả hai đều chẻ ra trên $\mathbb{Z}$. Tensor chúng với một $G$-môđun $A$, và cho $\delta_1$ và $\delta_2$ là các đồng cấu nối. Các số hạng giữa không có đối đồng điều Tate, nên
$$ \theta_\sigma = \delta_2\delta_1 \colon \widehat{H}^q(G, A) \to \widehat{H}^{q+1}(G, I_G \otimes A) \to \widehat{H}^{q+2}(G, A) $$
là một đẳng cấu với mọi $q$. Đây là một chứng minh thứ hai của phần 2 của @thm:tcoh-periodic, và mệnh đề tiếp theo viết $\theta_\sigma$ thành một tích cup.

Thật ra $\theta_\sigma$ chính là đẳng cấu của phần 2 của @thm:tcoh-periodic. Để thấy điều này, ta tính bằng giải thức đầy đủ tuần hoàn trong chứng minh của định lý đó, điều mà @prop:tcoh-independent cho phép. Ở đó một lớp bậc chẵn được cho bởi một $a \in A^G$, một lớp bậc lẻ được cho bởi một $a \in A$ với $N_Ga = 0$, và đẳng cấu của phần 2 giữ nguyên $a$. Cho $a \in A^G$. Nó nâng lên $1 \otimes a$, và $(\sigma - 1)(1 \otimes a) = (\sigma - 1) \otimes a$, nên $\delta_1[a] = [(\sigma - 1) \otimes a]$. Phần tử này nâng lên $1 \otimes a$ qua $(\sigma - 1) \otimes 1$, và $N_G(1 \otimes a) = N_G \otimes a$. Vậy $\theta_\sigma[a] = [a]$. Bây giờ cho $N_Ga = 0$. Khi đó $\delta_1[a]$ là lớp của $y = N_G(1 \otimes a) = \sum_i \sigma^i \otimes \sigma^i a$, với $0 \leq i \leq n - 1$. Đặt $c_i = -\sum_{j=1}^{i} \sigma^j a$ và $x = \sum_i \sigma^i \otimes c_i$. Khi đó $((\sigma - 1) \otimes 1)x = y$, vì $c_{i-1} - c_i = \sigma^i a$ với $i \geq 1$, và $c_{n-1} - c_0 = a$ vì $N_Ga = 0$. Ngoài ra $\sigma c_{i-1} - c_i = \sigma a$ với mọi $i$, với $c_{-1} = c_{n-1}$, nên $(\sigma - 1)x = N_G \otimes \sigma a$. Vậy $\theta_\sigma[a] = [\sigma a] = [a]$, vì $\sigma a - a \in (\sigma - 1)A$.

::: proposition prop:clfm-periodic-cup (Tính tuần hoàn là một tích cup) {lean="none: Mathlib không có tích cup trên đối đồng điều Tate"}
Cho $\chi_\sigma\colon G \to \mathbb{Q}/\mathbb{Z}$ là đặc trưng với $\chi_\sigma(\sigma) = \frac1n$. Khi đó $\delta\chi_\sigma$ sinh ra $\widehat{H}^2(G, \mathbb{Z})$, và $\theta_\sigma(a) = a \cup \delta\chi_\sigma$ với mọi $G$-môđun $A$, mọi $q$ và mọi $a \in \widehat{H}^q(G, A)$. Vậy tích cup với một phần tử sinh bất kỳ của $\widehat{H}^2(G, \mathbb{Z})$ là một đẳng cấu $\widehat{H}^q(G, A) \to \widehat{H}^{q+2}(G, A)$.
:::

::: proof
Đặc trưng $\chi_\sigma$ sinh ra $\operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/n$, nên $\delta\chi_\sigma$ sinh ra $H^2(G, \mathbb{Z})$ theo @eq:grco-characters.

Viết $a = 1 \cup a$ với $1 \in \widehat{H}^0(G, \mathbb{Z})$. Tính chất 3 của @thm:clfm-cup ở biến thứ nhất, với hai dãy đã tensor với $A$, cho $\theta_\sigma(a) = \theta_\sigma(1) \cup a$. Theo phần 2 của @prop:clfm-cup-rules, tích này là $a \cup \theta_\sigma(1)$, với dấu $(-1)^{2q} = 1$. Vậy ta phải chỉ ra rằng $\theta_\sigma(1) = \delta\chi_\sigma$ trong $H^2(G, \mathbb{Z})$. Ta dùng các đối xích không thuần nhất.

Đối chu trình của $1$ là ánh xạ hằng $1$. Nó nâng lên ánh xạ $x_0 \mapsto x_0$ vào $\mathbb{Z}[G]$, và đối bờ của ánh xạ này là đồng cấu chéo $c(s) = s - 1$ với giá trị trong $I_G$. Vậy $\delta_1(1) = [c]$. Để áp dụng $\delta_2$, nâng $c$ dọc theo $\sigma - 1$: với $0 \leq k < n$ đặt
$$ e(\sigma^k) = 1 + \sigma + \cdots + \sigma^{k-1} , \qquad\text{nên}\qquad (\sigma - 1)e(\sigma^k) = \sigma^k - 1 = c(\sigma^k) . $$
Cho $0 \leq k, l < n$. Đối bờ của $e$ là $(de)(\sigma^k, \sigma^l) = \sigma^ke(\sigma^l) - e(\sigma^{k+l}) + e(\sigma^k)$. Ở đây $e(\sigma^k) + \sigma^ke(\sigma^l) = 1 + \sigma + \cdots + \sigma^{k+l-1}$. Nếu $k + l < n$, tổng này là $e(\sigma^{k+l})$. Nếu $k + l \geq n$, thì $e(\sigma^{k+l}) = e(\sigma^{k+l-n})$, và hiệu là $N_G$. Vậy $de = N_G \cdot w$ với
$$ w(\sigma^k, \sigma^l) = 1 \text{ nếu } k + l \geq n , \qquad w(\sigma^k, \sigma^l) = 0 \text{ nếu } k + l < n , $$
và $\theta_\sigma(1) = [w]$. Ở phía kia, nâng $\chi_\sigma$ lên $\tilde\chi(\sigma^k) = \frac kn \in \mathbb{Q}$. Với tác động tầm thường, $(d\tilde\chi)(\sigma^k, \sigma^l) = \frac{k + l - m}{n}$, trong đó $m$ là số dư của $k + l$ modulo $n$. Đây là $w(\sigma^k, \sigma^l)$. Vậy $\delta\chi_\sigma = [w] = \theta_\sigma(1)$.

Mỗi phần tử sinh của $\widehat{H}^2(G, \mathbb{Z})$ là $\delta\chi_{\sigma'}$ với một phần tử sinh $\sigma'$ của $G$, nên khẳng định cuối cùng suy ra từ đó.
:::

::: check chk:clfm-cup
1. Cho $G = C_3$ với phần tử sinh $\sigma$, và cho $\chi(\sigma) = \frac13$. Tìm $\overline{\sigma^2} \cup \delta\chi$ trong $\mathbb{Z}/3$.
2. Cho $G = \{1, \tau\}$ tác động lên $\mathbb{Z}^-$ bởi $\tau x = -x$. Chỉ ra rằng $b = 1$ cho một lớp trong $\widehat{H}^{-1}(G, \mathbb{Z}^-)$ và rằng $f(\tau) = 1$ định nghĩa một đồng cấu chéo. Dùng @lem:clfm-low-degrees để tìm $[b] \cup [f]$ trong $\widehat{H}^0(G, \mathbb{Z}^- \otimes \mathbb{Z}^-) = \mathbb{Z}/2$.
3. Trong chứng minh của @lem:clfm-shifting, bạn dùng dãy nào trong hai dãy để đưa một lớp bậc $-3$ về phía bậc $0$, và vì sao $\delta$ phải là đơn ánh ở đó?
:::
