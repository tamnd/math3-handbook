---
title: "Các cận dưới trong thống kê"
source: content/P5-information-theory/08-fano-converse/07-cnvs-minimax.md
source_hash: "3d3a5459"
translator: agent
reviewed_by: ""
---

Một phòng thí nghiệm có 100 chiếc máy. Mỗi máy thất bại trong một lần thử với một xác suất riêng chưa biết, và mỗi máy được thử 1000 lần. Ta có thể biết 100 xác suất này chính xác đến đâu? Ước lượng tự nhiên lấy tần suất thất bại của mỗi máy. Liệu một phương pháp khéo léo nhìn vào toàn bộ dữ liệu cùng một lúc có thể tốt hơn nhiều không?

Bất đẳng thức Fano trả lời bằng một thủ thuật. Chọn một số vectơ gồm các xác suất có thể có, sao cho các vectơ này cách xa nhau. Nếu một hàm ước lượng luôn ở gần giá trị đúng, thì hàm này sẽ cho ta biết vectơ nào trong số đó là vectơ đúng. Nhưng dữ liệu có thể không mang đủ bit cho việc đó.

Nhắc lại rằng một không gian mêtric là một tập $\Theta$ với một khoảng cách $\rho$ đối xứng, thỏa mãn bất đẳng thức tam giác, và bằng 0 khi và chỉ khi hai điểm bằng nhau. Một *hàm ước lượng* là một hàm $T$ từ tập mọi dữ liệu đến $\Theta$.

