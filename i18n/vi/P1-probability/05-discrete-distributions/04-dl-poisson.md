---
title: Phân phối Poisson
source: content/P1-probability/05-discrete-distributions/04-dl-poisson.md
source_hash: "d989ba49"
translator: agent
reviewed_by: ""
---

Một trang sách có khoảng 2000 ký tự. Giả sử người sắp chữ làm sai mỗi ký tự với xác suất 0.001, độc lập với các ký tự khác. Khi đó số lỗi trên trang có phân phối $\operatorname{Bin}(2000, 0.001)$. Tính $\binom{2000}{k} 0.001^k \, 0.999^{2000-k}$ bằng tay rất vất vả. Nhưng đáp số hầu như chỉ phụ thuộc vào kỳ vọng $2000 \cdot 0.001 = 2$, và một công thức đơn giản hơn cho ta đáp số đó. Mục này tìm công thức đó.

## Phân phối Poisson

::: definition def:poisson (Phân phối Poisson)
Cho $\lambda > 0$. Một biến ngẫu nhiên $X$ nhận giá trị trong $\{0, 1, 2, \ldots\}$ có **phân phối Poisson** với tham số $\lambda$ nếu
$$ \mathbb{P}(X = k) = e^{-\lambda} \frac{\lambda^k}{k!} , \qquad k = 0, 1, 2, \ldots $$
Ta viết $X \sim \operatorname{Poisson}(\lambda)$.
:::

::: lean def:poisson
:::

Các số này dương, và tổng của chúng bằng $e^{-\lambda} e^{\lambda} = 1$ theo chuỗi hàm mũ. Vậy định nghĩa cho một hàm khối xác suất. Siméon Denis Poisson tìm ra phân phối này năm 1837, như một giới hạn của phân phối nhị thức [@poisson1837].

::: theorem thm:poisson-mean-variance (Kỳ vọng và phương sai của phân phối Poisson)
Cho $X \sim \operatorname{Poisson}(\lambda)$. Khi đó $\mathbb{E}[X] = \lambda$ và $\operatorname{Var}(X) = \lambda$.
:::

::: proof
Số hạng $k = 0$ của tổng cho kỳ vọng bằng 0. Với $k \ge 1$, $k / k! = 1 / (k-1)!$. Vậy
$$ \mathbb{E}[X] = \sum_{k=1}^{\infty} k \, e^{-\lambda} \frac{\lambda^k}{k!} = \lambda \sum_{k=1}^{\infty} e^{-\lambda} \frac{\lambda^{k-1}}{(k-1)!} = \lambda \sum_{j=0}^{\infty} e^{-\lambda} \frac{\lambda^{j}}{j!} = \lambda . $$
Tương tự, các số hạng $k = 0$ và $k = 1$ của $\mathbb{E}[X(X-1)]$ bằng 0, và $k(k-1)/k! = 1/(k-2)!$ với $k \ge 2$. Vậy $\mathbb{E}[X(X-1)] = \lambda^2$ theo @thm:lotus. Khi đó $\mathbb{E}[X^2] = \lambda^2 + \lambda$, và @prop:variance-formula cho $\operatorname{Var}(X) = \lambda^2 + \lambda - \lambda^2 = \lambda$.
:::

::: lean thm:poisson-mean-variance
:::

Kỳ vọng và phương sai bằng nhau. Đây là một phép kiểm tra cho dữ liệu đếm: nếu trung bình mẫu và phương sai mẫu cách xa nhau thì phân phối Poisson không khớp. Mục tiếp theo áp dụng phép kiểm tra này cho số liệu ngựa đá.

Hình dạng suy ra từ tỉ số của hai xác suất liền kề. Với $p(k) = \mathbb{P}(X = k)$,
$$ \frac{p(k)}{p(k - 1)} = \frac{\lambda}{k} , \qquad k \ge 1 . $$
Vậy $p$ tăng khi $k < \lambda$ và giảm khi $k > \lambda$. Mốt là phần nguyên của $\lambda$. Nếu $\lambda$ là số nguyên thì $p(\lambda - 1) = p(\lambda)$ và có hai mốt. @fig:dl-poisson-shapes vẽ ba trường hợp.

::: figure fig:dl-poisson-shapes {fig=p1-poisson-shapes width=1}
Phân phối Poisson với ba giá trị kỳ vọng. (a) $\lambda = 1$: các mốt là 0 và 1. (b) $\lambda = 4$: các mốt là 3 và 4. (c) $\lambda = 10$: các mốt là 9 và 10, và hình dạng gần đối xứng. Đường nét đứt đánh dấu kỳ vọng.
:::

## Luật biến cố hiếm

Định lý tiếp theo là lý do vì sao phân phối Poisson xuất hiện ở khắp nơi. Số đếm của nhiều phép thử độc lập, mỗi phép thử có khả năng nhỏ, thì gần với phân phối Poisson.

::: theorem thm:poisson-limit (Định lý giới hạn Poisson)
Cho $\lambda > 0$, và cho $p_n \in [0, 1]$ là các số thỏa $n p_n \to \lambda$ khi $n \to \infty$. Cho $X_n \sim \operatorname{Bin}(n, p_n)$. Khi đó với mỗi $k = 0, 1, 2, \ldots$
$$ \lim_{n \to \infty} \mathbb{P}(X_n = k) = e^{-\lambda} \frac{\lambda^k}{k!} . $$
:::

