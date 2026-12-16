---
title: Luật yếu số lớn
source: content/P1-probability/10-laws-of-large-numbers/02-lln-weak-law.md
source_hash: "9c538ea3"
translator: agent
reviewed_by: ""
---

Một nhà máy đóng gạo vào bao. Khối lượng của một bao là ngẫu nhiên, với kỳ vọng $\mu$ và độ lệch chuẩn 4 gam. Một người kiểm tra cân 100 bao và tính khối lượng trung bình của chúng. Trung bình này có thể cách $\mu$ bao xa? Trung bình của 100 khối lượng vẫn là ngẫu nhiên. Kỳ vọng của nó là $\mu$, và độ phân tán của nó nhỏ hơn nhiều so với độ phân tán của một bao: sai số ở các bao khác nhau triệt tiêu nhau một phần. Mục này đo độ phân tán của một trung bình và chứng minh rằng nó tiến tới 0.

## Trung bình của các bản sao độc lập

Phần lớn chương này nói về một dãy $X_1, X_2, \ldots$ các biến ngẫu nhiên độc lập (@def:independent-random-variables) có cùng một phân phối. Ta nói các $X_i$ là i.i.d., viết tắt của cụm từ tiếng Anh có nghĩa là độc lập và cùng phân phối. Hãy nghĩ về $X_i$ như kết quả của lần thử thứ $i$ của một phép thử, được lặp lại trong cùng điều kiện. Ta viết
$$ S_n = X_1 + X_2 + \cdots + X_n , \qquad \overline{X}_n = \frac{S_n}{n} . $$
**Trung bình mẫu** $\overline{X}_n$ là trung bình của $n$ kết quả đầu tiên. Nếu $\mathbb{E}[X_1^2] < \infty$, đặt $\mu = \mathbb{E}[X_1]$ và $\sigma^2 = \operatorname{Var}(X_1)$. Theo tính tuyến tính (@thm:linearity-expectation), $\mathbb{E}[S_n] = n\mu$. Phương sai của các biến độc lập cộng lại (@thm:variance-of-sum), nên $\operatorname{Var}(S_n) = n\sigma^2$. Khi đó các quy tắc cho phương sai (@prop:variance-formula) cho
$$ \mathbb{E}[\overline{X}_n] = \mu , \qquad \operatorname{Var}(\overline{X}_n) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} . $$
Độ lệch chuẩn của trung bình mẫu là $\frac{\sigma}{\sqrt n}$. Với các bao gạo, trung bình của 100 khối lượng có độ lệch chuẩn $\frac{4}{10} = 0.4$ gam.

## Định lý

::: theorem thm:weak-law (Luật yếu số lớn)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên i.i.d. với $\mathbb{E}[X_1^2] < \infty$, kỳ vọng $\mu$ và phương sai $\sigma^2$. Khi đó với mọi $\varepsilon > 0$ và mọi $n \ge 1$,
$$ \mathbb{P}\big(|\overline{X}_n - \mu| \ge \varepsilon\big) \le \frac{\sigma^2}{n \varepsilon^2} . $$
Nói riêng, $\overline{X}_n \xrightarrow{\mathbb{P}} \mu$.
:::

::: proof
Áp dụng bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho $\overline{X}_n$, biến có kỳ vọng $\mu$ và phương sai $\frac{\sigma^2}{n}$. Cận này tiến tới 0 khi $n \to \infty$.
:::

::: lean thm:weak-law
:::

Chứng minh chỉ dùng hai sự kiện: mỗi $X_i$ có kỳ vọng $\mu$, và $\operatorname{Var}(S_n) \le n\sigma^2$. Vậy cùng chứng minh đó vẫn đúng khi các $X_i$ chỉ đôi một không tương quan, với cùng kỳ vọng và các phương sai không quá $\sigma^2$ (@exr:lln-uncorrelated). Năm 1929, Aleksandr Khinchin chứng tỏ rằng với các biến i.i.d., luật yếu chỉ cần kỳ vọng hữu hạn, không cần phương sai [@khinchin1929]. Chứng minh cắt mỗi $X_i$ tại một mức tăng theo $n$, và nó nằm trong @exr:lln-truncation.

Với các phép thử Bernoulli, định lý chính là định lý Bernoulli năm 1713. Cho $X_i$ bằng 1 khi lần thử thứ $i$ thành công và bằng 0 trong trường hợp khác, với $\mathbb{P}(X_i = 1) = p$. Khi đó $\overline{X}_n$ là tỉ lệ thành công, $\mu = p$ và $\sigma^2 = p(1 - p) \le \frac14$. Vậy
$$ \mathbb{P}\big(|\overline{X}_n - p| \ge \varepsilon\big) \le \frac{p(1-p)}{n\varepsilon^2} \le \frac{1}{4n\varepsilon^2} . $$
Tỉ lệ thành công gần $p$ với xác suất cao. @fig:lln-many-paths cho thấy 40 lượt, mỗi lượt $n$ lần tung một đồng xu cân đối. Hầu hết các đường đi nằm trong cái phễu mà cận này cho, và cái phễu hẹp dần như $\frac{1}{\sqrt n}$.

