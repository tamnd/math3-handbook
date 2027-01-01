---
title: Phân phối chính xác của quy mô cuối cùng
source: content/C23-mathematical-biology/05-stochastic-epidemics/03-epst-exact-law.md
source_hash: "a63c4355"
translator: agent
reviewed_by: ""
---

@cor:epst-final-index cho quy mô cuối cùng là lần cắt đầu tiên của hai bậc thang ngẫu nhiên. Phân phối $P_k = P(T = k)$, $k = 0, \dots, n$, là gì, theo $n$, $m$, $\lambda$ và phân phối $L$?

Câu trả lời dùng biến đổi Laplace $\varphi(\theta) = E e^{-\theta I}$ tại $n + 1$ điểm. Vì $I < \infty$ với xác suất 1, biến $e^{-\theta I}$ dương, nên $\varphi(\theta) > 0$ với mọi $\theta \ge 0$.

## Một martingale theo các thời gian lây nhiễm

Công cụ thứ nhất là một đồng nhất thức kiểu Wald. Nó đúng với các ngưỡng có phân phối bất kỳ, miễn là chúng độc lập với các thời gian lây nhiễm.

::: lemma lem:epst-wald (Một đồng nhất thức Wald cho quy mô cuối cùng) {lean="none: định lý dừng tùy chọn cho các martingale rời rạc có trong Mathlib, nhưng thời điểm dừng ở đây chưa được hình thức hóa trong bộ sách này"}
Cho $\ell \ge 0$ và $m \ge 1$ là các số nguyên và cho $c > 0$. Cho $0 \le Q_{(1)} \le \dots \le Q_{(\ell)}$ là ngẫu nhiên, đặt $Q_{(\ell+1)} = \infty$, và cho $I_1, I_2, \dots$ độc lập với các $Q_{(j)}$, độc lập với nhau và có phân phối $L$. Đặt $W_k = I_1 + \dots + I_k$ và
$$ T' = \min \{ k \ge 0 : Q_{(k+1)} > c \, W_{k+m} \} . $$
Khi đó với mọi $\theta \ge 0$
$$ E\big[ e^{-\theta W_{T'+m}} \varphi(\theta)^{-(T'+m)} \big] = 1 . $$
:::

::: proof
Gọi $\mathcal G_k$ là $\sigma$-đại số của $Q_{(1)}, \dots, Q_{(\ell)}$ và $I_1, \dots, I_k$. Đặt $M_k = e^{-\theta W_k} \varphi(\theta)^{-k}$, với $M_0 = 1$. Vì $I_{k+1}$ độc lập với $\mathcal G_k$,
$$ E[M_{k+1} \mid \mathcal G_k] = M_k \, \frac{E e^{-\theta I_{k+1}}}{\varphi(\theta)} = M_k , $$
nên $(M_k)$ là một martingale đối với $(\mathcal G_k)$. Đặt $\tau = T' + m$. Với $k \ge m$,
$$ \{ \tau \le k \} = \bigcup_{j=0}^{k-m} \{ Q_{(j+1)} > c W_{j+m} \} \in \mathcal G_k , $$
vì mỗi $W_{j+m}$ với $j + m \le k$ là một hàm của $I_1, \dots, I_k$. Với $k < m$ biến cố này là rỗng. Vậy $\tau$ là một thời điểm dừng. Vì $Q_{(\ell+1)} = \infty$, ta có $T' \le \ell$ và $\tau \le \ell + m$. Định lý dừng tùy chọn cho các thời điểm dừng bị chặn, phần 1 của @thm:mart-optional-stopping, cho $E M_\tau = E M_0 = 1$.
:::

## Hệ phương trình

