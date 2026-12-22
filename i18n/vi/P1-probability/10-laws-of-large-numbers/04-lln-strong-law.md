---
title: Luật mạnh số lớn
source: content/P1-probability/10-laws-of-large-numbers/04-lln-strong-law.md
source_hash: "7acd565d"
translator: agent
reviewed_by: ""
---

Luật yếu nói rằng với mỗi $n$ lớn cố định, trung bình $\overline{X}_n$ gần $\mu$ với xác suất cao. Nó không nói rằng một lượt thí nghiệm sẽ ổn định. Về nguyên tắc, một lượt có thể rời khỏi dải $\mu \pm \varepsilon$ hết lần này đến lần khác, vào những thời điểm ngày càng thưa, như chiếc máy đánh chữ của @ex:lln-typewriter. Luật mạnh loại trừ điều này: với xác suất 1, dãy $\overline{X}_1, \overline{X}_2, \ldots$ hội tụ về $\mu$. Đây là phát biểu khớp với @fig:lln-running-mean, nơi mỗi lượt đều ổn định.

## Định lý

::: theorem thm:strong-law (Luật mạnh số lớn)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên i.i.d. với $\mathbb{E}[|X_1|] < \infty$ và kỳ vọng $\mu$. Khi đó $\overline{X}_n \to \mu$ hầu chắc chắn.
:::

::: lean thm:strong-law
:::

Kolmogorov chứng minh định lý này năm 1930. Chứng minh tổng quát cần các công cụ của N6, và nó được trình bày ở đó. Ở đây ta chứng minh nó dưới một điều kiện mạnh hơn, mômen bậc bốn bị chặn. Chứng minh ngắn, và nó bao gồm các biến bị chặn, chẳng hạn hàm chỉ thị của các biến cố, và cả các biến chuẩn, mũ và Poisson.

::: theorem thm:strong-law-fourth-moment (Luật mạnh với mômen bậc bốn)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên độc lập có cùng kỳ vọng $\mu$, và giả sử $\mathbb{E}[(X_i - \mu)^4] \le K$ với mọi $i$, với một hằng số $K$. Khi đó $\overline{X}_n \to \mu$ hầu chắc chắn.
:::

::: proof
Cho $Y_i = X_i - \mu$, nên $\mathbb{E}[Y_i] = 0$ và $\mathbb{E}[Y_i^4] \le K$, và cho $T_n = Y_1 + \cdots + Y_n = S_n - n\mu$. Theo @prop:exp-lower-moments, $Y_i$ có các mômen hữu hạn bậc 1, 2 và 3. Ta tính $\mathbb{E}[T_n^4]$. Khai triển lũy thừa bậc bốn cho
$$ \mathbb{E}[T_n^4] = \sum_{i, j, k, l = 1}^{n} \mathbb{E}[Y_i Y_j Y_k Y_l] . $$
Xét một số hạng. Nếu một chỉ số, chẳng hạn $i$, khác cả ba chỉ số còn lại thì $Y_i$ độc lập với tích của ba biến kia, và số hạng bằng $\mathbb{E}[Y_i] \, \mathbb{E}[Y_j Y_k Y_l] = 0$ (@thm:expectation-product-independent). Vậy chỉ còn hai loại số hạng. Ở loại thứ nhất, cả bốn chỉ số bằng nhau: có $n$ số hạng như vậy, và mỗi số hạng là $\mathbb{E}[Y_i^4] \le K$. Ở loại thứ hai, các chỉ số tạo thành hai cặp với hai giá trị khác nhau, chẳng hạn $i = k \ne j = l$. Có 3 cách chia bốn vị trí thành hai cặp, và $n(n-1)$ cách chọn hai giá trị theo thứ tự, nên có $3n(n-1)$ số hạng như vậy. Mỗi số hạng là $\mathbb{E}[Y_i^2] \, \mathbb{E}[Y_j^2]$ với $i \ne j$. Theo bất đẳng thức Jensen (@thm:jensen), $\mathbb{E}[Y_i^2]^2 \le \mathbb{E}[Y_i^4] \le K$, nên $\mathbb{E}[Y_i^2] \le \sqrt K$, và số hạng không vượt quá $K$. Do đó
$$ \mathbb{E}[T_n^4] \le nK + 3n(n-1)K \le 3n^2 K . $$
Bây giờ cố định $\varepsilon > 0$. Theo bất đẳng thức Markov (@thm:markov-inequality) áp dụng cho $T_n^4$,
$$ \mathbb{P}\big(|\overline{X}_n - \mu| > \varepsilon\big) = \mathbb{P}\big(T_n^4 > n^4 \varepsilon^4\big) \le \frac{3n^2 K}{n^4 \varepsilon^4} = \frac{3K}{\varepsilon^4 n^2} . $$
Chuỗi $\sum_n \frac{1}{n^2}$ hội tụ, nên $\sum_n \mathbb{P}(|\overline{X}_n - \mu| > \varepsilon) < \infty$ với mọi $\varepsilon > 0$. Theo @lem:lln-fast-convergence, $\overline{X}_n \to \mu$ hầu chắc chắn.
:::

::: lean thm:strong-law-fourth-moment
:::

Bất đẳng thức Chebyshev sẽ cho cận $\frac{\sigma^2}{n\varepsilon^2}$, và $\sum \frac1n$ phân kỳ. Mômen bậc bốn mua được thừa số $\frac1n$ làm cho chuỗi hội tụ. @fig:lln-borel-cantelli cho thấy cơ chế này trên một lượt: các thời điểm $n$ mà trung bình nằm ngoài dải $\mu \pm \varepsilon$ chỉ có hữu hạn.

