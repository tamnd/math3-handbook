---
title: Phương pháp mômen
source: content/P2-statistics/03-point-estimation/04-pest-moments.md
source_hash: "35827679"
translator: agent
reviewed_by: ""
---

Các ước lượng cho tới giờ đến từ những phỏng đoán tốt. Bây giờ ta muốn một công thức dùng được trong mọi mô hình có ít tham số. Công thức tổng quát lâu đời nhất là khớp các mômen. Một mô hình có $k$ tham số dự đoán $k$ mômen đầu tiên của dữ liệu như các hàm của các tham số. Mẫu cho $k$ mômen mẫu đầu tiên. Cho hai danh sách bằng nhau, và giải ra các tham số.

Karl Pearson đưa ra phương pháp này năm 1894 [@pearson1894]. Ông có các số đo của những con cua từ vịnh Naples, và ông nghĩ rằng chúng đến từ hai quần thể. Vì vậy ông khớp một hỗn hợp của hai phân phối chuẩn, như trong @ex:pest-mixture-labels nhưng với hai phương sai chưa biết. Mô hình đó có năm tham số. Pearson khớp năm mômen đầu tiên và đưa các phương trình về một phương trình đa thức bậc 9. Hai nghiệm của nó có ý nghĩa, và ông chọn giữa chúng bằng mômen thứ sáu [@amendola2016]. Ngày nay cùng ý tưởng đó cho các giá trị ước lượng nhanh trong nhiều mô hình, và các giá trị khởi đầu cho những phương pháp tốt hơn.

## Phương pháp

Cho $X_1, \dots, X_n$ là một mẫu từ một mô hình với $\theta \in \Theta \subseteq \mathbb{R}^k$, và giả sử $E_\theta |X_1|^k < \infty$. Viết
$$ \mu_j(\theta) = E_\theta X_1^j \quad \text{và} \quad \hat m_j = \frac1n \sum_{i=1}^n X_i^j , \qquad j = 1, \dots, k , $$
cho các mômen của mô hình và các mômen mẫu. Ánh xạ $\mu(\theta) = (\mu_1(\theta), \dots, \mu_k(\theta))$ là ánh xạ mômen của mô hình.

::: definition def:pest-method-of-moments (Phương pháp mômen)
Giả sử ánh xạ mômen $\mu$ là đơn ánh trên $\Theta$, với ảnh $U \subseteq \mathbb{R}^k$. Khi vectơ $\hat m = (\hat m_1, \dots, \hat m_k)$ nằm trong $U$, ước lượng theo **phương pháp mômen** là phần tử duy nhất $\hat\theta \in \Theta$ với $\mu(\hat\theta) = \hat m$, tức là $\hat\theta = \mu^{-1}(\hat m)$. Khi $\hat m$ nằm ngoài $U$, ước lượng nhận một giá trị cố định nào đó trong $\Theta$.
:::

Ta cũng có thể khớp kỳ vọng và các mômen trung tâm, chẳng hạn phương sai, thay cho $\mu_2, \dots, \mu_k$. Chúng mang cùng một thông tin, vì $E X^2 = \operatorname{Var} X + (E X)^2$ và tương tự, và các câu trả lời trùng nhau. Phương sai mẫu khớp với $\operatorname{Var}_\theta X$ khi đó là $\hat\sigma_n^2 = \hat m_2 - \hat m_1^2$, với số chia $n$.

::: example ex:pest-moments-simple
1. Mô hình mũ. $E_\lambda X = \frac1\lambda$ (@prop:cl-exponential-moments), nên $\frac{1}{\hat\lambda} = \bar X_n$ và $\hat\lambda = \frac{1}{\bar X_n}$.
2. Mô hình chuẩn. Khớp kỳ vọng và phương sai cho $\hat\mu = \bar X_n$ và $\hat\sigma^2 = \hat\sigma_n^2$. Phương pháp cho số chia bị chệch $n$, vốn dĩ cũng là số chia mà @prop:pest-s2-mse ưu tiên.
3. Mô hình đều trên $(0, \theta)$. $E_\theta X = \frac\theta2$, nên $\hat\theta = 2\bar X_n$. Sai số bình phương trung bình của nó là $\frac{\theta^2}{3n}$ (@prop:pest-uniform-max), lớn hơn nhiều so với sai số $\frac{\theta^2}{n(n+2)}$ của $\frac{n+1}{n} M_n$.
4. Mô hình số sê-ri. Kỳ vọng của một số là $\frac{N+1}{2}$, nên $\hat N = 2\bar X - 1$, ước lượng thứ hai của @sec:pest-estimators.
:::