::: proof
Cố định $k$, và cho $n > k$. Vì $p_n \to 0$, ta cũng có thể lấy $n$ đủ lớn để $p_n \le \frac12$. Viết xác suất nhị thức thành tích của bốn thừa số:
$$ \binom{n}{k} p_n^k (1 - p_n)^{n-k} = \frac{n (n-1) \cdots (n - k + 1)}{n^k} \cdot \frac{(n p_n)^k}{k!} \cdot (1 - p_n)^{n} \cdot (1 - p_n)^{-k} . $$
Thừa số thứ nhất là tích của $k$ tỉ số $(n - i)/n$, và mỗi tỉ số tiến tới 1. Thừa số thứ hai tiến tới $\lambda^k / k!$. Thừa số cuối tiến tới 1, vì $p_n \to 0$ và $k$ cố định. Còn lại cần chứng minh $(1 - p_n)^n \to e^{-\lambda}$.

Hàm lôgarit lõm, nên $\log y \le y - 1$ với $y > 0$. Với $y = 1 - x$ và với $y = 1/(1 - x)$, điều này cho, với $0 \le x \le \frac12$,
$$ -x - 2x^2 \le -\frac{x}{1 - x} \le \log(1 - x) \le -x . $$
Bất đẳng thức bên trái đúng vì $\frac{x}{1-x} = x + \frac{x^2}{1 - x}$ và $\frac{1}{1-x} \le 2$. Đặt $x = p_n$ và nhân với $n$:
$$ -n p_n - 2 (n p_n) p_n \le n \log(1 - p_n) \le -n p_n . $$
Cả hai cận đều tiến tới $-\lambda$, vì $n p_n \to \lambda$ và $p_n \to 0$. Vậy $n \log(1 - p_n) \to -\lambda$. Hàm mũ liên tục, nên $(1 - p_n)^n = e^{n \log(1 - p_n)} \to e^{-\lambda}$.
:::

::: lean thm:poisson-limit
:::

Với $p_n = \lambda / n$, giới hạn $(1 - \lambda/n)^n \to e^{-\lambda}$ chính là giới hạn $(1 + x/n)^n \to e^x$ của giáo trình giải tích (@prop:elem-exp-limit). Chứng minh ở trên đúng với mọi dãy thỏa $n p_n \to \lambda$. @fig:dl-poisson-limit cho thấy các phân phối nhị thức tiến tới giới hạn nhanh như thế nào.

::: figure fig:dl-poisson-limit {fig=p1-poisson-limit width=1}
Các phân phối nhị thức $\operatorname{Bin}(n, 2/n)$ tiến tới $\operatorname{Poisson}(2)$. (a) Các xác suất với $k = 0, \ldots, 7$: $\operatorname{Poisson}(2)$ (cột) và $\operatorname{Bin}(n, 2/n)$ với $n = 10$ và $n = 50$ (chấm). (b) Khoảng cách $\frac12 \sum_k |\mathbb{P}(X_n = k) - \mathbb{P}(X = k)|$ theo $n$, trên các thang lôgarit. Nó giảm như $1/n$.
:::

Khoảng cách trong hình (b) là 0.052 với $n = 10$, 0.0093 với $n = 50$ và 0.0009 với $n = 500$. Năm 1960, Lucien Le Cam chứng minh một cận đúng với mọi $n$: khoảng cách không vượt quá $n p_n^2$ [@lecam1960]. Ta không chứng minh cận đó ở đây.

::: example ex:dl-typos (Ví dụ: lỗi trên một trang)
Trên trang 2000 ký tự, số lỗi $X$ có phân phối $\operatorname{Bin}(2000, 0.001)$, và $\operatorname{Poisson}(2)$ là một xấp xỉ tốt. Các xác suất Poisson với $k = 0, 1, 2, 3, 4, 5$ là
$$ 0.1353, \quad 0.2707, \quad 0.2707, \quad 0.1804, \quad 0.0902, \quad 0.0361 . $$
Vậy một trang không có lỗi nào với xác suất khoảng $e^{-2} \approx 0.135$, và giá trị nhị thức chính xác là $0.999^{2000} \approx 0.1352$. Trang có nhiều nhất 2 lỗi với xác suất $e^{-2}(1 + 2 + 2) \approx 0.677$, và có ít nhất một lỗi với xác suất $1 - e^{-2} \approx 0.865$.
:::

Trong ví dụ này, ta không cần số ký tự chính xác hay khả năng mắc lỗi chính xác. Mọi trang có nhiều ký tự và trung bình 2 lỗi đều cho gần như cùng một phân phối. Đây là lý do phân phối Poisson khớp với dữ liệu khi ta chỉ biết kỳ vọng.

::: pitfall pit:dl-poisson-clusters (Các biến cố hiếm đến theo nhóm)
Giới hạn này cần các phép thử độc lập, mỗi phép thử có khả năng nhỏ. Thương tích trong tai nạn giao thông không thỏa điều này: một vụ va chạm có thể làm nhiều người bị thương cùng lúc. Số vụ va chạm trên một con đường trong một tháng có thể gần với phân phối Poisson, nhưng số người bị thương thì phân tán hơn. Một phương sai mẫu lớn hơn hẳn trung bình mẫu là dấu hiệu của những nhóm như vậy.
:::

::: check chk:dl-poisson
1. Một tổng đài hỗ trợ nhận trung bình 3 cuộc gọi mỗi phút, và số cuộc gọi trong một phút có phân phối $\operatorname{Poisson}(3)$. Tìm xác suất không có cuộc gọi nào trong một phút, và xác suất có ít nhất 2 cuộc gọi.
2. Cho $X \sim \operatorname{Poisson}(\lambda)$ với $\mathbb{P}(X = 1) = \mathbb{P}(X = 2)$. Tìm $\lambda$ và $\operatorname{Var}(X)$.
3. Dùng phân phối Poisson để xấp xỉ $\mathbb{P}(X \le 1)$ với $X \sim \operatorname{Bin}(1000, 0.003)$.
:::
