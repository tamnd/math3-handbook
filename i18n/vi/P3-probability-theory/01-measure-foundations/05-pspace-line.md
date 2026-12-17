---
title: Phân phối trên đường thẳng
source: content/P3-probability-theory/01-measure-foundations/05-pspace-line.md
source_hash: "f13f3689"
translator: agent
reviewed_by: ""
---

Đây là một phân phối được ghép từ ba mảnh. Tung một đồng xu ba mặt với các xác suất $0.3$, $0.4$ và $0.3$. Ở mặt thứ nhất, trả về giá trị $1$. Ở mặt thứ hai, trả về một điểm đều trên $[0, 2]$. Ở mặt thứ ba, trả về $2 + C$, trong đó $C$ có phân phối Cantor của mục này. Một chương trình rút $n = 20000$ giá trị với hạt giống $5$, bằng phương pháp của Mục 1.6.

::: example ex:pspace-mixed-simulation (Một mẫu từ phân phối hỗn hợp)
Trung bình chính xác là $0.3 \cdot 1 + 0.4 \cdot 1 + 0.3 \cdot 2.5 = 1.45$, và phương sai chính xác là $0.64333\ldots$ (@exr:pspace-mixture-cdf). Mẫu cho:

| đại lượng | mẫu | chính xác |
| --- | --- | --- |
| trung bình | $1.4504$ | $1.45$ |
| phương sai | $0.6454$ | $0.6433$ |
| tỉ lệ các giá trị bằng $1$ | $0.2972$ | $0.3$ |

Khoảng $30$ phần trăm các giá trị bằng đúng $1$. Không giá trị nào khác xuất hiện hai lần. Các giá trị lớn hơn $2$ chỉ lấp một phần nhỏ của $[2, 3]$: không giá trị nào rơi vào $(2 + 1/3, 2 + 2/3)$, là một phần ba của khoảng đó. Ba mảnh là các phân phối thuộc ba loại khác nhau, và mục này chỉ ra rằng mọi phân phối trên $\mathbb{R}$ đều được tạo thành từ ba loại này.
:::

## Hàm phân phối

P1 đã chỉ ra rằng hàm phân phối $F(x) = \mathbb{P}(X \le x)$ xác định phân phối của một biến ngẫu nhiên (P1, @thm:cdf-determines-distribution), và @thm:pspace-law-unique đã giải thích lý do bằng định lý π-λ. N6 cho chiều ngược lại, cho phép ta dựng các phân phối từ các hàm.

Nhắc lại (N6, @thm:omeas-stieltjes). Cho $F \colon \mathbb{R} \to [0, 1]$ không giảm và liên tục bên phải, với $F(x) \to 0$ khi $x \to -\infty$ và $F(x) \to 1$ khi $x \to \infty$. Khi đó có đúng một xác suất $\mu$ trên các tập Borel của $\mathbb{R}$ với $\mu((-\infty, x]) = F(x)$ với mọi $x$.

Vậy một phân phối trên $\mathbb{R}$ và một hàm phân phối mang cùng một dữ liệu. Các bước nhảy của $F$ là các nguyên tử của phân phối: $\mu(\{x\}) = F(x) - F(x-)$, theo tính liên tục của xác suất (P1, @thm:continuity-of-probability). Có nhiều nhất $n$ nguyên tử có khối lượng lớn hơn $1/n$, nên các nguyên tử tạo thành một tập đếm được.

::: definition def:pspace-singular-law (Ba loại phân phối)
Cho $\mu$ là một độ đo hữu hạn trên các tập Borel của $\mathbb{R}$, và cho $\lambda$ là độ đo Lebesgue.

1. Độ đo $\mu$ là *rời rạc* nếu $\mu(\mathbb{R} \setminus A) = 0$ với một tập đếm được $A$ nào đó.
2. Độ đo $\mu$ là *liên tục tuyệt đối* nếu $\mu(B) = 0$ với mỗi tập Borel $B$ có $\lambda(B) = 0$.
3. Độ đo $\mu$ là *liên tục kỳ dị* nếu $\mu(\{x\}) = 0$ với mỗi $x$ và $\mu(\mathbb{R} \setminus N) = 0$ với một tập Borel $N$ nào đó có $\lambda(N) = 0$.

