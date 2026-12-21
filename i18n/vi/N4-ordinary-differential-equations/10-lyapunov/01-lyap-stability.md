---
title: "Điểm cân bằng ổn định và không ổn định"
source: content/N4-ordinary-differential-equations/10-lyapunov/01-lyap-stability.md
source_hash: "4b6ec4df"
translator: agent
reviewed_by: ""
---

Một điểm cân bằng là một nghiệm không chuyển động. Câu hỏi của chương này là điều gì xảy ra với các nghiệm xuất phát gần nó. Chương 1 trả lời câu hỏi này cho một phương trình bằng dấu của $f$ trên đường pha (@thm:foe-phase-line), và Chương 2 trả lời nó cho các hệ tuyến tính bằng các trị riêng. Mục này phát biểu các định nghĩa cho một hệ tổng quát và chỉ ra bằng ví dụ rằng hai tính chất tự nhiên, ở lại gần và quay trở về, là khác nhau. Trong chương này $\mathbf{f}$ thuộc lớp $C^1$ trên một tập mở $W \subseteq \mathbb{R}^n$, và $\mathbf{p} \in W$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ (@eq:exu-autonomous), nên $\mathbf{f}(\mathbf{p}) = \mathbf{0}$. Ta viết $\varphi_t$ cho dòng (@def:exu-flow), $\lVert \cdot \rVert$ cho chuẩn Euclid, và $B_r = \{ \mathbf{x} : \lVert \mathbf{x} - \mathbf{p} \rVert < r \}$ cho hình cầu mở tâm $\mathbf{p}$.

## Các định nghĩa

