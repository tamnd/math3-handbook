---
title: Tính vững
source: content/P2-statistics/04-maximum-likelihood/05-mle-consistency.md
source_hash: "d0bd552b"
translator: agent
reviewed_by: ""
---

Vì sao cực đại của hàm hợp lý lại nằm gần tham số thật? Hàm log hợp lý là tổng của $n$ số hạng độc lập. Chia cho $n$, nó hội tụ theo luật số lớn tới một trung bình phụ thuộc vào $\theta$. Mục này chứng minh rằng giới hạn đó lớn nhất tại giá trị thật $\theta_0$, và cực đại của $\ell_n$ đi theo cực đại của giới hạn. Công cụ là một số đo khoảng cách giữa hai phân phối.

## Độ phân kỳ Kullback-Leibler

::: definition def:mle-kl (Độ phân kỳ Kullback-Leibler)
Cho $f$ và $g$ là hai hàm mật độ, hoặc hai hàm khối xác suất, trên cùng một không gian. **Độ phân kỳ Kullback-Leibler** của $g$ so với $f$ là
$$ D(f \,\|\, g) = E_f \Big[ \ln \frac{f(X)}{g(X)} \Big] = \int f(x) \ln \frac{f(x)}{g(x)} \, dx , $$
trong đó $X$ có phân phối $f$, tích phân chạy trên tập mà $f > 0$, và $D(f \,\|\, g) = \infty$ khi $g = 0$ trên một tập có $f$-xác suất dương.
:::

::: lean def:mle-kl
:::

Độ phân kỳ không phải là một khoảng cách theo nghĩa hình học. Nói chung $D(f \,\|\, g) \neq D(g \,\|\, f)$, và nó không thỏa mãn bất đẳng thức tam giác. Solomon Kullback và Richard Leibler nghiên cứu nó năm 1951, trong một bài báo có tên “On information and sufficiency” [@kullback1951]. Tính chất đầu tiên của nó là tính chất ta cần.

::: theorem thm:mle-gibbs (Bất đẳng thức Gibbs)
Với hai hàm mật độ hoặc hai hàm khối xác suất bất kỳ $f$ và $g$, $D(f \,\|\, g) \ge 0$, với dấu bằng khi và chỉ khi $g = f$ hầu khắp nơi trên tập mà $f > 0$.
:::

::: proof
Nếu $D(f \,\|\, g) = \infty$ thì không có gì phải chứng minh. Ngược lại, $g > 0$ với $f$-xác suất 1, và $Y = \frac{g(X)}{f(X)}$ là một biến ngẫu nhiên dương với
$$ E_f Y = \int_{\{f > 0\}} f(x) \frac{g(x)}{f(x)} \, dx = \int_{\{f > 0\}} g(x) \, dx \le 1 . $$
Lôgarit là hàm lõm, nên bất đẳng thức Jensen (@thm:jensen) cho
$$ -D(f \,\|\, g) = E_f \ln Y \le \ln E_f Y \le \ln 1 = 0 . $$
Lôgarit lõm ngặt, nên bất đẳng thức thứ nhất là đẳng thức chỉ khi $Y$ là hằng số, $Y = c$ với xác suất 1. Bất đẳng thức thứ hai là đẳng thức chỉ khi $E_f Y = 1$, điều buộc $c = 1$. Vậy $D = 0$ kéo theo $g = f$ ở những nơi $f > 0$, trừ một tập có $f$-xác suất 0. Chiều ngược lại là hiển nhiên.
:::

::: lean thm:mle-gibbs
:::

::: example ex:mle-kl-exponential
Cho $f$ là hàm mật độ mũ với cường độ 1 và $g$ là hàm mật độ mũ với cường độ $\lambda$. Khi đó $\ln \frac{f(x)}{g(x)} = -x - \ln\lambda + \lambda x$, và với $E_f X = 1$,
$$ D(f \,\|\, g) = \lambda - 1 - \ln\lambda . $$
Giá trị này bằng 0 tại $\lambda = 1$ và dương ở những nơi khác, vì $\ln \lambda < \lambda - 1$ với $\lambda \neq 1$. Theo thứ tự ngược lại, $D(g \,\|\, f) = \frac1\lambda - 1 + \ln\lambda$, khác đi: tại $\lambda = 2$ hai giá trị là $0.31$ và $0.19$.
:::