Một xác suất thuộc loại thứ ba là một **phân phối liên tục kỳ dị**.
:::

Theo định lý Radon-Nikodym (N6, @thm:radn-radon-nikodym), $\mu$ liên tục tuyệt đối đúng khi nó có hàm mật độ: một hàm Borel $f \ge 0$ với $\mu(B) = \int_B f \, d\lambda$ với mọi tập Borel $B$. Hai loại đầu là các phân phối rời rạc và các phân phối liên tục của P1. Loại thứ ba là mới. Hàm phân phối của nó liên tục, nhưng nó không có hàm mật độ.

## Phân phối Cantor

Tung một đồng xu cân đối lặp đi lặp lại, với các lần tung $b_1, b_2, \ldots$ trong $\{0, 1\}$, và đặt
$$ C = \sum_{j=1}^{\infty} \frac{2 b_j}{3^j} . $$ {#eq:pspace-cantor-sum}
Các chữ số tam phân của $C$ là $2 b_1, 2 b_2, \ldots$, nên chúng đều là $0$ hoặc $2$. Phân phối của $C$ là *phân phối Cantor*. @fig:pspace-cantor cho thấy hàm phân phối của nó và tổ chức đồ của một mẫu.

::: figure fig:pspace-cantor {fig=p3-pspace-cantor width=1.0 panels=2}
Phân phối Cantor. (a) Hàm phân phối của nó là [[cantor-function|hàm Cantor]]: hàm này liên tục, tăng từ $0$ đến $1$, và là hằng trên mỗi khoảng một phần ba ở giữa bị bỏ đi. (b) Tổ chức đồ của $10000$ giá trị từ @alg:pspace-cantor, với hạt giống $4$ và $81$ khoảng chia có độ rộng $1/81$. Mọi giá trị đều rơi vào $16$ khoảng chia có giao với bước dựng thứ tư của [[cantor-set|tập Cantor]], mỗi khoảng chia chứa khoảng $625$ giá trị.
:::

::: algorithm alg:pspace-cantor (Lấy mẫu phân phối Cantor và tính hàm phân phối của nó)
1. Để rút một giá trị, tung $k$ đồng xu cân đối $b_1, \ldots, b_k$ và trả về $\sum_{j \le k} 2 b_j 3^{-j}$.
2. Để tính $F(x)$ với $x$ trong $[0, 1)$, lần lượt đọc các chữ số tam phân $a_1, a_2, \ldots$ của $x$, bắt đầu với trọng số $w = 1/2$ và tổng $f = 0$.
3. Gặp chữ số $0$, không cộng gì. Gặp chữ số $2$, cộng $w$ vào $f$. Trong cả hai trường hợp, chia đôi $w$ và đi tiếp.
4. Gặp chữ số $1$ đầu tiên thì dừng và trả về $f + w$. Sau $n$ chữ số mà không gặp chữ số $1$ nào, trả về $f$.
:::

Ở bước 1, kết quả trả về sai khác @eq:pspace-cantor-sum nhiều nhất $3^{-k}$. Bước 4 dừng tại một chữ số $1$ vì khi đó $x$ nằm trong một khoảng một phần ba ở giữa bị bỏ đi, nơi $F$ là hằng. Trong trường hợp còn lại, sai số nhiều nhất là $2^{-n}$. Đây là hai bước đó viết bằng Go.

```go file=examples/P3/laws/laws.go region=cantor
x, w := 0.0, 1.0
for range k {
    w /= 3
    if rng.Uint64()>>63 == 1 {
        x += 2 * w
    }
}
return x
```

```go file=examples/P3/laws/laws.go region=cantorcdf
f, w := 0.0, 0.5
for range n {
    x *= 3
    d := math.Floor(x)
    x -= d
    switch d {
    case 1:
        return f + w
    case 2:
        f += w
    }
    w /= 2
}
return f
```

Với $x = 1/4 = 0.020202\ldots$ trong cơ số $3$, bước 3 cộng $1/4 + 1/16 + 1/64 + \cdots = 1/3$, nên $F(1/4) = 1/3$. Chương trình cho $F(1/4) = 0.333333$, $F(3/4) = 0.666667$ và $F(1/10) = 0.2$. Một mẫu gồm $n$ giá trị với $k = 30$ và hạt giống $4$ cho các số sau, trong đó $D_n$ là độ lệch lớn nhất giữa tỉ lệ của mẫu trong $(-\infty, x]$ và $F(x)$:

| $n$ | trung bình | phương sai | $D_n$ | $\sqrt{n} \, D_n$ |
| --- | --- | --- | --- | --- |
| $100$ | $0.4894$ | $0.1251$ | $0.0605$ | $0.605$ |
| $1000$ | $0.4889$ | $0.1234$ | $0.0228$ | $0.721$ |
| $10000$ | $0.5011$ | $0.1256$ | $0.0073$ | $0.728$ |
| $100000$ | $0.5018$ | $0.1252$ | $0.0034$ | $1.063$ |

Trung bình gần $1/2$ và phương sai gần $1/8$. Độ lệch $D_n$ giảm như $1/\sqrt{n}$, vì $\sqrt{n} \, D_n$ vẫn ở gần $1$. Chương 4 chứng minh rằng $D_n \to 0$ với mọi phân phối.

::: proposition prop:pspace-cantor-law (Phân phối Cantor)
Cho $C$ như trong @eq:pspace-cantor-sum, và cho $K$ là tập Cantor.

1. $\mathbb{P}(C \in K) = 1$, và $\lambda(K) = 0$.
2. $\mathbb{P}(C = x) = 0$ với mỗi số thực $x$.
3. Hàm phân phối của $C$ là hàm Cantor $G$.
4. $\mathbb{E}[C] = 1/2$ và $\operatorname{Var}(C) = 1/8$.

Vậy phân phối Cantor là một phân phối liên tục kỳ dị.
:::

::: proof
*Phần 1.* Mỗi giá trị của $C$ có một khai triển tam phân chỉ gồm các chữ số $0$ và $2$, nên nó thuộc $K$. Tập $K$ nằm trong hợp của $2^k$ khoảng có độ dài $3^{-k}$, với mỗi $k$. Vậy $\lambda(K) \le (2/3)^k$ với mọi $k$, và $\lambda(K) = 0$.

*Phần 2.* Một điểm của $K$ có đúng một khai triển tam phân chỉ gồm các chữ số $0$ và $2$. Vậy $C = x$ buộc $k$ lần tung đầu tiên nhận các giá trị cố định, và $\mathbb{P}(C = x) \le 2^{-k}$ với mọi $k$. Một điểm nằm ngoài $K$ có xác suất $0$, theo phần 1.

*Phần 3.* Viết $C = (2 b_1 + C')/3$, với $C' = \sum_{j \ge 1} 2 b_{j+1} 3^{-j}$. Biến $C'$ có cùng phân phối với $C$, và nó độc lập với $b_1$, theo P1, @prop:jd-functions-independent. Gọi $F$ là hàm phân phối của $C$. Nếu $b_1 = 0$, thì $C \le 1/3$. Nếu $b_1 = 1$, thì $C \ge 2/3$. Theo phần 2 và tính độc lập,
$$ F(x) = \begin{cases} \tfrac12 F(3x) & \text{với } 0 \le x \le \tfrac13, \\ \tfrac12 & \text{với } \tfrac13 \le x \le \tfrac23, \\ \tfrac12 + \tfrac12 F(3x - 2) & \text{với } \tfrac23 \le x \le 1. \end{cases} $$ {#eq:pspace-cantor-self}
Hàm Cantor $G$ thỏa mãn cùng ba phương trình đó, và chúng chính là quy tắc của @alg:pspace-cantor. Đặt $D = \sup_{[0, 1]} |F - G|$. Các phương trình cho $|F(x) - G(x)| \le D/2$ với mỗi $x$ trong $[0, 1]$, nên $D \le D/2$, và $D = 0$. Cả hai hàm đều bằng $0$ với $x < 0$ và bằng $1$ với $x \ge 1$.

*Phần 4.* Gọi $C_k$ là tổng của $k$ số hạng đầu tiên của @eq:pspace-cantor-sum, nên $|C - C_k| \le 3^{-k}$. Các số hạng độc lập, với trung bình $3^{-j}$ và phương sai $4 \cdot \tfrac14 \cdot 9^{-j} = 9^{-j}$. Vậy $\mathbb{E}[C_k] = \sum_{j \le k} 3^{-j}$ và $\operatorname{Var}(C_k) = \sum_{j \le k} 9^{-j}$, theo P1, @thm:variance-of-sum. Vì $C_k \to C$ đều và mọi giá trị đều nằm trong $[0, 1]$, các trung bình và các mômen bậc hai hội tụ. Các giới hạn là $\sum_j 3^{-j} = 1/2$ và $\sum_j 9^{-j} = 1/8$.

Theo phần 1 và phần 2, phân phối Cantor không có nguyên tử và tập trung trên tập có độ đo không $K$, nên nó liên tục kỳ dị.
:::

::: pitfall pit:pspace-continuous-not-density (Một hàm phân phối liên tục không nhất thiết có hàm mật độ)
P1 gọi một phân phối là liên tục khi nó có hàm mật độ. Hàm phân phối liên tục thì chưa đủ cho điều đó. Hàm Cantor liên tục, và đạo hàm của nó bằng $0$ tại mỗi điểm ngoài $K$, tức là hầu khắp nơi. Nếu phân phối Cantor có một hàm mật độ $f$, thì $\mathbb{P}(C \in K) = \int_K f \, d\lambda = 0$, vì $\lambda(K) = 0$. Điều này mâu thuẫn với phần 1. Vậy ở đây bạn không thể lấy lại phân phối từ đạo hàm của $F$: tích phân của $F'$ bằng $0$, không phải $F$.
:::

## Phân tích Lebesgue

Ba loại của @def:pspace-singular-law là tất cả các loại có thể có. @fig:pspace-three-laws cho thấy các phần của phân phối hỗn hợp trong @ex:pspace-mixed-simulation.

::: figure fig:pspace-three-laws {fig=p3-pspace-three-laws width=1.0 panels=4}
Phân phối hỗn hợp và ba phần của nó. (a) Phần rời rạc: một bước nhảy $0.3$ tại $x = 1$. (b) Phần liên tục tuyệt đối: một đoạn dốc với hệ số góc $0.2$ trên $[0, 2]$. (c) Phần liên tục kỳ dị: $0.3$ lần hàm Cantor, dời đến $[2, 3]$. (d) Tổng $F$ của chúng, với $F(1-) = 0.2$, $F(1) = 0.5$, $F(2) = 0.7$ và $F(2.25) = 0.8$.
:::

::: theorem thm:pspace-lebesgue-decomposition-law (Phân tích Lebesgue của một phân phối)
Mỗi xác suất $\mu$ trên các tập Borel của $\mathbb{R}$ là một tổng
$$ \mu = \mu_d + \mu_{ac} + \mu_{sc} $$ {#eq:pspace-decomposition}
của ba độ đo: $\mu_d$ rời rạc, $\mu_{ac}$ liên tục tuyệt đối, và $\mu_{sc}$ liên tục kỳ dị. Ba độ đo này là duy nhất.
:::

::: proof
Ta chứng minh rằng các phần tồn tại. @exr:pspace-decomposition-unique yêu cầu chứng minh tính duy nhất.

*Phần rời rạc.* Gọi $A$ là tập đếm được các nguyên tử của $\mu$. Đặt $\mu_d(B) = \mu(B \cap A)$ và $\nu = \mu - \mu_d$, nên $\nu(B) = \mu(B \setminus A)$. Khi đó $\mu_d$ rời rạc, và $\nu$ là một độ đo hữu hạn không có nguyên tử.

*Mật độ đối với một độ đo lớn hơn.* Gọi $\gamma$ là phân phối chuẩn tắc, với hàm mật độ $e^{-x^2/2} / \sqrt{2 \pi} > 0$. Một tập Borel có $\gamma(B) = 0$ đúng khi $\lambda(B) = 0$. Đặt $\rho = \nu + \gamma$, một độ đo hữu hạn. Nếu $\rho(B) = 0$, thì $\nu(B) = 0$. Vậy định lý Radon-Nikodym (N6, @thm:radn-radon-nikodym) cho một hàm Borel $h \ge 0$ với $\nu(B) = \int_B h \, d\rho$ với mọi $B$. Vì $\nu(B) \le \rho(B)$ với mọi $B$, ta có thể lấy $0 \le h \le 1$.

*Phần kỳ dị.* Đặt $S = \{ h = 1 \}$. Khi đó $\nu(S) = \int_S h \, d\rho = \rho(S) = \nu(S) + \gamma(S)$, nên $\gamma(S) = 0$, và $\lambda(S) = 0$. Đặt $\mu_{sc}(B) = \nu(B \cap S)$. Độ đo này không có nguyên tử, vì $\nu$ không có nguyên tử, và nó tập trung trên tập có độ đo không $S$.

*Phần liên tục tuyệt đối.* Đặt $\mu_{ac}(B) = \nu(B \setminus S)$. Cho $\lambda(B) = 0$ và $B' = B \setminus S$. Khi đó $\gamma(B') = 0$, và
$$ \nu(B') = \int_{B'} h \, d\nu + \int_{B'} h \, d\gamma = \int_{B'} h \, d\nu . $$
Vậy $\int_{B'} (1 - h) \, d\nu = 0$. Vì $1 - h > 0$ trên $B'$, điều này cho $\nu(B') = 0$. Vậy $\mu_{ac}$ liên tục tuyệt đối, và $\mu = \mu_d + \mu_{ac} + \mu_{sc}$.
:::

Mẹo cộng $\gamma$ vào $\nu$ đến từ chứng minh của von Neumann cho định lý Radon-Nikodym. Nó biến một câu hỏi về hai độ đo thành một đạo hàm Radon-Nikodym duy nhất. Cùng chứng minh đó áp dụng được cho các phân phối trên $\mathbb{R}^n$, với phân phối chuẩn tắc của $\mathbb{R}^n$ đóng vai trò $\gamma$.

::: example ex:pspace-mixed-parts (Các phần của phân phối hỗn hợp)
Với phân phối hỗn hợp, $\mu_d$ là khối lượng $0.3$ tại $1$. Phần $\mu_{ac}$ có hàm mật độ $0.2$ trên $[0, 2]$. Phần $\mu_{sc}$ là $0.3$ lần phân phối Cantor dời đến $[2, 3]$, và nó tập trung trên tập có độ đo không $2 + K$. Bạn có thể đọc các phần này từ $F$. Bước nhảy $F(1) - F(1-) = 0.5 - 0.2 = 0.3$ là nguyên tử. Hệ số góc $0.2$ trên $(0, 2)$ là hàm mật độ. Mức tăng $F(3) - F(2) = 0.3$ xảy ra trên $2 + K$, nơi $F$ không có độ dốc.
:::

::: check chk:pspace-line
1. Với phân phối hỗn hợp, hãy tìm $\mathbb{P}(X < 1)$, $\mathbb{P}(X \le 1)$ và $\mathbb{P}(2 \le X \le 2.25)$.
2. Điểm $3/4$ là $0.202020\ldots$ trong cơ số $3$. Hãy dùng @alg:pspace-cantor để tìm giá trị của hàm Cantor tại $3/4$.
3. Cho $C$ có phân phối Cantor. Phân phối của $C/2$ thuộc loại nào trong ba loại? Còn phân phối của $1 - C$ thì sao?
:::
