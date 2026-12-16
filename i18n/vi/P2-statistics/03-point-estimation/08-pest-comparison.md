---
title: So sánh các ước lượng
source: content/P2-statistics/03-point-estimation/08-pest-comparison.md
source_hash: "a0207af6"
translator: agent
reviewed_by: ""
---

Phần mở đầu chương đã cho thấy ba ước lượng của $p$ của một đồng xu có các đường sai số cắt nhau. Đây là tình huống bình thường, không phải một sự tình cờ. Sau đây là một ví dụ thứ hai. Cho $\bar X$ là trung bình của một mẫu chuẩn với $\operatorname{Var} \bar X = 1$, để $\bar X \sim \mathcal{N}(\theta, 1)$, và cho $0 < c < 1$. Ước lượng co $c\bar X$ kéo trung bình về phía 0. Nó có độ chệch $(c - 1)\theta$ và phương sai $c^2$, nên
$$ \operatorname{MSE}_{c\bar X}(\theta) = c^2 + (1 - c)^2 \theta^2 . $$
Tại $\theta = 0$ giá trị này là $c^2 < 1$, tốt hơn $\bar X$. Với $|\theta|$ lớn nó tăng không giới hạn. Đường cong cắt đường nằm ngang ở mức 1 khi $(1 - c)^2\theta^2 = 1 - c^2$, tức là tại $|\theta| = \sqrt{\frac{1 + c}{1 - c}}$: tại $|\theta| = 3$ với $c = 0.8$, và tại $|\theta| = \sqrt3 \approx 1.73$ với $c = 0.5$. @fig:pest-mse-crossing biểu diễn ba đường cong.

::: figure fig:pest-mse-crossing {fig=p2-pest-mse-crossing width=0.75}
Sai số bình phương trung bình của $\bar X$, $0.8 \bar X$ và $0.5 \bar X$ như những ước lượng của một trung bình chuẩn $\theta$, khi $\operatorname{Var} \bar X = 1$. Mỗi ước lượng co thắng $\bar X$ gần $\theta = 0$ và thua khi $|\theta|$ lớn. Đường cong của $0.8\bar X$ gặp đường nằm ngang tại $\theta = \pm 3$.
:::

## Không có ước lượng nào tốt nhất ở mọi nơi

Liệu có ước lượng $T^*$ nào có sai số bình phương trung bình nhỏ nhất tại mọi $\theta$ cùng một lúc không? So sánh nó với ước lượng hằng $T = \theta_0$, có sai số 0 tại $\theta_0$. Khi đó $\operatorname{MSE}_{T^*}(\theta_0) = 0$, nên $T^* = \theta_0$ với xác suất 1 dưới $P_{\theta_0}$. Trong mô hình chuẩn, mọi $P_\theta$ gán xác suất 0 cho cùng những tập hợp, vì mọi hàm mật độ đều dương ở mọi nơi. Vậy $T^* = \theta_0$ với xác suất 1 dưới mọi $P_\theta$. Cùng lập luận đó với một giá trị khác $\theta_1 \ne \theta_0$ cho $T^* = \theta_1$, mâu thuẫn. Vậy trong mô hình này không có ước lượng nào tốt nhất tại mọi $\theta$.

Có ba lối thoát, và mỗi lối dẫn tới một phần của thống kê.

1. Thu hẹp lớp các ước lượng. Trong số các ước lượng không chệch, thường có một ước lượng tốt nhất, như @thm:pest-lehmann-scheffe đã chỉ ra. Hằng số $\theta_0$ bị loại, vì nó chệch.
2. So sánh các trường hợp xấu nhất. Một ước lượng là minimax khi sai số bình phương trung bình lớn nhất của nó trên $\Theta$ nhỏ nhất có thể. Ước lượng thứ ba của phần mở đầu, $\frac{X + \sqrt n / 2}{n + \sqrt n}$, có sai số hằng $\frac{1}{4(\sqrt n + 1)^2} \approx 0.0144$ với $n = 10$, dưới sai số lớn nhất $\frac{1}{4n} = 0.025$ của $\frac Xn$. Thực ra nó là minimax, và P7 cho các công cụ để chứng minh.
3. So sánh các giá trị trung bình. Gán cho mỗi $\theta$ một trọng số và cực tiểu hóa trung bình có trọng số của $\operatorname{MSE}(\theta)$. Điều này dẫn tới các ước lượng Bayes, mà Chương 7 gặp với các phân phối tiên nghiệm liên hợp, và P7 xét tổng quát.

