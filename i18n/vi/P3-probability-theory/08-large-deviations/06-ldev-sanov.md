---
title: Entropy tương đối và định lý Sanov
source: content/P3-probability-theory/08-large-deviations/06-ldev-sanov.md
source_hash: "8fe2f801"
translator: agent
reviewed_by: ""
---

Định lý Cramér nói về trung bình của một mẫu. Với một biến nhận hữu hạn giá trị, ta có thể hỏi nhiều hơn: cả một bộ tần suất có khả năng xảy ra đến mức nào? Câu trả lời lại có dạng mũ, và số mũ là entropy tương đối. Chứng minh chỉ đếm các dãy, hoàn toàn không dùng phép nghiêng.

## Tần suất của một con xúc xắc

Gieo một con xúc xắc cân đối $n$ lần, và ghi lại tỉ lệ của mỗi mặt. Hình (a) của @fig:ldev-sanov vẽ sáu tỉ lệ này cho $20$ lần chạy với mỗi độ dài $n = 30$, $300$ và $3000$. Theo luật số lớn, chúng tiến tới $\frac16$, và độ phân tán co lại như $1/\sqrt{n}$. Một bộ tần suất xa bộ tần suất đều, chẳng hạn một phần ba số lần gieo ra mặt sáu, trở nên hiếm theo cấp mũ.

::: figure fig:ldev-sanov {fig=p3-ldev-sanov width=1.0 panels=2}
Phân phối thực nghiệm của một con xúc xắc cân đối. (a) Tỉ lệ của các mặt $1, \ldots, 6$ trong $20$ lần chạy với mỗi độ dài $n = 30$, $300$ và $3000$ (hạt giống numpy $8$), mỗi độ dài một màu, nối bằng các đoạn thẳng; đường nét đứt là $\frac16$. (b) Số mũ $-\frac1n \log \mathbb{P}(S_n \ge 4n)$ với tổng $S_n$ của $n$ con xúc xắc (các chấm), được tính chính xác, so với giới hạn $0.043253$ (đường thẳng), là entropy tương đối của con xúc xắc nghiêng của @fig:ldev-tilting.
:::

Cho $A = \{1, \ldots, k\}$ là một bảng chữ cái hữu hạn, và cho $X_1, X_2, \ldots$ độc lập cùng phân phối với phân phối $\mu$ trên $A$, trong đó $\mu_a > 0$ với mỗi $a$. Ta coi một phân phối trên $A$ như một vectơ trong đơn hình $\Delta = \{\nu \in \mathbb{R}^k : \nu_a \ge 0, \ \sum_a \nu_a = 1\}$.

::: definition def:ldev-type (Kiểu)
Kiểu của một dãy $x = (x_1, \ldots, x_n) \in A^n$ là phân phối $L(x)$ trên $A$ với các khối lượng $L(x)_a = \#\{i : x_i = a\}/n$. Một phân phối $\nu$ trên $A$ là một kiểu độ dài $n$ nếu mỗi $n\nu_a$ là một số nguyên. Lớp kiểu của nó là $T_n(\nu) = \{x \in A^n : L(x) = \nu\}$. Phân phối thực nghiệm của mẫu là $L_n = L(X_1, \ldots, X_n)$.
:::

::: lean def:ldev-type
:::

## Entropy tương đối

::: definition def:ldev-relative-entropy (Entropy tương đối)
Cho $\nu$ và $\mu$ là các phân phối trên $A$. **Entropy tương đối** của $\nu$ đối với $\mu$ là
$$ H(\nu \mid \mu) = \sum_{a \in A} \nu_a \log \frac{\nu_a}{\mu_a} , $$
với $0 \log 0 = 0$, và $H(\nu \mid \mu) = \infty$ nếu $\nu_a > 0 = \mu_a$ với một $a$ nào đó. Với các phân phối trên một không gian bất kỳ, $H(\nu \mid \mu) = \int \log \frac{d\nu}{d\mu} \, d\nu$ nếu $\nu$ có hàm mật độ đối với $\mu$ (@thm:radn-radon-nikodym), và bằng $\infty$ trong trường hợp ngược lại.
:::

