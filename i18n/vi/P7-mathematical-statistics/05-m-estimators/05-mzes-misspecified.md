---
title: "Khi mô hình sai"
source: content/P7-mathematical-statistics/05-m-estimators/05-mzes-misspecified.md
source_hash: "d14a1d83"
translator: agent
reviewed_by: ""
---

Phân phối của dữ liệu không nhất thiết thuộc mô hình. Khi đó, phương pháp hợp lý cực đại ước lượng đại lượng nào, và sai số chuẩn nào là đúng?

## Phân phối gần nhất của mô hình

Một họ $\{P_\theta : \theta \in \Theta\}$ là một **mô hình đặt sai** (misspecified model) đối với dữ liệu nếu phân phối thật $P$ không phải là phân phối nào trong các $P_\theta$. Cho $P$ có mật độ $p$, và giả sử $P \ln p$ hữu hạn. Khi đó $P \ln p_\theta = P \ln p - D(P \Vert P_\theta)$. Vậy đích của phương pháp hợp lý cực đại là phân phối của mô hình có [[relative-entropy|entropy tương đối]] nhỏ nhất tính từ phân phối thật. Nếu $\theta \mapsto P \ln p_\theta$ đạt giá trị lớn nhất tại đúng một điểm $\theta_0$, ta gọi điểm đó là **tham số giả đúng** (pseudo-true parameter). Sự tồn tại và tính duy nhất của nó là các giả thiết.

Các định lý ở trên không đòi hỏi mô hình đúng. Dưới các điều kiện của chúng, ước lượng hội tụ về $\theta_0$, và $\sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N(0, V^{-1} S V^{-1})$ với $V = - P \dot s_{\theta_0}$ và $S = P s_{\theta_0} s_{\theta_0}^{\mathsf T}$. Cả hai kỳ vọng đều lấy dưới $P$, và nói chung $V \ne S$. Các sai số chuẩn thông thường chỉ dùng $V^{-1}$ hoặc chỉ dùng $S^{-1}$, và chúng có thể quá nhỏ hoặc quá lớn. Halbert White đã nghiên cứu ước lượng sandwich cho hồi quy tuyến tính [@white1980].