Cũng có một phép so sánh yếu hơn không cần lựa chọn nào. Một ước lượng $T$ là không chấp nhận được khi một ước lượng khác $T'$ có $\operatorname{MSE}_{T'}(\theta) \le \operatorname{MSE}_T(\theta)$ với mọi $\theta$, với bất đẳng thức chặt tại một $\theta$ nào đó. Không có lý do gì để dùng một ước lượng không chấp nhận được. Theo @prop:pest-s2-mse, $S_n^2$ không chấp nhận được cho một phương sai chuẩn dưới sai số bình phương trung bình, vì $\hat\sigma_n^2$ tốt hơn tại mọi $\sigma^2$.

## Hiệu quả tương đối

Khi hai ước lượng vững đều có sai số cỡ $\frac{1}{\sqrt n}$, ta so sánh phương sai của chúng với $n$ lớn. Giả sử $\operatorname{Var}_\theta T_{1,n} \approx \frac{v_1(\theta)}{n}$ và $\operatorname{Var}_\theta T_{2,n} \approx \frac{v_2(\theta)}{n}$, với độ chệch nhỏ. Hiệu quả tương đối của $T_2$ so với $T_1$ là
$$ e(T_2, T_1) = \frac{v_1(\theta)}{v_2(\theta)} . $$
Nó có một ý nghĩa trực tiếp. $T_1$ với $n$ quan sát có phương sai xấp xỉ bằng $T_2$ với $\frac{v_2}{v_1} n$ quan sát. Nếu $e = 0.5$ thì $T_2$ cần gấp đôi lượng dữ liệu so với $T_1$ để có cùng độ chính xác.

Trường hợp kinh điển là trung bình so với trung vị cho một phân phối đối xứng quanh $\theta$. Cả hai đều ước lượng tâm $\theta$. Trung bình có phương sai $\frac{\sigma^2}{n}$. [[median|Trung vị]] cần một định lý giới hạn. Ta dùng sự hội tụ theo phân phối của P1 (@def:convergence-in-distribution).

::: proposition prop:pest-median-efficiency (Trung vị so với trung bình)
Cho $X_1, X_2, \dots$ độc lập với hàm phân phối $F(x - \theta)$, trong đó $F$ có một hàm mật độ $f$ liên tục và dương tại 0, và $F(0) = \frac12$. Cho $\operatorname{Med}_n$ là trung vị mẫu với $n$ lẻ. Khi đó
$$ \sqrt n (\operatorname{Med}_n - \theta) \to \mathcal{N}\Big( 0, \frac{1}{4 f(0)^2} \Big) \quad \text{theo phân phối.} $$
Nếu phân phối còn có phương sai $\sigma^2$ thì hiệu quả tương đối của trung vị so với trung bình là $4 f(0)^2 \sigma^2$. Nó bằng $\frac2\pi \approx 0.64$ với phân phối chuẩn và 2 với phân phối Laplace có hàm mật độ $\frac{1}{2b} e^{-|x|/b}$.
:::

::: proof
Ta có thể lấy $\theta = 0$. Cho $n = 2m + 1$ và cố định $x$. Trung vị không vượt quá $\frac{x}{\sqrt n}$ đúng khi có ít nhất $m + 1$ quan sát không vượt quá $\frac{x}{\sqrt n}$. Số $B_n$ những quan sát như vậy có phân phối $\operatorname{Bin}(n, p_n)$ với $p_n = F(\frac{x}{\sqrt n})$, nên
$$ P\big( \sqrt n \operatorname{Med}_n \le x \big) = P(B_n \ge m + 1) = 1 - P(B_n \le m) . $$
Vì $f$ liên tục tại 0, $p_n = \frac12 + \frac{x}{\sqrt n}\big( f(0) + \varepsilon_n \big)$ với $\varepsilon_n \to 0$. Chuẩn hóa $B_n$ bằng trung bình $np_n$ và độ lệch chuẩn $s_n = \sqrt{n p_n (1 - p_n)}$ của nó, và đặt
$$ z_n = \frac{m - np_n}{s_n} = \frac{-\frac12 - x\sqrt n \, (f(0) + \varepsilon_n)}{s_n} , $$
để $P(B_n \le m)$ là xác suất để tổng đã chuẩn hóa không vượt quá $z_n$.

Vì $\frac{s_n}{\sqrt n} \to \frac12$, ta được $z_n \to -2 f(0) x$. Cận Berry-Esseen (@prop:berry-esseen) áp dụng cho $n$ số hạng Bernoulli của $B_n$ với mỗi $n$. Tỉ số $\frac{\rho}{\sigma^3} = \frac{p_n^2 + (1 - p_n)^2}{\sqrt{p_n(1 - p_n)}}$ của chúng nằm dưới 3 với $n$ lớn, vì $p_n \to \frac12$. Vậy
$$ \big| P(B_n \le m) - \Phi(z_n) \big| \le \frac{0.4748 \cdot 3}{\sqrt n} \to 0 . $$
Do đó $P(\sqrt n \operatorname{Med}_n \le x) \to 1 - \Phi(-2f(0)x) = \Phi(2 f(0) x)$, giá trị tại $x$ của hàm phân phối của $\mathcal{N}(0, \frac{1}{4f(0)^2})$.

