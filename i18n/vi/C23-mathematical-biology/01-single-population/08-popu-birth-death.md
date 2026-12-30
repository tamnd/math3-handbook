---
title: Ngẫu nhiên và tuyệt chủng
source: content/C23-mathematical-biology/01-single-population/08-popu-birth-death.md
source_hash: "7216bab2"
translator: agent
reviewed_by: ""
---

Mười con vật đến một hòn đảo trống. Mỗi con sinh con với cường độ $\lambda = 1.2$ mỗi năm và chết với cường độ $\mu = 1$ mỗi năm. Phương trình logistic và các phương trình cùng họ nói rằng đàn tăng lên, vì $\lambda > \mu$. Nhưng mười con vật có thể chết trước khi sinh sản, do không may. Khả năng đàn chết hết là bao nhiêu?

## Quá trình sinh và tử tuyến tính

Các mô hình cho đến đây coi cỡ quần thể là một số thực thay đổi trơn. Một quần thể nhỏ gồm vài cá thể, và mỗi lần sinh và mỗi lần chết là một sự kiện ngẫu nhiên. Tính ngẫu nhiên đến từ các sự kiện ngẫu nhiên trong đời các cá thể được gọi là **tính ngẫu nhiên nhân khẩu học**. Nó quan trọng nhất khi quần thể nhỏ, và nó có thể xóa sổ một quần thể mà mô hình tất định nói rằng sẽ tăng.

::: definition def:popu-birth-death (Quá trình sinh và tử tuyến tính) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $\lambda, \mu > 0$. Quá trình sinh và tử tuyến tính là [[continuous-time-markov-chain|xích Markov thời gian liên tục]] $N(t)$ trên $\{0, 1, 2, \dots\}$ với các cường độ nhảy
$$ q(n, n + 1) = \lambda n , \qquad q(n, n - 1) = \mu n . $$
Mỗi cá thể trong $n$ cá thể sinh con với cường độ $\lambda$ và chết với cường độ $\mu$, độc lập với các cá thể khác. Trạng thái $0$ là trạng thái hấp thụ. Ta viết $T = \inf\{t : N(t) = 0\}$ cho thời điểm tuyệt chủng, với $T = \infty$ nếu quần thể không bao giờ chết hết.
:::

Xích không bùng nổ. Xích nhảy $Y_0, Y_1, \dots$ của nó đi từng bước $\pm 1$, nên $Y_k \le m + k$ khi $Y_0 = m$. Cường độ toàn phần ở trạng thái $n$ là $(\lambda + \mu) n$. Nếu xích nhảy tới $0$, thì $1/q(0) = \infty$ có mặt trong tổng; nếu không,
$$ \sum_{k \ge 0} \frac{1}{q(Y_k)} \ge \sum_{k \ge 0} \frac{1}{(\lambda + \mu)(m + k)} = \infty . $$
Vậy theo @thm:ctq-explosion, thời điểm bùng nổ là vô hạn hầu chắc chắn, và $N(t)$ xác định với mọi $t \ge 0$. Quần thể chết hết đúng khi xích nhảy tới $0$.

::: theorem thm:popu-extinction (Xác suất tuyệt chủng) {lean="none: Mathlib chưa có xích Markov thời gian liên tục"}
Với quá trình sinh và tử tuyến tính có $N(0) = m \ge 1$,
$$ \mathbb{P}(T < \infty) = \min \Big( 1, \frac{\mu}{\lambda} \Big)^{m} . $$
:::

