---
title: Khoảng cách đến trạng thái dừng
source: content/P4-stochastic-processes/04-mixing-first-look/02-mixt-distance.md
source_hash: "7603d8fc"
translator: agent
reviewed_by: ""
---

Trong chương này, $P$ là ma trận chuyển của một xích tối giản trên một tập hữu hạn $S$ có ít nhất hai trạng thái, và $\pi$ là [[stationary-distribution|phân phối dừng]] của nó. Phân phối này tồn tại, duy nhất, và $\pi(x) > 0$ với mỗi $x$ (@thm:stationary-exists-unique). Thời gian được viết là $t = 0, 1, 2, \ldots$, và $\log$ là lôgarit tự nhiên. Khi một định lý cần thêm điều kiện, chẳng hạn tính không tuần hoàn hay tính khả nghịch, nó sẽ nói rõ.

Nhắc lại từ P1 rằng với các phân phối $\mu$ và $\nu$ trên $S$
$$ d_{TV}(\mu, \nu) = \max_{B \subseteq S} |\mu(B) - \nu(B)| = \frac12 \sum_{y \in S} |\mu(y) - \nu(y)| = \sum_{y} (\mu(y) - \nu(y))^+ . $$ {#eq:mixt-tv}
Ta viết $P^t(x, \cdot)$ cho phân phối của $X_t$ khi xuất phát từ $x$, và đặt
$$ d(t) = \max_{x \in S} d_{TV}(P^t(x, \cdot), \pi) , \qquad \bar d(t) = \max_{x, y \in S} d_{TV}(P^t(x, \cdot), P^t(y, \cdot)) . $$ {#eq:mixt-d}
Đại lượng thứ nhất là đại lượng mà ta muốn. Đại lượng thứ hai so sánh hai điểm xuất phát và không nhắc đến $\pi$, và nó có tính chất đại số tốt hơn.

::: proposition prop:mixt-submultiplicative (Hai khoảng cách) {lean="none: thư viện này chỉ có việc khoảng cách không tăng theo thời gian"}
Với mọi $s, t \ge 0$:

1. $d(t) \le \bar d(t) \le 2 d(t)$;
2. $\bar d(s + t) \le \bar d(s) \, \bar d(t)$;
3. $d(t + 1) \le d(t)$ và $d(s + t) \le d(s) \, \bar d(t)$.
:::

::: proof
Hướng chứng minh: viết hiệu của hai phân phối như một khối lượng di chuyển, rồi để khối lượng đó di chuyển trong $t$ bước.

1. Bất đẳng thức thứ hai là bất đẳng thức tam giác qua $\pi$. Với bất đẳng thức thứ nhất, cho $B \subseteq S$. Vì $\pi$ dừng nên $\pi(B) = \sum_y \pi(y) P^t(y, B)$. Vậy $P^t(x, B) - \pi(B) = \sum_y \pi(y) (P^t(x, B) - P^t(y, B)) \le \bar d(t)$.

2. Cho $\mu$ và $\nu$ là các phân phối trên $S$ với $\delta = d_{TV}(\mu, \nu) > 0$. Theo @eq:mixt-tv, các hàm $\mu' = (\mu - \nu)^+/\delta$ và $\nu' = (\nu - \mu)^+/\delta$ là các phân phối, và $\mu - \nu = \delta(\mu' - \nu')$. Do đó
$$ \mu P^t - \nu P^t = \delta \, (\mu' P^t - \nu' P^t) = \delta \sum_{x, y} \mu'(x) \nu'(y) \big( P^t(x, \cdot) - P^t(y, \cdot) \big) . $$
Giá trị của tổng tại mỗi tập $B$ không vượt quá $\bar d(t)$, vì các trọng số có tổng bằng 1. Vậy
$$ d_{TV}(\mu P^t, \nu P^t) \le d_{TV}(\mu, \nu) \, \bar d(t) . $$ {#eq:mixt-contraction}
Điều này cũng đúng khi $\delta = 0$. Với $\mu = P^s(x, \cdot)$ và $\nu = P^s(y, \cdot)$, nó chính là khẳng định thứ hai.

3. Lấy $\mu = P^s(x, \cdot)$ và $\nu = \pi$ trong @eq:mixt-contraction. Vì $\pi P^t = \pi$, ta được $d(s + t) \le d(s) \, \bar d(t)$. Trường hợp một bước, với $\bar d(1) \le 1$, là khẳng định thứ nhất.
:::

Phần 2 là lý do khiến một con số mô tả được tốc độ của một xích. Nếu $\bar d(s) \le e^{-1}$ với một $s$ nào đó thì $\bar d(ks) \le e^{-k}$ với mỗi $k$. Vậy sau thời điểm $s$, cứ sau mỗi đoạn $s$ bước, khoảng cách giảm ít nhất theo thừa số $e$.

## Thời gian trộn

::: definition def:mixt-mixing-time (Thời gian trộn)
Cho $0 < \varepsilon < 1$. **Thời gian trộn** của xích ở mức $\varepsilon$ là
$$ t_{\mathrm{mix}}(\varepsilon) = \min \{ t \ge 0 : d(t) \le \varepsilon \} . $$
:::

::: lean def:mixt-mixing-time
:::

Với một xích không tuần hoàn, định lý hội tụ cho $d(t) \to 0$, nên $t_{\mathrm{mix}}(\varepsilon)$ hữu hạn. Vì $d$ không tăng nên $d(t) \le \varepsilon$ với mọi $t \ge t_{\mathrm{mix}}(\varepsilon)$. Mức thường dùng là $\varepsilon = \frac14$. Cách chọn mức không quan trọng lắm, vì mọi mức dưới $\frac12$ kiểm soát tất cả các mức khác:
$$ t_{\mathrm{mix}}(2^{-k}) \le k \, t_{\mathrm{mix}}(\tfrac14) \qquad (k \ge 1) . $$ {#eq:mixt-levels}
Thật vậy, với $t = t_{\mathrm{mix}}(\frac14)$ ta có $\bar d(t) \le 2 d(t) \le \frac12$. Vậy $d(kt) \le \bar d(kt) \le 2^{-k}$ theo @prop:mixt-submultiplicative.

::: example ex:mixt-cycle-distance (Chu trình 20 trạng thái)
Một bước đi trên chu trình $\mathbb{Z}_{20}$ đứng yên với xác suất $\frac12$ và bước sang mỗi đỉnh kề trong hai đỉnh kề với xác suất $\frac14$. Phân phối dừng của nó là phân phối đều. Các lũy thừa của ma trận $20 \times 20$ cho $d(10) \approx 0.535$, $d(37) \approx 0.255$ và $d(38) \approx 0.248$. Vậy $t_{\mathrm{mix}}(\frac14) = 38$ (@fig:mixt-distance). Với khoảng cách thứ hai, $\bar d(20) \approx 0.765$ và $\bar d(40) \approx 0.469$, và $\bar d(20)^2 \approx 0.586$ là một cận đúng nhưng không chặt cho $\bar d(40)$. Theo @eq:mixt-levels, $t_{\mathrm{mix}}(\frac1{128}) \le 7 \cdot 38 = 266$. Giá trị thật là 178.
:::

::: figure fig:mixt-distance {fig=p4-mixt-distance width=1.0 panels=2}
Bước đi lười trên chu trình 20 trạng thái. Ở (a), phân phối của $X_t$ lan từ một đỉnh nhọn thành phân phối đều với giá trị $\frac1{20}$, vạch chia ở giữa trục đứng là $\frac1{10}$. Ở (b), khoảng cách bắt đầu từ $\frac{19}{20}$ và giảm xuống $\frac14$ sau 38 bước.
:::

::: algorithm alg:mixt-tv (Khoảng cách qua các lũy thừa của ma trận)
Hàm này nhân $P^t$ với $P$ ở mỗi bước và lấy hàng xa $\pi$ nhất. Với một xích có $N$ trạng thái, mỗi bước tốn $N^3$ phép nhân, nên hàm dùng được cho vài trăm trạng thái.

```go file=examples/P4/mixing/mixing.go region=tv
// Mul returns the matrix product PQ.
func Mul(P, Q Matrix) Matrix {
    R := zero(len(P))
    for x := range P {
        for z, p := range P[x] {
            for y, q := range Q[z] {
                R[x][y] += p * q
            }
        }
    }
    return R
}

// TV returns the total variation distance of two laws on the same finite set.
func TV(mu, nu []float64) float64 {
    s := 0.0
    for i := range mu {
        s += math.Abs(mu[i] - nu[i])
    }
    return s / 2
}

// Distance returns d(0), ..., d(T): d(t) is the largest total variation distance between a row of P^t and the
// stationary law pi.
func Distance(P Matrix, pi []float64, T int) []float64 {
    d, Pt := make([]float64, T+1), zero(len(P))
    for x := range Pt {
        Pt[x][x] = 1
    }
    for t := range d {
        for x := range Pt {
            d[t] = max(d[t], TV(Pt[x], pi))
        }
        Pt = Mul(Pt, P)
    }
    return d
}

// MixingTime returns the first t with d[t] <= eps, or -1 if there is none.
func MixingTime(d []float64, eps float64) int {
    for t, v := range d {
        if v <= eps {
            return t
        }
    }
    return -1
}
```
:::

::: lean alg:mixt-tv
:::

## Các xích lười

Bước đi trên chu trình luôn di chuyển không bao giờ đến gần phân phối đều nếu số trạng thái $n$ là chẵn. Ở các thời điểm chẵn, nó nằm trên các trạng thái có cùng tính chẵn lẻ với điểm xuất phát, nên $d(t) \ge \frac12$ với mỗi $t$. Đây là tính tuần hoàn của Chương 2, và nó có một cách chữa đơn giản.

::: definition def:mixt-lazy (Xích lười)
Một xích là một **xích lười** nếu $P(x, x) \ge \frac12$ với mỗi trạng thái $x$. Phiên bản lười của một ma trận chuyển $P$ là $\frac12 (P + I)$.
:::

::: lean def:mixt-lazy
:::

Phiên bản lười tung một đồng xu cân đối trước mỗi bước và đứng yên nếu đồng xu ra mặt ngửa. P1 và @exr:cmc-lazy đã chứng tỏ rằng nó tối giản và không tuần hoàn nếu $P$ tối giản, và nó có cùng phân phối dừng. Ngược lại, mỗi xích lười là phiên bản lười của xích có ma trận $2P - I$, ma trận này có các phần tử không âm. Cái giá phải trả là một thừa số 2 về thời gian, vì phiên bản lười chỉ di chuyển khoảng $t/2$ lần trong $t$ bước. Bù lại, nó không có tính tuần hoàn, và Mục 4.6 cho thấy một lợi ích thứ hai: các trị riêng của nó không âm.

::: pitfall pit:mixt-level (Mức một nửa không nói lên điều gì)
Các mức trong chương này đều dưới $\frac12$. Tại $\varepsilon = \frac12$, cận $\bar d(t) \le 2 d(t)$ chỉ cho $\bar d(t) \le 1$, và @eq:mixt-levels không có dạng tương tự. Bước đi luôn di chuyển trên một chu trình chẵn có $d(t) = \frac12$ trong giới hạn, và nó không bao giờ trộn ở bất kỳ mức nào thấp hơn.
:::

::: check chk:mixt-distance
1. Một xích có $d(100) \le 0.1$. Hãy chặn $d(300)$.
2. Các hàng của $P$ đều bằng nhau. Khi đó $\pi$, $d(1)$ và $t_{\mathrm{mix}}(\varepsilon)$ là gì?
3. Vì sao cực đại theo các điểm xuất phát trong $d(t)$ cũng là một cận cho một điểm xuất phát ngẫu nhiên?
:::
