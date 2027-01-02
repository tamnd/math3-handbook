---
title: "Cân bằng hỗn hợp như lối chơi thuần"
source: content/C21-game-theory/06-bayesian-games/06-bayg-purification.md
source_hash: "e184c2af"
translator: agent
reviewed_by: ""
---

Trong một cân bằng hỗn hợp, mỗi người chơi bàng quan giữa các hành động trong giá của mình (@prop:sgam-support). Vậy cô không có lý do gì để dùng các xác suất cân bằng thay vì các xác suất khác, và cân bằng có vẻ không dựa trên điều gì cả. Harsanyi đã đưa ra một câu trả lời bằng các công cụ của chương này [@harsanyi1973]. Một người chơi không bao giờ bàng quan một cách chính xác, vì các lợi ích của cô có những phần riêng nhỏ mà người chơi kia không biết. Trong trò chơi Bayes với những phần như vậy, hầu hết mọi kiểu đều có một hành động tốt nhất ngặt và chơi hành động đó. Người chơi kia không thấy kiểu, nên đối với cô lối chơi thuần trông như một hành động ngẫu nhiên, và phân phối của nó gần với cân bằng hỗn hợp. Bước chuyển này từ lối chơi hỗn hợp sang lối chơi thuần được gọi là **phép làm thuần**. Mục này giải trọn vẹn một trò chơi rồi phát biểu định lý tổng quát.

## Trò khớp đồng xu với các cú sốc riêng

Nhắc lại trò khớp đồng xu từ Chương 2. Mỗi người chơi lật ra $H$ hoặc $T$. Người chơi $1$ thắng $1$ từ người chơi $2$ nếu hai đồng xu khớp nhau, và thua $1$ nếu chúng khác nhau, nên ma trận lợi ích của cô là $\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$. Trò chơi có một cân bằng, trong đó cả hai người chơi trộn $\frac12 H + \frac12 T$; điều kiện về giá (@prop:sgam-support) tìm ra nó.

Bây giờ thêm các cú sốc riêng. Cố định $\varepsilon > 0$. Người chơi $i$ có một kiểu $\theta_i$, phân phối đều trên $[0, 1]$; các kiểu của hai người chơi độc lập, và mỗi người chơi chỉ biết kiểu của chính mình. Lợi ích của người chơi $i$ là lợi ích của trò khớp đồng xu, cộng thêm $\varepsilon \theta_i$ khi cô chơi $H$. Vậy với $\varepsilon$ nhỏ, trò chơi gần với trò khớp đồng xu, và một người chơi có kiểu lớn thích $H$ hơn một chút so với một người chơi có kiểu nhỏ.

Cho $q$ là xác suất để người chơi $2$ chơi $H$, tính trên mọi kiểu của cô. Người chơi $1$ có kiểu $\theta_1$ nhận
$$ q - (1 - q) + \varepsilon \theta_1 = 2q - 1 + \varepsilon \theta_1 \ \text{từ } H, \qquad -q + (1 - q) = 1 - 2q \ \text{từ } T . $$
Vậy cô thích ngặt $H$ hơn khi $\varepsilon \theta_1 > 2 - 4q$ và thích ngặt $T$ hơn khi $\varepsilon \theta_1 < 2 - 4q$. Tương tự, nếu người chơi $1$ chơi $H$ với xác suất $p$, người chơi $2$ có kiểu $\theta_2$ nhận $1 - 2p + \varepsilon \theta_2$ từ $H$ và $2p - 1$ từ $T$, nên cô thích ngặt $H$ hơn khi $\varepsilon \theta_2 > 4p - 2$. Với mỗi $q$, có nhiều nhất một kiểu $\theta_1$ bàng quan (và với mỗi $p$, có nhiều nhất một $\theta_2$), một biến cố có xác suất $0$. Ta gọi một chiến lược là một *chiến lược ngưỡng* với ngưỡng $c$ nếu nó chơi $H$ khi $\theta_i > c$ và chơi $T$ khi $\theta_i < c$.

