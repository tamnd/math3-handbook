---
title: Phương sai, độ lệch chuẩn và mômen
source: content/P1-probability/04-expectation/05-exp-variance.md
source_hash: "d7ca5039"
translator: agent
reviewed_by: ""
---

Có hai trò chơi không mất phí tham gia. Trong trò thứ nhất, một đồng xu cân đối quyết định bạn thắng hay thua 1 euro. Trong trò thứ hai, đồng xu quyết định bạn thắng hay thua 1000 euro. Cả hai trò đều có tiền lời trung bình bằng 0, nhưng ít ai thấy chúng hấp dẫn như nhau. Kỳ vọng cho biết các giá trị cân bằng tại đâu. Nó không nói gì về việc các giá trị trải ra xa điểm đó đến mức nào. Mục này đo độ phân tán đó.

## Định nghĩa

Ý tưởng đầu tiên là khoảng cách trung bình $\mathbb{E}[|X - \mu|]$ đến kỳ vọng $\mu$. Giá trị tuyệt đối khó tính toán. Bình phương dễ tính hơn, và nó dẫn tới công thức của @prop:variance-formula, tới bất đẳng thức Chebyshev và, ở các chương sau, tới định lý giới hạn trung tâm.

::: definition def:variance (Phương sai và độ lệch chuẩn)
Cho $X$ là một biến ngẫu nhiên với $\mathbb{E}[X^2] < \infty$, và đặt $\mu = \mathbb{E}[X]$. **Phương sai** của $X$ là
$$ \operatorname{Var}(X) = \mathbb{E}\big[(X - \mu)^2\big] , $$
và **độ lệch chuẩn** của $X$ là $\sigma = \sqrt{\operatorname{Var}(X)}$. Ta viết $\sigma_X$ khi cần chỉ rõ biến.
:::

::: lean def:variance
:::

Định nghĩa cần đến $\mu$, nên $X$ phải khả tích. Điều này suy ra từ $\mathbb{E}[X^2] < \infty$, vì $|x| \le \frac12 (1 + x^2)$ với mọi $x$. Khi đó $(X - \mu)^2 = X^2 - 2\mu X + \mu^2$ khả tích theo tính tuyến tính. Phương sai không âm, vì nó là kỳ vọng của một bình phương. Đơn vị của nó là bình phương đơn vị của $X$: với một độ dài tính bằng mét, phương sai tính bằng mét vuông. Độ lệch chuẩn có cùng đơn vị với $X$, và nó là độ lớn điển hình của độ lệch $X - \mu$.

::: proposition prop:variance-formula (Các quy tắc tính phương sai)
Cho $\mathbb{E}[X^2] < \infty$, và cho $a, b \in \mathbb{R}$. Khi đó
$$ \operatorname{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2 \qquad \text{và} \qquad \operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X) . $$
Nói riêng, $\mathbb{E}[X]^2 \le \mathbb{E}[X^2]$, và độ lệch chuẩn của $aX + b$ là $|a| \, \sigma_X$.
:::

::: proof
Đặt $\mu = \mathbb{E}[X]$. Theo tính tuyến tính (@thm:linearity-expectation),
$$ \mathbb{E}\big[(X - \mu)^2\big] = \mathbb{E}[X^2] - 2\mu \, \mathbb{E}[X] + \mu^2 = \mathbb{E}[X^2] - \mu^2 . $$
Biến $aX + b$ có kỳ vọng $a\mu + b$, nên $(aX + b) - (a\mu + b) = a(X - \mu)$, và $\operatorname{Var}(aX + b) = \mathbb{E}[a^2 (X - \mu)^2] = a^2 \operatorname{Var}(X)$. Bất đẳng thức đúng vì phương sai không âm.
:::

::: lean prop:variance-formula
:::

Phép tịnh tiến một lượng $b$ dời mọi giá trị đi cùng một khoảng, nên không làm thay đổi độ phân tán. Phép co giãn với hệ số $a$ nhân mọi khoảng cách với $|a|$. Vậy nếu $\sigma_X > 0$, biến chuẩn hóa $Z = (X - \mu)/\sigma_X$ có kỳ vọng 0 và phương sai 1. Một giá trị của $Z$ cho biết $X$ cách kỳ vọng của nó bao nhiêu lần độ lệch chuẩn.

## Ví dụ

::: example ex:exp-variance-examples (Một số phương sai)
1. Hàm chỉ thị $\mathbf{1}_A$ với $\mathbb{P}(A) = p$: $\mathbf{1}_A^2 = \mathbf{1}_A$, nên $\operatorname{Var}(\mathbf{1}_A) = p - p^2 = p(1 - p)$. Một đồng xu cân đối cho $\frac14$, giá trị lớn nhất.
2. Một con xúc xắc cân đối: $\mathbb{E}[X^2] = \frac{91}{6}$ và $\mathbb{E}[X] = \frac72$, nên $\operatorname{Var}(X) = \frac{91}{6} - \frac{49}{4} = \frac{35}{12}$ và $\sigma \approx 1.71$.
3. Phân phối đều trên $[a, b]$: trước hết với $[0, 1]$, $\operatorname{Var}(U) = \frac13 - \frac14 = \frac{1}{12}$. Khi đó $X = a + (b - a) U$ có phân phối đều trên $[a, b]$, và $\operatorname{Var}(X) = \frac{(b - a)^2}{12}$.
4. Phân phối mũ với cường độ $\lambda$: $\mathbb{E}[X^2] = \int_0^\infty x^2 \lambda e^{-\lambda x} \, dx = \frac{2}{\lambda^2}$ sau hai lần tích phân từng phần, nên $\operatorname{Var}(X) = \frac{2}{\lambda^2} - \frac{1}{\lambda^2} = \frac{1}{\lambda^2}$. Độ lệch chuẩn bằng kỳ vọng $\frac{1}{\lambda}$.
5. Hai trò chơi ở đầu mục có phương sai 1 và $10^6$, và độ lệch chuẩn 1 và 1000 euro.
:::

