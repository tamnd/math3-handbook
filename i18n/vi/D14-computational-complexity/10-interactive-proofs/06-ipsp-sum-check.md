---
title: "Giao thức kiểm tra tổng"
source: content/D14-computational-complexity/10-interactive-proofs/06-ipsp-sum-check.md
source_hash: "1ac92d97"
translator: agent
reviewed_by: ""
---

## Lần lượt từng hướng

Cho $p$ là một số nguyên tố, cho $g$ là một đa thức trên $\mathbb{F}_p$ theo $x_1, \dots, x_n$, và xét tổng các giá trị của $g$ tại các đỉnh của một hình lập phương,
$$ \sum_{x_1 \in \{0,1\}} \sum_{x_2 \in \{0,1\}} \cdots \sum_{x_n \in \{0,1\}} g(x_1, \dots, x_n) . $$ {#eq:ipsp-sum}
Một bên chứng minh khẳng định rằng tổng này là $c$. Bộ kiểm chứng chỉ có thời gian để tính $g$ tại một vài điểm.

Giữ biến thứ nhất và lấy tổng theo các biến khác. Ta được một đa thức một biến,
$$ s_1(X) = \sum_{x_2, \dots, x_n \in \{0,1\}} g(X, x_2, \dots, x_n) . $$
Tổng trong @eq:ipsp-sum là $s_1(0) + s_1(1)$. Nếu $g$ có bậc nhỏ theo $x_1$, thì $s_1$ được cho bởi một ít hệ số, và bên chứng minh có thể gửi các hệ số đó. Bộ kiểm chứng kiểm tra $s_1(0) + s_1(1) = c$. Nhưng hai đa thức khác nhau có bậc nhiều nhất là $d$ trùng nhau tại không quá $d$ điểm. Vậy để xem đây có phải là $s_1$ đúng hay không, bộ kiểm chứng chọn một điểm ngẫu nhiên $r_1$ và yêu cầu một chứng minh rằng $s_1(r_1)$ là đúng. Đây lại là một tổng có dạng @eq:ipsp-sum, cho $g(r_1, x_2, \dots, x_n)$ và với số số hạng giảm một nửa. @fig:ipsp-sum-check cho thấy các bước đầu tiên.

::: figure fig:ipsp-sum-check {fig=d14-ipsp-sum-check width=1}
Các giá trị của một đa thức tại các đỉnh của một hình lập phương trong @ex:ipsp-sum, được cộng lần lượt theo từng hướng. Bộ kiểm chứng thay hướng $x_1$ bằng một điểm ngẫu nhiên $r_1$.
:::

::: theorem thm:ipsp-sum-check (Kiểm tra tổng) {lean="none: Mathlib có cận cho số nghiệm của một đa thức, nhưng chưa có giao thức"}
Cho $g$ là một đa thức trên $\mathbb{F}_p$ có $n$ biến với bậc nhiều nhất là $d$ theo mỗi biến, $d \geq 1$, và cho $c \in \mathbb{F}_p$. Có một giao thức với $n$ vòng và đồng xu công khai. Bộ kiểm chứng chọn $n$ phần tử ngẫu nhiên của $\mathbb{F}_p$, tính $g$ tại một điểm, và ngoài ra chỉ thực hiện một số bước đa thức theo $n$, $d$ và $\log p$.

1. Nếu tổng @eq:ipsp-sum là $c$, thì bên chứng minh trung thực làm cho bộ kiểm chứng chấp nhận với xác suất $1$.
2. Nếu tổng không phải là $c$, thì với mỗi bên chứng minh, bộ kiểm chứng chấp nhận với xác suất nhiều nhất là $\frac{nd}{p}$.
:::

Đây là [[sum-check-protocol|**giao thức kiểm tra tổng**]] của C. Lund, L. Fortnow, H. Karloff và N. Nisan [@lund1992].

::: proof
*Giao thức.* Đặt $c_0 = c$. Trong vòng $i$, các điểm $r_1, \dots, r_{i-1}$ đã biết, và khẳng định hiện tại là đa thức
$$ s_i(X) = \sum_{x_{i+1}, \dots, x_n \in \{0,1\}} g(r_1, \dots, r_{i-1}, X, x_{i+1}, \dots, x_n) $$ {#eq:ipsp-partial}
thỏa mãn $s_i(0) + s_i(1) = c_{i-1}$. Bên chứng minh gửi $d + 1$ hệ số của một đa thức $\tilde{s}_i$. Bộ kiểm chứng bác bỏ nếu đó không phải là $d + 1$ phần tử của $\mathbb{F}_p$, hoặc nếu $\tilde{s}_i(0) + \tilde{s}_i(1) \neq c_{i-1}$. Nếu không, bộ kiểm chứng chọn ngẫu nhiên $r_i$, gửi đi, và đặt $c_i = \tilde{s}_i(r_i)$. Sau vòng $n$, bộ kiểm chứng chấp nhận nếu $g(r_1, \dots, r_n) = c_n$.

*Tính đầy đủ.* Nếu khẳng định là đúng, bên chứng minh trung thực gửi $\tilde{s}_i = s_i$. Theo @eq:ipsp-partial, $s_{i+1}(0) + s_{i+1}(1) = s_i(r_i) = c_i$, nên mỗi phép kiểm tra đều đạt, và $s_n(r_n) = g(r_1, \dots, r_n)$.

*Tính đúng đắn.* Ta nói $c_i$ là *đúng* nếu đó là tổng của $g(r_1, \dots, r_i, x_{i+1}, \dots, x_n)$ theo mọi $x_{i+1}, \dots, x_n \in \{0, 1\}$. Khẳng định $c_0$ là sai. Nếu bộ kiểm chứng chấp nhận, thì $c_n$ là đúng. Vậy trong một vòng $i$ nào đó, khẳng định $c_{i-1}$ là sai và $c_i$ là đúng. Khi đó
$$ \tilde{s}_i(0) + \tilde{s}_i(1) = c_{i-1} \neq s_i(0) + s_i(1) , \qquad \tilde{s}_i(r_i) = s_i(r_i) . $$
Phần thứ nhất cho thấy $\tilde{s}_i - s_i$ không phải là đa thức không. Đa thức này có bậc nhiều nhất là $d$, nên có nhiều nhất $d$ nghiệm. Bên chứng minh cố định $\tilde{s}_i$ trước khi thấy $r_i$. Vậy dù trước đó đã xảy ra điều gì, phần thứ hai có xác suất nhiều nhất là $\frac dp$. Cận hợp theo $n$ vòng cho $\frac{nd}{p}$.
:::

*Các phần tử ngẫu nhiên từ đồng xu.* Lấy một khối gồm $\ell \geq 2 \log p$ đồng xu làm một số và rút gọn số đó theo môđun $p$. Một thặng dư đến từ nhiều nhất $\frac{2^\ell}{p} + 1$ khối, nên xác suất của thặng dư này nhiều nhất là $\frac1p + 2^{-\ell} \leq \frac2p$. Với các điểm như vậy, mọi cận của mục này và của mục tiếp theo tăng lên nhiều nhất $2$ lần. Các hằng số dưới đây đã chừa chỗ cho việc đó.

## Một công thức trở thành một đa thức

Phép [[arithmetization|**số học hóa**]] một công thức thay các giá trị chân lý bằng các số, với $1$ cho đúng và $0$ cho sai. Biến $x_i$ vẫn là $x_i$, và
$$ \lnot a \mapsto 1 - a , \qquad a \land b \mapsto a b , \qquad a \lor b \mapsto a + b - ab = 1 - (1-a)(1-b) . $$ {#eq:ipsp-arithmetic}
Kết quả $\hat\varphi$ là một đa thức có giá trị của $\varphi$ tại mỗi điểm của $\{0, 1\}^n$. Đa thức này cũng có giá trị tại mọi điểm khác của $\mathbb{F}_p^n$. Một mệnh đề tuyển đóng góp bậc $1$ theo mỗi biến có trong mệnh đề đó, nếu không có biến nào xuất hiện hai lần. Vậy với một CNF có $m$ mệnh đề tuyển, $\hat\varphi$ có bậc nhiều nhất là $m$ theo mỗi biến. Bộ kiểm chứng thay các số vào rồi tính, và không khai triển tích.

Số phép gán thỏa mãn $\varphi$ là tổng @eq:ipsp-sum với $g = \hat\varphi$, lấy theo môđun $p$.

::: example ex:ipsp-sum (Một lần chạy theo môđun 101)
Cho $\varphi = (x_1 \lor x_2) \land (\lnot x_1 \lor x_3)$. Đa thức của công thức này là
$$ \hat\varphi = (x_1 + x_2 - x_1 x_2)(1 - x_1 + x_1 x_3) . $$
Với $x_1 = 0$, đa thức này là $x_2$, và với $x_1 = 1$, đa thức này là $x_3$. Vậy tổng trên hình lập phương là $2 + 2 = 4$. Cho $p = 101$. Bên chứng minh trung thực gửi $s_1 = 2 + x - x^2$, và quả thật $s_1(0) + s_1(1) = 4$. Với các điểm $7$, $20$ và $55$, lần chạy diễn ra như sau:

| Vòng | Thông điệp | Tổng các giá trị tại $0$ và $1$ | Điểm | Khẳng định mới |
| --- | --- | --- | --- | --- |
| 1 | $2 + x - x^2$ | $4$ | $7$ | $-40 = 61$ |
| 2 | $-35 + 30x$ | $-40 = 61$ | $20$ | $565 = 60$ |
| 3 | $72 - 84x$ | $60$ | $55$ | $-4548 = 98$ |

Cuối cùng, bộ kiểm chứng tính
$$ \hat\varphi(7, 20, 55) = (7 + 20 - 140)(1 - 7 + 385) = (-113) \cdot 379 = 98 $$
theo môđun $101$, và chấp nhận.

Bây giờ một bên chứng minh gian dối khẳng định tổng là $5$. Thông điệp $2 + x - x^2$ sẽ không qua được phép kiểm tra đầu tiên, nên bên này gửi chẳng hạn $2 + 3x - 2x^2$, có các giá trị $2$ và $3$ (@fig:ipsp-cheat). Đa thức này chỉ trùng với đa thức đúng tại $x = 0$ và $x = 2$. Điểm $7$ cho khẳng định sai $26$ thay cho $61$.
:::

::: figure fig:ipsp-cheat {fig=d14-ipsp-cheat width=0.9}
Thông điệp đúng của vòng đầu tiên và thông điệp của một bên chứng minh gian dối trong @ex:ipsp-sum, vẽ trên các số thực. Hai đa thức trùng nhau tại hai điểm. Một điểm ngẫu nhiên của $\mathbb{F}_{101}$ là một trong hai điểm này với xác suất $\frac{2}{101}$.
:::

## Chương trình

Một `Field` là một số nguyên tố $p$ cùng với các phép toán theo môđun $p$: hàm `Norm` cho thặng dư, và `At(s, x)` cho giá trị tại `x` của đa thức có các giá trị tại $0, 1, \dots$ là các số trong `s`. Vậy ở đây một thông điệp có $d + 1$ giá trị thay cho $d + 1$ hệ số, và với $p > d$ các giá trị này mang cùng một thông tin. Một `Poly` có cận `Deg[i]` cho bậc theo mỗi biến và hàm `At` cho các giá trị. Một `Prover` nhận các điểm trước đó và khẳng định hiện tại.

```go file=examples/D14/interactive/interactive.go region=sumcheck
// Poly is a polynomial in len(Deg) variables over F_p. Deg[i] bounds its degree in the variable i.
type Poly struct {
    Deg []int
    At  func(point []int64) int64
}

// Prover returns the message of a round: the values at 0, 1, ..., Deg[i] of a polynomial. The number of
// the round is i = len(r), and r has the points of the rounds before. The present claim is c.
type Prover func(r []int64, c int64) []int64

// SumCheck checks the claim that the values of g at all points with coordinates 0 and 1 have the sum c.
// It returns the answer, the points and the claims, the first claim included.
func SumCheck(p Field, g Poly, c int64, prove Prover, rng *rand.Rand) (ok bool, r, claims []int64) {
    claims = []int64{c}
    for _, d := range g.Deg {
        s := prove(r, c)
        if len(s) != d+1 || p.Norm(s[0]+s[1]) != c {
            return false, r, claims
        }
        x := rng.Int64N(int64(p)) // the coins of this round
        c = p.At(s, x)
        r, claims = append(r, x), append(claims, c)
    }
    return g.At(r) == c, r, claims
}
```

Hàm `Honest` trong cùng gói tạo ra bên chứng minh trung thực, bên này cộng $2^{n-i}$ số hạng của @eq:ipsp-partial. Hàm `Liar` tạo ra một bên chứng minh có các thông điệp qua được mỗi phép kiểm tra. Hàm này chọn ngẫu nhiên các điểm mà tại đó hai đa thức trùng nhau, nhiều nhất mà bậc cho phép, và đôi khi hai trong số các điểm được chọn bằng nhau. Trong $100$ lần chạy với khẳng định $5$ và một hạt giống cố định, bên chứng minh gian dối bị phát hiện $95$ lần. Định lý cho phép bên này thắng với xác suất nhiều nhất là $\frac{3 \cdot 2}{101} < 0.06$. Trong @exr:ipsp-liar, bạn tính cơ hội lớn nhất của một bên chứng minh gian dối.

## Đếm các phép gán

Theo môđun $p$, các số đếm $0$ và $p$ trông giống nhau. Nhiều số nguyên tố cùng nhau chứng minh được một số đếm.

::: theorem thm:ipsp-sharp-sat (Lund, Fortnow, Karloff, Nisan) {lean="none: một mệnh đề về các công thức và các giao thức"}
Tập tất cả các cặp $\langle \varphi, c \rangle$, trong đó $\varphi$ là một công thức 3-CNF và $c$ đúng bằng số phép gán thỏa mãn $\varphi$, thuộc $\mathrm{IP}$, với đồng xu công khai và tính đầy đủ với xác suất $1$.
:::

::: proof
Gọi $N$ là độ dài của đầu vào, và cho $\varphi$ có $n \geq 1$ biến và $m$ mệnh đề tuyển. Bỏ các literal lặp lại trong một mệnh đề tuyển, và bỏ mỗi mệnh đề tuyển chứa một biến cùng với phủ định của biến đó. Việc này không thay đổi giá trị nào. Bây giờ $n, m \leq N$, và $\hat\varphi$ có bậc nhiều nhất là $N$ theo mỗi biến. Nếu $c > 2^n$, bộ kiểm chứng bác bỏ.

*Các số nguyên tố.* Bộ kiểm chứng tìm $n$ số nguyên tố nhỏ nhất lớn hơn $6 N^2$ bằng phép chia thử. Theo @lem:spcx-primes với $64 N^3$, có ít nhất
$$ \frac{64 N^3}{\log (128 N^3)} = \frac{64 N^3}{7 + 3 \log N} \geq 7 N^2 $$
số nguyên tố không vượt quá $128 N^3$. Nhiều nhất $6N^2$ số trong đó không lớn hơn $6N^2$, và $7N^2 - 6N^2 \geq n$. Vậy mọi số nguyên tố cần tìm đều không vượt quá $128 N^3$, và phép chia thử mất thời gian đa thức.

*Giao thức.* Với từng số nguyên tố, lần lượt số này sau số kia, hai bên chạy giao thức kiểm tra tổng cho $\hat\varphi$ theo môđun $p$ và khẳng định $c \bmod p$. Mỗi lần chạy có $n$ vòng, nên bên chứng minh biết một lần chạy bắt đầu ở đâu. Bộ kiểm chứng chấp nhận nếu mọi lần chạy đều chấp nhận.

*Tính đầy đủ.* Nếu $c$ là đúng, thì $c$ là đúng theo môđun mỗi số nguyên tố.

*Tính đúng đắn.* Cho $c$ là sai và gọi $c'$ là số đúng. Khi đó $0 < |c - c'| \leq 2^n$. Tích của $n$ số nguyên tố lớn hơn $2^n$, nên tích này không là ước của $c - c'$. Các số nguyên tố khác nhau, nên có một số trong đó không là ước của $c - c'$. Với số nguyên tố này, khẳng định là sai, và theo @thm:ipsp-sum-check, lần chạy ứng với số này chấp nhận với xác suất nhiều nhất là
$$ 2 \cdot \frac{n N}{p} \leq \frac{2 N^2}{6 N^2} = \frac13 , $$
trong đó thừa số $2$ dành cho các điểm ngẫu nhiên lấy từ đồng xu.
:::

::: pitfall pit:ipsp-small-prime (Một trường quá nhỏ)
Cận $\frac{nd}{p}$ không có giá trị gì nếu $p \leq nd$. Hãy tính $nd$ trước rồi mới chọn $p$.
:::

::: corollary cor:ipsp-ph (Hệ phân cấp có chứng minh tương tác) {lean="none: Mathlib chưa có các lớp như vậy"}
Ta có $\mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{IP}$. Vậy $\mathrm{PH} \subseteq \mathrm{IP}$, và mỗi tập trong $\mathrm{coNP}$ có một chứng minh tương tác.
:::

::: proof
Cho một máy $M$ quyết định $A$ trong thời gian đa thức với các câu hỏi đặt cho một hàm $g \in \mathrm{\#P}$ (@def:shrp-reductions). Trên các đầu vào có độ dài $n$, máy đặt nhiều nhất $t = t(n)$ câu hỏi, $t \geq 1$, và các câu hỏi sau có thể phụ thuộc vào các câu trả lời trước. Bộ kiểm chứng tự chạy $M$. Khi $M$ hỏi $g(w)$, bộ kiểm chứng tính một công thức 3-CNF $\varphi_w$ có đúng $g(w)$ phép gán thỏa mãn (@thm:shrp-sharp-sat). Bên chứng minh gửi một số $c$ và chứng minh $\langle \varphi_w, c \rangle$ bằng giao thức của @thm:ipsp-sharp-sat. Hai bên lặp lại chứng minh này cho cùng số $c$ với các đồng xu mới, tổng cộng $\lceil \log 3t \rceil$ lần. Bên chứng minh biết $M$, $x$ và các số trước đó của mình, nên biết $w$ và biết đang ở chỗ nào trong cuộc trao đổi. Bộ kiểm chứng bác bỏ nếu một lần chạy không đạt. Nếu không, bộ kiểm chứng đưa $c$ cho $M$ làm câu trả lời và đi tiếp. Cuối cùng, bộ kiểm chứng chấp nhận nếu $M$ chấp nhận.

Với $x \in A$, bên chứng minh trung thực luôn thuyết phục được bộ kiểm chứng. Cho $x \notin A$. Nếu mỗi số $c$ được chấp nhận đều đúng, thì $M$ nhận được các câu trả lời đúng và bác bỏ. Với mỗi câu hỏi, dù trước đó đã xảy ra điều gì, một số $c$ sai được chấp nhận với xác suất nhiều nhất là $3^{-\lceil \log 3t \rceil} \leq \frac{1}{3t}$. Vậy xác suất để có một số sai được chấp nhận ở ít nhất một câu hỏi nhiều nhất là $\frac13$.

Theo @thm:shrp-toda, $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}}$, và $\mathrm{coNP} \subseteq \mathrm{PH}$.
:::

Với $\mathrm{coNP}$, ta không cần định lý Toda: một công thức không thỏa được khi và chỉ khi số đếm của công thức đó là $0$. Các bước của mục này, ở dạng hiện tại, không tương đối hóa được. Bộ kiểm chứng cần $\hat\varphi$ tại một điểm ngoài $\{0, 1\}^n$, còn một lời sấm chỉ trả lời các câu hỏi về các từ.

::: check chk:ipsp-sum-check
1. Trong @ex:ipsp-sum, bên chứng minh gian dối với khẳng định $5$ gửi đa thức hằng $\frac52 = 53$ theo môđun $101$. Đa thức này trùng với đa thức đúng tại bao nhiêu điểm?
2. Vì sao bộ kiểm chứng phải kiểm tra số hệ số trong mỗi thông điệp?
3. Một bên chứng minh khẳng định rằng công thức $\varphi$ với ba biến có $4 + 101$ phép gán thỏa mãn. Bước nào của @thm:ipsp-sharp-sat bác bỏ khẳng định này?
:::