## Vì sao hàm hợp lý chỉ về sự thật

Cho $X_1, X_2, \dots$ i.i.d. với hàm mật độ $f(\cdot\,; \theta_0)$, và đặt
$$ M(\theta) = E_{\theta_0} \ln f(X; \theta) . $$
Nếu $E_{\theta_0} |\ln f(X; \theta)| < \infty$ thì luật mạnh (@thm:strong-law) cho $\frac1n \ell_n(\theta) \to M(\theta)$ với xác suất 1, với mỗi $\theta$ cố định. Hiệu $M(\theta_0) - M(\theta)$ đúng bằng $D(f_{\theta_0} \,\|\, f_\theta)$, trong đó $f_\theta = f(\cdot\,; \theta)$. Theo @thm:mle-gibbs nó dương khi $f_\theta \neq f_{\theta_0}$, điều đúng với mọi $\theta \neq \theta_0$ khi mô hình [[identifiable-model|khả định]] (@def:pest-identifiable). Vậy giới hạn $M$ có cực đại duy nhất tại giá trị thật.

@fig:mle-kl minh họa điều này cho mô hình mũ. Với một mẫu, $\frac1n \ell_n(\lambda) = \ln\lambda - \lambda \bar x$, có đỉnh tại $\frac{1}{\bar x}$. Hai mẫu mô phỏng có $\bar x = 0.8355$ và $\bar x = 1.0377$, nên các đỉnh nằm tại $1.197$ và $0.964$. Khi $n$ tăng, đường cong ngẫu nhiên tiến tới $M$, và đỉnh của nó tiến tới đỉnh của $M$. Cực đại hóa hàm hợp lý, trong giới hạn, là cực tiểu hóa độ phân kỳ so với phân phối thật.

::: figure fig:mle-kl {fig=p2-mle-kl width=1}
Các mẫu mũ với cường độ thật 1. Đường liền là giới hạn $M(\lambda) = \ln\lambda - \lambda$, lớn nhất tại 1; độ giảm của nó so với đỉnh là độ phân kỳ $\lambda - 1 - \ln\lambda$. Các đường còn lại là $\frac1n \ell_n(\lambda)$ với các mẫu mô phỏng cỡ 10 và 100, có đỉnh tại $1.20$ và $0.96$.
:::

## Hai định lý về tính vững

Với một không gian tham số hữu hạn, lập luận rất ngắn.

::: proposition prop:mle-consistency-finite (Tính vững với một không gian tham số hữu hạn)
Cho $\Theta = \{\theta_0, \theta_1, \dots, \theta_k\}$ hữu hạn, cho mô hình khả định, và cho $E_{\theta_0} |\ln f(X; \theta_j)| < \infty$ với mỗi $j$. Khi đó, với xác suất 1 dưới $P_{\theta_0}$, MLE duy nhất và bằng $\theta_0$ với mọi $n$ đủ lớn.
:::

::: proof
Với mỗi $j \ge 1$, luật mạnh cho $\frac1n \big(\ell_n(\theta_j) - \ell_n(\theta_0)\big) \to M(\theta_j) - M(\theta_0) = -D(f_{\theta_0} \,\|\, f_{\theta_j})$ với xác suất 1. Giới hạn âm theo @thm:mle-gibbs và tính khả định. Vậy với mỗi $j$ có một số ngẫu nhiên $N_j$, hữu hạn với xác suất 1, với $\ell_n(\theta_j) < \ell_n(\theta_0)$ với mọi $n \ge N_j$. Với $n \ge \max_j N_j$, giá trị $\theta_0$ là cực đại duy nhất.
:::

::: lean prop:mle-consistency-finite
:::

Với một khoảng tham số, sự hội tụ tại mỗi $\theta$ cố định tự nó chưa đủ: các đường cong ngẫu nhiên có thể có một gai cao ở xa $\theta_0$. Tính lõm loại trừ điều này, và nó đúng trong nhiều mô hình, như các mô hình Bernoulli, Poisson và mũ, và mọi họ mũ theo tham số tự nhiên của nó (@prop:mle-expfam).

