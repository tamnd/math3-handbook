---
title: Định nghĩa tổng quát
source: content/P1-probability/08-conditional-expectation/06-ce-general.md
source_hash: "e889cb8f"
translator: agent
reviewed_by: ""
---

Các Mục 1 đến 3 bao quát hai trường hợp: $X$ rời rạc, hoặc $(X, Y)$ có mật độ đồng thời. Nhiều cặp không thuộc trường hợp nào. Trong phản ví dụ của Mục 2, $X$ đều trên $(0, 1)$ và $Y = X$; cặp này không có mật độ đồng thời. Hoặc cho một thời gian chờ là $W = \max(U, \frac12)$ với $U$ đều trên $(0, 1)$: nó có giá trị $\frac12$ với xác suất $\frac12$ và một mật độ ở trên $\frac12$, nên nó không rời rạc cũng không liên tục. Ta vẫn muốn có $\mathbb{E}[Y \mid X]$ trong những trường hợp như vậy, và ta muốn nó giữ các quy tắc của Mục 3 đến 5.

Quy tắc tháp chỉ đường. Lấy $h = \mathbf{1}_B$, hàm chỉ thị của một tập Borel $B$, trong @thm:tower-rule. Khi đó $h(X) = \mathbf{1}_{\{X \in B\}}$, và định lý nói rằng
$$ \mathbb{E}\big[Y \, \mathbf{1}_{\{X \in B\}}\big] = \mathbb{E}\big[g(X) \, \mathbf{1}_{\{X \in B\}}\big] \quad \text{với mọi tập Borel } B . $$
Nói bằng lời: trên mỗi biến cố mà $X$ có thể quyết định, biến $g(X)$ có cùng tổng như $Y$. Với $X$ rời rạc và $B = \{x\}$, điều này là $\mathbb{E}[Y \mathbf{1}_{\{X = x\}}] = g(x) \, p_X(x)$, lại chính là định nghĩa của $g(x)$. Vậy tính chất này đúng trong cả hai trường hợp của ta, và nó có nghĩa với mọi cặp. Kolmogorov đã lấy nó làm định nghĩa năm 1933 [@kolmogorov1933, Chapter V].

## Định nghĩa và định lý

::: definition def:ce-general (Kỳ vọng có điều kiện tổng quát)
Cho $X$ là một biến ngẫu nhiên, và cho $Y$ là một biến ngẫu nhiên khả tích (@def:expectation-general). Một biến ngẫu nhiên $Z$ là một kỳ vọng có điều kiện của $Y$ khi biết $X$ khi

1. $Z = g(X)$ với một hàm Borel $g$, và $Z$ khả tích, và
2. $\mathbb{E}[Y \, \mathbf{1}_{\{X \in B\}}] = \mathbb{E}[Z \, \mathbf{1}_{\{X \in B\}}]$ với mọi tập Borel $B$.

Một $Z$ như vậy cũng được gọi là một phiên bản của $\mathbb{E}[Y \mid X]$.
:::

::: theorem thm:conditional-expectation-exists (Sự tồn tại và duy nhất của kỳ vọng có điều kiện)
Cho $X$ là một biến ngẫu nhiên, và cho $Y$ khả tích. Khi đó tồn tại một kỳ vọng có điều kiện của $Y$ khi biết $X$. Hai kỳ vọng có điều kiện như vậy bằng nhau với xác suất 1. Khi $X$ rời rạc hoặc $(X, Y)$ có mật độ đồng thời, biến $\mathbb{E}[Y \mid X]$ của @def:conditional-expectation là một trong số chúng.
:::

::: proof
Ta chứng minh tính duy nhất và câu cuối; sự tồn tại được chứng minh trong N6, bằng định lý Radon và Nikodym, và một lần nữa trong Tập P3. Cho $Z_1 = g_1(X)$ và $Z_2 = g_2(X)$ cùng thỏa định nghĩa, và cho $B = \{x : g_1(x) > g_2(x)\}$, một tập Borel. Tính chất 2 cho $Z_1$ và $Z_2$ cho
$$ \mathbb{E}\big[(Z_1 - Z_2) \, \mathbf{1}_{\{X \in B\}}\big] = \mathbb{E}\big[Y \, \mathbf{1}_{\{X \in B\}}\big] - \mathbb{E}\big[Y \, \mathbf{1}_{\{X \in B\}}\big] = 0 . $$
Biến $D = (Z_1 - Z_2) \mathbf{1}_{\{X \in B\}}$ không âm và có kỳ vọng 0. Theo bất đẳng thức Markov (@thm:markov-inequality), $\mathbb{P}(D \ge \frac1n) \le n \, \mathbb{E}[D] = 0$ với mọi $n$, và theo tính liên tục của xác suất, $\mathbb{P}(D > 0) = 0$. Nhưng $D > 0$ đúng khi $Z_1 > Z_2$. Vậy $\mathbb{P}(Z_1 > Z_2) = 0$, và tương tự $\mathbb{P}(Z_2 > Z_1) = 0$.

