---
title: Rút gọn modulo p
source: content/A5-galois-theory/10-computing-galois-groups/04-cgal-reduction.md
source_hash: "413390da"
translator: agent
reviewed_by: ""
---

Các giải thức giải quyết bậc 3 và bậc 4, nhưng từ bậc 5 trở lên chúng lớn rất nhanh. Một nguồn thông tin rẻ hơn là phân tích của $f$ modulo các số nguyên tố. Trên $\mathbb{F}_p$, nhóm Galois là cyclic, sinh bởi ánh xạ Frobenius $a \mapsto a^p$ (@thm:ffld-galois-cyclic). Dedekind nhận ra rằng ánh xạ này để lại một dấu vết trong nhóm trên $\mathbb{Q}$.

Lấy $f = x^3 - 2$. Modulo 31, nó có ba nghiệm 4, 7 và 20, vì $4^3 = 64 \equiv 2$. Modulo 5, nó là $(x - 3)(x^2 + 3x + 4)$, và modulo 7 nó bất khả quy, vì các lập phương modulo 7 là $0$ và $\pm 1$. Trong mỗi trường hợp, ánh xạ Frobenius hoán vị các nghiệm của $\bar f$ trong một trường phân rã trên $\mathbb{F}_p$. Theo @prop:ffld-conjugates, các nghiệm của một nhân tử bất khả quy bậc $d$ tạo thành một chu trình độ dài $d$. Vậy ba trường hợp cho phép đồng nhất, một chuyển vị và một 3-chu trình (@fig:cgal-frobenius). Cả ba kiểu chu trình đều xuất hiện trong $S_3$, nhóm của $x^3 - 2$.

::: figure fig:cgal-frobenius {fig=a5-cgal-frobenius width=0.95}
Đa thức bậc ba $x^3 - 2$ modulo 31, 5 và 7, với tác động của $a \mapsto a^p$ lên ba nghiệm của $\bar f$. Ba nhân tử tuyến tính cho phép đồng nhất. Một nhân tử tuyến tính nhân với một đa thức bậc hai bất khả quy cho một chuyển vị. Một đa thức bậc ba bất khả quy cho một 3-chu trình.
:::

## Định lý Dedekind

Kiểu chu trình của một hoán vị là danh sách độ dài các chu trình của nó (@def:alt-cycle-type). Viết bậc của các nhân tử của $\bar f$ theo thứ tự tăng dần. Danh sách này là *mẫu* của $f$ modulo $p$. Phép tính ở trên nói rằng nó là kiểu chu trình của hoán vị Frobenius trên các nghiệm của $\bar f$, liệt kê theo thứ tự tăng dần. **Định lý Dedekind về rút gọn modulo p** nói rằng kiểu chu trình này xuất hiện trong nhóm của $f$.

::: theorem thm:cgal-dedekind (Định lý Dedekind về rút gọn modulo p) {lean="none: định lý Dedekind về rút gọn modulo p không có trong Mathlib, và chứng minh của nó cần lý thuyết số đại số vượt ra ngoài tập này"}
Cho $f \in \mathbb{Z}[x]$ monic và tách được, bậc $n$, với nhóm $G \leq S_n$ trên $\mathbb{Q}$, và cho $p$ là một số nguyên tố không chia hết $\Delta(f)$. Khi đó $G$ chứa một hoán vị có kiểu chu trình là mẫu của $f$ modulo $p$.
:::

::: proof
Cho $\alpha_1, \dots, \alpha_n$ là các nghiệm của $f$ trong trường phân rã $L$ của nó, đánh số như trong @sec:cgal-discriminant. Cho $\beta_1, \dots, \beta_n$ là các nghiệm của $\bar f$ trong một trường phân rã $F$ trên $\mathbb{F}_p$. Biệt thức của $\bar f$ là $\Delta(f) \bmod p \neq 0$, vì $\Delta$ là một đa thức với hệ số nguyên theo các hệ số. Vậy các $\beta_i$ phân biệt, và $\beta_i^p = \beta_{\pi(i)}$ với một hoán vị $\pi$ có kiểu chu trình là mẫu, như ở trên.

