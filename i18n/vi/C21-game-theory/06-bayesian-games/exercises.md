---
title: "Bài tập"
source: content/C21-game-theory/06-bayesian-games/exercises.md
source_hash: "fca2a0c5"
translator: agent
reviewed_by: ""
---

::: exercise exr:bayg-two-types-exercise {level=1}
Người chơi $1$ chọn $T$ hoặc $B$, và người chơi $2$ chọn $L$ hoặc $R$. Người chơi $1$ nhận $2$ tại $(T, L)$, $1$ tại $(B, R)$ và $0$ trong các trường hợp khác. Người chơi $2$ có kiểu $t_1$ với xác suất $p$ và kiểu $t_2$ với xác suất $1 - p$. Kiểu $t_1$ nhận $1$ từ $L$ và $0$ từ $R$, và kiểu $t_2$ nhận $0$ từ $L$ và $1$ từ $R$, dù người chơi $1$ làm gì. Tìm mọi cân bằng Bayes-Nash với mọi $p \in [0, 1]$.
:::

::: exercise exr:bayg-knowledge-six {level=1}
Cho $\Omega = \{1, \dots, 6\}$ với các phân hoạch $\Pi_1 : \{1, 2\}, \{3, 4\}, \{5, 6\}$ và $\Pi_2 : \{1\}, \{2, 3\}, \{4, 5\}, \{6\}$, và cho $E = \{1, 2, 3, 4\}$. Tìm phân hoạch thô chung. Tính $K(E)$, $K^2(E)$, $K^3(E)$ và $K^4(E)$. Tại trạng thái $1$, có bao nhiêu mức "mọi người đều biết" đúng với $E$, và $E$ có là tri thức chung tại đó không?
:::

::: exercise exr:bayg-second-price-three {level=1}
Trong một cuộc đấu giá giá thứ hai, ba người đấu giá có các giá trị phân phối đều trên $[0, 1]$ đặt giá bằng giá trị của mình. Với một người đấu giá có giá trị $v$, tìm xác suất thắng, khoản trả kỳ vọng và lợi ích kỳ vọng. Tìm doanh thu kỳ vọng, và kiểm tra nó với @ex:bayg-second-price-uniform.
:::

::: exercise exr:bayg-first-price-four {level=1}
Trong một cuộc đấu giá giá thứ nhất với bốn người đấu giá và các giá trị đều, tìm giá đặt cân bằng của @thm:bayg-first-price, giá đặt của giá trị $0.6$, khoản trả kỳ vọng của giá trị $v$ và doanh thu kỳ vọng. So sánh khoản trả với khoản trả của đấu giá giá thứ hai.
:::

::: exercise exr:bayg-purified-symmetric {level=2}
Trong trò khớp đồng xu với các cú sốc của @sec:bayg-purification, cho các kiểu $\theta_i$ phân phối đều trên $[-1, 1]$ thay vì trên $[0, 1]$. Chứng tỏ rằng với mọi $\varepsilon > 0$, trò chơi có đúng một cân bằng Bayes-Nash, sai khác các kiểu có xác suất $0$, và rằng trong cân bằng đó cả hai người chơi chơi $H$ với xác suất $\frac12$.
:::

::: exercise exr:bayg-muddy-children {level=2}
Ba đứa trẻ chơi trong bùn, và $k \ge 1$ đứa trong số đó bị dính bùn trên trán. Mỗi đứa trẻ thấy trán của những đứa khác, nhưng không thấy trán của chính mình. Người cha nói trước tất cả: "Ít nhất một đứa trong các con có bùn trên trán." Rồi ông hỏi chúng, hết lần này đến lần khác, xem chúng có biết mình có bùn trên trán hay không. Mọi đứa trẻ trả lời cùng một lúc. Mô hình hóa các trạng thái là các vectơ trong $\{0, 1\}^3$ với các phân hoạch của các đứa trẻ. Mỗi câu trả lời công khai loại bỏ các trạng thái trong đó một đứa trẻ nào đó lẽ ra đã trả lời khác đi. Chứng minh rằng những đứa trẻ có bùn trả lời "không" trong $k - 1$ vòng đầu và "có" ở vòng $k$. Điều gì thay đổi nếu người cha không nói gì, dù mỗi đứa trẻ đã thấy bùn khi $k \ge 2$?
:::

::: exercise exr:bayg-no-common-prior {level=2}
(a) Hai người chơi không có thông tin riêng về một trạng thái $\omega \in \{a, b\}$, nhưng người chơi $1$ tin rằng $\omega = a$ với xác suất $\frac13$ còn người chơi $2$ tin điều đó với xác suất $\frac23$. Chứng tỏ rằng các hậu nghiệm của họ về $\{a\}$ là tri thức chung và khác nhau, và tìm một vụ cá cược mà cả hai đều kỳ vọng thắng. Giả thiết nào của @thm:bayg-aumann-agreement và @prop:bayg-no-trade không thỏa mãn?

