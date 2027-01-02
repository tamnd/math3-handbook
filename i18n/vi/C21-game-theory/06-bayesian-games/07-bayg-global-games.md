---
title: "Trò chơi toàn cục"
source: content/C21-game-theory/06-bayesian-games/07-bayg-global-games.md
source_hash: "e538c0ee"
translator: agent
reviewed_by: ""
---

Nhiều trò chơi phối hợp có hai cân bằng ngặt, và lý thuyết của Chương 1 không nói những người chơi đạt tới cân bằng nào. Carlsson và van Damme đã phát hiện rằng một lượng nhỏ nhiễu riêng về các lợi ích loại bỏ được tính đa cân bằng này [@carlssonvandamme1993]. Một trò chơi thuộc loại này, trong đó mỗi người chơi thấy các lợi ích qua một nhiễu riêng, được gọi là một **trò chơi toàn cục**. Mục này chứng minh phép chọn của họ cho một trò chơi, theo bài tổng quan của Morris và Shin [@morrisshin2003, Section 2.1], rồi phát biểu định lý tổng quát của họ.

## Trò chơi đầu tư

Hai người chơi chọn đầu tư ($I$) hoặc không đầu tư ($N$). Không đầu tư cho $0$. Đầu tư cho $\theta$ nếu người chơi kia cũng đầu tư, và cho $\theta - 1$ nếu cô ấy không đầu tư:
$$ \begin{array}{c|cc} & I & N \\ \hline I & \theta, \ \theta & \theta - 1, \ 0 \\ N & 0, \ \theta - 1 & 0, \ 0 \end{array} $$
Ở đây $\theta$ là một số thực, trạng thái của nền kinh tế. Nếu cả hai người chơi đều biết $\theta$, trò chơi có ba trường hợp. Với $\theta > 1$, đầu tư là trội ngặt. Với $\theta < 0$, không đầu tư là trội ngặt. Với $0 < \theta < 1$, cả $(I, I)$ và $(N, N)$ đều là các cân bằng ngặt: mỗi người chơi đầu tư nếu cô kỳ vọng người kia đầu tư, và luật chơi không cho biết nên giữ kỳ vọng nào.

Bây giờ những người chơi thấy $\theta$ với nhiễu. Người chơi $i$ quan sát tín hiệu $x_i = \theta + \sigma \varepsilon_i$, trong đó $\sigma > 0$, và $\varepsilon_1$, $\varepsilon_2$ là các biến chuẩn tắc độc lập, độc lập với $\theta$. Morris và Shin lấy tiên nghiệm của $\theta$ là phân phối đều trên toàn bộ đường thẳng. Đây không phải là một phân phối xác suất, nhưng nó cho các niềm tin được xác định tốt sau một tín hiệu, và ta lấy các niềm tin này làm mô hình. Một người chơi có tín hiệu $x$ tin rằng $\theta = x - \sigma \varepsilon_i$, nên $\theta$ có [[normal-distribution|phân phối chuẩn]] $N(x, \sigma^2)$ (@def:normal-law, @thm:normal-affine), và tin rằng tín hiệu của người chơi kia là
$$ x_j = \theta + \sigma \varepsilon_j = x - \sigma \varepsilon_i + \sigma \varepsilon_j , $$
với phân phối chuẩn $N(x, 2\sigma^2)$, vì là tổng của các biến chuẩn độc lập (@ex:jd-normal-sum). Vậy cả hai người chơi gặp cùng một loại bất định, và các kiểu là các tín hiệu. Một chiến lược là một hàm đo được (Borel) $s_i : \mathbb{R} \to \{I, N\}$. Một chiến lược là một *chiến lược ngưỡng* với ngưỡng $k$ nếu nó chơi $I$ khi $x > k$ và chơi $N$ khi $x < k$.

## Phần lợi thêm từ việc đầu tư