*Hai đa thức.* Cho $u_1, \dots, u_n$ là các biến mới, và đặt
$$ \Theta = \prod_{\tau \in S_n} \Big(x - \sum_i u_i\alpha_{\tau(i)}\Big), \qquad \Psi = \prod_{\tau \in G} \Big(x - \sum_i u_i\alpha_{\tau(i)}\Big) . $$
Các hệ số của $\Theta$, xem như một đa thức theo $x$ và các $u_i$, là các đa thức đối xứng theo các $\alpha_i$ với hệ số nguyên. Theo @thm:splf-symmetric-fundamental trên vành $\mathbb{Z}$, chúng là các đa thức hệ số nguyên theo các đa thức đối xứng sơ cấp của các $\alpha_i$. Các đa thức này là các hệ số của $f$, sai khác dấu, nên $\Theta \in \mathbb{Z}[u][x]$. Một phần tử $\rho \in G$ áp dụng cho các hệ số của $\Psi$ biến nhân tử của $\tau$ thành nhân tử của $\rho\tau$, nên nó giữ cố định $\Psi$. Vậy $\Psi \in \mathbb{Q}[u][x]$ theo @thm:ftgt-galois-equiv. Bây giờ $\Psi$ là một nhân tử monic của đa thức monic $\Theta$, và $\mathbb{Z}[u]$ là một UFD (@cor:pring-z-ufd). Theo bổ đề Gauss (@thm:pring-gauss-lemma), nội dung có tính nhân, và một nhân tử monic trong $\mathbb{Q}(u)[x]$ của một đa thức monic thuộc $\mathbb{Z}[u][x]$ nằm trong $\mathbb{Z}[u][x]$. Vậy $\Psi \in \mathbb{Z}[u][x]$.

*Rút gọn.* Rút gọn các hệ số modulo $p$. Cùng các đa thức hệ số nguyên theo các hệ số của $\bar f$ cho
$$ \bar\Theta = \prod_{\tau \in S_n} \Big(x - \sum_i u_i\beta_{\tau(i)}\Big) , $$
một tích của $n!$ nhân tử tuyến tính phân biệt trong $F[u][x]$, vì các $\beta_i$ phân biệt. Đa thức monic $\bar\Psi$ chia hết $\bar\Theta$, nên theo tính phân tích duy nhất trong $F(u)[x]$, có một tập $T \subseteq S_n$ với $\lvert T\rvert = \lvert G\rvert$ và
$$ \bar\Psi = \prod_{\tau \in T} \Big(x - \sum_i u_i\beta_{\tau(i)}\Big) . $$

*$T$ là một lớp kề của $G$.* Với $\sigma \in G$, thay mỗi $u_i$ bằng $u_{\sigma(i)}$. Nhân tử của $\tau$ trong $\Psi$ trở thành $x - \sum_j u_j\alpha_{\tau\sigma^{-1}(j)}$, là nhân tử của $\tau\sigma^{-1}$. Vậy $\Psi$ không đổi, và $\bar\Psi$ cũng vậy. Trong $\bar\Psi$, cùng phép thế đó biến nhân tử của $\tau$ thành nhân tử của $\tau\sigma^{-1}$, nên $T\sigma^{-1} = T$. Khi đó $T$ chứa $\tau_0 G$ với mọi $\tau_0 \in T$, và hai tập có cùng số phần tử, nên $T = \tau_0 G$.

*Frobenius.* Nâng các hệ số trong $F$ lên lũy thừa $p$ là một tự đẳng cấu vành của $F[u][x]$ giữ cố định $\mathbb{F}_p[u][x]$. Nó giữ cố định $\bar\Psi$ và biến nhân tử của $\tau$ thành $x - \sum_i u_i\beta_{\tau(i)}^p$, là nhân tử của $\pi\tau$. Vậy $\pi T = T$, và $\pi\tau_0 = \tau_0\sigma$ với một $\sigma \in G$ nào đó. Khi đó $\sigma = \tau_0^{-1}\pi\tau_0$ liên hợp với $\pi$, nên nó có cùng kiểu chu trình (@thm:alt-conjugacy).
:::

