---
title: "Phép nhúng lôgarit"
source: content/T2-algebraic-number-theory/07-unit-theorem/02-unth-log.md
source_hash: "bd4d9386"
translator: agent
reviewed_by: ""
---

Như trong @def:geon-embedding, cho $\sigma_1, \dots, \sigma_{r_1}$ là các phép nhúng thực của $K$, và cho $\sigma_{r_1+1}, \dots, \sigma_{r_1+r_2}$ là các phép nhúng phức, mỗi cặp lấy một. Theo @eq:geon-norm, chuẩn của $\alpha$ là, sai khác dấu, tích của các $\lvert\sigma_i(\alpha)\rvert$, trong đó giá trị tuyệt đối của một phép nhúng phức xuất hiện hai lần. Ta đưa nhân tử $2$ này vào định nghĩa.

::: definition def:unth-log (Phép nhúng lôgarit) {lean="none: Mathlib chỉ có ánh xạ logarit trên các đơn vị, và bỏ đi một tọa độ"}
Ta gọi **phép nhúng lôgarit** của $K$ là ánh xạ $\operatorname{Log}_K \colon K^{\times} \to \mathbb{R}^{r_1+r_2}$ với
$$ \operatorname{Log}_K(\alpha) = \bigl( e_1\log\lvert\sigma_1(\alpha)\rvert, \dots, e_{r_1+r_2}\log\lvert\sigma_{r_1+r_2}(\alpha)\rvert \bigr) , $$
trong đó $e_i = 1$ với một phép nhúng thực $\sigma_i$ và $e_i = 2$ với một phép nhúng phức.
:::

