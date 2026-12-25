---
title: "Số nguyên có độ lớn bị chặn"
source: content/T2-algebraic-number-theory/01-number-fields/06-nfld-house.md
source_hash: "bec80752"
translator: agent
reviewed_by: ""
---

Một số nguyên hữu tỉ có một độ lớn, là giá trị tuyệt đối của nó, và chỉ có hữu hạn số nguyên có độ lớn không quá $B$. Với các số nguyên của một trường số, một giá trị tuyệt đối là không đủ, vì $\sqrt 2 - 1$ có những lũy thừa nhỏ tùy ý. Ta đo một số nguyên bằng mọi liên hợp của nó.

::: definition def:nfld-house (Nhà)
Cho $\alpha$ là một phần tử của một trường số, với các liên hợp $\alpha_1, \dots, \alpha_d$ trong $\mathbb{C}$. Ta định nghĩa **nhà của số nguyên đại số** $\alpha$, và của mọi số đại số, là
$$ \operatorname{house}(\alpha) = \max_{1 \leq i \leq d} \lvert \alpha_i \rvert . $$ {#eq:nfld-house}
:::

::: lean def:nfld-house
:::

Nhiều cuốn sách vẽ nhà như một mái nhỏ trên chữ $\alpha$, và tên gọi đến từ đó. Nếu $\alpha$ nằm trong một trường số $K$ bậc $n$, thì @prop:nfld-embeddings cho thấy
$$ \operatorname{house}(\alpha) = \max_{1 \leq i \leq n} \lvert \sigma_i(\alpha) \rvert . $$ {#eq:nfld-house-embeddings}
Vế phải dường như phụ thuộc vào $K$, nhưng vế trái thì không. Chẳng hạn, $\operatorname{house}(\sqrt 2 - 1) = 1 + \sqrt 2$ trong $\mathbb{Q}(\sqrt 2)$ và trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$.

::: proposition prop:nfld-house (Các quy tắc cho nhà)
Cho $\alpha$ và $\beta$ là các phần tử của một trường số $K$.

1. $\operatorname{house}(\alpha + \beta) \leq \operatorname{house}(\alpha) + \operatorname{house}(\beta)$, và $\operatorname{house}(\alpha\beta) \leq \operatorname{house}(\alpha)\operatorname{house}(\beta)$.
2. $\operatorname{house}(\alpha^k) = \operatorname{house}(\alpha)^k$ với $k \geq 1$.
3. Nếu $\alpha$ là một số nguyên đại số khác không, thì $\operatorname{house}(\alpha) \geq 1$.
:::

::: proof
Các phần 1 và 2 đúng với mỗi $\lvert \sigma_i(\cdot) \rvert$, và ta lấy giá trị lớn nhất trong @eq:nfld-house-embeddings. Với phần 3, tích các liên hợp của $\alpha$ là $\pm m_\alpha(0)$. Đây là một số nguyên hữu tỉ theo @prop:nfld-minimal-polynomial, và nó khác $0$, vì $m_\alpha$ bất khả quy và $\alpha \neq 0$. Vậy tích có giá trị tuyệt đối ít nhất là $1$, và một trong các nhân tử của nó cũng vậy.
:::

::: lean prop:nfld-house
:::

## Hữu hạn số nguyên

::: theorem thm:nfld-bounded (Số nguyên có các liên hợp bị chặn) {lean="none: thư viện này chỉ có phát biểu cho các số nguyên của một trường số, không có cho mọi số nguyên đại số có bậc bị chặn"}
Cho $n \geq 1$ là một số nguyên và $B \geq 0$ là một số thực. Chỉ có hữu hạn số nguyên đại số có bậc không quá $n$ mà mọi liên hợp đều có giá trị tuyệt đối không quá $B$.
:::

::: proof
Cho $\alpha$ là một số nguyên như vậy, có bậc $d \leq n$, với các liên hợp $\alpha_1, \dots, \alpha_d$. Đa thức tối tiểu của nó là
$$ m_\alpha(x) = \prod_{i=1}^{d} (x - \alpha_i) = x^d + a_1x^{d-1} + \dots + a_d , $$
trong đó $(-1)^ka_k$ là tổng của mọi tích của $k$ số $\alpha_i$ với các chỉ số khác nhau. Có $\binom{d}{k}$ tích như vậy, và mỗi tích có giá trị tuyệt đối không quá $B^k$, nên
$$ \lvert a_k \rvert \leq \binom{d}{k}B^k \qquad (1 \leq k \leq d) . $$ {#eq:nfld-coefficient-bound}
Các $a_k$ là các số nguyên hữu tỉ theo @prop:nfld-minimal-polynomial. Vậy có hữu hạn cách chọn cho mỗi $a_k$, và hữu hạn đa thức $m_\alpha$ có bậc không quá $n$. Mỗi đa thức có không quá $n$ nghiệm.
:::

Mọi giả thiết đều cần thiết. Các số $\sqrt[k]{2}$ đều có nhà không quá $2$, nhưng bậc của chúng tăng. Và cận phải đúng cho mọi liên hợp: các lũy thừa của $\sqrt 2 - 1$ là vô hạn số nguyên bậc $2$ trong khoảng $(0, 1)$. Số $\alpha$ cũng phải là một số nguyên, vì có vô hạn số hữu tỉ giữa $0$ và $1$.

Chứng minh là một thuật toán, nếu ta có thể quyết định các nghiệm của một đa thức có nằm trong một hình tròn hay không. Một phép tính các nghiệm với sai số làm tròn thất bại khi một nghiệm nằm trên đường tròn. Phép thử sau đây chỉ dùng các số hữu tỉ.

::: proposition prop:nfld-disc-test (Một phép thử chính xác cho một hình tròn) {lean="none: chứng minh đếm chính xác các nghiệm trong một hình tròn của đa thức có nghiệm là tích của các cặp nghiệm, và Mathlib không có các kết thức kiểu này và không có phép đếm nghiệm theo cách của Sturm"}
Cho $f \in \mathbb{Q}[x]$ là monic với các nghiệm phức $\alpha_1, \dots, \alpha_d$, kể cả bội, và cho $B \geq 0$. Đặt
$$ P(y) = \prod_{i=1}^{d}\prod_{j=1}^{d} (y - \alpha_i\alpha_j) . $$ {#eq:nfld-products}
Mọi $\alpha_i$ thỏa mãn $\lvert \alpha_i \rvert \leq B$ khi và chỉ khi mọi hệ số của $P(y + B^2)$ đều ít nhất là $0$.
:::

::: proof
Tập các nghiệm của $f$ đóng đối với liên hợp phức, nên tập các nghiệm của $P$ cũng vậy, và $P$ có hệ số thực. Gọi $h$ là giá trị lớn nhất của các $\lvert \alpha_i \rvert$. Mọi nghiệm của $P$ có giá trị tuyệt đối không quá $h^2$. Nếu $\lvert \alpha_i \rvert = h$, thì $\overline{\alpha_i}$ cũng là một nghiệm của $f$, nên $h^2 = \alpha_i\overline{\alpha_i}$ là một nghiệm của $P$.

Cho $h \leq B$. Một nghiệm thực $\rho$ của $P$ cho nhân tử $y + (B^2 - \rho)$ của $P(y + B^2)$. Một cặp $\rho, \overline{\rho}$ cho nhân tử
$$ y^2 + 2(B^2 - \operatorname{Re}\rho)y + \lvert B^2 - \rho \rvert^2 . $$
Vì $\lvert \rho \rvert \leq B^2$, mọi hệ số này đều ít nhất là $0$, và các hệ số của tích cũng vậy.

Cho $h > B$. Khi đó $h^2 - B^2$ là một nghiệm dương của $P(y + B^2)$. Đa thức này là monic, và một đa thức monic với các hệ số ít nhất là $0$ có giá trị dương tại các số dương. Vậy có một hệ số âm.
:::

Các hệ số của $P$ đến từ các hệ số của $f$ mà không cần các nghiệm. Nếu $s_k = \sum_i \alpha_i^k$, thì tổng lũy thừa thứ $k$ của $d^2$ tích $\alpha_i\alpha_j$ là $s_k^2$. Các [[newton-identities|hằng đẳng thức Newton]] (A5, @prop:splf-newton-identities) dẫn từ các hệ số của $f$ đến các $s_k$, và từ các số $s_k^2$ trở lại các hệ số của $P$.

::: algorithm alg:nfld-bounded (Mọi số nguyên có bậc không quá $n$ và nhà không quá $B$) {lean="none: thuật toán giữ một đa thức nhờ phép thử chính xác cho một hình tròn, mà chứng minh của phép thử cần một phép đếm nghiệm mà Mathlib không có"}
Đầu vào: $n \geq 1$ và một số hữu tỉ $B \geq 0$.

1. với $d = 1, \dots, n$, liệt kê mọi đa thức monic $f = x^d + a_1x^{d-1} + \dots + a_d$ trong $\mathbb{Z}[x]$ với $\lvert a_k \rvert \leq \binom{d}{k}B^k$ với mọi $k$
2. giữ $f$ nếu mọi nghiệm của nó thỏa mãn $\lvert \alpha_i \rvert \leq B$, bằng phép thử của @prop:nfld-disc-test
3. bỏ mỗi $f$ là tích của hai đa thức đã giữ có bậc nhỏ hơn
4. trả về các nghiệm của những đa thức còn lại
:::

Bước 3 để lại các đa thức bất khả quy. Nếu $f \in \mathbb{Z}[x]$ là monic và khả quy trên $\mathbb{Q}$, thì nó là một tích của các đa thức monic trong $\mathbb{Z}[x]$ có bậc nhỏ hơn, theo bổ đề Gauss (A4, @thm:pring-gauss-lemma). Các nghiệm của chúng là nghiệm của $f$, nên bước 2 đã giữ chúng. Chương trình thực hiện bước 2 như sau.

```go file=examples/T2/nfld/nfld.go region=indisc
// InDisc reports whether all complex roots of the monic polynomial f lie in
// the disc |z| <= b, for a rational b >= 0. The test is exact.
func InDisc(f Poly, b *big.Rat) bool {
    n := len(f) - 1
    s := powerSums(f, n*n)
    for _, v := range s {
        v.Mul(v, v) // the power sums of the n^2 products of two roots
    }
    p := fromPowerSums(s)
    for _, c := range p.shift(new(big.Rat).Mul(b, b)) {
        if c.Sign() < 0 {
            return false
        }
    }
    return true
}
```

::: example ex:nfld-degree-two (Bậc 2 và nhà không quá 2)
Với $d = 2$ và $B = 2$ các cận là $\lvert a_1 \rvert \leq 4$ và $\lvert a_2 \rvert \leq 4$, nên có $81$ đa thức phải thử. Thuật toán để lại $26$ đa thức bất khả quy với $52$ nghiệm. Bốn đa thức $x^2 - 2$, $x^2 - 3$ và $x^2 \pm x - 1$ có nghiệm thực, tất cả là $8$ nghiệm. $44$ số còn lại không thực và tạo thành hoa văn của @fig:nfld-house. Ở bậc $1$ có năm số nguyên $0, \pm 1, \pm 2$.
:::

::: figure fig:nfld-house {fig=t2-nfld-house width=0.75}
$52$ số nguyên đại số bậc $2$ mà mọi liên hợp đều nằm trong hình tròn đóng bán kính $2$. Sáu số trên đường tròn đơn vị, được vẽ rỗng, là các căn của đơn vị.
:::

## Độ lớn nhỏ nhất

Với $B = 1$ các cận cho $d = 2$ là $\lvert a_1 \rvert \leq 2$ và $\lvert a_2 \rvert \leq 1$. Trong $15$ đa thức, còn lại ba: $x^2 + 1$, $x^2 + x + 1$ và $x^2 - x + 1$. Các nghiệm của chúng là các căn của đơn vị có cấp $4$, $3$ và $6$. Không có số nguyên bậc $2$ nào khác có nhà bằng $1$. Kronecker đã chứng minh rằng đây là quy luật ở mọi bậc [@kronecker1857]. Ta gọi kết quả này là **định lý Kronecker về các liên hợp**.

::: theorem thm:nfld-kronecker (Kronecker)
Cho $\alpha \neq 0$ là một số nguyên đại số mà mọi liên hợp đều có giá trị tuyệt đối không quá $1$. Khi đó $\alpha$ là một căn của đơn vị.
:::

::: proof
Cho $K = \mathbb{Q}(\alpha)$, có bậc $n$. Các lũy thừa $\alpha, \alpha^2, \alpha^3, \dots$ là các số nguyên của $K$, nên bậc của chúng không quá $n$. Theo @prop:nfld-house, $\operatorname{house}(\alpha^k) = \operatorname{house}(\alpha)^k \leq 1$. Theo @thm:nfld-bounded với $B = 1$ có hữu hạn số nguyên như vậy. Vậy có hai lũy thừa bằng nhau, chẳng hạn $\alpha^k = \alpha^l$ với $k < l$. Vì $\alpha \neq 0$, ta được $\alpha^{l-k} = 1$.
:::

::: lean thm:nfld-kronecker
:::

Chứng minh dùng cả hai tính chất của nhà: một lũy thừa của $\alpha$ có độ lớn là lũy thừa của độ lớn của nó, và có ít số nguyên nhỏ. Ngược lại, một căn của đơn vị có nhà bằng $1$, vì mỗi liên hợp lại là một căn của đơn vị. Vậy các số nguyên có nhà bằng $1$ là các căn của đơn vị, và mọi số nguyên khác không còn lại có nhà lớn hơn $1$. Nhà đó có thể gần $1$ đến mức nào? @exr:nfld-smallest-house theo đuổi câu hỏi này.

::: pitfall pit:nfld-kronecker (Một liên hợp là không đủ)
Giả thiết đòi hỏi mọi liên hợp của một số nguyên đại số.

1. Số $(3 + 4i)/5$ và liên hợp của nó có giá trị tuyệt đối $1$. Nhưng đa thức tối tiểu là $x^2 - \tfrac65x + 1$, nên số này không phải là một số nguyên, và nó không phải là một căn của đơn vị.
2. Đa thức $x^4 - 2x^3 + x^2 - 2x + 1$ bất khả quy, và nó có hai nghiệm trên đường tròn đơn vị. Chúng là các số nguyên có giá trị tuyệt đối $1$, nhưng không phải là căn của đơn vị, vì một liên hợp thứ ba là số thực và xấp xỉ $1.883$.
:::

Để kiểm tra ví dụ thứ hai, hãy chia cho $x^2$ và đặt $y = x + 1/x$. Phương trình trở thành $y^2 - 2y - 1 = 0$, nên $y = 1 \pm \sqrt 2$. Với $y = 1 - \sqrt 2$, nằm giữa $-2$ và $2$, hai nghiệm $x$ nằm trên đường tròn đơn vị. Với $y = 1 + \sqrt 2 > 2$ chúng là số thực, và một nghiệm lớn hơn $1$. Các số $\pm 1$ không phải là nghiệm, nên không có nhân tử tuyến tính trên $\mathbb{Q}$. Một nhân tử bậc hai có các nghiệm là cặp phức hoặc hai số thực đó, nhưng các tổng $1 - \sqrt 2$ và $1 + \sqrt 2$ không hữu tỉ.

::: check chk:nfld-house
1. Nhà của $(1 + \sqrt 5)/2$ là gì, và nhà của nghịch đảo của nó là gì?
2. @alg:nfld-bounded liệt kê những đa thức nào với $n = 1$ và $B = 3/2$, và nó trả về những số nào?
3. Số $\alpha = (1 + \sqrt{-15})/4$ và liên hợp của nó có giá trị tuyệt đối $1$. $\alpha$ có phải là một căn của đơn vị không?
:::
