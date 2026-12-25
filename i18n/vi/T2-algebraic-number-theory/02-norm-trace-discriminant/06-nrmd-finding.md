---
title: "Tìm một cơ sở nguyên"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/06-nrmd-finding.md
source_hash: "ecba5eb3"
translator: agent
reviewed_by: ""
---

Theo @cor:nrmd-squarefree chỉ những số nguyên tố có bình phương chia hết biệt thức mới có thể chia hết chỉ số. Với mỗi số nguyên tố như vậy có một phép thử hữu hạn. Mục này cho phép thử đó, một bổ đề thường làm cho nó không cần thiết, và các cơ sở nguyên của hai họ trường.

## Phép thử tại một số nguyên tố

::: proposition prop:nrmd-test (Phép thử tại một số nguyên tố) {lean="none: phép thử cần vành các số nguyên modulo dàn như một nhóm abel hữu hạn, mà Mathlib không đóng gói sẵn"}
Cho $w_1, \dots, w_n$ là một cơ sở của $K$ gồm các số nguyên của $K$, cho $\Lambda$ là nhóm con mà chúng sinh ra, và cho $p$ là một số nguyên tố. Khi đó $p$ chia hết $[\mathcal{O}_K : \Lambda]$ khi và chỉ khi một trong các số
$$ z = \frac{c_1w_1 + \dots + c_nw_n}{p} , \qquad 0 \le c_i < p , \quad c_i \in \mathbb{Z} \text{ không phải tất cả bằng } 0 , $$ {#eq:nrmd-test}
là một số nguyên của $K$.
:::

::: proof
Giả sử $p$ chia hết cấp của nhóm Abel hữu hạn $\mathcal{O}_K/\Lambda$. Khi đó nhóm có một phần tử cấp $p$. Đây là lớp của một $x \in \mathcal{O}_K$ nào đó với $x \notin \Lambda$ và $px \in \Lambda$. Viết $px = \sum_i a_iw_i$ với $a_i \in \mathbb{Z}$, và cho $c_i$ là số dư của $a_i$ modulo $p$. Khi đó $z = \frac1p\sum_i c_iw_i$ khác $x$ một phần tử của $\Lambda$. Vậy $z$ nằm trong $\mathcal{O}_K$, và nó không nằm trong $\Lambda$. Nói riêng, các $c_i$ không phải tất cả bằng $0$.

Ngược lại, cho $z$ như trong @eq:nrmd-test nằm trong $\mathcal{O}_K$. Các tọa độ $c_i/p$ của nó không phải tất cả đều nằm trong $\mathbb{Z}$, nên $z \notin \Lambda$. Nhưng $pz \in \Lambda$, nên lớp của $z$ có cấp $p$, và $p$ chia hết cấp của $\mathcal{O}_K/\Lambda$.
:::

Nếu phép thử tìm được $z$, ta có thể mở rộng dàn. Cho $k$ là vị trí cuối cùng với $c_k \neq 0$. Chọn $u$ với $uc_k \equiv 1 \pmod p$. Ta nhân $z$ với $u$ và rút gọn các hệ số modulo $p$, nên có thể giả sử $c_k = 1$. Khi đó
$$ w_k = pz - c_1w_1 - \dots - c_{k-1}w_{k-1} . $$
Vậy dàn $\Lambda + \mathbb{Z}z$ có một cơ sở trong đó $z$ thay cho $w_k$. Ma trận của phép đổi này có định thức $1/p$, nên biệt thức được chia cho $p^2$. Điều này cũng giảm công việc: chỉ cần kiểm tra các số $z$ có hệ số khác không cuối cùng bằng $1$, và có $1 + p + \dots + p^{n-1}$ số như vậy.

::: algorithm alg:nrmd-basis (Cơ sở nguyên) {lean="none: thuật toán dựa trên phép thử tại một số nguyên tố, phép thử này cần vành các số nguyên modulo một dàn như một nhóm abel hữu hạn mà Mathlib không đóng gói sẵn"}
Đầu vào: các lũy thừa $1, a, \dots, a^{n-1}$ của một số nguyên $a$ của $K$ với $K = \mathbb{Q}(a)$ làm danh sách `w`, biệt thức `d` của chúng, và các số nguyên tố $p$ với $p^2 \mid d$. Đầu ra: một cơ sở nguyên của $K$ và $d_K$. Hàm `missing` trả về một số $z$ với $c_k = 1$ như ở trên cùng với vị trí $k$, hoặc không trả về gì.

```go file=examples/T2/disc/disc.go region=basis
for _, p := range primes {
    p2 := big.NewInt(p * p)
    for new(big.Int).Rem(d, p2).Sign() == 0 {
        z, k := K.missing(w, p) // z = (... + 1 w[k])/p
        if z == nil {
            break // p does not divide the index
        }
        w[k] = z
        d.Quo(d, p2)
    }
}
return w, d
```
:::

Chương trình dừng, vì số nguyên $\lvert d\rvert$ nhỏ đi ở mỗi lần thay. Khi vòng lặp rời một số nguyên tố $p$, số nguyên tố này không chia hết chỉ số, theo @prop:nrmd-test. Mỗi chỉ số về sau chia hết chỉ số này. Vậy ở cuối, không số nguyên tố nào trong danh sách chia hết chỉ số. Một số nguyên tố ngoài danh sách cũng không chia hết nó, vì số đó đã không chia hết chỉ số đầu tiên. Vậy chỉ số bằng $1$. Thứ tự của các số nguyên tố không có ảnh hưởng đến dàn, vì kết quả luôn là $\mathcal{O}_K$. Để kiểm tra $z$ có phải là một số nguyên hay không, chương trình tính đa thức đặc trưng của $z$ từ vết của $z, z^2, \dots, z^n$ và nhìn vào các hệ số của nó.

::: example ex:nrmd-dedekind (Trường bậc ba của Dedekind)
Cho $a$ là một nghiệm của $f(x) = x^3 - x^2 - 2x - 8$. Các ước của $8$ không phải là nghiệm, nên $f(x)$ bất khả quy. Công thức cho đa thức bậc ba cho
$$ \operatorname{disc} f = 4 + 32 - 32 - 1728 - 288 = -2012 = -2^2 \cdot 503 , $$
và $503$ là số nguyên tố. Vậy chỉ số là $1$ hoặc $2$. Phép thử tại $2$ có bảy ứng viên, và một trong số đó là $c = (a^2 + a)/2$. Dùng $a^3 = a^2 + 2a + 8$ ta được
$$ c \cdot 1 = \tfrac12 a + \tfrac12 a^2 , \qquad c \cdot a = 4 + a + a^2 , \qquad c \cdot a^2 = 8 + 6a + 2a^2 . $$
Đa thức đặc trưng của ma trận này là $x^3 - 3x^2 - 10x - 8$. Vậy $c$ là một số nguyên, chỉ số của $a$ là $2$, và $d_K = -2012/4 = -503$. Một cơ sở nguyên là $1, a, c$.

Chỉ số của $c$ cũng là $2$. Chương 4 chứng minh rằng trong trường này mọi chỉ số đều chẵn, nên không có vành $\mathbb{Z}[b]$ nào bằng $\mathcal{O}_K$.
:::

## Các đa thức Eisenstein

Với một số nguyên tố lớn, phép thử rất dài, nhưng bổ đề tiếp theo quyết định nhiều trường hợp mà không cần tính toán.

::: lemma lem:nrmd-eisenstein (Eisenstein và chỉ số)
Cho $a$ là một nghiệm của một đa thức monic $f(x)$ có hệ số nguyên và là một [[eisenstein-criterion|đa thức Eisenstein]] tại số nguyên tố $p$, và cho $K = \mathbb{Q}(a)$. Khi đó $p$ không chia hết $[\mathcal{O}_K : \mathbb{Z}[a]]$.
:::

::: proof
Cho $n$ là bậc của $f(x)$. Đa thức này bất khả quy (A4, @thm:irrt-eisenstein), nên $n = [K : \mathbb{Q}]$. Giả sử $p$ chia hết chỉ số. Theo @prop:nrmd-test có một số nguyên
$$ z = \frac{c_0 + c_1a + \dots + c_{n-1}a^{n-1}}{p} $$
của $K$ với $0 \le c_i < p$, không phải tất cả bằng $0$. Cho $j$ là chỉ số nhỏ nhất với $c_j \neq 0$, và nhân $z$ với $a^{n-1-j}$:
$$ z a^{n-1-j} = \frac{c_ja^{n-1}}{p} + \frac{a^n}{p}\bigl(c_{j+1} + c_{j+2}a + \dots + c_{n-1}a^{n-2-j}\bigr) . $$
Vì $p$ chia hết mọi hệ số của $f(x)$ trừ hệ số đầu tiên, phương trình $f(a) = 0$ cho $a^n/p \in \mathbb{Z}[a]$. Vậy $y = c_ja^{n-1}/p$ nằm trong $\mathcal{O}_K$, và chuẩn của nó là một số nguyên. Nhưng $\operatorname{N}(a)$ là $f(0)$ sai khác dấu, và $p$ chia hết $f(0)$ đúng một lần. Vậy
$$ \operatorname{N}(y) = \frac{c_j^n \operatorname{N}(a)^{n-1}}{p^n} $$
có $p^{n-1}$ ở tử số và $p^n$ ở mẫu số, và $p$ không chia hết $c_j$. Đây không phải là một số nguyên, mâu thuẫn.
:::

::: lean lem:nrmd-eisenstein
:::

Bổ đề thường được dùng sau một phép tịnh tiến. Với mọi số nguyên $c$ ta có $\mathbb{Z}[a] = \mathbb{Z}[a - c]$, và $a - c$ là một nghiệm của $f(x + c)$.

::: example ex:nrmd-cube-root-10 (Hoàn tất trường của căn bậc ba của 10)
Cho $\theta = \sqrt[3]{10}$. Đa thức $x^3 - 10$ là Eisenstein tại $2$ và tại $5$, nên $2$ và $5$ không chia hết chỉ số của $\theta$. Biệt thức là $-2700 = -2^2 \cdot 3^3 \cdot 5^2$, nên chỉ số là $1$ hoặc $3$. Số nguyên $b = (1 + \theta + \theta^2)/3$ cho thấy nó là $3$. Do đó $d_K = -2700/9 = -300$, và $1, \theta, b$ là một cơ sở nguyên, vì $b$ thay cho $\theta^2$.

Với $\theta = \sqrt[3]{2}$ biệt thức là $-108 = -2^2 \cdot 3^3$. Đa thức $x^3 - 2$ là Eisenstein tại $2$. Phép tịnh tiến $(x + 2)^3 - 2 = x^3 + 6x^2 + 12x + 6$ là Eisenstein tại $3$. Vậy $\mathcal{O}_K = \mathbb{Z}[\sqrt[3]{2}]$ và $d_K = -108$. Đây là lý do mà phép tìm kiếm của @sec:nrmd-opening đã không cho.
:::

::: example ex:nrmd-cyclotomic (Trường các căn bậc p của đơn vị)
Cho $p$ là một số nguyên tố lẻ, $\zeta = \zeta_p$ và $K = \mathbb{Q}(\zeta)$, có bậc $p - 1$. Đa thức tối tiểu của $\zeta$ là $\Phi_p(x) = x^{p-1} + \dots + x + 1$, và $\Phi_p(x + 1)$ là Eisenstein tại $p$ (A4, @prop:irrt-cyclotomic-prime, theo chứng minh của nó). Vậy $p$ không chia hết chỉ số của $\zeta$.

Ta tính biệt thức bằng @prop:nrmd-power-basis. Đạo hàm của $(x - 1)\Phi_p(x) = x^p - 1$ tại $\zeta$ là $(\zeta - 1)\Phi_p'(\zeta) = p\zeta^{p-1}$. Theo @eq:nrmd-norm-linear, $\operatorname{N}(1 - \zeta) = \Phi_p(1) = p$, và $\operatorname{N}(\zeta) = \Phi_p(0) = 1$. Bậc $p - 1$ là chẵn, nên cũng có $\operatorname{N}(\zeta - 1) = p$. Do đó $\operatorname{N}(\Phi_p'(\zeta)) = p^{p-1}/p = p^{p-2}$. Dấu là $(-1)^{(p-1)(p-2)/2} = (-1)^{(p-1)/2}$, vì $p - 2$ là lẻ. Vậy
$$ \operatorname{disc}\mathbb{Z}[\zeta_p] = (-1)^{(p-1)/2}\, p^{p-2} . $$ {#eq:nrmd-cyclotomic}
Không có số nguyên tố nào khác chia hết số này. Vậy chỉ số bằng $1$, *vành các số nguyên của $\mathbb{Q}(\zeta_p)$ là $\mathbb{Z}[\zeta_p]$*, và @eq:nrmd-cyclotomic là biệt thức của trường. Với $p = 3$, $5$ và $7$ nó là $-3$, $125$ và $-7^5 = -16807$. Chương 9 chứng minh điều tương tự cho mọi $\mathbb{Q}(\zeta_n)$.
:::

## Các trường bậc ba thuần túy

Ta gọi một trường $\mathbb{Q}(\sqrt[3]{m})$ với một số nguyên $m$ không phải là lập phương là một **trường bậc ba thuần túy**. Các ước lập phương của $m$ và dấu của nó không làm thay đổi trường, nên cho $m > 1$ không có ước lập phương. Khi đó $m = hk^2$ với các số nguyên dương $h$ và $k$ nguyên tố cùng nhau và không có ước chính phương: các số nguyên tố của $k$ là những số chia hết $m$ hai lần. Cho $\theta = \sqrt[3]{m}$ và $\theta' = \theta^2/k$. Khi đó $\theta'^3 = h^2k$, nên $\theta'$ cũng là một số nguyên của trường.

::: proposition prop:nrmd-pure-cubic (Cơ sở nguyên của các trường bậc ba thuần túy) {lean="none: cơ sở nguyên của các trường bậc ba thuần túy cần xét các trường hợp modulo 9 và biệt thức của x lập phương trừ m, mà Mathlib không có"}
Cho $m = hk^2 > 1$ không có ước lập phương như ở trên, và $K = \mathbb{Q}(\theta)$ với $\theta = \sqrt[3]{m}$.

1. Nếu $m \not\equiv 1, 8 \pmod 9$, thì $1, \theta, \theta^2/k$ là một cơ sở nguyên, và $d_K = -27h^2k^2$.
2. Nếu $m \equiv \varepsilon \pmod 9$ với $\varepsilon = 1$ hoặc $\varepsilon = -1$, thì $1, \theta, (k + \varepsilon k\theta + \theta^2/k)/3$ là một cơ sở nguyên, và $d_K = -3h^2k^2$.
:::

@exr:nrmd-pure-cubic yêu cầu chứng minh điều này. Các số nguyên tố chia hết $hk$ được quyết định bằng bổ đề, còn $3$ được quyết định bằng một phép tịnh tiến. Với $m = 10$ ta có $h = 10$, $k = 1$ và $\varepsilon = 1$, và điều này lại cho cơ sở $1, \theta, b$ và $d_K = -300$. Với $m = 28 = 7 \cdot 2^2$ chỉ số của $\theta$ là $6$: cơ sở là $1, \theta, (4 + 4\theta + \theta^2)/6$, và $d_K = -3 \cdot 14^2 = -588$.

Trong @fig:nrmd-pure-cubic mỗi trường hợp có đường thẳng riêng. Các điểm với $m$ không có ước chính phương nằm trên đường thẳng của trường hợp của chúng, và các điểm với $k > 1$ nằm bên dưới nó. Các trường với $m = hk^2$ và $m = h^2k$ là một, vì $\theta'$ sinh ra $K$. Chẳng hạn, $\mathbb{Q}(\sqrt[3]{12}) = \mathbb{Q}(\sqrt[3]{18})$.

::: figure fig:nrmd-pure-cubic {fig=t2-nrmd-pure-cubic width=0.88}
Biệt thức của $\mathbb{Q}(\sqrt[3]{m})$ với $m \le 50$ không có ước lập phương. Chiều cao là $\sqrt{\lvert d_K\rvert/3}$, bằng $3hk$ trong trường hợp 1 và $hk$ trong trường hợp 2. Hai đường thẳng là $y = 3m$ và $y = m$.
:::

Biệt thức không xác định trường. Hai trường $\mathbb{Q}(\sqrt[3]{6})$ và $\mathbb{Q}(\sqrt[3]{12})$ đều có $hk = 6$ và biệt thức $-972$. Chúng không đẳng cấu. Với $\theta = \sqrt[3]{6}$, một phần tử $r + s\theta + t\theta^2$ có lập phương bằng $12$ thì có vết $0$, nên $r = 0$. Lập phương của $s\theta + t\theta^2$ là $6s^3 + 36t^3 + 18st(s\theta + t\theta^2)$. Vậy $st = 0$, và khi đó $12 = 6s^3$ hoặc $12 = 36t^3$. Không phương trình nào có nghiệm trong $\mathbb{Q}$.

::: check chk:nrmd-finding
1. Phải kiểm tra bao nhiêu số với một trường bậc 4 tại $p = 3$, khi hệ số khác không cuối cùng là $1$?
2. Dùng một phép tịnh tiến để chứng tỏ rằng $\mathbb{Z}[a] = \mathcal{O}_K$ với một nghiệm $a$ của $x^3 - 3x + 1$, có biệt thức $81$.
3. Cho một cơ sở nguyên và biệt thức của $\mathbb{Q}(\sqrt[3]{17})$.
4. Với những $m > 1$ nào không có ước lập phương thì chỉ số của $\sqrt[3]{m}$ bằng $1$?
:::