Ánh xạ này biến tích thành tổng: $\operatorname{Log}_K(\alpha\beta) = \operatorname{Log}_K(\alpha) + \operatorname{Log}_K(\beta)$. Nó không phụ thuộc vào cách chọn trong mỗi cặp, vì $\lvert\bar z\rvert = \lvert z\rvert$. Tên “phép nhúng” là theo truyền thống, nhưng ánh xạ không đơn ánh: $\alpha$ và $-\alpha$ có cùng ảnh. Theo @eq:geon-norm, tổng các tọa độ của $\operatorname{Log}_K(\alpha)$ là $\log\lvert\operatorname{N}(\alpha)\rvert$. Với một phần tử khả nghịch, tổng này là $0$. Vậy các phần tử khả nghịch đi vào
$$ H = \{ (x_1, \dots, x_{r_1+r_2}) \in \mathbb{R}^{r_1+r_2} : x_1 + \dots + x_{r_1+r_2} = 0 \} , $$ {#eq:unth-hyperplane}
một không gian vectơ thực có số chiều $r = r_1 + r_2 - 1$. Đây là lý do của số $r$.

::: pitfall pit:unth-factor (Nhân tử 2)
Một số sách lấy $\log\lvert\sigma_i(\alpha)\rvert$ không có nhân tử $2$ tại một phép nhúng phức. Khi đó các phần tử khả nghịch đi vào một không gian con khác, nơi các tọa độ được cộng với các trọng số $e_i$. Một định thức con như trong @sec:unth-regulator khi đó sẽ phụ thuộc, tới một nhân tử $2$, vào loại của cột bị bỏ đi. Trong cuốn sách này, nhân tử luôn có mặt.
:::

::: example ex:unth-log-cubic (Phần tử khả nghịch $\sqrt[3]2 - 1$)
Cho $\theta = \sqrt[3]2$ và $\varepsilon = 1 + \theta + \theta^2 = 3.847\ldots$ trong $K = \mathbb{Q}(\theta)$, trường có ký số $(1, 1)$. Tọa độ tại phép nhúng thực là $\log\varepsilon = 1.347\ldots$. Tọa độ kia phải là $-1.347\ldots$, vì tổng là $0$. Vậy $\lvert\sigma_2(\varepsilon)\rvert^2 = 1/\varepsilon$, và ta không cần đến số phức $\sigma_2(\varepsilon)$. Với $\theta - 1 = 1/\varepsilon$, cả hai dấu đều đổi.
:::

Ảnh của các phần tử khả nghịch trông như thế nào? Hai phần tử khả nghịch có thể gần nhau trong $\mathbb{R}$: các lũy thừa của $\sqrt2 - 1$ đến gần $0$ bao nhiêu tùy ý. Nhưng gần $0$ thì phép nhúng kia lớn. Khi mọi tọa độ của $\operatorname{Log}_K$ bị chặn, mọi liên hợp bị chặn, và Chương 1 nói rằng chỉ có hữu hạn số nguyên như vậy.

::: proposition prop:unth-discrete (Ảnh của các phần tử khả nghịch là rời rạc)
Cho $\Lambda_K = \operatorname{Log}_K(\mathcal{O}_K^{\times})$.

1. Với $B \geq 0$, chỉ có hữu hạn phần tử khả nghịch $u$ có vectơ $\operatorname{Log}_K(u)$ mà mọi tọa độ có giá trị tuyệt đối nhiều nhất là $B$.
2. Các phần tử khả nghịch $u$ với $\operatorname{Log}_K(u) = 0$ là các căn của đơn vị của $K$, tức là các phần tử của $\mu_K$.
3. $\Lambda_K$ là một nhóm con rời rạc của $H$. Vậy $\Lambda_K = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_s$ với các vectơ độc lập tuyến tính $v_1, \dots, v_s$ của $H$, và $s \leq r$.
:::

::: proof
1. Nếu các tọa độ của $\operatorname{Log}_K(u)$ nhiều nhất là $B$ thì $\lvert\sigma(u)\rvert \leq e^B$ với mọi phép nhúng $\sigma$ của $K$. Các liên hợp của $u$ nằm trong số các $\sigma(u)$. Theo @thm:nfld-bounded, chỉ có hữu hạn $u$ như vậy.
2. Một căn của đơn vị có giá trị tuyệt đối $1$ tại mỗi phép nhúng, nên ảnh của nó là $0$. Nếu $\operatorname{Log}_K(u) = 0$ thì mọi liên hợp của $u$ có giá trị tuyệt đối $1$, và $u$ là một căn của đơn vị theo định lý Kronecker (@thm:nfld-kronecker).
3. $\operatorname{Log}_K$ là một đồng cấu trên $\mathcal{O}_K^{\times}$, và các giá trị của nó nằm trong $H$. Vậy $\Lambda_K$ là một nhóm con của $H$. Theo phần 1, mọi tập bị chặn chứa hữu hạn phần tử của nó, nên nó rời rạc. @thm:geon-discrete cho các vectơ $v_1, \dots, v_s$ của $\Lambda_K \subseteq H$. Chúng độc lập tuyến tính, nên $s \leq \dim H = r$.
:::

::: lean prop:unth-discrete
:::

Nhóm $\Lambda_K$ là **dàn các phần tử khả nghịch** của $K$. Ở thời điểm này, cái tên là một lời hứa. Ta biết rằng $\Lambda_K$ có nhiều nhất $r$ hướng độc lập, nhưng nó có thể có ít hơn.

Ta đã có được dạng của nhóm các phần tử khả nghịch. Chọn các phần tử khả nghịch $\varepsilon_1, \dots, \varepsilon_s$ với $\operatorname{Log}_K(\varepsilon_i) = v_i$. Với một phần tử khả nghịch $u$, có các số nguyên duy nhất $k_i$ với $\operatorname{Log}_K(u) = \sum_i k_iv_i$, và khi đó $u\varepsilon_1^{-k_1}\cdots\varepsilon_s^{-k_s}$ nằm trong hạt nhân $\mu_K$. Vậy
$$ u = \zeta\,\varepsilon_1^{k_1}\cdots\varepsilon_s^{k_s}, \qquad \zeta \in \mu_K, \ k_1, \dots, k_s \in \mathbb{Z} , $$ {#eq:unth-form}
với $\zeta$ và các $k_i$ duy nhất. Như Chương 1 đã báo trước, $\mu_K$ là phần hữu hạn của câu trả lời.

Với $r = 0$, mệnh đề là toàn bộ câu chuyện. Khi đó $H = \{0\}$ và mọi phần tử khả nghịch là một căn của đơn vị. Điều kiện $r_1 + r_2 = 1$ đúng với $\mathbb{Q}$, có các phần tử khả nghịch $\pm1$, và với các trường bậc hai ảo. Theo @eq:nfld-w-quadratic, một trường bậc hai ảo có $2$ phần tử khả nghịch, trừ $\mathbb{Q}(i)$ có $4$ và $\mathbb{Q}(\sqrt{-3})$ có $6$.

::: check chk:unth-log
1. Tính $\operatorname{Log}_K(\eta)$ với $K = \mathbb{Q}(\sqrt2)$ và $\eta = 1 + \sqrt2$. Vẽ $H$ và $\Lambda_K$ trên mặt phẳng.
2. Tìm $\operatorname{Log}_K(1 + i)$ với $K = \mathbb{Q}(i)$. Vì sao ảnh của $K^{\times}$ không nằm trong $H$?
3. $\operatorname{Log}_K(\mathcal{O}_K \setminus \{0\})$ có phải là một nhóm không? $\operatorname{Log}_K(K^{\times})$ có phải là một tập rời rạc với $K = \mathbb{Q}$ không?
:::