::: example ex:pest-gamma-moments
Kenji mô hình hóa lượng mưa hằng ngày vào những ngày mưa ở thị trấn của mình, tính bằng milimét, bằng phân phối gamma với hình dạng $\alpha$ và tốc độ $\beta$ (@def:gamma-law). Theo @thm:gamma-mean-variance,
$$ E X = \frac{\alpha}{\beta} , \qquad \operatorname{Var} X = \frac{\alpha}{\beta^2} . $$
Chia phương trình thứ nhất cho phương trình thứ hai để được $\beta = \frac{E X}{\operatorname{Var} X}$, rồi $\alpha = \beta \, E X = \frac{(E X)^2}{\operatorname{Var} X}$. Vậy phương pháp mômen cho
$$ \hat\alpha = \frac{\bar X_n^2}{\hat\sigma_n^2} , \qquad \hat\beta = \frac{\bar X_n}{\hat\sigma_n^2} . $$
Nếu 60 ngày mưa có trung bình 2.4 mm và $\hat\sigma_n^2 = 1.8$ thì $\hat\alpha = \frac{5.76}{1.8} = 3.2$ và $\hat\beta = \frac{2.4}{1.8} \approx 1.33$ trên mỗi milimét. @fig:pest-moments biểu diễn ánh xạ từ $(\alpha, \beta)$ tới kỳ vọng và phương sai, và ánh xạ ngược của nó, mà phương pháp dùng.
:::

::: figure fig:pest-moments {fig=p2-pest-moments width=1}
Ánh xạ mômen của mô hình gamma. (a) Một lưới các đường có hình dạng $\alpha$ không đổi và tốc độ $\beta$ không đổi trong mặt phẳng tham số. (b) Ảnh của nó trong mặt phẳng của kỳ vọng $m = \alpha/\beta$ và phương sai $v = \alpha/\beta^2$: một đường có $\alpha$ không đổi đi tới parabol $v = m^2/\alpha$, và một đường có $\beta$ không đổi đi tới đường thẳng $v = m/\beta$. Điểm được đánh dấu $(2, 1)$ đi tới $(2, 2)$. Phương pháp mômen đọc lưới theo chiều ngược lại, từ $(m, v)$ tới $(\alpha, \beta) = (m^2/v, m/v)$.
:::

## Tính vững của phương pháp

Phương pháp mômen vững dưới những điều kiện nhẹ. Các mômen mẫu hội tụ theo luật số lớn, và ánh xạ ngược của ánh xạ mômen truyền sự hội tụ đi tiếp.

::: theorem thm:pest-moments-consistent (Phương pháp mômen là vững)
Giả sử $E_\theta |X_1|^k < \infty$ với mọi $\theta$, ánh xạ mômen $\mu$ là một đơn ánh từ $\Theta$ lên một tập mở $U \subseteq \mathbb{R}^k$, và ánh xạ ngược $\mu^{-1} : U \to \Theta$ của nó liên tục. Khi đó ước lượng theo phương pháp mômen $\hat\theta_n$ vững mạnh cho $\theta$.
:::

::: proof
Cố định $\theta \in \Theta$, và cho $\hat m^{(n)}$ là vectơ của $k$ mômen mẫu đầu tiên của $X_1, \dots, X_n$. Vì $E_\theta |X_1|^j < \infty$ với $j \le k$, luật mạnh (@thm:strong-law) cho $\hat m_j^{(n)} \to \mu_j(\theta)$ hầu chắc chắn với mỗi $j$. Vậy có một biến cố $A$ với $P_\theta(A) = 1$ mà trên đó $\hat m^{(n)} \to \mu(\theta)$.

