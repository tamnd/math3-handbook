---
title: Rút gọn modulo một số nguyên tố
source: content/A4-rings/06-irreducibility/02-irrt-mod-p.md
source_hash: "031ade41"
translator: agent
reviewed_by: ""
---

Một phân tích trên $\mathbb{Z}$ vẫn là một phân tích khi ta đọc mọi hệ số modulo một số nguyên tố $p$. Vậy nếu một đa thức không phân tích được modulo $p$, nó không thể phân tích được trên $\mathbb{Z}$. Điều này biến một câu hỏi về vô hạn nhân tử ứng viên thành một phép tìm kiếm hữu hạn trên $\mathbb{F}_p$.

## Ánh xạ rút gọn

::: definition def:irrt-reduction (Rút gọn modulo p)
Cho $p$ là một số nguyên tố. Với $f = a_n x^n + \dots + a_1 x + a_0$ trong $\mathbb{Z}[x]$, **rút gọn modulo $p$** của $f$ là đa thức
$$ \overline{f} = \overline{a_n} x^n + \dots + \overline{a_1} x + \overline{a_0} \quad \text{trong } \mathbb{F}_p[x] , $$
trong đó $\overline{a}$ là lớp của số nguyên $a$ modulo $p$.
:::

::: lean def:irrt-reduction
:::

Tổng và tích của hai đa thức được tính từ tổng và tích các hệ số của chúng. Ánh xạ $a \mapsto \overline{a}$ từ $\mathbb{Z}$ vào $\mathbb{F}_p$ là một đồng cấu vành, nên
$$ \overline{f + g} = \overline{f} + \overline{g} , \qquad \overline{fg} = \overline{f} \, \overline{g} , \qquad \overline{1} = 1 . $$
Vậy $f \mapsto \overline{f}$ là một đồng cấu vành từ $\mathbb{Z}[x]$ lên $\mathbb{F}_p[x]$. Hạt nhân của nó là iđêan $p\mathbb{Z}[x]$ gồm các đa thức có mọi hệ số chia hết cho $p$. Bậc chỉ có thể giảm: $\deg \overline{f} \leq \deg f$, với dấu bằng đúng khi $p$ không chia hết hệ số cao nhất $a_n$.

Chẳng hạn, $f = 3x^3 + 5x^2 - x + 4$ có $\overline{f} = x^3 + x^2 + x$ modulo 2 và $\overline{f} = 2x^2 + 2x + 1$ modulo 3. Phép rút gọn thứ nhất giữ nguyên bậc, còn phép thứ hai làm mất bậc.

## Phép kiểm tra

::: theorem thm:irrt-mod-p (Bất khả quy modulo p)
Cho $f \in \mathbb{Z}[x]$ là đa thức nguyên bản bậc $n \geq 1$, và cho $p$ là một số nguyên tố không chia hết hệ số cao nhất của $f$. Nếu $\overline{f}$ bất khả quy trong $\mathbb{F}_p[x]$, thì $f$ bất khả quy trong $\mathbb{Z}[x]$ và trong $\mathbb{Q}[x]$.
:::

::: proof
Giả sử $f = gh$ trong $\mathbb{Z}[x]$, trong đó cả $g$ lẫn $h$ đều không là phần tử khả nghịch. Nếu $g$ là một hằng số $c$, thì $c$ chia hết mọi hệ số của $f$, nên $c = \pm 1$ vì $f$ nguyên bản, và $g$ là phần tử khả nghịch. Vậy $\deg g \geq 1$, và tương tự $\deg h \geq 1$.

Hệ số cao nhất $a_n$ của $f$ là tích các hệ số cao nhất của $g$ và $h$. Vì $p \nmid a_n$, số nguyên tố $p$ không chia hết hệ số nào trong hai hệ số đó. Vậy $\deg \overline{g} = \deg g \geq 1$ và $\deg \overline{h} = \deg h \geq 1$. Phép rút gọn là một đồng cấu, nên $\overline{f} = \overline{g} \, \overline{h}$ là tích của hai đa thức có bậc nhỏ hơn. Điều này mâu thuẫn với tính bất khả quy của $\overline{f}$. Vậy $f$ bất khả quy trong $\mathbb{Z}[x]$, và theo @prop:pring-irreducible-over-fraction-field nó cũng bất khả quy trong $\mathbb{Q}[x]$.
:::

::: lean thm:irrt-mod-p
:::

Giả thiết về hệ số cao nhất là cần thiết.

