---
title: "Đếm các cặp ghép"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/05-canp-count.md
source_hash: "340e08b2"
translator: agent
reviewed_by: ""
---

Chương 10 đã đếm các cặp ghép bằng một tích các tỉ số, trong đó mỗi tỉ số so sánh các cặp ghép của hai đồ thị khác nhau ở một cạnh. Các bộ lấy mẫu cho các đồ thị đó được giả sử là có sẵn. Bây giờ chúng ta có một bộ lấy mẫu, nhưng cho mô hình monome-đime trên một đồ thị cố định $G$. Vậy chúng ta thay đổi hoạt độ thay cho đồ thị. Như trước, $G$ có $n$ đỉnh và $m \ge 1$ cạnh, và $Z(\lambda) = \sum_k m_k \lambda^k$.

Hàm phân hoạch tại $\lambda = 0$ là $Z(0) = m_0 = 1$, vì chỉ cặp ghép rỗng được tính. Tại hoạt độ đích $\lambda^*$, nó là số chúng ta muốn tìm; với $\lambda^* = 1$, nó là $|\mathcal{M}(G)|$. Chúng ta đi từ $0$ đến $\lambda^*$ theo các bước nhỏ tới mức mỗi tỉ số của các hàm phân hoạch ít nhất là $1/e$. Chúng ta viết $\lambda_0, \lambda_1, \dots$ cho các hoạt độ của các bước này. Các $\lambda_i$ này là các hoạt độ, không phải các trị riêng của @sec:canp-dirichlet.

::: proposition prop:canp-activity-steps (Một dãy các hoạt độ) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with Polynomial.eval for the partition function"}
Cho $\lambda^* \ge 1/m$. Đặt $\lambda_0 = 0$, $\lambda_1 = 1/m$, và $\lambda_i = \min\{\lambda^*, \lambda_{i-1} (1 + 2/n)\}$ với $i \ge 2$, và cho $r$ là chỉ số nhỏ nhất với $\lambda_r = \lambda^*$. Khi đó
$$
\frac{Z(\lambda_{i-1})}{Z(\lambda_i)} \ge \frac1e \quad (1 \le i \le r) , \qquad
    r = 1 + \Big\lceil \frac{\ln(m \lambda^*)}{\ln(1 + 2/n)} \Big\rceil \le 2 + \frac{n + 2}{2} \ln(m \lambda^*) .
$$
:::

::: proof
Với $i = 1$: một cặp ghép có $k$ cạnh là một tập gồm $k$ cạnh, nên $m_k \le \binom{m}{k}$, và
$$
Z(1/m) = \sum_k m_k m^{-k} \le \sum_k \binom{m}{k} m^{-k} = \Big(1 + \frac1m\Big)^m \le e .
$$
Vậy $Z(\lambda_0) / Z(\lambda_1) = 1 / Z(1/m) \ge 1/e$. Với $i \ge 2$, ta có $\lambda_i \le \lambda_{i-1} (1 + 2/n)$, và $m_k = 0$ với $k > n/2$. Vậy
$$
Z(\lambda_i) = \sum_{k \le n/2} m_k \lambda_i^k \le \Big(1 + \frac2n\Big)^{n/2} \sum_k m_k \lambda_{i-1}^k \le e \, Z(\lambda_{i-1}) ,
$$
vì $1 + x \le e^x$. Về số bước: $\lambda_i = \min\{\lambda^*, m^{-1} (1 + 2/n)^{i-1}\}$ với $i \ge 1$, và số này bằng $\lambda^*$ lần đầu tiên khi $(i - 1) \ln(1 + 2/n) \ge \ln(m \lambda^*)$. Điều này cho công thức của $r$. Về cận, $\lceil y \rceil \le y + 1$, và $\ln(1 + x) \ge x/(1 + x)$ với $x > -1$, nên $\ln(1 + 2/n) \ge 2/(n + 2)$.
:::

