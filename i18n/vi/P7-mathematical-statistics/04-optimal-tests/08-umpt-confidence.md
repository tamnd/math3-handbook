---
title: "Tập tin cậy từ các kiểm định tốt nhất"
source: content/P7-mathematical-statistics/04-optimal-tests/08-umpt-confidence.md
source_hash: "93afcdc7"
translator: agent
reviewed_by: ""
---

Một khoảng tin cậy cần chứa giá trị đúng, và không nên chứa nhiều giá trị sai. Theo tính đối ngẫu của @thm:hyt-duality, mong muốn thứ hai là một mong muốn về lực.

## Các tập tin cậy chính xác

Cho $\gamma = \gamma(\theta)$ là số mà ta muốn biết, với các giá trị trong một tập Borel $\Gamma \subseteq \mathbb{R}$. Với mỗi dữ liệu $x$, cho $C(x) \subseteq \Gamma$ là một tập, sao cho $\{(x, \gamma') : \gamma' \in C(x)\}$ đo được. Đây là một tập tin cậy với mức $1 - \alpha$ nếu $P_\theta(\gamma(\theta) \in C(X)) \ge 1 - \alpha$ với mọi $\theta$.

::: definition def:umpt-accurate (Các tập tin cậy chính xác)
Một tập tin cậy $C$ với mức $1 - \alpha$ là một **tập tin cậy chính xác nhất đều** nếu với mọi tập tin cậy $C'$ khác có mức này, với mọi $\theta$ và với mọi $\gamma' \in \Gamma$ có $\gamma' \ne \gamma(\theta)$,
$$ P_\theta \big( \gamma' \in C(X) \big) \le P_\theta \big( \gamma' \in C'(X) \big) . $$ {#eq:umpt-accurate}
Tập $C$ là *không chệch* nếu $P_\theta(\gamma' \in C(X)) \le 1 - \alpha$ với các $\theta$ và $\gamma'$ này. Tập $C$ là *chính xác nhất trong các tập không chệch* nếu $C$ không chệch và @eq:umpt-accurate đúng với mọi $C'$ không chệch.
:::

Với các cận một phía, ta chỉ đòi hỏi @eq:umpt-accurate cho các $\gamma'$ ở một phía của $\gamma(\theta)$.

::: theorem thm:umpt-accurate (Các kiểm định tốt nhất dẫn tới các tập chính xác nhất) {lean="none: Mathlib không có kiểm định tối ưu"}
Cho $0 < \alpha < 1$. Với mỗi $\gamma' \in \Gamma$, cho $\phi_{\gamma'}$ là một kiểm định của $\gamma(\theta) = \gamma'$ đối với $\gamma(\theta) \ne \gamma'$, chỉ nhận các giá trị $0$ và $1$, và giả sử $C(x) = \{\gamma' : \phi_{\gamma'}(x) = 0\}$ đo được như trên. Nếu mỗi $\phi_{\gamma'}$ là UMPU với mức $\alpha$, thì $C$ là chính xác nhất trong các tập không chệch với mức $1 - \alpha$. Nếu mỗi $\phi_{\gamma'}$ là UMP, thì $C$ là chính xác nhất đều.
:::

::: proof
Biến cố $\gamma' \in C(X)$ nói rằng $\phi_{\gamma'}$ không bác bỏ. Vậy xác suất của biến cố này là $1 - E_\theta \phi_{\gamma'}$. Mức của các kiểm định cho ta mức của $C$, và $C$ không chệch vì các kiểm định không chệch. Cho $C'$ là một tập không chệch với mức $1 - \alpha$. Với mỗi $\gamma'$, kiểm định bác bỏ khi $\gamma' \notin C'(x)$ có mức $\alpha$ và không chệch. Vậy lực của kiểm định này không vượt quá lực của $\phi_{\gamma'}$ tại mỗi $\theta$ có $\gamma(\theta) \ne \gamma'$. Đó là @eq:umpt-accurate. Với các kiểm định UMP, hãy bỏ từ “không chệch” trong lập luận này.
:::

Với dữ liệu chuẩn có phương sai chưa biết và $\gamma(m, \sigma) = m$, các kiểm định của @prop:umpt-t cho khoảng $\bar X \pm t_{n - 1, \alpha/2} \, s/\sqrt n$. Khoảng này là chính xác nhất trong các tập không chệch.