Với một tín hiệu $x$ và một chiến lược $s_j$ của người chơi kia, phần lợi thêm của đầu tư so với không đầu tư là
$$ \mathbb{E}[\theta \mid x] - \mathbb{P}\bigl(s_j(x_j) = N \mid x\bigr) = x - \mathbb{P}\bigl(s_j(x_j) = N \mid x\bigr) , $$
vì đầu tư cho $\theta$ trừ đi $1$ trên biến cố người kia không đầu tư. Khi $s_j$ là chiến lược ngưỡng với ngưỡng $k$, biến cố đó là $\{x_j \le k\}$, sai khác một biến cố có xác suất $0$, và với hàm phân phối chuẩn tắc $\Phi$ (@def:standard-normal-cdf), phần lợi thêm là
$$ h(x, k) = x - \Phi\Bigl(\frac{k - x}{\sigma\sqrt{2}}\Bigr) . $$ {#eq:bayg-global-gain}

::: lemma lem:bayg-global-gain (Hàm lợi thêm) {lean="none: không dự định nối với Lean"}
1. $h$ liên tục, tăng ngặt theo $x$ và giảm ngặt theo $k$.
2. Với mỗi $k$, có đúng một $b(k)$ với $h(b(k), k) = 0$, và $0 < b(k) < 1$. Hàm $b$ tăng ngặt.
3. $h(k, k) = k - \frac12$, nên $b(k) = k$ khi và chỉ khi $k = \frac12$.
4. Nếu $s_j$ chơi $I$ tại mọi tín hiệu lớn hơn $k$, thì phần lợi thêm tại $x$ khi đối đầu với $s_j$ ít nhất bằng $h(x, k)$. Nếu $s_j$ chơi $N$ tại mọi tín hiệu nhỏ hơn $k$, thì phần lợi thêm nhiều nhất bằng $h(x, k)$.
:::

::: proof
Phần 1: $\Phi$ liên tục và tăng ngặt, nên $\Phi((k - x)/(\sigma\sqrt2))$ giảm ngặt theo $x$ và tăng ngặt theo $k$. Phần 2: $h(0, k) = -\Phi(\cdot) < 0$ và $h(1, k) = 1 - \Phi(\cdot) > 0$, vì $0 < \Phi < 1$. Theo định lý giá trị trung gian và phần 1, $h(\cdot, k)$ có đúng một không điểm, và nó nằm trong $(0, 1)$. Nếu $k < k'$, thì $h(b(k), k') < h(b(k), k) = 0$, nên không điểm $b(k')$ của hàm tăng $h(\cdot, k')$ nằm bên phải $b(k)$. Phần 3: $\Phi(0) = \frac12$. Phần 4: trong trường hợp thứ nhất, biến cố $\{s_j(x_j) = N\}$ nằm trong $\{x_j \le k\}$, có xác suất khi biết $x$ là $\Phi((k - x)/(\sigma\sqrt2))$; trong trường hợp thứ hai, nó chứa $\{x_j < k\}$, có cùng xác suất đó.
:::

Phần 4 là lý do khiến trò chơi dễ xử lý: đầu tư hấp dẫn hơn khi người chơi kia đầu tư thường xuyên hơn, nên phần lợi thêm khi đối đầu với một chiến lược bất kỳ bị kẹp giữa các phần lợi thêm khi đối đầu với các ngưỡng.

## Loại bỏ lặp

Với một tập liên tục các kiểu, phép loại bỏ lặp tác động theo từng tín hiệu. Cho $S$ là một tập các chiến lược của người chơi kia. Một hành động *bị trội ngặt tại tín hiệu $x$* đối với $S$ nếu hành động kia cho một lợi ích kỳ vọng lớn hơn ngặt tại $x$ khi đối đầu với mọi chiến lược trong $S$. Cho $S^0$ là tập mọi chiến lược. Cho $S^{m + 1}$ là tập các chiến lược trong $S^m$ mà không tại tín hiệu nào chơi một hành động bị trội ngặt ở đó đối với $S^m$. Trò chơi đối xứng, nên cùng các tập này dùng được cho cả hai người chơi. Đây là phép loại bỏ lặp của @def:sgam-elimination, thực hiện cho mọi kiểu cùng một lúc.

