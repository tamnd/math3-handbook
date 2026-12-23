---
title: Chuỗi ngẫu nhiên
source: content/P3-probability-theory/04-strong-law/01-slaw-random-series.md
source_hash: "38441bc3"
translator: agent
reviewed_by: ""
---

Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên độc lập, và đặt $S_n = X_1 + \cdots + X_n$. Chuỗi $\sum_n X_n$ là một **chuỗi ngẫu nhiên**: với mỗi kết cục $\omega$, nó là một chuỗi số thực, và chuỗi đó hội tụ hoặc không. Biến cố $\{\sum_n X_n \text{ hội tụ}\}$ không thay đổi khi hữu hạn số hạng thay đổi, nên nó là một biến cố đuôi. Theo luật 0-1 Kolmogorov (@thm:indep-kolmogorov-01), xác suất của nó bằng $0$ hoặc $1$. Chuỗi của @ex:indep-sign-series đã cho thấy cả hai trường hợp trong một mô phỏng. Mục này tìm đại lượng phân biệt hai trường hợp đó.

## Kỳ vọng và phương sai của các tổng riêng

Với chuỗi có các dấu cân đối, $X_k = \varepsilon_k a_k$ với các số $a_k$ và các dấu độc lập $\varepsilon_k = \pm 1$, mỗi tổng riêng có kỳ vọng $0$. Theo @prop:indep-variance-pairwise, các phương sai cộng lại được, nên
$$ \operatorname{Var}(S_n) = \sum_{k \le n} a_k^2 . $$

::: example ex:slaw-sign-variances (Hai chuỗi có dấu)
Với $a_k = 1/k$, phương sai của $S_n$ là $\sum_{k \le n} 1/k^2$, và nó tăng tới $\pi^2/6 = 1.6449$. Với $a_k = 1/\sqrt{k}$, phương sai là $\sum_{k \le n} 1/k$, tăng như $\log n$ và không có giới hạn.

Trong @fig:slaw-opening, hai mươi đường đi của chuỗi thứ nhất kết thúc với độ phân tán chừng $\pm 2.5$, khoảng hai lần độ lệch chuẩn $\sqrt{1.6449} = 1.28$. Với chuỗi thứ hai tại $n = 10^5$, độ lệch chuẩn là $\sqrt{\sum_{k \le 10^5} 1/k} = \sqrt{12.09} = 3.48$, và nó tăng không bị chặn.
:::

Riêng việc phương sai bị chặn chưa chứng minh được rằng một đường đi hội tụ. Bất đẳng thức Chebyshev chặn độ lệch của một tổng riêng $S_n$, nhưng sự hội tụ là một khẳng định về mọi tổng riêng sau một vị trí nào đó. @sec:slaw-maximal chặn tất cả chúng cùng một lúc.

## Phân phối của giới hạn

Khi chuỗi hội tụ hầu chắc chắn, tổng $S = \sum_n X_n$ của nó là một biến ngẫu nhiên. Với các dấu và $a_k = 1/k$, phân phối của $S$ là phân phối của chuỗi điều hòa ngẫu nhiên.

::: example ex:slaw-harmonic-law (Chuỗi điều hòa ngẫu nhiên)
Chương trình rút $10^5$ mẫu của $S_{1000} = \sum_{k \le 1000} \varepsilon_k / k$ với hạt giống $12$. Phần đuôi sau $1000$ có phương sai $\sum_{k > 1000} 1/k^2 < 0.001$, nên $S_{1000}$ gần $S$. Các mẫu có trung bình $0.0027$ và phương sai $1.6427$, gần các giá trị chính xác $0$ và $\sum_{k \le 1000} 1/k^2 = 1.6439$. Tỉ lệ các mẫu nằm trong $[-0.05, 0.05]$, chia cho $0.1$, ước lượng mật độ tại $0$ là $0.254$. Gần $2$, ước lượng là $0.121$.

@fig:slaw-harmonic vẽ biểu đồ tần suất. Mật độ phẳng ở gần $0$, với giá trị gần $\frac14$, và giảm nhanh sau $\pm 2$. Phân phối này không phải là phân phối chuẩn, vì một phân phối chuẩn có phương sai $1.64$ có mật độ $0.311$ tại $0$.
:::

::: figure fig:slaw-harmonic {fig=p3-slaw-harmonic width=0.8}
Biểu đồ tần suất của $10^5$ mẫu của $\sum_{k \le 1000} \varepsilon_k / k$ với các dấu cân đối, so với mật độ chuẩn có cùng phương sai $\pi^2/6$ (nét đứt). Biểu đồ phẳng ở gần $0$ và giảm nhanh hơn ở các đuôi.
:::

## Vì sao một chuỗi quyết định luật mạnh

Luật mạnh số lớn là một khẳng định về các trung bình, và các trung bình đến từ một chuỗi. Cho $X_1, X_2, \ldots$ độc lập và có kỳ vọng $\mu$, và đặt $Y_k = (X_k - \mu)/k$. Khi đó
$$ \frac{S_n}{n} - \mu = \frac1n \sum_{k \le n} (X_k - \mu) = \frac1n \sum_{k \le n} k \, Y_k . $$
Bổ đề Kronecker (@lem:slaw-kronecker) nói rằng vế phải tiến tới $0$ mỗi khi $\sum_k Y_k$ hội tụ. Vậy luật mạnh suy ra từ sự hội tụ của chuỗi ngẫu nhiên $\sum_k (X_k - \mu)/k$. Nếu các $X_k$ có phương sai $\sigma^2$ thì chuỗi này có tổng các phương sai là $\sigma^2 \sum_k 1/k^2 < \infty$, như với chuỗi điều hòa có dấu.

N6 đã chứng minh luật mạnh cho các biến độc lập từng đôi có cùng một phân phối và kỳ vọng hữu hạn (@thm:fub-strong-law), dạng tổng quát của luật mạnh trong P1 (@thm:strong-law). Chứng minh của Etemadi dùng phép cắt cụt và các dãy con. Chương này trình bày chứng minh cũ hơn của Kolmogorov qua các chuỗi. Chứng minh này cần độc lập toàn phần, và bù lại nó áp dụng được cho các biến có phân phối khác nhau (@thm:slaw-kolmogorov) và quyết định sự hội tụ của mỗi chuỗi các số hạng độc lập (@thm:slaw-three-series).

::: check chk:slaw-random-series
1. Với những số thực $a$ nào thì $\sum_k \operatorname{Var}(\varepsilon_k / k^a)$ hữu hạn?
2. Cho các $X_k$ độc lập với $\mathbb{P}(X_k = 2^k) = \mathbb{P}(X_k = -2^k) = 2^{-k-1}$, và $X_k = 0$ trong trường hợp còn lại. Tính $\operatorname{Var}(X_k)$. Chuỗi $\sum_k X_k$ có hội tụ hầu chắc chắn không?
3. Vì sao tổng $S = \sum_k \varepsilon_k / k$ không phải là một biến đuôi, mặc dù biến cố chuỗi hội tụ là một biến cố đuôi?
:::
