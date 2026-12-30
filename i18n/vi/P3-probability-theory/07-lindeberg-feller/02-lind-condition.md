---
title: Điều kiện Lindeberg
source: content/P3-probability-theory/07-lindeberg-feller/02-lind-condition.md
source_hash: "5ea48364"
translator: agent
reviewed_by: ""
---

Một giới hạn chuẩn không thể đến từ một số hạng duy nhất. Nếu một số hạng của một hàng giữ một phần cố định của phương sai, thì phân phối của số hạng đó vẫn còn thấy được trong tổng, như trong mảng nặng. Điều kiện Lindeberg nói nhiều hơn thế: các giá trị lớn của tất cả các số hạng gộp lại chỉ mang một phần tiến về không của phương sai.

::: definition def:lind-lindeberg (Điều kiện Lindeberg)
Cho $(X_{n,k})$ là một mảng tam giác. Với $\varepsilon > 0$, tổng Lindeberg là
$$ L_n(\varepsilon) = \sum_{k=1}^{k_n} \mathbb{E}\big[ X_{n,k}^2 \, \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon\} \big] . $$
Mảng thỏa **điều kiện Lindeberg** khi $L_n(\varepsilon) \to 0$ khi $n \to \infty$, với mỗi $\varepsilon > 0$.
:::

::: lean def:lind-lindeberg
:::

Với mảng @eq:lind-sequence-array, $\lvert X_{n,k} \rvert > \varepsilon$ nghĩa là $\lvert Y_k - \mu_k \rvert > \varepsilon s_n$, và $L_n(\varepsilon)$ là tổng của @eq:clt-lindeberg trong P1. Vì $\sum_k \sigma_{n,k}^2 = 1$, tổng $L_n(\varepsilon)$ là phần của phương sai đến từ các giá trị lớn hơn $\varepsilon$. Nó nằm trong $[0, 1]$, và nó giảm khi $\varepsilon$ tăng.

::: algorithm alg:lind-lindeberg (Tổng Lindeberg cho các phân phối rời rạc) {lean="none: được các phép thử Go kiểm tra"}
Cho các phân phối của $Y_1, \ldots, Y_n$, mỗi phân phối có hữu hạn giá trị, tính các kỳ vọng $\mu_k$ và phương sai tổng $s_n^2$. Sau đó cộng $\mathbb{P}(Y_k = y)(y - \mu_k)^2$ trên các giá trị có $\lvert y - \mu_k \rvert > \varepsilon s_n$, rồi chia cho $s_n^2$.

```go file=examples/P3/clt/clt.go region=lindeberg
means := make([]float64, len(laws))
s2 := 0.0
for i, law := range laws {
    for j, x := range law.Values {
        means[i] += law.Probs[j] * x
    }
    for j, x := range law.Values {
        d := x - means[i]
        s2 += law.Probs[j] * d * d
    }
}
cut, tail := eps*math.Sqrt(s2), 0.0
for i, law := range laws {
    for j, x := range law.Values {
        if d := x - means[i]; math.Abs(d) > cut {
            tail += law.Probs[j] * d * d
        }
    }
}
return tail / s2
```
:::

Chương trình Go áp dụng @alg:lind-lindeberg cho bốn mảng. Các dấu với $a_k = 1/k$ là trường hợp thứ năm, trong đó $s_n^2 = \sum_{k \le n} 1/k^2$ luôn nhỏ hơn $\pi^2/6$.

| $n$ | chu trình, $\varepsilon = 0.5$ | chu trình, $\varepsilon = 0.2$ | $a_k = k$, $\varepsilon = 0.1$ | $a_k = 1/k$, $\varepsilon = 0.1$ | giá trị hiếm, $\varepsilon = 0.1$ |
| --- | --- | --- | --- | --- | --- |
| $10$ | $0.6540$ | $0.9229$ | $0.9974$ | $0.9856$ | $1.0000$ |
| $100$ | $0.4659$ | $0.9133$ | $0.8028$ | $0.9247$ | $0.9900$ |
| $1000$ | $0$ | $0.9458$ | $0$ | $0.9196$ | $0.9970$ |
| $10\,000$ | $0$ | $0.9303$ | $0$ | $0.9191$ | $0.9990$ |

