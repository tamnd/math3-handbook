---
title: Bất đẳng thức cực đại Kolmogorov
source: content/P3-probability-theory/04-strong-law/02-slaw-maximal.md
source_hash: "a964778f"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Chebyshev chặn một tổng riêng: $\mathbb{P}(|S_n| \ge \lambda) \le \operatorname{Var}(S_n) / \lambda^2$ khi $S_n$ có kỳ vọng $0$. Với các số hạng độc lập, cùng cận đó đúng cho số lớn nhất trong $|S_1|, \ldots, |S_n|$. Mọi định lý của chương này đều dựa trên nó. Trước hết ta đếm các đường đi của ba dấu cân đối.

::: example ex:slaw-maximal-three (Ba dấu)
Đặt $S_k = \varepsilon_1 + \cdots + \varepsilon_k$ với ba dấu cân đối. Tám đường đi có xác suất $\frac18$ mỗi đường, và $\operatorname{Var}(S_3) = 3$.

- $\max_{k \le 3} |S_k| \ge 2$ xảy ra khi $\varepsilon_1 = \varepsilon_2$, vì khi đó $|S_2| = 2$. Nếu $\varepsilon_1 \ne \varepsilon_2$ thì $S_2 = 0$ và $|S_3| = 1$. Vậy xác suất bằng $\frac12$, và cận $3 / 2^2 = \frac34$ đúng.
- $\max_{k \le 3} |S_k| \ge 3$ chỉ xảy ra với hai đường đi có ba dấu bằng nhau. Vậy xác suất bằng $\frac14$, so với cận $\frac13$.

Với $\lambda = 2$, giá trị lớn nhất đạt tới mức này với xác suất $\frac12$, trong khi $\mathbb{P}(|S_3| \ge 2) = \frac14$. Cả hai đều nhỏ hơn cận $\frac34$. Với mười dấu và $\lambda = 5$, chương trình đếm $2^{10}$ đường đi và tìm được $\mathbb{P}(\max_{k \le 10} |S_k| \ge 5) = 0.2188$, so với cận $10/25 = 0.4$.
:::

## Bất đẳng thức

::: theorem thm:slaw-maximal (Bất đẳng thức cực đại Kolmogorov)
Cho $X_1, \ldots, X_n$ độc lập, có kỳ vọng $0$ và phương sai hữu hạn, và đặt $S_k = X_1 + \cdots + X_k$. Khi đó với mỗi $\lambda > 0$,
$$ \mathbb{P}\Big( \max_{k \le n} |S_k| \ge \lambda \Big) \le \frac{\operatorname{Var}(S_n)}{\lambda^2} = \frac{1}{\lambda^2} \sum_{k \le n} \operatorname{Var}(X_k) . $$
:::

::: lean thm:slaw-maximal
:::

Ý tưởng của chứng minh là dừng đường đi tại thời điểm đầu tiên $\tau$ mà nó rời khỏi dải $(-\lambda, \lambda)$, như trong @fig:slaw-maximal. Tại thời điểm đó $|S_\tau| \ge \lambda$, và sau đó đường đi tiếp tục với các số gia độc lập với quá khứ. Vậy tính trung bình, $S_n^2$ ít nhất bằng $S_\tau^2$.

::: figure fig:slaw-maximal {fig=p3-slaw-maximal width=0.8}
Một đường đi của $S_k$ với $40$ dấu cân đối, cùng dải $[-\lambda, \lambda]$ với $\lambda = 6$. Thời điểm đầu tiên $\tau$ mà $|S_k| \ge \lambda$ được đánh dấu. Biến cố $\{\tau = k\}$ chỉ phụ thuộc vào $k$ bước đầu tiên, và các bước sau $\tau$ độc lập với nó.
:::

