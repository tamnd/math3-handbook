---
title: "Có bao nhiêu trường?"
source: content/T5-local-fields/08-different-discriminant/08-ldif-finite.md
source_hash: "a26f0f1e"
translator: agent
reviewed_by: ""
---

Với mỗi số nguyên tố $p$ và mỗi bậc $n$, chỉ có hữu hạn mở rộng của $\mathbb{Q}_p$ có bậc $n$ (@thm:lunr-finitely-many). Với $\mathbb{Q}$, điều này sai: có vô số trường bậc hai. Nhưng nếu ta cố định các số nguyên tố được phép phân nhánh thì từ cận địa phương của iđêan sai phân, ta được một cận của biệt thức.

::: theorem thm:ldif-finite (Các trường có các số nguyên tố phân nhánh cho trước) {lean="none: Mathlib có tính hữu hạn của các trường số với biệt thức bị chặn, nhưng không có chặn từ các số nguyên tố phân nhánh"}
Cho $S$ là một tập hữu hạn các số nguyên tố và $n \geq 1$. Với mọi trường số $E$ bậc $n$ không phân nhánh bên ngoài $S$, ta có
$$ \lvert d_E \rvert \leq \prod_{p \in S} p^{\,n(1 + \lfloor \log_p n \rfloor) - 1} . $$ {#eq:ldif-finite}
Vậy chỉ có hữu hạn trường số $E \subset \mathbb{C}$ có bậc $n$ và không phân nhánh bên ngoài $S$.
:::

::: proof
Gọi $\mathfrak{P}$ là một iđêan nguyên tố của $E$ nằm trên $p$, với các số $e$ và $f$. Theo @thm:ldif-exponent, số mũ của nó trong iđêan sai phân không vượt quá $e - 1 + e\,v_p(e)$. Điều này đúng cả khi $\mathfrak{P}$ phân nhánh hiền. Từ $p^{v_p(e)} \leq e \leq n$, ta được $v_p(e) \leq \lfloor \log_p n \rfloor = c$. Do đó $f \cdot d \leq ef(1 + c) - f$. Tổng các số $ef$ trên mọi $\mathfrak{P} \mid p$ bằng $n$, và tổng các số $f$ ít nhất là $1$. Theo @thm:ldif-local-global, số mũ của $p$ trong $d_E$ không vượt quá $n(1 + c) - 1$. Một số nguyên tố nằm ngoài $S$ không phải là ước của $d_E$. Từ đó ta được cận đã nêu, và phần còn lại là định lý Hermite (@thm:geon-hermite).
:::

Khi $n > 1$, tập rỗng $S$ không cho trường nào (@thm:geon-ramified-prime).

::: pitfall pit:ldif-finite (Phải cố định bậc)
Nếu không có cận cho bậc thì có thể có vô số trường. Các trường $\mathbb{Q}(\zeta_{2^k})$ với $k = 2, 3, \dots$ đều không phân nhánh bên ngoài $2$. Biệt thức của chúng tăng không bị chặn, và các số $\lvert d_E \rvert^{1/n}$ cũng vậy: trong @eq:ldif-upper, điểm nhảy trên lớn nhất là $k - 1$.
:::

## Các trường ứng với hai số nguyên tố 2 và 3

Ta cụ thể hóa định lý với $S = \{2, 3\}$. Các trường bậc hai không phân nhánh bên ngoài $S$ là $\mathbb{Q}(\sqrt c)$ với $c = -1, \pm2, \pm3, \pm6$. Biệt thức của chúng là
$$ -3 , \quad -4 , \quad \pm8 , \quad 12 , \quad \pm24 . $$

Với các trường bậc ba, cận trong @eq:ldif-finite là $2^5 \cdot 3^5$. Ta có thể tìm một cận tốt hơn. Nếu $2$ phân nhánh thì hoặc $e = 3$ với $d = 2$, hoặc có một chỗ với $e = 2$ và $f = 1$, và khi đó $d \leq 3$. Do đó số mũ của $2$ không vượt quá $3$. Với $3$, cận $5$ đạt được tại $\mathbb{Q}_3(\sqrt[3]3)$. Vậy $\lvert d_E \rvert \leq 2^3 \cdot 3^5 = 1944$.

::: example ex:ldif-two-three (Chín trường bậc ba)
Theo một định lý của Hunter, có một phần tử nguyên $\alpha$ của $E$ với ba tính chất sau [@cohen1993, Định lý 6.4.2]: $\alpha \notin \mathbb{Z}$, vết của $\alpha$ bằng $0$ hoặc $1$, và tổng bình phương các giá trị tuyệt đối của các phần tử liên hợp của $\alpha$ không vượt quá $\frac13 + \frac2{\sqrt3}\sqrt{\frac{\lvert d_E \rvert}3}$. Vì $E$ có bậc $3$ nên $\alpha$ sinh ra $E$. Khi $\lvert d_E \rvert \leq 1944$, tổng này nhỏ hơn $30$. Do đó chỉ có hữu hạn khả năng cho đa thức tối tiểu của $\alpha$. Dùng @alg:ldif-discriminant, máy tính tìm $d_E$ cho tất cả các đa thức đó. Sai khác một đẳng cấu, có chín trường bậc ba không phân nhánh bên ngoài $\{2, 3\}$.

| $d_E$ | đa thức | $d_E$ | đa thức | $d_E$ | đa thức |
| --- | --- | --- | --- | --- | --- |
| $81 = 3^4$ | $x^3 - 3x - 1$ | $-243 = -3^5$ | $x^3 - 3$ | $-972 = -2^2 \cdot 3^5$ | $x^3 - 6$ |
| $-108 = -2^2 \cdot 3^3$ | $x^3 - 2$ | $-324 = -2^2 \cdot 3^4$ | $x^3 - 3x - 4$ | $-972 = -2^2 \cdot 3^5$ | $x^3 - 12$ |
| $-216 = -2^3 \cdot 3^3$ | $x^3 + 3x - 2$ | $-648 = -2^3 \cdot 3^4$ | $x^3 - 3x - 10$ | $1944 = 2^3 \cdot 3^5$ | $x^3 - 9x - 6$ |

Với tất cả các trường này, số mũ của $3$ là $3$, $4$ hoặc $5$. Do đó $3$ phân nhánh hoàn toàn trong mọi trường, và cả ba giá trị trong @ex:ldif-exponents đều xuất hiện. Không có trường bậc ba nào chỉ phân nhánh tại $2$. Hai trường với $d_E = -972$ khác nhau. Trên $\mathbb{Q}_7$, số $6 \equiv -1$ là một lập phương, còn $12 \equiv 5$ thì không. Do đó $7$ phân rã hoàn toàn trong trường thứ nhất, và là số nguyên tố quán tính trong trường thứ hai. @fig:ldif-finite xếp các trường trên một đường thẳng.
:::

::: figure fig:ldif-finite {fig=t5-ldif-finite width=0.95}
Các trường không phân nhánh bên ngoài $2$ và $3$, gồm $7$ trường bậc hai và $9$ trường bậc ba, xếp trên một đường thẳng theo $\log\lvert d_E \rvert$. Các trường có biệt thức dương nằm phía trên đường thẳng, các trường còn lại nằm phía dưới. Vạch đậm trên mỗi hàng là cận của @thm:ldif-finite, bằng $24$ với bậc $2$ và $7776$ với bậc $3$.
:::

## Tính biệt thức theo từng số nguyên tố

Với một trường bậc ba, phương pháp địa phương đủ ngắn để viết thành chương trình. Cho $h(x)$ là một đa thức bất khả quy bậc $3$ có hệ số nguyên, hệ số cao nhất 1 và biệt thức $D$. Theo @thm:nrmd-index, các số mũ của $p$ trong $D$ và trong $d_E$ hơn kém nhau một số chẵn. Do đó chỉ cần xét các số nguyên tố $p$ mà $p^2 \mid D$.

Nếu $h(x)$ có một nghiệm $c$ trong $\mathbb{Z}_p$ thì $h(x) = (x - c)q(x)$ và $D = \operatorname{disc}(q) \cdot q(c)^2$. Do đó $\mathbb{Q}_p[x]/(q) \cong \mathbb{Q}_p[x]/(x^2 - D)$, tức là đại số của $\sqrt D$, và số mũ chỉ phụ thuộc vào lớp của $D$ modulo các bình phương.

::: algorithm alg:ldif-discriminant (Biệt thức của một trường bậc ba)
Đầu vào: các hệ số của $h(x) = x^3 + bx^2 + cx + d$, bất khả quy trên $\mathbb{Q}$. Đầu ra: $d_E$ của trường $E$ sinh bởi một nghiệm.

1. Tính $D = \operatorname{disc}h$, và tìm các số nguyên tố $p$ sao cho $p^2 \mid D$. Với mỗi số đó, tính số mũ $s_p$ của $p$ trong $d_E$ bằng các bước 2 đến 5. Khi đó $d_E = D\prod_p p^{s_p - v_p(D)}$.
2. Nếu $h(x)$ không phải là một lập phương $(x - a)^3$ modulo $p$, chuyển đến bước 5. Nếu $h(x)$ là một lập phương như vậy, thay nó bằng $h(x + a)$. Bây giờ $p$ là ước của $b$, $c$ và $d$.
3. Nếu đa giác Newton của $h(x)$ có nhiều hơn một cạnh, chuyển đến bước 5. Nếu không, đặt $r = v_p(d)$. Nếu $3 \mid r$, thay $h(x)$ bằng $p^{-r}h(p^{r/3}x)$ và quay lại bước 2.
4. Bây giờ $L = \mathbb{Q}_p[x]/(h)$ phân nhánh hoàn toàn. Nếu $p \neq 3$ thì $s_p = 2$. Nếu $p = 3$, tìm đa thức Eisenstein của $\Pi = \alpha/3^{(r - 1)/3}$ khi $r \equiv 1 \pmod 3$, hoặc của $\Pi = \alpha^2/3^{(2r - 1)/3}$ khi $r \equiv 2 \pmod 3$, trong đó $\alpha$ là một nghiệm của $h(x)$. Khi đó $s_p = d(L/\mathbb{Q}_3)$ được tính bằng @alg:ldif-exponent.
5. Đa thức $h(x)$ có một nghiệm trong $\mathbb{Z}_p$, hoặc nó bất khả quy modulo $p$. Khi $p$ lẻ, lấy $s_p$ bằng $0$ nếu $v_p(D)$ chẵn, và bằng $1$ nếu $v_p(D)$ lẻ. Khi $p = 2$, viết $D = 4^jD'$ với $4 \nmid D'$. Khi đó $s_2$ bằng $0$ nếu $D' \equiv 1 \pmod 4$, bằng $2$ nếu $D' \equiv 3 \pmod 4$, và bằng $3$ nếu $D'$ chẵn.
:::

Trong bước 5, ta dùng $D$ của đa thức cuối cùng. Mỗi lần thay đa thức ở bước 3, $D$ được chia cho $p^{2r}$, nên lớp của $D$ không thay đổi và thuật toán kết thúc. Nếu $h(x)$ bất khả quy modulo $p$ thì $L$ không phân nhánh và $D$ là một phần tử khả nghịch. Khi $p = 2$, trường của $\sqrt D$ cũng không phân nhánh trong trường hợp này, nên $D \equiv 1 \pmod 4$, và bước 5 cho $0$.

::: example ex:ldif-algorithm (Chạy thuật toán bằng tay)
Xét $h(x) = x^3 - 3x - 10$, với $D = 108 - 2700 = -2592 = -2^5 \cdot 3^4$.

*$p = 2$.* Modulo $2$, ta có $h(x) \equiv x^3 + x = x(x + 1)^2$. Đây không phải là một lập phương. Do đó ta áp dụng bước 5 với $D = 4^2 \cdot (-162)$, và $s_2 = 3$.

*$p = 3$.* Modulo $3$, ta có $h(x) \equiv x^3 - 1 = (x - 1)^3$. Khi đó $h(x + 1) = x^3 + 3x^2 - 12$. Các điểm $(0, 1)$, $(2, 1)$ và $(3, 0)$ cho một cạnh với $r = 1$. Đây là một đa thức Eisenstein. Trong @eq:ldif-eisenstein, hạng tử ứng với $i = 1$ không có mặt, hạng tử ứng với $i = 2$ là $3 + 1 = 4$, và hạng tử ứng với $i = 3$ là $5$. Do đó $s_3 = 4$, và $d_E = -2^3 \cdot 3^4 = -648$.
:::

```go file=examples/T5/different/different.go region=cubic
// local returns the exponent of p in the discriminant of the field of a root
// of x^3 + bx^2 + cx + d.
func local(b, c, d, p int64) int {
    for {
        a := mod(-d, p) // for p = 3 the cube root of -d modulo 3 is -d
        if p != 3 {
            a = mod(-b*inverse(3, p), p)
        }
        b, c, d = b+3*a, c+2*a*b+3*a*a, d+a*(c+a*(b+a))
        r := val(d, p)
        if b%p != 0 || c%p != 0 || d%p != 0 || 3*val(b, p) < r || 3*val(c, p) < 2*r {
            return quadratic(Disc(b, c, d), p) // step 5
        }
        if r%3 == 0 {
            q := power(p, r/3)
            b, c, d = b/q, c/(q*q), d/(q*q*q)
            continue
        }
        if p != 3 {
            return 2
        }
        if r%3 == 2 { // pass to the square of the root
            b, c, d = 2*c-b*b, c*c-2*b*d, -d*d
            r *= 2
        }
        q := power(p, r/3)
        return Exponent(p, []int64{d / (q * q * q), c / (q * q), b / q, 1})
    }
}
```

Hàm `Discriminant` phân tích $D$ thành thừa số, gọi `local` cho các số nguyên tố $p$ mà $p^2 \mid D$, rồi nhân các kết quả. Các phép thử so sánh nó với @prop:nrmd-pure-cubic cho mọi trường bậc ba thuần túy với $m \leq 200$, và so sánh `Exponent` với các biệt thức đã biết của các trường bậc hai. Chúng cũng so sánh `Exponent` với công thức Hilbert cho các mở rộng Galois của Chương 7, và tìm lại chín trường trong @ex:ldif-two-three.

::: check chk:ldif-finite
1. Nêu cận của định lý cho các trường bậc hai với $S = \{2\}$. Có những trường nào?
2. Dùng thuật toán cho $x^3 - 9x - 6$.
3. Giả sử $E$ là một trường bậc ba chỉ phân nhánh tại $5$. Chứng tỏ rằng $\lvert d_E \rvert$ là $5$ hoặc $25$. Sau đó loại $\pm5$ và $-25$ bằng @eq:geon-lower và @thm:nrmd-stickelberger.
:::
