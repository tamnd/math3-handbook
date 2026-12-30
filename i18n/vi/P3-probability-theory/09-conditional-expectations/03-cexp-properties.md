---
title: Các quy tắc tính toán
source: content/P3-probability-theory/09-conditional-expectations/03-cexp-properties.md
source_hash: "f8210ad7"
translator: agent
reviewed_by: ""
---

Kỳ vọng có điều kiện hiếm khi được tính trực tiếp từ định nghĩa. Người ta dùng các quy tắc, và mỗi quy tắc đều suy ra từ @eq:cexp-defining và tính duy nhất. Trên con xúc xắc với phân hoạch $\{1, 3, 5\}, \{2, 4, 6\}$, trong đó $\mathbb{E}[X \mid \mathcal{G}]$ bằng $3$ trên các kết quả lẻ và bằng $4$ trên các kết quả chẵn, bạn có thể kiểm tra từng quy tắc bằng tay.

## Các quy tắc cơ bản

Trong mục này $X$ và $X'$ khả tích, $a, b \in \mathbb{R}$, và $\mathcal{H} \subseteq \mathcal{G} \subseteq \mathcal{F}$ là các σ-đại số.

::: theorem thm:cexp-properties (Các tính chất của kỳ vọng có điều kiện)
1. Tính tuyến tính: $\mathbb{E}[aX + bX' \mid \mathcal{G}] = a \, \mathbb{E}[X \mid \mathcal{G}] + b \, \mathbb{E}[X' \mid \mathcal{G}]$.
2. Tính đơn điệu: nếu $X \le X'$ thì $\mathbb{E}[X \mid \mathcal{G}] \le \mathbb{E}[X' \mid \mathcal{G}]$, và $\lvert \mathbb{E}[X \mid \mathcal{G}] \rvert \le \mathbb{E}[\lvert X \rvert \mid \mathcal{G}]$.
3. Kỳ vọng: $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}]\big] = \mathbb{E}[X]$.
4. Lấy ra phần đã biết: nếu $Z$ là $\mathcal{G}$-đo được và $ZX$ khả tích thì $\mathbb{E}[ZX \mid \mathcal{G}] = Z \, \mathbb{E}[X \mid \mathcal{G}]$.
5. Quy tắc tháp: $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}] \bigm| \mathcal{H}\big] = \mathbb{E}[X \mid \mathcal{H}] = \mathbb{E}\big[\mathbb{E}[X \mid \mathcal{H}] \bigm| \mathcal{G}\big]$.

Mọi đẳng thức và bất đẳng thức đều đúng hầu chắc chắn.
:::

::: proof
1. Vế phải là $\mathcal{G}$-đo được và khả tích, và nó thỏa mãn @eq:cexp-defining theo tính tuyến tính của $\mathbb{E}$. Theo tính duy nhất, nó là một phiên bản của vế trái.

2. Theo phần 1, $\mathbb{E}[X' \mid \mathcal{G}] - \mathbb{E}[X \mid \mathcal{G}] = \mathbb{E}[X' - X \mid \mathcal{G}]$, và đại lượng này $\ge 0$ theo @thm:cexp-existence-l1. Vì $\pm X \le \lvert X \rvert$, khẳng định thứ hai được suy ra.

3. Lấy $G = \Omega$ trong @eq:cexp-defining.

4. Đặt $Y = \mathbb{E}[X \mid \mathcal{G}]$. Nếu $Z = \mathbf{1}_{G_0}$ với $G_0 \in \mathcal{G}$, thì với $G \in \mathcal{G}$,
$$ \mathbb{E}[ZX \mathbf{1}_G] = \mathbb{E}[X \mathbf{1}_{G_0 \cap G}] = \mathbb{E}[Y \mathbf{1}_{G_0 \cap G}] = \mathbb{E}[ZY \mathbf{1}_G] , $$
vì $G_0 \cap G \in \mathcal{G}$. Theo tính tuyến tính, điều này cũng đúng với $Z$ đơn giản và $\mathcal{G}$-đo được. Bây giờ cho $X \ge 0$ và $Z \ge 0$, và lấy các $Z_n \ge 0$ đơn giản, $\mathcal{G}$-đo được, tăng tới $Z$ (N6, @thm:mfn-simple-approx). Khi đó $Y \ge 0$, và định lý hội tụ đơn điệu áp dụng cho cả hai vế cho $\mathbb{E}[ZX \mathbf{1}_G] = \mathbb{E}[ZY \mathbf{1}_G]$. Với $G = \Omega$, điều này cho thấy $ZY$ khả tích, nên $ZY$ là một phiên bản của $\mathbb{E}[ZX \mid \mathcal{G}]$. Trong trường hợp tổng quát, viết $Z = Z^+ - Z^-$ và $X = X^+ - X^-$, rồi cộng bốn tích lại. Mỗi tích đều khả tích, vì $\lvert Z^\pm X^\pm \rvert \le \lvert ZX \rvert$.