Các cột hành xử theo ba cách.

- Chu trình: mỗi số hạng đã định tâm $I_k - 1/k$ nằm trong $[-1, 1]$. Khi $\varepsilon s_n \ge 1$, không có giá trị nào được tính, và $L_n(\varepsilon) = 0$. Với $\varepsilon = 0.5$, chỉ cần $s_n \ge 2$, điều này đúng tại $n = 1000$, nơi $s_n = 2.42$. Với $\varepsilon = 0.2$, cần $s_n \ge 5$, nên $H_n - \sum 1/k^2 \ge 25$ và $n$ vào khoảng $2 \cdot 10^{11}$. Điều kiện đúng, nhưng nó có hiệu lực chậm, vì $s_n$ tăng như $\sqrt{\log n}$.
- Dấu với $a_k = k$: số hạng thứ $k$ là $\pm k / s_n$, và $s_n^2 = n(n + 1)(2n + 1)/6$. Khi $n / s_n \le \varepsilon$, không có số hạng nào lớn hơn $\varepsilon$. Với $\varepsilon = 0.1$, điều này đúng với $n \ge 299$.
- Dấu với $a_k = 1/k$, và các giá trị hiếm: điều kiện không thỏa. Với các dấu, $L_n(0.1)$ tiến tới $\sum_{k \le 7} k^{-2} / (\pi^2/6) = 0.9191$, vì vài số hạng đầu tiên mang phần lớn phương sai. Với các giá trị hiếm, $L_n(0.1)$ tiến tới $1$: mỗi phương sai bằng $1$, nhưng nó nằm trên các giá trị $\pm k$ có xác suất $1/k^2$, cao hơn rất nhiều so với $\varepsilon \sqrt{n}$.

@fig:lind-condition vẽ $L_n(\varepsilon)$ như một hàm của $\varepsilon$.

::: figure fig:lind-condition {fig=p3-lind-condition width=1.0 panels=2}
Tổng Lindeberg $L_n(\varepsilon)$ với $0 < \varepsilon \le 1$. (a) Mảng chu trình với $n = 10^2$, $10^4$ và $10^6$: bậc thang nơi $L_n$ rơi xuống $0$ nằm tại $\varepsilon = 1/s_n$ (xấp xỉ), và nó dịch sang trái một cách chậm chạp. (b) Các giá trị hiếm với $n = 10^2$ và $10^4$, nơi $L_n(\varepsilon) = 1 - \lfloor \varepsilon \sqrt{n} \rfloor / n$ luôn gần $1$.
:::

Hai điều kiện khác dễ kiểm tra hơn, và chúng kéo theo điều kiện Lindeberg.

::: definition def:lind-lyapunov (Điều kiện Lyapunov)
Một mảng tam giác thỏa **điều kiện Lyapunov** khi với một $\delta > 0$ nào đó,
$$ \sum_{k=1}^{k_n} \mathbb{E} \lvert X_{n,k} \rvert^{2 + \delta} \to 0 . $$
:::

::: lean def:lind-lyapunov
:::

::: proposition prop:lind-lyapunov-implies (Hệ quả của các điều kiện)
Cho $(X_{n,k})$ là một mảng tam giác.

1. Điều kiện Lyapunov kéo theo điều kiện Lindeberg.
2. Điều kiện Lindeberg kéo theo điều kiện Feller $\max_k \sigma_{n,k}^2 \to 0$.
3. Nếu $Y_1, Y_2, \ldots$ có cùng phân phối với phương sai dương hữu hạn, thì mảng @eq:lind-sequence-array thỏa điều kiện Lindeberg.
4. Nếu $\lvert X_{n,k} \rvert \le c_n$ với mọi $k$, và $c_n \to 0$, thì mảng thỏa điều kiện Lindeberg.
:::