Định nghĩa hai dãy bởi $\bar k_1 = 1$, $\underline k_1 = 0$, và
$$ \bar k_{m + 1} = b(\bar k_m), \qquad \underline k_{m + 1} = b(\underline k_m) . $$

::: theorem thm:bayg-global-games (Một ngưỡng duy nhất) {lean="none: không dự định nối với Lean"}
Trong trò chơi đầu tư với nhiễu chuẩn và với mọi $\sigma > 0$:

1. Với mọi $m \ge 1$, mọi chiến lược trong $S^m$ chơi $I$ tại mọi tín hiệu $x > \bar k_m$ và chơi $N$ tại mọi tín hiệu $x < \underline k_m$.
2. Dãy $(\bar k_m)$ giảm và dãy $(\underline k_m)$ tăng, và cả hai hội tụ về $\frac12$.
3. Một chiến lược sống sót qua mọi vòng, tức là nằm trong $\bigcap_m S^m$, khi và chỉ khi nó chơi $I$ tại mọi $x > \frac12$ và chơi $N$ tại mọi $x < \frac12$.
4. Các chiến lược ngưỡng với ngưỡng $\frac12$ tạo thành một cân bằng Bayes-Nash, và mọi cân bằng Bayes-Nash trong đó mọi kiểu đều phản ứng tốt nhất đều gồm các chiến lược như vậy. Chỉ có hành động tại tín hiệu $\frac12$, có xác suất $0$, là tự do.
:::

::: proof
Phần 1, quy nạp theo $m$. Với $m = 1$: phần lợi thêm tại $x$ khi đối đầu với một chiến lược bất kỳ nằm giữa $x - 1$ và $x$. Vậy với $x > 1$, hành động $N$ bị trội ngặt tại $x$, và với $x < 0$, hành động $I$ bị trội ngặt. Do đó mọi chiến lược trong $S^1$ chơi $I$ ở trên $1 = \bar k_1$ và chơi $N$ ở dưới $0 = \underline k_1$. Giả sử phần 1 đúng với $m$. Mọi chiến lược trong $S^m$ chơi $I$ ở trên $\bar k_m$, nên theo phần 4 của @lem:bayg-global-gain, phần lợi thêm tại $x$ khi đối đầu với nó ít nhất bằng $h(x, \bar k_m)$, một số dương khi $x > b(\bar k_m) = \bar k_{m + 1}$. Vậy tại các $x$ như vậy, hành động $N$ bị trội ngặt đối với $S^m$, và mọi chiến lược trong $S^{m + 1}$ chơi $I$ ở đó. Tương tự, phần lợi thêm khi đối đầu với mọi chiến lược trong $S^m$ nhiều nhất bằng $h(x, \underline k_m) < 0$ khi $x < \underline k_{m + 1}$, và mọi chiến lược trong $S^{m + 1}$ chơi $N$ ở đó.

Phần 2. Theo phần 2 của bổ đề, $\bar k_2 = b(1) < 1 = \bar k_1$; nếu $\bar k_{m + 1} < \bar k_m$, thì $\bar k_{m + 2} = b(\bar k_{m + 1}) < b(\bar k_m) = \bar k_{m + 1}$, vì $b$ tăng. Tương tự, $\underline k_2 = b(0) > 0$ và $(\underline k_m)$ tăng. Mọi số hạng đều nằm trong $[0, 1]$, nên cả hai dãy hội tụ, về các giới hạn $\bar k$ và $\underline k$. Từ $h(\bar k_{m + 1}, \bar k_m) = 0$ và tính liên tục của $h$, ta được $h(\bar k, \bar k) = 0$, nên $\bar k = \frac12$ theo phần 3 của bổ đề; tương tự $\underline k = \frac12$.

