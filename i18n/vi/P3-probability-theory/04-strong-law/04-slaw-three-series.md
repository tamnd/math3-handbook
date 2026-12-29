---
title: Định lý ba chuỗi
source: content/P3-probability-theory/04-strong-law/04-slaw-three-series.md
source_hash: "69f5da99"
translator: agent
reviewed_by: ""
---

Một chuỗi có thể hội tụ dù tổng các phương sai của các số hạng của nó là vô hạn. Trong @chk:slaw-random-series, số hạng $X_k$ bằng $\pm 2^k$ với xác suất $2^{-k}$ và bằng $0$ trong trường hợp còn lại. Khi đó $\operatorname{Var}(X_k) = 2^k$, nhưng $\sum_k \mathbb{P}(X_k \ne 0) = 1$, nên theo bổ đề thứ nhất của Borel và Cantelli chỉ có hữu hạn số hạng khác $0$, và chuỗi hội tụ. Các giá trị lớn rất hiếm, và chúng không đáng kể. Phương pháp là cắt bỏ chúng đi.

::: definition def:slaw-truncation (Phép cắt cụt)
Cho $X$ là một biến ngẫu nhiên và $c > 0$. Phép cắt cụt của $X$ tại mức $c$ là $Y = X \mathbf{1}\{|X| \le c\}$. Nó bị chặn bởi $c$, nên nó có mọi mômen, và $Y = X$ trên biến cố $\{|X| \le c\}$.
:::

::: lean def:slaw-truncation
:::

Với một chuỗi $\sum_n X_n$ và một mức $c$, ba chuỗi số đo ba cách mà chuỗi có thể không hội tụ. @fig:slaw-truncation vẽ chúng cho một số hạng: khối lượng nằm ngoài mức, kỳ vọng của phép cắt cụt và độ phân tán của nó.

::: figure fig:slaw-truncation {fig=p3-slaw-truncation width=0.8}
Hàm mật độ của một phân phối đuôi nặng, phân phối Student với một rưỡi bậc tự do, bị cắt tại mức $c = 2$. Hai đuôi được tô bóng ngoài $\pm c$ cho $\mathbb{P}(|X| > c)$, chuỗi thứ nhất. Phép cắt cụt $Y$ tập trung trên $[-c, c]$; kỳ vọng của nó (điểm được đánh dấu) và phương sai của nó (thanh dài một độ lệch chuẩn) cho chuỗi thứ hai và chuỗi thứ ba.
:::

## Định lý

::: theorem thm:slaw-three-series (Định lý ba chuỗi Kolmogorov) {lean="none: thư viện này chỉ có một chiều, rằng tổng hội tụ hầu chắc chắn khi ba chuỗi hội tụ, chưa có chiều ngược lại"}
Cho $X_1, X_2, \ldots$ độc lập, cho $c > 0$, và đặt $Y_n = X_n \mathbf{1}\{|X_n| \le c\}$. Khi đó $\sum_n X_n$ hội tụ hầu chắc chắn khi và chỉ khi ba chuỗi
$$ \text{(i)} \ \sum_n \mathbb{P}(|X_n| > c) , \qquad \text{(ii)} \ \sum_n \mathbb{E}[Y_n] , \qquad \text{(iii)} \ \sum_n \operatorname{Var}(Y_n) $$
đều hội tụ. Nếu một trong ba chuỗi phân kỳ thì $\sum_n X_n$ phân kỳ hầu chắc chắn.
:::

Câu cuối suy ra từ luật 0-1: chuỗi hội tụ với xác suất $0$ hoặc $1$, và định lý nói rằng xác suất đó không bằng $1$. Vì điều kiện không phụ thuộc vào mức, ba chuỗi hội tụ với mọi $c > 0$ ngay khi chúng hội tụ với một mức. Phát biểu này là **định lý ba chuỗi**.

::: proof
Điều kiện đủ. Giả sử ba chuỗi hội tụ. Theo (iii) và @thm:slaw-variance-series áp dụng cho $Y_n - \mathbb{E}[Y_n]$, chuỗi $\sum_n (Y_n - \mathbb{E}[Y_n])$ hội tụ hầu chắc chắn. Cùng với (ii), $\sum_n Y_n$ hội tụ hầu chắc chắn. Theo (i) và bổ đề thứ nhất của Borel và Cantelli (@thm:borel-cantelli-first), hầu chắc chắn $|X_n| > c$ chỉ với hữu hạn $n$. Vậy $X_n = Y_n$ với mọi $n$ đủ lớn, và $\sum_n X_n$ hội tụ hầu chắc chắn.

