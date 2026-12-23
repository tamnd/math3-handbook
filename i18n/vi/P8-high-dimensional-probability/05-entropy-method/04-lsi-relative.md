---
title: "Entropy tương đối"
source: content/P8-high-dimensional-probability/05-entropy-method/04-lsi-relative.md
source_hash: "41302061"
translator: agent
reviewed_by: ""
---

Cho $\mu$ là một độ đo xác suất trên một không gian đo được, và cho $Y \ge 0$ là một hàm với $\int Y \, d\mu = 1$. Khi đó $Y$ là mật độ của một độ đo xác suất khác $\nu$. Vậy $\operatorname{Ent}(Y)$ so sánh hai phân phối.

::: definition def:lsi-relative-entropy (Entropy tương đối viết dưới dạng entropy)
Cho $\nu$ và $\mu$ là các độ đo xác suất trên cùng một không gian đo được. Nếu $\nu$ có [[radon-nikodym-derivative|mật độ]] $h = d\nu / d\mu$, đặt
$$ D(\nu \Vert \mu) = \operatorname{Ent}_\mu(h) = \int h \log h \, d\mu = \int \log h \, d\nu , $$ {#eq:lsi-relative}
trong đó $\operatorname{Ent}_\mu$ là entropy đối với xác suất $\mu$. Nếu $\nu$ không có mật độ, đặt $D(\nu \Vert \mu) = \infty$.
:::

Đây là [[relative-entropy|entropy tương đối]] của P3, ở đó ký hiệu là $H(\nu \mid \mu)$ (@def:ldev-relative-entropy). Entropy tương đối không âm, và chỉ bằng $0$ khi $\nu = \mu$. Nó không đối xứng. Nếu $\nu$ và $\mu$ là các độ đo tích thì lôgarit của mật độ là một tổng, nên $D(\nu_1 \otimes \nu_2 \Vert \mu_1 \otimes \mu_2) = D(\nu_1 \Vert \mu_1) + D(\nu_2 \Vert \mu_2)$.

Bây giờ công thức đối ngẫu của entropy cho ta mối liên hệ giữa entropy tương đối và kỳ vọng của các hàm mũ.

::: theorem thm:lsi-variational (Công thức biến phân) {lean="none: dự định, với InformationTheory.klDiv"}
Cho $\mu$ là một độ đo xác suất, và cho $f$ là một hàm đo được bị chặn. Khi đó
$$ \log \int e^f \, d\mu = \sup_\nu \Big( \int f \, d\nu - D(\nu \Vert \mu) \Big) , $$ {#eq:lsi-variational}
trong đó $\nu$ chạy qua mọi độ đo xác suất. Cận trên đúng đạt được tại phân phối $\nu$ có mật độ $e^f / \int e^f \, d\mu$.
:::

@exr:lsi-variational chứng minh điều này từ @thm:lsi-entropy-dual. @fig:lsi-dual cho thấy biểu thức dưới dấu cận trên đúng với các phân phối trên hai điểm.

::: figure fig:lsi-dual {fig=p8-lsi-dual width=0.75 panels=1}
Các phân phối $\nu$ trên hai điểm, với $\mu = (\frac12, \frac12)$ và $f = (2, 0)$. Trục hoành là khối lượng $p$ của điểm thứ nhất. Nét đứt: $\int f \, d\nu = 2p$. Nét liền: $2p - D(\nu \Vert \mu)$. Chấm đánh dấu giá trị lớn nhất $\log \frac{e^2 + 1}{2} = 1.434$, tại $p = \frac{e^2}{e^2 + 1} = 0.881$ (đường mảnh).
:::

[[total-variation-distance|Khoảng cách biến phân toàn phần]] của hai phân phối trên một không gian đo được bất kỳ là
$$ d_{TV}(\nu, \mu) = \sup_A \lvert \nu(A) - \mu(A) \rvert , $$ {#eq:lsi-tv}
trong đó $A$ chạy qua các tập đo được. Entropy tương đối kiểm soát khoảng cách này.

::: theorem thm:lsi-pinsker (Bất đẳng thức Pinsker) {lean="none: không tìm thấy trong Mathlib"}
Với các độ đo xác suất $\nu$ và $\mu$ trên cùng một không gian đo được,
$$ d_{TV}(\nu, \mu)^2 \le \tfrac12 D(\nu \Vert \mu) . $$ {#eq:lsi-pinsker}
:::

**Bất đẳng thức Pinsker** suy ra từ công thức biến phân, nếu ta lấy $f$ là một bội của hàm chỉ thị của một tập.

::: proof
Cho $A$ là một tập đo được, và đặt $p = \mu(A)$, $s = \nu(A) - p$. Nếu $s < 0$, ta lấy phần bù của $A$. Vậy có thể giả sử $s \ge 0$. Với $\lambda \ge 0$, áp dụng @eq:lsi-variational cho $f = \lambda \mathbf{1}_A$. Biến $\mathbf{1}_A - p$ có các giá trị nằm trong một khoảng có độ dài $1$. Theo @lem:lln-hoeffding-lemma áp dụng cho biến này,
$$ \lambda \nu(A) - D(\nu \Vert \mu) \le \log \int e^{\lambda \mathbf{1}_A} \, d\mu \le \lambda p + \frac{\lambda^2}{8} . $$
Vậy $D(\nu \Vert \mu) \ge \lambda s - \lambda^2/8$. Với $\lambda = 4s$, vế phải là $2s^2$. Lấy cận trên đúng theo $A$.
:::

::: example ex:lsi-coins (Hai đồng xu)
Xét một đồng xu cân đối và một đồng xu ra mặt ngửa với xác suất $0.6$. Entropy tương đối của đồng xu thứ hai đối với đồng xu thứ nhất là $D = \log 2 + 0.6 \log 0.6 + 0.4 \log 0.4 = 0.0201$. Với một lần tung, cận $\sqrt{D/2}$ của bất đẳng thức Pinsker là $0.1003$, còn khoảng cách thật sự là $0.1$. Với $10$ lần tung, entropy tương đối là $10D$. Cận là $0.317$, còn khoảng cách thật sự là $0.256$. Vậy với mỗi phép kiểm định dựa trên $10$ lần tung, hai xác suất trả lời "không cân đối", ứng với hai đồng xu, chênh lệch nhau không quá khoảng cách này.
:::

::: check chk:lsi-relative
1. Hãy tìm hai phân phối $\nu$ và $\mu$ trên $\{0, 1\}$ sao cho $D(\nu \Vert \mu) < \infty$ và $D(\mu \Vert \nu) = \infty$.
2. Với một hàm hằng $f$, @eq:lsi-variational nói gì?
:::