Hoán vị $\sigma$ phụ thuộc vào cách chọn $\tau_0$, nhưng lớp liên hợp của nó trong $G$ thì không. Đó là *lớp Frobenius* của $p$. Định lý là một phép thử chỉ có một chiều. Một mẫu chứng minh rằng $G$ chứa một kiểu chu trình, và không số lượng số nguyên tố nào chứng minh được rằng $G$ thiếu một kiểu chu trình. Định lý Chebotarev trong @sec:cgal-chebotarev biến điều này thành một phép thử thống kê.

Với đa thức chia đường tròn $\Phi_n$ và một số nguyên tố $q \nmid n$, @thm:cycl-mod-q đã tìm ra mẫu $e, e, \dots, e$, trong đó $e$ là cấp của $q$ modulo $n$. Đây là kiểu chu trình của tự đẳng cấu $\zeta \mapsto \zeta^q$ trên các nghiệm của $\Phi_n$, rút gọn modulo $q$ thành ánh xạ Frobenius.

Một hệ quả đầu tiên giữ một lời hứa của A4. Đa thức $x^4 + 1$ bất khả quy trên $\mathbb{Q}$, và @prop:irrt-x4-plus-1 đã chứng tỏ bằng tay rằng nó khả quy modulo mọi số nguyên tố.

::: proposition prop:cgal-x4-plus-1 (Vì sao x⁴ + 1 khả quy modulo mọi số nguyên tố) {lean="none: phát biểu dựa vào định lý Dedekind về rút gọn modulo p, mà Mathlib không có"}
Nhóm của $x^4 + 1$ trên $\mathbb{Q}$ là $V_4$, không có 4-chu trình. Vậy $x^4 + 1$ khả quy modulo mọi số nguyên tố lẻ $p$. Modulo 2, nó là $(x + 1)^4$.
:::

::: proof
Theo @ex:cgal-quartic-groups, nhóm là $V_4$, và $\Delta = 256 = 2^8$. Với một số nguyên tố lẻ $p$, một $\bar f$ bất khả quy sẽ cho mẫu $4$, và theo @thm:cgal-dedekind, một 4-chu trình trong $V_4$. Không có chu trình nào như vậy. Modulo 2, $(x + 1)^4 = x^4 + 1$ nhờ ánh xạ Frobenius.
:::

Cùng lập luận đó dùng được với mọi $f$ bất khả quy bậc $n$ có nhóm không chứa $n$-chu trình. Một $f$ như vậy bất khả quy trên $\mathbb{Q}$ và khả quy modulo mọi số nguyên tố không chia hết $\Delta(f)$. Trong các đa thức bậc bốn của @ex:cgal-quartic-groups, điều này đúng với các nhóm $V_4$ và $A_4$.

## Tính mẫu

Mẫu đến từ các ước chung lớn nhất. Theo @thm:ffld-factor-xq, $x^{p^d} - x$ là tích của các đa thức monic bất khả quy trên $\mathbb{F}_p$ có bậc chia hết $d$. Vậy $\gcd(\bar f, x^{p^d} - x)$ gom các nhân tử của $\bar f$ có bậc chia hết $d$. Nếu các nhân tử có bậc nhỏ hơn $d$ đã được chia ra trước, nó gom các nhân tử có bậc đúng bằng $d$.

::: algorithm alg:cgal-patterns (Mẫu của f modulo p)
1. đầu vào một đa thức monic $f \in \mathbb{Z}[x]$ và một số nguyên tố $p \nmid \Delta(f)$
2. $g \gets \bar f$, $h \gets x$, và $d \gets 1$
3. trong khi $2d \leq \deg g$:
4. $\quad h \gets h^p \bmod g$, để $h = x^{p^d} \bmod g$
5. $\quad c \gets \gcd(g, h - x)$, và ghi lại $\deg c / d$ bản sao của $d$
6. $\quad g \gets g/c$, $h \gets h \bmod g$, và $d \gets d + 1$
7. nếu $\deg g > 0$, ghi lại $\deg g$
:::

