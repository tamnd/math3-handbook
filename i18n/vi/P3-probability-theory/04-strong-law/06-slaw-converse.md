---
title: Định lý đảo và kỳ vọng vô hạn
source: content/P3-probability-theory/04-strong-law/06-slaw-converse.md
source_hash: "f48a3c2e"
translator: agent
reviewed_by: ""
---

Luật mạnh của @prop:slaw-iid-truncation đòi hỏi kỳ vọng hữu hạn. Mục này chỉ ra rằng không thể bỏ điều kiện này. Trước hết ta xem điều gì xảy ra khi không có nó.

::: example ex:slaw-cauchy-means (Trung bình chạy của các biến Cauchy)
Phân phối Cauchy chuẩn tắc có hàm mật độ $1 / (\pi (1 + x^2))$. Nó đối xứng qua $0$, nhưng $\mathbb{E}[|X|] = \infty$, vì $|x| / (1 + x^2)$ không khả tích. Chương trình lấy mẫu nó dưới dạng $\tan(\pi (U - \frac12))$ với $U$ có phân phối đều, và in ra các trung bình chạy $S_n / n$ với ba hạt giống:

| hạt giống | $n = 10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $7$ | $1.931$ | $-2.005$ | $-0.179$ | $-1.404$ | $-7.801$ | $-5.350$ |
| $8$ | $0.570$ | $1.083$ | $-0.248$ | $-0.475$ | $0.299$ | $-0.105$ |
| $9$ | $2.463$ | $521.477$ | $61.459$ | $5.996$ | $1.132$ | $-12.360$ |

Các trung bình chạy của các biến chuẩn tắc với cùng các hạt giống là $-0.0005$, $0.0011$ và $-0.0002$ tại $n = 10^6$. Các trung bình Cauchy không ổn định. Với hạt giống $9$, một giá trị gần $5 \cdot 10^4$ trong $100$ giá trị đầu tiên đẩy trung bình lên $521$, và các giá trị sau chỉ kéo nó về một cách chậm chạp. @fig:slaw-cauchy vẽ hai loại trung bình chạy.
:::

::: figure fig:slaw-cauchy {fig=p3-slaw-cauchy width=1.0 panels=2}
Các trung bình chạy $S_n / n$ theo $\log_{10} n$ với $n$ đến $10^5$, năm đường đi theo hạt giống trong mỗi hình con. (a) Các biến chuẩn tắc: các đường đi tiến sát về $0$. (b) Các biến Cauchy chuẩn tắc: các đường đi nhảy tại từng giá trị lớn riêng lẻ và không tiến sát lại. Thang dọc của (b) bị cắt tại $\pm 10$.
:::

Hành vi của đường đi với hạt giống $9$ là quy luật, không phải một sự tình cờ. Chương 6 chỉ ra bằng hàm đặc trưng rằng $S_n / n$ có phân phối Cauchy chuẩn tắc với mọi $n$. Vì vậy trung bình của một triệu giá trị Cauchy không ước lượng tâm $0$ tốt hơn một giá trị duy nhất.

## Định lý đảo của luật mạnh

::: theorem thm:slaw-converse (Định lý đảo của luật mạnh)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với $\mathbb{E}[|X_1|] = \infty$. Khi đó
$$ \limsup_{n \to \infty} \frac{|S_n|}{n} = \infty \quad \text{hầu chắc chắn.} $$
:::

::: proof
Cố định $C > 0$ và đặt $Y = |X_1| / C$, khi đó $\mathbb{E}[Y] = \infty$. Theo @prop:fub-tail-formula,
$$ \infty = \mathbb{E}[Y] = \int_0^\infty \mathbb{P}(Y > t) \, dt \le \sum_{n \ge 0} \mathbb{P}(Y > n) , $$
vì $\mathbb{P}(Y > t) \le \mathbb{P}(Y > n)$ với $n \le t < n + 1$. Các biến cố $A_n = \{|X_n| > C n\}$ có $\mathbb{P}(A_n) = \mathbb{P}(Y > n)$, nên $\sum_{n \ge 1} \mathbb{P}(A_n) = \infty$, vì số hạng $n = 0$ của tổng ở trên không vượt quá $1$. Chúng độc lập, nên theo @thm:borel-cantelli-second, vô hạn biến cố trong số đó xảy ra, hầu chắc chắn.