5. Đẳng thức thứ nhất là N6, @prop:radn-tower. Với đẳng thức thứ hai, $\mathbb{E}[X \mid \mathcal{H}]$ là $\mathcal{H}$-đo được, nên nó là $\mathcal{G}$-đo được, và phần 4 áp dụng cho biến $1$, với $Z = \mathbb{E}[X \mid \mathcal{H}]$, cho ta khẳng định.
:::

::: lean thm:cexp-properties
:::

Trên con xúc xắc, phần 4 nói rằng $\mathbb{E}[X \mathbf{1}_{\text{chẵn}} \mid \mathcal{G}] = \mathbf{1}_{\text{chẵn}} \, \mathbb{E}[X \mid \mathcal{G}]$, bằng $4$ trên các kết quả chẵn và bằng $0$ trên các kết quả lẻ. Phần 3 nói rằng $\frac12 \cdot 3 + \frac12 \cdot 4 = 3.5$. Theo ngôn ngữ dự đoán, quy tắc tháp nói rằng một dự đoán dựa trên ít thông tin hơn, lập từ một dự đoán dựa trên nhiều thông tin hơn, chính là dự đoán dựa trên ít thông tin hơn. σ-đại số nhỏ hơn luôn thắng.

## Tính độc lập

Nếu thông tin không liên quan đến $X$ thì nó không làm thay đổi dự đoán. Nhắc lại rằng các σ-đại số $\mathcal{A}$ và $\mathcal{B}$ độc lập khi $\mathbb{P}(A \cap B) = \mathbb{P}(A)\mathbb{P}(B)$ với mọi $A \in \mathcal{A}$ và $B \in \mathcal{B}$ (@def:indep-sigma-algebras).

::: proposition prop:cexp-independent (Thông tin độc lập)
1. Nếu $\sigma(X)$ và $\mathcal{G}$ độc lập thì $\mathbb{E}[X \mid \mathcal{G}] = \mathbb{E}[X]$.
2. Nếu $\mathcal{K}$ độc lập với $\sigma\big(\sigma(X), \mathcal{G}\big)$ thì $\mathbb{E}[X \mid \sigma(\mathcal{G}, \mathcal{K})] = \mathbb{E}[X \mid \mathcal{G}]$.
:::

::: proof
1. Một hằng số $\mathcal{G}$-đo được. Với $G \in \mathcal{G}$, các biến $X$ và $\mathbf{1}_G$ độc lập, nên $\mathbb{E}[X \mathbf{1}_G] = \mathbb{E}[X] \mathbb{P}(G)$ theo @prop:indep-mean-product.

2. Đặt $Y = \mathbb{E}[X \mid \mathcal{G}]$, biến này là $\sigma(\mathcal{G}, \mathcal{K})$-đo được. Trước hết cho $X \ge 0$ với $\mathbb{E}[X] > 0$. Với $G \in \mathcal{G}$ và $K \in \mathcal{K}$, biến $\mathbf{1}_K$ độc lập với $X \mathbf{1}_G$ và với $Y \mathbf{1}_G$, nên
$$ \mathbb{E}[X \mathbf{1}_{G \cap K}] = \mathbb{E}[X \mathbf{1}_G] \, \mathbb{P}(K) = \mathbb{E}[Y \mathbf{1}_G] \, \mathbb{P}(K) = \mathbb{E}[Y \mathbf{1}_{G \cap K}] . $$
Các tập $G \cap K$ tạo thành một π-hệ sinh ra $\sigma(\mathcal{G}, \mathcal{K})$ và chứa $\Omega$. Các ánh xạ $A \mapsto \mathbb{E}[X \mathbf{1}_A]/\mathbb{E}[X]$ và $A \mapsto \mathbb{E}[Y \mathbf{1}_A]/\mathbb{E}[X]$ là các xác suất trùng nhau trên π-hệ đó, nên chúng trùng nhau trên $\sigma(\mathcal{G}, \mathcal{K})$ theo @thm:pspace-law-unique. Đây chính là @eq:cexp-defining cho $\sigma(\mathcal{G}, \mathcal{K})$. Nếu $\mathbb{E}[X] = 0$ thì $X = 0$ hầu chắc chắn, và không có gì phải chứng minh. Với $X$ tổng quát, tách $X = X^+ - X^-$.
:::