::: proof
Gọi $\tau$ là số $k \le n$ đầu tiên với $|S_k| \ge \lambda$, và $\tau = \infty$ nếu không có $k$ nào như vậy. Đặt $A_k = \{\tau = k\} = \{|S_1| < \lambda, \ldots, |S_{k-1}| < \lambda, |S_k| \ge \lambda\}$. Các biến cố $A_1, \ldots, A_n$ rời nhau, và hợp của chúng là $A = \{\max_{k \le n} |S_k| \ge \lambda\}$. Mỗi $A_k$ thuộc $\sigma(X_1, \ldots, X_k)$.

Với $k \le n$, viết $S_n = S_k + (S_n - S_k)$. Khi đó
$$ S_n^2 \ge S_k^2 + 2 S_k (S_n - S_k) . $$
Nhân với $\mathbf{1}_{A_k}$ rồi lấy kỳ vọng. Biến $S_k \mathbf{1}_{A_k}$ là một hàm của $X_1, \ldots, X_k$, và $S_n - S_k$ là một hàm của $X_{k+1}, \ldots, X_n$. Theo @thm:indep-grouping, chúng độc lập, nên theo @prop:indep-mean-product
$$ \mathbb{E}[S_k \mathbf{1}_{A_k} (S_n - S_k)] = \mathbb{E}[S_k \mathbf{1}_{A_k}] \, \mathbb{E}[S_n - S_k] = 0 . $$
Vậy $\mathbb{E}[S_n^2 \mathbf{1}_{A_k}] \ge \mathbb{E}[S_k^2 \mathbf{1}_{A_k}] \ge \lambda^2 \mathbb{P}(A_k)$, vì $|S_k| \ge \lambda$ trên $A_k$. Cộng theo $k$:
$$ \operatorname{Var}(S_n) = \mathbb{E}[S_n^2] \ge \sum_{k \le n} \mathbb{E}[S_n^2 \mathbf{1}_{A_k}] \ge \lambda^2 \sum_{k \le n} \mathbb{P}(A_k) = \lambda^2 \, \mathbb{P}(A) . $$
:::

Bất đẳng thức này là **bất đẳng thức cực đại Kolmogorov**. Biến $\tau$ là một thời điểm dừng, như trong Chương 2: biến cố $\{\tau = k\}$ được quyết định bởi $k$ số hạng đầu tiên. Chương 10 nghiên cứu các thời điểm như vậy, và bất đẳng thức Doob ở đó mở rộng @thm:slaw-maximal cho martingale.

::: pitfall pit:slaw-maximal-dependent (Bất đẳng thức cực đại cần tính độc lập)
Cho $\varepsilon$ là một dấu cân đối, và đặt $X_1 = \varepsilon$ và $X_2 = -\varepsilon$. Cả hai đều có kỳ vọng $0$. Khi đó $S_2 = 0$, nên $\operatorname{Var}(S_2) = 0$, nhưng $|S_1| = 1$ với mọi kết cục. Cận $\mathbb{P}(\max_{k \le 2} |S_k| \ge 1) \le 0$ sai. Trong chứng minh, $S_2 - S_1 = -\varepsilon$ không độc lập với $S_1$.
:::

## Phần đuôi của một chuỗi

Với một chuỗi, bất đẳng thức chặn dao động của mọi tổng riêng sau một vị trí $m$. Áp dụng @thm:slaw-maximal cho $X_{m+1}, \ldots, X_n$:
$$ \mathbb{P}\Big( \max_{m < k \le n} |S_k - S_m| \ge \lambda \Big) \le \frac{1}{\lambda^2} \sum_{m < k \le n} \operatorname{Var}(X_k) . $$

::: example ex:slaw-tail-harmonic (Phần đuôi của chuỗi điều hòa có dấu)
Lấy $X_k = \varepsilon_k / k$, $m = 100$ và $n = 10^4$. Tổng các phương sai là $\sum_{100 < k \le 10^4} 1/k^2 = 0.00985$. Chương trình chạy $10^4$ đường đi với hạt giống $5$ và đếm các đường đi có $\max_{100 < k \le 10^4} |S_k - S_{100}| \ge \lambda$.