::: theorem thm:cnvs-minimax (Phương pháp Fano) {lean="none: chưa có trong Mathlib"}
Cho $\theta_1, \ldots, \theta_M$ với $M \ge 2$ là các điểm của một không gian mêtric $(\Theta, \rho)$ có $\rho(\theta_i, \theta_j) \ge 2s$ với mọi $i \ne j$, trong đó $s > 0$. Cho $P_1, \ldots, P_M$ là các phân phối trên một tập hữu hạn, trong đó $P_j$ là phân phối của dữ liệu $Z$ nếu $\theta_j$ là giá trị đúng. Khi đó mỗi hàm ước lượng $T$ thỏa mãn
$$ \max_{1 \le j \le M} \mathbb{E}_j \big[ \rho(T(Z), \theta_j) \big] \ge s \, \Big( 1 - \frac{I + 1}{\log M} \Big) , $$ {#eq:cnvs-minimax}
trong đó $\mathbb{E}_j$ là trung bình khi $Z$ có phân phối $P_j$, và $I$ là thông tin giữa $Z$ và một chỉ số có phân phối đều. Hơn nữa,
$$ I \le \frac1{M^2} \sum_{i=1}^M \sum_{j=1}^M D(P_i \,\Vert\, P_j) . $$ {#eq:cnvs-pairs}
:::

::: proof
Cho chỉ số $J$ có phân phối đều trên $\{1, \ldots, M\}$, và cho $Z$ có phân phối $P_j$ khi biết $J = j$. Ta biến hàm ước lượng thành một phép đoán cho $J$. Gọi $\hat J$ là chỉ số của điểm $\theta_i$ gần $T(Z)$ nhất, và là chỉ số nhỏ nhất như vậy nếu có nhiều chỉ số.

*Một phép đoán sai phải trả giá đắt.* Giả sử $\rho(T(Z), \theta_j) < s$. Với $i \ne j$, bất đẳng thức tam giác cho $\rho(T(Z), \theta_i) \ge 2s - \rho(T(Z), \theta_j) > s$. Vậy $\theta_j$ là điểm gần nhất duy nhất, và $\hat J = j$. Nói cách khác, $\hat J \ne j$ kéo theo $\rho(T(Z), \theta_j) \ge s$. Theo @thm:markov-inequality,
$$ \mathbb{E}_j \big[ \rho(T(Z), \theta_j) \big] \ge s \, P_j(\hat J \ne j) . $$

*Nhiều phép đoán sai.* Số lớn nhất trong $M$ trung bình này ít nhất bằng trung bình của chúng. Trung bình đó ít nhất là $s \cdot \mathbb{P}(\hat J \ne J)$, và @cor:cnvs-uniform-guess, áp dụng cho $J \to Z \to \hat J$, dẫn đến @eq:cnvs-minimax.

*Cận cho $I$.* Gọi $\bar P = \frac1M \sum_i P_i$ là phân phối của $Z$. Theo @eq:mutu-mean-divergence, $I = \frac1M \sum_j D(P_j \,\Vert\, \bar P)$. Độ phân kỳ là hàm lồi theo phân phối thứ hai (@thm:mutu-jointly-convex với $p_1 = p_2$, dùng $M - 1$ lần), nên $D(P_j \,\Vert\, \bar P) \le \frac1M \sum_i D(P_j \,\Vert\, P_i)$.
:::

Cách dùng bất đẳng thức Fano này được gọi là **phương pháp Fano**. Vế trái của @eq:cnvs-minimax nói về trường hợp xấu nhất. Điều này là bắt buộc, vì hàm ước lượng hằng $T = \theta_1$ là hoàn hảo nếu $\theta_1$ tình cờ là giá trị đúng.

@fig:cnvs-packing cho thấy sự xung đột. Các điểm phải cách xa nhau, để một phép đoán sai phải trả giá bằng một khoảng cách $s$ lớn. Các điểm phải nhiều, để $\log M$ lớn. Nhưng các phân phối của chúng phải gần nhau, để dữ liệu nói lên ít điều.

::: figure fig:cnvs-packing {fig=p5-cnvs-packing width=1.0}
Các điểm tách nhau cùng với các hình tròn bán kính $s$ của chúng. Khoảng cách giữa hai điểm ít nhất là $2s$. Nếu giá trị ước lượng $T$ nằm bên trong hình tròn của một điểm, thì điểm này là điểm gần nhất duy nhất. Một giá trị ước lượng nằm ngoài mọi hình tròn cách giá trị đúng ít nhất $s$.
:::

## Nhiều đồng xu

Ta dùng phương pháp này cho $d$ đồng xu với các xác suất chưa biết $\theta = (\theta_1, \ldots, \theta_d)$. Mỗi đồng xu được tung $n$ lần, và mọi lần tung đều độc lập. Sai số của một giá trị ước lượng là tổng theo các đồng xu, $\rho(T, \theta) = \sum_i |T_i - \theta_i|$.

Trước hết ta cần nhiều điểm. Hai vectơ với các phần tử $1$ và $-1$ được gọi là *cách xa nhau* nếu chúng khác nhau tại hơn $\frac d4$ vị trí.

::: lemma lem:cnvs-sign-vectors (Nhiều vectơ cách xa nhau) {lean="none: chưa có trong Mathlib"}
Với mỗi $d \ge 1$ có ít nhất $e^{d/8}$ vectơ trong $\{-1, 1\}^d$ đôi một cách xa nhau.
:::

::: proof
Cố định một vectơ $v$ và chọn $u$ theo phân phối đều từ $2^d$ vectơ. Số $S$ các vị trí mà $u$ và $v$ khác nhau là tổng của $d$ bit cân đối độc lập, với trung bình $\frac d2$. Theo @thm:hoeffding, $\mathbb{P}(S \le \frac d4) \le e^{-2 (d/4)^2 / d} = e^{-d/8}$. Vậy có không quá $2^d e^{-d/8}$ vectơ không cách xa $v$, và chính $v$ là một trong số đó.

Bây giờ ta chọn một cách tham lam. Lấy một vectơ bất kỳ, loại bỏ mọi vectơ không cách xa vectơ đó, và lặp lại với những vectơ còn lại. Mỗi bước loại bỏ không quá $2^d e^{-d/8}$ vectơ, nên có ít nhất $e^{d/8}$ bước.
:::

::: example ex:cnvs-coins (Cái giá của $d$ xác suất chưa biết)
*Các phân phối.* Lấy $M \ge e^{d/8}$ vectơ $v$ từ bổ đề và một số $0 < \eta < \frac12$. Các đồng xu ứng với chỉ số $v$ có các xác suất $\frac12 + \eta v_i$. Hai điểm như vậy khác nhau $2\eta$ tại hơn $\frac d4$ vị trí, nên khoảng cách giữa chúng lớn hơn $\frac{\eta d}2$, và ta có thể lấy $s = \frac{\eta d}4$.

*Thông tin.* Dữ liệu $Z$ là $nd$ bit, nên $H(Z) \le nd$. Khi biết $v$, dữ liệu là $nd$ bit độc lập, mỗi bit với entropy $h(\frac12 + \eta)$. Vậy
$$ I \le nd \, \big( 1 - h(\tfrac12 + \eta) \big) \le 4 \eta^2 nd \log e . $$ {#eq:cnvs-coins-information}
Để thấy bước cuối cùng, lưu ý rằng $1 - h(\frac12 + \eta)$ là trung bình của $\log (2 p(z))$ theo phân phối $p = (\frac12 + \eta, \frac12 - \eta)$. Theo @thm:jensen, trung bình này không vượt quá $\log \sum_z 2 p(z)^2 = \log (1 + 4 \eta^2)$, và $\ln (1 + u) \le u$.

*Cách chọn $\eta$.* Đặt $\eta = \frac1{8 \sqrt n}$. Khi đó $I \le \frac d{16} \log e$, và $\log M \ge \frac d8 \log e$. Vậy
$$ \frac{I + 1}{\log M} \le \frac12 + \frac8{d \log e} \le \frac34 \qquad \text{với } d \ge 23 . $$
Theo @thm:cnvs-minimax, với mỗi hàm ước lượng có các xác suất $\theta$ sao cho
$$ \mathbb{E}_\theta \Big[ \sum_{i=1}^d |T_i - \theta_i| \Big] \ge \frac{\eta d}4 \cdot \frac14 = \frac1{128} \cdot \frac d{\sqrt n} \qquad (d \ge 23, \ n \ge 1) . $$ {#eq:cnvs-coins}
:::

Các tần suất là một hàm ước lượng có sai số không vượt quá $\frac d{2 \sqrt n}$. Thật vậy, mỗi tần suất có phương sai $\frac{\theta_i (1 - \theta_i)}n \le \frac1{4n}$, và theo @thm:jensen khoảng cách trung bình từ tần suất đó đến $\theta_i$ không vượt quá căn bậc hai của số này. Vậy trong trường hợp xấu nhất, không phương pháp nào tốt hơn các tần suất quá 64 lần, với mọi $d \ge 23$ và mọi $n$. Sai số có cấp $\frac d{\sqrt n}$, và không ý tưởng nào có thể thay đổi cấp này.

Với $d = 100$ và $n = 1000$, các tần suất có sai số không vượt quá 1.58, còn @eq:cnvs-coins cho ít nhất 0.0247. Ta đã mất một phần trong các bước cuối. Chính định lý, với $M \ge 268338$ vectơ, cận thứ nhất của @eq:cnvs-coins-information và $\eta = 0.0044$, cho 0.0698. Hằng số của phương pháp này yếu, nhưng tốc độ theo $d$ và $n$ là đúng.

Với ít đồng xu, phương pháp không cho biết gì. Số vectơ mà bổ đề hứa hẹn có $\log M = \frac d8 \log e$, và số này nhỏ hơn 1 với $d \le 5$. Khi đó vế phải của @eq:cnvs-minimax là số âm. Với một đồng xu, tốt hơn là so sánh hai phân phối.

::: check chk:cnvs-minimax
1. Cho $M = 1024$ điểm có các khoảng cách đôi một ít nhất là 0.2, và cho $I = 4$ bit. Bạn được cận dưới nào?
2. @thm:cnvs-minimax nói gì nếu mọi phân phối $P_j$ đều bằng nhau? Hãy giải thích, không dùng định lý, vì sao không hàm ước lượng nào có thể làm tốt hơn.
3. Trong @ex:cnvs-coins, mỗi đồng xu được tung nhiều gấp 4 lần. Cận dưới thay đổi thế nào?
:::