::: lean prop:cexp-independent
:::

Phần 2 được dùng cho xích Markov và martingale: nhiễu độc lập với quá khứ và với $X$ có thể được thêm vào thông tin.

## Bất đẳng thức Jensen và sự hội tụ

@fig:cexp-jensen cho thấy phiên bản có điều kiện của bất đẳng thức Jensen trên hai ô, với $\varphi(x) = x^2$. Trên mỗi ô, điểm $(\mathbb{E}[X \mid \mathcal{G}], \mathbb{E}[\varphi(X) \mid \mathcal{G}])$ là khối tâm của các điểm trên đồ thị của $\varphi$. Vì $\varphi$ lồi, khối tâm nằm phía trên đồ thị.

::: figure fig:cexp-jensen {fig=p3-cexp-jensen width=1.0 panels=2}
Bất đẳng thức Jensen có điều kiện cho $\varphi(x) = x^2$ và hàm $X$ ở phần mở đầu, với các ô $[0, \frac12)$ và $[\frac12, 1)$. (a) $\varphi(X)$ (đường cong mảnh), các giá trị trung bình $\mathbb{E}[\varphi(X) \mid \mathcal{G}]$ của nó trên các ô (bậc thang nét liền) và $\varphi(\mathbb{E}[X \mid \mathcal{G}])$ (bậc thang nét đứt), nằm phía dưới. (b) Các điểm $(X(\omega), X(\omega)^2)$ với $\omega$ trong mỗi ô, trên parabol, và các khối tâm của chúng (chấm lớn), nằm phía trên parabol.
:::

::: theorem thm:cexp-conditional-jensen (Bất đẳng thức Jensen có điều kiện)
Cho $\varphi \colon \mathbb{R} \to \mathbb{R}$ lồi, và cho $X$ và $\varphi(X)$ khả tích. Khi đó
$$ \varphi\big(\mathbb{E}[X \mid \mathcal{G}]\big) \le \mathbb{E}[\varphi(X) \mid \mathcal{G}] \qquad \text{hầu chắc chắn.} $$
:::

::: proof
Với mỗi số hữu tỉ $q$, đặt $\ell_q(x) = \varphi(q) + \varphi'_+(q)(x - q)$, trong đó $\varphi'_+$ là đạo hàm phải. Do tính lồi, $\ell_q \le \varphi$. Ngoài ra $\varphi(x) = \sup_q \ell_q(x)$ với mọi $x$: lấy các số hữu tỉ $q_n \to x$ trong một khoảng bị chặn. Các hệ số góc $\varphi'_+(q_n)$ bị chặn trên khoảng đó, vì $\varphi'_+$ không giảm, và $\varphi$ liên tục, nên $\ell_{q_n}(x) \to \varphi(x)$.

Theo các phần 1 và 2 của @thm:cexp-properties, $\ell_q(\mathbb{E}[X \mid \mathcal{G}]) = \mathbb{E}[\ell_q(X) \mid \mathcal{G}] \le \mathbb{E}[\varphi(X) \mid \mathcal{G}]$ bên ngoài một tập có độ đo không $N_q$. Bên ngoài tập có độ đo không $\bigcup_q N_q$, điều này đúng đồng thời với mọi số hữu tỉ $q$, và lấy cận trên đúng theo $q$ cho ta khẳng định.
:::

::: lean thm:cexp-conditional-jensen
:::

Họ đếm được các đường thẳng là điểm mấu chốt của chứng minh. Mỗi bất đẳng thức giữa các kỳ vọng có điều kiện chỉ đúng bên ngoài tập có độ đo không riêng của nó, và hợp của không đếm được tập có độ đo không thì không nhất thiết có độ đo không.

