---
title: "Phép chia có dư"
source: content/N15-several-complex-variables/07-weierstrass-preparation/04-wprp-division.md
source_hash: "53532611"
translator: agent
reviewed_by: ""
---

Với một biến, mỗi mầm $g$ có dạng $q(z) \, z^k + r(z)$ với một đa thức $r$ bậc nhỏ hơn $k$. Phần dư là phần đầu của chuỗi Taylor. Với $n$ biến, ta chia cho một đa thức Weierstrass $W$ bậc $k$, và phần dư là một đa thức theo $z_n$ với các hệ số phụ thuộc vào $z'$.

Với $W = w^2 - z$, đây là phép chia đã học ở trường. Chẳng hạn
$$ w^3 = w \, (w^2 - z) + zw , $$ {#eq:wprp-cube}
nên thương là $w$ và phần dư là $zw$. Nhưng định lý dưới đây chia mọi hàm chỉnh hình chứ không chỉ các đa thức. Chứng minh cho ta một công thức có tích phân, và công thức này cho ta một cận.

::: theorem thm:wprp-division (Phép chia Weierstrass cho mầm) {lean="none: thư viện có dạng hình thức của định lý này cho các chuỗi lũy thừa một biến"}
Cho $f \in \mathcal{O}_n$ là một mầm chính quy cấp $k$ theo $z_n$, chẳng hạn một đa thức Weierstrass bậc $k$. Cho $P = P' \times D$ là một đa đĩa tốt đối với $f$.

1. Cho $U' \subseteq P'$ là một tập mở khác rỗng. Mỗi $g \in \mathcal{O}(U' \times D)$ có dạng
$$ g = qf + r , \qquad r(z) = \sum_{j = 0}^{k - 1} r_j(z') \, z_n^j , $$ {#eq:wprp-division}
với đúng một $q \in \mathcal{O}(U' \times D)$ và đúng một hệ hàm $r_j \in \mathcal{O}(U')$.
2. Có một số $C$ chỉ phụ thuộc vào $f$ và $P$, không phụ thuộc vào $U'$ hay $g$, sao cho
$$ \sup_{U' \times D} |q| + \sup_{U' \times D} |r| + \sum_{j = 0}^{k - 1} \sup_{U'} |r_j| \le C \sup_{U' \times D} |g| . $$ {#eq:wprp-division-bound}
3. Với mỗi mầm $g \in \mathcal{O}_n$, có đúng một $q \in \mathcal{O}_n$ và đúng một đa thức $r \in \mathcal{O}_{n - 1}[z_n]$ bậc nhỏ hơn $k$ sao cho $g = qf + r$.
:::

Ta gọi đây là **phép chia Weierstrass cho mầm**. Trường hợp $U' = P'$ là phép chia trên một đa đĩa có tâm $0$. Trường hợp $U'$ là một đa đĩa nhỏ có tâm $c' \in P'$ là phép chia ở gần các điểm khác. Phép chia này vẫn cần toàn bộ đĩa $D$ theo biến cuối cùng, vì $k$ không điểm của $f(c', \cdot)$ có thể ở bất kỳ đâu trong $D$. Theo @lem:wprp-good, các đa đĩa tốt tạo thành một cơ sở lân cận của $0$. Các bán kính theo $z'$ phải nhỏ so với $\rho$: với $f = w^2 - z$, đa đĩa $\{|z| < \delta, |w| < \rho\}$ là tốt khi và chỉ khi $\delta < \rho^2$.

::: proof
Trước hết ta chia cho đa thức Weierstrass $W$ của $f$. Theo @thm:wprp-preparation, đa đĩa $P$ là tốt đối với $W$.

*Một đường tròn nhỏ hơn.* Hàm $W$ không có không điểm trên tập compact $\bar P' \times \partial D$. Do tính compact, có $\rho_1 < \rho$ và $\delta > 0$ sao cho $|W| \ge \delta$ với $z' \in \bar P'$ và $\rho_1 \le |z_n| \le \rho$. Vậy mọi không điểm của $W(z', \cdot)$ có giá trị tuyệt đối nhỏ hơn $\rho_1$.

*Sự tồn tại.* Cho $z' \in U'$ và $|z_n| < \rho$. Chọn $\sigma$ sao cho $\rho_1 < \sigma < \rho$ và $|z_n| < \sigma$, rồi đặt
$$ q(z) = \frac{1}{2\pi i} \oint_{|\zeta| = \sigma} \frac{g(z', \zeta)}{W(z', \zeta)} \, \frac{d\zeta}{\zeta - z_n} . $$ {#eq:wprp-quotient}
Tích phân này không phụ thuộc vào $\sigma$, vì hàm dưới dấu tích phân chỉnh hình ở giữa hai đường tròn như vậy. Như trong chứng minh trước, $q$ chỉnh hình trên $U' \times D$. Theo @thm:cif-integral-formula, áp dụng cho $g(z', \cdot)$,
$$ g(z) - q(z) W(z) = \frac{1}{2\pi i} \oint_{|\zeta| = \sigma} \frac{g(z', \zeta)}{W(z', \zeta)} \, \frac{W(z', \zeta) - W(z', z_n)}{\zeta - z_n} \, d\zeta . $$ {#eq:wprp-remainder}
Phân thức cuối cùng là một đa thức theo $z_n$ có bậc nhỏ hơn $k$. Với $a_0 = 1$, đa thức này là $\sum_{j < k} b_j(z', \zeta) \, z_n^j$, trong đó
$$ b_j(z', \zeta) = \sum_{i = j + 1}^{k} a_{k - i}(z') \, \zeta^{i - 1 - j} , $$ {#eq:wprp-kernel}
vì $(\zeta^i - z_n^i)/(\zeta - z_n) = \sum_{j < i} \zeta^{i - 1 - j} z_n^j$. Vậy $r = g - qW$ có dạng trong @eq:wprp-division với
$$ r_j(z') = \frac{1}{2\pi i} \oint_{|\zeta| = \sigma} \frac{g(z', \zeta)}{W(z', \zeta)} \, b_j(z', \zeta) \, d\zeta , $$ {#eq:wprp-coefficient-integral}
và $r_j$ chỉnh hình trên $U'$.

*Tính duy nhất.* Hiệu của hai cách chia cho ta $qW + r = 0$ trên $U' \times D$ với $r$ bậc nhỏ hơn $k$. Cố định $z' \in U'$. Đa thức $W(z', \cdot)$ có $k$ không điểm trong $D$, tính cả cấp. Đa thức $r(z', \cdot) = -q(z', \cdot)W(z', \cdot)$ có ít nhất các không điểm này. Bậc của nó nhỏ hơn $k$, nên nó bằng $0$. Khi đó $q(z', \cdot)$ bằng $0$ bên ngoài các không điểm của $W(z', \cdot)$, và do tính liên tục, bằng $0$ khắp nơi.

*Cận.* Đặt $M = \sup |g|$, và gọi $B$ là một cận của mọi $|b_j|$ trên $\bar P' \times \bar D$. Theo @eq:wprp-coefficient-integral, $|r_j| \le \rho BM/\delta$, nên $|r| \le C_1M$ với một số $C_1$ chỉ phụ thuộc vào $W$ và $P$. Với $\rho_1 \le |z_n| < \rho$, ta có
$$ |q| = \frac{|g - r|}{|W|} \le \frac{(1 + C_1)M}{\delta} . $$
Với $|z_n| < \rho_1$, cùng cận đó đúng, theo @thm:hsev-maximum đối với biến $z_n$ trên một đĩa $|z_n| < \sigma$. Ta đã chứng minh phần 1 và phần 2 cho $W$.

*Phép chia cho $f$.* Giả sử $f = uW$ với $u$ chỉnh hình và không có không điểm ở gần $\bar P$. Nếu $g = qW + r$, thì $g = (q/u)f + r$, và mỗi phép chia cho $f$ đều có được từ một phép chia cho $W$ theo cách này. Hàm $1/u$ bị chặn trên $P$, nên cận đúng với một số $C$ khác.

*Các mầm.* Một mầm $g$ chỉnh hình trên một đa đĩa tốt nào đó, và phần 1 cho ta $q$ và $r$. Hai cách chia của mầm $g$ đều xác định trên một đa đĩa tốt chung, và trên đa đĩa đó chúng trùng nhau theo phần 1.
:::

Ta có thể tính số $C$ một cách tường minh. Với $W = w^2 - z$ trên $\{|z| < \frac14\} \times \{|w| < 1\}$, ta có $|W| \ge \frac34$ trên đường tròn $|w| = 1$. Các hàm trong @eq:wprp-kernel là $b_0 = \zeta$ và $b_1 = 1$. Vậy $|r_0|$ và $|r_1|$ không vượt quá $\frac43 \sup|g|$.

Định lý có thể sai khi hàm có quá ít không điểm trong đĩa. Cho $k \ge 1$, và lấy một đa đĩa nhỏ quanh một điểm $(c', c_n)$ có $f(c', c_n) \ne 0$. Trên đa đĩa này $1/f$ chỉnh hình. Vậy $1 = \frac{1}{f} \cdot f + 0$ và $1 = 0 \cdot f + 1$ là hai phép chia của cùng một hàm, cả hai đều có phần dư bậc nhỏ hơn $k$. Số không điểm trong đĩa phải bằng số $k$ mà ta dùng để chặn bậc của phần dư.

::: corollary cor:wprp-polynomial-quotient (Thương của các đa thức) {lean="none: dựa trên thm:wprp-division"}
Cho $W$ là một đa thức Weierstrass theo $z_n$ và $g \in \mathcal{O}_{n - 1}[z_n]$. Nếu $W$ chia hết $g$ trong $\mathcal{O}_n$, thì thương là một đa thức thuộc $\mathcal{O}_{n - 1}[z_n]$.
:::

::: proof
Phép chia Euclid $g = q_1W + r_1$ trong $\mathcal{O}_{n - 1}[z_n]$ cũng là một phép chia trong $\mathcal{O}_n$. Giả sử $g = qW$ trong $\mathcal{O}_n$. Hai phép chia này trùng nhau, nên $q = q_1$ và $r_1 = 0$.
:::

## Chuỗi hình thức

Khi tính toán, ta so sánh các hệ số và không để ý đến sự hội tụ. Gọi $\hat{\mathcal{O}}_n = \mathbb{C}[[z_1, \dots, z_n]]$ là vành các chuỗi lũy thừa hình thức. Kết quả tiếp theo nói rằng cách làm này không thể sinh ra lời giải sai.

::: proposition prop:wprp-formal (Một thương hình thức thì hội tụ) {lean="none: dựa trên thm:wprp-division"}
Cho $f, g \in \mathcal{O}_n$ với $f \ne 0$, và cho $h \in \hat{\mathcal{O}}_n$ với $g = fh$. Khi đó $h \in \mathcal{O}_n$. Vậy nếu $f$ chia hết $g$ như các chuỗi hình thức, thì $f$ chia hết $g$ trong $\mathcal{O}_n$.
:::

::: proof
Một phép đổi tọa độ tuyến tính biến các chuỗi hình thức thành các chuỗi hình thức, và bảo toàn sự hội tụ. Vậy theo @lem:wprp-regular và @thm:wprp-preparation, ta có thể lấy $f = W$, một đa thức Weierstrass bậc $k$ theo $z_n$. Chia trong $\mathcal{O}_n$: $g = qW + r$. Đặt $H = h - q$, ta được $WH = r$, và $r$ có bậc nhỏ hơn $k$ theo $z_n$. Ta chỉ ra rằng $H = 0$.

Viết $H = \sum_{j \ge 0} H_j(z') \, z_n^j$ với $H_j \in \hat{\mathcal{O}}_{n - 1}$. Xét hệ số của $z_n^{k + j}$ trong $WH$, ta có
$$ H_j + a_1 H_{j + 1} + \dots + a_k H_{j + k} = 0 , \qquad j \ge 0 . $$ {#eq:wprp-formal}
Giả sử $H \ne 0$, và gọi $m$ là cấp nhỏ nhất của các chuỗi $H_j$. Mọi $a_i$ có cấp ít nhất là 1. Vậy theo @eq:wprp-formal, mỗi $H_j$ có cấp ít nhất là $m + 1$, và ta gặp mâu thuẫn. Do đó $H = 0$ và $h = q$ hội tụ.
:::

Cùng chứng minh đó chỉ ra rằng phép chia $g = qW + r$ của các chuỗi hình thức là duy nhất, và @exr:wprp-lean-division chứng minh điều này bằng Lean cho một biến trên một vành hệ số. Chương trình tiếp theo chia các chuỗi cắt cụt và tính bằng các phân số chính xác. Chương trình đi theo lũy thừa tăng dần của $z$, và ở mỗi bước chia cho $f(0, w) = w^k \cdot (\text{phần tử khả nghịch})$.

```go file=examples/N15/weierstrass/weierstrass.go region=divide
// Divide writes g = q*f + r for a germ f that is regular of order k in w.
// The remainder r has degree less than k in w. The row q[0] has k terms
// fewer in w than g[0], and each further row loses k more terms.
func Divide(g, f Series, k int) (q, r Series) {
    unit := invert(f[0][k:])
    for i := range g {
        rest := row(len(g[i]) - i*k)
        for j := range rest {
            rest[j].Set(g[i][j])
        }
        for l := 0; l < i; l++ {
            subProduct(rest, q[l], f[i-l])
        }
        // Now rest = q[i]*f[0] + r[i], and f[0] = w^k times a unit.
        r = append(r, rest[:k])
        q = append(q, multiply(rest[k:], unit))
    }
    return q, r
}
```

Theo mệnh đề trên, các số mà chương trình tìm được là các hệ số Taylor của lời giải hội tụ. Sự phân tích $f$ theo định lý chuẩn bị cũng là một phép chia. Cho $w^k = qf + r$. Với $z = 0$, vế phải có số hạng $q(0, w)f(0, w)$ chỉ gồm các lũy thừa $w^i$ với $i \ge k$, nên $r(0, w) = 0$ và $q(0, 0) \ne 0$. Khi đó $w^k - r$ là một đa thức Weierstrass, và đa thức này bằng phần tử khả nghịch $q$ nhân với $f$. Với $f = e^w - 1 - w + z$, chương trình trả về các hệ số trong @eq:wprp-coefficients.

::: check chk:wprp-division
1. Thực hiện phép chia có dư của $w^2$ cho $w - z$. Phần dư của $g(z, w)$ sau phép chia cho $w - z$ là gì?
2. Cho $W = w^2 - z$ và $\rho = 1$. Những $q$ và $r$ nào ứng với $g = z$?
:::
