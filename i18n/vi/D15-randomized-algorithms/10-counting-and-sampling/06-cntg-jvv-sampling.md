---
title: "Lấy mẫu từ việc đếm"
source: content/D15-randomized-algorithms/10-counting-and-sampling/06-cntg-jvv-sampling.md
source_hash: "e6b77fa0"
translator: agent
reviewed_by: ""
---

Bây giờ chúng ta đi theo chiều ngược lại. Giả sử chúng ta có thể đếm gần đúng, và chúng ta muốn các mẫu gần đều. Với các số đếm chính xác, phương pháp là đơn giản: hãy đi xuống cây tự quy dẫn, và tại mỗi nút, đi đến một con với xác suất bằng tỉ lệ các nghiệm của con đó. Khi đó một nghiệm $\omega$ ở cuối đường đi $x = y_0, y_1, \dots, y_t$ được đi đến với xác suất
$$
\frac{f(y_1)}{f(y_0)} \cdot \frac{f(y_2)}{f(y_1)} \cdots
    \frac{f(y_t)}{f(y_{t-1})} = \frac{f(y_t)}{f(x)} = \frac{1}{f(x)} ,
$$
vì lá $y_t$ có một nghiệm. Vậy đầu ra là đều chính xác (@exr:cntg-exact-sampler). Với các số đếm ước lượng, mỗi tỉ lệ hơi sai, và các sai số nhân lên dọc theo đường đi. Một bước loại bỏ cuối cùng khử độ chệch này.

## Bộ lấy mẫu

