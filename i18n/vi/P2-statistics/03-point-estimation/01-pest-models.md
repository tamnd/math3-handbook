---
title: Mô hình thống kê
source: content/P2-statistics/03-point-estimation/01-pest-models.md
source_hash: "0e80cd04"
translator: agent
reviewed_by: ""
---

Minh muốn biết có bao nhiêu con cá sống trong một cái hồ nhỏ. Cậu không thể đếm chúng, nhưng cậu có thể bắt một số con. Cậu bắt $M = 50$ con cá, gắn thẻ vào mỗi con và thả chúng ra. Một tuần sau cậu bắt $n = 40$ con cá, và $k = 8$ con trong số đó mang thẻ. Cá được gắn thẻ chiếm một tỉ lệ $\frac{50}{N}$ của hồ, trong đó $N$ là số cá chưa biết. Trong lần bắt thứ hai, tỉ lệ đó là $\frac{8}{40}$. Nếu hai tỉ lệ bằng nhau thì $N = \frac{40 \cdot 50}{8} = 250$.

Lập luận này giấu một mô hình. Nó giả định rằng lần bắt thứ hai là một mẫu ngẫu nhiên của hồ, sao cho mỗi tập 40 con cá có cùng một cơ hội. Khi đó số $K$ con cá mang thẻ trong lần bắt có phân phối siêu bội (@def:hypergeometric):
$$ P_N(K = k) = \frac{\binom{M}{k} \binom{N - M}{n - k}}{\binom{N}{n}} , \qquad E_N K = \frac{nM}{N} $$
theo @prop:dl-hypergeometric-mean-variance. Phân phối này phụ thuộc vào $N$ chưa biết, và dữ liệu cho ta biết điều gì đó về $N$ vì các giá trị khác nhau của $N$ làm cho giá trị $k = 8$ có xác suất lớn hơn hoặc nhỏ hơn. Phỏng đoán $\hat N = \frac{nM}{k}$ là nghiệm của phương trình $E_N K = k$. @fig:pest-capture biểu diễn cả hai mặt của bài toán: phân phối của $K$ với một giá trị của $N$, và xác suất của giá trị quan sát được $k = 8$ với mỗi $N$.

::: figure fig:pest-capture {fig=p2-pest-capture width=1}
Mô hình bắt thả với $M = 50$ con cá được gắn thẻ và lần bắt thứ hai $n = 40$ con. (a) Phân phối siêu bội của số $K$ con cá mang thẻ trong lần bắt khi $N = 250$, với kỳ vọng 8. (b) Xác suất $P_N(K = 8)$ của số đếm quan sát được như một hàm của $N$. Nó lớn nhất tại $N = 249$ và $N = 250$, hai giá trị này bằng nhau, và nó giảm chậm khi $N$ lớn.
:::

## Mô hình và tham số

Bài toán con cá có hình dạng của mọi bài toán trong cuốn sách này. Dữ liệu là một giá trị của một đối tượng ngẫu nhiên. Phân phối của đối tượng đó chưa biết, nhưng ta giả định rằng nó thuộc về một họ đã biết.

::: definition def:pest-model (Mô hình thống kê)
Cho $X$ là một đối tượng ngẫu nhiên nhận giá trị trong một tập $\mathcal{X}$, gọi là không gian mẫu. Một **mô hình thống kê** cho $X$ là một họ $\{P_\theta : \theta \in \Theta\}$ các phân phối trên $\mathcal{X}$. Chỉ số $\theta$ là tham số, và tập $\Theta$ là không gian tham số. Mô hình là tham số khi $\Theta$ là một tập con của $\mathbb{R}^k$ với một $k$ nào đó. Ta giả định rằng $X$ có phân phối $P_\theta$ với một giá trị của $\theta$, gọi là giá trị thật, mà ta không biết.
:::

Ta viết $P_\theta(X \in B)$ cho một xác suất, và $E_\theta$ và $\operatorname{Var}_\theta$ cho kỳ vọng và phương sai, khi $X$ có phân phối $P_\theta$. Chỉ số dưới nhắc ta rằng mỗi số này là một hàm của $\theta$.

::: example ex:pest-models-list
Các mô hình sau quay lại nhiều lần trong chương.