::: proof
1. Trên biến cố $\lvert X_{n,k} \rvert > \varepsilon$, ta có $X_{n,k}^2 \le \lvert X_{n,k} \rvert^{2+\delta} / \varepsilon^\delta$. Vậy $L_n(\varepsilon) \le \varepsilon^{-\delta} \sum_k \mathbb{E} \lvert X_{n,k} \rvert^{2 + \delta} \to 0$.

2. Với mỗi $k$ và mỗi $\varepsilon > 0$, tách $\sigma_{n,k}^2$ trên biến cố $\lvert X_{n,k} \rvert \le \varepsilon$ và phần bù của nó:
$$ \sigma_{n,k}^2 \le \varepsilon^2 + \mathbb{E}\big[ X_{n,k}^2 \, \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon\} \big] \le \varepsilon^2 + L_n(\varepsilon) . $$
Vậy $\limsup_n \max_k \sigma_{n,k}^2 \le \varepsilon^2$ với mỗi $\varepsilon > 0$.

3. Cho $\mu$ và $v > 0$ là kỳ vọng và phương sai. Khi đó $s_n^2 = nv$, và
$$ L_n(\varepsilon) = \frac{n}{nv} \mathbb{E}\big[ (Y_1 - \mu)^2 \, \mathbf{1}\{\lvert Y_1 - \mu \rvert > \varepsilon \sqrt{nv}\} \big] . $$
Biến ở bên trong tiến tới $0$ theo từng điểm và bị chặn bởi $(Y_1 - \mu)^2$, là một biến khả tích. Theo định lý hội tụ bị trội, $L_n(\varepsilon) \to 0$.

4. Khi $c_n \le \varepsilon$, mọi số hạng của $L_n(\varepsilon)$ đều bằng $0$.
:::

::: lean prop:lind-lyapunov-implies
:::

Phần 4 bao gồm các chu trình và các kỷ lục, với $c_n = 1/s_n$. Phần 2 cho thấy vì sao mảng nặng không thỏa: phương sai lớn nhất của nó là $\frac34$. Điều kiện Lyapunov với $\delta = 1$ là điều kiện được dùng nhiều nhất: nó đòi hỏi $\sum_k \mathbb{E} \lvert X_{n,k} \rvert^3 \to 0$, và cùng tổng đó xuất hiện trong cận Berry-Esseen của @sec:lind-berry-esseen.

::: example ex:lind-lyapunov-signs (Điều kiện Lyapunov cho các dấu có trọng số)
Với các dấu có $a_k = k$, $\mathbb{E}\lvert X_{n,k} \rvert^3 = k^3 / s_n^3$. Với $\sum_{k \le n} k^3 = n^2 (n + 1)^2 / 4$ và $s_n^2 \ge n^3/3$,
$$ \sum_{k=1}^{n} \mathbb{E} \lvert X_{n,k} \rvert^3 \le \frac{n^2 (n + 1)^2 / 4}{(n^3/3)^{3/2}} = \frac{3^{3/2}}{4} \cdot \frac{(n + 1)^2}{n^{5/2}} \to 0 . $$
Với $n = 100$, tổng bằng $0.1296$, và cận bằng $0.1325$.
:::

::: check chk:lind-condition
1. Với một hàng chỉ có một số hạng, $X_{n,1} = Z$ có phân phối chuẩn tắc, tính $L_n(\varepsilon)$. Mảng có thỏa điều kiện Lindeberg không? $S_n$ có hội tụ tới phân phối chuẩn không?
2. Với các chu trình, chứng minh rằng $L_n(0.5) = 0$ khi $s_n \ge 2$, và tìm $n$ nhỏ nhất như vậy bằng một chương trình ngắn.
3. Chứng minh rằng điều kiện Lyapunov với $\delta = 2$ đúng cho mảng chu trình.
:::