::: figure fig:lln-borel-cantelli {fig=p1-borel-cantelli-strong width=1}
Một lượt tung đồng xu cân đối, $n$ từ 1 đến 10000 trên thang lôgarit. (a) Tỉ lệ mặt ngửa, với dải $\frac12 \pm 0.02$. Các vạch màu nhấn dưới trục đánh dấu các thời điểm $n$ mà tỉ lệ nằm ngoài dải. Có 931 thời điểm như vậy, và thời điểm cuối cùng là $n = N = 1511$. (b) Hai cận cho xác suất tỉ lệ nằm ngoài dải tại thời điểm $n$, trên thang lôgarit. Cận Chebyshev $\frac{625}{n}$ (màu xám) có tổng vô hạn. Cận $\frac{3K}{\varepsilon^4 n^2}$ của chứng minh, với $K = \frac{1}{16}$ (màu nhấn), có tổng hữu hạn. Nó nhỏ hơn 1 từ $n = 1083$ trở đi, và nhỏ hơn cận thứ nhất sau $n = 1875$, nơi hai cận bằng nhau.
:::

## Tần suất

Luật mạnh cho ý nghĩa tần suất của xác suất một dạng chính xác. Lặp lại một thí nghiệm một cách độc lập, và cho $A_i$ là biến cố một kết quả cho trước xảy ra ở phép thử thứ $i$, với $\mathbb{P}(A_i) = p$ với mọi $i$. Các hàm chỉ thị $\mathbf{1}_{A_i}$ độc lập, chúng nằm trong $[0, 1]$, và do đó $\mathbb{E}[(\mathbf{1}_{A_i} - p)^4] \le 1$.

::: corollary cor:lln-frequency (Tần suất hội tụ về xác suất)
Cho $A_1, A_2, \ldots$ là các biến cố độc lập có cùng xác suất $p$, và cho $N_n$ là số chỉ số $i \le n$ mà $A_i$ xảy ra. Khi đó $\frac{N_n}{n} \to p$ hầu chắc chắn.
:::

::: proof
Áp dụng @thm:strong-law-fourth-moment cho các hàm chỉ thị $X_i = \mathbf{1}_{A_i}$, với $\mu = p$ và $K = 1$.
:::

::: lean cor:lln-frequency
:::

Trong Chương 1, ta lấy các tiên đề của xác suất làm quy tắc cho những con số hành xử như tần suất. Hệ quả này khép lại vòng tròn: trong mô hình dựng trên các tiên đề đó, tần suất hội tụ về xác suất. Nó không chứng minh rằng thế giới thực tuân theo mô hình. Nó cho thấy mô hình nhất quán với kinh nghiệm mà nó được dựng ra để mô tả.

Cùng lập luận áp dụng cho một hàm của mỗi phép thử. Cho $g$ bị chặn, và cho $X_1, X_2, \ldots$ là i.i.d. Khi đó $\frac1n \sum_{i \le n} g(X_i) \to \mathbb{E}[g(X_1)]$ hầu chắc chắn. Lấy $g = \mathbf{1}_{(-\infty, x]}$ cho thấy hàm phân phối thực nghiệm của Chương 3 hội tụ về hàm phân phối tại mỗi điểm $x$.

::: example ex:lln-bits (Các chữ số của một số ngẫu nhiên)
Cho $U$ có phân phối đều trên $[0, 1)$, và viết $U = 0.B_1 B_2 B_3 \ldots$ trong hệ cơ số 2. Các bit $B_1, B_2, \ldots$ độc lập, và mỗi bit bằng 1 với xác suất $\frac12$: đây là mô hình tung đồng xu của Chương 2 (@thm:cp-coin-tossing). Theo @cor:lln-frequency, tỉ lệ các chữ số 1 trong $n$ bit đầu tiên dần về $\frac12$ với mọi $U$ nằm ngoài một biến cố có xác suất 0. Vậy hầu hết mọi số trong $[0, 1)$ có số chữ số 1 bằng số chữ số 0 trong hệ cơ số 2, theo nghĩa giới hạn. Thế nhưng $\frac13 = 0.010101\ldots$ có tính chất này, còn $\frac14 = 0.01000\ldots$ thì không. Borel dùng lập luận này năm 1909, cho mọi cơ số cùng lúc, để chứng minh rằng hầu hết mọi số đều chuẩn tắc (@exr:lln-borel-normal).
:::

::: pitfall pit:lln-almost-surely (Hầu chắc chắn không phải là chắc chắn)
“Hầu chắc chắn” có nghĩa là “ngoài một biến cố có xác suất 0”, và một biến cố như vậy không nhất thiết rỗng. Lượt “toàn mặt sấp” là một kết cục có thể của mô hình, và trên lượt đó tỉ lệ mặt ngửa bằng 0. Luật mạnh nói rằng tập mọi lượt xấu như vậy có xác suất 0. Ngoài ra, luật mạnh không cho tốc độ: nó không nói $n$ phải lớn bao nhiêu. Để có tốc độ và khoảng sai số, hãy dùng các cận của @sec:lln-weak-law và @sec:lln-exponential-bounds.
:::

::: check chk:lln-strong-law
1. Cho $X_i$ là i.i.d. và có phân phối đều trên $[0, 1]$. Hãy tìm một hằng số $K$ cho @thm:strong-law-fourth-moment.
2. Trong chứng minh, vì sao các số hạng $\mathbb{E}[Y_1^3 Y_2]$ và $\mathbb{E}[Y_1^2 Y_2 Y_3]$ bằng 0?
3. Cho $X_i$ là i.i.d. có phân phối mũ với kỳ vọng 1. Giới hạn hầu chắc chắn của $\frac1n \sum_{i \le n} X_i^2$ là gì?
:::