::: definition def:lyap-stable (Điểm cân bằng ổn định)
Điểm $\mathbf{p}$ là một **điểm cân bằng ổn định** nếu với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho mọi $\boldsymbol{\xi} \in B_\delta$ có một nghiệm xác định với mọi $t \ge 0$, thỏa mãn
$$ \lVert \varphi_t(\boldsymbol{\xi}) - \mathbf{p} \rVert < \varepsilon \qquad \text{với mọi } t \ge 0 . $$ {#eq:lyap-stable}
Một điểm cân bằng không ổn định được gọi là một **điểm cân bằng không ổn định**.
:::

::: lean def:lyap-stable
:::

Một số sách nói “ổn định theo nghĩa Lyapunov”. Định nghĩa đòi hỏi điều kiện với mỗi $\varepsilon$, nhỏ hay lớn. Chỉ cần kiểm tra nó với $\varepsilon$ nhỏ, vì một $\delta$ dùng được cho $\varepsilon$ cũng dùng được cho mọi số lớn hơn. Không ổn định nghĩa là phủ định: có một $\varepsilon > 0$ sao cho mọi hình cầu $B_\delta$ chứa một điểm mà nghiệm của nó rời khỏi $B_\varepsilon$ tại một thời điểm $t \ge 0$ nào đó, hoặc không còn tồn tại. Chỉ cần một nghiệm rời đi, kể cả khi mọi nghiệm khác ở lại.

::: definition def:lyap-asymptotic (Điểm cân bằng ổn định tiệm cận)
Điểm $\mathbf{p}$ là một **điểm cân bằng ổn định tiệm cận** nếu nó ổn định và có một $\eta > 0$ sao cho $\varphi_t(\boldsymbol{\xi}) \to \mathbf{p}$ khi $t \to \infty$ với mọi $\boldsymbol{\xi} \in B_\eta$.
:::

::: lean def:lyap-asymptotic
:::

Riêng điều kiện thứ hai nói rằng $\mathbf{p}$ hút các điểm ở gần nó. Với một hệ tuyến tính $\mathbf{x}' = A\mathbf{x}$, A1 gọi hệ là ổn định khi mọi nghiệm dần tới $\mathbf{0}$ (@def:stable). Theo ngôn ngữ của chương này, điều đó nói rằng $\mathbf{0}$ là một điểm cân bằng ổn định tiệm cận. Theo @cor:jor-stability, điều này xảy ra đúng khi mọi trị riêng của $A$ có phần thực âm.

@fig:lyap-definitions cho thấy ba trường hợp. Trong mỗi khung, đường tròn nét đứt có bán kính $\varepsilon$, và hình tròn tô đậm có bán kính $\delta$.

::: figure fig:lyap-definitions {fig=n4-lyap-definitions width=1.0}
(a) Tâm $x_1' = x_2$, $x_2' = -4 x_1$: các quỹ đạo là các ellipse $4 x_1^2 + x_2^2 = c$, và một nghiệm xuất phát trong hình tròn bán kính $\delta = \varepsilon/2$ ở lại trong hình tròn bán kính $\varepsilon$. (b) Điểm tiêu ổn định $x_1' = -\frac14 x_1 + x_2$, $x_2' = -x_1 - \frac14 x_2$: nghiệm ở gần $\mathbf{0}$ và dần tới nó. (c) Hệ của @ex:lyap-attract: mọi quỹ đạo trừ gốc tọa độ đều dần tới điểm cân bằng $(1, 0)$, nhưng quỹ đạo xuất phát hơi phía trên nó chạy một vòng quanh đường tròn.
:::

## Các ví dụ tuyến tính

::: example ex:lyap-linear-cases (Các hệ tuyến tính phẳng)
Cho $\mathbf{x}' = A\mathbf{x}$ với một ma trận thực $2 \times 2$ $A$, như trong @thm:lsys-classification.

1. Nếu cả hai trị riêng có phần thực âm (một điểm nút hoặc điểm tiêu ổn định), thì $\mathbf{0}$ ổn định tiệm cận. Cận $\lVert e^{tA} \rVert \le M$ với $t \ge 0$ cho tính ổn định với $\delta = \varepsilon / M$.
2. Nếu $A$ có các trị riêng $\pm i\omega$ với $\omega > 0$ (một tâm), các quỹ đạo là các ellipse quanh $\mathbf{0}$. Các nghiệm bị chặn bởi một hằng số nhân với độ lớn ban đầu của chúng, nên $\mathbf{0}$ ổn định. Không nghiệm nào ngoài $\mathbf{0}$ dần tới $\mathbf{0}$, nên nó không ổn định tiệm cận.
3. Nếu một trị riêng $\lambda$ là số thực dương, với vectơ riêng $\mathbf{v}$, thì $\varphi_t(s\mathbf{v}) = s e^{\lambda t} \mathbf{v}$ rời khỏi mọi hình cầu, dù $s \ne 0$ nhỏ đến đâu. Vậy $\mathbf{0}$ không ổn định. Trường hợp này bao gồm điểm yên ngựa và điểm nút không ổn định.
:::

Với một hệ phi tuyến, Chương 9 so sánh $\mathbf{f}$ gần $\mathbf{p}$ với tuyến tính hóa $A = D\mathbf{f}(\mathbf{p})$ của nó. Định lý của chương đó về các điểm cân bằng hút nói rằng $\mathbf{p}$ ổn định tiệm cận khi mọi trị riêng của $A$ có phần thực âm. Khi một trị riêng có phần thực dương, $\mathbf{p}$ không ổn định. Khi các trị riêng nằm trên trục ảo, tuyến tính hóa không quyết định được. Chẳng hạn, $x' = -x^3$ và $x' = x^3$ có cùng tuyến tính hóa $x' = 0$ tại $0$. Đường pha cho thấy $0$ ổn định tiệm cận với phương trình thứ nhất và không ổn định với phương trình thứ hai. Các hàm Lyapunov quyết định được những trường hợp như vậy trong mặt phẳng và trong $\mathbb{R}^n$, nơi không có đường pha.

## Hút thôi là chưa đủ

Trong số chiều một, một điểm cân bằng hút mọi điểm ở gần nó thì ổn định. Trong mặt phẳng điều này sai.

::: example ex:lyap-attract (Hút nhưng không ổn định)
Trên $W = \mathbb{R}^2 \setminus \{\mathbf{0}\}$ xét hệ có dạng trong tọa độ cực
$$ r' = r (1 - r) , \qquad \theta' = \sin^2 (\theta / 2) . $$ {#eq:lyap-attract}
Trong các tọa độ $x_1 = r\cos\theta$, $x_2 = r\sin\theta$ hệ là $x_1' = (1 - r) x_1 - \frac12 (r - x_1) x_2 / r$, $x_2' = (1 - r) x_2 + \frac12 (r - x_1) x_1 / r$, vì $\sin^2(\theta/2) = \frac12 (1 - \cos\theta)$. Vế phải thuộc lớp $C^1$ trên $W$. Điểm cân bằng duy nhất của nó là $\mathbf{p} = (1, 0)$, tại đó $r = 1$ và $\theta = 0$.

Mọi nghiệm đều dần tới $\mathbf{p}$. Bán kính thỏa mãn $r' = r(1 - r)$, nên $r(t) \to 1$ khi $r(0) > 0$. Góc có $\theta' \ge 0$, và các điểm cân bằng của phương trình góc là các bội của $2\pi$. Nếu $\theta(0) \in (0, 2\pi)$, góc tăng tới $2\pi$ theo @thm:foe-phase-line, và nếu $\theta(0) = 0$ thì nó giữ nguyên bằng $0$. Trong cả hai trường hợp $\varphi_t(\boldsymbol{\xi}) \to (1, 0)$.

Nhưng $\mathbf{p}$ không ổn định. Lấy $\varepsilon = 1$ và một $\delta > 0$ bất kỳ, và xuất phát tại $r = 1$ với một góc nhỏ $\theta(0) \in (0, \delta)$. Nghiệm ở lại trên đường tròn đơn vị, và góc của nó tăng từ $\theta(0)$ tới $2\pi$. Trên đường đi nó qua góc $\pi$, tức điểm $(-1, 0)$, cách $\mathbf{p}$ một khoảng $2$.
:::

Khung (c) của @fig:lyap-definitions cho thấy dòng này. Trong định nghĩa tính ổn định tiệm cận, cả hai điều kiện đều cần thiết. Vinograd đã đưa ra một ví dụ cùng loại trên toàn mặt phẳng, với gốc tọa độ là điểm cân bằng duy nhất. Những ví dụ như vậy hiếm gặp trong ứng dụng, nhưng chúng cho thấy một chứng minh tính ổn định tiệm cận cũng phải chứng minh cả tính ổn định.

::: check chk:lyap-stability
1. $0$ có phải là một điểm cân bằng ổn định của $x' = 0$ không? Nó có ổn định tiệm cận không?
2. Chứng tỏ rằng $0$ là một điểm cân bằng không ổn định của $x' = x^2$, mặc dù mọi nghiệm xuất phát tại một điểm $\xi < 0$ đều dần tới $0$.
3. Với những số thực $a$ nào thì $\mathbf{0}$ là một điểm cân bằng ổn định của $x_1' = a x_1$, $x_2' = -x_2$? Với những $a$ nào thì nó ổn định tiệm cận?
:::
