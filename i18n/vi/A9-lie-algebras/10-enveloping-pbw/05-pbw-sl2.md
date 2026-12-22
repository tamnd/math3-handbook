---
title: "Tính toán trong U(sl2)"
source: content/A9-lie-algebras/10-enveloping-pbw/05-pbw-sl2.md
source_hash: "2fb35f30"
translator: agent
reviewed_by: ""
---

## Viết lại

Ta sắp thứ tự cơ sở của $\mathfrak{sl}_2$ theo $f < h < e$. Cơ sở PBW của $U(\mathfrak{sl}_2)$ gồm các đơn thức $f^ah^be^c$. Để viết một từ trong cơ sở này, ta lần lượt bỏ các cặp kề nhau sai thứ tự bằng các quy tắc
$$ hf = fh - 2f, \qquad ef = fe + h, \qquad eh = he - 2e . $$ {#eq:pbw-sl2-rules}

::: example ex:pbw-reorder (Hai từ)
Từ $ef^2$ cần ba lần đổi chỗ:
$$ ef^2 = (fe + h)f = f(ef) + hf = f(fe + h) + fh - 2f = f^2e + 2fh - 2f . $$ {#eq:pbw-eff}
Đây là trường hợp $k = 2$ của $[e, f^k] = kf^{k-1}(h - k + 1)$. @fig:pbw-reordering cho thấy các bước dưới dạng một cây. Với từ $e^2f$,
$$ e^2f = e(fe + h) = (fe + h)e + he - 2e = fe^2 + 2he - 2e . $$ {#eq:pbw-eef}
:::

::: figure fig:pbw-reordering {fig=a9-pbw-reordering width=0.9}
Từ $ef^2$ được viết lại bằng các quy tắc @eq:pbw-sl2-rules. Mỗi từ có một cặp sai thứ tự, được gạch dưới, có hai con: từ đã đổi chỗ, và từ có móc ở chỗ của cặp ấy. Các lá được tô đã đúng thứ tự, và tổng của chúng là $f^2e + 2fh - 2f$.
:::

::: algorithm alg:pbw-rewrite (Viết lại theo một cơ sở PBW)
Đầu vào: một đại số Lie với một cơ sở có thứ tự $x_1, \dots, x_d$ và các hằng số cấu trúc của nó, và một tổ hợp $u$ của các từ. Đầu ra: các hệ số của $u$ trong cơ sở PBW.

1. Lấy một từ $w$ của $u$ với hệ số $a$ ra khỏi $u$. Nếu không còn từ nào, dừng lại.
2. Nếu $w$ đúng thứ tự, cộng $a$ vào hệ số của $w$ trong kết quả, và quay về bước 1.
3. Nếu không, $w = vx_ix_jv'$ với $i > j$. Thêm $a \cdot vx_jx_iv'$ và $a \cdot v[x_i, x_j]v'$ vào $u$, và quay về bước 1.
:::

Thuật toán dừng: trong bước 3 một từ mới có cùng độ dài và ít hơn một nghịch thế, và các từ khác ngắn hơn. Mỗi bước thay một từ bằng một phần tử bằng nó trong $U(L)$. Theo @thm:pbw-theorem kết quả không phụ thuộc vào cách chọn $w$ và cách chọn cặp sai thứ tự.

```go file=examples/A9/pbw/pbw.go region=rewrite
for len(u) > 0 {
    for w, a := range u {
        delete(u, w)
        i := descent(w) // the first i with w[i] > w[i+1], or -1
        if i < 0 {
            out.add(w, a)
            continue
        }
        x, y := w[i], w[i+1]
        u.add(w[:i]+string([]byte{y, x})+w[i+2:], a) // the swap
        for l, b := range c[x][y] {                  // the bracket
            if b.Sign() != 0 {
                v := w[:i] + string([]byte{byte(l)}) + w[i+2:]
                u.add(v, new(big.Rat).Mul(a, b))
            }
        }
    }
}
return out
```

## Trọng

Ánh xạ $\operatorname{ad} h$, $u \mapsto hu - uh$, được xác định trên toàn bộ $U(\mathfrak{sl}_2)$. Nó thỏa mãn quy tắc tích $[h, uv] = [h, u]v + u[h, v]$. Từ $[h, f] = -2f$, $[h, h] = 0$ và $[h, e] = 2e$ ta được
$$ [h, f^ah^be^c] = 2(c - a)\, f^ah^be^c . $$ {#eq:pbw-weight}
Vậy cơ sở PBW gồm các vectơ riêng của $\operatorname{ad} h$. Ta gọi $2(c - a)$ là trọng của đơn thức (@fig:pbw-weights). Một phần tử của $U(\mathfrak{sl}_2)$ trên $\mathbb{C}$ giao hoán với $h$ khi và chỉ khi nó là một tổ hợp của các đơn thức với $a = c$.

::: figure fig:pbw-weights {fig=a9-pbw-weights width=0.9}
Tập hợp gồm $20$ đơn thức có bậc không quá $3$, xếp theo trọng của chúng dưới $\operatorname{ad} h$. Cột có trọng $0$ được tô. Các phần tử của tâm là tổ hợp của các đơn thức loại này.
:::

## Tâm

Trong phần này $k = \mathbb{C}$. Cho
$$ c = ef + fe + \tfrac12 h^2 = 2fe + h + \tfrac12 h^2 \in U(\mathfrak{sl}_2) . $$ {#eq:pbw-c}

::: proposition prop:pbw-center-sl2 (Tâm của $U(\mathfrak{sl}_2)$) {lean="none: needs the PBW theorem and the Casimir element, which Mathlib does not have"}
Trên $\mathbb{C}$ tâm của $U(\mathfrak{sl}_2)$ là $\mathbb{C}[c]$, và các lũy thừa $1, c, c^2, \dots$ độc lập tuyến tính.
:::

Chữ $c$ giữ nguyên nghĩa là một số mũ trong $f^ah^be^c$; phần tử $c$ không bao giờ đứng ở số mũ. Ta dùng ba sự kiện của Chương 2. Môđun $V(m)$ có một cơ sở $v_0, \dots, v_m$, trên đó $e$, $h$, $f$ tác động theo @eq:sltw-action với $\lambda = m$. Với mọi $\lambda \in \mathbb{C}$, cùng các công thức ấy xác định một môđun trên không gian có cơ sở $v_0, v_1, v_2, \dots$ (@prop:sltw-infinite). Ở đây ta gọi nó là $M(\lambda)$. Và $c$ tác động lên $V(m)$ bằng vô hướng $\tfrac12m(m + 2)$ (@prop:sltw-c-scalar).

::: proof
*Các lũy thừa của $c$ nằm trong tâm.* Môđun $V = U(\mathfrak{sl}_2)$ với phép nhân trái và @prop:sltw-c-central cho $c(xu) = x(cu)$ với $x \in \mathfrak{sl}_2$ và $u \in U(\mathfrak{sl}_2)$. Với $u = 1$ đây là $cx = xc$. Vậy $c$ giao hoán với các phần tử sinh, và nó nằm trong tâm. Vậy $\mathbb{C}[c]$ nằm trong tâm.

*Một phần tử của tâm cho một đa thức.* Cho $z$ nằm trong tâm. Nó giao hoán với $h$, nên theo @eq:pbw-weight
$$ z = \sum_{a \ge 0} f^a g_a(h) e^a $$ {#eq:pbw-weight-zero}
với các đa thức $g_a$, chỉ hữu hạn đa thức trong số đó khác $0$. Trong $M(\lambda)$ ta có $ev_0 = 0$ và $hv_0 = \lambda v_0$, nên $zv_0 = g_0(\lambda)v_0$. Vì $z$ giao hoán với $f$ và $v_i = f^iv_0/i!$, $z$ tác động lên toàn bộ $M(\lambda)$ bằng vô hướng $g_0(\lambda)$. Điều tương tự đúng trên $V(m)$ với $\lambda = m$.

*Tính đối xứng của $g_0$.* Cho $m \ge 0$ là một số nguyên. Trong $M(m)$ vectơ $w = v_{m+1}$ thỏa mãn $ew = (m - (m + 1) + 1)v_m = 0$ và $hw = (m - 2(m + 1))w = (-m - 2)w$. Vậy $zw = g_0(-m - 2)w$. Nhưng $z$ tác động lên $M(m)$ bằng $g_0(m)$, và $w \neq 0$. Vậy $g_0(m) = g_0(-m - 2)$. Đặt $q(t) = g_0(t - 1)$. Khi đó $q(t) = q(-t)$ với $t = 1, 2, 3, \dots$ Một đa thức có vô hạn nghiệm thì bằng $0$, nên $q(t) = q(-t)$ với mọi $t$, và $q$ là một đa thức theo $t^2$. Vậy $g_0(\lambda)$ là một đa thức theo $(\lambda + 1)^2 = 2 \cdot \tfrac12\lambda(\lambda + 2) + 1$. Vậy $g_0(\lambda) = P(\tfrac12\lambda(\lambda + 2))$ với một đa thức $P$.

*Hiệu bằng $0$.* Cho $y = z - P(c)$. Nó nằm trong tâm, và nó tác động lên mỗi $V(m)$ bằng $g_0(m) - P(\tfrac12m(m + 2)) = 0$. Giả sử $y \neq 0$, và viết $y = \sum_a f^ag_a(h)e^a$ với các đa thức $g_a$ mới. Cho $a$ là chỉ số nhỏ nhất với $g_a \neq 0$. Với $m \ge a$ áp dụng $y$ cho $v_a \in V(m)$. Các số hạng có $e^{a'}$, $a' > a$, cho $0$. Theo @eq:sltw-action, $e^av_a = m(m - 1) \cdots (m - a + 1)v_0$, và nó khác $0$. Và $f^av_0 = a!\,v_a$. Vậy $0 = yv_a$ là một bội khác không của $g_a(m)v_a$, và $g_a(m) = 0$ với mọi số nguyên $m \ge a$. Khi đó $g_a = 0$, mâu thuẫn. Vậy $z = P(c)$.

*Tính độc lập.* Nếu $P(c) = 0$ với một đa thức $P$, thì $P(\tfrac12m(m + 2)) = 0$ với mọi $m \ge 0$. Vậy $P = 0$.
:::

@exr:pbw-center-sl2 tìm lại tâm bằng các hạng tử cao nhất.

## Các môđun hữu hạn chiều

Một đại số có số chiều vô hạn có thể không có môđun hữu hạn chiều nào ngoài $0$. Đại số Weyl $A_1(k)$ trong đặc số $0$ là một ví dụ (@prop:lmod-weyl-no-finite). Hệ thức $\partial x - x\partial = 1$ của nó trông giống các quy tắc @eq:pbw-sl2-rules, và theo @ex:pbw-weyl-graded đại số phân bậc của nó cũng là một vành đa thức. Nhưng vết của một hoán tử là $0$, và vết của $1$ là số chiều. Trong $U(\mathfrak{sl}_2)$ không có hoán tử nào là một vô hướng khác không: đồng cấu $\varepsilon$ của @ex:pbw-counit đưa mọi hoán tử đến $0$. Trên $\mathbb{C}$ có một môđun bất khả quy $V(m)$ ở mỗi số chiều $m + 1 \ge 1$ (@thm:sltw-classification). Đại số phân bậc không thấy sự khác nhau này (@fig:pbw-weyl-compare).

::: figure fig:pbw-weyl-compare {fig=a9-pbw-weyl-compare width=0.9}
Hai đại số trong đặc số $0$ có đại số phân bậc là một vành đa thức. $U(\mathfrak{sl}_2)$ trên $\mathbb{C}$ có một môđun bất khả quy ở mỗi số chiều $1, 2, 3, \dots$ Đại số Weyl không có môđun hữu hạn chiều khác không nào.
:::

::: check chk:pbw-sl2
1. Viết $h^2f$ và $eh^2$ trong cơ sở PBW với $f < h < e$.
2. $c^2 - 4c$ tác động lên $V(2)$ bằng vô hướng nào? Có phải $c^2 - 4c = 0$ trong $U(\mathfrak{sl}_2)$ không?
3. Tìm một phần tử của $U(\mathfrak{sl}_2)$ giao hoán với $h$ và không nằm trong tâm.
:::