Điều kiện cần. Giả sử $\sum_n X_n$ hội tụ hầu chắc chắn. Khi đó $X_n \to 0$ hầu chắc chắn, nên biến cố $\{|X_n| > c \text{ với vô hạn } n\}$ có xác suất $0$. Các biến cố $\{|X_n| > c\}$ độc lập, nên theo bổ đề thứ hai của Borel và Cantelli (@thm:borel-cantelli-second), chuỗi (i) hội tụ. Như trong phần điều kiện đủ, $X_n = Y_n$ với mọi $n$ đủ lớn, nên $\sum_n Y_n$ hội tụ hầu chắc chắn.

Với (iii), ta đưa các kỳ vọng về $0$ nhờ một bản sao. Trên không gian tích $(\Omega \times \Omega, \mathbb{P} \otimes \mathbb{P})$ của N6 (@def:fub-product-measure), đặt $Y_n(\omega, \omega') = Y_n(\omega)$ và $Y'_n(\omega, \omega') = Y_n(\omega')$, và đặt $Z_n = Y_n - Y'_n$. Các $Z_n$ độc lập: với hữu hạn $k$ và $A_k, B_k \in \sigma(X_k)$, độ đo $\mathbb{P} \otimes \mathbb{P}$ của $\bigcap_k (A_k \times B_k)$ bằng $\prod_k \mathbb{P}(A_k) \, \mathbb{P}(B_k)$, và các hình chữ nhật này tạo thành các π-hệ sinh ra $\sigma(X_k) \otimes \sigma(X_k)$ (@thm:indep-pi-system). Các biến đó có kỳ vọng $0$, cận $|Z_n| \le 2c$ và $\operatorname{Var}(Z_n) = 2 \operatorname{Var}(Y_n)$. Cả $\sum_n Y_n$ và $\sum_n Y'_n$ đều hội tụ hầu chắc chắn, nên $\sum_n Z_n$ hội tụ hầu chắc chắn, và các tổng riêng $T_n$ của nó bị chặn. Chọn $\lambda$ sao cho $\mathbb{P}(\sup_n |T_n| \le \lambda) \ge \frac12$. Theo @lem:slaw-lower-maximal, với mỗi $n$ có $\sum_{k \le n} \operatorname{Var}(Y_k) > 0$,
$$ \frac12 \le \mathbb{P}\Big( \max_{k \le n} |T_k| \le \lambda \Big) \le \frac{(\lambda + 2c)^2}{2 \sum_{k \le n} \operatorname{Var}(Y_k)} . $$
Vậy $\sum_k \operatorname{Var}(Y_k) \le (\lambda + 2c)^2$, và (iii) hội tụ.

Với (ii), chuỗi $\sum_n (Y_n - \mathbb{E}[Y_n])$ hội tụ hầu chắc chắn theo (iii) và @thm:slaw-variance-series. Chuỗi $\sum_n Y_n$ cũng hội tụ hầu chắc chắn. Vậy có một kết cục tại đó cả hai chuỗi đều hội tụ, và tại kết cục này hiệu của chúng $\sum_n \mathbb{E}[Y_n]$, một chuỗi số, hội tụ.
:::

Bản sao $Y'_n$ là một phép đối xứng hóa: $Z_n = Y_n - Y'_n$ đối xứng, và nó có kỳ vọng $0$ bất kể kỳ vọng của các $Y_n$ là gì. Nhiều chứng minh về chuỗi ngẫu nhiên dùng mẹo này.

## Các chuỗi được giải chi tiết

::: example ex:slaw-random-exponents (Số mũ ngẫu nhiên)
Cho $U_n$ có phân phối đều trên $[0, 1]$ và $\varepsilon_n$ là các dấu cân đối, tất cả độc lập, và đặt $X_n = \varepsilon_n n^{-1/2 - U_n}$. Độ lớn của mỗi số hạng nằm giữa $n^{-3/2}$ và $n^{-1/2}$, các số hạng của hai chuỗi trong @ex:slaw-power-signs, một chuỗi hội tụ và một chuỗi phân kỳ.

Lấy $c = 1$. Khi đó $|X_n| \le 1$, nên (i) bằng $0$. Phân phối của $X_n$ đối xứng, nên $\mathbb{E}[Y_n] = 0$ và (ii) bằng $0$. Với (iii),
$$ \operatorname{Var}(Y_n) = \mathbb{E}[n^{-1 - 2U_n}] = \int_0^1 n^{-1-2u} \, du = \frac{1 - n^{-2}}{2 n \log n} \quad (n \ge 2) , $$
và $\sum_n 1/(n \log n) = \infty$. Vậy chuỗi phân kỳ hầu chắc chắn.

Chương trình cộng các phương sai: $2.2447$ tới $N = 10^3$ và $2.5912$ tới $N = 10^6$. Tổng tăng như $\frac12 \log \log N$, đại lượng này tăng thêm $0.35$ từ $10^3$ đến $10^6$. Một đường đi tới $10^6$ số hạng trông giống một chuỗi hội tụ, và chỉ có định lý cho thấy nó phân kỳ.
:::

::: example ex:slaw-rare-terms (Các số hạng lớn hiếm gặp)
Với chuỗi của @chk:slaw-random-series, lấy $c = 1$. Khi đó (i) bằng $\sum_k 2^{-k} = 1$, và $Y_k = 0$ với mỗi $k$, nên (ii) và (iii) bằng $0$. Định lý xác nhận rằng chuỗi hội tụ hầu chắc chắn, dù tổng các phương sai là vô hạn.
:::

::: example ex:slaw-positive-terms (Chuỗi các số hạng không âm)
Cho các $X_n \ge 0$ độc lập. Lấy $c = 1$. Phương sai của $Y_n$ không vượt quá $\mathbb{E}[Y_n^2] \le \mathbb{E}[Y_n]$, vì $0 \le Y_n \le 1$. Vậy (iii) hội tụ khi (ii) hội tụ. Vì $\min(X_n, 1) = \mathbf{1}\{X_n > 1\} + X_n \mathbf{1}\{X_n \le 1\}$, hai chuỗi (i) và (ii) cộng lại thành
$$ \sum_n \Big( \mathbb{P}(X_n > 1) + \mathbb{E}[X_n \mathbf{1}\{X_n \le 1\}] \Big) = \sum_n \mathbb{E}[\min(X_n, 1)] . $$
Tóm lại, $\sum_n X_n < \infty$ hầu chắc chắn khi và chỉ khi $\sum_n \mathbb{E}[\min(X_n, 1)] < \infty$.
:::

::: algorithm alg:slaw-three-series (Ba chuỗi của một phân phối rời rạc) {lean="none: được các phép thử Go kiểm tra"}
Với một phân phối cho bởi các giá trị và xác suất của chúng với mỗi $n$, chương trình cộng tới $N$ ba chuỗi của @thm:slaw-three-series tại mức $c$. Mỗi số hạng là chính xác, nên sai số duy nhất là phần đuôi sau $N$. Bài kiểm thử kiểm tra chương trình trên các số hạng $\pm 1/n$, khi đó hai chuỗi đầu bằng $0$ và chuỗi thứ ba là $\sum_n n^{-2} = \pi^2/6$.

```go file=examples/P3/series/series.go region=three
for n := 1; n <= N; n++ {
    vals, probs := law(n)
    e1, e2 := 0.0, 0.0
    for i, x := range vals {
        if math.Abs(x) > c {
            p += probs[i] // the first series: a value beyond the level
            continue
        }
        e1 += probs[i] * x // the truncated mean and second moment
        e2 += probs[i] * x * x
    }
    m += e1
    v += e2 - e1*e1
}
return p, m, v
```
:::

::: check chk:slaw-three-series
1. Cho $X_n$ có phân phối mũ với kỳ vọng $1/n^2$, độc lập. Chuỗi $\sum_n X_n$ có hội tụ hầu chắc chắn không? Hãy dùng ba chuỗi với $c = 1$, và cả một lập luận trực tiếp.
2. Giả sử ba chuỗi hội tụ với $c = 1$. Hãy chứng minh trực tiếp rằng chuỗi (i) hội tụ với $c = 2$.
3. Cho $X_n = \varepsilon_n$ với xác suất $1/n^2$ và $X_n = 0$ trong trường hợp còn lại. Hãy xét sự hội tụ của $\sum_n X_n$ bằng định lý và bằng bổ đề của Borel và Cantelli.
:::