## Độ dài trung bình

::: proposition prop:umpt-pratt (Đồng nhất thức Pratt) {lean="none: chỉ là một áp dụng của định lý Tonelli, MeasureTheory.lintegral_lintegral_swap"}
Gọi $\lvert C(x) \rvert$ là độ dài, tức là độ đo Lebesgue của $C(x)$. Khi đó với mọi $\theta$,
$$ E_\theta \lvert C(X) \rvert = \int_{\Gamma \setminus \{\gamma(\theta)\}} P_\theta \big( \gamma' \in C(X) \big) \, d\gamma' , $$ {#eq:umpt-pratt}
trong đó cả hai vế có thể là $\infty$.
:::

::: proof
Độ dài là $\int_\Gamma \mathbf{1}\{\gamma' \in C(x)\} \, d\gamma'$. Hàm dưới dấu tích phân đo được theo $(x, \gamma')$ và ít nhất bằng $0$. Vậy định lý Tonelli (@thm:fub-tonelli) cho phép đổi thứ tự tích phân và kỳ vọng, kể cả khi giá trị là $\infty$. Riêng điểm $\gamma(\theta)$ có độ đo $0$.
:::

Vậy một tập ít khi chứa các giá trị sai thì có độ dài trung bình nhỏ [@pratt1961]. Một tập chính xác hơn có độ dài trung bình không lớn hơn, tại *mọi* $\theta$, vì hàm dưới dấu tích phân không lớn hơn với mỗi $\gamma'$. Với khoảng t, điều này nói rằng: tại mỗi cặp $(m, \sigma)$, khoảng t có độ dài trung bình nhỏ nhất trong mọi tập tin cậy không chệch cho $m$ có cùng mức. Nếu bỏ từ “không chệch” thì khẳng định này sai. Để thấy điều đó, hãy cố định một $m_0$. Với mỗi $m' \ne m_0$, dùng kiểm định t một phía của $m'$ có kích thước $\alpha$ và bác bỏ theo hướng của $m_0$. Các kiểm định này cho một tập có cùng mức. Nếu trung bình đúng là $m_0$, tập này chứa mỗi giá trị sai với xác suất nhỏ hơn khoảng t, nên độ dài trung bình của nó tại đó nhỏ hơn.

::: example ex:umpt-empty (Một tập chính xác nhất có thể rỗng)
Cho $X$ có phân phối $N(\theta, 1)$, và giả sử ta biết $\theta \ge 0$, như với khối lượng của một hạt. Với mỗi $\theta_0 \ge 0$, kiểm định bác bỏ khi $X < \theta_0 - 1.645$ là UMP với mức $0.05$ cho $\theta \ge \theta_0$ đối với $\theta < \theta_0$. Các giá trị được chấp nhận tạo thành tập $C(x) = \{\theta_0 \ge 0 : \theta_0 \le x + 1.645\}$. Với mỗi giá trị lớn hơn giá trị đúng, không có tập nào khác với mức $0.95$ chứa giá trị đó với xác suất nhỏ hơn. Chứng minh của @thm:umpt-accurate cũng dùng được cho các kiểm định một phía này. Nhưng với $x = -2$, tập này rỗng. Với $\theta = 0$, điều đó xảy ra với xác suất $0.05$. Nếu ta luôn thêm giá trị $0$, tập không bao giờ rỗng, và tập mới chứa mỗi giá trị lớn hơn giá trị đúng với cùng xác suất như trước, vì $0$ không bao giờ lớn hơn giá trị đúng.
:::

::: check chk:umpt-confidence
1. Với $\sigma = 1$ và khoảng $\bar X \pm 1.96/\sqrt n$, hàm dưới dấu tích phân trong @eq:umpt-pratt bằng khoảng bao nhiêu ở gần $m$ và ở xa $m$? Tích phân bằng bao nhiêu?
2. Với dữ liệu chuẩn, cho $C$ là khoảng $[m_0 - 1, m_0 + 1]$ với xác suất $1 - \alpha$ và rỗng trong trường hợp còn lại, không nhìn vào dữ liệu. Vì sao $C$ không phải là một tập tin cậy?
3. Những kiểm định nào ứng với tập $C$ của @ex:umpt-empty sau khi thêm giá trị $0$?
:::