::: theorem thm:mle-consistency (Tính vững của MLE)
Cho $\Theta$ là một khoảng mở, cho mô hình khả định với $f(x; \theta) > 0$ với mọi $x$ và $\theta$, và cho $E_{\theta_0} |\ln f(X; \theta)| < \infty$ với mọi $\theta \in \Theta$. Giả sử $\theta \mapsto \ell_n(\theta)$ lõm với mọi mẫu. Cho $\hat\theta_n$ là một MLE khi có MLE, và là một điểm bất kỳ của $\Theta$ trong trường hợp ngược lại. Khi đó $\hat\theta_n \to \theta_0$ theo xác suất dưới $P_{\theta_0}$, nên MLE là một [[consistent-estimator|ước lượng vững]].
:::

::: proof
Cố định $\varepsilon > 0$ với $\theta_0 \pm \varepsilon \in \Theta$. Theo luật yếu (@thm:weak-law), $\frac1n \ell_n(\theta) \to M(\theta)$ theo xác suất tại ba điểm $\theta_0 - \varepsilon$, $\theta_0$ và $\theta_0 + \varepsilon$. Vì $M(\theta_0) > M(\theta_0 \pm \varepsilon)$, biến cố
$$ A_n = \{ \ell_n(\theta_0) > \ell_n(\theta_0 - \varepsilon) \text{ và } \ell_n(\theta_0) > \ell_n(\theta_0 + \varepsilon) \} $$
có $P_{\theta_0}(A_n) \to 1$. Trên $A_n$, lấy $\theta > \theta_0 + \varepsilon$ bất kỳ. Viết $\theta_0 + \varepsilon = t\theta_0 + (1 - t)\theta$ với $0 < t < 1$. Tính lõm cho $\ell_n(\theta_0 + \varepsilon) \ge t\,\ell_n(\theta_0) + (1-t)\,\ell_n(\theta)$. Nếu $\ell_n(\theta) \ge \ell_n(\theta_0 + \varepsilon)$ thì điều này sẽ cho $\ell_n(\theta_0 + \varepsilon) \ge \ell_n(\theta_0)$, sai trên $A_n$. Vậy $\ell_n(\theta) < \ell_n(\theta_0 + \varepsilon) < \ell_n(\theta_0)$. Điều tương tự đúng với $\theta < \theta_0 - \varepsilon$. Một hàm lõm trên một khoảng mở thì liên tục, nên $\ell_n$ có cực đại trên $[\theta_0 - \varepsilon, \theta_0 + \varepsilon]$. Cực đại đó nằm bên trong khoảng, nên nó là một cực đại địa phương, và với một hàm lõm thì nó là cực đại toàn cục. Do đó trên $A_n$ một MLE tồn tại và mọi MLE nằm trong $(\theta_0 - \varepsilon, \theta_0 + \varepsilon)$, và $P_{\theta_0}(|\hat\theta_n - \theta_0| < \varepsilon) \ge P_{\theta_0}(A_n) \to 1$.
:::

::: lean thm:mle-consistency
:::

Không có tính lõm, tính vững cần kiểm soát $\ell_n$ trên toàn bộ không gian tham số cùng một lúc. Abraham Wald chứng minh tính vững của MLE năm 1949 dưới những điều kiện tổng quát loại này [@wald1949]. Sách của Van der Vaart đưa ra các phiên bản tổng quát với chứng minh đầy đủ [@vandervaart1998].

::: pitfall pit:mle-consistency-model (Vững cho cái gì?)
Mọi kết quả này giả sử dữ liệu đến từ mô hình. Nếu không phải vậy, MLE vẫn hội tụ trong nhiều trường hợp, nhưng tới tham số $\theta^*$ cực tiểu hóa $D(f_{\text{thật}} \,\|\, f_\theta)$, phần tử của mô hình gần sự thật nhất theo nghĩa của độ phân kỳ. Khớp một phân phối mũ với dữ liệu từ một phân phối gamma có trung bình 2, và $\hat\lambda = \frac1{\bar X}$ hội tụ tới $\frac12$. Phân phối được khớp có trung bình đúng nhưng hình dạng sai, và các xác suất tính từ nó có thể lệch xa ở các đuôi.
:::

::: check chk:mle-consistency
1. Tính $D(f \,\|\, g)$ với $f = \operatorname{Bernoulli}(\frac12)$ và $g = \operatorname{Bernoulli}(\frac14)$, và theo thứ tự ngược lại.
2. Trong @prop:mle-consistency-finite, vì sao cần điều kiện khả định?
3. Hàm log hợp lý của một mẫu từ $\mathcal N(\mu, 1)$ có lõm theo $\mu$ không?
:::