Bước cuối đúng vì một $g$ không có nhân tử bậc nhiều nhất $\deg g / 2$ thì bất khả quy. Hàm `FactorDegrees` chạy vòng lặp, và `Pattern` viết kết quả dưới dạng `1+2`.

```go file=examples/A5/galoisgroup/galoisgroup.go region=patterns
g := f.Reduce(p)
x := fpoly.X(p)
h := x // h = x^(p^d) mod g
var out []int
for d := 1; 2*d <= g.Deg(); d++ {
    h = fpoly.PowMod(h, p, g)
    c := fpoly.GCD(g, h.Sub(x)) // the product of the factors of degree d
    for k := 0; k < c.Deg()/d; k++ {
        out = append(out, d)
    }
    if c.Deg() > 0 {
        g, _ = g.DivMod(c)
        h = h.Mod(g)
    }
}
if g.Deg() > 0 {
    out = append(out, g.Deg()) // no factor of degree <= deg g / 2 is left
}
```

::: example ex:cgal-quintic-s5 (Một đa thức bậc năm có nhóm S5)
Cho $f = x^5 - 4x + 2$. Nó bất khả quy theo tiêu chuẩn Eisenstein tại 2, và $\Delta(f) = -212144 = -2^4 \cdot 13259$, với 13259 là số nguyên tố. Modulo 3, $f$ là $x^5 - x - 1$, là đa thức bất khả quy, nên $G$ chứa một 5-chu trình. Modulo 7,
$$ f \equiv (x^2 - 3x - 1)(x^3 + 3x^2 + 3x - 2) , $$
cả hai nhân tử đều bất khả quy, nên $G$ chứa một tích $\sigma$ của một chuyển vị và một 3-chu trình rời nó. Khi đó $\sigma^3$ là một chuyển vị $(a\ b)$.

Một 5-chu trình và một chuyển vị sinh ra $S_5$. Một lũy thừa nào đó của 5-chu trình là một 5-chu trình biến $a$ thành $b$. Đánh số lại các nghiệm để nó là $(1\ 2\ 3\ 4\ 5)$ và chuyển vị là $(1\ 2)$. Liên hợp $(1\ 2)$ bởi các lũy thừa của $(1\ 2\ 3\ 4\ 5)$ cho $(2\ 3)$, $(3\ 4)$ và $(4\ 5)$, và các chuyển vị kề nhau sinh ra $S_5$ (@prop:alt-transpositions-generate). Vậy $G = S_5$.
:::

Các số nguyên tố đầu tiên cho thấy mỗi kiểu chu trình của $S_5$ với $f$ này là:

| mẫu | $1^5$ | $1^3\,2$ | $1\,2^2$ | $1^2\,3$ | $2\,3$ | $1\,4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $p$ đầu tiên | 769 | 257 | 5 | 13 | 7 | 11 | 3 |

Ở đây $1^3\,2$ nghĩa là ba nhân tử tuyến tính và một nhân tử bậc hai. Phép đồng nhất và các chuyển vị hiếm gặp, và chúng xuất hiện muộn. @sec:cgal-chebotarev đo xem chúng hiếm đến mức nào.

::: check chk:cgal-reduction
1. Phân tích $x^3 - 2$ modulo 11 và modulo 13, và gọi tên các hoán vị Frobenius.
2. Đa thức bậc bốn $x^4 - 10x^2 + 1$ có $\Delta = 2^{14} \cdot 3^2$ và nhóm $V_4$. Chứng tỏ rằng nó khả quy modulo mọi số nguyên tố $p \geq 5$.
3. Đa thức bậc bốn $x^4 + 5x + 5$ có $\Delta = 5^3 \cdot 11^2$ và nhóm $C_4$. Nó có thể có những mẫu nào modulo một số nguyên tố $p \neq 5, 11$, và những mẫu bậc 4 nào không bao giờ xuất hiện?
:::
