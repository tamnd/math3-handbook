---
title: "Những người đấu giá không biết"
source: content/C21-game-theory/06-bayesian-games/01-bayg-opening.md
source_hash: "56e25a8b"
translator: agent
reviewed_by: ""
---

Hai người đấu giá muốn mua một bức tranh. Mỗi người đấu giá biết bức tranh đáng giá bao nhiêu đối với cô, tức là giá trị của cô, nhưng cô không biết giá trị của người đấu giá kia. Ta mô hình hóa điều này theo cách đơn giản nhất. Các giá trị $v_1$ và $v_2$ là các biến ngẫu nhiên độc lập, mỗi biến có phân phối đều trên $[0, 1]$, và cả hai người đấu giá đều biết điều này. Mỗi người đấu giá biết giá trị của chính mình, viết một giá đặt $b_i \ge 0$ vào một phong bì dán kín, và giá đặt cao hơn thắng bức tranh. Ta so sánh hai quy tắc định giá. Trong đấu giá giá thứ nhất, người thắng trả giá đặt của chính mình. Trong đấu giá giá thứ hai, người thắng trả giá đặt của người đấu giá kia. Một người đấu giá thắng nhận giá trị của mình trừ đi giá phải trả, và một người đấu giá thua nhận $0$.

Bắt đầu với đấu giá giá thứ hai. Giả sử người đấu giá $1$ có giá trị $v$, và giá đặt kia là $c$. Nếu người đấu giá $1$ đặt $v$, cô thắng khi và chỉ khi $c < v$, và khi đó cô nhận $v - c > 0$. Mọi giá đặt khác chỉ làm đổi kết quả khi $c$ nằm giữa giá đặt đó và $v$. Khi đó một giá đặt cao hơn thắng với giá $c > v$, tức là bị lỗ, và một giá đặt thấp hơn làm mất một khoản lãi $v - c > 0$. Vậy giá đặt $v$ không bao giờ tệ hơn một giá đặt khác, dù người đấu giá kia làm gì. @sec:bayg-second-price chứng minh điều này kể cả khi có hòa. Nếu cả hai người đấu giá đặt giá bằng giá trị của mình, người bán nhận giá trị thấp hơn, và trung bình của nó là
$$ \mathbb{E}[\min(v_1, v_2)] = \int_0^1 \mathbb{P}(\min(v_1, v_2) > t) \, dt = \int_0^1 (1 - t)^2 \, dt = \frac13 , $$
theo công thức đuôi (@prop:tail-formula) và tính độc lập của các giá trị.

Trong đấu giá giá thứ nhất, một giá đặt bằng giá trị cho lợi ích $0$, nên một người đấu giá phải đặt thấp hơn giá trị của mình. Thấp hơn bao nhiêu thì phụ thuộc vào việc người đấu giá kia làm gì. Giả sử người đấu giá $2$ đặt một nửa giá trị của cô, $b_2 = v_2/2$. Người đấu giá $1$ có giá trị $v$ và giá đặt $b \in [0, \frac12]$ thắng khi $v_2/2 < b$, với xác suất $2b$. Vậy lợi ích kỳ vọng của cô là
$$ \pi(b) = (v - b) \cdot 2b . $$ {#eq:bayg-opening-payoff}
Parabol này đạt cực đại tại $b = v/2$. Một giá đặt $b > \frac12$ chắc chắn thắng và cho $v - b < v - \frac12 = \pi(\frac12)$, nên nó tệ hơn giá đặt $\frac12$. Vậy giá đặt $v/2$ là câu trả lời tốt nhất của mọi giá trị $v$ đối với quy tắc "đặt một nửa giá trị của bạn". Do tính đối xứng, điều tương tự đúng với người đấu giá $2$, và cặp quy tắc là một cân bằng. Người bán nhận giá đặt cao hơn, tức là một nửa giá trị cao hơn, và
$$ \mathbb{E}\Bigl[\tfrac12 \max(v_1, v_2)\Bigr] = \frac12 \int_0^1 \bigl(1 - t^2\bigr) \, dt = \frac12 \cdot \frac23 = \frac13 . $$
Hai cuộc đấu giá cho người bán cùng một doanh thu kỳ vọng. Khung trái của @fig:bayg-opening vẽ hai quy tắc đặt giá, và khung phải vẽ lợi ích kỳ vọng của giá đặt $b$ với hai giá trị.

Sự bằng nhau của các doanh thu có phải là một sự tình cờ không? @sec:bayg-first-price cho thấy là không. Với $n$ người đấu giá có các giá trị cùng một phân phối liên tục, cân bằng đối xứng của đấu giá giá thứ nhất có một công thức chính xác, và doanh thu kỳ vọng của nó bằng doanh thu kỳ vọng của đấu giá giá thứ hai. Với các giá trị đều, doanh thu là $(n - 1)/(n + 1)$: $\frac13$, $\frac12$ và $\frac23$ với $n = 2$, $3$ và $5$.

Lập luận trên có một dạng mà chương này làm cho chính xác. Đối tượng mà người đấu giá $1$ trả lời không phải là một giá đặt, vì cô không biết giá đặt của người đấu giá $2$. Đó là một quy tắc cho một giá đặt với mỗi giá trị của người đấu giá $2$: một chiến lược trong một trò chơi mà thông tin riêng của mỗi người chơi là một phần của mô hình. Các giá trị là các kiểu của các người chơi, và phân phối đều là tiên nghiệm chung của chúng. Mỗi kiểu của người đấu giá $1$ cực đại hóa lợi ích kỳ vọng của mình, trong đó kỳ vọng lấy theo các kiểu của người đấu giá $2$. @sec:bayg-games biến điều này thành một định nghĩa, cân bằng Bayes-Nash, và chứng minh rằng các trò chơi hữu hạn loại này có một cân bằng như vậy. Câu hỏi của chương là các cân bằng như vậy trông như thế nào, và thông tin riêng làm gì với cách chơi.

::: check chk:bayg-opening
1. Trong đấu giá giá thứ nhất, người đấu giá $2$ đặt một nửa giá trị của cô. Giá đặt nào là tốt nhất cho người đấu giá $1$ có giá trị $0.6$, và lợi ích kỳ vọng của cô là bao nhiêu?
2. Trong đấu giá giá thứ hai, cả hai người đấu giá đặt giá bằng giá trị của mình. Trung bình người đấu giá $1$ có giá trị $v$ trả bao nhiêu, tính cả khoản trả $0$ khi cô thua?
3. Với ba người đấu giá trong đấu giá giá thứ nhất, hai người kia đặt một nửa giá trị của họ. Giá đặt $v/2$ có còn tốt nhất với giá trị $v$ không?
:::