Cố định một kết cục trong $A$. Điểm $\mu(\theta)$ nằm trong tập mở $U$, nên có một hình cầu quanh nó nằm trong $U$, và $\hat m^{(n)}$ nằm trong hình cầu này với mọi $n$ đủ lớn. Với những $n$ này, ước lượng là $\hat\theta_n = \mu^{-1}(\hat m^{(n)})$, theo @def:pest-method-of-moments. Vì $\mu^{-1}$ liên tục tại $\mu(\theta)$, ta được $\hat\theta_n \to \mu^{-1}(\mu(\theta)) = \theta$, như trong chứng minh của @lem:pest-continuous-map. Điều này đúng trên $A$, nên $\hat\theta_n \to \theta$ hầu chắc chắn.
:::

Với mô hình gamma, ánh xạ mômen theo kỳ vọng và phương sai là $(\alpha, \beta) \mapsto (\frac\alpha\beta, \frac{\alpha}{\beta^2})$, từ $(0, \infty)^2$ lên $(0, \infty)^2$, với ánh xạ ngược liên tục $(m, v) \mapsto (\frac{m^2}{v}, \frac mv)$. Theo các mômen gốc, ảnh là tập mở $U = \{(m_1, m_2) : m_1 > 0, \ m_2 > m_1^2\}$. Vậy $\hat\alpha$ và $\hat\beta$ vững mạnh. Một mẫu từ một phân phối liên tục rơi ra ngoài $U$ chỉ khi mọi $X_i$ bằng nhau, điều này có xác suất 0.

Định lý không nói gì về độ lớn của sai số. Trong mô hình đều, cả $2\bar X_n$ và $\frac{n+1}{n} M_n$ đều vững, nhưng cái thứ nhất có sai số cỡ $\frac{1}{\sqrt n}$ và cái thứ hai cỡ $\frac1n$. Phương pháp chỉ dùng dữ liệu qua các mômen mẫu, và nó lãng phí thông tin trong giá trị lớn nhất (@sec:pest-sufficiency).

::: pitfall pit:pest-moments-outside (Một giá trị ước lượng theo mômen có thể mâu thuẫn với dữ liệu)
Trong mô hình đều trên $(0, \theta)$, Ana quan sát được 0.2, 0.3 và 2.0. Phương pháp mômen cho $\hat\theta = 2\bar X_3 = 2 \cdot \frac{2.5}{3} \approx 1.67$. Nhưng một quan sát là 2.0, nên chắc chắn $\theta \ge 2$. Giá trị ước lượng là không thể dưới mô hình. Phương pháp khớp các trung bình và bỏ qua giá của phân phối. Tương tự, các giá trị ước lượng theo mômen của một phương sai có thể ra âm trong những mô hình mà một phương sai là hiệu của các mômen. Luôn kiểm tra rằng một giá trị ước lượng là một giá trị có thể của tham số, và phù hợp với dữ liệu.
:::

Phương pháp cũng cần ánh xạ mômen là đơn ánh. Với hỗn hợp của Tom với $\Theta = (0, 1) \times \mathbb{R}^2$, ánh xạ không là đơn ánh, vì các nhãn có thể đổi chỗ cho nhau. Hỗn hợp của Pearson gặp một vấn đề tương tự: phương trình của ông có nhiều hơn một nghiệm chấp nhận được, và ông cần thêm một mômen để chọn.

::: check chk:pest-moments
1. Tìm ước lượng theo phương pháp mômen của $p$ trong mô hình hình học $P_p(X = k) = (1 - p)^{k-1} p$, $k = 1, 2, \dots$, trong đó $E_p X = \frac1p$.
2. Trong mô hình beta với $\beta = 1$, hàm mật độ là $\alpha x^{\alpha - 1}$ trên $(0, 1)$ và $E X = \frac{\alpha}{\alpha + 1}$. Tìm $\hat\alpha$.
3. Dữ liệu mưa có trung bình 3 mm và $\hat\sigma_n^2 = 4.5$. Tìm các giá trị ước lượng gamma $\hat\alpha$ và $\hat\beta$.
:::