::: lean def:ldev-relative-entropy
:::

Với hai đồng xu, $H$ của đồng xu có xác suất ra mặt ngửa $x$ đối với đồng xu cân đối là $I(x)$ của @eq:ldev-coin-rate. Nói chung $H(\nu \mid \mu) \ne H(\mu \mid \nu)$, và @chk:ldev-sanov yêu cầu bạn tìm một ví dụ.

::: proposition prop:ldev-gibbs (Bất đẳng thức Gibbs)
Cho $\nu$ và $\mu$ là các phân phối trên $A$.

1. $H(\nu \mid \mu) \ge 0$, dấu bằng chỉ xảy ra khi $\nu = \mu$.
2. Cho $f : A \to \mathbb{R}$, cho $\theta \in \mathbb{R}$, cho $\Lambda(\theta) = \log \sum_a \mu_a e^{\theta f(a)}$, và cho $\mu_\theta$ là phân phối nghiêng với các khối lượng $\mu_a e^{\theta f(a) - \Lambda(\theta)}$. Khi đó
$$ H(\nu \mid \mu) = \theta \sum_a \nu_a f(a) - \Lambda(\theta) + H(\nu \mid \mu_\theta) . $$ {#eq:ldev-gibbs}
:::

::: proof
1. Nếu $H(\nu \mid \mu) = \infty$ thì không có gì phải chứng minh. Ngược lại, đặt $B = \{a : \nu_a > 0\}$. Vì $\log t \le t - 1$, với dấu bằng chỉ tại $t = 1$,
$$ -H(\nu \mid \mu) = \sum_{a \in B} \nu_a \log \frac{\mu_a}{\nu_a} \le \sum_{a \in B} \nu_a \Big( \frac{\mu_a}{\nu_a} - 1 \Big) = \sum_{a \in B} \mu_a - 1 \le 0 . $$
Dấu bằng đòi hỏi $\mu_a = \nu_a$ với mỗi $a \in B$, và khi đó $\sum_{a \in B} \mu_a = 1$, nên $\mu = \nu$.
2. Các phân phối $\mu$ và $\mu_\theta$ gán khối lượng dương cho cùng các chữ cái, nên hai vế cùng lúc là vô hạn. Ngược lại, với mỗi $a$ có $\nu_a > 0$,
$\log \frac{\nu_a}{\mu_a} = \log \frac{\nu_a}{\mu_\theta(a)} + \theta f(a) - \Lambda(\theta)$. Nhân với $\nu_a$ và cộng theo $a$.
:::

::: lean prop:ldev-gibbs
:::

## Phương pháp kiểu

Xác suất của một dãy chỉ phụ thuộc vào kiểu của nó. Đếm các dãy thuộc mỗi kiểu cho ta các cận chặt; đây là **phương pháp kiểu**.

::: proposition prop:ldev-types-count (Đếm kiểu)
1. Có $\binom{n + k - 1}{k - 1}$ kiểu độ dài $n$ trên $k$ chữ cái, và số này không quá $(n + 1)^k$.
2. Cho $\nu$ là một kiểu độ dài $n$, và cho $x \in T_n(\nu)$. Khi đó $\mathbb{P}\big((X_1, \ldots, X_n) = x\big) = e^{-n(h(\nu) + H(\nu \mid \mu))}$, trong đó $h(\nu) = -\sum_a \nu_a \log \nu_a$.
3. Với mỗi kiểu $\nu$ độ dài $n$,
$$ (n + 1)^{-k} \, e^{-n H(\nu \mid \mu)} \le \mathbb{P}(L_n = \nu) \le e^{-n H(\nu \mid \mu)} . $$ {#eq:ldev-types}
:::

::: proof
1. Một kiểu là một cách chọn các số đếm $n_1, \ldots, n_k \ge 0$ có tổng bằng $n$, và phép đếm sao và vạch cho $\binom{n + k - 1}{k - 1}$. Mỗi số đếm nằm trong $\{0, \ldots, n\}$, nên có không quá $(n + 1)^k$ cách chọn.
2. Dãy có $n\nu_a$ chữ cái $a$, nên xác suất của nó là $\prod_a \mu_a^{n\nu_a} = \exp\big(n \sum_a \nu_a \log \mu_a\big)$, và $\sum_a \nu_a \log \mu_a = -h(\nu) - H(\nu \mid \mu)$.
3. Viết $\mathbb{P}^\nu$ cho xác suất mà theo đó các $X_i$ độc lập cùng phân phối với phân phối $\nu$. Phần 2, áp dụng cho $\mu$ và cho $\nu$ thay vào chỗ $\mu$, cho
$$ \mathbb{P}(L_n = \nu) = \# T_n(\nu) \, e^{-n h(\nu)} e^{-n H(\nu \mid \mu)} = \mathbb{P}^\nu(L_n = \nu) \, e^{-n H(\nu \mid \mu)} . $$
Cận trên suy ra từ $\mathbb{P}^\nu(L_n = \nu) \le 1$. Với cận dưới, ta chứng minh rằng $\nu$ là kiểu có khả năng xảy ra cao nhất dưới $\mathbb{P}^\nu$. Cho $\nu'$ là một kiểu khác độ dài $n$, và viết $m_a = n\nu_a$ và $l_a = n\nu'_a$. Khi đó
$$ \frac{\mathbb{P}^\nu(L_n = \nu')}{\mathbb{P}^\nu(L_n = \nu)} = \prod_a \frac{m_a!}{l_a!} \, \nu_a^{\,l_a - m_a} . $$
Với các số nguyên $m, l \ge 0$, $m!/l! \le m^{m - l}$, vì nó là một tích của $m - l$ thừa số không quá $m$ khi $m \ge l$, và là nghịch đảo của một tích của $l - m$ thừa số lớn hơn $m$ khi $m < l$. Vậy tỉ số không quá $\prod_a (n\nu_a)^{m_a - l_a} \nu_a^{l_a - m_a} = n^{\sum_a (m_a - l_a)} = 1$. Một chữ cái với $\nu_a = 0$ có $m_a = 0$, và khi đó thừa số bằng $0$ nếu $l_a > 0$ và bằng $1$ nếu $l_a = 0$. Vậy $\mathbb{P}^\nu(L_n = \nu)$ là số lớn nhất trong không quá $(n + 1)^k$ số có tổng bằng $1$, nên nó ít nhất bằng $(n + 1)^{-k}$.
:::

::: lean prop:ldev-types-count
:::

Với $n = 10$ lần gieo một con xúc xắc có $\binom{15}{5} = 3003$ kiểu, và với $n = 100$ có $96\,560\,646$ kiểu. Số kiểu tăng như một lũy thừa của $n$, trong khi các xác suất thay đổi theo cấp mũ. @fig:ldev-types cho thấy các kiểu độ dài $20$ trên ba chữ cái.

::: figure fig:ldev-types {fig=p3-ldev-types width=1.0 panels=2}
Các kiểu độ dài $n = 20$ trên ba chữ cái, với $\mu = (0.5, 0.3, 0.2)$. (a) $231$ kiểu như các điểm của tam giác $\Delta$, với các đường cong $H(\nu \mid \mu) = 0.05$, $0.2$ và $0.5$ quanh $\mu$ (dấu chéo). (b) Với mỗi kiểu, $\frac1n \log \mathbb{P}(L_n = \nu)$ so với $-H(\nu \mid \mu)$. Mọi điểm nằm giữa đường thẳng $y = -H$ và đường thẳng $y = -H - 3\log(21)/20$ của @eq:ldev-types.
:::

## Định lý Sanov

::: theorem thm:ldev-sanov (Định lý Sanov trên một bảng chữ cái hữu hạn)
Cho $\mu$ là một phân phối trên $A$ với $\mu_a > 0$ với mỗi $a$, và cho $L_n$ là phân phối thực nghiệm của $n$ chữ cái độc lập cùng phân phối với phân phối $\mu$. Với mỗi tập $\Gamma \subseteq \Delta$, với phần trong $\Gamma^\circ$ tương đối với $\Delta$,
$$ -\inf_{\nu \in \Gamma^\circ} H(\nu \mid \mu) \le \liminf_{n \to \infty} \frac1n \log \mathbb{P}(L_n \in \Gamma) \le \limsup_{n \to \infty} \frac1n \log \mathbb{P}(L_n \in \Gamma) \le -\inf_{\nu \in \Gamma} H(\nu \mid \mu) . $$
Đặc biệt, các phân phối của $L_n$ thỏa mãn nguyên lý độ lệch lớn trên $\Delta$ với hàm tốc độ $H(\cdot \mid \mu)$.
:::

::: lean thm:ldev-sanov
:::

Đây là **định lý Sanov**.

::: proof
Cận trên. $L_n$ chỉ nhận các kiểu độ dài $n$ làm giá trị. Theo @prop:ldev-types-count,
$$ \mathbb{P}(L_n \in \Gamma) = \sum_{\nu \in \Gamma, \ \nu \text{ là một kiểu}} \mathbb{P}(L_n = \nu) \le (n + 1)^k \, e^{-n \inf_\Gamma H(\cdot \mid \mu)} , $$
và $\frac1n \log (n + 1)^k \to 0$.

Cận dưới. Cho $\nu \in \Gamma^\circ$. Định nghĩa một kiểu $\nu^{(n)}$ độ dài $n$ bởi $\nu^{(n)}_a = \lfloor n\nu_a \rfloor / n$ với $a < k$ và $\nu^{(n)}_k = 1 - \sum_{a < k} \nu^{(n)}_a$. Mỗi khối lượng sai khác $\nu_a$ không quá $(k - 1)/n$, nên $\nu^{(n)} \to \nu$, và $\nu^{(n)} \in \Gamma$ với $n$ đủ lớn. Vì mọi $\mu_a > 0$, ánh xạ $\nu \mapsto H(\nu \mid \mu)$ liên tục trên $\Delta$, nên $H(\nu^{(n)} \mid \mu) \to H(\nu \mid \mu)$. Theo @eq:ldev-types,
$$ \frac1n \log \mathbb{P}(L_n \in \Gamma) \ge \frac1n \log \mathbb{P}(L_n = \nu^{(n)}) \ge -\frac{k \log(n + 1)}{n} - H(\nu^{(n)} \mid \mu) \to -H(\nu \mid \mu) . $$
Lấy cận trên đúng theo $\nu \in \Gamma^\circ$. Với nguyên lý độ lệch lớn, lưu ý rằng $H(\cdot \mid \mu)$ liên tục, nên nói riêng là nửa liên tục dưới, và áp dụng hai cận cho $\Gamma = F$ với một tập đóng $F$ và cho $\Gamma = G$ với một tập mở $G$. Khi đó $\bar\Gamma = F$ trong trường hợp thứ nhất và $\Gamma^\circ = G$ trong trường hợp thứ hai.
:::

Sanov đã chứng minh định lý cho các phân phối trên $\mathbb{R}$, với hội tụ yếu của các phân phối làm tôpô [@sanov1957]. Trường hợp hữu hạn đã chứa ý chính: xác suất của một tập các bộ tần suất được quyết định bởi bộ tần suất có khả năng xảy ra cao nhất trong tập đó, và số các bộ tần suất không quan trọng trên thang mũ.

## Hàm tốc độ Cramér như một entropy tương đối nhỏ nhất

Trung bình mẫu là một hàm của phân phối thực nghiệm: $S_n/n = \sum_a a \, (L_n)_a$ khi $A \subseteq \mathbb{R}$. Vậy định lý Sanov chứa định lý Cramér cho các phân phối trên một tập hữu hạn, với hàm tốc độ cho bởi một cực tiểu.

::: theorem thm:ldev-contraction (Nguyên lý co trên một bảng chữ cái hữu hạn)
Cho $A \subseteq \mathbb{R}$ hữu hạn, cho $\mu$ là một phân phối trên $A$ với $\mu_a > 0$ với mỗi $a$, và cho $I$ là hàm tốc độ của nó. Với mỗi $x$ nằm ngặt giữa $\min A$ và $\max A$,
$$ I(x) = \min \Big\{ H(\nu \mid \mu) : \nu \in \Delta, \ \sum_a a \, \nu_a = x \Big\} , $$
và cực tiểu chỉ đạt được tại phân phối nghiêng $\mu_\theta$ với $\Lambda'(\theta) = x$.
:::

::: proof
Cho $\nu$ có kỳ vọng $x$. Theo @eq:ldev-gibbs với $f(a) = a$, với mỗi $\theta$,
$$ H(\nu \mid \mu) = \theta x - \Lambda(\theta) + H(\nu \mid \mu_\theta) \ge \theta x - \Lambda(\theta) , $$
nên $H(\nu \mid \mu) \ge I(x)$. Theo Bước 4 của chứng minh @thm:ldev-cramer, có một $\theta$ với $\Lambda'(\theta) = x$. Khi đó $\mu_\theta$ có kỳ vọng $x$ theo @prop:ldev-tilted-mean, và $H(\mu_\theta \mid \mu) = \theta x - \Lambda(\theta) = I(x)$ theo @eq:ldev-gibbs với $\nu = \mu_\theta$. Nếu $H(\nu \mid \mu) = I(x)$, thì $H(\nu \mid \mu_\theta) = 0$, và $\nu = \mu_\theta$ theo phần 1 của @prop:ldev-gibbs.
:::

::: lean thm:ldev-contraction
:::

Tên gọi đến từ một kết quả tổng quát. Giả sử các phân phối $\nu_n$ thỏa mãn một nguyên lý độ lệch lớn với một hàm tốc độ tốt $J$, tức là một hàm tốc độ có các tập $\{J \le a\}$ compact. Nếu $f$ liên tục, thì các ảnh của $\nu_n$ qua $f$ thỏa mãn một nguyên lý như vậy với hàm tốc độ $y \mapsto \inf\{J(\nu) : f(\nu) = y\}$ [@dembozeitouni1998, Theorem 4.2.1]. Trên đơn hình compact $\Delta$, mọi hàm tốc độ nửa liên tục dưới đều tốt. Ánh xạ $f$ co thông tin trong $L_n$ lại thành một số.

Với con xúc xắc và $x = 4$, hàm Go `Gibbs` tìm ra phân phối nghiêng của @fig:ldev-tilting với $\theta = 0.174629$, và `RelEntropy` cho $H(\mu_\theta \mid \mu) = 0.043253$. Phép thử kiểm tra rằng giá trị này bằng giá trị $I(4)$ tính bởi `Rate`. Nó cũng kiểm tra rằng một phân phối khác có kỳ vọng $4$, phân phối có khối lượng $\frac12$ tại $3$ và tại $5$, có entropy tương đối lớn hơn. Định lý cũng giải thích các bảng của @sec:ldev-upper: biết rằng trung bình của các con xúc xắc bằng $4$ hoặc hơn, cách có khả năng xảy ra cao nhất là mỗi mặt xuất hiện với tần suất của phân phối nghiêng. Hình (b) của @fig:ldev-sanov cho thấy số mũ của $\mathbb{P}(S_n \ge 4n)$ tiến tới $0.043253$.

::: check chk:ldev-sanov
1. Tính $H(\mu \mid \nu)$ cho các đồng xu với $\nu = (0.4, 0.6)$ và $\mu = (0.5, 0.5)$, và so sánh nó với $H(\nu \mid \mu) = 0.020136$.
2. Có bao nhiêu kiểu độ dài $4$ trên $3$ chữ cái? Liệt kê các kiểu có $\nu_1 = 0$.
3. Cho $\Gamma = \{\nu : \nu_6 \ge \frac13\}$ với con xúc xắc cân đối. Phân phối nào trong $\Gamma$ có entropy tương đối nhỏ nhất? Hãy đoán nó nhờ tính đối xứng.
:::