1. Mô hình chuẩn. $X = (X_1, \dots, X_n)$, trong đó các $X_i$ độc lập với phân phối $\mathcal{N}(\mu, \sigma^2)$ (@def:normal-law). Tham số là $\theta = (\mu, \sigma^2)$, và $\Theta = \mathbb{R} \times (0, \infty)$.
2. Mô hình Bernoulli. Các $X_i$ độc lập với phân phối $\operatorname{Bernoulli}(p)$ (@def:bernoulli), và $\Theta = [0, 1]$. Đồng xu của Ana là mô hình này với $n = 10$.
3. Mô hình Poisson và mô hình mũ. Các $X_i$ độc lập với phân phối $\operatorname{Poisson}(\lambda)$ (@def:poisson), hoặc với phân phối mũ với tốc độ $\lambda$ (@def:exponential-law). Trong cả hai, $\Theta = (0, \infty)$.
4. Mô hình đều. Các $X_i$ độc lập và có phân phối đều trên $(0, \theta)$ (@def:uniform-law), và $\Theta = (0, \infty)$.
5. Mô hình số sê-ri. Một nhà máy đánh số các máy của mình $1, 2, \dots, N$. Ta thấy $n$ trong các số đó, được chọn ngẫu nhiên không hoàn lại. Tham số là $N$, và $\Theta = \{n, n + 1, \dots\}$.
6. Mô hình bắt thả. Dữ liệu là số đếm $K$, với phân phối siêu bội ở trên. $M$ và $n$ đã biết, và tham số là $N \ge \max(M, n)$.
:::

Trong bốn mô hình đầu tiên, dữ liệu là một [[iid-sample|mẫu độc lập cùng phân phối]] (@def:desc-iid-sample): các biến ngẫu nhiên độc lập $X_1, \dots, X_n$ có chung một phân phối. Trong ngôn ngữ xác suất, chúng độc lập và có cùng phân phối (@def:independent-random-variables). Phần lớn chương làm việc với những mẫu như vậy. Khi phân phối chung của một quan sát có một hàm mật độ hoặc một hàm khối xác suất $f(x; \theta)$, mẫu $X = (X_1, \dots, X_n)$ có hàm mật độ hoặc hàm khối xác suất đồng thời
$$ f(x_1, \dots, x_n; \theta) = \prod_{i=1}^n f(x_i; \theta) , $$
vì các quan sát độc lập. Trong mô hình số sê-ri và mô hình bắt thả, các quan sát không độc lập, vì mỗi con cá hay mỗi cái máy chỉ có thể xuất hiện một lần.

Thường thì ta muốn một số phụ thuộc vào $\theta$, chứ không phải chính $\theta$. Trong mô hình chuẩn, ta có thể muốn độ lệch chuẩn $\sigma$, hoặc xác suất $P_\theta(X_1 > 0) = \Phi(\mu/\sigma)$. Tổng quát, ta muốn $g(\theta)$ với một hàm $g$ đã biết. Hàm $g$ không nhất thiết là đơn ánh, và nó có thể bỏ quên một phần của $\theta$. Chẳng hạn $g(\mu, \sigma^2) = \mu$ bỏ quên $\sigma^2$.

## Mô hình khả định

Một mô hình có thể có hai giá trị tham số với cùng một phân phối. Khi đó dù có bao nhiêu dữ liệu cũng không thể phân biệt chúng.