::: figure fig:lln-many-paths {fig=p1-many-paths width=1}
Bốn mươi lượt của tỉ lệ mặt ngửa của một đồng xu cân đối, với $n$ đến 2000. Các đường cong màu xám là $\frac12 \pm \frac{1}{2\sqrt{0.1\, n}}$: theo luật yếu, với mỗi $n$, tỉ lệ nằm ngoài chúng với xác suất không quá 0.1. Các đường đi phân tán ít hơn khi $n$ tăng, với tốc độ $\frac{1}{\sqrt n}$.
:::

## Cỡ mẫu

Cận của @thm:weak-law trả lời câu hỏi “tôi cần bao nhiêu phép thử?”. Cố định một sai số $\varepsilon$ và một rủi ro $\delta$. Nếu $\frac{\sigma^2}{n\varepsilon^2} \le \delta$ thì $\overline{X}_n$ cách $\mu$ không quá $\varepsilon$ với xác suất ít nhất $1 - \delta$. Vậy $n \ge \frac{\sigma^2}{\delta \varepsilon^2}$ phép thử là đủ.

::: example ex:lln-poll (Ví dụ mẫu: một cuộc thăm dò)
Một cuộc thăm dò hỏi $n$ người, được chọn ngẫu nhiên, xem họ có ủng hộ một kế hoạch không. Tỉ lệ $p$ những người ủng hộ trong dân số là chưa biết. $n$ phải lớn bao nhiêu để tỉ lệ trong mẫu cách $p$ không quá 3 điểm phần trăm với xác suất ít nhất 95 phần trăm?

Mỗi câu trả lời là một phép thử Bernoulli với xác suất thành công $p$. Ta không biết $p$, nhưng $p(1-p) \le \frac14$ với mọi $p$. Với $\varepsilon = 0.03$ và $\delta = 0.05$, cận đòi hỏi
$$ n \ge \frac{1}{4 \cdot 0.03^2 \cdot 0.05} = 5555.6 , $$
nên 5556 người là đủ. Các cuộc thăm dò thực tế hỏi khoảng 1000 đến 2000 người. Bất đẳng thức Chebyshev là yếu, và @sec:lln-exponential-bounds cùng Chương 11 cho các cỡ mẫu tốt hơn với cùng một bảo đảm.
:::

::: example ex:lln-dice (Trung bình của 600 lần gieo xúc xắc)
Một con xúc xắc cân đối có kỳ vọng $\frac72$ và phương sai $\frac{35}{12}$. Gieo nó 600 lần. Luật yếu với $\varepsilon = \frac12$ cho
$$ \mathbb{P}\big(|\overline{X}_{600} - 3.5| \ge 0.5\big) \le \frac{35/12}{600 \cdot 0.25} \approx 0.019 . $$
Vậy trung bình của các lần gieo nằm trong $(3, 4)$ với xác suất ít nhất $0.98$.
:::

## Điều mà luật không nói

Luật yếu cần kỳ vọng. Phân phối Cauchy của Chương 4 không có kỳ vọng, và trung bình của $n$ biến Cauchy tiêu chuẩn độc lập lại có phân phối Cauchy tiêu chuẩn (@sec:exp-densities). Vậy nó nằm ngoài $[-1, 1]$ với xác suất $\frac12$ với mọi $n$, và nó không ổn định tại giá trị nào (@fig:exp-cauchy).

Luật yếu cũng cần tính độc lập, hoặc ít nhất là tương quan nhỏ. Cho $X_1$ bằng 0 hoặc 1, mỗi giá trị với xác suất $\frac12$, và cho $X_n = X_1$ với mọi $n$. Mỗi $X_n$ có kỳ vọng $\frac12$, nhưng $\overline{X}_n = X_1$ bằng 0 hoặc 1. Các bản sao của cùng một kết quả không phải là thông tin mới.

::: pitfall pit:lln-no-compensation (Đồng xu không bù trừ)
Sau mười lần mặt ngửa liên tiếp, mặt sấp không “đến lượt”. Các lần tung độc lập, nên lần tung tiếp theo ra mặt ngửa với xác suất $\frac12$, dù trước đó đã ra gì. Luật số lớn không nói rằng số mặt ngửa $S_n$ quay về $\frac{n}{2}$. Thực ra $S_n - \frac{n}{2}$ có độ lệch chuẩn $\frac{\sqrt n}{2}$, lượng này tăng lên. Tỉ lệ $\frac{S_n}{n}$ ổn định vì phần dư lúc đầu bị chia cho một $n$ ngày càng lớn, chứ không phải vì nó được sửa lại. Sau một triệu lần tung, mười mặt ngửa dư chỉ làm tỉ lệ thay đổi $10^{-5}$.
:::

::: check chk:lln-weak-law
1. Khối lượng của các bao có độ lệch chuẩn 4 gam. Người kiểm tra phải cân bao nhiêu bao để khối lượng trung bình cách $\mu$ không quá 1 gam với xác suất ít nhất 0.99, theo @thm:weak-law?
2. Luật yếu có đúng cho các biến Poisson i.i.d. không? Cho các biến Cauchy i.i.d. thì sao?
3. Một bàn quay roulette ra màu đỏ 8 lần liên tiếp. Một người chơi nói: “theo luật số lớn, bây giờ màu đen có khả năng hơn.” Sai ở đâu?
:::