```go file=examples/D15/matchings/count.go region=activities
// Activities returns the activities of Proposition canp-activity-steps for
// a graph with n vertices and m >= 1 edges and a target lstar > 0:
// lambda_0 = 0, lambda_1 = min(1/m, lstar), and then lambda_i =
// lambda_{i-1} (1 + 2/n), where the last one is cut down to lstar.
func Activities(n, m int, lstar *big.Rat) []*big.Rat {
    l := []*big.Rat{new(big.Rat), big.NewRat(1, int64(m))}
    if l[1].Cmp(lstar) >= 0 {
        l[1].Set(lstar)
        return l
    }
    f := big.NewRat(int64(n+2), int64(n))
    for {
        next := new(big.Rat).Mul(l[len(l)-1], f)
        if next.Cmp(lstar) >= 0 {
            return append(l, new(big.Rat).Set(lstar))
        }
        l = append(l, next)
    }
}
```

Mỗi tỉ số có một bộ ước lượng không chệch từ phân phối tại hoạt độ lớn hơn. Nếu $M$ có phân phối $\pi_{\lambda_i}$ và $X = (\lambda_{i-1} / \lambda_i)^{|M|}$ thì
$$
\mathbb{E} X = \sum_k \frac{m_k \lambda_i^k}{Z(\lambda_i)} \Big(\frac{\lambda_{i-1}}{\lambda_i}\Big)^k = \frac{Z(\lambda_{i-1})}{Z(\lambda_i)} .
$$ {#eq:canp-ratio-estimator}
Với $i = 1$, điều này thành $X = 1$ nếu $M = \emptyset$ và $X = 0$ trong trường hợp còn lại, với quy ước $0^0 = 1$. Trong mọi trường hợp, $0 \le X \le 1$.

::: example ex:canp-p6 (Đường đi có sáu đỉnh)
Đường đi $P_6$ có $n = 6$ đỉnh, $m = 5$ cạnh, và $m_0, m_1, m_2, m_3 = 1, 5, 6, 1$, nên $|\mathcal{M}(P_6)| = 13$. Với $\lambda^* = 1$, mệnh đề cho thừa số $1 + 2/n = \frac43$ và các hoạt độ
$$
0, \ \tfrac15, \ \tfrac{4}{15}, \ \tfrac{16}{45}, \ \tfrac{64}{135}, \ \tfrac{256}{405}, \ \tfrac{1024}{1215}, \ 1 ,
$$
nên $r = 7$, so với cận $2 + 4 \ln 5 \approx 8.44$. Tỉ số đầu tiên là $1 / Z(\frac15) = \frac{125}{281} \approx 0.4448$, và sáu tỉ số còn lại là $0.8089$, $0.7760$, $0.7422$, $0.7085$, $0.6760$ và $0.7750$, tất cả đều lớn hơn $1/e \approx 0.3679$. Tích của chúng là $1/13$. Chương trình tính các số này bằng các phân số chính xác.
:::

Bây giờ đến các mẫu. Với mỗi $i$, chúng ta rút $s$ cặp ghép, mỗi cặp ghép bằng một lần chạy mới của xích Jerrum-Sinclair với hoạt độ $\lambda_i$, bắt đầu tại $\emptyset$. Chúng ta chạy xích trong $T_i$ bước, trong đó $T_i$ là cận của @thm:canp-monomer-dimer cho $t_{\mathrm{mix}}(\theta)$, với một $\theta$ nhỏ được cố định ở dưới. Chúng ta gọi các bước ở trên là một *lượt*. Vậy phân phối $\nu_i$ của mỗi mẫu có $d_{TV}(\nu_i, \pi_{\lambda_i}) \le \theta$, và các lần chạy là độc lập.

::: theorem thm:canp-count-matchings (Đếm các cặp ghép) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from thm:canp-monomer-dimer and the product estimator of Chapter 10"}
Cho $G$ có $n$ đỉnh và $m \ge 1$ cạnh, cho $\lambda^* \ge 1/m$, $0 < \varepsilon \le 1$ và $0 < \delta < 1$. Lấy các hoạt độ của @prop:canp-activity-steps, và đặt
$$
\theta = \frac{\varepsilon}{24 r} , \qquad s = \Big\lceil \frac{2304 \, r}{\varepsilon^2} \Big\rceil .
$$
Trong một lượt, cho $\bar X_i$ là trung bình của các giá trị $(\lambda_{i-1}/\lambda_i)^{|M|}$ trên $s$ mẫu với hoạt độ $\lambda_i$, và cho $W = 1/(\bar X_1 \cdots \bar X_r)$. Hãy thực hiện $2k + 1 \ge 8 \ln(1/\delta)$ lượt độc lập, và cho ra trung vị của các giá trị $W$ của chúng. Khi đó với xác suất ít nhất là $1 - \delta$, đầu ra nằm trong phạm vi thừa số $1 \pm \varepsilon$ của $Z(\lambda^*)$. Với $\lambda^* = 1$ và $m \ge 2$, thuật toán thực hiện tổng cộng
$$
O\Big( n^3 m \big(m + n \ln m + \ln(1/\varepsilon)\big) (\ln m)^2
    \, \varepsilon^{-2} \max\{1, \ln(1/\delta)\} \Big)
$$
bước của xích. Nó là một thuật toán Monte Carlo.
:::

Kế hoạch của chứng minh như sau. Xích không chính xác, nên mỗi thừa số có một độ chệch nhỏ. Chúng ta chặn tích của các độ chệch bởi $1 \pm \varepsilon/8$. Mỗi thừa số có trung bình ít nhất là $\frac14$, nên bộ ước lượng tích của Chương 10 áp dụng được với $c = 4$ và sai số $\varepsilon/6$. Hai sai số cùng nhau cho $1 \pm \varepsilon/2$ đối với tích, và $1 \pm \varepsilon$ đối với nghịch đảo của nó. Sau đó mẹo trung vị hạ xác suất thất bại xuống $\delta$.

::: proof
Cho $\mu_i = Z(\lambda_{i-1}) / Z(\lambda_i)$, là trung bình của $X$ dưới $\pi_{\lambda_i}$ theo @eq:canp-ratio-estimator, và cho $\mu_i'$ là trung bình của một giá trị $f(M) = (\lambda_{i-1}/\lambda_i)^{|M|}$ khi $M$ có phân phối $\nu_i$. Khi đó $0 \le f \le 1$. Cho $C$ là tập các cặp ghép $M$ với $\nu_i(M) > \pi_{\lambda_i}(M)$, và cho $C^c$ là phần bù của nó. Hiệu $\mu_i' - \mu_i = \sum_M f(M) \big(\nu_i(M) - \pi_{\lambda_i}(M)\big)$ không quá $\nu_i(C) - \pi_{\lambda_i}(C)$ và ít nhất là $\nu_i(C^c) - \pi_{\lambda_i}(C^c)$. Cả hai số này có giá trị tuyệt đối không quá $d_{TV}(\nu_i, \pi_{\lambda_i})$ (@def:total-variation), nên $|\mu_i' - \mu_i| \le \theta$. Đây là lập luận của @lem:cntg-biased-ratios, với một hàm thay cho một hàm chỉ thị. Theo @prop:canp-activity-steps, $\mu_i \ge 1/e$. Vậy
$$
\Big|\frac{\mu_i'}{\mu_i} - 1\Big| \le e \theta = \frac{e \, \varepsilon}{24 r} \le \frac{\varepsilon}{8 r} ,
    \qquad \mu_i' \ge \frac1e - \frac{1}{24} > \frac14 ,
$$
trong đó chúng ta đã dùng $\theta \le \frac{1}{24}$. Tích của các độ chệch $b = \prod_i \mu_i'/\mu_i$ thỏa mãn
$$
1 - \frac{\varepsilon}{8} \le \Big(1 - \frac{\varepsilon}{8 r}\Big)^r \le b \le \Big(1 + \frac{\varepsilon}{8 r}\Big)^r \le e^{\varepsilon/8} ,
$$
theo bất đẳng thức Bernoulli ở bên trái và $1 + x \le e^x$ ở bên phải. Ngoài ra $\prod_i \mu_i = Z(0)/Z(\lambda^*) = 1/Z(\lambda^*)$.

Trong một lượt, các thừa số $\bar X_1, \dots, \bar X_r$ độc lập, vì mỗi mẫu đến từ một lần chạy mới. Mỗi giá trị $x$ nằm trong $[0, 1]$, nên $x^2 \le x$, và
$$
\operatorname{Var} \bar X_i \le \frac{\mu_i'}{s} = \frac{\mu_i'^2}{s \, \mu_i'} \le \frac{4 \, \mu_i'^2}{s} .
$$
Vậy @thm:cntg-product-estimator áp dụng được với $c = 4$, với $r$ thừa số, với các trung bình $\mu_i'$ và với sai số $\varepsilon/6$, vì $s \ge 16 \cdot 4 \cdot r \cdot 36 / \varepsilon^2$. Với xác suất ít nhất là $\frac78$, tích $Y = \bar X_1 \cdots \bar X_r$ nằm trong phạm vi thừa số $1 \pm \varepsilon/6$ của $\prod_i \mu_i' = b / Z(\lambda^*)$. Trong trường hợp này
$$
1 - \frac{\varepsilon}{2} \le \Big(1 - \frac{\varepsilon}{6}\Big)\Big(1 - \frac{\varepsilon}{8}\Big) \le Y Z(\lambda^*) \le \Big(1 + \frac{\varepsilon}{6}\Big) e^{\varepsilon/8} \le 1 + \frac{\varepsilon}{2} .
$$
Bất đẳng thức bên trái đúng vì $\frac16 + \frac18 < \frac12$. Với bất đẳng thức bên phải, $g(\varepsilon) = (1 + \varepsilon/6) e^{\varepsilon/8}$ là hàm lồi với $g(0) = 1$ và $g(1) < 1.33$, nên $g(\varepsilon) \le 1 + 0.33 \, \varepsilon$ trên $[0, 1]$. Như trong Chương 10, $1/(1 + \varepsilon/2) \ge 1 - \varepsilon$ và $1/(1 - \varepsilon/2) \le 1 + \varepsilon$ với $0 < \varepsilon \le 1$. Vậy với xác suất ít nhất là $\frac78 \ge \frac34$, $W = 1/Y$ nằm trong phạm vi thừa số $1 \pm \varepsilon$ của $Z(\lambda^*)$. Mẹo trung vị (@prop:bins-median-trick) với $\theta' = Z(\lambda^*)$ và sai số $\varepsilon Z(\lambda^*)$ cho khẳng định thứ nhất.

Để đếm các bước, cho $\lambda^* = 1$. Khi đó $\bar\lambda = 1$ và $|\ln \lambda_i| \le \ln m$ với mọi $i \ge 1$. Vậy lần chạy cho một mẫu cần
$$
T_i \le 2 n m \Big( \ln \frac{24 r}{\varepsilon} + m \ln 2 + \frac{n}{2} \ln m \Big) + 1
$$
bước. Với $r = O(n \ln m)$ theo @prop:canp-activity-steps, số này là $O(n m (m + n \ln m + \ln(1/\varepsilon)))$, vì $\ln r = O(n \ln m)$. Một lượt cần $r s = O(n^2 (\ln m)^2 \varepsilon^{-2})$ mẫu, và có $2k + 1 = O(\max\{1, \ln(1/\delta)\})$ lượt. Tích của các cận này là khẳng định. Thuật toán dừng sau số bước cố định này, và đầu ra của nó sai với xác suất không quá $\delta$. Vậy nó là một thuật toán Monte Carlo.
:::

Vậy các cặp ghép của một đồ thị bất kỳ có thể được đếm bằng một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ (@def:cntg-fpras). Điều tương tự đúng với $Z(\lambda^*)$ với mọi $\lambda^*$ không vượt quá một đa thức theo $n$, vì khi đó thừa số $\bar\lambda^2$ vẫn là đa thức. Cận của định lý là lớn. Các lịch trình hoạt độ tốt hơn và các ước lượng tốt hơn của thời gian trộn cho các cận nhỏ hơn nhiều; phần ghi chú nêu tên một số kết quả như vậy.

::: pitfall pit:canp-warm-start (Một lần chạy dài không giống như vậy)
Chứng minh dùng các mẫu độc lập, mỗi mẫu một lần chạy của xích. Nếu chúng ta lấy tất cả $s$ mẫu từ một lần chạy dài, mẫu này sau mẫu kia, thì chúng sẽ phụ thuộc nhau, và cận của $\operatorname{Var} \bar X_i$ sẽ không còn đúng. Các mẫu như vậy được dùng trong thực hành, nhưng khi đó phương sai cần một cận riêng, chẳng hạn từ khe phổ.
:::

::: check chk:canp-count

1. Với $P_6$, hãy kiểm tra rằng $m \lambda^* = 5$ và công thức của @prop:canp-activity-steps cho $r = 7$.
2. Tại sao mẫu với $\lambda_1 = 1/m$ cho $X = 1$ khi và chỉ khi cặp ghép được lấy mẫu là rỗng?
:::