::: proof
Xích nhảy đi từ $n \ge 1$ tới $n + 1$ với xác suất $p = \lambda n/((\lambda + \mu) n) = \lambda/(\lambda + \mu)$, và tới $n - 1$ với xác suất $1 - p = \mu/(\lambda + \mu)$, với mọi $n$. Cho đến khi tới $0$, nó là bước ngẫu nhiên của bài toán phá sản của con bạc với $\rho = (1 - p)/p = \mu/\lambda$. Cho $A_L$ là biến cố bước ngẫu nhiên từ $m$ tới $0$ trước khi tới $L$, với $L > m$. Theo @prop:gamblers-ruin,
$$ \mathbb{P}(A_L) = \frac{\rho^m - \rho^L}{1 - \rho^L} \quad (\rho \ne 1) , \qquad \mathbb{P}(A_L) = 1 - \frac{m}{L} \quad (\rho = 1) . $$
Một quỹ đạo tới $0$ thì tới đó sau hữu hạn bước, nên cho đến lúc ấy nó ở dưới một $L$ nào đó. Do đó các biến cố $A_L$ tăng theo $L$, và hợp của chúng là $\{T < \infty\}$. Vậy $\mathbb{P}(T < \infty) = \lim_{L \to \infty} \mathbb{P}(A_L)$. Nếu $\rho < 1$, giới hạn là $\rho^m$. Nếu $\rho > 1$, chia cho $\rho^L$ để được giới hạn $1$. Nếu $\rho = 1$, giới hạn là $1$.
:::

::: example ex:popu-colonists (Mười cá thể gốc)
Với $\lambda = 1.2$ và $\mu = 1$, đàn mười con chết hết với xác suất $(1/1.2)^{10} = (5/6)^{10} = 0.1615$. Vậy 16 phần trăm các đàn như thế thất bại, dù luật tăng trưởng tất định $x' = (\lambda - \mu) x$ nói rằng đàn tăng. Một cá thể gốc duy nhất thất bại với xác suất $5/6$. Trong một mô phỏng bằng hàm `Path` bên dưới, 3194 trong 20000 đàn mười con chết hết, tức là một tỉ lệ $0.160$. Các lần chạy dừng khi một đàn vượt quá 1000 con, vì từ đó khả năng tuyệt chủng là $(5/6)^{1000}$, không đáng kể.

```go file=examples/C23/growth/birthdeath.go region=gillespie
// Path simulates the birth-death process from m individuals up to the time
// tmax, or until the population is 0 or above limit. It returns the jump
// times and the sizes after each jump.
func Path(lambda, mu float64, m int, tmax float64, limit int, rng *rand.Rand) (ts []float64, ns []int) {
    t, n := 0.0, m
    ts, ns = []float64{0}, []int{m}
    for n > 0 && n <= limit {
        t += rng.ExpFloat64() / ((lambda + mu) * float64(n))
        if t > tmax {
            break
        }
        if rng.Float64() < lambda/(lambda+mu) {
            n++
        } else {
            n--
        }
        ts, ns = append(ts, t), append(ns, n)
    }
    return ts, ns
}
```
:::

## Tuyệt chủng trước một thời điểm cho trước

Định lý cho xác suất tuyệt chủng ở một lúc nào đó. [[kolmogorov-backward-equation|Phương trình lùi]] cho xác suất tuyệt chủng cho đến mỗi thời điểm $t$. Cho $p(t) = \mathbb{P}(N(t) = 0)$ với $N(0) = 1$.

Quá trình có tính chất phân nhánh. Mọi cường độ đều tính theo từng cá thể, nên mỗi cá thể trong $m$ cá thể gốc lập một gia đình phát triển mà không phụ thuộc các gia đình khác. Các gia đình là những bản sao độc lập của quá trình xuất phát từ một cá thể. Quần thể rỗng tại thời điểm $t$ đúng khi cả $m$ gia đình đều rỗng. Vậy $\mathbb{P}(N(t) = 0 \mid N(0) = m) = p(t)^m$.

