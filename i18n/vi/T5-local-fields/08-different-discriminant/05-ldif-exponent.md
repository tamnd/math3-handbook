---
title: "Những số mũ nào có thể xảy ra?"
source: content/T5-local-fields/08-different-discriminant/05-ldif-exponent.md
source_hash: "2bf6bee4"
translator: agent
reviewed_by: ""
---

Từ đây ta giả sử $\ell/k$ tách được. Khi đã cho $e$, số mũ $d(L/K)$ không thể tùy ý. Ta bắt đầu với trường hợp phân nhánh hoàn toàn, khi có thể đọc được mọi thứ từ các hệ số của một đa thức.

::: proposition prop:ldif-eisenstein (Số mũ từ một đa thức Eisenstein) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $L/K$ là một mở rộng tách được, phân nhánh hoàn toàn, có bậc $n$, và gọi $g(x) = \sum_{i = 0}^n a_ix^i$ là đa thức tối tiểu của một phần tử đơn trị hóa $\Pi$, với $a_n = 1$. Khi đó
$$ d(L/K) = \min_{1 \leq i \leq n} v_L(ia_i\Pi^{i - 1}) = \min_{1 \leq i \leq n} \bigl( n\,v_K(ia_i) + i - 1 \bigr) . $$ {#eq:ldif-eisenstein}
:::

::: proof
Theo @thm:lunr-eisenstein, $\mathcal{O}_L = \mathcal{O}_K[\Pi]$. Do đó $d(L/K)$ là định giá của $g'(\Pi) = \sum_i ia_i\Pi^{i - 1}$, theo @prop:ldif-derivative. Số $ia_i$ nằm trong $K$, và định giá $v_L$ của nó là một bội của $n$ hoặc $\infty$. Do đó định giá của các hạng tử khác $0$ thuộc các lớp khác nhau modulo $n$, và định giá nhỏ nhất là định giá của tổng.
:::

Vậy số $d(L)$ của @lem:lunr-discriminant, có mặt trong công thức khối lượng Serre, chính là số mũ của iđêan sai phân.

::: theorem thm:ldif-exponent (Các cận cho số mũ) {lean="none: thư viện này chỉ có một cận dưới cho số mũ"}
Cho $L/K$ là một mở rộng hữu hạn tách được có mở rộng thặng dư tách được.

1. Nếu $L/K$ phân nhánh hiền thì $d(L/K) = e - 1$.
2. Nếu $L/K$ phân nhánh hoang dã thì
$$ e \leq d(L/K) \leq e - 1 + v_L(e) . $$ {#eq:ldif-bounds}
:::

::: proof
Gọi $L_0$ là mở rộng không phân nhánh lớn nhất của $K$ trong $L$ (@cor:lunr-inertia-field). Theo @thm:ldif-unramified, $d(L_0/K) = 0$. Do đó $d(L/K) = d(L/L_0)$ theo quy tắc cho tháp mở rộng. Bây giờ $L/L_0$ phân nhánh hoàn toàn và có bậc $e$, nên ta áp dụng @prop:ldif-eisenstein cho nó với $n = e$.

Hạng tử ứng với $i = n$ là $v_L(e) + e - 1$. Vậy số này là một cận trên trong mọi trường hợp. Khi $i < n$, hệ số $a_i$ chia hết cho phần tử đơn trị hóa của $L_0$. Do đó hạng tử ứng với $i$ ít nhất là $n + i - 1 \geq e$.

Nếu $L/K$ phân nhánh hiền thì $v_L(e) = 0$, và hạng tử ứng với $i = n$ là $e - 1$. Đây là hạng tử nhỏ nhất. Nếu $L/K$ phân nhánh hoang dã thì đặc số thặng dư là ước của $e$. Do đó $v_L(e) \geq e$, và mọi hạng tử đều ít nhất là $e$.
:::

Phần 1 là định lý của T2 về số mũ $e - 1$ (@thm:ramk-different-exponent) với một chứng minh ngắn hơn. Điều mới là cận trên. Khi $K$ là một mở rộng hữu hạn của $\mathbb{Q}_p$, đây là một số hữu hạn chỉ phụ thuộc vào $K$ và $e$. Với một iđêan nguyên tố phân nhánh hoang dã, T2 chỉ có cận $d \geq e$.

::: example ex:ldif-exponents (Các bậc nhỏ trên $\mathbb{Q}_2$ và $\mathbb{Q}_3$)
Cho $L/\mathbb{Q}_p$ là một mở rộng phân nhánh hoàn toàn bậc $n$. Ta xét mọi đa thức Eisenstein bằng @eq:ldif-eisenstein.

*$p = 2$, $n = 2$.* Các hạng tử là $2v(a_1) \geq 2$ và $2 + 1 = 3$. Do đó $d$ bằng $2$ hoặc $3$.

*$p = 2$, $n = 4$.* Các hạng tử là $4v(a_1)$, rồi $4v(a_2) + 5$ vì có mặt $2a_2$, rồi $4v(a_3) + 2$, và $8 + 3 = 11$. Các hệ số có định giá ít nhất là $1$. Do đó các hạng tử này ít nhất là $4$, $9$ và $6$, và tăng theo bước $4$. Giá trị nhỏ nhất có thể là $4, 6, 8, 9, 10$ hoặc $11$. Các số $5$ và $7$ không xuất hiện.

*$p = 3$, $n = 3$.* Các hạng tử là $3v(a_1)$, $3v(a_2) + 1$ và $3 + 2 = 5$. Do đó $d$ bằng $3$, $4$ hoặc $5$.

Trong các trường hợp còn lại với $n \leq 4$, mở rộng phân nhánh hiền, và $d = n - 1$. @fig:ldif-exponents gồm tất cả các trường hợp.
:::

::: figure fig:ldif-exponents {fig=t5-ldif-exponents width=0.95}
Các số mũ $d$ của các mở rộng phân nhánh hoàn toàn của $\mathbb{Q}_2$ và $\mathbb{Q}_3$ có bậc $2$, $3$ và $4$. Mỗi chấm đặc ứng với một số mũ có xuất hiện. Trong các trường hợp hoang dã, dải màu đi từ $e$ đến $e - 1 + v_L(e)$. Các chấm rỗng ứng với các số nằm trong dải nhưng không xuất hiện.
:::

Nếu $n$ không chia hết cho đặc số của $K$ thì cận trên đạt được: đa thức $x^n - \pi$ chỉ có hạng tử ứng với $i = n$. Cận dưới $e$ đạt được khi và chỉ khi $v_K(a_1) = 1$ với một đa thức Eisenstein nào đó. Ore đã xác định những số nào nằm giữa hai cận có thể xuất hiện [@ore1926], và phần ghi chú của chương này nêu điều kiện của ông.

::: example ex:ldif-characteristic-p (Không có cận khi đặc số bằng $p$)
Xét $K = \mathbb{F}_p((t))$ và $L = K(y)$ với $y^p - y = t^{-m}$, trong đó $m \geq 1$ nguyên tố cùng nhau với $p$. Theo @exr:lrmg-artin-schreier, $L/K$ phân nhánh hoàn toàn, có bậc $p$ và có điểm nhảy duy nhất $m$. Do đó công thức Hilbert cho
$$ d(L/K) = (p - 1)(m + 1) . $$
Số này không bị chặn. Cận trên của định lý không nói gì ở đây: khi đặc số bằng $p$, ta có $v_L(p) = v_L(0) = \infty$. Việc thiếu cận này là một lý do khiến $K$ có vô số mở rộng bậc $p$, trong khi $\mathbb{Q}_p$ chỉ có hữu hạn (@thm:lunr-finitely-many).
:::

::: algorithm alg:ldif-exponent (Số mũ của iđêan sai phân)
Đầu vào: một số nguyên tố $p$ và một đa thức Eisenstein $g(x) = \sum_i a_ix^i$ trên $\mathbb{Z}_p$ có bậc $n$. Đầu ra: số mũ $d(L/\mathbb{Q}_p)$ của trường $L$ sinh bởi một nghiệm.

1. Với mỗi $i = 1, \dots, n$ mà $a_i \neq 0$, tính $n\,v_p(ia_i) + i - 1$.
2. Trả về số nhỏ nhất trong các số này.
:::

```go file=examples/T5/different/different.go region=exponent
// Exponent returns the exponent of the different for the field of a root of
// the Eisenstein polynomial a[0] + a[1]x + ... + a[n]x^n over Z_p.
func Exponent(p int64, a []int64) int {
    n := len(a) - 1
    d := n*val(int64(n), p) + n - 1 // the term with i = n
    for i := 1; i < n; i++ {
        if a[i] != 0 {
            d = min(d, n*val(int64(i)*a[i], p)+i-1)
        }
    }
    return d
}
```

Không cần biết chính xác các hệ số. Hệ số $a_i$ chỉ có ảnh hưởng khi $n\,v_p(ia_i) + i - 1$ nhỏ hơn cận trên trong @eq:ldif-bounds. Do đó chỉ cần biết các $a_i$ modulo $p^r$ với một số $r$ chỉ phụ thuộc vào $n$ và $p$.

::: check chk:ldif-exponent
1. Tìm $d(L/\mathbb{Q}_2)$ cho các trường sinh bởi một nghiệm của $x^4 + 2x + 2$, của $x^4 + 2x^3 + 2$ và của $x^4 - 2$.
2. Những số mũ nào có thể xảy ra với một mở rộng phân nhánh hoàn toàn bậc $6$ của $\mathbb{Q}_3$?
3. Giả sử $L/\mathbb{Q}_2$ có $e = 2$ và $f = 3$. Biệt thức có thể là những lũy thừa nào của $2$?
:::