::: definition def:pest-identifiable (Mô hình khả định)
Một mô hình $\{P_\theta : \theta \in \Theta\}$ là một **mô hình khả định** khi ánh xạ $\theta \mapsto P_\theta$ là đơn ánh: nếu $\theta \ne \theta'$ thì $P_\theta \ne P_{\theta'}$, nên có một biến cố $B$ với $P_\theta(X \in B) \ne P_{\theta'}(X \in B)$.
:::

Sáu mô hình của @ex:pest-models-list đều khả định. Với mô hình chuẩn, phân phối $\mathcal{N}(\mu, \sigma^2)$ có kỳ vọng $\mu$ và phương sai $\sigma^2$, nên hai cặp khác nhau cho hai phân phối với các mômen khác nhau. Với mô hình bắt thả, kỳ vọng $\frac{nM}{N}$ của $K$ thay đổi theo $N$.

::: example ex:pest-mixture-labels
Tom đo chiều dài của cá thuộc hai loài. Một tỉ lệ $\lambda$ số cá thuộc loài thứ nhất, với chiều dài $\mathcal{N}(\mu, 1)$, và phần còn lại có chiều dài $\mathcal{N}(\nu, 1)$. Một chiều dài có hàm mật độ
$$ f(x; \lambda, \mu, \nu) = \lambda \varphi(x - \mu) + (1 - \lambda) \varphi(x - \nu) , $$
trong đó $\varphi$ là hàm mật độ chuẩn tắc. Tham số $(\lambda, \mu, \nu)$ và tham số $(1 - \lambda, \nu, \mu)$ cho cùng một hàm mật độ: ta chỉ đổi tên hai loài cho nhau. Vậy mô hình với $\Theta = (0, 1) \times \mathbb{R}^2$ không khả định. Ta có thể sửa nó bằng một không gian tham số nhỏ hơn, chẳng hạn với điều kiện $\mu < \nu$. Với điều kiện này, mô hình khả định, nhưng chứng minh cần nhiều hơn kỳ vọng và phương sai. @sec:pest-moments gặp một lần khớp mô hình này từ rất sớm.
:::

Nếu $P_\theta = P_{\theta'}$, mỗi thống kê có cùng một phân phối dưới $\theta$ và dưới $\theta'$, nên không ước lượng nào có thể phân biệt chúng (@sec:pest-consistency).

## Trở lại mô hình bắt thả

Ta quay lại với những con cá. Với $N$ nào thì số đếm quan sát được $k$ có xác suất lớn nhất? So sánh các xác suất tại $N$ và $N - 1$. Các hệ số nhị thức cho
$$ \frac{P_N(K = k)}{P_{N-1}(K = k)} = \frac{\binom{N-M}{n-k}}{\binom{N-1-M}{n-k}} \cdot \frac{\binom{N-1}{n}}{\binom{N}{n}} = \frac{(N - M)(N - n)}{N (N - M - n + k)} . $$
Tỉ số này không nhỏ hơn 1 khi và chỉ khi $(N - M)(N - n) \ge N(N - M - n + k)$. Khai triển hai vế. Các số hạng $N^2$, $-NM$ và $-Nn$ triệt tiêu, và điều kiện trở thành $Mn \ge Nk$, tức là $N \le \frac{nM}{k}$. Vậy xác suất tăng khi $N \le \frac{nM}{k}$ và giảm sau đó. Giá trị lớn nhất của nó đạt tại phần nguyên của $\frac{nM}{k}$. Khi $\frac{nM}{k}$ là một số nguyên, tỉ số bằng đúng 1 tại đó, và hai giá trị $N = \frac{nM}{k} - 1$ và $N = \frac{nM}{k}$ bằng nhau. Với các số của Minh, $\frac{nM}{k} = 250$, và @fig:pest-capture (b) cho thấy hai giá trị bằng nhau tại 249 và 250.

Vậy hai ý tưởng khác nhau, “khớp kỳ vọng” và “làm cho dữ liệu có xác suất lớn nhất”, cho cùng một câu trả lời ở đây. Chương 4 nghiên cứu ý tưởng thứ hai một cách tổng quát. Chương này hỏi một câu hỏi khác: một khi ta có một quy tắc như $\hat N = \frac{nM}{K}$, nó tốt đến mức nào?

::: pitfall pit:pest-model-assumption (Mô hình có thể sai)
Mọi kết quả về một ước lượng đều đúng dưới mô hình. Trong bài toán con cá, cá được gắn thẻ có thể học cách tránh lưới, cá có thể chết hoặc được sinh ra giữa hai lần bắt, hoặc lần bắt thứ hai có thể chỉ đến từ một vịnh. Khi đó $K$ không có phân phối siêu bội, và $\frac{nM}{K}$ có thể ở xa $N$ ngay cả với những lần bắt lớn. Không công thức nào trong chương này phát hiện được những lỗi này. Hãy kiểm tra mô hình bằng hiểu biết về bài toán và, khi có thể, bằng dữ liệu.
:::

Một mô hình cũng có thể quá lớn: nếu mỗi quan sát trong $n$ quan sát có kỳ vọng riêng của nó, dữ liệu khớp hoàn hảo và không nói gì cả.

::: check chk:pest-models
1. Viết một mô hình thống kê cho số lần ngửa trong 20 lần tung một đồng xu. $\mathcal{X}$, $\theta$ và $\Theta$ là gì?
2. Mô hình $\{\mathcal{N}(\theta^2, 1) : \theta \in \mathbb{R}\}$ có khả định không? Còn với $\theta \in [0, \infty)$ thì sao?
3. Trong mô hình bắt thả với $M = 30$, $n = 20$ và $k = 7$, tìm giá trị của $N$ làm cho $k$ có xác suất lớn nhất.
:::
