---
title: Phân số trong một vành bất kỳ
source: content/A7-commutative-algebra/02-localization/01-lclz-opening.md
source_hash: "8da8b479"
translator: agent
reviewed_by: ""
---

Với một miền nguyên $R$ và một tập nhân $S$ với $0 \notin S$, A4 đã dựng vành các thương $S^{-1}R$ bên trong $\operatorname{Frac} R$ (A4, @def:idom-ring-of-fractions). Ở đó $a/s = b/t$ đúng khi $at = bs$. Khi có ước của không, quy tắc này sai. Trong $\mathbb{Z}/6$ lấy $S = \{1, 2, 4\}$, các lũy thừa của $2$. Một khi $2$ khả nghịch thì $3/1 = 0/1$, như phần mở đầu đã cho thấy, nhưng $3 \cdot 1 \neq 0 \cdot 1$. Phân số $3/1$ mất đi vì $2 \cdot 3 = 0$ với $2 \in S$. Vậy quy tắc phải cho phép thêm một thừa số lấy từ $S$.

::: definition def:lclz-localization (Địa phương hóa của một vành)
Cho $A$ là một vành và $S$ là một tập nhân của $A$ (A4, @def:idom-multiplicative-set). Trên $A \times S$ đặt $(a, s) \sim (b, t)$ khi
$$ u(at - bs) = 0 \quad \text{với một } u \in S . $$ {#eq:lclz-equivalence}
**Địa phương hóa của một vành** $A$ tại $S$ là tập $S^{-1}A$ gồm các lớp $a/s$ của các cặp, với
$$ \frac{a}{s} + \frac{b}{t} = \frac{at + bs}{st} , \qquad \frac{a}{s} \cdot \frac{b}{t} = \frac{ab}{st} . $$
Ánh xạ $\iota : A \to S^{-1}A$, $a \mapsto a/1$, là ánh xạ chính tắc.
:::

::: lean def:lclz-localization
:::

Đây chính là môđun địa phương hóa của A6 (@def:injf-localized-module) với $M = A$, kèm thêm một phép nhân. Quan hệ này có tính bắc cầu: nếu $u(at - bs) = 0$ và $v(bw - ct) = 0$ thì
$$ uvt(aw - cs) = vw \cdot u(at - bs) + us \cdot v(bw - ct) = 0 , $$
và $uvt \in S$. Một tính toán cùng dạng cho thấy phép nhân không phụ thuộc vào việc chọn các cặp, và các tiên đề vành đúng vì chúng đúng trong $A$. Phần tử không là $0/1$ và phần tử đơn vị là $1/1$.

Hai sự kiện suy ra ngay. Thứ nhất, $a/1 = 0$ đúng khi $ua = 0$ với một $u \in S$ nào đó, nên
$$ \ker \iota = \{ a \in A : ua = 0 \text{ với một } u \in S \} . $$ {#eq:lclz-kernel}
Vậy $\iota$ là đơn ánh khi $S$ không chứa ước của không, như trong A4. Thứ hai, $S^{-1}A = 0$ đúng khi $0 \in S$, vì $1/1 = 0/1$ nghĩa là $u = 0$ với một $u \in S$ nào đó. Với $\mathbb{Z}/6$ và $S = \{1, 2, 4\}$, @eq:lclz-kernel cho $\ker \iota = \{0, 3\}$.

Mỗi $\iota(s)$ là một phần tử khả nghịch, với nghịch đảo $1/s$. Định lý sau nói rằng $S^{-1}A$ là vành tiết kiệm nhất có tính chất này.

::: theorem thm:lclz-universal (Tính chất phổ dụng)
Cho $\varphi : A \to B$ là một đồng cấu vành sao cho $\varphi(s)$ là phần tử khả nghịch của $B$ với mọi $s \in S$. Khi đó có đúng một đồng cấu vành $\psi : S^{-1}A \to B$ với $\psi \circ \iota = \varphi$, và $\psi(a/s) = \varphi(a)\varphi(s)^{-1}$.
:::

::: proof
Nếu $\psi$ tồn tại thì $\psi(a/s)\varphi(s) = \psi(a/s)\psi(s/1) = \psi(a/1) = \varphi(a)$, nên $\psi$ được cho bởi công thức trên. Công thức này xác định tốt: nếu $u(at - bs) = 0$ thì $\varphi(u)(\varphi(a)\varphi(t) - \varphi(b)\varphi(s)) = 0$. Vì $\varphi(u)$, $\varphi(s)$ và $\varphi(t)$ là các phần tử khả nghịch nên $\varphi(a)\varphi(s)^{-1} = \varphi(b)\varphi(t)^{-1}$. Công thức bảo toàn tổng và tích, vì $\varphi$ bảo toàn chúng.
:::

::: lean thm:lclz-universal
:::

Vậy một vành có tính chất phổ dụng chính là $S^{-1}A$, sai khác một đẳng cấu duy nhất. Chẳng hạn, ánh xạ thương $\mathbb{Z}/6 \to \mathbb{Z}/3$ biến $2$ thành một phần tử khả nghịch, nên nó phân tích qua $S^{-1}(\mathbb{Z}/6)$, và @exr:lclz-z6 cho thấy ánh xạ thu được là một đẳng cấu.

::: algorithm alg:lclz-fraction (Các phân số trong một địa phương hóa của $\mathbb{Z}/n$)
Đầu vào: $n \ge 1$ và các phần tử $g_1, \dots, g_r$ của $\mathbb{Z}/n$. Đầu ra: tập nhân $S$ do chúng sinh ra, và hạt nhân $K$ của $\iota$, cho biết khi nào hai phân số bằng nhau.

1. Bắt đầu với $S = \{1\}$. Khi còn một tích $sg_i$ với $s \in S$ không nằm trong $S$, thêm nó vào.
2. Đưa $a$ vào $K$ khi $sa = 0$ với một $s \in S$ nào đó.
3. Để so sánh $a/s$ và $b/t$, kiểm tra xem $at - bs \in K$ hay không.
:::

Bước 3 chính là @eq:lclz-equivalence: $u(at - bs) = 0$ với một $u \in S$ nào đó nghĩa là $at - bs \in K$. Vòng lặp của bước 1 dừng, vì $S$ lớn dần bên trong một tập hữu hạn.

```go file=examples/A7/localize/localize.go region=fraction
r := &Ring{N: n, S: make([]bool, n), Killed: make([]bool, n)}
r.S[mod(1, n)] = true
for grew := true; grew; { // close S under products with the generators
    grew = false
    for s := 0; s < n; s++ {
        for _, g := range gens {
            if t := mod(s*g, n); r.S[s] && !r.S[t] {
                r.S[t], grew = true, true
            }
        }
    }
}
for a := 0; a < n; a++ {
    for s := 0; s < n; s++ {
        if r.S[s] && mod(s*a, n) == 0 {
            r.Killed[a] = true // a lies in the kernel of Z/n -> S^{-1}(Z/n)
        }
    }
}
```

Các phép kiểm thử trong `examples/A7/localize/localize_test.go` thấy rằng $\mathbb{Z}/6$ khi nghịch đảo $2$ có $3$ lớp, với $1/2 = 2$, và $\mathbb{Z}/8$ khi nghịch đảo $2$ chỉ có một lớp.

::: pitfall
Ánh xạ chính tắc không nhất thiết là đơn ánh, và $S^{-1}A$ có thể bằng $0$. Một phân số $a/s$ bằng $0$ khi có $u \in S$ triệt tiêu $a$, chứ không phải khi $a = 0$. Trong $\mathbb{Z}/8$ với $S = \{1, 2, 4, 0\}$, mọi phân số đều bằng $0$.
:::

::: example ex:lclz-axes-away (Nghịch đảo một ước của không)
Cho $A = k[x, y]/(xy)$, vành của hai trục, và $S = \{1, x, x^2, \dots\}$. Vì $x \cdot y = 0$ với $x \in S$, @eq:lclz-kernel đặt $y$ vào hạt nhân. Ánh xạ $A \to k[x, x^{-1}]$ triệt tiêu $y$ biến $x$ thành phần tử khả nghịch, nên @thm:lclz-universal cho một ánh xạ $S^{-1}A \to k[x, x^{-1}]$. Ánh xạ này là toàn ánh. Một phân số $a/x^n$ đi tới $0$ chỉ khi $a \in (y)$, và khi đó $xa = 0$, nên ánh xạ là một đẳng cấu. Về mặt hình học, nghịch đảo $x$ là bỏ đi các điểm nơi $x$ triệt tiêu. Phần còn lại của hai trục là trục $x$ bỏ đi gốc tọa độ.
:::

::: check chk:lclz-opening
1. Trong $\mathbb{Z}/12$ cho $S = \{1, 3, 9\}$. Tìm hạt nhân của $\iota$.
2. Ánh xạ $\mathbb{Z} \to \mathbb{Z}[\tfrac12]$ có là đơn ánh không? Vì sao?
3. Trong $\mathbb{Z}/6$ với $S = \{1, 2, 4\}$, chứng minh rằng $1/2 = 2/1$.
:::