::: pitfall pit:irrt-leading-coefficient (Bậc phải được giữ nguyên)
Đa thức $f = 2x^2 + 3x + 1 = (2x + 1)(x + 1)$ nguyên bản và khả quy. Modulo 2 nó trở thành $\overline{f} = x + 1$, một đa thức bất khả quy. Không có mâu thuẫn với @thm:irrt-mod-p, vì $2$ chia hết hệ số cao nhất: nhân tử $2x + 1$ đã trở thành phần tử khả nghịch $1$. Khi bậc giảm, một nhân tử có thể biến thành một phần tử khả nghịch, và phép kiểm tra không cho biết gì.
:::

Chiều ngược lại của định lý là sai. Đa thức $x^2 + 1$ bất khả quy trên $\mathbb{Q}$, nhưng modulo 2 nó bằng $(x + 1)^2$, và modulo 5 nó bằng $(x - 2)(x + 2)$. Một đa thức có thể khả quy modulo một số số nguyên tố và bất khả quy modulo các số nguyên tố khác. @sec:irrt-x4-plus-1 đưa ra một đa thức khả quy modulo mọi số nguyên tố, dù nó bất khả quy trên $\mathbb{Q}$.

::: example ex:irrt-mod-3 (Một đa thức bậc năm modulo 3)
Cho $f = x^5 - x - 1$. Nó là đa thức monic, nên mọi số nguyên tố giữ nguyên bậc của nó. Modulo 2 nó bằng $x^5 + x + 1 = (x^2 + x + 1)(x^3 + x^2 + 1)$, nên số nguyên tố 2 không giúp được gì. Modulo 3 nó bằng $x^5 + 2x + 2$, đa thức này không có nghiệm trong $\mathbb{F}_3$ và không có nhân tử bất khả quy bậc 2 nào. Phép kiểm tra của tiểu mục sau kiểm tra điều này, và @alg:irrt-finite-field làm điều đó bằng một phép tìm kiếm. Vậy $\overline{f}$ bất khả quy trên $\mathbb{F}_3$, và $f$ bất khả quy trên $\mathbb{Q}$.
:::

## Kiểm tra tính bất khả quy trên trường có p phần tử

Định lý cần một phép kiểm tra tính bất khả quy trên $\mathbb{F}_p$. Phép kiểm tra đơn giản nhất là chia thử. Nếu $f = gh$ với $\deg g \leq \deg h$, thì $\deg g \leq n/2$. Ta cũng có thể lấy $g$ monic, sau khi chuyển hệ số cao nhất của nó vào $h$. Vậy chỉ cần thử các đa thức monic có bậc không quá $n/2$.

::: algorithm alg:irrt-finite-field (Tính bất khả quy trên $\mathbb{F}_p$ bằng phép chia thử)
1. đặt $n = \deg f$
2. với $d = 1, 2, \dots, \lfloor n/2 \rfloor$
3. | với mỗi $g$ monic bậc $d$ trên $\mathbb{F}_p$
4. | | nếu $g$ chia hết $f$, trả về “khả quy”
5. trả về “bất khả quy”
:::

Gói `irreducible` liệt kê các đa thức monic bậc $d$ bằng hàm `Monics`, và nó thực hiện phép chia bằng hàm `Mod` của gói `fpoly` ở Chương 2.

```go file=examples/A4/irreducible/irreducible.go region=trial
// IsIrreducibleFp reports whether f of degree n >= 1 is irreducible over
// F_p, by trial division: f is reducible exactly when some monic g with
// 1 <= deg g <= n/2 divides f, since a factorization f = gh has a factor of
// degree at most n/2.
func IsIrreducibleFp(f fpoly.Poly) bool {
    n := f.Deg()
    if n < 1 {
        return false
    }
    for d := 1; 2*d <= n; d++ {
        for _, g := range Monics(f.P, d) {
            if f.Mod(g).IsZero() {
                return false
            }
        }
    }
    return true
}
```

Có $p^d$ đa thức monic bậc $d$, nên trong trường hợp xấu nhất phép tìm kiếm thực hiện khoảng $p^{n/2}$ phép chia. Với các số nguyên tố và bậc nhỏ của chương này, điều đó là nhanh. @sec:irrt-factoring mô tả các phương pháp có chi phí chỉ tăng như một lũy thừa của $n$ và $\log p$.

## Bậc của các nhân tử

Ngay cả khi $\overline{f}$ khả quy, phân tích của nó vẫn cho ta biết điều gì đó. Một nhân tử của $f$ trên $\mathbb{Z}$ rút gọn thành một nhân tử của $\overline{f}$ cùng bậc, và phân tích của $\overline{f}$ là duy nhất. Vậy các bậc modulo $p$ giới hạn các bậc trên $\mathbb{Z}$.

