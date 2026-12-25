---
title: "Phần tử Frobenius"
source: content/T2-algebraic-number-theory/04-ramification/08-ramk-frobenius.md
source_hash: "05812499"
translator: agent
reviewed_by: ""
---

Nếu $\mathfrak{p}$ không phân nhánh thì nhóm quán tính là $1$ và nhóm phân rã là nhóm Galois của các trường thặng dư. Nhóm đó có một phần tử sinh đặc biệt, là ánh xạ lũy thừa. Vậy một nguyên tố không phân nhánh cho một phần tử của nhóm Galois. Trong mục này ta tính phần tử đó, và nó giải thích quy luật modulo $20$.

## Định nghĩa

Cho $L/K$ là Galois, và cho $\mathfrak{P}$ là một nguyên tố của $L$ trên một nguyên tố không phân nhánh $\mathfrak{p}$ của $K$. Cho $k$ và $\ell$ là các trường thặng dư. Nhóm $\operatorname{Gal}(\ell/k)$ là cyclic, và nó được sinh bởi ánh xạ $x \mapsto x^{\operatorname{N}\mathfrak{p}}$ (A5, @thm:ffld-galois-cyclic). Theo @prop:ramk-decomposition với $e = 1$, $D(\mathfrak{P}) \to \operatorname{Gal}(\ell/k)$ là một đẳng cấu.