(b) Người chơi $1$ có các kiểu $x_1, x_2$ và người chơi $2$ có các kiểu $y_1, y_2$. Cả hai kiểu của người chơi $1$ đều tin rằng người chơi $2$ có kiểu $y_1$ với xác suất $\frac12$. Kiểu $y_1$ tin rằng người chơi $1$ có kiểu $x_1$ với xác suất $\frac12$, và kiểu $y_2$ tin điều đó với xác suất $\frac13$. Chứng tỏ rằng không có vectơ xác suất $p$ nào trên $\{x_1, x_2\} \times \{y_1, y_2\}$ với các phân phối biên dương cho các niềm tin này theo @eq:bayg-belief.
:::

::: exercise exr:bayg-all-pay {level=2}
Trong đấu giá mọi người đều trả, giá đặt cao nhất thắng, và mọi người đấu giá đều trả giá đặt của mình, dù thắng hay không. Cho $n = 2$ với các giá trị đều. Chứng tỏ rằng việc đặt giá $\beta(v) = v^2/2$ là một cân bằng Bayes-Nash đối xứng. Tính khoản trả kỳ vọng của giá trị $v$ và doanh thu kỳ vọng, và so sánh chúng với hai cuộc đấu giá của chương này.
:::

::: exercise exr:bayg-first-price-reserve {level=2}
Một người bán tổ chức một cuộc đấu giá giá thứ nhất với hai người đấu giá có các giá trị đều và một giá sàn $r \in (0, 1)$: các giá đặt dưới $r$ bị từ chối, và nếu không giá đặt nào đạt tới $r$, vật không được bán. Chứng tỏ rằng các chiến lược sau tạo thành một cân bằng: một người đấu giá có $v < r$ không đặt giá, và một người đấu giá có $v \ge r$ đặt
$$ \beta(v) = \frac{v^2 + r^2}{2v} . $$
Chứng tỏ rằng doanh thu kỳ vọng là $\frac13 + r^2 - \frac43 r^3$, và tìm giá sàn làm cực đại nó.
:::

::: exercise exr:bayg-cournot-linear {level=2}
Hai hãng đối mặt với giá $P = a - q_1 - q_2$. Hãng $1$ có chi phí đơn vị đã biết $c_1$. Hãng $2$ có chi phí đơn vị $c_L$ hoặc $c_H$, mỗi chi phí với xác suất $\frac12$, và chỉ hãng $2$ biết nó; cho $\bar c = \frac12(c_L + c_H)$. Giả sử rằng các sản lượng dưới đây đều dương và giữ cho giá dương. Chứng tỏ rằng cân bằng Bayes-Nash là
$$ q_1 = \frac{a - 2c_1 + \bar c}{3}, \qquad q_2(c) = \frac{2a + 2c_1 - 3c - \bar c}{6} \quad (c = c_L, c_H) . $$
Chứng tỏ rằng $q_1$ là trung bình của các sản lượng của hãng $1$ trong hai trò chơi với thông tin đầy đủ, và kiểm tra các số của @ex:bayg-cournot.
:::

::: exercise exr:bayg-global-cost {level=2}
Thay đổi trò chơi đầu tư của @sec:bayg-global-games sao cho một người chơi đầu tư trong khi người kia không đầu tư nhận $\theta - c$ với một $c > 0$ cố định, và cùng đầu tư vẫn cho $\theta$. Giữ nguyên nhiễu chuẩn. Chứng tỏ rằng với mọi $\sigma > 0$, chỉ có ngưỡng $c/2$ sống sót qua phép loại bỏ lặp, và rằng $(I, I)$ trội về rủi ro trong trò chơi với $\theta \in (0, c)$ đã biết khi và chỉ khi $\theta > c/2$.
:::

::: exercise exr:bayg-global-compute {level=2 compute=true}
Chạy chương trình của chương này, chương trình lặp ánh xạ $b$ của @lem:bayg-global-gain từ $1$ và từ $0$. Kiểm tra các số đếm $14$, $66$ và $571$ của @sec:bayg-global-games, và tìm các số đếm với $\sigma = 0.5$ và $\sigma = 0.05$. So sánh mỗi số đếm với ước lượng $\ln(2 \cdot 10^{-9}) / \ln b'(\frac12)$ từ độ dốc tại điểm bất động.
:::

::: exercise exr:bayg-second-price-other {level=2}
Trong một cuộc đấu giá giá thứ hai với $n \ge 2$ người đấu giá và các giá trị trong $[0, 1]$, cho người đấu giá $1$ đặt giá $1$ bất kể giá trị của cô, và cho những người đấu giá khác đặt giá $0$. Chứng tỏ rằng đây là một cân bằng Bayes-Nash, rằng người bán nhận $0$, và rằng các chiến lược của những người đấu giá $2, \dots, n$ bị trội yếu.
:::