::: proposition prop:irrt-mod-p-degrees (Bậc của các nhân tử modulo p)
Cho $f \in \mathbb{Z}[x]$ là đa thức nguyên bản bậc $n$, và cho $p$ là một số nguyên tố không chia hết hệ số cao nhất của $f$. Cho $\overline{f} = c\, g_1 g_2 \cdots g_r$, với $c \in \mathbb{F}_p$ và các $g_i$ monic bất khả quy có bậc $d_1, \dots, d_r$. Nếu $f$ có một nhân tử bậc $k$ trong $\mathbb{Z}[x]$, thì $k$ là tổng của một số số trong các số $d_1, \dots, d_r$.
:::

::: proof
Cho $f = gh$ với $\deg g = k$. Như trong chứng minh của @thm:irrt-mod-p, số nguyên tố $p$ không chia hết hệ số cao nhất nào, nên $\deg \overline{g} = k$ và $\overline{g}$ chia hết $\overline{f}$. Viết $\overline{g}$ thành một hằng số nhân với một tích các đa thức monic bất khả quy. Mỗi đa thức đó chia hết $\overline{f}$, nên theo tính phân tích duy nhất trong $\mathbb{F}_p[x]$ (@prop:minp-unique-factorization) các nhân tử của $\overline{g}$ là một số trong các $g_i$, mỗi cái được dùng không nhiều lần hơn trong $\overline{f}$. Vậy $k = \deg \overline{g}$ là tổng các bậc của chúng.
:::

Vậy mỗi số nguyên tố cho một tập các bậc có thể có của một nhân tử, và một nhân tử trên $\mathbb{Z}$ phải có bậc nằm trong tất cả các tập này. Khi các tập không có bậc chung $k$ nào với $1 \leq k \leq n - 1$, đa thức $f$ bất khả quy. Hàm `FactorDegrees` của gói trả về danh sách $d_1, \dots, d_r$ theo thứ tự tăng dần.

::: example ex:irrt-degree-patterns (Kết hợp hai số nguyên tố)
Lấy lại $f = x^5 - x - 1$. Modulo 2 bậc của các nhân tử là $2, 3$, nên một nhân tử của $f$ trên $\mathbb{Z}$ có bậc $2$ hoặc $3$. Modulo 23 bậc của các nhân tử là $1, 4$, nên một nhân tử có bậc $1$ hoặc $4$. Không bậc nào nằm trong cả hai tập, nên $f$ bất khả quy. Riêng từng số nguyên tố không chứng minh được điều này. @fig:irrt-mod-p-degrees cho thấy các bậc modulo mọi số nguyên tố nhỏ hơn 50.
:::

::: figure fig:irrt-mod-p-degrees {fig=a4-irrt-mod-p-degrees width=0.95}
Bậc của các nhân tử bất khả quy của $x^5 - x - 1$ modulo mỗi số nguyên tố $p < 50$. Mỗi hàng là một số nguyên tố, và mỗi thanh là một nhân tử, có độ dài bằng bậc của nó. Có bốn mẫu xuất hiện dưới 50: $5$; $2, 3$; $1, 4$; và $1, 1, 3$. Mỗi hàng có một thanh tự nó chứng minh tính bất khả quy, và các hàng $2, 3$ và $1, 4$ cùng nhau chứng minh điều đó.
:::

Các mẫu trong hình không ngẫu nhiên. Với một đa thức monic $f$ bậc $n$ mà các rút gọn không có nhân tử lặp, mẫu modulo $p$ là kiểu chu trình của một hoán vị của $n$ nghiệm phức của $f$. A5 giải thích điều này bằng nhóm Galois của $f$. Một định lý của Frobenius nói rằng mỗi kiểu chu trình trong nhóm xuất hiện với một tỉ lệ dương các số nguyên tố.

::: check chk:irrt-mod-p
1. Rút gọn $f = 6x^3 + 4x^2 - 3x + 9$ modulo 2, 3 và 5. Với số nguyên tố nào trong các số này thì $\deg \overline{f} = \deg f$?
2. Dùng @thm:irrt-mod-p để chỉ ra rằng $x^3 + 3x^2 + 4x + 7$ bất khả quy trên $\mathbb{Q}$, bằng cách rút gọn modulo 2.
3. Một đa thức nguyên bản $f$ bậc 6 có bậc các nhân tử là $3, 3$ modulo một số nguyên tố và $1, 5$ modulo một số nguyên tố khác. $f$ có bất khả quy không?
4. Vì sao ta không thể dùng $p = 2$ trong @thm:irrt-mod-p cho $f = 2x^3 + x + 1$?
:::