::: proposition prop:popu-extinct-by (Tuyệt chủng cho đến thời điểm t) {lean="none: Mathlib chưa có xích Markov thời gian liên tục"}
Với $\lambda \ne \mu$,
$$ p(t) = \frac{\mu \big( e^{(\lambda - \mu) t} - 1 \big)}{\lambda e^{(\lambda - \mu) t} - \mu} , $$ {#eq:popu-extinct-by}
và với $\lambda = \mu$, $p(t) = \lambda t/(1 + \lambda t)$. Trong cả hai trường hợp $p(t)$ tăng tới $\min(1, \mu/\lambda)$ khi $t \to \infty$.
:::

::: proof
Vì xích không bùng nổ, nó là xích tối tiểu, và theo @thm:ctq-backward các xác suất chuyển của nó thỏa phương trình lùi. Với trạng thái $1$ và đích $0$, phương trình này là
$$ p'(t) = \mu P_t(0, 0) + \lambda P_t(2, 0) - (\lambda + \mu) p(t) = \mu + \lambda p(t)^2 - (\lambda + \mu) p(t) , $$
theo tính chất phân nhánh với $m = 2$, và vì $0$ là trạng thái hấp thụ. Vậy $p$ thỏa phương trình Riccati $p' = (1 - p)(\mu - \lambda p)$ với $p(0) = 0$. Vế phải của nó là một đa thức theo $p$, nên nghiệm là duy nhất, và chỉ cần kiểm tra các công thức.

Cho $\lambda \ne \mu$ và $E = e^{(\lambda - \mu) t}$. Mẫu số $\lambda E - \mu$ có dấu của $\lambda - \mu$ với mọi $t \ge 0$, nên nó không bao giờ bằng $0$. Từ @eq:popu-extinct-by,
$$ 1 - p = \frac{(\lambda - \mu) E}{\lambda E - \mu} , \qquad \mu - \lambda p = \frac{\mu (\lambda - \mu)}{\lambda E - \mu} , $$
và quy tắc đạo hàm của thương cho
$$ p' = \frac{\mu (\lambda - \mu) E \big( (\lambda E - \mu) - \lambda (E - 1) \big)}{(\lambda E - \mu)^2} = \frac{\mu (\lambda - \mu)^2 E}{(\lambda E - \mu)^2} = (1 - p)(\mu - \lambda p) . $$
Ngoài ra $p(0) = 0$. Với $\lambda = \mu$, hàm $p = \lambda t/(1 + \lambda t)$ có $p' = \lambda/(1 + \lambda t)^2 = \lambda (1 - p)^2$, và đó là phương trình Riccati với $\lambda = \mu$. Hàm $p$ tăng, vì $\{N(t) = 0\} \subseteq \{N(t') = 0\}$ với $t < t'$. Khi $t \to \infty$, $E \to \infty$ nếu $\lambda > \mu$, và điều này cho giới hạn $\mu/\lambda$. Còn $E \to 0$ nếu $\lambda < \mu$, và điều này cho giới hạn $1$.
:::

Giới hạn phù hợp với @thm:popu-extinction: vì $0$ là trạng thái hấp thụ, $\{T < \infty\}$ là hợp tăng của các biến cố $\{N(t) = 0\}$, và $p(t)^m \to \min(1, \mu/\lambda)^m$.

::: example ex:popu-colonists-time (Khi nào thì đàn thất bại?)
Với mười cá thể gốc có $\lambda = 1.2$ và $\mu = 1$, @eq:popu-extinct-by cho $p(5)^{10} = 0.0640$ và $p(10)^{10} = 0.1248$, so với giá trị cuối cùng $0.1615$ (@fig:popu-extinction). Phần lớn các thất bại đến sớm. Với $\lambda = \mu = 1$ đàn chết hết với xác suất $1$, nhưng $p(5)^{10} = (5/6)^{10} = 0.1615$ và $p(20)^{10} = (20/21)^{10} = 0.6139$.
:::

::: figure fig:popu-extinction {fig=c23-popu-extinction width=0.8}
Xác suất $p(t)^{10}$ để một đàn mười con đã chết hết cho đến thời điểm $t$, với ba cặp cường độ. Với $\lambda = 1$ và $\mu = 1.2$ nó lên tới $1$ nhanh nhất. Với $\lambda = \mu = 1$ nó cũng tiến tới $1$, nhưng chậm. Với $\lambda = 1.2$ và $\mu = 1$ nó đi ngang ở mức $(5/6)^{10} = 0.1615$ (nét đứt).
:::

