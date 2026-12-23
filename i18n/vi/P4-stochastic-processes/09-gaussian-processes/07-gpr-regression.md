---
title: Lấy điều kiện và hồi quy
source: content/P4-stochastic-processes/09-gaussian-processes/07-gpr-regression.md
source_hash: "3e2a8d1d"
translator: agent
reviewed_by: ""
---

Cho $X = (X_t)_{t \in T}$ là một quá trình Gauss với kỳ vọng $m$ và hàm hiệp phương sai $K$. Ta quan sát nó tại các thời điểm $t_1, \ldots, t_n \in T$ với nhiễu:
$$ Y_i = X_{t_i} + \varepsilon_i , \qquad i = 1, \ldots, n , $$ {#eq:gpr-observations}
trong đó các $\varepsilon_i$ độc lập, có phân phối chuẩn với kỳ vọng $0$ và phương sai $\sigma^2 \ge 0$, và độc lập với $X$. Viết $Y = (Y_1, \ldots, Y_n)$, $m_n = (m(t_i))_i$, $k(s) = (K(s, t_i))_i$ và
$$ A = \big( K(t_i, t_j) \big)_{i, j} + \sigma^2 I . $$

::: theorem thm:gpr-posterior (Quá trình Gauss khi biết các giá trị có nhiễu) {lean="none: phân phối có điều kiện và công thức mật độ Gauss là dài và Lean chưa có"}
Cho $A$ khả nghịch. Điều này đúng nếu $\sigma^2 > 0$. Với $y \in \mathbb{R}^n$ và $s, t \in T$, đặt
$$ \hat m_y(s) = m(s) + \langle k(s), A^{-1} (y - m_n) \rangle , \qquad \hat K(s, t) = K(s, t) - \langle k(s), A^{-1} k(t) \rangle . $$ {#eq:gpr-posterior}

1. Ta có $X_s = \hat m_Y(s) + R_s$ với mọi $s$, trong đó $R$ là một quá trình Gauss quy tâm với hiệp phương sai $\hat K$, độc lập với $Y$.
2. Các phân phối của các quỹ đạo $\hat m_y + R$ là một phân phối có điều kiện chính quy của $X$ khi biết $Y = y$. Vậy khi biết $Y = y$, quá trình là quá trình Gauss với kỳ vọng $\hat m_y$ và hiệp phương sai $\hat K$.
3. Vectơ $Y$ có một mật độ trên $\mathbb{R}^n$, và lôgarit của mật độ đó tại $y$ là
$$ -\tfrac12 \langle y - m_n, A^{-1} (y - m_n) \rangle - \tfrac12 \ln \det A - \tfrac{n}{2} \ln(2\pi) . $$ {#eq:gpr-marginal}
:::

::: proof
Nếu $\sigma^2 > 0$ thì $\langle a, Aa \rangle \ge \sigma^2 |a|^2 > 0$ với $a \ne 0$, theo @eq:gpr-psd. Vậy $A$ khả nghịch.

1. Đặt $R_s = X_s - \hat m_Y(s)$. Hữu hạn biến $R_s$ cùng với $Y$ là ảnh afin của một vectơ có các tọa độ $X_{s_i}$, $X_{t_j}$, $\varepsilon_j$. Vectơ đó là vectơ Gauss, vì $X$ và nhiễu độc lập. Vậy các $R_s$ và $Y$ có phân phối Gauss đồng thời, và $\mathbb{E}[R_s] = 0$. Ma trận hiệp phương sai của $Y$ là $A$, và $\operatorname{Cov}(X_s, Y_j) = K(s, t_j)$. Do đó hàng các hiệp phương sai của $R_s$ với $Y$ là $k(s)^{\mathsf T} - k(s)^{\mathsf T} A^{-1} A = 0$. Theo @prop:lind-uncorrelated-independent và @thm:indep-pi-system, $R$ độc lập với $Y$. Vì $\hat m_Y(t)$ là một hàm afin của $Y$,
$$ \operatorname{Cov}(R_s, R_t) = \operatorname{Cov}(R_s, X_t) = K(s, t) - \langle k(s), A^{-1} k(t) \rangle . $$

2. Ánh xạ $(x, y) \mapsto \hat m_y + x$ từ $\mathbb{R}^T \times \mathbb{R}^n$ vào $\mathbb{R}^T$ là đo được. Khẳng định suy ra từ phần 1 theo định lý Fubini, như trong chứng minh của @prop:gpr-bridge.

3. Ma trận $A$ đối xứng và xác định dương, nên $A = LL^{\mathsf T}$ với một ma trận khả nghịch $L$ (@thm:cholesky). Khi đó $Y$ có phân phối của $m_n + LZ$ với một vectơ chuẩn tắc $Z$. Phép thế $y = m_n + Lz$ với định thức $\det L = \sqrt{\det A}$ cho mật độ.
:::

Với một thời điểm $s$, đây là @prop:cexp-gaussian. Các dự đoán bằng $\hat m_y$ và $\hat K$ được gọi là **hồi quy quá trình Gauss**. Ba nhận xét:

- Hàm $\hat K$ không phụ thuộc vào các giá trị $y$. Dải đã được biết trước khi có dữ liệu, nếu $K$ và $\sigma^2$ đã biết.
- Với $\sigma^2 = 0$, ta có $\hat m_y(t_i) = y_i$ và $\hat K(t_i, t_i) = 0$: dự đoán đi qua các điểm dữ liệu.
- Một giá trị có nhiễu mới $X_s + \varepsilon$, với $\varepsilon$ độc lập có phương sai $\sigma^2$, có phương sai $\hat K(s, s) + \sigma^2$ khi biết dữ liệu. Một dải cho các phép đo tương lai phải dùng số này.

::: algorithm alg:gpr-posterior (Kỳ vọng và phương sai khi biết các giá trị có nhiễu)
Một phân tích Cholesky của $A$ tốn khoảng $n^3/6$ phép nhân. Sau đó mỗi kỳ vọng tốn $n$ phép nhân và mỗi phương sai tốn khoảng $n^2/2$. Đoạn mã dành cho $m = 0$.

```go file=examples/P4/gaussproc/gaussproc.go region=posterior
// At returns the mean and the variance of X_s given the values y at the times
// p.t. Here p.L is the Cholesky factor of A, and p.alpha solves A alpha = y.
func (p *Posterior) At(s float64) (mean, variance float64) {
    c := make([]float64, len(p.t))
    for i, u := range p.t {
        c[i] = p.k(s, u)
        mean += c[i] * p.alpha[i]
    }
    variance = p.k(s, s)
    for _, w := range forward(p.L, c) {
        variance -= w * w
    }
    return mean, variance
}
```
:::

::: lean alg:gpr-posterior
:::

::: example ex:gpr-toy (Năm quan sát)
Lấy $m = 0$, $K(s, t) = e^{-(s - t)^2/2}$ và $\sigma = 0.1$. Dữ liệu bịa ra là các giá trị $0.6$, $1.1$, $0.2$, $-0.7$, $-0.5$ tại các thời điểm $0.5$, $1.2$, $2.5$, $3.2$, $4$ (@fig:gpr-posterior). Tại điểm dữ liệu $1.2$, kỳ vọng là $1.09$ và độ lệch chuẩn là $0.10$. Giữa hai điểm, tại $1.85$, chúng là $1.00$ và $0.17$. Tại thời điểm $6$, xa dữ liệu, chúng là $0.08$ và $0.98$, gần bằng các giá trị $0$ và $1$ của quá trình khi không có dữ liệu.
:::

::: figure fig:gpr-posterior {fig=p4-gpr-posterior width=1.0}
Kỳ vọng $\hat m_y$ của @ex:gpr-toy (nét liền) với dải $1.96$ lần độ lệch chuẩn $\sqrt{\hat K(s, s)}$ và năm điểm dữ liệu. Hình cũng có ba quỹ đạo mô phỏng của phân phối có điều kiện (nét mảnh), lấy từ hạt giống numpy $3$. Dải hẹp gần dữ liệu và mở rộng ở nơi không có dữ liệu.
:::

## Chọn hiệp phương sai

Hiệp phương sai có các tham số $\theta$, chẳng hạn một phương sai và một độ dài. Cách chọn thông thường là cực đại hóa lôgarit của mật độ, tức @eq:gpr-marginal với $A = A_\theta$, tại dữ liệu $y$. Ta gọi nó là hàm log hợp lý của $\theta$. Số hạng thứ nhất thưởng cho một hiệp phương sai giải thích được dữ liệu. Số hạng $-\frac12 \ln \det A$ phạt một hiệp phương sai có thể giải thích mọi thứ. Trong @ex:gpr-toy, hàm log hợp lý bằng $-4.23$ với độ dài $1$, $-5.78$ với $0.1$ và $-34.54$ với $10$.

::: algorithm alg:gpr-fit (Khớp các tham số bằng hàm hợp lý)
Hàm log hợp lý có thể có nhiều cực đại địa phương, nên hàm tìm kiếm từ nhiều điểm xuất phát. `Minimize` là một phương pháp giảm tựa Newton cho $-l$, trong đó $l$ là hàm log hợp lý. Cực đại tốt nhất tìm được không nhất thiết là cực đại toàn cục.

```go file=examples/P4/gaussproc/gaussproc.go region=fit
    for r := 0; r < restarts; r++ { // the first start is the given one
        u := make([]float64, len(start))
        for i := range u {
            u[i] = math.Log(start[i])
            if r > 0 {
                u[i] += 2*rng.Float64() - 1
            }
        }
        if u, v := Minimize(f, u); v < best { // f(u) = -l(exp u)
            best, bestU = v, u
        }
    }
```
:::

::: lean alg:gpr-fit
:::

## Chuỗi số liệu Mauna Loa

Ta dùng $694$ tháng đến hết tháng 12 năm 2015, sau khi trừ đi giá trị trung bình $351.23$ ppm của chúng, và để riêng ra $120$ tháng từ 2016 đến 2025 để kiểm tra. Hiệp phương sai là hiệp phương sai của Carl Rasmussen và Christopher Williams [@rasmussenwilliams2006, Section 5.4.3]. Với hiệu $d$ của hai thời điểm tính bằng năm, nó là
$$ \theta_1^2 e^{-\frac{d^2}{2 \theta_2^2}} + \theta_3^2 \exp\Big( -\frac{d^2}{2 \theta_4^2} - \frac{2 \sin^2(\pi d)}{\theta_5^2} \Big) + \theta_6^2 \Big( 1 + \frac{d^2}{2 \theta_8 \theta_7^2} \Big)^{-\theta_8} + \theta_9^2 e^{-\frac{d^2}{2 \theta_{10}^2}} , $$ {#eq:gpr-mauna-loa}
với nhiễu độc lập có phương sai $\theta_{11}^2$. Các số hạng ứng với xu hướng chậm, chu kỳ mùa, những bất thường kéo dài vài năm, và các sai số kéo dài vài tuần. Hai số hạng đầu và số hạng cuối là hàm hiệp phương sai theo @prop:gpr-closure và @ex:gpr-four-covariances. Ta cố định $\theta_8 = 1$. Khi đó số hạng thứ ba bằng $\theta_6^2$ nhân với hàm đặc trưng của một phân phối Laplace (@ex:chf-laplace-cauchy), nên @thm:gpr-spectral áp dụng được. Khi để $\theta_8$ tự do, hàm log hợp lý tăng chậm, khoảng $2$, trong khi $\theta_8$ chạy về $0$.

Hàm `Fit` với $30$ điểm xuất phát từ hạt giống $1$ kết thúc tại ba cực đại địa phương khác nhau. Hàm log hợp lý bằng $-162.09$ tại cực đại tốt nhất, đạt được từ $5$ điểm xuất phát. Nó bằng $-162.27$ tại cực đại thứ hai, đạt được từ $23$ điểm, và bằng $-180.17$ tại cực đại thứ ba. Hai cực đại đầu khác nhau chủ yếu ở xu hướng.

| | cực đại tốt nhất | cực đại thứ hai |
| --- | --- | --- |
| xu hướng, cỡ $\theta_1$ và độ dài $\theta_2$ | $195$ ppm, $127$ năm | $60$ ppm, $36$ năm |
| chu kỳ mùa, cỡ $\theta_3$ và độ dài $\theta_4$ | $2.8$ ppm, $146$ năm | $2.8$ ppm, $144$ năm |
| nhiễu $\theta_{11}$ | $0.20$ ppm | $0.20$ ppm |
| 2016 đến 2025 từ 2015: sai số trung bình | $2.30$ ppm | $0.98$ ppm |
| số tháng nằm trong dải $95$ phần trăm | $50$ trên $120$ | $117$ trên $120$ |
| tháng 12 năm 2025: sai số, nửa độ rộng của dải | $3.98$, $3.01$ ppm | $1.86$, $5.72$ ppm |
| trước một tháng: sai số tuyệt đối trung bình | $0.29$ ppm | $0.28$ ppm |

Sai số là giá trị đo được trừ đi dự đoán, và các dải dành cho các giá trị có nhiễu. Quy tắc là lấy hàm hợp lý tốt nhất. Vậy dự báo của ta lập vào cuối năm 2015 là cột thứ nhất, và nó thất bại (@fig:gpr-mauna-loa). Sai số trung bình của nó lớn hơn $2.03$ ppm của công thức trong Mục 9.1.

::: figure fig:gpr-mauna-loa {fig=p4-gpr-mauna-loa width=1.0 panels=2}
Dự đoán cho 2016 đến 2025 từ các tháng đến hết tháng 12 năm 2015 với dải $95$ phần trăm, và các tháng để riêng ra (các chấm). (a) Tại cực đại tốt nhất, các giá trị đo được rời khỏi dải ở phía trên. (b) Tại cực đại thứ hai, dải rộng hơn và chứa $117$ trong $120$ tháng.
:::

Vì sao hai bộ tham số giải thích quá khứ tốt như nhau lại bất đồng về tương lai? Trong bộ thứ nhất, xu hướng có độ dài $127$ năm. Nó gần như cố định trong mười năm, nên dải vẫn hẹp. Trong bộ thứ hai, xu hướng có thể uốn cong trong vài thập kỷ. Dữ liệu $58$ năm chứa chưa đến hai độ dài như vậy, và một chênh lệch $0.18$ trong hàm log hợp lý không là bằng chứng cho bộ nào cả.

Dải coi các tham số và giá trị trung bình đã trừ đi là đã biết, nên nó quá hẹp so với một mức nghi ngờ trung thực. Cũng vậy, $120$ tháng không cho $120$ phép kiểm tra độc lập. Các sai số của một dự báo có chung sai số của một xu hướng, nên con số $117$ trên $120$ gần như chỉ là một lần thử may mắn.

Dự đoán cho tháng tiếp theo là một phép kiểm tra tốt hơn. Với các tham số của năm 2015, với mỗi tháng để riêng ra, ta lấy điều kiện theo mọi tháng trước nó. Nửa độ rộng của dải là $0.58$ ppm, và cả hai cột cho kết quả gần như nhau: $107$ và $109$ trong $120$ tháng nằm trong dải, trong khi kỳ vọng là $114$. Với mười năm, câu trả lời phụ thuộc vào điều người ta tin về xu hướng.

::: check chk:gpr-regression
1. Hai quan sát tại cùng một thời điểm $t_1 = t_2$ và $\sigma^2 = 0$. Điều gì hỏng, và điều đó có nghĩa gì?
2. Trong @ex:gpr-toy, dự đoán làm gì tại thời điểm $100$?
3. Vì sao phương sai của một dự đoán không cho thấy một giá trị $y_i$ là giá trị ngoại lai?
:::
