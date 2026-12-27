---
title: "Chuỗi và ellipsoid"
source: content/P7-mathematical-statistics/08-minimax-bounds/07-mnlb-series.md
source_hash: "0bae1d99"
translator: agent
reviewed_by: ""
---

Trong một cơ sở trực chuẩn, một hàm là một dãy hệ số. Khi đó việc ước lượng một hàm trở thành việc ước lượng nhiều kỳ vọng của các phân phối chuẩn.

## Từ hồi quy đến một dãy

Lấy mô hình hồi quy @eq:mnlb-regression với các sai số từ $N(0, \sigma^2)$ và $n$ lẻ. Các hàm $\varphi_1 = 1$ và, với $k \ge 1$,
$$ \varphi_{2k}(x) = \sqrt2 \cos 2\pi k x , \qquad \varphi_{2k+1}(x) = \sqrt2 \sin 2\pi k x $$ {#eq:mnlb-basis}
là một hệ trực chuẩn trong $L^2[0, 1]$. Với $j, k \le n$, ta cũng có $\frac1n \sum_i \varphi_j(x_i) \varphi_k(x_i) = \mathbf{1}_{j = k}$. Thật vậy, các tích này là tổng của các cosin và sin có tần số $q$, $\lvert q \rvert < n$. Mặt khác, $\sum_i e^{2\pi \mathrm{i} q i/n} = 0$ với $0 < \lvert q \rvert < n$. Vậy các số $y_j = \frac1n \sum_i Y_i \varphi_j(x_i)$ độc lập và có phân phối chuẩn, với phương sai $\varepsilon^2 = \frac{\sigma^2}{n}$. Các kỳ vọng $\frac1n \sum_i g(x_i) \varphi_j(x_i)$ của chúng gần bằng các hệ số $\theta_j = \int_0^1 g \varphi_j$. Ta không xét sự khác biệt nhỏ này. Từ đây về sau ta lấy mô hình
$$ y_j = \theta_j + \varepsilon \xi_j , \qquad j = 1, 2, \ldots , $$ {#eq:mnlb-sequence}
với các $\xi_j \sim N(0, 1)$ độc lập và một mức nhiễu $\varepsilon > 0$ đã biết. Với $\hat g = \sum_j \hat\theta_j \varphi_j$, sai số bình phương tích phân là $\sum_j (\hat\theta_j - \theta_j)^2$. Một ước lượng $\hat g = \sum_j c_j y_j \varphi_j$ với các số $c_j$ cố định là một **ước lượng bằng chuỗi trực giao**.

Một hàm trơn có các hệ số nhỏ khi $j$ lớn. Với $\beta > 0$ và $Q > 0$, **ellipsoid Sobolev** là
$$ \Theta(\beta, Q) = \Big\{ \theta : \sum_{j=1}^\infty j^{2\beta} \theta_j^2 \le Q \Big\} . $$ {#eq:mnlb-ellipsoid}
Nếu $\beta$ là một số nguyên và $g$ là một hàm trơn có chu kỳ $1$ thì $\int (g^{(\beta)})^2 = \sum_k (2\pi k)^{2\beta} (\theta_{2k}^2 + \theta_{2k+1}^2)$. Vì $2k \le 2k + 1 \le 3k$, một cận cho tích phân này và cho $\theta_1$ đưa $\theta$ vào một ellipsoid.

::: theorem thm:mnlb-projection (Phép chiếu lên các hệ số đầu tiên) {lean="none: Mathlib không có mô hình dãy"}
Cho $\varepsilon^2 \le Q$, gọi $N$ là phần nguyên của $(Q/\varepsilon^2)^{1/(2\beta + 1)}$, và đặt $r = Q^{1/(2\beta + 1)} \varepsilon^{4\beta/(2\beta + 1)}$. Ước lượng chiếu, với $\hat\theta_j = y_j$ khi $j \le N$ và $\hat\theta_j = 0$ khi $j > N$, thỏa mãn
$$ \sup_{\theta \in \Theta(\beta, Q)} E \sum_{j=1}^\infty (\hat\theta_j - \theta_j)^2 \le 2 r . $$ {#eq:mnlb-projection}
Với mỗi ước lượng, cận trên đúng này ít nhất là $\frac{r}{13}$.
:::

::: proof
*Cận trên.* Rủi ro là $N \varepsilon^2 + \sum_{j > N} \theta_j^2$. Số hạng thứ nhất không vượt quá $(Q/\varepsilon^2)^{1/(2\beta + 1)} \varepsilon^2 = r$. Số hạng thứ hai không vượt quá $(N + 1)^{-2\beta} \sum_{j > N} j^{2\beta} \theta_j^2 \le (\varepsilon^2/Q)^{2\beta/(2\beta + 1)} Q = r$.

*Cận dưới.* Lấy $2^N$ điểm với $\theta_j = \pm \varepsilon$ khi $j \le N$ và $\theta_j = 0$ khi $j > N$. Các điểm này nằm trong ellipsoid, vì $\sum_{j \le N} j^{2\beta} \varepsilon^2 \le N^{2\beta + 1} \varepsilon^2 \le Q$. Bình phương khoảng cách giữa hai điểm bằng $4 \varepsilon^2$ nhân với số các dấu khác nhau. Các phân phối ứng với hai đỉnh kề chỉ khác nhau ở một tọa độ, $N(\varepsilon, \varepsilon^2)$ so với $N(-\varepsilon, \varepsilon^2)$, nên $1 - d_{TV} = 2 \Phi(-1) = 0.3173$. Theo @thm:mnlb-assouad với $s = \varepsilon$, rủi ro lớn nhất ít nhất là $\frac N2 \varepsilon^2 \cdot 0.3173$. Với một số $t \ge 1$, phần nguyên của nó ít nhất là $\frac t2$. Vậy cận này ít nhất là $0.0793 \, r > \frac{r}{13}$.
:::

Vậy $r$ là tốc độ minimax khi $\varepsilon$ nhỏ, theo cùng nghĩa như khi $n$ lớn. Với $\varepsilon^2 = \frac{\sigma^2}{n}$, tốc độ này một lần nữa là $n^{-2\beta/(2\beta + 1)}$. Hai cận hơn kém nhau $26$ lần. Ta có thể tìm được hằng số chính xác không?

## Quy tắc tuyến tính tốt nhất

Co lại các hệ số dần từng bước thì tốt hơn là giữ nguyên hoặc bỏ hẳn chúng. Đặt $t_+ = \max(t, 0)$.

::: proposition prop:mnlb-linear-minimax (Quy tắc minimax tuyến tính cho một ellipsoid) {lean="none: Mathlib không có mô hình dãy"}
Cho $0 < a_1 \le a_2 \le \cdots$ với $a_j \to \infty$, và đặt $\Theta = \{\theta : \sum_j a_j^2 \theta_j^2 \le Q\}$. Có đúng một số $\mu > 0$ với
$$ \varepsilon^2 \sum_{j=1}^\infty a_j \Big( \frac1\mu - a_j \Big)_+ = Q . $$ {#eq:mnlb-mu}
Đặt $c_j = (1 - \mu a_j)_+$. Quy tắc $\hat\theta_j = c_j y_j$ làm cho rủi ro lớn nhất trên $\Theta$ đạt giá trị nhỏ nhất trong mọi quy tắc tuyến tính $\hat\theta = C y$, trong đó $C$ là một ma trận vô hạn thỏa mãn $\sum_k C_{jk}^2 < \infty$ với mỗi $j$, để các tổng hội tụ. Rủi ro này là
$$ \varepsilon^2 \sum_{j=1}^\infty (1 - \mu a_j)_+ . $$ {#eq:mnlb-linear-risk}
:::

::: proof
Vế trái của @eq:mnlb-mu là một tổng hữu hạn. Xem như một hàm của $t = \frac1\mu$, vế này bằng $0$ với $t \le a_1$, và sau đó liên tục và tăng tới $\infty$. Vậy có đúng một nghiệm.

*Điểm xấu nhất cho quy tắc này.* Rủi ro của quy tắc là $\varepsilon^2 \sum_j c_j^2 + \sum_j (1 - c_j)^2 \theta_j^2$, và $1 - c_j = \min(1, \mu a_j)$. Vậy với $\theta \in \Theta$, rủi ro không vượt quá
$$ \varepsilon^2 \sum_j c_j^2 + \mu^2 Q = \varepsilon^2 \sum_j c_j^2 + \varepsilon^2 \sum_j \mu a_j (1 - \mu a_j)_+ = \varepsilon^2 \sum_j c_j . $$ {#eq:mnlb-linear-upper}
Bước thứ nhất dùng @eq:mnlb-mu, và bước cuối dùng $\mu a_j = 1 - c_j$ khi $c_j > 0$.

*Không quy tắc tuyến tính nào tốt hơn.* Đặt $\theta_j^{*2} = \varepsilon^2 \big( \frac{1}{\mu a_j} - 1 \big)_+$. Theo @eq:mnlb-mu, $\sum_j a_j^2 \theta_j^{*2} = Q$. Mọi điểm $(\eta_j \theta^*_j)$ với các dấu $\eta_j = \pm 1$ đều thuộc $\Theta$. Vì $\theta^*_j = 0$ khi $\mu a_j \ge 1$, chỉ có hữu hạn điểm như vậy, và rủi ro lớn nhất của $Cy$ ít nhất bằng trung bình của các rủi ro trên các điểm này. Trong trung bình đó, các tích $\eta_j \eta_k$ với $j \ne k$ triệt tiêu. Vậy tọa độ thứ $j$ đóng góp
$$ \begin{aligned} & \sum_k C_{jk}^2 (\theta_k^{*2} + \varepsilon^2) - 2 C_{jj} \theta_j^{*2} + \theta_j^{*2} \\ & \qquad \ge C_{jj}^2 (\theta_j^{*2} + \varepsilon^2) - 2 C_{jj} \theta_j^{*2} + \theta_j^{*2} \ge \frac{\varepsilon^2 \theta_j^{*2}}{\theta_j^{*2} + \varepsilon^2} . \end{aligned} $$
Bước cuối lấy giá trị nhỏ nhất theo $C_{jj}$, đạt được tại $\theta_j^{*2}/(\theta_j^{*2} + \varepsilon^2)$. Với $\theta^*$ đã chọn, tỉ số này là $1 - \mu a_j$ nếu $\mu a_j < 1$, và là $0$ nếu không. Vậy tổng theo $j$ là $\varepsilon^2 \sum_j c_j$.
:::

Với $a_j = j^\beta$, ta có thể tính giới hạn khi $\varepsilon \to 0$ bằng cách thay các tổng bằng tích phân. Rủi ro của quy tắc tuyến tính tốt nhất là $(1 + o(1)) P_\beta \, r$ với $r$ trong @thm:mnlb-projection và
$$ P_\beta = \Big( \frac{\beta}{\beta + 1} \Big)^{2\beta/(2\beta + 1)} (2\beta + 1)^{1/(2\beta + 1)} . $$ {#eq:mnlb-pinsker-constant}
@exr:mnlb-pinsker thực hiện phép tính này. Năm 1980 Mark Pinsker chứng minh rằng các quy tắc phi tuyến không giúp được gì thêm trong giới hạn. Ta phát biểu định lý của ông mà không chứng minh.

::: theorem thm:mnlb-pinsker (Định lý Pinsker) {lean="none: không có trong Mathlib"}
Trong mô hình @eq:mnlb-sequence, cho $a_j$, $\Theta$ và $\mu$ như trong @prop:mnlb-linear-minimax. Khi $\varepsilon \to 0$, rủi ro minimax trên $\Theta$ trong mọi ước lượng là $(1 + o(1)) \, \varepsilon^2 \sum_j (1 - \mu a_j)_+$. Vậy với $\Theta(\beta, Q)$, rủi ro này là $(1 + o(1)) P_\beta \, r$.
:::

Số $P_\beta$ là **hằng số Pinsker** của ellipsoid này [@pinsker1980; @nussbaum1999]. Ta có $P_1 = \big( \frac34 \big)^{1/3} = 0.9086$, $P_2 = 0.9975$ và $P_3 = 1.0319$. Sự hội tụ này nhanh. Với $\beta = Q = 1$, rủi ro của quy tắc tuyến tính tốt nhất chia cho $r$ là $0.8855$ khi $\varepsilon = 0.01$ và $0.9036$ khi $\varepsilon = 0.001$. Phép chiếu tốt nhất có giới hạn $3 \cdot 2^{-2/3} = 1.890$ với $\beta = 1$, nên rủi ro của nó gấp $2.08$ lần mức tối ưu.

::: check chk:mnlb-series
1. Cho $\varepsilon = 0.01$, $Q = 1$ và $\beta = 1$. Tìm $N$ và hai cận của @thm:mnlb-projection.
2. Quy tắc tuyến tính tốt nhất cho những hệ số nào bằng $0$?
3. Một quy tắc minimax cho ellipsoid $\Theta(1, 1)$ có tốt cho $\Theta(2, 1)$ không?
:::