::: proposition prop:popu-mean-extinction (Thời gian trung bình đến lúc tuyệt chủng) {lean="none: Mathlib chưa có xích Markov thời gian liên tục"}
Cho $N(0) = 1$. Nếu $\lambda < \mu$, thì $\mathbb{E}[T] = \frac{1}{\lambda} \ln \frac{\mu}{\mu - \lambda}$. Nếu $\lambda = \mu$, thì $T < \infty$ hầu chắc chắn, nhưng $\mathbb{E}[T] = \infty$.
:::

::: proof
Vì $T \ge 0$, $\mathbb{E}[T] = \int_0^\infty \mathbb{P}(T > t) \, dt = \int_0^\infty (1 - p(t)) \, dt$. Với $\lambda < \mu$ và $E = e^{(\lambda - \mu) t}$,
$$ 1 - p(t) = \frac{(\lambda - \mu) E}{\lambda E - \mu} = \frac{1}{\lambda} \frac{d}{dt} \ln (\mu - \lambda E) , $$
vì $\frac{d}{dt}(\mu - \lambda E) = -\lambda(\lambda - \mu) E$. Khi $t$ chạy từ $0$ tới $\infty$, $\mu - \lambda E$ chạy từ $\mu - \lambda$ tới $\mu$, nên tích phân là $\frac1\lambda \ln \frac{\mu}{\mu - \lambda}$. Với $\lambda = \mu$, $1 - p(t) = 1/(1 + \lambda t)$ có tích phân phân kỳ, trong khi $\mathbb{P}(T < \infty) = 1$ theo @thm:popu-extinction.
:::

Với $\lambda = 1$ và $\mu = 1.2$, gia đình của một cá thể duy nhất kéo dài trung bình $\ln 6 = 1.7918$ năm.

::: pitfall pit:popu-critical (Tuyệt chủng chắc chắn không phải là tuyệt chủng nhanh)
Công thức @eq:popu-extinct-by là $0/0$ tại $\lambda = \mu$, và công thức cho $\mathbb{E}[T]$ cần $\lambda < \mu$. Tại $\lambda = \mu$ ta phải dùng $p(t) = \lambda t/(1 + \lambda t)$ thay vào đó. Khi đó sự tuyệt chủng là chắc chắn, nhưng thời gian trung bình là vô hạn, vì xác suất $1/(1 + \lambda t)$ sống sót đến thời điểm $t$ giảm quá chậm. Một quy tắc như "tuyệt chủng chắc chắn thì đến sớm" không đúng ở biên $\lambda = \mu$.
:::

## Những gì các mô hình bỏ qua

::: remark rem:popu-left-out (Những gì các mô hình của chương này bỏ qua)
Mọi mô hình của chương này mô tả một loài bằng một con số, là cỡ của nó. Chúng bỏ qua tuổi và giới tính của các cá thể, nên chúng không phân biệt được con non với con già, và không đếm được bạn tình, trừ khi qua luật Allee. Chúng bỏ qua không gian: không có di cư, và cả quần thể chịu cùng một mức đông đúc. Chúng bỏ qua các loài khác, trừ khi dưới dạng các tốc độ cố định như chim của mô hình sâu cuốn chồi hay đội tàu của nghề cá. Các điều kiện sống chỉ thay đổi theo một quy tắc cố định, như trong mục về các mùa. Các năm tốt và xấu ngẫu nhiên bị bỏ qua, và sự ngẫu nhiên duy nhất trong chương là ngẫu nhiên nhân khẩu học của @sec:popu-birth-death. Cuối cùng, chính các số đếm của tổng điều tra cũng có sai số, và @pit:popu-census-digits cho thấy điều đó quan trọng.
:::

::: check chk:popu-birth-death
1. Một cá thể duy nhất có $\lambda = 2$ và $\mu = 1$. Tìm xác suất để gia đình của nó chết hết, và xác suất để gia đình đó đã chết hết cho đến thời điểm $t = 1$.
2. Bao nhiêu cá thể gốc với $\lambda = 1.2$ và $\mu = 1$ làm khả năng tuyệt chủng nhỏ hơn $1$ phần trăm?
3. Vì sao xích nhảy của quá trình đi lên với cùng xác suất $\lambda/(\lambda + \mu)$ ở mọi trạng thái $n \ge 1$?
:::