Tỉ số của các phương sai $\frac{\sigma^2}{n}$ và $\frac{1}{4 f(0)^2 n}$ là $4 f(0)^2 \sigma^2$. Với $\mathcal{N}(0, \sigma^2)$, $f(0) = \frac{1}{\sqrt{2\pi}\sigma}$ và hiệu quả là $\frac{4\sigma^2}{2\pi\sigma^2} = \frac2\pi$. Với phân phối Laplace, $f(0) = \frac{1}{2b}$ và $\sigma^2 = 2b^2$, nên hiệu quả là $4 \cdot \frac{1}{4b^2} \cdot 2b^2 = 2$.
:::

Với phân phối chuẩn, trung vị cần khoảng $\frac{\pi}{2} \approx 1.57$ lần số quan sát so với trung bình. Với phân phối Laplace, có đuôi nặng hơn, nó chỉ cần một nửa. @fig:pest-mean-median biểu diễn hiệu quả với các phân phối $t$ Student với $\nu$ bậc tự do, mà Chương 2 định nghĩa. Với $\nu = 3$ trung vị tốt hơn, với hiệu quả khoảng 1.62. Hai ước lượng tốt như nhau ở giữa $\nu = 4$ và $\nu = 5$. Với phân phối Cauchy, phân phối $t$ với $\nu = 1$, trung bình hoàn toàn không có phương sai: $\bar X_n$ có cùng phân phối Cauchy như một quan sát, và nó không vững, trong khi trung vị thì vững.

::: figure fig:pest-mean-median {fig=p2-pest-mean-median width=0.75}
Hiệu quả tương đối $4 f(0)^2 \sigma^2$ của trung vị so với trung bình với các phân phối $t$ Student với $\nu = 3, \dots, 30$ bậc tự do. Phía trên đường ở mức 1 trung vị tốt hơn. Các chấm giảm từ khoảng 1.62 tại $\nu = 3$ về phía giá trị chuẩn $\frac2\pi \approx 0.64$ (nét đứt).
:::

## Hiệu quả hay bền vững

Trung bình là ước lượng không chệch tốt nhất của tâm một phân phối chuẩn (@ex:pest-umvu-cases). Trung vị chỉ dùng thứ tự của các quan sát. Nó mất khoảng một phần ba thông tin với phân phối chuẩn, nhưng nó bền vững. Một giá trị bất thường có thể đẩy trung bình đi xa tùy ý, nhưng nó chỉ đẩy trung vị tới nhiều nhất một quan sát kế bên. Khi đuôi nặng, hoặc một vài giá trị có thể sai, trung vị thắng. [[trimmed-mean|Trung bình cắt tỉa]] của Chương 1 (@def:desc-trimmed-mean) nằm giữa hai ước lượng này.

Lựa chọn phụ thuộc vào điều ta tin về dữ liệu, và đó lại là câu hỏi về mô hình (@pit:pest-model-assumption). Khi mô hình còn đáng ngờ, ta muốn những ước lượng giữ hiệu quả cao trên cả một dải mô hình và không thất bại nặng trong mô hình nào. P7 và các chương sau của P2 quay lại ý tưởng này.

::: pitfall pit:pest-efficiency-asymptotic (Hiệu quả tương đối là một số đo cho mẫu lớn)
Hiệu quả $\frac2\pi$ là một giới hạn khi $n \to \infty$. Với các mẫu nhỏ, tỉ số chính xác của các phương sai khác đi. Với các mẫu chuẩn cỡ 3, trung vị có phương sai $0.449\,\sigma^2$ và trung bình có $0.333\,\sigma^2$, nên tỉ số là $0.74$, không phải $0.64$. Với cỡ 11 tỉ số là $0.66$. Với các mẫu nhỏ, hãy mô phỏng bằng `MonteCarlo` và ước lượng `Median` của gói Go.
:::

::: check chk:pest-comparison
1. Với $\bar X \sim \mathcal{N}(\theta, 1)$, tại những $\theta$ nào thì $0.9\bar X$ có sai số bình phương trung bình nhỏ hơn $\bar X$?
2. Trung vị của một mẫu gồm 101 quan sát chuẩn có phương sai xấp xỉ bằng trung bình của bao nhiêu quan sát?
3. Tìm hiệu quả tương đối của trung vị so với trung bình với phân phối logistic có $F(x) = \frac{1}{1 + e^{-x}}$, có phương sai $\frac{\pi^2}{3}$.
:::