@fig:exp-variance-spread vẽ ba mật độ có kỳ vọng 0 và độ lệch chuẩn $\frac12$, 1 và 2. Độ lệch chuẩn nhỏ dồn khối lượng xác suất về gần kỳ vọng. Độ lệch chuẩn lớn trải khối lượng đó ra xa.

::: figure fig:exp-variance-spread {fig=p1-variance-spread width=1}
Ba mật độ có kỳ vọng 0. (a) Các mật độ chuẩn với độ lệch chuẩn $\frac12$, 1 và 2; các vạch đánh dấu $\pm \sigma$ của từng mật độ. (b) Các mật độ đều trên $[-\sqrt3 \, \sigma, \sqrt3 \, \sigma]$ với cùng các giá trị của $\sigma$: một phân phối đều có độ lệch chuẩn $\sigma$ thì có độ rộng $2\sqrt3 \, \sigma$.
:::

Một phản ví dụ: một biến có thể có kỳ vọng mà không có phương sai. Cho $X$ có mật độ $2x^{-3}$ trên $[1, \infty)$. Khi đó $\mathbb{E}[X] = \int_1^\infty 2x^{-2} \, dx = 2$, nhưng $\mathbb{E}[X^2] = \int_1^\infty 2x^{-1} \, dx = \infty$. Vậy $X$ khả tích, còn $\operatorname{Var}(X)$ không xác định. Trong trường hợp này ta viết $\operatorname{Var}(X) = \infty$.

## Mômen

Kỳ vọng dùng $X$, còn phương sai dùng $X^2$. Các lũy thừa bậc cao hơn đo những đặc điểm khác của hình dạng phân phối: lũy thừa bậc ba cho biết độ bất đối xứng, lũy thừa bậc bốn cho biết độ nặng của các đuôi.

::: definition def:moment (Mômen)
Cho $k \ge 1$ là một số nguyên, và cho $X$ là một biến ngẫu nhiên với $\mathbb{E}[|X|^k] < \infty$. **Mômen** cấp $k$ của $X$ là $\mathbb{E}[X^k]$, và mômen trung tâm cấp $k$ là $\mathbb{E}[(X - \mathbb{E}[X])^k]$.
:::

::: lean def:moment
:::

Vậy kỳ vọng là mômen cấp một, còn phương sai là mômen trung tâm cấp hai. Theo @thm:lotus, $\mathbb{E}[X^k] = \sum_x x^k p_X(x)$ với $X$ rời rạc, và $\mathbb{E}[X^k] = \int x^k f_X(x) \, dx$ với $X$ có mật độ.

::: proposition prop:exp-lower-moments (Các mômen cấp thấp hơn tồn tại)
Nếu $\mathbb{E}[|X|^k] < \infty$ và $1 \le j \le k$, thì $\mathbb{E}[|X|^j] < \infty$.
:::

::: proof
Với $|x| \le 1$ ta có $|x|^j \le 1$, và với $|x| > 1$ ta có $|x|^j \le |x|^k$. Vậy $|X|^j \le 1 + |X|^k$, và tính đơn điệu cho $\mathbb{E}[|X|^j] \le 1 + \mathbb{E}[|X|^k] < \infty$.
:::

::: lean prop:exp-lower-moments
:::

::: example ex:exp-moments-worked (Ví dụ mẫu: các mômen của phân phối đều)
Cho $U$ có phân phối đều trên $[0, 1]$. Khi đó $\mathbb{E}[U^k] = \int_0^1 x^k \, dx = \frac{1}{k + 1}$. Đặt $X = 2U - 1$, có phân phối đều trên $[-1, 1]$. Do tính đối xứng, các mômen cấp lẻ của nó bằng 0, còn các mômen cấp chẵn là $\mathbb{E}[X^{2m}] = \int_{-1}^1 \frac{x^{2m}}{2} \, dx = \frac{1}{2m + 1}$. Vậy $\operatorname{Var}(X) = \frac13$, tức là $4 \cdot \frac{1}{12}$, đúng như @prop:variance-formula cho biết với $a = 2$. Mômen cấp bốn chia cho bình phương của phương sai bằng $\frac{1/5}{1/9} = \frac95$; với các phân phối chuẩn tỉ số này bằng 3 (Chương 6), vì đuôi của chúng nặng hơn.
:::

::: pitfall pit:exp-variance-scale (Phương sai đi theo bình phương)
$\operatorname{Var}(2X) = 4 \operatorname{Var}(X)$, chứ không phải $2 \operatorname{Var}(X)$. Và nói chung $\operatorname{Var}(X + Y) \ne \operatorname{Var}(X) + \operatorname{Var}(Y)$: với $Y = -X$ vế trái bằng 0. Chương 7 chứng minh rằng phương sai của các biến độc lập thì cộng được. Độ lệch chuẩn không bao giờ cộng được theo cách này, kể cả với các biến độc lập.
:::

::: check chk:exp-variance
1. Tìm phương sai và độ lệch chuẩn của một biến nhận các giá trị 0 và 10, mỗi giá trị với xác suất $\frac12$.
2. Một nhiệt độ tính bằng độ C có kỳ vọng 20 và độ lệch chuẩn 5. Tìm kỳ vọng và độ lệch chuẩn của nó tính bằng độ F, $F = \frac95 C + 32$.
3. Chứng minh rằng $\operatorname{Var}(X) = \mathbb{E}[X(X - 1)] + \mathbb{E}[X] - \mathbb{E}[X]^2$.
:::