::: proposition prop:mzes-sandwich-consistent (Một ước lượng vững của ma trận sandwich) {lean="none: Mathlib không có lý thuyết tiệm cận của ước lượng"}
Cho $\psi_\theta$ thỏa mãn các điều kiện cổ điển tại $\theta_0$, và giả sử $P \sup \{ \lvert \psi_\theta \rvert^2 : \lvert \theta - \theta_0 \rvert \le \delta \} < \infty$ với một $\delta > 0$ nào đó. Giả sử $\hat\theta_n \to \theta_0$ theo xác suất, và đặt
$$ \hat V = - P_n \dot\psi_{\hat\theta_n} , \qquad \hat S = P_n \psi_{\hat\theta_n} \psi_{\hat\theta_n}^{\mathsf T} . $$ {#eq:mzes-hats}
Khi đó $\hat V^{-1} \hat S \hat V^{-\mathsf T} \to V^{-1} S V^{-\mathsf T}$ theo xác suất.
:::

::: proof
Ta dùng @eq:mzes-local-lln hai lần. Với $f_\theta = \dot\psi_\theta$, ta được $\hat V \to V$. Chuẩn của $f_\theta = \psi_\theta \psi_\theta^{\mathsf T}$ là $\lvert \psi_\theta \rvert^2$, nên giả thiết thêm chính là cận mà ta cần, và $\hat S \to S$. Tích trên là một hàm liên tục của $\hat V$ và $\hat S$ ở gần $(V, S)$, vì $V$ khả nghịch.
:::

Gọi $\hat c_j$ là phần tử thứ $j$ trên đường chéo của ước lượng này, và giả sử giới hạn của nó dương. Khi đó khoảng $\hat\theta_{n,j} \pm 1.96 \sqrt{\hat c_j / n}$ chứa $\theta_{0,j}$ với xác suất tiến tới $0.95$, dù mô hình đúng hay sai.

::: example ex:mzes-gamma (Một mô hình mũ cho dữ liệu gamma)
Mô hình nói rằng $X$ có mật độ $\frac1\theta e^{-x/\theta}$ trên $(0, \infty)$. Thật ra, $X$ có phân phối gamma với tham số hình dạng $2$ và kỳ vọng $\theta_0$, nên phương sai của nó là $\theta_0^2/2$. Hàm điểm là $s_\theta(x) = (x - \theta)/\theta^2$, ước lượng là $\bar X$, và đích là $\theta_0$. Ở đây $V = \theta_0^{-2}$ và $S = \theta_0^{-4} \cdot \theta_0^2/2$, nên $V^{-1} S V^{-1} = \theta_0^2/2$. Mô hình khẳng định phương sai là $V^{-1} = \theta_0^2$, gấp đôi giá trị đúng. Vậy khoảng thông thường quá dài. Trong giới hạn, khoảng này chứa $\theta_0$ với xác suất $2 \Phi(1.96 \sqrt 2) - 1 = 0.994$. @fig:mzes-wrong-model cho thấy phân phối gần nhất khi $\theta_0 = 1$.
:::

::: figure fig:mzes-wrong-model {fig=p7-mzes-wrong-model width=0.95 panels=2}
Phân phối mũ gần nhất. (a) Mật độ của phân phối gamma với tham số hình dạng $2$ và kỳ vọng $1$ (nét liền), và mật độ của phân phối mũ với kỳ vọng $1$ (nét đứt). (b) Entropy tương đối $D(P \Vert P_\theta)$ từ phân phối gamma này đến phân phối mũ có kỳ vọng $\theta$. Giá trị nhỏ nhất của nó là $0.116$, tại $\theta = 1$.
:::

## Chỉ cần kỳ vọng đúng

Trong một mô hình tuyến tính tổng quát, phân phối của đáp ứng $y$ khi biết một vectơ $x \in \mathbb{R}^k$ thuộc một họ mũ với $\eta = x^{\mathsf T} \beta$ và $T(y) = y$. Kỳ vọng của phân phối này là $A'(\eta)$ và phương sai là $A''(\eta)$ (@thm:smod-cumulants). Hàm điểm là
$$ \psi_\beta(x, y) = \big( y - A'(x^{\mathsf T} \beta) \big) \, x . $$ {#eq:mzes-glm}
Bây giờ hãy quên họ mũ đi và chỉ giữ lại phương trình. Cho các cặp $(x_i, y_i)$ độc lập và có cùng một phân phối, và chỉ giả sử rằng kỳ vọng có điều kiện là đúng: $E(y \mid x) = A'(x^{\mathsf T} \beta_0)$. Khi đó $P \psi_{\beta_0} = 0$. Dưới các điều kiện cổ điển, các không điểm ở gần $\beta_0$ có phân phối giới hạn chuẩn với ma trận sandwich của $V = E \, A''(x^{\mathsf T} \beta_0) \, x x^{\mathsf T}$ và $S = E \operatorname{Var}(y \mid x) \, x x^{\mathsf T}$. Hai ma trận này bằng nhau nếu phương sai của mô hình cũng đúng. Với hồi quy Poisson, $A(\eta) = e^\eta$, nên mô hình khẳng định rằng phương sai bằng kỳ vọng. Các số đếm thường phân tán nhiều hơn thế. Ước lượng vẫn vững, nhưng sai số chuẩn thông thường quá nhỏ.

::: example ex:mzes-breaks (Số lần đứt của sợi dọc)
Người ta đếm số lần đứt sợi dọc trên $18$ máy dệt có lực căng thấp và $18$ máy dệt có lực căng cao [@tippett1950]. Các trung bình là $36.39$ và $21.67$, còn các phương sai $270.5$ và $69.8$ lớn hơn các trung bình này rất nhiều. Đặt $x = (1, z)$ với $z = 0$ cho lực căng thấp và $z = 1$ cho lực căng cao. Hệ số thứ hai của hồi quy Poisson là $\hat\beta_2 = \ln \frac{21.67}{36.39} = -0.518$. Sai số chuẩn thông thường là $0.064$, còn công thức sandwich cho $0.136$. Với sai số chuẩn sandwich, khoảng cho tỉ số của hai kỳ vọng là $e^{-0.518 \pm 1.96 \cdot 0.136}$, xấp xỉ $(0.456, 0.777)$. Mỗi nhóm gồm hai loại len, mỗi loại $9$ máy dệt, nhưng ở đây ta bỏ qua sự khác nhau này. Lực căng được chọn trước chứ không ngẫu nhiên, nhưng ma trận sandwich vẫn như vậy.
:::

Nếu dữ liệu chia thành các nhóm, chẳng hạn nhiều lần khám của cùng một bệnh nhân, thì một nhóm là một quan sát. Gọi $n$ là số nhóm, và gọi $\psi_\beta$ là tổng của @eq:mzes-glm trên các phần tử của nhóm. Nếu kỳ vọng của mỗi phần tử đúng thì vẫn có $P \psi_{\beta_0} = 0$. Ma trận $S$ chứa mọi hiệp phương sai bên trong một nhóm, và không ai phải lập mô hình cho chúng. Số nhóm phải lớn.

::: check chk:mzes-misspecified
1. Ta khớp mô hình $N(\theta, 1)$ với dữ liệu từ $N(\mu, 4)$. Tìm $V$, $S$ và phương sai sandwich.
2. Sai số chuẩn nào trong hai sai số chuẩn của @ex:mzes-breaks là đúng nếu các số đếm là biến Poisson?
3. Một nghiên cứu có $3$ trường, mỗi trường $400$ học sinh. Vì sao ước lượng sandwich với mỗi trường là một nhóm không đáng tin cậy?
:::