| $\lambda$ | tỉ lệ đường đi | cận $0.00985 / \lambda^2$ |
| --- | --- | --- |
| $0.1$ | $0.6158$ | $0.985$ |
| $0.2$ | $0.0874$ | $0.246$ |
| $0.3$ | $0.0040$ | $0.109$ |

Cận này còn xa mới chặt, nhưng nó đúng cho mọi $n$ cùng một lúc. Khi $m \to \infty$, cận tiến tới $0$, và điều này chứng minh sự hội tụ trong @sec:slaw-variance-series.
:::

## Hai bất đẳng thức cực đại nữa

Với các số hạng đối xứng, giá trị lớn nhất của các tổng riêng được so sánh với tổng cuối cùng, mà không cần mômen nào. Một biến ngẫu nhiên $X$ là đối xứng khi $X$ và $-X$ có cùng phân phối.

::: proposition prop:slaw-levy-inequality (Bất đẳng thức Lévy)
Cho $X_1, \ldots, X_n$ độc lập và đối xứng. Khi đó với mỗi số thực $\lambda$,
$$ \mathbb{P}\Big( \max_{k \le n} S_k \ge \lambda \Big) \le 2 \, \mathbb{P}(S_n \ge \lambda) , \qquad \mathbb{P}\Big( \max_{k \le n} |S_k| \ge \lambda \Big) \le 2 \, \mathbb{P}(|S_n| \ge \lambda) . $$
:::

::: proof
Gọi $\tau$ là số $k \le n$ đầu tiên với $S_k \ge \lambda$. Trên $\{\tau = k\} \cap \{S_n - S_k \ge 0\}$, ta có $S_n \ge \lambda$. Biến cố $\{\tau = k\}$ phụ thuộc vào $X_1, \ldots, X_k$, còn $T = S_n - S_k$ phụ thuộc vào các số hạng còn lại, nên chúng độc lập. Biến $T$ đối xứng, nên $\mathbb{P}(T \ge 0) = \mathbb{P}(T \le 0)$, và tổng của hai xác suất này ít nhất bằng $1$. Vậy $\mathbb{P}(T \ge 0) \ge \frac12$, và
$$ \mathbb{P}(S_n \ge \lambda) \ge \sum_{k \le n} \mathbb{P}(\tau = k) \, \mathbb{P}(S_n - S_k \ge 0) \ge \frac12 \, \mathbb{P}\Big(\max_{k \le n} S_k \ge \lambda\Big) . $$
Với bất đẳng thức thứ hai, dùng số $k$ đầu tiên với $|S_k| \ge \lambda$, và biến cố $S_n - S_k$ cùng dấu với $S_k$ hoặc bằng $0$.
:::

::: lean prop:slaw-levy-inequality
:::

::: example ex:slaw-levy-signs (Bất đẳng thức Lévy cho mười sáu dấu)
Với $16$ dấu cân đối, chương trình đếm $2^{16}$ đường đi. Với $\lambda = 2, 4, 6$, nó tìm được $\mathbb{P}(\max_{k \le 16} S_k \ge \lambda) = 0.6291, 0.3323, 0.1435$, so với $2 \, \mathbb{P}(S_{16} \ge \lambda) = 0.8036, 0.4545, 0.2101$. Với các dấu cân đối, phép phản xạ đường đi sau thời điểm $\tau$ của chứng minh cho $\mathbb{P}(\max_{k \le n} S_k \ge \lambda) = \mathbb{P}(S_n \ge \lambda) + \mathbb{P}(S_n > \lambda)$ với các số nguyên $\lambda \ge 1$, nên cận chỉ mất số hạng $\mathbb{P}(S_n = \lambda)$.
:::

Bổ đề tiếp theo chặn cùng xác suất đó từ phía dưới. Với các số hạng bị chặn có phương sai lớn, một đường đi khó có thể ở lại trong một dải hẹp trong thời gian dài.

