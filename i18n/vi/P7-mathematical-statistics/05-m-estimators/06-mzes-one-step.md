---
title: "Một bước là đủ"
source: content/P7-mathematical-statistics/05-m-estimators/06-mzes-one-step.md
source_hash: "1047faa5"
translator: agent
reviewed_by: ""
---

Nếu phương trình có nhiều nghiệm, hãy lấy một ước lượng ban đầu có sai số cấp $1/\sqrt n$, rồi thực hiện một bước của phương pháp Newton.

Cho $\tilde\theta_n$ là các ước lượng đo được. **Ước lượng một bước** từ ước lượng ban đầu $\tilde\theta_n$ là
$$ \hat\theta_n = \tilde\theta_n + \tilde V_n^{-1} P_n \psi_{\tilde\theta_n} , \qquad \tilde V_n = - P_n \dot\psi_{\tilde\theta_n} . $$ {#eq:mzes-one-step}
Nếu ma trận này không tồn tại hoặc không khả nghịch, ta đặt $\hat\theta_n = \tilde\theta_n$.

::: theorem thm:mzes-one-step (Một bước của phương pháp Newton) {lean="none: Mathlib không có lý thuyết tiệm cận của ước lượng"}
Cho $\psi_\theta$ thỏa mãn các điều kiện cổ điển tại $\theta_0$, và giả sử $\sqrt n \, (\tilde\theta_n - \theta_0) = O_P(1)$. Khi đó ước lượng một bước $\hat\theta_n$ thỏa mãn @eq:mzes-linear, nên nó có cùng phân phối giới hạn với một không điểm vững.
:::

::: proof
Theo @eq:mzes-local-lln, $\tilde V_n \to V$, nên $\tilde V_n$ khả nghịch với xác suất tiến tới $1$. Như trong @eq:mzes-segment, ta có $P_n \psi_{\tilde\theta_n} = P_n \psi_{\theta_0} - W_n (\tilde\theta_n - \theta_0)$ với $W_n \to V$ theo xác suất. Vậy
$$ \hat\theta_n - \theta_0 = \big( \mathbf{1}_k - \tilde V_n^{-1} W_n \big) (\tilde\theta_n - \theta_0) + \tilde V_n^{-1} P_n \psi_{\theta_0} . $$ {#eq:mzes-one-step-error}
Ta nhân với $\sqrt n$. Số hạng thứ nhất là $o_P(1) \cdot O_P(1) = o_P(1)$. Số hạng thứ hai là $\tilde V_n^{-1} G_n \psi_{\theta_0} = V^{-1} G_n \psi_{\theta_0} + o_P(1)$.
:::

Trong @eq:mzes-one-step-error, sai số của ước lượng ban đầu có một thừa số tiến tới $0$. Chứng minh này cũng cho phép dùng một ma trận $\tilde V_n$ khác bất kỳ, miễn là nó hội tụ về $V$ theo xác suất, chẳng hạn thông tin $I(\tilde\theta_n)$ trong một mô hình đúng. Thêm một bước nữa chỉ làm ước lượng thay đổi một lượng $o_P(1/\sqrt n)$.

::: example ex:mzes-cauchy-step (Từ trung vị đến hiệu quả đầy đủ)
Với phân phối Cauchy, phân phối giới hạn của trung vị có phương sai $\frac{\pi^2}{4} = 2.467$ (@ex:mzes-quantiles). Phương pháp hợp lý cực đại cho phương sai $2$ (@ex:mzes-cauchy-law), nên hiệu quả của trung vị là $\frac{8}{\pi^2} = 0.811$. Với thông tin $\frac12$ thay cho $\tilde V_n$, bước đi từ trung vị $\tilde\theta$ cộng thêm $2 P_n s_{\tilde\theta}$. Sau bước này, hiệu quả là $1$ (@fig:mzes-one-step). Với sáu giá trị của @pit:mzes-several-zeros, trung vị là $0.55$, và bước này dẫn đến $0.515$. Không điểm ở giữa là $0.509$.
:::

::: figure fig:mzes-one-step {fig=p7-mzes-one-step width=0.8}
Các sai số nhân với $\sqrt n$ của $250$ mẫu, mỗi mẫu gồm $n = 100$ giá trị từ một phân phối Cauchy. Trục ngang cho sai số của không điểm mà các bước dẫn đến. Trục đứng cho sai số của trung vị (các điểm xám) và của ước lượng một bước từ trung vị (các điểm màu). Trên đường thẳng, hai sai số bằng nhau. Trong $2000$ mẫu, các phương sai là $2.40$ đối với trung vị, $2.02$ đối với ước lượng một bước và $2.01$ đối với không điểm.
:::

::: check chk:mzes-one-step
1. Cho $\psi_\theta(x) = x - \theta$. Ước lượng một bước là gì, với ước lượng ban đầu tùy ý?
2. Ước lượng ban đầu có sai số cấp $n^{-1/3}$. Số hạng nào của @eq:mzes-one-step-error không còn được kiểm soát?
3. Hiệu quả của trung vị là $0.811$. Trung vị cần bao nhiêu dữ liệu để có cùng độ chính xác như ước lượng một bước với $1000$ dữ liệu?
:::