::: proposition prop:bayg-purified-pennies (Trò khớp đồng xu được làm thuần) {lean="none: không dự định nối với Lean"}
Với mọi $\varepsilon \in (0, 1]$, trò chơi với các cú sốc có một cân bằng Bayes-Nash trong đó người chơi $i$ dùng chiến lược ngưỡng với ngưỡng $c_i$, trong đó
$$ c_1 = \frac{8 - 2\varepsilon}{16 + \varepsilon^2}, \qquad c_2 = \frac{8 + 2\varepsilon}{16 + \varepsilon^2} . $$ {#eq:bayg-purified-thresholds}
Trong cân bằng đó, người chơi $1$ chơi $H$ với xác suất $p$ và người chơi $2$ chơi nó với xác suất $q$, trong đó
$$ p = \frac{8 + 2\varepsilon + \varepsilon^2}{16 + \varepsilon^2}, \qquad q = \frac{8 - 2\varepsilon + \varepsilon^2}{16 + \varepsilon^2} . $$
Mọi cân bằng Bayes-Nash đều trùng với cân bằng này, trừ trên các kiểu có xác suất $0$. Khi $\varepsilon \to 0$, các ngưỡng và các xác suất $p$ và $q$ dần tới $\frac12$.
:::

::: proof
Với $q \in [0, 1]$, cho $\operatorname{cl}(x) = \min(\max(x, 0), 1)$ và
$$ \varphi(q) = 1 - \operatorname{cl}\Bigl(\frac{2 - 4q}{\varepsilon}\Bigr), \qquad \psi(p) = 1 - \operatorname{cl}\Bigl(\frac{4p - 2}{\varepsilon}\Bigr) . $$
Cho người chơi $2$ dùng một chiến lược chơi $H$ với xác suất toàn phần $q$. Theo phép tính ở trên, khi đó một phản ứng tốt nhất của người chơi $1$ chơi $H$ khi $\theta_1 > (2 - 4q)/\varepsilon$ và chơi $T$ khi $\theta_1 < (2 - 4q)/\varepsilon$, nên nó chơi $H$ với xác suất $\varphi(q)$, vì $\theta_1$ phân phối đều trên $[0, 1]$. Tương tự, mọi phản ứng tốt nhất của người chơi $2$ chơi $H$ với xác suất $\psi(p)$. Như trong @sec:bayg-second-price, ta dùng dạng trung gian của định nghĩa: một bộ chiến lược là một cân bằng khi mọi kiểu đều phản ứng tốt nhất. Kiểu tại ngưỡng thì bàng quan và có thể chơi bất cứ gì, nhưng nó có xác suất $0$. Vậy trong mọi cân bằng, $p = \varphi(q)$ và $q = \psi(p)$, và các chiến lược là các chiến lược ngưỡng, sai khác các kiểu có xác suất $0$.

Hàm $\varphi$ không giảm và $\psi$ không tăng, nên $\varphi \circ \psi$ không tăng, và $p \mapsto p - \varphi(\psi(p))$ tăng ngặt. Vậy phương trình $p = \varphi(\psi(p))$ có nhiều nhất một nghiệm, và nghiệm đó xác định $q = \psi(p)$. Điều này chứng minh tính duy nhất.

Về sự tồn tại, đặt $c_1 = 1 - p$ và $c_2 = 1 - q$, các ngưỡng của hai người chơi. Nếu $c_1$ và $c_2$ nằm trong $[0, 1]$, các phương trình trở thành $c_1 = (2 - 4q)/\varepsilon$ và $c_2 = (4p - 2)/\varepsilon$, tức là
$$ \varepsilon c_1 = 4 c_2 - 2, \qquad \varepsilon c_2 = 2 - 4 c_1 . $$
Phương trình thứ hai cho $c_2 = (2 - 4c_1)/\varepsilon$, và phương trình thứ nhất trở thành $\varepsilon^2 c_1 = 8 - 16 c_1 - 2\varepsilon$. Vậy $c_1 = (8 - 2\varepsilon)/(16 + \varepsilon^2)$, và khi đó
$$ c_2 = \frac{2(16 + \varepsilon^2) - 4(8 - 2\varepsilon)}{\varepsilon(16 + \varepsilon^2)} = \frac{8 + 2\varepsilon}{16 + \varepsilon^2} . $$
Với $0 < \varepsilon \le 1$, các tử số nằm giữa $6$ và $10$ và các mẫu số nằm giữa $16$ và $17$, nên $c_1, c_2 \in (0, 1)$, và nghiệm này hợp lệ. Khi đó $p = 1 - c_1$ và $q = 1 - c_2$ cho các công thức đã phát biểu, và các giới hạn khi $\varepsilon \to 0$ suy ra từ chúng.
:::

Với $\varepsilon = \frac{1}{10}$, các ngưỡng là $c_1 = \frac{780}{1601}$ và $c_2 = \frac{820}{1601}$, và các xác suất là $p = \frac{821}{1601} \approx 0.5128$ và $q = \frac{781}{1601} \approx 0.4878$. @fig:bayg-purification vẽ bốn số này như các hàm của $\varepsilon$.

::: figure fig:bayg-purification {fig=c21-bayg-purification width=0.75}
Trò khớp đồng xu với các cú sốc riêng $\varepsilon \theta_i$. Các ngưỡng $c_1$, $c_2$ và các xác suất $p$, $q$ của hành động $H$ trong cân bằng Bayes-Nash duy nhất, với $\varepsilon \in (0, 1]$. Cả bốn số dần tới $\frac12$, cân bằng hỗn hợp của trò khớp đồng xu, khi $\varepsilon \to 0$.
:::

Mệnh đề cho thấy lý thuyết khẳng định điều gì. Với mỗi $\varepsilon$, không người chơi nào ngẫu nhiên hóa: mọi kiểu trừ kiểu ngưỡng, một biến cố có xác suất $0$, đều chơi một hành động thuần, và mỗi kiểu có một lý do ngặt cho hành động đó. Thế nhưng người chơi $2$ gặp hành động $H$ với xác suất $p$, gần $\frac12$, và lối chơi thuần của các kiểu của người chơi $1$ tái tạo chiến lược hỗn hợp của trò khớp đồng xu trong giới hạn. Xác suất $p$ lớn hơn $\frac12$ một chút vì các cú sốc ưu ái $H$; khi đó người chơi $2$ chơi $H$ ít hơn một chút, như một người chơi muốn không khớp.

::: remark rem:bayg-symmetric-shocks (Các cú sốc đối xứng)
Nếu thay vào đó các kiểu phân phối đều trên $[-1, 1]$, cùng phép tính với các ngưỡng $c_1 = c_2 = 0$ cho đúng $p = q = \frac12$, với mọi $\varepsilon > 0$. Khi đó một người chơi có kiểu $\theta_1$ thích $H$ hơn khi $\varepsilon \theta_1 > 2 - 4q = 0$, một biến cố có xác suất $\frac12$. Vậy với các cú sốc có phân phối đối xứng quanh $0$, phân phối của lối chơi thuần chính là cân bằng hỗn hợp. Ta đã chọn các kiểu trên $[0, 1]$ để thấy được quá trình tiến tới giới hạn.
:::

## Định lý của Harsanyi

Dạng tổng quát thay trò khớp đồng xu bằng một trò chơi hữu hạn bất kỳ và thay các cú sốc đều bằng các dao động ngẫu nhiên nhỏ trong các lợi ích. Chúng tôi phát biểu nó bằng lời của bản tóm tắt của bài báo, bản tóm tắt mà chúng tôi đã đọc.

::: theorem thm:bayg-harsanyi-purification (Định lý làm thuần của Harsanyi, chỉ phát biểu) {lean="none: chỉ phát biểu"}
Cho $\Gamma$ là một trò chơi hữu hạn dạng chiến lược, và cho $\Gamma^*_\varepsilon$ là một trò chơi bị nhiễu: $\Gamma$ với các dao động ngẫu nhiên nhỏ cỡ $\varepsilon$ trong các lợi ích, mà những người chơi khác không chắc chắn về chúng. Khi đó "hầu như luôn luôn" mọi cân bằng của $\Gamma$, thuần hay hỗn hợp, là giới hạn khi $\varepsilon \to 0$ của các cân bằng chiến lược thuần của $\Gamma^*_\varepsilon$. Các dao động làm cho những người chơi dùng các chiến lược thuần của mình xấp xỉ với các xác suất của cân bằng hỗn hợp [@harsanyi1973].
:::

Bản tóm tắt không nói "hầu như luôn luôn" loại trừ những gì hay các dao động phải thỏa mãn điều gì; các điều kiện này nằm trong bài báo, mà chúng tôi không mở. Khi đó câu trả lời cho câu hỏi ở phần mở đầu là thế này: một người chơi của một cân bằng hỗn hợp không cần chọn đúng các xác suất. Cô chơi hành động mà các động cơ riêng nhỏ của cô ưu ái, và các xác suất hiện ra với những người khác vì họ không biết các động cơ này.

::: check chk:bayg-purification
1. Với $\varepsilon = 1$, hãy tính $c_1$, $c_2$, $p$ và $q$ từ mệnh đề.
2. Trong trò chơi với các cú sốc, người chơi $1$ có kiểu $\theta_1 = 0.9$ chơi $H$ hay $T$ khi $\varepsilon = \frac{1}{10}$?
3. Vì sao chứng minh tính duy nhất cần $\varphi$ và $\psi$ đơn điệu theo hai chiều ngược nhau?
:::