Cho $\Omega$ là tự quy dẫn (@def:cntg-self-reducible), và cho $d \ge 1$ và $k$ là các cận của độ sâu và của số con cho đầu vào $x$. Chúng ta gọi sơ đồ cho $f$ tại một nút $y$ theo cách sau. Với một lá, chúng ta dùng số đếm chính xác của nó, $0$ hoặc $1$. Với một nút khác, chúng ta chạy sơ đồ với độ chính xác $\eta/2$ và lấy trung vị của một số lẻ lần chạy, số này ít nhất là $8 \ln(1/\delta')$, với các bit ngẫu nhiên mới cho mỗi lần gọi. Chúng ta viết $\hat C(y)$ cho kết quả của một lần gọi.

::: algorithm alg:cntg-jvv-sampler (Bộ lấy mẫu của Jerrum, Valiant và Vazirani) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the output as a PMF and the walk as a PMF.map"}
Đầu vào: một đầu vào $x$, một dung sai $\delta \in (0, 1)$, các cận $d$ và $k$, và một sơ đồ cho $f$. Đầu ra: một phần tử của $\Omega(x)$, hoặc $\bot$.

1. Đặt $\eta = 1/(2d + 2)$, $\delta' = \delta/(3(dk + 1))$ và $R = \lceil 2e \ln(3/\delta) \rceil$.
2. Tính $\hat C = \hat C(x)$. Nếu $\hat C = 0$, cho ra $\bot$ và dừng. Nếu không, đặt $\beta = e^{-(2d + 1)\eta}/\hat C$.
3. Thực hiện nhiều nhất $R$ lần thử, mỗi lần theo các bước 4 và 5. Một lần thử bắt đầu tại $y = x$ với $\tilde p = 1$.
4. Khi $y$ chưa phải là một lá, tìm các con $y_1, \dots, y_j$ của nó và gọi $c_i = \hat C(y_i)$ với mỗi $i$. Nếu mọi $c_i$ bằng $0$ thì lần thử thất bại. Nếu không, chọn $i$ với xác suất $c_i/(c_1 + \dots + c_j)$, nhân $\tilde p$ với xác suất này, và đặt $y = y_i$.
5. Nếu lá $y$ không có nghiệm thì lần thử thất bại. Nếu không, cho $\omega$ là nghiệm của $x$ mà lá đó cho. Với xác suất $\min(1, \beta/\tilde p)$, cho ra $\omega$ và dừng; nếu không thì lần thử thất bại.
6. Nếu cả $R$ lần thử đều thất bại, cho ra $\bot$.
:::

Số $\tilde p$ là xác suất ước lượng của đường đi. Lần thử giữ $\omega$ với một xác suất tỉ lệ với $1/\tilde p$, chừng nào $\beta/\tilde p \le 1$. Đây là phép lấy mẫu loại bỏ (@thm:rejection-correct) với hàm bao $\beta$. Thừa số $e^{-(2d + 1)\eta}$ trong $\beta$ làm cho $\beta$ nhỏ hơn mọi $\tilde p$ khi mọi lần gọi đều tốt, và lựa chọn $\eta = 1/(2d + 2)$ giữ xác suất chấp nhận ít nhất vào khoảng $1/e$.

Chứng minh có bốn bước.

1. Một lần gọi nằm trong phạm vi thừa số $e^{\pm \eta}$ của giá trị thật, ngoại trừ với xác suất không quá $\delta'$.
2. Nếu mọi lần gọi trên đường đi đến $\omega$ đều tốt thì lần thử cho ra $\omega$ với xác suất đúng bằng $\beta$.
3. Vậy một lần thử cho ra mỗi nghiệm với gần như cùng một xác suất, và nó thành công với xác suất ít nhất là $1/(2e)$.
4. $R$ lần thử và các biến cố xấu cộng thêm nhiều nhất là $\delta$ vào khoảng cách đến phân phối đều.

::: theorem thm:cntg-jvv-sampling (Lấy mẫu từ việc đếm) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Cho $\Omega$ là tự quy dẫn, và cho $f$ có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ. Khi đó @alg:cntg-jvv-sampler là một bộ lấy mẫu gần đều thời gian đa thức đầy đủ cho $\Omega$. Với mỗi đầu vào $x$ và mỗi $\delta \in (0, 1)$, đầu ra của nó là $\bot$ nếu $\Omega(x) = \emptyset$. Nếu $\Omega(x) \ne \emptyset$ thì đầu ra của nó cách phân phối đều trên $\Omega(x)$ không quá $\delta$ theo khoảng cách biến phân toàn phần. Thời gian chạy bị chặn bởi một đa thức theo $|x|$ và $\ln(1/\delta)$.
:::

::: proof
*Bước 1.* Gọi $\hat C(y)$ là *tốt* nếu $e^{-\eta} f(y) \le \hat C(y) \le e^{\eta} f(y)$. Với $0 \le t \le 1$, chuỗi của $e^{-t}$ đan dấu với các số hạng có độ lớn giảm dần, nên $e^{-t} \le 1 - t + t^2/2 \le 1 - t/2$. Cũng có $1 + t/2 \le e^{t}$. Vậy khoảng $[(1 - \eta/2) f(y), (1 + \eta/2) f(y)]$ nằm trong cửa sổ của một lần gọi tốt. Theo mẹo trung vị (@prop:bins-median-trick), mỗi lần gọi là tốt với xác suất ít nhất là $1 - \delta'$. Các lần gọi tại các lá luôn tốt. Một lần gọi tốt tại một nút có $f(y) = 0$ cho $0$.

*Bước 2.* Cố định một giá trị của $\hat C$ là tốt và dương, nên $f(x) > 0$. Viết $N = f(x)$. Với $\hat C$ đã cho, các lần thử là độc lập và có cùng phân phối. Để phân tích một lần thử, chúng ta có thể giả sử rằng lần thử đã thực hiện trước một lần gọi tại mỗi nút của cây, với các bit độc lập. Khi đó nó dùng lần gọi của $y_i$ khi nó cần. Điều này không thay đổi phân phối của lần thử. Cố định $\omega \in \Omega(x)$, và cho $x = y_0, \dots, y_t$ là đường đi đến lá của nó, với $t \le d$. Cho $s_r$ là tỉ lệ ước lượng của $y_{r+1}$ trong số các con của $y_r$, hoặc $0$ nếu mọi lần gọi của các con này bằng $0$. Với các lần gọi đã cho, lần thử đi theo đường đi với xác suất $\tilde p = s_0 \cdots s_{t-1}$ và sau đó chấp nhận với xác suất $\min(1, \beta/\tilde p)$. Vậy xác suất để lần thử cho ra $\omega$ là
$$
q_\omega = \mathbb{E} \min(\tilde p, \beta) .
$$
Cho $B_\omega$ là biến cố các lần gọi tại mọi con của $y_0, \dots, y_{t-1}$ đều tốt. Có nhiều nhất $dk$ lần gọi như vậy, nên cận hợp (@thm:union-bound) cho $\mathbb{P}(B_\omega) \ge 1 - \gamma$ với $\gamma = dk\delta'$. Trên $B_\omega$, mỗi tỉ lệ thỏa mãn $s_r \ge e^{-2\eta} f(y_{r+1})/f(y_r)$, vì lần gọi của $y_{r+1}$ ít nhất bằng $e^{-\eta}$ nhân với số đếm của nó, và tổng các lần gọi của các con không quá $e^{\eta} f(y_r)$. Vậy trên $B_\omega$,
$$
\tilde p \ge e^{-2t\eta} \, \frac{f(y_t)}{f(x)}
    \ge \frac{e^{-2d\eta}}{N}
    \ge \frac{e^{-(2d + 1)\eta}}{\hat C} = \beta ,
$$
trong đó bước cuối cùng dùng $\hat C \ge e^{-\eta} N$. Do đó $\min(\tilde p, \beta) = \beta$ trên $B_\omega$, và luôn có $\min(\tilde p, \beta) \le \beta$. Điều này cho
$$
(1 - \gamma) \beta \le q_\omega \le \beta .
$$ {#eq:cntg-trial-law}

*Bước 3.* Một lần thử chỉ cho ra các nghiệm của $x$, vì nó thất bại tại một lá không có nghiệm. Cho $a = \sum_\omega q_\omega$ là xác suất để một lần thử thành công. Theo @eq:cntg-trial-law, $(1 - \gamma) N\beta \le a \le N\beta$. Ngoài ra, $\hat C \le e^{\eta} N$ cho $N\beta \ge e^{-(2d + 2)\eta} = e^{-1}$. Ta có $\gamma = dk\delta' < \delta/3 < \frac12$, nên $a \ge 1/(2e)$.

*Bước 4.* Cho $\lambda(\omega) = q_\omega/a$, là phân phối của đầu ra của một lần thử thành công, và cho $u$ là phân phối đều trên $\Omega(x)$. Theo @eq:cntg-trial-law, $\lambda(\omega) \ge (1 - \gamma)\beta/(N\beta) = (1 - \gamma)/N$. Với một tập nghiệm $C$, $u(C) - \lambda(C) \le |C| \gamma/N \le \gamma$. Cùng cận đó cho phần bù của $C$ cho $\lambda(C) - u(C) \le \gamma$, vì cả hai phân phối có tổng khối lượng $1$ trên $\Omega(x)$. Vậy $d_{TV}(\lambda, u) \le \gamma$. Đầu ra của thuật toán là $\omega$ với xác suất
$$
\sum_{r=1}^{R} (1 - a)^{r-1} q_\omega
    = \big(1 - (1 - a)^R\big) \lambda(\omega) ,
$$
và là $\bot$ với xác suất $(1 - a)^R$. Vậy phân phối $\nu$ của nó khác $\lambda$ nhiều nhất là $(1 - a)^R$ trên mỗi tập, và
$$
d_{TV}(\nu, u) \le \gamma + \Big(1 - \frac{1}{2e}\Big)^R
    \le \gamma + e^{-R/(2e)} \le \gamma + \frac{\delta}{3} ,
$$
theo cách chọn $R$. Lần gọi $\hat C$ tại gốc là xấu với xác suất không quá $\delta'$, và khi đó chúng ta chặn khoảng cách bởi $1$. Vậy với mỗi tập $C$, xác suất để đầu ra nằm trong $C$ khác $u(C)$ nhiều nhất là
$$
\delta' + \gamma + \frac{\delta}{3} = (dk + 1)\delta' + \frac{\delta}{3}
    = \frac{2\delta}{3} \le \delta .
$$

Nếu $\Omega(x) = \emptyset$ thì mọi lá của cây đều không có nghiệm, nên mọi lần thử đều thất bại, và đầu ra là $\bot$. Về thời gian, thuật toán thực hiện nhiều nhất $1 + Rdk$ lần gọi. Mỗi lần gọi chạy sơ đồ $O(\ln(1/\delta'))$ lần với độ chính xác $\eta/2 = 1/(4d + 4)$ trên một đầu vào có độ dài không quá $|x|$. Ở đây $d$ và $k$ là các đa thức theo $|x|$, và $\ln(1/\delta') = \ln(3(dk + 1)) + \ln(1/\delta)$. Vậy thời gian bị chặn bởi một đa thức theo $|x|$ và $\ln(1/\delta)$.
:::

Đây là một thuật toán Monte Carlo. Nó luôn dừng sau nhiều nhất $R$ lần thử, nhưng với một xác suất nhỏ, đầu ra của nó có thể là $\bot$, hoặc hơi bị chệch. Cùng với @thm:cntg-jvv-counting cho các dãy, điều này chứng minh cả hai nửa của định lý của Jerrum, Valiant và Vazirani cho các cặp ghép và cho các bài toán khác của @ex:cntg-self-reducible có các dãy. @fig:cntg-jvv cho thấy một lần thử của bộ lấy mẫu trên cây của @fig:cntg-tree.

```go file=examples/D15/counting/jvv.go region=jvv-sample
// JVVSample runs alg:cntg-jvv-sampler for the matchings of g with the
// approximate counter est, whose answers should be within the factor e^eta of
// the truth, and the depth bound d of the tree. It computes the estimate C of
// the root once and beta = e^(-(2d+1) eta)/C. Then it runs at most r trials.
// A trial runs the walk and accepts the matching with the chance min(1,
// beta/p). The leaf has one matching, so p is the estimated chance of the
// matching. JVVSample returns the first accepted matching, the number of
// trials it used, and false if none is accepted.
func JVVSample(c *Counter, est func(uint64) float64, eta float64, d, r int,
    rng *rand.Rand) (Matching, int, bool) {
    cRoot := est(c.All())
    if cRoot <= 0 {
        return nil, 0, false
    }
    beta := math.Exp(-float64(2*d+1)*eta) / cRoot
    for i := 1; i <= r; i++ {
        m, p, ok := JVVWalk(c, est, rng)
        if ok && rng.Float64() < math.Min(1, beta/p) {
            return m, i, true
        }
    }
    return nil, r, false
}

```

::: figure fig:cntg-jvv {fig=d15-cntg-jvv width=0.95}
Một lần chạy của lần thử của @alg:cntg-jvv-sampler trên cây của @fig:cntg-tree, với $d = 4$ và $\eta = \frac{1}{10}$. (a) Các tỉ lệ ước lượng trên các bước của cây, từ một bộ đếm sai một thừa số nằm giữa $e^{-\eta}$ và $e^{\eta}$ tại một số nút. (b) Xác suất ước lượng $\tilde p$ của mỗi cặp ghép trong $7$ cặp ghép, dưới dạng một cột, và mức $\beta$. Một lần thử đi đến $\omega$ giữ nó với xác suất $\beta/\tilde p$; điều này cắt mỗi cột xuống đến mức $\beta$.
:::

::: example ex:cntg-c6-sampler (Một phép thử trên chu trình có sáu đỉnh)
Chu trình $C_6$ có $18$ cặp ghép, và cây của nó có độ sâu $d = 6$, nên $\eta = \frac{1}{14}$. Chương trình `TestNumbersJVVSampler` dùng một bộ đếm có các câu trả lời luôn nằm trong phạm vi thừa số $e^{\pm \eta}$ của giá trị thật, nên không có lần gọi nào là xấu. Nó cho phép $R = 27$ lần thử cho mỗi mẫu, là giá trị $\lceil 2e \ln 120 \rceil$ với $\delta = \frac{1}{40}$. Với bộ sinh `rand.NewPCG(2026, 61)`, nó rút $18000$ mẫu. Không mẫu nào là $\bot$, và cả $18$ cặp ghép đều xuất hiện. Thống kê của phép kiểm định Pearson (@def:sim-chi-squared) so với phân phối đều là $13.31$, thấp hơn nhiều so với $40.79$, là giá trị mà một biến $\chi^2$ với $17$ bậc tự do vượt quá với xác suất $0.001$. $18000$ mẫu đã dùng $45704$ lần thử, nên một lần thử thành công với tần suất $0.3938$, với khoảng tin cậy $95\%$ là $0.3938 \pm 0.0045$. Ở đây, Bước 3 của chứng minh hứa hẹn ít nhất $N\beta \ge e^{-1} \approx 0.3679$, vì không có lần gọi nào là xấu.
:::

::: check chk:cntg-jvv-sampling

1. Vì sao thuật toán tính $\hat C(x)$ một lần, trước các lần thử, chứ không tính một lần trong mỗi lần thử?
2. Với một bộ đếm chính xác và $\eta = 0$, $\tilde p$, $\beta$ và xác suất chấp nhận là gì?
:::