::: lemma lem:slaw-lower-maximal (Bất đẳng thức cực đại từ phía dưới)
Cho $X_1, \ldots, X_n$ độc lập, có kỳ vọng $0$, $|X_k| \le c$ với mọi $k$, và $\operatorname{Var}(S_n) > 0$. Khi đó với mỗi $\lambda > 0$,
$$ \mathbb{P}\Big( \max_{k \le n} |S_k| \le \lambda \Big) \le \frac{(\lambda + c)^2}{\operatorname{Var}(S_n)} . $$
Một cách tương đương, $\mathbb{P}(\max_{k \le n} |S_k| > \lambda) \ge 1 - (\lambda + c)^2 / \operatorname{Var}(S_n)$.
:::

::: proof
Gọi $\tau$ là số $k \le n$ đầu tiên với $|S_k| > \lambda$, $\tau = \infty$ nếu không có số nào như vậy, và đặt $T = \min(\tau, n)$. Khi đó $S_T = \sum_{k \le n} X_k \mathbf{1}\{\tau \ge k\}$. Biến cố $\{\tau \ge k\}$ được quyết định bởi $X_1, \ldots, X_{k-1}$, nên $X_k$ độc lập với nó.

Bình phương $S_T$ rồi lấy kỳ vọng. Với $j < k$, số hạng $X_j \mathbf{1}\{\tau \ge j\} \mathbf{1}\{\tau \ge k\}$ là một hàm của $X_1, \ldots, X_{k-1}$, và $X_k$ có kỳ vọng $0$, nên các số hạng chéo bằng không. Vậy
$$ \mathbb{E}[S_T^2] = \sum_{k \le n} \mathbb{E}[X_k^2] \, \mathbb{P}(\tau \ge k) \ge \operatorname{Var}(S_n) \, \mathbb{P}(\tau > n) . $$
Nếu $\tau > n$ thì $|S_T| = |S_n| \le \lambda$. Nếu $\tau = k \le n$ thì $|S_{k-1}| \le \lambda$ và $|X_k| \le c$, nên $|S_T| \le \lambda + c$. Vậy $\mathbb{E}[S_T^2] \le (\lambda + c)^2$, và $\{\tau > n\}$ chính là biến cố của bổ đề.
:::

::: lean lem:slaw-lower-maximal
:::

::: example ex:slaw-stay-band (Ở lại trong một dải)
Với các dấu cân đối, $c = 1$ và $\operatorname{Var}(S_n) = n$, nên bổ đề chặn xác suất để $|S_k| \le \lambda$ với mọi $k \le n$ bởi $(\lambda + 1)^2 / n$. Chương trình tính xác suất chính xác bằng một phép đệ quy theo phân phối của $S_k$ trên các đường đi ở lại trong dải.

| $n$ | $\lambda$ | chính xác | cận $(\lambda + 1)^2 / n$ |
| --- | --- | --- | --- |
| $10$ | $2$ | $0.3164$ | $0.9$ |
| $100$ | $2$ | $7.55 \times 10^{-7}$ | $0.09$ |
| $100$ | $5$ | $0.0388$ | $0.36$ |
| $1000$ | $20$ | $0.0775$ | $0.441$ |

Cận này yếu, nhưng nó tiến tới $0$ khi phương sai tiến tới vô cùng và dải giữ cố định. Đây là điều mà chiều cần của định lý ba chuỗi đòi hỏi.
:::

::: check chk:slaw-maximal
1. Với bốn dấu cân đối, tính $\mathbb{P}(\max_{k \le 4} |S_k| \ge 2)$ và so sánh nó với cận của Kolmogorov.
2. Trong chứng minh của @thm:slaw-maximal, tính độc lập được dùng ở đâu, và kỳ vọng $0$ được dùng ở đâu?
3. Với các dấu cân đối và $n = 100$, @lem:slaw-lower-maximal cho cận nào đối với xác suất để $|S_k| \le 4$ với mọi $k \le 100$?
:::