Với câu cuối, $\mathbb{E}[Y \mid X] = g(X)$ là một hàm Borel của $X$, và tính chất 2 là trường hợp $h = \mathbf{1}_B$ của @thm:tower-rule, như ta đã thấy ở trên.
:::

::: lean thm:conditional-expectation-exists
:::

Tính duy nhất có cái giá của nó. Một kỳ vọng có điều kiện chỉ được xác định sai khác một biến cố có xác suất 0. Vậy ta có thể thay đổi $g$ trên một tập $B$ với $\mathbb{P}(X \in B) = 0$, và ta được một phiên bản khác của $\mathbb{E}[Y \mid X]$. Đây là lý do ta có thể đặt $g(x) = 0$ ở chỗ $f_X(x) = 0$ trong Mục 3. Các đẳng thức giữa các kỳ vọng có điều kiện, như $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$ với $X$ và $Y$ độc lập, đúng với xác suất 1, không phải tại mọi kết cục.

::: example ex:ce-general-examples (Các kỳ vọng có điều kiện từ định nghĩa)
1. Nếu $Y = h(X)$ với một hàm Borel $h$ và $Y$ khả tích thì $Z = h(X)$ thỏa cả hai tính chất, nên $\mathbb{E}[Y \mid X] = Y$. Điều này bao gồm cặp $Y = X$ ở phần mở đầu, vốn không có mật độ đồng thời.
2. Cho $X$ là hằng số, $X = c$. Khi đó $\{X \in B\}$ là $\Omega$ hoặc $\emptyset$, và tính chất 2 chỉ nói rằng $\mathbb{E}[Z] = \mathbb{E}[Y]$. Một hàm của một hằng số là một hằng số, nên $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$. Một hằng số không cho bạn biết gì.
3. Cho $W = \max(U, \frac12)$ như ở phần mở đầu, và $Y = U$. Biến $g(W)$ với $g(w) = w$ khi $w > \frac12$ và $g(\frac12) = \frac14$ là một phiên bản của $\mathbb{E}[U \mid W]$. Trên $\{W > \frac12\}$ ta biết $U = W$, và trên $\{W = \frac12\}$ biến $U$ đều trên $(0, \frac12)$ với kỳ vọng $\frac14$. @exr:ce-general-check yêu cầu bạn kiểm tra tính chất 2.
:::

Định nghĩa cũng giải thích lấy điều kiện có nghĩa là gì. Tính chất 2 chỉ dùng $X$ thông qua các biến cố $\{X \in B\}$. Các biến cố này tạo thành một σ-đại số, σ-đại số $\sigma(X)$ của thông tin mà $X$ cho. Vậy $\mathbb{E}[Y \mid X]$ phụ thuộc vào thông tin của $X$, không phụ thuộc vào các giá trị của nó: $\mathbb{E}[Y \mid X] = \mathbb{E}[Y \mid 2X + 1]$, vì $X$ và $2X + 1$ quyết định cùng những biến cố. Tổng quát, người ta lấy điều kiện theo một σ-đại số $\mathcal{G}$ nằm trong $\mathcal{F}$: $\mathbb{E}[Y \mid \mathcal{G}]$ là biến $Z$ có các biến cố $\{Z \le z\}$ thuộc $\mathcal{G}$ và có $\mathbb{E}[Y \mathbf{1}_G] = \mathbb{E}[Z \mathbf{1}_G]$ với mọi $G \in \mathcal{G}$. Joseph Doob đã xây dựng lý thuyết martingale trên dạng này trong cuốn sách năm 1953 của ông [@doob1953], và Tập P3 sẽ tiếp tục nó. Với $\mathbb{E}[Y^2] < \infty$, sự tồn tại là phép chiếu của Mục 5 trong một không gian vô hạn chiều, như @rem:ce-link-a1 gợi ý.

## Lấy điều kiện theo một biến cố có xác suất 0

Định nghĩa tổng quát không chia cho thứ gì cả, và giá trị $g(x)$ của nó tại một điểm $x$ với $\mathbb{P}(X = x) = 0$ không được xác định: phiên bản nào cũng có thể thay đổi nó ở đó. Nhận xét sau cho thấy đây không phải là một chi tiết kỹ thuật.