::: exercise exr:bayg-dialogue {level=3}
Cho $(\Omega, p, \Pi_1, \Pi_2)$ là một mô hình hữu hạn với một tiên nghiệm chung, với $p(\omega) > 0$ với mọi trạng thái, và cho $E$ là một biến cố. Trong một cuộc đối thoại, những người chơi lần lượt công bố các hậu nghiệm của mình về $E$, bắt đầu từ người chơi $1$. Sau mỗi lần công bố, người nghe làm mịn phân hoạch của mình: hai trạng thái chỉ ở lại trong cùng một ô nếu trước đó chúng đã ở trong cùng một ô và người nói lẽ ra đã công bố cùng một hậu nghiệm tại cả hai trạng thái. Chứng minh rằng sau hữu hạn lần công bố, các phân hoạch ngừng thay đổi, và rằng từ đó trở đi hai hậu nghiệm bằng nhau tại mọi trạng thái.
:::

::: exercise exr:bayg-intuitive-pooling {level=3}
Chứng tỏ rằng không cân bằng gộp nào của @prop:bayg-spence vượt qua tiêu chuẩn trực giác của @sec:bayg-signaling.
:::

::: exercise exr:bayg-email-game {level=4 source=rubinstein1989}
Hai người chơi, mỗi người chọn $A$ hoặc $B$. Với xác suất $1 - p$, trò chơi là $G_a$, và với xác suất $p < \frac12$, nó là $G_b$, trong đó $L > M > 0$:
$$ G_a : \begin{array}{c|cc} & A & B \\ \hline A & M, M & 0, -L \\ B & -L, 0 & 0, 0 \end{array} \qquad G_b : \begin{array}{c|cc} & A & B \\ \hline A & 0, 0 & 0, -L \\ B & -L, 0 & M, M \end{array} $$
Chỉ người chơi $1$ biết trò chơi nào được chơi. Trong $G_b$, máy tính của cô gửi một thông điệp đến máy tính của người chơi $2$, và mỗi máy tính nhận được một thông điệp thì tự động gửi lại một xác nhận. Mỗi thông điệp bị mất với xác suất $\varepsilon \in (0, 1)$, và cuộc trao đổi dừng lại ở lần mất đầu tiên. Người chơi $i$ chỉ thấy số $T_i$ các thông điệp mà máy tính của cô đã gửi. Vậy $(T_1, T_2) = (0, 0)$ với xác suất $1 - p$, $(n + 1, n)$ với xác suất $p \varepsilon (1 - \varepsilon)^{2n}$ và $(n + 1, n + 1)$ với xác suất $p \varepsilon (1 - \varepsilon)^{2n + 1}$, với $n \ge 0$. Chứng minh rằng trong mọi cân bằng Bayes-Nash mà trong đó người chơi $1$ chơi $A$ trong $G_a$, cả hai người chơi đều chơi $A$ với mọi số thông điệp. Giải thích vì sao điều này đáng ngạc nhiên khi $\varepsilon$ nhỏ và nhiều thông điệp đã đến nơi.
:::

::: exercise exr:bayg-lean-averaging {level=2 lean=true}
Chứng minh @lem:bayg-averaging trong Lean cho một tập hữu hạn các trạng thái. Cho $p$ là một hàm không âm trên một kiểu hữu hạn $\Omega$, cho một ánh xạ $\mathrm{cell} : \Omega \to \iota$ vào một kiểu hữu hạn cho phân hoạch, và cho $E$ là một tập hữu hạn các trạng thái. Chứng tỏ rằng nếu $p(E \cap C) = q \, p(C)$ với mọi ô $C$ có $p(C) > 0$, và $p(\Omega) > 0$, thì $p(E) / p(\Omega) = q$.
:::

## Cùng trao đổi

1. Tiên nghiệm chung nói rằng mọi khác biệt về niềm tin đều đến từ khác biệt về thông tin. Đây là một sự thật về con người, hay là một giả thiết tiện lợi? Một mô hình không có nó sẽ dự đoán gì về giao dịch và cá cược?
2. Trong trò chơi được làm thuần, mỗi người chơi hành động theo các động cơ riêng nhỏ. Điều này có làm cho các cân bằng hỗn hợp đáng tin hơn như những dự đoán về điều con người làm, hay chỉ như những mô tả về điều một người quan sát thấy?
3. Các trò chơi toàn cục chọn một cân bằng từ một nhiễu rất nhỏ. Nếu phép chọn không phụ thuộc vào độ lớn của nhiễu, thì nó phụ thuộc vào điều gì, và bạn có tin nó trong một bài toán phối hợp thực tế không?
4. Trong mô hình thị trường lao động, học vấn không làm tăng năng suất. Mô hình nói gì về giá trị của một tấm bằng, và nó bỏ qua điều gì?