Ta có $X_n = S_n - S_{n-1}$, nên $|X_n| \le |S_n| + |S_{n-1}|$. Trên $A_n$, một trong hai số hạng lớn hơn $C n / 2$. Do đó $|S_n| / n > C/2$, hoặc $n \ge 2$ và $|S_{n-1}| / (n-1) > |S_{n-1}| / n > C/2$, vì $S_0 = 0$. Vậy $\limsup_n |S_n| / n \ge C/2$ hầu chắc chắn. Lấy $C = 1, 2, 3, \ldots$ và lấy giao đếm được của các biến cố có xác suất $1$.
:::

::: lean thm:slaw-converse
:::

Cùng với @prop:slaw-iid-truncation, định lý cho một câu trả lời đầy đủ với các dãy độc lập cùng phân phối. Nếu $S_n / n$ hội tụ hầu chắc chắn tới một giới hạn hữu hạn $c$ thì $\mathbb{E}[|X_1|] < \infty$, và khi đó $c = \mathbb{E}[X_1]$. Phân phối Cauchy không qua được phép thử này, và các trung bình chạy của nó hành xử như @ex:slaw-cauchy-means cho thấy.

::: pitfall pit:slaw-symmetric-centre (Một phân phối đối xứng không nhất thiết có kỳ vọng)
Một phân phối đối xứng có tâm $0$, và ta dễ muốn ước lượng tâm bằng trung bình mẫu. Với phân phối Cauchy, cách này thất bại, theo @thm:slaw-converse. Trung vị mẫu thì hội tụ tới tâm với phân phối Cauchy, theo @exr:slaw-cauchy-median. Luật mạnh cần một kỳ vọng hữu hạn, không phải một phân phối đối xứng.
:::

## Các biến không âm có kỳ vọng vô hạn

Với một dãy không âm, kỳ vọng vô hạn có một hệ quả đơn giản hơn: các trung bình chạy tiến tới $\infty$.

::: proposition prop:slaw-infinite-mean (Kỳ vọng vô hạn)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối và không âm, với $\mathbb{E}[X_1] = \infty$. Khi đó $S_n / n \to \infty$ hầu chắc chắn.
:::

::: proof
Cố định $M > 0$. Các biến $\min(X_k, M)$ độc lập cùng phân phối và bị chặn, nên theo @prop:slaw-iid-truncation,
$$ \liminf_{n \to \infty} \frac{S_n}{n} \ge \lim_{n \to \infty} \frac1n \sum_{k \le n} \min(X_k, M) = \mathbb{E}[\min(X_1, M)] \quad \text{hầu chắc chắn.} $$
Khi $M = 1, 2, 3, \ldots$ tăng, $\min(X_1, M)$ tăng tới $X_1$, nên $\mathbb{E}[\min(X_1, M)] \to \infty$ theo @thm:mct-monotone. Lấy giao đếm được của các biến cố đó.
:::

::: lean prop:slaw-infinite-mean
:::

::: example ex:slaw-pareto-infinite (Một phân phối Pareto có kỳ vọng vô hạn)
Cho $\mathbb{P}(X > x) = x^{-0.8}$ với $x \ge 1$. Khi đó $\mathbb{E}[X] = \infty$. Chương trình in ra các trung bình chạy với ba hạt giống:

| hạt giống | $n = 10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $17$ | $3.304$ | $5.826$ | $39.401$ | $107.920$ | $129.920$ | $206.998$ |
| $18$ | $58.744$ | $36.377$ | $17.397$ | $66.976$ | $46.179$ | $392.754$ |
| $19$ | $20.680$ | $11.569$ | $29.513$ | $47.366$ | $39.307$ | $125.254$ |

Các trung bình tăng, nhưng không đều: một trung bình giảm khi chưa có giá trị lớn nào đến, và nhảy lên khi có một giá trị như vậy. Giá trị lớn nhất trong $n$ giá trị như vậy vào khoảng $n^{1/0.8} = n^{1.25}$, nên trung bình tăng như $n^{0.25}$. Từ $n = 10^2$ đến $n = 10^6$, thừa số $n^{0.25}$ tăng gấp $10$ lần, và ba trung bình tăng theo các thừa số $35.5$, $10.8$ và $10.8$.
:::

::: check chk:slaw-converse
1. Cho $X$ nhận giá trị $2^k$ với xác suất $2^{-k}$, với $k = 1, 2, \ldots$ (trò chơi St. Petersburg). @prop:slaw-infinite-mean nói gì về các trung bình chạy?
2. Cho $X$ đối xứng với $\mathbb{P}(|X| > x) = 1/x$ với $x \ge 1$. Dãy $S_n / n$ có hội tụ hầu chắc chắn không?
3. Trong chứng minh của @thm:slaw-converse, tính độc lập được dùng ở đâu?
:::
