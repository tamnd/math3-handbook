---
title: "Khi giá trị tuyệt đối có nhiều cách thác triển"
source: content/T5-local-fields/05-extensions/07-lext-several.md
source_hash: "d8d84f13"
translator: agent
reviewed_by: ""
---

Bây giờ cho $K$ là một trường bất kỳ với một giá trị tuyệt đối không tầm thường $\lvert x \rvert_v$, Archimedes hoặc không, và gọi $K_v$ là bổ sung đầy đủ của nó. Trường $K$ không nhất thiết đầy đủ. Cho $L$ là một mở rộng tách được hữu hạn của $K$ có bậc $n$. Một chỗ $w$ của $L$ là một chỗ nằm *trên* $v$ nếu nó chứa một giá trị tuyệt đối thác triển $\lvert x \rvert_v$. Trong $w$ chỉ có một giá trị tuyệt đối như vậy, và ta viết nó là $\lvert x \rvert_w$. Bổ sung đầy đủ của $L$ là $L_w$, và nó chứa $K_v$, là bao đóng của $K$ trong $L_w$.

Theo định lý phần tử nguyên thủy (@thm:sepn-primitive-element), $L = K(a)$. Gọi $h(x)$ là đa thức tối tiểu của $a$ trên $K$. Trên trường lớn hơn $K_v$, nó có thể khả quy,
$$ h(x) = h_1(x) \cdots h_g(x) , $$ {#eq:lext-local-factors}
với các đa thức bất khả quy $h_j \in K_v[x]$ có hệ số cao nhất 1. Chúng khác nhau, vì $h(x)$ tách được.

::: theorem thm:lext-tensor (Các chỗ nằm trên $v$) {lean="none: Mathlib có các chỗ của một trường số và các bổ sung đầy đủ của chúng, nhưng không có sự phân tích của tích tenxơ"}
Cho $K$, $v$ và $L = K(a)$ như trên.

1. Với mỗi $j$, có đúng một chỗ $w_j$ của $L$ nằm trên $v$ sao cho có một đẳng cấu $K_v[x]/(h_j) \cong L_{w_j}$ trên $K_v$ ánh xạ $x$ thành $a$. Các chỗ $w_1, \dots, w_g$ khác nhau, và chúng là tất cả các chỗ của $L$ nằm trên $v$.
2. Ánh xạ $y \otimes c \mapsto (cy)_w$ là một đẳng cấu các $K_v$-đại số
$$ L \otimes_K K_v \cong \prod_{w \mid v} L_w . $$ {#eq:lext-tensor}
Nói riêng, $\sum_{w \mid v} [L_w : K_v] = [L : K]$.
:::

::: proof
**Từ một nhân tử đến một chỗ.** Trường $E_j = K_v[x]/(h_j)$ là một mở rộng hữu hạn của $K_v$, nên có đúng một giá trị tuyệt đối của $E_j$ thác triển giá trị tuyệt đối của $K_v$. Đây là @thm:lext-extension, và là phần đầu của @sec:lext-extension khi $K_v$ là Archimedes. Ánh xạ $a \mapsto x$ nhúng $L$ vào $E_j$ trên $K$, và ta hạn chế giá trị tuyệt đối xuống $L$. Từ đó ta được một chỗ $w_j$ nằm trên $v$. Các lũy thừa của $x$ là một cơ sở của $E_j$ trên $K_v$, và $K$ trù mật trong $K_v$. Vậy theo @thm:lext-norms, ảnh của $L$ trù mật trong $E_j$. Do đó $E_j$ là bổ sung đầy đủ $L_{w_j}$ (@cor:lcmp-recognize).

**Các chỗ khác nhau.** Trong trường $L_{w_j}$, phần tử $a$ có đa thức tối tiểu $h_j(x)$ trên $K_v$. Vậy chỗ xác định nhân tử, và trong phần 1 chỉ có một chỗ cho mỗi $j$.

**Tất cả các chỗ.** Cho $w$ là một chỗ nằm trên $v$. Trường con $K_v(a)$ của $L_w$ là một mở rộng hữu hạn của $K_v$, nên nó đóng trong $L_w$ (@cor:lext-unique). Nó chứa trường con trù mật $L$. Do đó $L_w = K_v(a)$. Đa thức tối tiểu của $a$ trên $K_v$ là một nhân tử bất khả quy của $h(x)$, chẳng hạn $h_j(x)$. Vậy $L_w \cong E_j$ với $a \mapsto x$. Đẳng cấu này bảo toàn giá trị tuyệt đối, vì $E_j$ chỉ có một giá trị tuyệt đối như vậy. Vậy $w = w_j$.

**Tích.** Theo @thm:tnsm-fields, đại số $L \otimes_K K_v$ đẳng cấu với $K_v[x]/(h)$, và với tích của các trường $E_j$. Phần tử $a \otimes 1$ được ánh xạ thành $x$ trong mỗi nhân tử, nên với $E_j \cong L_{w_j}$, đây chính là ánh xạ trong phần 2. So sánh các bậc trên $K_v$, ta được khẳng định cuối cùng.
:::

Với $K = \mathbb{Q}$ và $v = p$, đây là @thm:padl-factors. Ở đây kết quả đúng cho mọi trường có giá trị tuyệt đối. Với $K = \mathbb{Q}$ và $v = \infty$, các nhân tử $h_j(x)$ có bậc $1$ hoặc $2$, và ta được các chỗ thực và các chỗ phức của một trường số.

::: corollary cor:lext-local-norm (Bậc, chuẩn và vết địa phương) {lean="none: chứng minh cần sự phân tích của tích tenxơ thành các bổ sung đầy đủ, mà Mathlib không có"}
Cho $y \in L$.

1. Chuẩn và vết là $N_{L/K}(y) = \prod_{w \mid v} N_{L_w/K_v}(y)$ và $\operatorname{Tr}_{L/K}(y) = \sum_{w \mid v} \operatorname{Tr}_{L_w/K_v}(y)$.
2. Ta có $\prod_{w \mid v} \lvert y \rvert_w^{[L_w : K_v]} = \lvert N_{L/K}(y) \rvert_v$.
3. Nếu định giá $v$ rời rạc thì $\sum_{w \mid v} e_wf_w = [L : K]$, trong đó $e_w$ và $f_w$ là chỉ số phân nhánh và bậc thặng dư của $w$ trên $v$.
:::

::: proof
1. Một cơ sở của $L$ trên $K$ cũng là một cơ sở của $L \otimes_K K_v$ trên $K_v$. Phép nhân với $y$ có cùng ma trận trong cả hai trường hợp. Theo @eq:lext-tensor, trong một cơ sở khác, ma trận này là một ma trận chéo khối với một khối cho mỗi $w$. Khối đó là ma trận của phép nhân với $y$ trên $L_w$.
2. Điều này suy ra từ phần 1 và $\lvert y \rvert_w^{[L_w : K_v]} = \lvert N_{L_w/K_v}(y) \rvert_v$.
3. Một bổ sung đầy đủ có cùng nhóm giá trị và cùng trường thặng dư (@prop:lcmp-invariants). Vậy $e_w$ và $f_w$ cũng là chỉ số phân nhánh và bậc thặng dư của $L_w/K_v$, và $[L_w : K_v] = e_wf_w$ theo @thm:lext-ef.
:::

Bây giờ ta hiểu được cạm bẫy ở phần mở đầu (@pit:lext-formula). Trên $\mathbb{Q}_7$, đa thức $x^2 - 2$ có hai nhân tử, nên $\mathbb{Q}(\sqrt2)$ có hai chỗ nằm trên $7$. Công thức với chuẩn cho $(\lvert y \rvert_{w_1}\lvert y \rvert_{w_2})^{1/2}$.

::: pitfall pit:lext-inseparable (Mở rộng phải tách được)
Trong @ex:lext-defect, ta có $L = K(u)$, và $x^p - u^p$ là đa thức tối tiểu của $u$. Bổ sung đầy đủ của $K$ là $\mathbb{F}_p((t))$, và nó chứa $u$. Vậy trên $K_v$ đa thức này là $(x - u)^p$. Chỉ có một chỗ nằm trên $v$, với $L_w = K_v$, và bậc địa phương là $1$ chứ không phải $p$. Đại số $L \otimes_K K_v$ có các phần tử lũy linh khác $0$, nên nó không phải là một tích các trường.
:::

::: example ex:lext-cube-root-ten (Các chỗ của $\mathbb{Q}(\sqrt[3]{10})$)
Ta phân tích $h(x) = x^3 - 10$ trên $\mathbb{Q}_p$. Kết quả được cho trong @fig:lext-several.

- $p = 2$ và $p = 5$. Đa giác Newton có một cạnh với hệ số góc $-\frac13$. Vậy $h(x)$ bất khả quy với $e = 3$ và $f = 1$.
- $p = 3$. Phép thế $x = z + 1$ cho $z^3 + 3z^2 + 3z - 9$, với các đỉnh $(0, 2)$, $(1, 1)$, $(3, 0)$. Vậy có một nghiệm trong $\mathbb{Q}_3$, và một nhân tử bậc hai với $e = 2$. Nếu $c$ là nghiệm đó thì các nghiệm còn lại là $c\zeta$ và $c\zeta^2$ với $\zeta$ có cấp $3$. Vậy hai bổ sung đầy đủ là $\mathbb{Q}_3$ và $\mathbb{Q}_3(\zeta)$.
- $p = 7$. Các lập phương modulo $7$ là $0, 1, 6$, và $10 \equiv 3$. Vậy $h(x)$ bất khả quy modulo $7$, và có một chỗ với $f = 3$.
- $p = 11$. Mỗi lớp modulo $11$ là lập phương của đúng một lớp, vì $3$ không phải là ước của $10$. Vậy có hai chỗ, với $f = 1$ và $f = 2$.
- $p = 37$. Ở đây $3^3 = 27 \equiv -10$, nên $-3$ là một căn bậc ba của $10$. Hơn nữa $3 \mid 36$, nên có ba nghiệm và ba chỗ với $e = f = 1$.
- $v = \infty$. Có một nghiệm thực và một cặp nghiệm phức, nên có một chỗ thực và một chỗ phức.
:::

::: figure fig:lext-several {fig=t5-lext-several width=0.95}
Các chỗ của $\mathbb{Q}(\sqrt[3]{10})$ nằm trên $p = 2, 3, 5, 7, 11$. Mỗi ô là một nhân tử bất khả quy của $x^3 - 10$ trên $\mathbb{Q}_p$, và chiều rộng của ô là bậc $ef$. Trong mỗi hàng, tổng các chiều rộng bằng $3$. Các ô đậm hơn có $e > 1$.
:::

::: example ex:lext-all-places (Một phần tử tại mọi chỗ)
Xét $y = \sqrt[3]{10} - 2$ trong $L = \mathbb{Q}(\sqrt[3]{10})$. Phần tử này là một nghiệm của $(z + 2)^3 - 10 = z^3 + 6z^2 + 12z - 2$, nên $N_{L/\mathbb{Q}}(y) = 2$.

- Trên $p \neq 2$, các hệ số thuộc $\mathbb{Z}_p$ và hệ số cuối cùng khả nghịch. Vậy mọi nghiệm đều có độ lớn $1$, và $\lvert y \rvert_w = 1$ với mỗi $w$ nằm trên $p$.
- Trên $2$ có một chỗ, với bậc địa phương $3$. Vậy $\lvert y \rvert_w = \lvert 2 \rvert_2^{1/3} = 2^{-1/3}$, và $\lvert y \rvert_w^3 = \frac12$.
- Tại chỗ thực, $\lvert y \rvert = 0.1544\dots$, và tại chỗ phức, bình phương của độ lớn là $12.95\dots$. Theo phần 2 của hệ quả với $v = \infty$, tích của hai số này đúng bằng $2$.

Vậy tích của tất cả các số $\lvert y \rvert_w^{[L_w : \mathbb{Q}_v]}$ là $\frac12 \cdot 2 = 1$. Phần tự kiểm tra ở cuối mục này yêu cầu chứng minh rằng điều này đúng với mọi $y \neq 0$ trong một trường số.
:::

@prop:lext-residual biến ví dụ này thành một phương pháp. Ta phân tích $g(x)$ modulo $p$, và ta xét đa giác Newton sau một phép tịnh tiến cho mỗi nghiệm bội.

::: algorithm alg:lext-places (Tìm các chỗ từ đa giác Newton)
Đầu vào: một đa thức $g \in \mathbb{Z}[x]$ có hệ số cao nhất 1 và không có nghiệm bội, và một số nguyên tố $p$. Đầu ra: các cặp $(e, f)$ của các nhân tử bất khả quy của $g(x)$ trên $\mathbb{Q}_p$, hoặc câu trả lời "không quyết định được". Nếu $g(x)$ bất khả quy trên $\mathbb{Q}$ thì đây là các cặp $(e_w, f_w)$ ứng với các chỗ $w$ của $\mathbb{Q}[x]/(g)$ nằm trên $p$.

1. Phân tích $\bar g(x)$ modulo $p$. Một nhân tử đơn bậc $d$ cho một chỗ với $e = 1$ và $f = d$. Nếu một nhân tử bội có bậc lớn hơn $1$, dừng lại mà không quyết định được.
2. Với một nhân tử bội $x - \bar c$, tìm các chỗ ứng với các nghiệm $\alpha$ có $v(\alpha - c) > 0$ bằng bước 3 với $n = 0$.
3. Để xử lý các nghiệm có $v(\alpha - c) > n$, trước hết xét $g(c)$. Nếu $g(c) = 0$ thì $c$ cho một chỗ với $e = f = 1$, và ta chia $g(x)$ cho $x - c$. Sau đó tính các cạnh của đa giác của $g(x + c)$ có hệ số góc $-m$ với $m > n$. Với mỗi cạnh, phân tích đa thức thặng dư. Một nhân tử đơn bậc $d$ cho một chỗ với $e$ lấy từ $m = \frac he$ và $f = d$. Nếu một nhân tử bội là $y - \bar u$ và $e = 1$, thực hiện lại bước 3 với $c + up^m$ và $m$ thay cho $c$ và $n$. Với mọi nhân tử bội khác, thuật toán dừng lại mà không quyết định được.

```go file=examples/T5/newton/newton.go region=places
// Places returns the places over p of Q[x]/(g) for a monic g without multiple
// roots. The second result is false if the method does not decide.
func Places(g []*big.Int, p int64) ([]Place, bool) {
    r := make([]int64, len(g))
    for i, a := range g {
        r[i] = new(big.Int).Mod(a, big.NewInt(p)).Int64()
    }
    var out []Place
    for _, u := range FactorMod(r, p) {
        if u.M == 1 { // Hensel's lemma: an unramified extension
            out = append(out, Place{1, len(u.R) - 1})
        } else if len(u.R) > 2 { // a multiple factor of degree 2 or more
            return nil, false
        } else if t, ok := near(g, p, big.NewInt((p-u.R[0])%p), 0); ok {
            out = append(out, t...)
        } else {
            return nil, false
        }
    }
    return out, true
}

// near returns the places that belong to the roots a with v(a - c) > n.
func near(g []*big.Int, p int64, c *big.Int, n int) (out []Place, ok bool) {
    g = Shift(g, c)
    if g[0].Sign() == 0 { // c is a root
        out, g = append(out, Place{1, 1}), g[1:]
    }
    for _, s := range Polygon(g, p) {
        if s.H <= n*s.E {
            break // the other roots are farther from c
        }
        for _, u := range FactorMod(Residual(g, p, s), p) {
            if u.M == 1 {
                out = append(out, Place{s.E, len(u.R) - 1})
            } else if s.E > 1 || len(u.R) > 2 {
                return nil, false
            } else { // a multiple root u of the residual polynomial
                w := new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(s.H)), nil)
                w.Mul(w, big.NewInt(p-u.R[0]))
                t, ok := near(g, p, w, s.H)
                if !ok {
                    return nil, false
                }
                out = append(out, t...)
            }
        }
    }
    return out, true
}
```
:::

Thuật toán kết thúc. Nếu khoảng cách từ $c$ đến một nghiệm $\alpha$ nhỏ hơn các khoảng cách giữa các nghiệm thì chỉ còn lại $\alpha$, và cạnh của nó có độ dài $1$. Khi thuật toán đưa ra một câu trả lời, câu trả lời đó đúng theo bổ đề Hensel và @prop:lext-residual. Với $x^3 - 10$, nó quyết định được cho mọi số nguyên tố. Phương pháp của Guàrdia, Montes và Nart xử lý được cả những trường hợp còn lại. Phương pháp này dùng các đa giác bậc cao hơn, với các đa thức có bậc cao hơn thay cho $x - c$ [@guardia2012].

::: check chk:lext-several
1. Tìm các chỗ của $\mathbb{Q}(\sqrt[3]{10})$ nằm trên $13$ cùng với $e$ và $f$ của chúng.
2. Cho $L = \mathbb{Q}(\sqrt m)$ với $m$ không có ước chính phương. Hãy mô tả các chỗ nằm trên $2$ theo lớp của $m$ modulo $8$.
3. Công thức tích đúng với $\mathbb{Q}$. Hãy dùng @cor:lext-local-norm để chứng minh rằng công thức này đúng với mỗi trường số $L$, nếu ta dùng các giá trị tuyệt đối $\lvert y \rvert_w^{[L_w : \mathbb{Q}_v]}$.
:::
