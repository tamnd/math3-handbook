---
title: "Đại số hóa lời sấm"
source: content/D14-computational-complexity/09-barriers/07-barr-algebrization.md
source_hash: "dbac425a"
translator: agent
reviewed_by: ""
---

Định lý Shamir trong Chương 10 nói rằng $\mathrm{PSPACE}$ có các chứng minh tương tác. Chứng minh của nó không tương đối hóa được. Nó thay một công thức bằng một đa thức và hỏi các giá trị tại những điểm không phải là các từ gồm $0$ và $1$. Năm 2009, S. Aaronson và A. Wigderson đặt câu hỏi liệu công cụ mới này có đủ cho $\mathrm{P} \neq \mathrm{NP}$ hay không [@aaronsonwigderson2009]. Để làm phép thử, ta cho một máy nhiều hơn một lời sấm: máy còn được hỏi một đa thức mở rộng lời sấm.

## Các đa thức mở rộng một lời sấm

Ta cần mọi trường hữu hạn. Cho $p$ là một số nguyên tố và $\mu$ là một đa thức monic bất khả quy trên $\mathbb{F}_p$. Cặp $(p, \mu)$ đại diện cho trường $K = \mathbb{F}_p[t]/(\mu)$. Các phần tử của trường là các danh sách gồm $\deg \mu$ số dư modulo $p$. Với $\mu = t$, đó chính là $\mathbb{F}_p$. Mỗi trường hữu hạn đẳng cấu với một trường $K$ như vậy. Các chữ cái $0$ và $1$ của một từ là các phần tử $0$ và $1$ của $K$.

::: definition def:barr-extension (Mở rộng bậc thấp) {lean="none: Mathlib chưa có máy có lời sấm; các đa thức là MvPolynomial"}
Cho $A \subseteq \{0, 1\}^*$. Một [[low-degree-extension|**mở rộng bậc thấp**]] $\tilde A$ của $A$ cho, với mỗi $n \geq 0$ và mỗi trường $K$ như trên, một đa thức $\tilde A_{n, K}$ theo $n$ biến trên $K$, sao cho

1. bậc theo mỗi biến không quá $2$;
2. với mỗi từ $w \in \{0, 1\}^n$, giá trị $\tilde A_{n,K}(w)$ bằng $1$ nếu $w \in A$ và bằng $0$ nếu $w \notin A$.

Một *câu hỏi* tới $\tilde A$ là một từ $\langle p, \mu, x_1, \dots, x_n \rangle$ với $x_i \in K$, trong đó mọi số dư được viết ở hệ nhị phân. Nếu một máy hỏi, thì câu trả lời $\tilde A_{n,K}(x_1, \dots, x_n)$ thay cho câu hỏi trên băng câu hỏi trong một bước. Một từ không phải là câu hỏi nhận từ rỗng làm câu trả lời.
:::

Aaronson và Wigderson cho phép một hằng số bất kỳ thay cho $2$.

Có nhiều mở rộng như vậy. Các đa thức cho các $n$ và $K$ khác nhau không liên quan gì đến nhau ở ngoài các từ. Các lớp $\mathrm{P}^{\tilde A}$, $\mathrm{NP}^{\tilde A}$, v.v. được định nghĩa như với một lời sấm. Trong thời gian đa thức, một máy có thể dùng các trường có đến $2^{q(n)}$ phần tử, với một đa thức $q$. Một câu hỏi tại một từ trả lại lời sấm $A$, nên $\mathrm{P}^A \subseteq \mathrm{P}^{\tilde A}$ và $\mathrm{NP}^A \subseteq \mathrm{NP}^{\tilde A}$.