::: proposition prop:cexp-contraction (Tính co trong $L^p$)
Cho $1 \le p < \infty$ và $X \in L^p$. Khi đó $\mathbb{E}\big[\lvert \mathbb{E}[X \mid \mathcal{G}] \rvert^p\big] \le \mathbb{E}\big[\lvert X \rvert^p\big]$. Vậy nếu $X_n \to X$ trong $L^p$ thì $\mathbb{E}[X_n \mid \mathcal{G}] \to \mathbb{E}[X \mid \mathcal{G}]$ trong $L^p$.
:::

::: proof
Áp dụng @thm:cexp-conditional-jensen với hàm lồi $\lvert x \rvert^p$, và lấy kỳ vọng nhờ phần 3 của @thm:cexp-properties. Với khẳng định thứ hai, áp dụng khẳng định thứ nhất cho $X_n - X$, cùng với tính tuyến tính.
:::

::: lean prop:cexp-contraction
:::

::: proposition prop:cexp-convergence (Các định lý hội tụ có điều kiện)
Cho $X_n$ và $X$ khả tích.

1. Hội tụ đơn điệu: nếu $0 \le X_n \uparrow X$ thì $\mathbb{E}[X_n \mid \mathcal{G}] \uparrow \mathbb{E}[X \mid \mathcal{G}]$.
2. Fatou: nếu $X_n \ge 0$ và $\liminf_n X_n$ khả tích thì $\mathbb{E}[\liminf_n X_n \mid \mathcal{G}] \le \liminf_n \mathbb{E}[X_n \mid \mathcal{G}]$.
3. Hội tụ bị trội: nếu $X_n \to X$ và $\lvert X_n \rvert \le W$ với $W$ khả tích thì $\mathbb{E}[X_n \mid \mathcal{G}] \to \mathbb{E}[X \mid \mathcal{G}]$.

Mọi khẳng định đều đúng hầu chắc chắn.
:::

::: proof
1. Theo tính đơn điệu, các $Y_n = \mathbb{E}[X_n \mid \mathcal{G}]$ tăng hầu chắc chắn, và $Y_n \le Y = \mathbb{E}[X \mid \mathcal{G}]$. Giới hạn $Y_\infty \le Y$ của chúng là $\mathcal{G}$-đo được, và theo định lý hội tụ đơn điệu, $\mathbb{E}[Y_\infty \mathbf{1}_G] = \lim_n \mathbb{E}[X_n \mathbf{1}_G] = \mathbb{E}[X \mathbf{1}_G] = \mathbb{E}[Y \mathbf{1}_G]$. Vậy $\mathbb{E}[Y - Y_\infty] = 0$ với $Y - Y_\infty \ge 0$, và $Y_\infty = Y$ hầu chắc chắn.

2. Đặt $V_n = \inf_{m \ge n} X_m$. Khi đó $0 \le V_n \uparrow \liminf_m X_m$, và $V_n \le X_m$ với $m \ge n$. Theo phần 1 và tính đơn điệu, $\mathbb{E}[\liminf_m X_m \mid \mathcal{G}] = \lim_n \mathbb{E}[V_n \mid \mathcal{G}] \le \liminf_m \mathbb{E}[X_m \mid \mathcal{G}]$.

3. Áp dụng phần 2 cho $W + X_n \ge 0$ và cho $W - X_n \ge 0$. Ta được $\mathbb{E}[W \mid \mathcal{G}] \pm \mathbb{E}[X \mid \mathcal{G}] \le \mathbb{E}[W \mid \mathcal{G}] + \liminf_n \big(\pm \mathbb{E}[X_n \mid \mathcal{G}]\big)$. Trừ đi giá trị hữu hạn $\mathbb{E}[W \mid \mathcal{G}]$.
:::

::: lean prop:cexp-convergence
:::

::: check chk:cexp-properties
1. Cho $X$ và $Z$ độc lập và khả tích. Tìm $\mathbb{E}[X + Z \mid Z]$ và $\mathbb{E}[XZ \mid Z]$.
2. Dùng @thm:cexp-conditional-jensen với $\varphi(x) = x^2$ để chứng minh rằng $\operatorname{Var}(X \mid \mathcal{G}) = \mathbb{E}[X^2 \mid \mathcal{G}] - \mathbb{E}[X \mid \mathcal{G}]^2 \ge 0$ với $X \in L^2$.
3. Tìm $\mathbb{E}[X \mid \mathcal{G}]$ khi $\mathcal{G} = \{\emptyset, \Omega\}$, và khi $\mathcal{G} = \mathcal{F}$.
:::