Phần 3. Nếu một chiến lược nằm trong mọi $S^m$, các phần 1 và 2 cho thấy nó chơi $I$ tại mọi $x > \frac12$, vì một $x$ như vậy lớn hơn $\bar k_m$ với $m$ lớn, và chơi $N$ tại mọi $x < \frac12$. Ngược lại, cho $S^*$ là tập các chiến lược có tính chất này; ta chứng minh $S^* \subseteq S^m$ bằng quy nạp. Điều đó đúng với $m = 0$. Giả sử $S^* \subseteq S^m$, và cho $s^*$ là chiến lược ngưỡng với ngưỡng $\frac12$ chơi $I$ tại $\frac12$; nó nằm trong $S^* \subseteq S^m$. Khi đối đầu với $s^*$, phần lợi thêm tại $x$ là $h(x, \frac12)$, dương khi $x > \frac12$, bằng không tại $x = \frac12$, và âm khi $x < \frac12$. Vậy tại $x > \frac12$, hành động $I$ không bị trội ngặt đối với $S^m$, vì nó làm tốt hơn khi đối đầu với $s^*$; tại $x < \frac12$, hành động $N$ không bị trội ngặt; và tại $x = \frac12$, không hành động nào bị trội ngặt. Vậy không chiến lược nào của $S^*$ chơi một hành động bị trội ngặt, và $S^* \subseteq S^{m + 1}$.

Phần 4. Nếu cả hai người chơi dùng các chiến lược ngưỡng với ngưỡng $\frac12$, phần lợi thêm tại $x$ là $h(x, \frac12)$, có cùng dấu với $x - \frac12$, nên mọi kiểu đều phản ứng tốt nhất. Ngược lại, cho $(s_1, s_2)$ là một cân bằng trong đó mọi kiểu đều phản ứng tốt nhất. Bằng quy nạp, cả hai chiến lược nằm trong mọi $S^m$. Thật vậy, nếu chúng nằm trong $S^m$, thì hành động của $s_i$ tại mỗi $x$ là một phản ứng tốt nhất với $s_j \in S^m$, nên nó không bị trội ngặt đối với $S^m$, và $s_i \in S^{m + 1}$. Theo phần 3, cả hai chiến lược chơi $I$ ở trên $\frac12$ và chơi $N$ ở dưới.
:::

Ngưỡng $\frac12$ không phụ thuộc vào $\sigma$. Khi $\sigma \to 0$, các tín hiệu trở nên chính xác, và định lý vẫn nói: hãy đầu tư khi và chỉ khi $\theta$ lớn hơn $\frac12$, sai khác một sai số nhỏ. Vậy trong hai cân bằng ngặt của trò chơi với $0 < \theta < 1$, nhiễu chọn $(I, I)$ khi $\theta > \frac12$ và chọn $(N, N)$ khi $\theta < \frac12$. Phép chọn đến từ sự bất định về điều mà người chơi kia thấy, chứ không đến từ độ lớn của nhiễu. Một người chơi có tín hiệu $\frac12$ tin rằng, dù $\sigma$ bằng bao nhiêu, người chơi kia có tín hiệu cao hơn với xác suất đúng bằng $\frac12$, và niềm tin này cố định ngưỡng.

@fig:bayg-global-games vẽ hàm $h$ và phép lặp. Số vòng cần thiết phụ thuộc vào $\sigma$. Độ dốc của $b$ tại $\frac12$ là $a/(1 + a)$ với $a = 1/(2\sigma\sqrt{\pi})$, theo phép đạo hàm hàm ẩn của $h(b(k), k) = 0$. Nó gần $1$ khi $\sigma$ nhỏ, nên các vòng tiến triển chậm. Chương trình của chương này tính các dãy bằng số dấu phẩy động. Với $\sigma = 0.1$, dãy trên bắt đầu bằng $1$, $0.8521$, $0.7547$, $0.6861$, $0.6367$, $0.6006$, và dãy dưới là ảnh đối xứng $1 - \bar k_m$ của nó. Cả hai dãy tới cách $\frac12$ không quá $10^{-9}$ sau $14$ lần áp dụng $b$ với $\sigma = 1$, sau $66$ lần với $\sigma = 0.1$, và sau $571$ lần với $\sigma = 0.01$. @exr:bayg-global-compute đề nghị bạn tái tạo các số đếm này.