::: theorem thm:epst-final-law (Phân phối chính xác của quy mô cuối cùng) {lean="none: chứng minh dùng cách dựng Sellke, mà phân phối của nó dựa trên một định lý trong thời gian liên tục chưa có dạng Lean trong bộ sách này"}
Đặt $P_k = P(T = k)$ với quy mô cuối cùng $T$ của mô hình dịch bệnh chuẩn với $n$, $m$, $\lambda$ và $L$. Với $\ell = 0, 1, \dots, n$, đặt $\theta_\ell = \lambda (n - \ell)/n$. Khi đó
$$ \sum_{k=0}^{\ell} \binom{n-k}{\ell-k} \frac{P_k}{\varphi(\theta_\ell)^{k+m}} = \binom{n}{\ell} , \qquad \ell = 0, 1, \dots, n . $$ {#eq:epst-final-law}
Hệ này là hệ tam giác với các số khác 0 trên đường chéo, nên nó xác định $P_0, \dots, P_n$.
:::

Chứng minh xét một tập $\mathcal S$ gồm $\ell$ người dễ nhiễm và hỏi xác suất để mọi người đã nhiễm nằm trong $\mathcal S$. Trên biến cố này, dịch bệnh diễn ra như thể chỉ có những người của $\mathcal S$ ở đó, còn những người khác có các ngưỡng nằm trên áp lực cuối cùng. Bổ đề, áp dụng cho dịch bệnh trong $\mathcal S$, biến điều này thành một phương trình với mỗi $\ell$. Một tổng theo mọi tập $\mathcal S$ có cỡ $\ell$ cho hệ phương trình.

::: proof
Theo @thm:epst-sellke và @cor:epst-final-index, ta có thể làm việc với cách dựng Sellke, với các ngưỡng có nhãn $Q_1, \dots, Q_n$. Gọi $\mathcal I$ là tập những người đã nhiễm, tập này có $T$ phần tử, là những người có $T$ ngưỡng nhỏ nhất.

1\. Dịch bệnh trong một tập. Cố định một tập $\mathcal S \subset \{1, \dots, n\}$ có $\ell$ phần tử. Gọi $Q^{\mathcal S}_{(1)} < \dots < Q^{\mathcal S}_{(\ell)}$ là các ngưỡng đã sắp thứ tự của những người thuộc $\mathcal S$, với $Q^{\mathcal S}_{(\ell+1)} = \infty$. Đặt
$$ T_{\mathcal S} = \min \Big\{ k \ge 0 : Q^{\mathcal S}_{(k+1)} > \frac{\lambda}{n} W_{k+m} \Big\} , \qquad A_{\mathcal S} = \frac{\lambda}{n} W_{T_{\mathcal S} + m} . $$
Đây là các hàm của các ngưỡng trong $\mathcal S$ và của các $I_j$. Chú ý rằng tốc độ vẫn là $\lambda/n$, với $n$ đầy đủ.

2\. Ta chứng minh rằng $\{ \mathcal I \subset \mathcal S \} = \{ \min_{i \notin \mathcal S} Q_i > A_{\mathcal S} \}$, và rằng $T = T_{\mathcal S}$ trên biến cố này. Với $\mathcal S$ gồm cả $n$ người, cả hai vế đều là toàn bộ không gian, với giá trị nhỏ nhất trên tập rỗng bằng $\infty$. Vậy cho $\ell < n$.

Trước hết cho $\min_{i \notin \mathcal S} Q_i > A_{\mathcal S}$. Với $k < T_{\mathcal S}$ ta có $Q^{\mathcal S}_{(k+1)} \le (\lambda/n) W_{k+m} \le A_{\mathcal S}$. Vậy $T_{\mathcal S}$ ngưỡng nhỏ nhất của $\mathcal S$ nằm dưới mọi ngưỡng ở ngoài $\mathcal S$, và $Q_{(j)} = Q^{\mathcal S}_{(j)}$ với $j \le T_{\mathcal S}$. Ngoài ra $Q_{(T_{\mathcal S}+1)} = \min(Q^{\mathcal S}_{(T_{\mathcal S}+1)}, \min_{i \notin \mathcal S} Q_i) > A_{\mathcal S} = (\lambda/n) W_{T_{\mathcal S}+m}$. Vậy quy tắc của @cor:epst-final-index đúng với $k < T_{\mathcal S}$ và không đúng tại $k = T_{\mathcal S}$. Do đó $T = T_{\mathcal S}$, và $\mathcal I \subset \mathcal S$.

Tiếp theo cho $\mathcal I \subset \mathcal S$. $T$ ngưỡng nhỏ nhất thuộc về những người của $\mathcal S$, nên $Q_{(j)} = Q^{\mathcal S}_{(j)}$ với $j \le T$. Số $Q^{\mathcal S}_{(T+1)}$ là một ngưỡng ở ngoài $T$ ngưỡng nhỏ nhất, hoặc là $\infty$, nên $Q^{\mathcal S}_{(T+1)} \ge Q_{(T+1)} > (\lambda/n) W_{T+m}$. Do đó $T_{\mathcal S} = T$ và $A_{\mathcal S} = (\lambda/n) W_{T+m} < Q_{(T+1)}$. Mọi $i \notin \mathcal S$ đều không bị nhiễm, nên $Q_i \ge Q_{(T+1)} > A_{\mathcal S}$.

3\. Một phương trình. Các ngưỡng ở ngoài $\mathcal S$ độc lập với $(T_{\mathcal S}, A_{\mathcal S})$, và giá trị nhỏ nhất của chúng là giá trị nhỏ nhất của $n - \ell$ biến độc lập có phân phối mũ với tốc độ 1, với hàm đuôi $e^{-(n - \ell) a}$. Theo phần 2, với mỗi $k$,
$$ P(T = k, \ \mathcal I \subset \mathcal S) = E\big[ 1\{T_{\mathcal S} = k\} \, e^{-(n - \ell) A_{\mathcal S}} \big] = E\big[ 1\{T_{\mathcal S} = k\} \, e^{-\theta_\ell W_{k+m}} \big] . $$
Áp dụng @lem:epst-wald cho $\ell$ ngưỡng của $\mathcal S$, với $c = \lambda/n$ và $\theta = \theta_\ell$. Thời điểm dừng của nó là $T_{\mathcal S}$, và $T_{\mathcal S} \le \ell$. Vậy
$$ 1 = \sum_{k=0}^{\ell} \varphi(\theta_\ell)^{-(k+m)} E\big[ 1\{T_{\mathcal S} = k\} e^{-\theta_\ell W_{k+m}} \big] = \sum_{k=0}^{\ell} \varphi(\theta_\ell)^{-(k+m)} P(T = k, \ \mathcal I \subset \mathcal S) . $$

4\. Tổng theo các tập. Cộng các phương trình của phần 3 theo $\binom{n}{\ell}$ tập $\mathcal S$ có $\ell$ phần tử. Nếu $T = k$, số tập trong các tập này chứa $\mathcal I$ là $\binom{n-k}{\ell-k}$, tức là số cách thêm $\ell - k$ người vào $\mathcal I$. Vậy $\sum_{\mathcal S} P(T = k, \mathcal I \subset \mathcal S) = \binom{n-k}{\ell-k} P_k$, và điều này cho @eq:epst-final-law.

5\. Hàng $\ell$ chứa $P_0, \dots, P_\ell$, và hệ số đứng trước $P_\ell$ là $\varphi(\theta_\ell)^{-(\ell+m)} > 0$. Vậy các hàng với $\ell = 0, 1, \dots$ lần lượt cho $P_0, P_1, \dots$.
:::

Hàng $\ell = n$ có $\theta_n = 0$ và $\varphi(0) = 1$, và nó nói rằng $P_0 + \dots + P_n = 1$. Hàng $\ell = 0$ nói rằng $P_0 = \varphi(\lambda)^m$. Vậy xác suất để không ai bị nhiễm là xác suất để mỗi người trong $m$ người đầu tiên thoát khỏi các lần tiếp xúc của mình với cả $n$ người. Mỗi người tiếp xúc với tổng tốc độ $\lambda$, và với một người xác suất này là $E e^{-\lambda I} = \varphi(\lambda)$. Với $m = 1$, hệ này là công thức truy hồi của Britton và Pardoux [@brittonpardoux2018, Theorem 3.1.2, page 47], trong một cách sắp xếp khác.

## Một hộ gia đình tính bằng tay

::: example ex:epst-household (Một hộ gia đình ba người)
Cho $n = 2$ và $m = 1$: một người đang nhiễm đến một hộ gia đình có hai người dễ nhiễm. Các hàng $\ell = 0, 1, 2$ của @eq:epst-final-law có $\theta_0 = \lambda$, $\theta_1 = \lambda/2$ và $\theta_2 = 0$:
$$ \frac{P_0}{\varphi(\lambda)} = 1 , \qquad \frac{2 P_0}{\varphi(\lambda/2)} + \frac{P_1}{\varphi(\lambda/2)^2} = 2 , \qquad P_0 + P_1 + P_2 = 1 . $$
Vậy $P_0 = \varphi(\lambda)$ và
$$ P_1 = 2 \varphi(\lambda/2) \big( \varphi(\lambda/2) - \varphi(\lambda) \big) . $$
Với phân phối mũ có trung bình 1 và $\lambda = 2$, nên $R_0 = 2$, ta có $\varphi(\theta) = 1/(1 + \theta)$, và
$$ P_0 = \frac13 , \qquad P_1 = 2 \cdot \frac12 \Big( \frac12 - \frac13 \Big) = \frac16 , \qquad P_2 = \frac12 . $$
Với thời gian hằng số $I = 1$ và $\lambda = 2$ ta có $\varphi(\theta) = e^{-\theta}$, và
$$ P_0 = e^{-2} = 0.1353 , \qquad P_1 = 2(e^{-2} - e^{-3}) = 0.1711 , \qquad P_2 = 0.6936 . $$
Hai phân phối có cùng $R_0$. Phân phối hằng số làm cho một đợt bùng phát toàn phần dễ xảy ra hơn, vì khi đó người đầu tiên không bao giờ chỉ đang lây nhiễm trong một thời gian ngắn.
:::

@exr:epst-household-list tìm ra cùng các số này bằng một danh sách mọi trường hợp, không cần định lý.

## Số hữu tỉ và một tam giác dài

Hệ này dễ giải, nhưng nó nguy hiểm khi tính bằng số dấu phẩy động. Hàng $\ell$ cho $P_\ell$ như một hiệu của các số hạng có cỡ $\binom{n}{\ell}$, nhân với $\varphi(\theta_\ell)^{\ell+m}$, một số nhỏ. Các số triệt tiêu nhau, và mỗi hàng nhân các sai số làm tròn của các hàng trước nó lên. Britton và Pardoux [@brittonpardoux2018, page 47] cảnh báo rằng công thức truy hồi có thể không ổn định về mặt số khi $n$ lớn. Với một phân phối mũ có trung bình hữu tỉ và một $\lambda$ hữu tỉ, các số $1/\varphi(\theta_\ell) = 1 + \theta_\ell E I$ là số hữu tỉ, và chương trình dưới đây giải hệ bằng các phân số chính xác.

```go file=examples/C23/stochastic/stochastic.go region=exactlaw
// ExactLaw solves the triangular system of the exact law in rational arithmetic and returns
// P_0, ..., P_n. The function w must give w(l) = 1/phi(lambda (n-l)/n) as a rational number.
func ExactLaw(n, m int, w func(l int) *big.Rat) []*big.Rat {
    p := make([]*big.Rat, n+1)
    for l := 0; l <= n; l++ {
        wl := w(l)
        pw := new(big.Rat).SetInt64(1) // wl^(k+m), from k = 0
        for i := 0; i < m; i++ {
            pw.Mul(pw, wl)
        }
        s := new(big.Rat).SetInt(binom(n, l))
        for k := 0; k < l; k++ {
            t := new(big.Rat).SetInt(binom(n-k, l-k))
            s.Sub(s, t.Mul(t.Mul(t, p[k]), pw))
            pw.Mul(pw, wl)
        }
        p[l] = s.Quo(s, pw) // now pw = wl^(l+m)
    }
    return p
}
```

Với $n = 60$, $m = 1$ và phân phối mũ có trung bình 1, chương trình cho các số sau với ba giá trị của $\lambda = R_0$. Trong mỗi trường hợp, các phân số có tổng đúng bằng 1, và không phân số nào âm.

| $R_0$ | $P_0$ | $P(T \le 5)$ | $E T$ | $P_{60}$ |
| --- | --- | --- | --- | --- |
| 0.8 | 0.5556 | 0.8629 | 2.422 | $3.33 \cdot 10^{-13}$ |
| 1.5 | 0.4 | 0.6135 | 12.525 | $3.94 \cdot 10^{-6}$ |
| 3 | 0.25 | 0.3345 | 37.045 | 0.047 |

@fig:epst-triangle cho thấy toàn bộ các phân phối trên một thang lôgarit. Với $R_0 = 3$, phân phối có hai đỉnh ngay khi $n = 60$: các đợt bùng phát nhỏ gần $k = 0$ và các đợt bùng phát lớn gần $k = 55$. @sec:epst-threshold cho thấy rằng hình dạng này trở nên sắc nét hơn khi $n$ tăng.

::: figure fig:epst-triangle {fig=c23-epst-triangle width=0.8}
Phân phối chính xác $P(T = k)$ với $n = 60$, $m = 1$ và các thời gian lây nhiễm có phân phối mũ, trên một thang lôgarit, với $R_0 = 0.8$, $1.5$ và $3$, tính bằng các phân số chính xác từ @eq:epst-final-law.
:::

Với các số dấu phẩy động có độ chính xác kép, cùng hệ đó thất bại. Lấy $R_0 = 2$, $m = 1$ và phân phối mũ, và kiểm tra rằng các số có tổng bằng 1 với sai lệch không quá $10^{-6}$ và rằng không số nào nằm dưới $-10^{-9}$. Các số vượt qua các phép kiểm tra này với $n = 40$. Với $n = 100$ các số đạt tới $\pm 2.2 \cdot 10^{9}$, và với $n = 200$ chúng đạt tới $\pm 5.4 \cdot 10^{66}$. @exr:epst-float yêu cầu bạn tìm nơi hệ thất bại.

::: pitfall pit:epst-float (Một công thức chính xác mà vô dụng)
Một công thức chính xác không cho các số chính xác. Một hệ trong đó mỗi hàng trừ đi các số hạng lớn có thể mất hết mọi chữ số. Trước khi tin các số như vậy, hãy kiểm tra rằng chúng có tổng bằng 1 và rằng không số nào âm, hoặc dùng các phân số chính xác, như các phép kiểm thử của gói này làm.
:::

::: check chk:epst-exact-law
1. Với $n = m = 1$, các hàng của @eq:epst-final-law nói gì? Hãy giải thích giá trị của $P_0$ mà không cần định lý.
2. Vì sao thời điểm dừng $T'$ của @lem:epst-wald nhiều nhất bằng $\ell$, và vì sao chứng minh cần cận này?
3. Trong phần 3 của chứng minh @thm:epst-final-law, vì sao các ngưỡng ở ngoài $\mathcal S$ độc lập với $T_{\mathcal S}$ và $A_{\mathcal S}$?
:::
