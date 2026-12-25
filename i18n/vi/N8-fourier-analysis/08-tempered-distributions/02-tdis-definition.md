---
title: "Không gian các phân bố ôn hòa"
source: content/N8-fourier-analysis/08-tempered-distributions/02-tdis-definition.md
source_hash: "e7eb1bf4"
translator: agent
reviewed_by: ""
---

Một phiếm hàm trên $\mathcal{S}(\mathbb{R}^n)$ chỉ hữu ích khi những thay đổi nhỏ của hàm thử làm giá trị của nó thay đổi ít. Các nửa chuẩn Schwartz $\lVert \varphi \rVert_{\alpha, \beta} = \sup |x^\alpha \partial^\beta \varphi|$ của @eq:ftr-seminorm cho biết thế nào là một thay đổi nhỏ. Với một số nguyên $N \ge 0$, ta gom hữu hạn nửa chuẩn vào
$$ q_N(\varphi) = \sum_{|\alpha| \le N, \, |\beta| \le N} \lVert \varphi \rVert_{\alpha, \beta} . $$ {#eq:tdis-qn}
Khi đó $q_0 \le q_1 \le q_2 \le \cdots$, và $\varphi_k \to \varphi$ trong $\mathcal{S}(\mathbb{R}^n)$ khi và chỉ khi $q_N(\varphi_k - \varphi) \to 0$ với mỗi $N$. Vì $(1 + |x|^2)^m$ là một tổng các bội của các đơn thức $x^{2\alpha}$ với $|\alpha| \le m$, nên có các hằng số $C_m$ với
$$ (1 + |x|^2)^m \, |\partial^\beta \varphi(x)| \le C_m \, q_N(\varphi) , \qquad N \ge \max(2m, |\beta|) . $$ {#eq:tdis-weight}

## Định nghĩa

Cả hai phiếm hàm của Mục 8.1 đều bị chặn bởi một $q_N$. Với delta, $|\varphi(0)| \le \sup |\varphi| = q_0(\varphi)$. Với hằng số $1$ trên $\mathbb{R}$, @eq:tdis-weight với $m = 1$ cho $\big| \int \varphi \big| \le C_1 q_2(\varphi) \int \frac{dx}{1 + x^2} = \pi C_1 q_2(\varphi)$.

::: definition def:tdis-tempered (Phân bố ôn hòa)
Một **phân bố ôn hòa** trên $\mathbb{R}^n$ là một phiếm hàm tuyến tính $T : \mathcal{S}(\mathbb{R}^n) \to \mathbb{C}$ sao cho có một hằng số $C$ và một số nguyên $N \ge 0$ với
$$ |T(\varphi)| \le C \, q_N(\varphi) \qquad \text{với mọi } \varphi \in \mathcal{S}(\mathbb{R}^n) . $$ {#eq:tdis-bound}
Các phân bố ôn hòa trên $\mathbb{R}^n$ tạo thành không gian vectơ $\mathcal{S}'(\mathbb{R}^n)$.
:::

::: lean def:tdis-tempered
:::

Cận này cũng chính là tính liên tục: một phiếm hàm tuyến tính $T$ trên $\mathcal{S}(\mathbb{R}^n)$ là ôn hòa khi và chỉ khi $\varphi_k \to \varphi$ trong $\mathcal{S}(\mathbb{R}^n)$ kéo theo $T(\varphi_k) \to T(\varphi)$. Nếu @eq:tdis-bound đúng, thì $|T(\varphi_k) - T(\varphi)| \le C q_N(\varphi_k - \varphi) \to 0$. Nếu nó sai với mọi cặp $C = N = k$, thì có các $\varphi_k$ với $|T(\varphi_k)| > k \, q_k(\varphi_k)$. Khi đó $q_k(\varphi_k) > 0$, và $\theta_k = \varphi_k / (k \, q_k(\varphi_k))$ có $q_N(\theta_k) \le \frac1k$ với $k \ge N$. Vậy $\theta_k \to 0$, trong khi $|T(\theta_k)| > 1$.

## Phân bố ôn hòa là phân bố

Một phân bố trên $\mathbb{R}^n$, theo nghĩa của @def:lcvx-distribution, là một phiếm hàm tuyến tính $u$ trên $C_c^\infty(\mathbb{R}^n)$ với một cận trên mỗi tập compact $K$. Với các $\varphi$ có giá trong $K$, $|u(\varphi)|$ không vượt quá một hằng số nhân với một chuẩn $p_m(\varphi) = \max_{|\beta| \le m} \sup |\partial^\beta \varphi|$. Ở đây hằng số và $m$ có thể phụ thuộc vào $K$.

::: lemma lem:tdis-dense (Các hàm thử trù mật) {lean="none: Mathlib has no density of test functions in the Schwartz space"}
Cho $\chi \in C_c^\infty(\mathbb{R}^n)$ với $\chi = 1$ trên hình cầu đơn vị, và cho $\varphi \in \mathcal{S}(\mathbb{R}^n)$. Khi đó $\varphi_R(x) = \chi(x/R) \, \varphi(x)$ dần tới $\varphi$ trong $\mathcal{S}(\mathbb{R}^n)$ khi $R \to \infty$.
:::

::: proof
Cho $R \ge 1$. Theo quy tắc Leibniz, $\partial^\beta (\varphi_R - \varphi)$ là $(\chi(x/R) - 1) \, \partial^\beta \varphi$ cộng với một tổng hữu hạn các số hạng $c \, R^{-|\gamma|} (\partial^\gamma \chi)(x/R) \, \partial^{\beta - \gamma} \varphi$ với $0 \ne \gamma \le \beta$. Mọi số hạng này triệt tiêu với $|x| < R$, và các thừa số đầu của chúng bị chặn bởi một hằng số. Với $|x| \ge R$ ta có $1 \le |x|^2 / R^2$. Vậy $|x^\alpha \partial^\beta (\varphi_R - \varphi)(x)|$ không vượt quá $\frac{C}{R^2} \sum_{\gamma \le \beta} |x|^2 |x^\alpha \, \partial^{\gamma} \varphi(x)|$, và đại lượng này không vượt quá $\frac{C'}{R^2} \, q_N(\varphi)$ với $N = |\alpha| + |\beta| + 2$.
:::

Cho $T$ ôn hòa với cận @eq:tdis-bound, và cho $K$ nằm trong hình cầu bán kính $R \ge 1$. Với $\varphi \in C_c^\infty(\mathbb{R}^n)$ có giá trong $K$, $|x^\alpha \partial^\beta \varphi| \le R^N p_N(\varphi)$ khi $|\alpha|, |\beta| \le N$. Vậy $|T(\varphi)| \le C' R^N p_N(\varphi)$, và hạn chế của $T$ trên $C_c^\infty(\mathbb{R}^n)$ là một phân bố. Phép hạn chế không làm mất gì: nếu $T_1 = T_2$ trên $C_c^\infty(\mathbb{R}^n)$, thì $T_1(\varphi) = \lim T_1(\varphi_R) = \lim T_2(\varphi_R) = T_2(\varphi)$ với mỗi $\varphi \in \mathcal{S}(\mathbb{R}^n)$, theo @lem:tdis-dense. Vậy $\mathcal{S}'(\mathbb{R}^n)$ là một không gian con của không gian $\mathcal{D}'(\mathbb{R}^n)$ gồm mọi phân bố, tức lớp nhỏ hơn mà N7 đã báo trước. Các hàm thử bao hàm nhau theo chiều ngược lại: $C_c^\infty(\mathbb{R}^n) \subset \mathcal{S}(\mathbb{R}^n)$. Nhiều hàm thử hơn nghĩa là ít phiếm hàm hơn (@fig:tdis-classes).

::: figure fig:tdis-classes {fig=n8-tdis-classes width=0.9}
Trái: các hàm thử $C_c^\infty$ nằm bên trong không gian Schwartz $\mathcal{S}$, và không gian này chứa hàm Gauss $e^{-\pi x^2}$. Phải: các phiếm hàm lồng nhau theo chiều ngược lại. Mọi phân bố ôn hòa là một phân bố, còn $e^x$ là một phân bố không ôn hòa.
:::

## Ví dụ

Một hàm đo được $g$ với $g \varphi$ khả tích cho mỗi $\varphi \in \mathcal{S}(\mathbb{R}^n)$ cho phiếm hàm
$$ T_g(\varphi) = \int_{\mathbb{R}^n} g(x) \, \varphi(x) \, dx . $$ {#eq:tdis-function}

::: proposition prop:tdis-examples (Các hàm, các độ đo và giá trị chính) {lean="none: thư viện này chỉ có delta và các hàm trong `L^p`, chưa có các độ đo tổng quát và giá trị chính"}
Các đối tượng sau là phân bố ôn hòa.

1. $T_g$, với $g$ đo được sao cho $(1 + |x|^2)^{-m} g$ khả tích với một $m$ nào đó. Điều này bao gồm mọi $g \in L^p(\mathbb{R}^n)$, $1 \le p \le \infty$. Nếu $T_{g_1} = T_{g_2}$, thì $g_1 = g_2$ hầu khắp nơi.
2. $\mu(\varphi) = \int \varphi \, d\mu$, với một độ đo Borel $\mu \ge 0$ có $\int (1 + |x|^2)^{-m} \, d\mu < \infty$ với một $m$ nào đó. Điều này bao gồm mọi độ đo hữu hạn, và delta $\delta_a(\varphi) = \varphi(a)$ tại một điểm $a$.
3. Trên $\mathbb{R}$, giá trị chính $\operatorname{pv} \frac1x$, ánh xạ $\varphi$ tới $\lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x} \, dx = \int_0^\infty \frac{\varphi(x) - \varphi(-x)}{x} \, dx$.
:::

::: proof
Phần 1 và 2. Theo @eq:tdis-weight với $\beta = 0$, $\int |g \varphi| \le C_m \, q_{2m}(\varphi) \int (1 + |x|^2)^{-m} |g| \, dx$. Cận cho $\mu$ cũng như vậy, với $d\mu$ thay cho $|g| \, dx$. Nếu $g \in L^p$, lấy $2m > n$. Khi đó $(1 + |x|^2)^{-m}$ bị chặn và khả tích, theo tọa độ cực (@thm:cvar-polar), nên nó nằm trong $L^{p'}$, và bất đẳng thức Hölder (@thm:lsp-holder) áp dụng được.

Cho $T_{g_1} = T_{g_2}$ và $g = g_1 - g_2$. Khi đó $g$ khả tích trên mỗi hình cầu, và $\int g \varphi = 0$ với mỗi $\varphi \in C_c^\infty(\mathbb{R}^n)$. Với $\chi$ như trong @lem:tdis-dense, hàm khả tích $f = \chi(\cdot/R) \, g$ thỏa mãn $\int f(y) \, \rho_\varepsilon(x - y) \, dy = 0$ với mọi $x$ và mỗi hàm làm trơn $\rho_\varepsilon$ (@def:lsp-mollifier). Các tích chập này dần tới $f$ trong $L^1$ theo @prop:lsp-mollify. Vậy $f = 0$ hầu khắp nơi, và $g = 0$ hầu khắp nơi trên hình cầu bán kính $R$, với mỗi $R$.

Phần 3. Hai tích phân trên $x \ge \varepsilon$ và $x \le -\varepsilon$ cộng lại thành $\int_\varepsilon^\infty \frac{\varphi(x) - \varphi(-x)}{x} \, dx$. Theo định lý giá trị trung bình, áp dụng cho phần thực và phần ảo, hàm dưới dấu tích phân không vượt quá $4 \sup |\varphi'|$ về giá trị tuyệt đối. Với $x \ge 1$ nó không vượt quá $\frac{2}{x^2} \sup |y \varphi(y)|$. Vậy giới hạn tồn tại, và giá trị tuyệt đối của nó không vượt quá $4 \sup |\varphi'| + 2 \sup |y \varphi(y)| \le 4 q_1(\varphi)$.
:::

Theo phần 1 ta có thể viết $g$ thay cho $T_g$, và từ đây trở đi ta làm như vậy. Hàm $\frac1x$ không khả tích gần $0$, nên giá trị chính thế chỗ nó.

::: definition def:tdis-temperate-growth (Độ tăng ôn hòa)
Một **hàm tăng ôn hòa** trên $\mathbb{R}^n$ là một hàm $g : \mathbb{R}^n \to \mathbb{C}$ có đạo hàm mọi cấp sao cho với mỗi đa chỉ số $\beta$ có $C$ và $m$ với
$$ |\partial^\beta g(x)| \le C \, (1 + |x|^2)^m \qquad \text{với mọi } x . $$ {#eq:tdis-temperate}
:::

::: lean def:tdis-temperate-growth
:::

Các số $C$ và $m$ có thể phụ thuộc vào $\beta$. Các đa thức là hàm tăng ôn hòa, và $e^{2\pi i a \cdot x}$ và $(1 + |x|^2)^{s/2}$ với $s$ thực cũng vậy. Hàm $e^{i\pi |x|^2}$ cũng thế, dù các đạo hàm cấp $k$ của nó tăng như $|x|^k$. Hàm $\sin(e^x)$ trên $\mathbb{R}$ trơn và bị chặn, nhưng đạo hàm $e^x \cos(e^x)$ của nó không bị chặn bởi một đa thức nào. Vậy nó không phải là hàm tăng ôn hòa. Mỗi hàm tăng ôn hòa là một phân bố ôn hòa, theo phần 1 của @prop:tdis-examples.

## Một phân bố không ôn hòa

Hàm $e^x$ khả tích trên các khoảng bị chặn, nên $u(\varphi) = \int e^x \varphi(x) \, dx$ là một phân bố trên $\mathbb{R}$. Ta chứng tỏ rằng không có phân bố ôn hòa nào trùng với $u$ trên $C_c^\infty(\mathbb{R})$. Một mở rộng ôn hòa của $u$ không nhất thiết được cho bởi tích phân. Vì thế ta cần các hàm thử trong $C_c^\infty(\mathbb{R})$ phá vỡ mọi cận @eq:tdis-bound.

Cho $\psi \in C_c^\infty(\mathbb{R})$ với $\psi \ge 0$, $\psi \ne 0$ và có giá trong $[0, 1]$, và đặt $\varphi_k(x) = e^{-k/2} \psi(x - k)$ với $k = 1, 2, \dots$. Trên giá này $|x| \le k + 1$, nên $q_N(\varphi_k) \le C_N e^{-k/2} (k + 1)^N \to 0$ với mỗi $N$. Vậy $\varphi_k \to 0$ trong $\mathcal{S}(\mathbb{R})$. Nhưng
$$ u(\varphi_k) = e^{-k/2} \int e^x \psi(x - k) \, dx = e^{k/2} \int_0^1 e^x \psi(x) \, dx \to \infty . $$ {#eq:tdis-not-tempered}
Một $T$ ôn hòa với $T = u$ trên $C_c^\infty(\mathbb{R})$ sẽ có $T(\varphi_k) \to 0$. @fig:tdis-not-tempered vẽ trường hợp $\psi(x) = e^{4 - 1/(x(1 - x))}$ trên $(0, 1)$, với $\int_0^1 e^x \psi = 0.6389$. Các giá trị $u(\varphi_k)$ với $k = 2, 4, 6, 8$ là $1.7367$, $4.7207$, $12.8323$ và $34.8818$.

::: figure fig:tdis-not-tempered {fig=n8-tdis-not-tempered width=0.95}
Trái: các hàm thử $\varphi_k(x) = e^{-k/2} \psi(x - k)$ với $k = 0, \dots, 4$, có độ cao $e^{-k/2}$. Phải: các tích $e^x \varphi_k(x)$, có diện tích $u(\varphi_k)$ tăng như $e^{k/2}$.
:::

Giá trị lớn không phải là lý do duy nhất để thất bại, và độ lớn có thể bị sự dao động che đi. @exr:tdis-not-tempered chứng tỏ rằng $e^x \cos(e^x)$ là ôn hòa, dù nó lớn bằng $e^x$ tại nhiều điểm.

::: check chk:tdis-definition
1. Tìm $C$ và $N$ trong @eq:tdis-bound cho $T(\varphi) = \varphi'(2)$ trên $\mathbb{R}$.
2. $\log |x|$ có phải là một phân bố ôn hòa trên $\mathbb{R}$ không?
3. $e^{-x}$, $x \in \mathbb{R}$, có phải là hàm tăng ôn hòa không? Còn $e^{ix^3}$ thì sao?
:::