::: figure fig:bayg-global-games {fig=c21-bayg-global-games width=0.97}
Trò chơi đầu tư với $\sigma = 0.1$. Trái: phần lợi thêm $h(x, k)$ của đầu tư khi đối đầu với ngưỡng $k$, với $k = 0$, $\frac12$ và $1$; mỗi đường cong cắt $0$ tại $b(k)$. Phải: ánh xạ $b$ và đường chéo, với các bước của các dãy $\bar k_m$ từ $1$ và $\underline k_m$ từ $0$, gặp nhau tại điểm bất động $\frac12$.
:::

## Trội về rủi ro và định lý tổng quát

Cân bằng được chọn có một mô tả theo trò chơi với $\theta$ đã biết. Với $0 < \theta < 1$, so sánh các tổn thất do một sự lệch. Tại $(I, I)$, một người chơi chuyển sang $N$ mất $\theta$; tại $(N, N)$, một người chơi chuyển sang $I$ mất $0 - (\theta - 1) = 1 - \theta$. Cân bằng $(I, I)$ được gọi là *trội về rủi ro* nếu tích của hai tổn thất của những người chơi tại $(I, I)$ lớn hơn tại $(N, N)$, ở đây là $\theta^2 > (1 - \theta)^2$, điều này xảy ra khi và chỉ khi $\theta > \frac12$. Vậy nhiễu chọn cân bằng trội về rủi ro. Carlsson và van Damme đã chứng minh rằng điều này đúng tổng quát cho các trò chơi có hai người chơi và hai hành động. Chúng tôi phát biểu định lý của họ như Morris và Shin phát biểu nó [@morrisshin2003, Section 4.1]; chúng tôi không mở bài báo của Carlsson và van Damme.

::: proposition prop:bayg-carlsson-van-damme (Carlsson và van Damme, chỉ phát biểu) {lean="none: chỉ phát biểu"}
Cho các lợi ích của một trò chơi có hai người chơi và hai hành động tạo thành một vectơ $\theta \in \mathbb{R}^8$. Cho $\theta$ được rút theo một mật độ dương ngặt, khả vi liên tục và bị chặn trên $\mathbb{R}^8$. Cho mỗi người chơi $i$ quan sát $\theta + \sigma \varepsilon_i$, trong đó $\varepsilon_1$ và $\varepsilon_2$ độc lập với $\theta$ và có một mật độ đồng thời liên tục với giá bị chặn. Khi đó, khi $\sigma \to 0$, mọi dãy các bộ chiến lược sống sót qua phép loại bỏ lặp các chiến lược bị trội ngặt đều hội tụ về một giới hạn duy nhất. Giới hạn không phụ thuộc vào phân phối của nhiễu. Tại một vectơ lợi ích mà trò chơi của nó có một cân bằng Nash duy nhất, giới hạn chơi cân bằng đó; tại một vectơ lợi ích mà trò chơi của nó có hai cân bằng Nash ngặt, giới hạn chơi cân bằng trội về rủi ro [@carlssonvandamme1993].
:::

Morris và Shin nói thêm rằng các điều kiện này là đủ và rằng khung của bài báo gốc tổng quát hơn một chút. Bài tổng quan của họ cũng xét các trò chơi có nhiều người chơi và nhiều hành động, và các ứng dụng như khủng hoảng tiền tệ và rút tiền ồ ạt khỏi ngân hàng. @exr:bayg-global-cost dịch chuyển ngưỡng bằng cách thay đổi chi phí của việc đầu tư mà không có người chơi kia. @exr:bayg-email-game cho thấy điều ngược lại cũng có thể xảy ra: một trò chơi trong đó những người chơi gần như chắc chắn về trạng thái, nhưng chỉ cân bằng thận trọng sống sót.

::: check chk:bayg-global-games
1. Trong trò chơi với $\theta = 0.7$ đã biết, cân bằng nào trội về rủi ro?
2. Một người chơi có tín hiệu $x = 0.6$ kỳ vọng người chơi kia dùng ngưỡng $\frac12$. Khi biết $x$, xác suất để người chơi kia đầu tư là bao nhiêu, với $\sigma = 0.1$? Hãy biểu diễn nó qua $\Phi$.
3. Vì sao phần 1 của định lý cần phần 4 của bổ đề, chứ không chỉ cần hàm $h$?
:::
