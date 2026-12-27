---
title: "Hai máy và các lần hỏng"
source: content/P7-mathematical-statistics/04-optimal-tests/01-umpt-opening.md
source_hash: "d82a1ae7"
translator: agent
reviewed_by: ""
---

Hai máy cùng loại chạy trong cùng một khoảng thời gian. Máy thứ nhất hỏng $10$ lần, máy thứ hai hỏng $22$ lần. Máy thứ nhất tốt hơn, hay đây chỉ là ngẫu nhiên?

Cho các số lần hỏng $X$ và $Y$ là hai biến [[poisson-distribution|Poisson]] độc lập với các trung bình $\lambda_1$ và $\lambda_2$. Tổng quan sát được là $X + Y = 32$. Theo @ex:smod-two-poisson, phân phối của $X$ khi biết tổng $n$ là phân phối nhị thức với $n$ phép thử và xác suất $p = \frac{\lambda_1}{\lambda_1 + \lambda_2}$. Nếu hai máy tốt như nhau thì $p = \frac12$, dù trung bình chung là bao nhiêu. Vì vậy ta tính được tổng của các cột tô đặc trong @fig:umpt-two-machines,
$$ P(X \le 10 \mid X + Y = 32) = \sum_{j = 0}^{10} \binom{32}{j} 2^{-32} = 0.0251 . $$ {#eq:umpt-opening-tail}
Đó là giá trị p đối với giả thuyết đối rằng máy thứ nhất tốt hơn. Đối với giả thuyết đối rằng hai máy khác nhau, ta gấp đôi giá trị này và được $0.0501$.

Phép tính này để lại bốn câu hỏi.

- Ta đã tính như thể tổng $32$ được cố định trước thí nghiệm. Một kiểm định khác, chẳng hạn một kiểm định dùng $X - Y$, có tận dụng dữ liệu tốt hơn không?
- Khi ta thêm giá trị $11$, xác suất bác bỏ nhảy từ $0.0251$ lên $0.0551$. Ta làm gì nếu mức phải là $0.05$?
- Khi có hai phía, ta đã gấp đôi một đuôi. Vì sao? Theo @prop:hyt-no-two-sided-ump, không có kiểm định nào tốt nhất đối với cả hai phía. Có kiểm định nào tốt nhất theo một nghĩa yếu hơn không?
- Nếu câu hỏi không phải là “hai máy có khác nhau không” mà là “hai máy có gần như bằng nhau không” thì sao?

Câu trả lời cho câu hỏi thứ nhất là ta không mất gì cả. Trong mọi kiểm định thuộc loại gọi là không chệch, kiểm định lấy điều kiện theo tổng, có rút thăm tại ngưỡng, là kiểm định tốt nhất, với mỗi cặp $(\lambda_1, \lambda_2)$ thuộc giả thuyết đối. Đó là nội dung của @thm:umpt-umpu-nuisance, định lý chính của chương. Định lý này cũng bao gồm kiểm định t và phép so sánh hai tỉ lệ.

## Những gì ta đã biết

Ta kiểm định $H_0 : \theta \in \Theta_0$ đối với $H_1 : \theta \in \Theta_1$, trong đó $\Theta_0$ và $\Theta_1$ là hai tập tham số rời nhau. Một kiểm định là một hàm đo được $\phi$ từ không gian mẫu vào $[0, 1]$: với dữ liệu $x$, ta bác bỏ $H_0$ với xác suất $\phi(x)$ (@def:hyt-randomized). [[power-function|Hàm lực]] của kiểm định là $\beta(\theta) = E_\theta \phi(X)$. Kiểm định có *mức* $\alpha$ nếu $\beta(\theta) \le \alpha$ với mọi $\theta \in \Theta_0$. Một kiểm định [[uniformly-most-powerful-test|mạnh nhất đều]], viết tắt là kiểm định UMP, có lực lớn nhất tại mỗi $\theta \in \Theta_1$ trong mọi kiểm định có mức này.

P2 đã tìm được kiểm định UMP trong hai trường hợp. Giữa hai phân phối, kiểm định của Neyman và Pearson bác bỏ tại những nơi tỉ số của hai mật độ lớn (@thm:hyt-neyman-pearson). Trong một họ có [[monotone-likelihood-ratio|tỉ số hợp lý đơn điệu]], kiểm định một phía là UMP (@thm:hyt-karlin-rubin). Trong cả hai trường hợp, kiểm định phải thỏa mãn một điều kiện. Mục tiếp theo xử lý nhiều điều kiện cùng lúc.

::: check chk:umpt-opening
1. Tính xác suất $P(X = 11 \mid X + Y = 32)$ cho hai máy tốt như nhau từ các số $0.0251$ và $0.0551$ trong bài.
2. Máy thứ hai chạy lâu gấp đôi máy thứ nhất. Giá trị $p$ nào ứng với hai máy tốt như nhau?
3. Giá trị p nào trong hai giá trị trả lời câu hỏi “Máy thứ nhất có tốt hơn không?” Phải chọn câu hỏi này khi nào?
:::