::: remark rem:ce-borel-kolmogorov (Nghịch lý Borel và Kolmogorov)
Chọn một điểm đều trên bề mặt Trái Đất, một mặt cầu. Khi biết nó nằm trên một đường tròn lớn cố định, phân phối của nó trên đường tròn là gì? Tính đối xứng nói là đều. Émile Borel đã bàn về câu hỏi này năm 1909 [@borel1909elements], và năm 1933 Kolmogorov đã giải thích nghịch lý [@kolmogorov1933, Chapter V]: câu trả lời phụ thuộc vào cách mô tả đường tròn.

Mô tả điểm bằng kinh độ $\Lambda \in [-\pi, \pi)$ và vĩ độ $\Phi \in [-\frac{\pi}{2}, \frac{\pi}{2}]$ của nó. Diện tích của một mảnh nhỏ là $\cos \varphi \, d\lambda \, d\varphi$ trên mặt cầu bán kính 1, với tổng diện tích $4\pi$. Vậy cặp này có mật độ $\frac{1}{4\pi} \cos \varphi$, kinh độ phân phối đều, và vĩ độ có mật độ $\frac12 \cos \varphi$.

Trước hết lấy xích đạo, $\{\Phi = 0\}$. Theo @def:conditional-density, $f_{\Lambda \mid \Phi}(\lambda \mid 0) = \frac{1/(4\pi)}{1/2} = \frac{1}{2\pi}$: điểm phân phối đều trên xích đạo. Tiếp theo lấy đường tròn lớn đi qua hai cực, gồm các kinh tuyến $\Lambda = 0$ và $\Lambda = -\pi$. Khi biết $\Lambda = 0$, mật độ có điều kiện của vĩ độ là $\frac{\cos \varphi/(4\pi)}{1/(2\pi)} = \frac12 \cos \varphi$, và điều tương tự đúng trên nửa kia. Vậy trên đường tròn lớn này, điểm không phân phối đều: nó nằm gần xích đạo thường xuyên hơn gần hai cực.

@fig:ce-paradox cho thấy vì sao. Lấy điều kiện theo $\Phi = 0$ là giới hạn của việc lấy điều kiện theo một dải $|\Phi| < \varepsilon$, có cùng bề rộng khắp vòng. Lấy điều kiện theo các kinh tuyến là giới hạn của việc lấy điều kiện theo một cặp múi $|\Lambda| < \varepsilon$ hoặc $|\Lambda + \pi| < \varepsilon$, vốn rộng ở xích đạo và hẹp ở hai cực. Biến cố “điểm nằm trên đường tròn lớn này” có xác suất 0, và hai cách mô tả tiến đến nó qua những biến cố khác nhau. Một phân phối có điều kiện khi biết một biến cố có xác suất 0 tự nó không có nghĩa; nó cần biến ngẫu nhiên mà ta biết được giá trị.
:::

::: figure fig:ce-paradox {fig=p1-conditioning-paradox width=1}
Nghịch lý Borel và Kolmogorov. (a) Một dải vĩ độ $|\Phi| < \varepsilon$ quanh xích đạo có cùng bề rộng khắp vòng, và ở giới hạn, điểm phân phối đều trên đường tròn. (b) Một cặp múi kinh độ quanh một đường tròn lớn đi qua hai cực thì rộng ở xích đạo và hẹp ở hai cực. (c) Hai mật độ có điều kiện dọc theo đường tròn lớn, theo góc $\psi$ tính từ xích đạo: $\frac{1}{2\pi}$ cho dải và $\frac14 |\cos \psi|$ cho các múi.
:::

::: pitfall pit:ce-condition-on-variable (Lấy điều kiện theo một biến, không theo một biến cố có xác suất không)
Khi $\mathbb{P}(X = x) = 0$, cụm từ “khi biết $X = x$” thuộc về biến $X$, không thuộc về biến cố $\{X = x\}$. Nếu hai biến $X$ và $X'$ có $\{X = x\} = \{X' = x'\}$, các phân phối khi biết $X = x$ và khi biết $X' = x'$ vẫn có thể khác nhau. Trước khi lấy điều kiện theo một giá trị chính xác của một đại lượng liên tục, hãy nói rõ bạn đo biến nào.
:::

::: check chk:ce-general
1. Cho $X$ rời rạc. Hãy chứng minh rằng tính chất 2 của @def:ce-general với mọi tập $B = \{x\}$ cho $g(x) = \mathbb{E}[Y \mid X = x]$ khi $p_X(x) > 0$.
2. Hãy giải thích vì sao $\mathbb{E}[Y \mid X] = \mathbb{E}[Y \mid X^3]$, nhưng $\mathbb{E}[Y \mid X]$ và $\mathbb{E}[Y \mid X^2]$ có thể khác nhau.
3. Trong nhận xét, hãy tìm xác suất để điểm nằm trong dải $|\Phi| < \varepsilon$, và trong các múi.
:::