Có một mở rộng đơn giản nhất. Với $w \in \{0, 1\}^n$, đặt
$$ \delta_w(x) = \prod_{w_i = 1} x_i \prod_{w_i = 0} (1 - x_i) , \qquad \tilde A_{n,K}(x) = \sum_{w \in A, \, |w| = n} \delta_w(x) . $$ {#eq:barr-multilinear}
Đa thức $\delta_w$ bằng $1$ tại $w$ và bằng $0$ tại mọi từ khác. Mọi đa thức này đều *đa tuyến tính*: bậc theo mỗi biến không quá $1$. Một đa thức đa tuyến tính được xác định bởi các giá trị của nó tại $2^n$ từ. Thật vậy, mỗi cách chọn các giá trị đến từ một tổng của các $\delta_w$, và không gian các đa thức đa tuyến tính có số chiều $2^n$, một chiều cho mỗi tích của các biến khác nhau. Vậy ánh xạ đến các giá trị là một toàn ánh giữa hai không gian có cùng số chiều, nên nó là một song ánh.

::: example ex:barr-five (Hai bit trên trường có năm phần tử)
Cho $f$ có các giá trị $f_{00}, f_{01}, f_{10}, f_{11} \in \mathbb{F}_5$ tại bốn từ. Mở rộng đa tuyến tính $q$ là
$$ q(x) = (1 - x_1)(1 - x_2) f_{00} + (1 - x_1) x_2 f_{01} + x_1 (1 - x_2) f_{10} + x_1 x_2 f_{11} . $$
Tại $(3, 3)$ ta có $1 - 3 = 3$, và mỗi trọng số trong bốn trọng số là $3 \cdot 3 = 4$. Vậy $q(3, 3) = 4 \, (f_{00} + f_{01} + f_{10} + f_{11})$. Một câu hỏi cho tổng của cả bốn giá trị modulo $5$.
:::

Chương trình tính một giá trị như vậy cho một số nguyên tố `p`. Lát cắt `f` chứa $2^n$ giá trị theo thứ tự của các số nhị phân, và `x` là điểm. Ở mỗi vòng, một biến nhận giá trị của nó, và danh sách ngắn đi một nửa.

```go file=examples/D14/barriers/extension.go region=extend
// Extend returns the value at x of the multilinear polynomial over F_p with the values f on the
// words. The entry f[i] belongs to the word that writes i in binary with len(x) letters.
func Extend(p int, f, x []int) int {
    v := slices.Clone(f)
    for _, a := range x {
        h := len(v) / 2
        for i := range h {
            v[i] = (v[i] + a*(v[h+i]-v[i]+p)) % p
        }
        v = v[:h]
    }
    return v[0]
}
```

## Các phát biểu đại số hóa được

::: definition def:barr-algebrize (Đại số hóa lời sấm) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $\mathcal{C}$ và $\mathcal{D}$ là hai lớp được định nghĩa bằng máy hoặc bằng mạch.

1. Phát biểu $\mathcal{C} \subseteq \mathcal{D}$ *đại số hóa được* nếu $\mathcal{C}^A \subseteq \mathcal{D}^{\tilde A}$ với mỗi tập $A$ và mỗi mở rộng bậc thấp $\tilde A$ của $A$.
2. Phát biểu $\mathcal{C} \not\subseteq \mathcal{D}$ *đại số hóa được* nếu $\mathcal{C}^{\tilde A} \not\subseteq \mathcal{D}^A$ với mỗi tập $A$ và mỗi mở rộng bậc thấp $\tilde A$ của $A$.
:::

Chỉ một vế được hỏi đa thức. Đó là vế làm cho phát biểu dễ được thỏa mãn hơn. Phép thử này được gọi là [[algebrization|**đại số hóa lời sấm**]] (algebrization). Giả sử $\mathcal{C} \subseteq \mathcal{D}$ đúng với mọi lời sấm và $\mathcal{D}^A \subseteq \mathcal{D}^{\tilde A}$. Khi đó $\mathcal{C}^A \subseteq \mathcal{D}^A \subseteq \mathcal{D}^{\tilde A}$, nên phát biểu đại số hóa được. Tương tự, một phép tách $\mathcal{C} \not\subseteq \mathcal{D}$ đúng với mọi lời sấm thì đại số hóa được, nếu $\mathcal{C}^A \subseteq \mathcal{C}^{\tilde A}$. Vì vậy phép thử mới yếu hơn, và nhiều chứng minh vượt qua nó hơn.

## Không câu trả lời nào đại số hóa được

Chứng minh của Baker, Gill và Solovay giấu một từ mà máy không hỏi. Bây giờ máy hỏi các điểm ở bất kỳ đâu trong $K^n$, và mỗi giá trị phụ thuộc vào toàn bộ đa thức. Bổ đề sau vẫn giấu được một từ. Đó là một phép đếm số chiều.

::: lemma lem:barr-hide (Một từ được giấu khỏi mọi trường) {lean="none: đại số tuyến tính trên nhiều trường cùng lúc; các phần riêng có trong Mathlib"}
Cho $n \geq 1$. Với mỗi trường $K$, cho $Q_K \subseteq K^n$ là một tập hữu hạn, và giả sử mọi tập này gộp lại có ít hơn $2^n$ phần tử. Khi đó có một từ $w \in \{0, 1\}^n$ có tính chất sau với mọi $K$ cùng một lúc. Có một đa thức $r_K$ trên $K$, có bậc không quá $2$ theo mỗi biến, bằng $1$ tại $w$, bằng $0$ tại mọi từ khác, và bằng $0$ trên $Q_K$.
:::

::: proof
Cố định $K$. Các đa thức đa tuyến tính tạo thành một không gian có số chiều $2^n$, và chúng tương ứng với các giá trị của chúng tại các từ, như ta đã thấy ở trên. Gọi $U_K$ là không gian con gồm các đa thức bằng $0$ trên $Q_K$. Mỗi điểm cho một phương trình tuyến tính, nên $\dim U_K \geq 2^n - |Q_K|$.

Gọi $Z_K$ là tập các từ mà tại đó *mọi* đa thức của $U_K$ đều bằng $0$. Một phần tử của $U_K$ được xác định bởi các giá trị của nó tại các từ còn lại, nên $\dim U_K \leq 2^n - |Z_K|$. Gộp lại, $|Z_K| \leq |Q_K|$.

Vậy các tập $Z_K$ gộp lại có ít hơn $2^n$ từ. Lấy một từ $w$ không thuộc $Z_K$ nào. Với mỗi $K$ có một $q \in U_K$ với $q(w) \neq 0$. Đặt $r_K = q(w)^{-1} \, q \, \delta_w$. Tích của hai đa thức đa tuyến tính này có bậc không quá $2$ theo mỗi biến. Nó bằng $0$ trên $Q_K$ nhờ $q$. Tại các từ, nó có các giá trị của $\delta_w$ nhờ thừa số $q(w)^{-1}$.
:::

::: example ex:barr-three (Ba câu hỏi trên trường có năm phần tử)
Cho $n = 2$, và cho một máy hỏi các điểm $(3, 3)$, $(2, 4)$ và $(0, 3)$ trên $\mathbb{F}_5$. Đa thức
$$ q = 1 + 2 x_1 + 3 x_2 + x_1 x_2 $$
bằng không tại cả ba điểm, vì các giá trị là $25$, $25$ và $10$. Tại các từ $00, 01, 10, 11$, nó có các giá trị $1, 4, 3, 2$. Vậy mỗi từ đều có thể được giấu. Với $w = 01$ ta có $q(w)^{-1} = 4$, và
$$ r = 4 \, q \, (1 - x_1) \, x_2 $$
bằng $1$ tại $01$, và bằng $0$ tại ba từ còn lại và tại ba câu hỏi (@fig:barr-extension). Đối với máy, tập $\{01\}$ trông giống như tập rỗng.
:::

::: figure fig:barr-extension {fig=d14-barr-extension width=0.95}
Mặt phẳng $\mathbb{F}_5^2$ với các giá trị của hai đa thức. Cả hai đều bằng $1$ tại $01$ và bằng $0$ tại ba từ còn lại, là các ô có khung ở góc dưới bên trái. Bên trái là mở rộng đa tuyến tính $\delta_{01}$. Bên phải là đa thức $r$ của @ex:barr-three, có bậc $2$ theo mỗi biến. Các vòng tròn đánh dấu ba câu hỏi, và tại đó $r$ bằng $0$.
:::

::: theorem thm:barr-algebrization (Aaronson và Wigderson) {lean="none: Mathlib chưa có các lớp thời gian"}
1. Có một tập $A$ và một mở rộng bậc thấp $\tilde A$ của $A$ với $\mathrm{NP}^A \not\subseteq \mathrm{P}^{\tilde A}$.
2. Có một tập $A$ và một mở rộng bậc thấp $\tilde A$ của $A$ với $\mathrm{NP}^{\tilde A} \subseteq \mathrm{P}^A$.

Vậy cả $\mathrm{NP} \subseteq \mathrm{P}$ lẫn $\mathrm{NP} \not\subseteq \mathrm{P}$ đều không đại số hóa được.
:::

::: proof (của Phần 1)
Như trong @sec:phie-two-oracles, cho $P_1, P_2, \dots$ là một danh sách mọi máy tất định hỏi một mở rộng bậc thấp, với các đồng hồ $p_1, p_2, \dots$. Ta dựng $A$ và $\tilde A$ theo các giai đoạn, sao cho không $P_i$ nào quyết định $L_A = \{ 1^n : A \text{ có một từ có độ dài } n \}$. Tập này thuộc $\mathrm{NP}^A$.

Lúc đầu $A = \emptyset$, và mọi đa thức đều bằng $0$. Ở giai đoạn $i$, chọn $n_i$ với các điều kiện của @eq:phie-stage: nó lớn hơn $n_{i-1}$ và mọi $p_j(n_j)$ với $j < i$, và $p_i(n_i) < 2^{n_i}$. Chạy $P_i$ trên $1^{n_i}$ với các đa thức hiện có.

- Nếu $P_i$ chấp nhận, không thay đổi gì.
- Nếu $P_i$ bác bỏ, gọi $Q_K$ là tập các điểm trong $K^{n_i}$ mà máy đã hỏi trên trường $K$. Mọi tập này gộp lại có không quá $p_i(n_i) < 2^{n_i}$ phần tử. Lấy $w$ và các đa thức $r_K$ của @lem:barr-hide. Đưa $w$ vào $A$, và đặt $\tilde A_{n_i, K} = r_K$ với mọi $K$.

Sau thay đổi này, mọi đa thức vẫn mở rộng $A$. Lần chạy của $P_i$ trên $1^{n_i}$ vẫn như cũ. Các câu hỏi của nó theo $n_i$ biến đã có câu trả lời $0$ và vẫn có câu trả lời đó, và bằng quy nạp theo các bước, nó đặt cùng những câu hỏi như trước. Các giai đoạn sau chỉ thay đổi các đa thức theo nhiều hơn $p_i(n_i)$ biến. Một câu hỏi về các đa thức đó có nhiều hơn $p_i(n_i)$ chữ cái, nên lần chạy này không đặt câu hỏi nào như vậy.

Với $A$ và $\tilde A$ cuối cùng, máy $P_i$ sai trên $1^{n_i}$: nó chấp nhận nếu $A$ không có từ nào có độ dài $n_i$, và nó bác bỏ nếu $A$ có một từ như vậy. Vậy $L_A \notin \mathrm{P}^{\tilde A}$.
:::

::: proof (của Phần 2)
Cho $A = \mathrm{TQBF}$, và cho $\tilde A$ là mở rộng đa tuyến tính của @eq:barr-multilinear trên mỗi $K$. Ta chỉ ra rằng $\tilde A$ tính được trong không gian đa thức. Cho một từ, trước hết kiểm tra rằng nó là một câu hỏi. Để làm việc đó, thử mọi ước có thể có của $p$ và của $\mu$. Sau đó xét lần lượt mọi từ $w \in \{0, 1\}^n$. Với mỗi $w$, quyết định $w \in \mathrm{TQBF}$ có đúng hay không (@thm:spcx-tqbf). Nếu đúng, tính $\delta_w(x)$ bằng $n$ phép nhân trong $K$ và cộng nó vào tổng. Chỉ một phần tử cho tổng và một phần tử cho tích nằm lại trên băng, và độ dài của một phần tử là đa thức theo độ dài của câu hỏi.

Một máy cho một tập trong $\mathrm{NP}^{\tilde A}$ chạy trong thời gian đa thức, nên các câu hỏi của nó có độ dài đa thức. Một máy tất định xét lần lượt mọi nhánh và tự tính mọi câu trả lời, trong không gian đa thức. Vậy $\mathrm{NP}^{\tilde A} \subseteq \mathrm{PSPACE}$. Theo @thm:phie-baker-gill-solovay, $\mathrm{PSPACE} = \mathrm{P}^{\mathrm{TQBF}} = \mathrm{P}^A$.
:::

## Vì sao chứng minh dùng bậc 2

Nếu chỉ dùng các đa thức đa tuyến tính, thì chứng minh này của phần thứ nhất không còn đúng, vì tập $L_A$ trở nên dễ. Aaronson và Wigderson chứng minh phần thứ nhất cả cho các mở rộng đa tuyến tính, với một tập khác và một phương pháp khác [@aaronsonwigderson2009]. Trong @ex:barr-five, điểm $(3, 3)$ là $(\frac12, \frac12)$, vì $2 \cdot 3 = 1$ trong $\mathbb{F}_5$.

::: proposition prop:barr-point (Một điểm cho cả tổng) {lean="none: một tổng hữu hạn của các tích; Mathlib chưa có máy có lời sấm"}
Cho $q$ là một đa thức đa tuyến tính theo $n \geq 1$ biến trên $\mathbb{F}_p$ với một số nguyên tố lẻ $p$. Khi đó
$$ q \big( \tfrac12, \dots, \tfrac12 \big) = 2^{-n} \sum_{w \in \{0, 1\}^n} q(w) . $$
Vì vậy nếu $\tilde A$ là mở rộng đa tuyến tính của $A$, thì $L_A = \{ 1^n : A \text{ có một từ có độ dài } n \}$ thuộc $\mathrm{P}^{\tilde A}$, với mỗi tập $A$.
:::

::: proof
Ta có $q = \sum_w q(w) \, \delta_w$, và mỗi $\delta_w$ có giá trị $2^{-n}$ tại điểm này, vì $1 - \frac12 = \frac12$.

Gọi $a \leq 2^n$ là số từ có độ dài $n$ trong $A$. Với một số nguyên tố lẻ $p$, một câu hỏi cho $2^{-n} a$ modulo $p$, nên nó cho biết $p$ có chia hết $a$ hay không. Hỏi điều này cho $n$ số nguyên tố lẻ đầu tiên. Tích của chúng ít nhất là $3^n > 2^n$. Vậy tất cả chúng đều chia hết $a$ chỉ khi $a = 0$. Theo @lem:spcx-primes, các số nguyên tố này bị chặn bởi một đa thức theo $n$, và phép chia thử tìm ra chúng. Với $n = 0$, một câu hỏi tới $\tilde A_{0,K}$ là đủ.
:::

Một trường có đặc số $2$ không có điểm $\frac12$. Với một trường như vậy, mệnh đề không nói gì. Bổ đề không có ngoại lệ cho các trường này, vì nó không bao giờ chia cho $2$.

::: pitfall pit:barr-algebrize (Một lớp không có đa thức)
Trong $\mathrm{P}^{\tilde A}$, đa thức mở rộng lời sấm $A$. Nó không mở rộng tập mà máy quyết định. Dấu ngã thuộc về $A$ và không thuộc về gì khác.
:::

::: check chk:barr-algebrization
1. Tính mở rộng đa tuyến tính của $f(x_1, x_2) = x_1 \vee x_2$ tại điểm $(3, 3)$ trên $\mathbb{F}_5$, theo hai cách.
2. Trong chứng minh Phần 1 của @thm:barr-algebrization, vì sao một từ $w$ phải dùng được cho mọi trường?
3. Vì sao chứng minh Phần 1 không dùng được với đa thức đa tuyến tính $\delta_w$ thay cho $r_K$?
:::
