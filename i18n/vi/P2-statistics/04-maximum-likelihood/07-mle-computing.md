---
title: Tính ước lượng
source: content/P2-statistics/04-maximum-likelihood/07-mle-computing.md
source_hash: "b83a9ba9"
translator: agent
reviewed_by: ""
---

Trong các mô hình từ đầu tới giờ, phương trình hợp lý có nghiệm ở dạng đóng. Phần lớn các mô hình không dễ chịu như vậy. Tham số hình dạng của một phân phối gamma, vị trí của một phân phối Cauchy và các trọng số của một hỗn hợp đều cần một phương pháp số. Mục này dùng [[newton-method|phương pháp Newton]] của N1 (@def:newton-iteration) cho hàm điểm, và một biến thể thống kê của nó.

## Phương pháp Newton và phương pháp điểm Fisher

Để giải $S_n(\theta) = 0$, phương pháp Newton thay $S_n$ gần điểm hiện tại $\theta_k$ bằng đường tiếp tuyến của nó, và đi tới nghiệm của đường thẳng đó:
$$ \theta_{k+1} = \theta_k - \frac{S_n(\theta_k)}{S_n'(\theta_k)} = \theta_k + \frac{S_n(\theta_k)}{-\ell_n''(\theta_k)} . $$
Gần một nghiệm với $\ell_n'' < 0$, sự hội tụ là bậc hai (@thm:newton-quadratic). Ở xa nghiệm, bước đi có thể sai hướng hoặc đi quá xa. Hai thay đổi làm phương pháp an toàn hơn. Thay đổi thứ nhất là chỉ đi một bước nếu nó không làm giảm $\ell_n$, và chia đôi bước cho tới khi nó không làm giảm. Thay đổi thứ hai thay độ cong ngẫu nhiên $-\ell_n''(\theta_k)$ bằng trung bình $I_n(\theta_k)$ của nó, vốn dương.

::: algorithm alg:mle-newton (Phương pháp Newton và phương pháp điểm Fisher cho MLE)
Đầu vào: hàm log hợp lý $\ell_n$ cùng các đạo hàm cấp một và cấp hai của nó, một điểm xuất phát $\theta_0$, một dung sai $\tau$, và có thể có thông tin $I_n$. Đầu ra: một điểm mà tại đó hàm điểm gần 0.

1. Đặt $k = 0$.
2. Tính $\ell_n(\theta_k)$, $S_n(\theta_k)$ và $\ell_n''(\theta_k)$.
3. Nếu $I_n$ được cho, đặt $d = \frac{S_n(\theta_k)}{I_n(\theta_k)}$ (phương pháp điểm). Ngược lại, nếu $\ell_n''(\theta_k) < 0$, đặt $d = -\frac{S_n(\theta_k)}{\ell_n''(\theta_k)}$ (Newton). Ngược lại nữa, đặt $d = S_n(\theta_k)$, một bước đi lên.
4. Khi $\ell_n(\theta_k + d) < \ell_n(\theta_k)$, chia đôi $d$, nhiều nhất 40 lần.
5. Đặt $\theta_{k+1} = \theta_k + d$. Nếu $|d| < \tau$, dừng và trả về $\theta_{k+1}$. Ngược lại, tăng $k$ thêm 1 và quay lại bước 2.
:::

Bước $\theta_{k+1} = \theta_k + \frac{S_n(\theta_k)}{I_n(\theta_k)}$ là **phương pháp điểm Fisher**. Vì $I_n > 0$, bước đi luôn đi lên theo hàm điểm. Gói `examples/P2/mle` cài đặt cả hai phương pháp trong một vòng lặp:

```go file=examples/P2/mle/mle.go region=newton
p := Path{Theta: []float64{theta0}}
theta := theta0
for range maxIter {
    l, s, h := f(theta)
    var d float64
    switch {
    case info != nil:
        d = s / info(theta) // Fisher scoring
    case h < 0:
        d = -s / h // Newton
    default:
        d = s // no curvature to use: go uphill
    }
    for k := 0; k < 40; k++ { // halve the step until l does not fall
        if l2, _, _ := f(theta + d); l2 >= l {
            break
        }
        d /= 2
    }
    theta += d
    p.Theta = append(p.Theta, theta)
    if math.Abs(d) < tol {
        p.Converged = true
        break
    }
}
return p
```

Hàm `f` trả về $\ell_n$, $S_n$ và $\ell_n''$ tại một điểm, và `info` là hàm thông tin hoặc `nil`. Trong một họ mũ, hai phương pháp là một.

::: proposition prop:mle-fisher-scoring (Phương pháp điểm là phương pháp Newton trong một họ mũ)
Trong một họ mũ một tham số ở dạng tự nhiên, $-\ell_n''(\eta) = I_n(\eta)$ với mọi mẫu và mọi $\eta$. Vậy phương pháp điểm Fisher và phương pháp Newton đi cùng những bước.
:::

::: proof
Sai khác một hằng số, $\ell_n(\eta) = \eta \sum_i T(x_i) - nA(\eta)$, nên $-\ell_n''(\eta) = nA''(\eta)$, không phụ thuộc vào dữ liệu. Trung bình của nó là chính nó, và $I_n(\eta) = -E_\eta \ell_n''(\eta) = nA''(\eta)$ theo @thm:mle-information-identity.
:::

::: lean prop:mle-fisher-scoring
:::

## Tham số hình dạng của một phân phối gamma

::: example ex:mle-gamma-shape
Cho $x_1, \dots, x_n$ là một mẫu từ phân phối gamma với hình dạng $a$ và cường độ $b$ (@def:gamma-law), với hàm mật độ $\frac{b^a}{\Gamma(a)} x^{a-1} e^{-bx}$. Đặt $m = \bar x$ và $\bar g = \frac1n \sum_i \ln x_i$. Khi đó
$$ \frac1n \ell_n(a, b) = a \ln b - \ln\Gamma(a) + (a - 1)\bar g - b m . $$
Với $a$ cố định, biểu thức này lớn nhất tại $b = \frac am$. Thay giá trị này trở lại để được một hàm của tham số hình dạng $a$, đã chia cho $n$:
$$ p(a) = a \ln\frac am - \ln\Gamma(a) + (a - 1)\bar g - a , \qquad p'(a) = \ln a - \psi(a) - c , $$
với $c = \ln m - \bar g$ và hàm digamma $\psi = \frac{\Gamma'}{\Gamma}$. Vì $p''(a) = \frac1a - \psi'(a) < 0$, phương trình $p'(a) = 0$ có nhiều nhất một nghiệm, và không có công thức nào cho nghiệm đó. Hằng số $c$ dương theo bất đẳng thức Jensen, trừ khi mọi $x_i$ bằng nhau.
:::

@fig:mle-newton chạy phương pháp Newton cho $p'$ với $c = 0.2$. Các bước lặp leo tới nghiệm từ một phía, với sai số gần như được bình phương ở mỗi bước gần cuối: sau 2.507 là 2.6461, 2.65482 và 2.654851. Một điểm xuất phát tốt giúp tiết kiệm các bước. [[method-of-moments|Phương pháp mômen]] cho $\frac{m^2}{v}$, trong đó $v$ là phương sai với mẫu số $n$, và giá trị này thường gần nghiệm.

::: figure fig:mle-newton {fig=p2-mle-newton width=1}
Phương pháp Newton cho tham số hình dạng của phân phối gamma: $g(a) = \ln a - \psi(a) - 0.2$. Mỗi bước đi theo đường tiếp tuyến tới trục. Từ $a_0 = 0.5$, các bước lặp là 0.865, 1.406, 2.042, 2.507, và chúng leo tới nghiệm $\hat a = 2.655$ mà không vượt qua nó, vì $g$ lồi và giảm.
:::

Gói này tính $\psi$ và $\psi'$ bằng các hệ thức truy hồi $\psi(x) = \psi(x+1) - \frac1x$ và $\psi'(x) = \psi'(x+1) + \frac{1}{x^2}$ cho tới khi $x \ge 10$, rồi bằng các chuỗi tiệm cận của chúng. `GammaFit` xuất phát tại giá trị ước lượng mômen. Với 500 giá trị mô phỏng với hình dạng 2.5 và cường độ 1.5, nó cần 4 bước Newton và trả về $\hat a = 2.623$ và $\hat b = \frac{\hat a}{m} = 1.605$. Ở đây $p''$ không phụ thuộc vào dữ liệu ngoài $a$, như trong @prop:mle-fisher-scoring, và các bài kiểm thử kiểm tra rằng phương pháp điểm đi cùng một đường.

## Nhiều cực đại địa phương

::: example ex:mle-cauchy
Ana có sáu số đo từ một [[cauchy-distribution|phân phối Cauchy]] (@def:cauchy-law) với tâm chưa biết $\theta$ và tham số tỉ lệ 1: $-5.1$, $-4.3$, $0.2$, $0.9$, $6.4$ và $7.0$. Hàm log hợp lý, sai khác một hằng số, là
$$ \ell(\theta) = -\sum_{i=1}^6 \ln\big(1 + (x_i - \theta)^2\big) . $$
@fig:mle-cauchy cho thấy ba cực đại địa phương, gần $-4.21$, $0.509$ và $6.343$, mỗi cực đại gần một cặp. Cực đại ở giữa là cực đại toàn cục, với $\ell = -14.24$. Phương pháp Newton xuất phát tại $\theta_0 = 9$ dừng tại $6.343$, nơi $\ell = -17.06$. Phương pháp điểm Fisher với $I_6 = 6 \cdot \frac12 = 3$ cũng vậy. Xuất phát tại trung vị mẫu $0.55$, cả hai đều tới $0.509$.
:::

::: figure fig:mle-cauchy {fig=p2-mle-cauchy width=1}
Hàm log hợp lý của tâm của một phân phối Cauchy với sáu quan sát thành ba cặp. Nó có ba cực đại địa phương, tại $-4.21$, $0.51$ và $6.34$; chỉ cực đại ở giữa là MLE.
:::

Cả hai phương pháp tìm một điểm mà tại đó hàm điểm bằng 0 và $\ell$ lớn nhất địa phương. Không phương pháp nào biết được điểm đó có phải là cực đại toàn cục hay không. Với mô hình vị trí Cauchy, vấn đề không biến mất khi có thêm dữ liệu. James Reeds chứng minh năm 1985 rằng số các cực đại địa phương không toàn cục có, khi $n \to \infty$, xấp xỉ phân phối Poisson với trung bình $\frac1\pi$ [@reeds1985]. Vậy trong khoảng $1 - e^{-1/\pi} \approx 27\%$ các mẫu lớn, có một đỉnh giả ở đâu đó.

::: pitfall pit:mle-local-maximum (Một nghiệm của hàm điểm không nhất thiết là MLE)
Một chương trình giải $S_n(\theta) = 0$ trả về một điểm tới hạn, có thể là một cực đại địa phương, một cực tiểu địa phương hoặc một cực đại toàn cục. Hãy xuất phát từ một ước lượng vững, như trung vị cho một mô hình vị trí hoặc ước lượng mômen, và lý thuyết của @sec:mle-asymptotic áp dụng cho nghiệm gần nó. Hãy xuất phát từ nhiều điểm khi không chắc về điểm xuất phát, và so sánh các giá trị của $\ell_n$ tại các nghiệm.
:::

## Cái nhìn đầu tiên về thuật toán EM

Một số hàm hợp lý khó vì một phần dữ liệu bị thiếu. Trong một hỗn hợp, mỗi quan sát đến từ một trong vài nhóm, và nhóm đó không được ghi lại. Lấy hai phân phối chuẩn với các tâm đã biết $\mu_1$ và $\mu_2$ và phương sai 1, và trọng số chưa biết $w$ của phân phối thứ nhất, để $f(x; w) = w \, \varphi(x - \mu_1) + (1 - w) \, \varphi(x - \mu_2)$, trong đó $\varphi$ là hàm mật độ chuẩn tắc. Nếu các nhóm đã biết thì MLE của $w$ sẽ là tỉ lệ các quan sát thuộc nhóm 1. Thuật toán EM thay mỗi nhãn nhóm chưa biết bằng xác suất có điều kiện của nó khi biết giá trị đoán hiện tại $w_k$:
$$ r_i = \frac{w_k \, \varphi(x_i - \mu_1)}{w_k \, \varphi(x_i - \mu_1) + (1 - w_k) \, \varphi(x_i - \mu_2)} , \qquad w_{k+1} = \frac1n \sum_{i=1}^n r_i . $$
Bước thứ nhất tính kỳ vọng của các nhãn bị thiếu (E), và bước thứ hai cực đại hóa hàm hợp lý của dữ liệu đã được bổ sung (M). Arthur Dempster, Nan Laird và Donald Rubin đưa ra dạng tổng quát của phương pháp năm 1977, và chứng minh rằng mỗi bước không làm giảm hàm hợp lý [@dempster1977]. EM chậm hơn phương pháp Newton gần cực đại, nhưng mỗi bước đơn giản, và nó giữ $w$ trong $[0, 1]$ mà không cần quy tắc bổ sung nào.

::: check chk:mle-computing
1. Với các số đếm Poisson có tổng $T$, viết một bước Newton và một bước của phương pháp điểm từ $\lambda_0$. Mỗi bước dừng ở đâu?
2. Với mô hình Cauchy, vì sao phương pháp Newton có thể đi xa khỏi một cực đại trong khi phương pháp điểm Fisher luôn đi lên?
3. Trong bước EM cho trọng số, $w_{k+1}$ bằng bao nhiêu khi mọi $x_i$ đều gần $\mu_1$ hơn nhiều so với $\mu_2$?
:::
