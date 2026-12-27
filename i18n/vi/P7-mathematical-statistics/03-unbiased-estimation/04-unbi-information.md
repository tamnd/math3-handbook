---
title: "Ma trận thông tin"
source: content/P7-mathematical-statistics/03-unbiased-estimation/04-unbi-information.md
source_hash: "ac537a0f"
translator: agent
reviewed_by: ""
---

P2 định nghĩa [[fisher-information|thông tin Fisher]] cho một tham số thực. Ở đây ta cố định các điều kiện cho cả tập sách.

## Các điều kiện

::: definition def:unbi-regular (Các điều kiện thông tin)
Cho $\Theta \subseteq \mathbb{R}^k$ mở, và cho $\{P_\theta : \theta \in \Theta\}$ là một mô hình có các mật độ $p_\theta$ đối với một độ đo σ-hữu hạn $\mu$ trên $\mathcal{X}$. Mô hình thỏa mãn *các điều kiện thông tin* nếu:

1. có một tập đo được $\mathcal{X}_0$ sao cho với mọi $\theta$, mật độ $p_\theta(x)$ dương với $x \in \mathcal{X}_0$ và bằng $0$ với $x \notin \mathcal{X}_0$;
2. với mỗi $x \in \mathcal{X}_0$, hàm $\theta \mapsto p_\theta(x)$ khả vi liên tục;
3. với [[score-function|hàm điểm]] $s_\theta(x) = \nabla_\theta \ln p_\theta(x)$ khi $x \in \mathcal{X}_0$, và $s_\theta(x) = 0$ ở những chỗ khác, *ma trận thông tin*
$$ I(\theta) = E_\theta \, s_\theta(X) \, s_\theta(X)^{\mathsf T} $$ {#eq:unbi-information}
có các phần tử hữu hạn và là các hàm liên tục của $\theta$.
:::

Các đạo hàm riêng là giới hạn của các tỉ số sai phân, nên chúng đo được theo $x$. Một hàm đo được theo $x$ và liên tục theo $\theta$ là giới hạn của các hàm không đổi theo $\theta$ trên các hình lập phương nhỏ. Vậy $p_\theta(x)$ và $s_\theta(x)$ đo được theo $(x, \theta)$, như định lý Fubini đòi hỏi. Mọi $P_\theta$ có cùng các tập không đáng kể.

Các phân phối đều trên $(0, \theta)$ không thỏa mãn điều kiện 1. Các phân phối có mật độ $\frac12 e^{-\lvert x - \theta \rvert}$ không thỏa mãn điều kiện 2. Khi đó cần những công cụ khác (@sec:unbi-hcr và Chương 10).

## Đưa đạo hàm vào trong tích phân

Ta không cần một hàm khả tích trội các đạo hàm của $p_\theta$, vì tính liên tục của $I(\theta)$ là đủ. Ta làm việc với $r_\theta = \sqrt{p_\theta}$, một hàm có độ dài $1$ trong $L^2(\mu)$. Gradient của nó theo $\theta$ là
$$ \dot r_\theta = \tfrac12 s_\theta \sqrt{p_\theta} , \qquad \int \lvert \dot r_\theta \rvert^2 \, d\mu = \tfrac14 \operatorname{tr} I(\theta) . $$ {#eq:unbi-root}
Trong bổ đề sau, $\lVert f \rVert$ là chuẩn của $\lvert f \rvert$ trong $L^2(\mu)$, kể cả với các hàm $f$ nhận giá trị trong $\mathbb{R}^k$.

::: lemma lem:unbi-interchange (Đạo hàm của một trung bình) {lean="none: Mathlib không có mô hình thống kê khả vi"}
Cho mô hình thỏa mãn các điều kiện thông tin.

1. Ánh xạ $\theta \mapsto \dot r_\theta$ liên tục trong $L^2(\mu)$: $\lVert \dot r_{\theta'} - \dot r_\theta \rVert \to 0$ khi $\theta' \to \theta$.
2. Ánh xạ $\theta \mapsto r_\theta$ khả vi trong $L^2(\mu)$ với đạo hàm $\dot r_\theta$: $\lVert r_{\theta + h} - r_\theta - h^{\mathsf T} \dot r_\theta \rVert = o(\lvert h \rvert)$ khi $h \to 0$.
3. Cho $U \subseteq \Theta$ mở, và cho $T$ là một thống kê thực sao cho $E_\theta T^2$ bị chặn với $\theta \in U$. Khi đó $\psi(\theta) = E_\theta T$ khả vi liên tục trên $U$, với
$$ \nabla \psi(\theta) = E_\theta ( T s_\theta ) . $$ {#eq:unbi-interchange}
4. Ta có $E_\theta \, s_\theta = 0$ với mọi $\theta \in \Theta$.
:::

::: proof
*Phần 1.* Cho $\theta_j \to \theta$, và viết $a_j = \dot r_{\theta_j}$ và $a = \dot r_\theta$. Tại mỗi điểm, $a_j \to a$. Theo điều kiện 3 và @eq:unbi-root, ta cũng có $\int \lvert a_j \rvert^2 \, d\mu \to \int \lvert a \rvert^2 \, d\mu$. Các hàm $2 \lvert a_j \rvert^2 + 2 \lvert a \rvert^2 - \lvert a_j - a \rvert^2$ không âm và tiến đến $4 \lvert a \rvert^2$. Theo bổ đề Fatou,
$$ 4 \int \lvert a \rvert^2 \, d\mu \le 4 \int \lvert a \rvert^2 \, d\mu - \limsup_j \int \lvert a_j - a \rvert^2 \, d\mu . $$
Vậy giới hạn trên bằng $0$.

*Phần 2.* Cho $h$ nhỏ đến mức hình cầu đóng tâm $\theta$ bán kính $\lvert h \rvert$ nằm trong $\Theta$. Với $x \in \mathcal{X}_0$, hàm $t \mapsto r_{\theta + th}(x)$ khả vi liên tục trên $[0, 1]$, vì $p > 0$ ở đó. Vậy $r_{\theta + h} - r_\theta - h^{\mathsf T} \dot r_\theta = \int_0^1 h^{\mathsf T} (\dot r_{\theta + th} - \dot r_\theta) \, dt$. Theo bất đẳng thức Cauchy-Schwarz cho tích phân theo $t$, và theo @thm:fub-tonelli,
$$ \lVert r_{\theta + h} - r_\theta - h^{\mathsf T} \dot r_\theta \rVert^2 \le \lvert h \rvert^2 \int_0^1 \lVert \dot r_{\theta + th} - \dot r_\theta \rVert^2 \, dt . $$
Tích phân này tiến đến $0$ theo phần 1.

*Phần 3.* Cho $E_\theta T^2 \le C$ trên $U$, nên $\lVert T r_\theta \rVert \le \sqrt C$. Trước hết ta chứng minh rằng khi $\theta' \to \theta$ trong $U$, với một $b \in L^2(\mu)$ cố định,
$$ \int T \, r_{\theta'} \, b \, d\mu \to \int T \, r_\theta \, b \, d\mu . $$ {#eq:unbi-weak}
Cắt $T$ tại $K > 0$. Phần của các tích phân với $\lvert T \rvert \le K$ hội tụ, vì $\lVert r_{\theta'} - r_\theta \rVert \to 0$ theo phần 2. Phần với $\lvert T \rvert > K$ không quá $\sqrt C \, \lVert b \, \mathbf{1}\{\lvert T \rvert > K\} \rVert$, với $\theta'$ cũng như với $\theta$. Số này nhỏ khi $K$ lớn, theo định lý hội tụ bị trội.

Cho $h \to 0$. Vì $p_{\theta + h} - p_\theta = (r_{\theta + h} + r_\theta)(r_{\theta + h} - r_\theta)$, phần 2 cho
$$ \psi(\theta + h) - \psi(\theta) = \int T (r_{\theta + h} + r_\theta) \, h^{\mathsf T} \dot r_\theta \, d\mu + o(\lvert h \rvert) , $$
trong đó sai số không quá $2 \sqrt C$ lần chuẩn trong phần 2. Theo @eq:unbi-weak với $b$ là các thành phần của $\dot r_\theta$, tích phân này bằng $2 \int T r_\theta \, h^{\mathsf T} \dot r_\theta \, d\mu + o(\lvert h \rvert) = h^{\mathsf T} E_\theta(T s_\theta) + o(\lvert h \rvert)$. Vậy $\psi$ khả vi với gradient @eq:unbi-interchange.

Gradient này liên tục. Cho $\theta' \to \theta$. Khi đó $E_{\theta'}(T s_{\theta'}) = 2 \int T r_{\theta'} \dot r_{\theta'} \, d\mu$ sai khác $2 \int T r_{\theta'} \dot r_\theta \, d\mu$ không quá $2 \sqrt C \, \lVert \dot r_{\theta'} - \dot r_\theta \rVert \to 0$, và @eq:unbi-weak áp dụng được cho tích phân thứ hai.

*Phần 4.* Lấy $T = 1$ trong phần 3. Gradient của hằng số $\psi = 1$ là $0$.
:::

Vậy $I(\theta) = \operatorname{Cov}_\theta(s_\theta)$, và ma trận này nửa xác định dương.

::: example ex:unbi-expfam-information (Họ mũ)
Cho $p_\eta(x) = e^{\langle \eta, T(x) \rangle - A(\eta)} h(x)$ như trong @def:smod-exponential, với $\eta$ thuộc một tập mở $\Theta \subseteq \Xi$. Mọi mật độ đều dương trên $\{h > 0\}$. Theo @thm:smod-cumulants, hàm điểm là $T - \nabla A(\eta) = T - E_\eta T$, và
$$ I(\eta) = \operatorname{Cov}_\eta T = \nabla^2 A(\eta) $$ {#eq:unbi-expfam-information}
liên tục. Vậy các điều kiện thông tin được thỏa mãn.
:::

## Các quy tắc cho thông tin

::: proposition prop:unbi-information-rules (Tổng và tham số mới) {lean="none: Mathlib không có thông tin Fisher"}
1. Cho $Y$ và $Z$ độc lập dưới mỗi $\theta \in \Theta$, và cho mô hình của mỗi biến thỏa mãn các điều kiện thông tin. Khi đó mô hình của $(Y, Z)$ cũng thỏa mãn chúng, hàm điểm của nó là tổng của hai hàm điểm, và thông tin của nó là tổng của hai ma trận. Một mẫu cỡ $n$ có thông tin gấp $n$ lần thông tin của một quan sát.
2. Cho mô hình $\{P_\theta\}$ thỏa mãn các điều kiện thông tin, cho $\Lambda \subseteq \mathbb{R}^l$ mở, và cho $g \colon \Lambda \to \Theta$ khả vi liên tục. Khi đó mô hình $\{P_{g(\lambda)} : \lambda \in \Lambda\}$ thỏa mãn chúng, với hàm điểm $\dot g(\lambda)^{\mathsf T} s_{g(\lambda)}$ và thông tin
$$ \dot g(\lambda)^{\mathsf T} \, I(g(\lambda)) \, \dot g(\lambda) . $$ {#eq:unbi-reparametrize}
:::

::: proof
*Phần 1.* Mật độ đối với độ đo tích là một tích, nó dương đúng trên tích của hai tập trong điều kiện 1, và lôgarit của nó là một tổng. Hai hàm điểm độc lập và có trung bình $0$ theo @lem:unbi-interchange, nên các số hạng hỗn hợp của thông tin bằng $0$. Với một mẫu, lặp lại điều này $n - 1$ lần.

*Phần 2.* Theo quy tắc dây chuyền, gradient của $\ln p_{g(\lambda)}(x)$ theo $\lambda$ là $\dot g(\lambda)^{\mathsf T} s_{g(\lambda)}(x)$, liên tục theo $\lambda$. Ma trận tích của nó với chuyển vị của nó có trung bình @eq:unbi-reparametrize, và trung bình này liên tục.
:::

Ánh xạ $g$ không cần là đơn ánh, và $l$ có thể khác $k$.

Với một số đếm Poisson, thông tin về $\eta = \ln \lambda$ là phương sai $\lambda$. Vậy thông tin về $\lambda$ là $\lambda \cdot \frac{1}{\lambda^2} = \frac1\lambda$.

## Thông tin trong một thống kê

Các phân phối của một thống kê $T$ không nhất thiết có các mật độ với đạo hàm tại mỗi điểm, nên ta định nghĩa hàm điểm của nó qua các trung bình.

::: definition def:unbi-statistic-score (Hàm điểm của một thống kê)
Cho mô hình thỏa mãn các điều kiện thông tin, và cho $T \colon \mathcal{X} \to \mathcal{T}$ là một thống kê. Một *hàm điểm của* $T$ tại $\theta$ là một hàm đo được $v \colon \mathcal{T} \to \mathbb{R}^k$ với $E_\theta \lvert v(T) \rvert^2 < \infty$ sao cho, với mọi hàm đo được bị chặn $g \colon \mathcal{T} \to \mathbb{R}$, hàm $\theta' \mapsto E_{\theta'} \, g(T)$ có gradient $E_\theta ( g(T) \, v(T) )$ tại $\theta$. *Thông tin trong* $T$ là $I_T(\theta) = E_\theta \, v(T) \, v(T)^{\mathsf T}$.
:::

Hai hàm điểm của $T$ tại $\theta$ bằng nhau hầu chắc chắn: nếu $u$ là hiệu của chúng, thì cách chọn $g = \operatorname{sign} u_i$ cho $E_\theta \lvert u_i(T) \rvert = 0$. Nếu các phân phối của $T$ thỏa mãn các điều kiện thông tin với các mật độ $q_\theta$, thì $\nabla_\theta \ln q_\theta$ là một hàm điểm của $T$ theo @lem:unbi-interchange, phần 3.

::: theorem thm:unbi-information-loss (Một thống kê không có nhiều thông tin hơn dữ liệu) {lean="none: Mathlib không có thông tin Fisher"}
Cho mô hình thỏa mãn các điều kiện thông tin, và cho $T$ là một thống kê. Cho $v_\theta$ là một hàm đo được với $v_\theta(T) = E_\theta(s_\theta \mid T)$.

1. Hàm $v_\theta$ là một hàm điểm của $T$ tại $\theta$.
2. Ta có $I(\theta) - I_T(\theta) = E_\theta \operatorname{Cov}_\theta(s_\theta \mid T) \ge 0$.
3. Đẳng thức $I_T(\theta) = I(\theta)$ đúng khi và chỉ khi $s_\theta = v_\theta(T)$ $P_\theta$-hầu chắc chắn. Điều này đúng với mọi $\theta$ nếu $T$ là đủ.
:::

::: proof
1. Theo bất đẳng thức Jensen (@lem:dcsn-jensen), $E_\theta \lvert v_\theta(T) \rvert^2 \le E_\theta \lvert s_\theta \rvert^2 < \infty$. Cho $g$ bị chặn. Theo @lem:unbi-interchange, gradient của $E_\theta \, g(T)$ là $E_\theta(g(T) s_\theta)$, và theo @thm:cexp-properties nó bằng $E_\theta(g(T) v_\theta(T))$.
2. Đặt $w = s_\theta - v_\theta(T)$. Kỳ vọng có điều kiện của nó khi biết $T$ là $0$, nên $E_\theta \, w \, v_\theta(T)^{\mathsf T} = 0$. Do đó $I(\theta) = I_T(\theta) + E_\theta \, w w^{\mathsf T}$, và $E_\theta(w w^{\mathsf T} \mid T) = \operatorname{Cov}_\theta(s_\theta \mid T)$.
3. Vết của hiệu là $E_\theta \lvert w \rvert^2$, và số này bằng $0$ khi và chỉ khi $w = 0$ hầu chắc chắn. Cho $T$ là đủ, và cho $f$ là một hàm bị chặn trên $\mathcal{X}$. Khi đó có một hàm bị chặn $\eta$ với $\eta(T) = E_\theta(f \mid T)$ với mọi $\theta$, nên $E_\theta f = E_\theta \, \eta(T)$. Lấy gradient của hai vế:
$$ E_\theta(f s_\theta) = E_\theta ( \eta(T) \, v_\theta(T) ) = E_\theta ( f \, v_\theta(T) ) . $$
Vì $f$ là tùy ý, $s_\theta = v_\theta(T)$ $P_\theta$-hầu chắc chắn.
:::

Ngược lại, nếu $\Theta$ liên thông và $I_T = I$ ở mọi nơi, thì $T$ là đủ (@exr:unbi-same-information).

::: check chk:unbi-information
1. Tính thông tin trong $n$ lần tung một đồng xu về xác suất $p$, và về $\ln \frac{p}{1 - p}$.
2. Tính trung bình của $\frac{\partial}{\partial \theta} \ln p_\theta$ với phân phối đều trên $(0, \theta)$. Phần nào của @lem:unbi-interchange không đúng?
3. Cho $X$ có phân phối $N(\theta, 1)$. Tìm $I_T(0)$ với $T$ là dấu của $X$.
:::