::: definition def:ramk-frobenius (Phần tử Frobenius)
Ta gọi **phần tử Frobenius** $\operatorname{Frob}_{\mathfrak{P}}$ là phần tử duy nhất $\sigma$ của $D(\mathfrak{P})$ với
$$ \sigma(x) \equiv x^{\operatorname{N}\mathfrak{p}} \pmod{\mathfrak{P}} \quad \text{với mọi } x \in \mathcal{O}_L . $$ {#eq:ramk-frobenius}
:::

::: lean def:ramk-frobenius
:::

Một phần tử $\sigma$ của $G$ thỏa @eq:ramk-frobenius thì thuộc $D(\mathfrak{P})$, vì $x \in \mathfrak{P}$ cho $\sigma(x) \in \mathfrak{P}$. Vậy chỉ cần kiểm tra phương trình đồng dư. Ba điều sau suy ra ngay.

- *Cấp của $\operatorname{Frob}_{\mathfrak{P}}$ là $f$.* Vậy $\mathfrak{p}$ phân rã hoàn toàn trong $L$ khi và chỉ khi $\operatorname{Frob}_{\mathfrak{P}} = 1$.
- *Với $\tau \in G$, $\operatorname{Frob}_{\tau\mathfrak{P}} = \tau\operatorname{Frob}_{\mathfrak{P}}\tau^{-1}$.* Vậy $\mathfrak{p}$ xác định một lớp liên hợp của $G$, là lớp Frobenius của $\mathfrak{p}$, chứ không phải một phần tử. Nếu $G$ là abel thì lớp này có một phần tử, và ta viết $\operatorname{Frob}_{\mathfrak{p}}$.
- *Nếu $E$ là Galois trên $K$ và $K \subseteq E \subseteq L$ thì thu hẹp của $\operatorname{Frob}_{\mathfrak{P}}$ lên $E$ là phần tử Frobenius của $\mathfrak{P} \cap E$.* Phương trình đồng dư với $x \in \mathcal{O}_E$ đúng modulo $\mathfrak{P} \cap E$.

## Trở lại định lý của Dedekind

A5 đã định nghĩa lớp Frobenius của $p$ cho một đa thức, cùng với @thm:cgal-dedekind. Lớp đó là lớp Frobenius của mục này, theo lập luận sau. Chứng minh ở đó lấy các nghiệm $\beta_i$ của $\bar f$ theo một thứ tự bất kỳ. Nếu $\beta_i$ được thay bằng $\beta_{\rho(i)}$ thì $T$ trở thành $\rho^{-1}T$ và $\pi$ trở thành $\rho^{-1}\pi\rho$. Vậy $\tau_0^{-1}\pi\tau_0$ không đổi, và thứ tự không quan trọng. Cho $a_1, \dots, a_n$ là các nghiệm của $f(x)$. Lấy một nguyên tố $\mathfrak{P}$ trên $p$, và cho $\beta_i$ là lớp của $a_i$ modulo $\mathfrak{P}$. Khi đó tích trên $G$ trong chứng minh ấy rút gọn modulo $\mathfrak{P}$ thành tích trên cùng tập $G$. Vậy ở đó $T = G$, và ta có thể lấy $\tau_0 = 1$. Lớp của $p$ khi ấy là lớp của hoán vị $\pi$ với $\beta_i^p = \beta_{\pi(i)}$, và theo @eq:ramk-frobenius đây là $\operatorname{Frob}_{\mathfrak{P}}$ xem như một hoán vị của các nghiệm. Sau đây là định lý trong ngôn ngữ của chương này.

::: proposition prop:ramk-cycles (Chu trình và nhân tử) {lean="none: kiểu chu trình của Frobenius trên các nghiệm cần mối liên hệ giữa các nhân tử của đa thức modulo p và trường phân rã của nó, mà Mathlib không có"}
Cho $f(x) \in \mathbb{Z}[x]$ là monic với các nghiệm khác nhau, cho $L$ là trường phân rã của nó, và cho $p$ là một số nguyên tố không chia hết $\operatorname{disc} f$. Khi đó $p$ không phân nhánh trong $L$. Với mọi nguyên tố $\mathfrak{P}$ của $L$ trên $p$, phần tử $\operatorname{Frob}_{\mathfrak{P}}$ hoán vị các nghiệm của $f$ theo các chu trình. Độ dài của các chu trình là bậc của các nhân tử bất khả quy của $f$ modulo $p$.
:::

::: proof
Cho $a_1, \dots, a_n$ là các nghiệm. Biệt thức là tích của các $(a_i - a_j)^2$ với $i < j$. Nó không thuộc $\mathfrak{P}$, vì $\mathfrak{P} \cap \mathbb{Z} = p\mathbb{Z}$. Vậy các lớp $\bar a_i$ trong $\ell = \mathcal{O}_L/\mathfrak{P}$ khác nhau, và chúng là các nghiệm của $\bar f$. Cho $\sigma \in I(\mathfrak{P})$. Khi đó $\sigma(a_i) \equiv a_i$ modulo $\mathfrak{P}$, và $\sigma(a_i)$ là một nghiệm, nên $\sigma(a_i) = a_i$ với mọi $i$. Do đó $\sigma = 1$, và $e = \lvert I(\mathfrak{P}) \rvert = 1$.

Theo @eq:ramk-frobenius, $\operatorname{Frob}_{\mathfrak{P}}(a_i) = a_j$ khi và chỉ khi $\bar a_i^{\,p} = \bar a_j$. Vậy các chu trình là các quỹ đạo của ánh xạ $x \mapsto x^p$ trên các nghiệm của $\bar f$. Theo A5, @prop:ffld-conjugates, mỗi quỹ đạo là tập nghiệm của một nhân tử bất khả quy, và độ dài của nó là bậc của nhân tử đó.
:::

Nếu $f(x)$ bất khả quy với một nghiệm $a$ thì $p$ không chia hết chỉ số của $a$. Vậy theo @thm:ramk-kummer-dedekind độ dài của các chu trình cũng là các bậc thặng dư của các nguyên tố trên $p$ trong $\mathbb{Q}(a)$. Với một đa thức bậc ba, điều này cho một thuật toán không cần phân tích. Một phần tử Frobenius cố định một nghiệm với mỗi nghiệm của $f$ trong $\mathbb{F}_p$, và đó là các nghiệm của $\gcd(x^p - x, f)$.

::: algorithm alg:ramk-frobenius (Chu trình Frobenius của một đa thức bậc ba) {lean="none: thuật toán đọc các chu trình của Frobenius từ các nhân tử modulo p, một mối liên hệ mà Mathlib không có"}
Đầu vào: một đa thức bậc ba monic $f$ trên $\mathbb{Z}$, và một số nguyên tố $p$ không chia hết $\operatorname{disc} f$. Đầu ra: độ dài các chu trình của một phần tử Frobenius của $p$ trên các nghiệm của $f$.

```go file=examples/T2/splitting/splitting.go region=frobenius
// Frobenius returns the lengths of the cycles in which a Frobenius element
// of p permutes the roots of the monic cubic f. The prime p must not divide
// the discriminant of f.
func Frobenius(f Poly, p int64) []int {
    pow, sq := Poly{1}, Poly{0, 1}
    for n := p; n > 0; n /= 2 { // pow = x^p mod f
        if n%2 == 1 {
            _, pow = pow.Mul(sq).DivMod(f, p)
        }
        _, sq = sq.Mul(sq).DivMod(f, p)
    }
    a, b := f.Mod(p), pow.Sub(Poly{0, 1}).Mod(p)
    for len(b) > 0 { // a becomes the gcd, with the roots of f in F_p
        _, r := a.DivMod(b, p)
        a, b = b, r
    }
    switch a.Deg() {
    case 3:
        return []int{1, 1, 1}
    case 1:
        return []int{1, 2}
    default:
        return []int{3}
    }
}
```
:::

Các lũy thừa của $x$ modulo $f$ cần khoảng $\log_2 p$ phép bình phương, nên $p$ có thể lớn. Khi nhóm của $f$ là $S_3$, độ dài các chu trình xác định lớp. Khi nhóm là $A_3$, chúng không phân biệt được hai phần tử cấp $3$, vốn là hai lớp.

## Các căn của đơn vị

Trong $\mathbb{Q}(\zeta_n)$ phần tử Frobenius có một công thức. Nhóm của trường này gồm các tự đẳng cấu $\sigma_a \colon \zeta_n \mapsto \zeta_n^a$ với các lớp $a$ trong $(\mathbb{Z}/n\mathbb{Z})^\times$ (A5, @thm:cycl-galois-group).

::: theorem thm:ramk-cyclotomic (Các nguyên tố trong một trường chia đường tròn)
Cho $p$ là một số nguyên tố không chia hết $n$. Khi đó $p$ không phân nhánh trong $\mathbb{Q}(\zeta_n)$, và $\operatorname{Frob}_p = \sigma_p$. Bậc thặng dư $f$ là cấp của $p$ modulo $n$, và có $g = \varphi(n)/f$ nguyên tố trên $p$. Nói riêng, $p$ phân rã hoàn toàn khi và chỉ khi $p \equiv 1 \pmod n$.
:::

::: proof
Cho $\zeta = \zeta_n$ và $\mathfrak{P}$ là một nguyên tố trên $p$. Đa thức $x^n - 1$ có đạo hàm $nx^{n-1}$, và $\zeta^n = 1$. Các nghiệm của nó là các $\zeta^i$, nên $\prod_{i \neq j}(\zeta^i - \zeta^j) = \prod_i n\zeta^{i(n-1)}$ là $\pm n^n$. Vậy $p$ không chia hết $\operatorname{disc}(x^n - 1)$. Theo @prop:ramk-cycles, $p$ không phân nhánh, và các lũy thừa của $\zeta$ có các lớp khác nhau modulo $\mathfrak{P}$. Phần tử $\operatorname{Frob}_{\mathfrak{P}}$ gửi $\zeta$ tới một lũy thừa của $\zeta$ đồng dư với $\zeta^p$. Vậy nó gửi $\zeta$ tới $\zeta^p$, và nó là $\sigma_p$. Cấp của $\sigma_p$ là cấp của $p$ trong $(\mathbb{Z}/n\mathbb{Z})^\times$. Phần còn lại là @eq:ramk-efg.
:::

::: lean thm:ramk-cyclotomic
:::

Đây lại là định lý của A5 về $\Phi_n$ modulo $p$ (@thm:cycl-mod-q). Nó chứng minh điều ta đã thấy trong @ex:ramk-zeta5. Nó không cần tới vành các số nguyên của $\mathbb{Q}(\zeta_n)$. Chương 9 chứng tỏ rằng vành này là $\mathbb{Z}[\zeta_n]$ với mọi $n$.

::: example ex:ramk-zeta23 (Hai trường chia đường tròn)
Trong $\mathbb{Q}(\zeta_7)$ phần tử Frobenius của $p$ nhân các số mũ của $\zeta_7$ với $p$ (@fig:ramk-frobenius). Vậy $2$ có $f = 3$ và $g = 2$, $3$ trơ, $13 \equiv -1$ có $f = 2$ và $g = 3$, và $29 \equiv 1$ phân rã hoàn toàn.

Trong $\mathbb{Q}(\zeta_{23})$ số nguyên tố $2$ có cấp $11$ modulo $23$, vì $2^{11} - 1 = 23 \cdot 89$. Vậy $(2) = \mathfrak{p}\mathfrak{q}$ với hai nguyên tố có chuẩn $2^{11} = 2048$. Đây là trường mà ở đó tính phân tích duy nhất sai lần đầu tiên trong các $\mathbb{Q}(\zeta_p)$, và Chương 9 trở lại với hai nguyên tố này.
:::

::: figure fig:ramk-frobenius {fig=t2-ramk-frobenius width=0.95}
Phần tử Frobenius của $p$ trên các căn bậc bảy của đơn vị, $\zeta \mapsto \zeta^p$, với $p = 2, 3, 13, 29$. Số $k$ thay cho $\zeta^k$. Cấp của phần tử là độ dài của các chu trình, $3$, $6$, $2$ và $1$, và đây là bậc thặng dư của $p$ trong $\mathbb{Q}(\zeta_7)$.
:::

Bây giờ cho $E$ là một trường con bất kỳ của $\mathbb{Q}(\zeta_n)$. Phần tử Frobenius của $p$ trong $E$ là thu hẹp của $\sigma_p$. Vậy *với $p \nmid n$, dạng phân rã của $p$ trong $E$ chỉ phụ thuộc vào $p$ modulo $n$*. Số nguyên tố phân rã hoàn toàn khi và chỉ khi lớp của nó thuộc nhóm con gồm các $a$ mà $\sigma_a$ là ánh xạ đồng nhất trên $E$. Với $E = \mathbb{Q}(\sqrt{-5})$ ta lấy $n = 20$, vì $i$ và $\sqrt5$ thuộc $\mathbb{Q}(\zeta_{20})$. Ta có $\sigma_a(i) = i^a$. Theo A5, @prop:cycl-quadratic-subfield, $\sigma_a(\sqrt5) = \sqrt5$ khi và chỉ khi $a \equiv \pm 1 \pmod 5$. Vậy $\sigma_a$ cố định $\sqrt{-5}$ khi và chỉ khi $a = 1, 3, 7, 9$. Đây là đồng cấu mà Mục 1 đã hỏi, và số $20$ có mặt vì $\sqrt{-5}$ là một tổng của các căn bậc $20$ của đơn vị. Lần này ta không dùng luật thuận nghịch.

## Luật thuận nghịch bậc hai

::: theorem thm:ramk-reciprocity (Luật thuận nghịch bậc hai từ phần tử Frobenius)
Cho $q$ là một số nguyên tố lẻ, $q^* = (-1)^{(q-1)/2}q$, và $p \neq q$ là một số nguyên tố. Nếu $p$ lẻ thì
$$ \left(\frac{p}{q}\right) = \left(\frac{q^*}{p}\right) , \quad \text{tức là} \quad \left(\frac{p}{q}\right)\left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}} . $$ {#eq:ramk-reciprocity}
Ngoài ra, $2$ là một bình phương modulo $q$ khi và chỉ khi $q \equiv \pm 1 \pmod 8$.
:::

::: proof
Cho $\zeta = \zeta_q$. Theo A5, @prop:cycl-quadratic-subfield, tổng $s = \sum_{a=1}^{q-1}\left(\frac aq\right)\zeta^a$ thỏa $s^2 = q^*$. Vậy $E = \mathbb{Q}(\sqrt{q^*})$ là một trường con của $\mathbb{Q}(\zeta)$. Ta xét thu hẹp của $\sigma_p$ lên $E$ theo hai cách.

Thứ nhất, $\sigma_p(s) = \sum_a \left(\frac aq\right)\zeta^{pa}$. Với $b = pa$ ta có $\left(\frac aq\right) = \left(\frac pq\right)\left(\frac bq\right)$, nên $\sigma_p(s) = \left(\frac pq\right)s$. Vậy $\sigma_p$ là ánh xạ đồng nhất trên $E$ khi và chỉ khi $p$ là một bình phương modulo $q$.

Thứ hai, $\sigma_p$ là phần tử Frobenius của $p$ trong $\mathbb{Q}(\zeta)$, nên thu hẹp của nó là phần tử Frobenius của $p$ trong $E$. Phần tử này là ánh xạ đồng nhất khi và chỉ khi $p$ phân rã hoàn toàn trong $E$. Ta có $q^* \equiv 1 \pmod 4$, nên $p$ không chia hết $d_E = q^*$, và @prop:ramk-quadratic áp dụng được. Một $p$ lẻ phân rã hoàn toàn khi và chỉ khi $\left(\frac{q^*}{p}\right) = 1$. Số nguyên tố $2$ phân rã hoàn toàn khi và chỉ khi $q^* \equiv 1 \pmod 8$, tức là khi $q \equiv \pm 1 \pmod 8$.

Hai câu trả lời trùng nhau. Với $p$ lẻ, đây là phương trình thứ nhất. Phương trình thứ hai suy ra với $\left(\frac{-1}{p}\right) = (-1)^{(p-1)/2}$ (T1, @thm:qres-supplements).
:::

::: lean thm:ramk-reciprocity
:::

T1 đã đưa ra hai chứng minh của luật này, trong @thm:rcp-reciprocity và bằng tổng Gauss trong @sec:rcp-gauss-proof. Ở đó có nhận xét rằng phép nâng lên lũy thừa $q$ tác động trên trường các căn của đơn vị theo hai cách. Bây giờ đó là một phát biểu chính xác. Một cách là tác động của $\sigma_p$ trên $\zeta$, và cách kia là sự phân rã của $p$ trong trường bậc hai. Câu hỏi “$q^*$ có là một bình phương modulo $p$ hay không?” hỏi về vô hạn số nguyên tố $p$, và câu trả lời có chu kỳ theo $p$ vì $E$ nằm trong một trường chia đường tròn.

::: check chk:ramk-frobenius
1. Tìm $f$ và $g$ với $p = 2$ trong $\mathbb{Q}(\zeta_{15})$ và với $p = 7$ trong $\mathbb{Q}(\zeta_{20})$.
2. Những số nguyên tố nào phân rã hoàn toàn trong $\mathbb{Q}(\sqrt2)$, xem như một trường con của $\mathbb{Q}(\zeta_8)$?
3. Cho $L$ là trường phân rã của $x^3 - 2$. Cấp của các phần tử Frobenius của $5$, $7$ và $31$ là bao nhiêu, và mỗi lớp Frobenius có bao nhiêu phần tử?
:::
