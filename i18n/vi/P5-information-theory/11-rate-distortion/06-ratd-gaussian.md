---
title: "Nguồn chuẩn"
source: content/P5-information-theory/11-rate-distortion/06-ratd-gaussian.md
source_hash: "f4530fda"
translator: agent
reviewed_by: ""
---

Một nhiệt độ hay áp suất của một âm thanh là một số thực, và ta lưu số đó bằng hữu hạn bit. Vậy độ méo không bao giờ có thể bằng 0. Ta đo sai số bình phương và lấy mô hình đơn giản nhất, gồm các số độc lập có phân phối chuẩn.

@fig:ratd-gaussian cho thấy kết quả của mục này. Đường cong có một công thức ngắn: cứ thêm một bit cho mỗi số thì sai số bình phương được chia cho 4.

::: figure fig:ratd-gaussian {fig=p5-ratd-gaussian width=1.0}
Cận $\frac12 \log \frac1D$, tính bằng bit, cho một biến chuẩn có phương sai 1. Các điểm tô đặc là các bộ lượng tử hóa có 2, 3, 4 và 8 ô, tìm được bằng các bước của Lloyd trong @sec:ratd-quantizers; mọi số hiệu của ô có cùng một độ dài cố định. Các điểm rỗng là các lưới có độ rộng 2 và 1 với một mã lý tưởng cho các số hiệu của ô.
:::

Bảng chữ cái bây giờ là $\mathbb{R}$, nên @def:ratd-code cần được diễn đạt lại. Một *mã có $M$ từ* có một bảng $c_1, \ldots, c_M$ gồm các điểm của $\mathbb{R}^n$ và một ánh xạ chọn một hàng $c(x)$ cho mỗi $x \in \mathbb{R}^n$. Ta giả sử rằng các ô của ánh xạ này có dạng sao cho trung bình của sai số bình phương tồn tại. Độ méo trung bình là $\frac1n \mathbb{E} \sum_i (X_i - c(X)_i)^2$.

::: theorem thm:ratd-gaussian (Nguồn chuẩn, sai số bình phương) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ độc lập và có phân phối $\mathcal{N}(0, \sigma^2)$, $\sigma > 0$, và cho $0 < D \le \sigma^2$.

1. Với mỗi $n \ge 1$, một mã có $M$ từ và có độ méo trung bình không vượt quá $D$ thỏa mãn
$$ \frac{\log M}n \ge \frac12 \log \frac{\sigma^2}D . $$ {#eq:ratd-gaussian}
2. Với mỗi $R > \frac12 \log \frac{\sigma^2}D$ và mọi $n$ đủ lớn, tồn tại một mã có $M \le 2^{nR}$ từ và có độ méo trung bình không vượt quá $D$.
:::

Với nguồn này, gọi $R(D)$ là cận dưới đúng của tốc độ của mọi mã có độ méo trung bình không vượt quá $D$. Định lý nói rằng $R(D) = \frac12 \log \frac{\sigma^2}D$ với $0 < D \le \sigma^2$. Với $D \ge \sigma^2$, một từ là đủ, đó là từ gồm các số 0.

Kế hoạch gồm bốn bước.

1. Với phần đảo, ta so sánh mật độ của nguồn với $M$ mật độ chuẩn, mỗi mật độ quanh một từ. Mọi mật độ này có tích phân 1.
2. Với các mã, ta xây dựng kênh ngược $V = aX + Z$ với nhiễu chuẩn.
3. Ta làm tròn $X$ và $V$ đến hữu hạn giá trị, sao cho @thm:ratd-coding áp dụng được.
4. Việc làm tròn không làm tăng thông tin, và có thể làm cho độ méo thay đổi ít tùy ý.

## Phần đảo

::: proof
*Phần 1.* Gọi $f$ là mật độ của $\mathcal{N}(0, \sigma^2)$, và với một số $c$, gọi $f_c$ là mật độ của $\mathcal{N}(c, D)$. Với $x$ và $c$ là các số thực, đặt
$$ s(x, c) = \log \frac{f_c(x)}{f(x)} = \frac12 \log \frac{\sigma^2}D + \frac{\log e}2 \Big( \frac{x^2}{\sigma^2} - \frac{(x - c)^2}D \Big) . $$ {#eq:ratd-gaussian-score}
Nếu $X$ có phân phối $\mathcal{N}(0, \sigma^2)$ thì với mỗi $c$, ta có
$$ \mathbb{E} \, 2^{s(X, c)} = \int f(x) \frac{f_c(x)}{f(x)} \, dx = \int f_c(x) \, dx = 1 . $$ {#eq:ratd-gaussian-one}

Với một từ $c = (c_1, \ldots, c_n)$ của bảng, đặt $S(x, c) = \sum_i s(x_i, c_i)$. Các $X_i$ độc lập, nên trung bình của tích $2^{S(X, c)}$ là tích của $n$ trung bình có dạng @eq:ratd-gaussian-one, và tích này bằng 1. Do đó tổng hữu hạn $Y = \sum_c 2^{S(X, c)}$ trên $M$ từ có trung bình $M$.

Tổng $Y$ ít nhất bằng số hạng của từ được chọn. Lôgarit nằm phía dưới tiếp tuyến của nó tại điểm $M$. Kết hợp lại, ta được
$$ S(X, c(X)) \le \log Y \le \log M + \Big( \frac YM - 1 \Big) \log e . $$
Lấy trung bình. Vế phải trở thành $\log M$. Gọi $D'$ là độ méo trung bình của mã. Theo @eq:ratd-gaussian-score và $\mathbb{E} X_i^2 = \sigma^2$, vế trái là
$$ \frac n2 \log \frac{\sigma^2}D + \frac{n \log e}2 \Big( 1 - \frac{D'}D \Big) , $$
và $D' \le D$ làm cho số hạng cuối không âm. Phần 1 được chứng minh.

*Phần 2.* Trước hết cho $D < \sigma^2$. Ta chứng minh rằng với mỗi $\delta > 0$ và mỗi $R > R_0 = \frac12 \log \frac{\sigma^2}D$, các mã có $M \le 2^{nR}$ từ và có độ méo trung bình không vượt quá $D + \delta$ tồn tại với mọi $n$ đủ lớn. Sau đó ta dùng điều này cho một $D$ nhỏ hơn một chút, như trong @cor:ratd-achievable, và $\delta$ không còn nữa. Với $D = \sigma^2$, từ gồm các số 0 là đủ.

*Kênh ngược.* Đặt $a = 1 - \frac D{\sigma^2}$, nên $0 < a < 1$. Cho $Z$ có phân phối $\mathcal{N}(0, aD)$, độc lập với $X$, và đặt $V = aX + Z$. Theo @ex:jd-normal-sum, biến $V$ có phân phối chuẩn với phương sai $a^2 \sigma^2 + aD = a(\sigma^2 - D) + aD = a \sigma^2$. Ngoài ra
$$ \mathbb{E} (X - V)^2 = (1 - a)^2 \sigma^2 + aD = \frac{D}{\sigma^2} D + aD = D . $$

*Làm tròn.* Cho $k \ge 1$ là một số nguyên và đặt $\Delta = \frac1k$. Cắt $[-k, k)$ thành các ô có độ rộng $\Delta$, và thêm hai đuôi $(-\infty, -k)$ và $[k, \infty)$. Ánh xạ $\rho$ đưa một ô đến trung điểm của ô, và đưa hai đuôi đến $-k$ và $k$. Đặt $X' = \rho(X)$ và $\hat X = \rho(V)$. Cả hai biến nhận hữu hạn giá trị, và mỗi giá trị $x'$ có xác suất dương.

*Thông tin.* Với một giá trị $x'$, gọi $g_{x'}$ là mật độ của $V$ khi biết $X' = x'$, và gọi $g$ là mật độ của $V$. Vậy $g = \sum_{x'} \mathbb{P}(X' = x') \, g_{x'}$. Khi biết $X' = x'$, biến $V$ là $Z$ cộng với một biến độc lập, và biến độc lập này có mật độ thuần trên một khoảng. Theo @prop:gchn-sum, mật độ $g_{x'}$ là thuần và
$$ h(V \mid X' = x') := - \int g_{x'} \log g_{x'} \ge h(Z) . $$ {#eq:ratd-gaussian-entropy}
Cho $B$ là một ô, đặt $t_0 = \frac{\mathbb{P}(V \in B \mid X' = x')}{\mathbb{P}(V \in B)}$ và $\phi(t) = t \log t$. Số $t_0$ dương, vì mật độ $g_{x'}$ dương. Hàm lồi $\phi$ nằm phía trên tiếp tuyến của nó tại $t_0$. Đặt $t = \frac{g_{x'}(v)}{g(v)}$, nhân với $g(v)$ và lấy tích phân trên $B$. Số hạng bậc nhất của tiếp tuyến có tích phân 0, nên
$$ \int_B g_{x'} \log \frac{g_{x'}}g \, dv \ge \mathbb{P}(V \in B) \, \phi(t_0) = \mathbb{P}(V \in B \mid X' = x') \log \frac{\mathbb{P}(V \in B \mid X' = x')}{\mathbb{P}(V \in B)} . $$ {#eq:ratd-gaussian-cells}
Đây là bất đẳng thức tổng lôgarit cho một ô. Cộng trên các ô, nhân với $\mathbb{P}(X' = x')$ và cộng theo $x'$. Các vế phải cho $I(X'; \hat X)$. Các tích phân của $g_{x'} |\log g|$ hội tụ theo @lem:gchn-tame, nên các vế trái cho $h(V) - \sum_{x'} \mathbb{P}(X' = x') \, h(V \mid X' = x')$. Theo @eq:ratd-gaussian-entropy, ta có
$$ I(X'; \hat X) \le h(V) - h(Z) = \frac12 \log \frac{2 \pi e \, a \sigma^2}{2 \pi e \, a D} = R_0 . $$ {#eq:ratd-gaussian-information}

*Độ méo.* Ta gán cho nguồn hữu hạn $X'$ hàm độ méo $d(x', \hat x) = \mathbb{E} \big( (X - \hat x)^2 \mid X' = x' \big)$. Đây là một bảng hữu hạn gồm các số hữu hạn, vì $X$ có mômen bậc hai. Gọi $X^\circ$ là một lần lấy thứ hai của $X$ từ cùng ô: khi biết $X'$, biến $X^\circ$ độc lập với $X$ và $V$, và có phân phối của $X$ khi biết $X'$. Theo @thm:tower-rule, $\mathbb{E} \, d(X', \hat X) = \mathbb{E} (X^\circ - \hat X)^2$. Viết
$$ X^\circ - \hat X = (X - V) + w \qquad \text{với } w = (X^\circ - X) + (V - \hat X) . $$
Với mỗi $\theta > 0$, ta có $(u + w)^2 \le (1 + \theta) u^2 + (1 + \frac1\theta) w^2$, nên
$$ \mathbb{E} \, d(X', \hat X) \le (1 + \theta) D + \Big( 1 + \frac1\theta \Big) \mathbb{E} \, w^2 . $$ {#eq:ratd-gaussian-distortion}
Trên các ô bị chặn, $|X^\circ - X|$ và $|V - \hat X|$ không vượt quá $\Delta$. Trong một đuôi, $(X^\circ - X)^2 \le X^2 + (X^\circ)^2$ và $(V - \hat X)^2 \le V^2$. Trên biến cố $|X| \ge k$, ta có $X^2 \le \frac{X^4}{k^2}$, và $V$ được xử lý theo cùng cách. Vậy
$$ \mathbb{E} \, w^2 \le 2 \, \mathbb{E} (X^\circ - X)^2 + 2 \, \mathbb{E} (V - \hat X)^2 \le 4 \Delta^2 + \frac{4 \, \mathbb{E} X^4 + 2 \, \mathbb{E} V^4}{k^2} . $$
Các mômen bậc bốn hữu hạn, nên $\mathbb{E} \, w^2 \to 0$ khi $k \to \infty$. Trước tiên ta chọn $\theta$, rồi chọn $k$ sao cho @eq:ratd-gaussian-distortion không vượt quá $D + \frac\delta2$.

*Mã.* Với nguồn hữu hạn $X'$ và bảng $d$, @eq:ratd-gaussian-information nói rằng $R(D + \frac\delta2) \le R_0 < R$. Theo @thm:ratd-coding, với mọi $n$ đủ lớn, có một mã với $M \le 2^{nR}$ thỏa mãn $\mathbb{E} \, d(X'^n, \hat X^n) \le D + \delta$. Ta dùng mã này cho nguồn thực: làm tròn mỗi $X_i$ thành $X'_i$, rồi áp dụng mã. Câu trả lời chỉ phụ thuộc vào $X'^n$. Khi biết $X'^n$, số $X_i$ có phân phối của $X$ trong ô $X'_i$. Vậy $\mathbb{E}(X_i - \hat X_i)^2 = \mathbb{E} \, d(X'_i, \hat X_i)$, và độ méo trung bình không vượt quá $D + \delta$.
:::

Số $a$ và biến $V$ có một ý nghĩa. Các câu trả lời tốt nhất không phải là các số chuẩn có phương sai $\sigma^2$. Phương sai của chúng nhỏ hơn và bằng $\sigma^2 - D$, giống như các câu trả lời tốt nhất cho đồng xu trong @ex:ratd-coin có ít số một hơn.

::: example ex:ratd-one-bit (Một bit cho mỗi số)
Cho $\sigma = 1$. Với một bit cho mỗi số, cận là $D = \frac14$. Cách đơn giản là lưu dấu và trả lời $\pm \sqrt{2/\pi} = \pm 0.798$. Sai số bình phương của cách này là $1 - \frac2\pi = 0.363$, như @sec:ratd-quantizers sẽ chỉ ra. Với sai số này, cận chỉ đòi hỏi $\frac12 \log \frac1{0.363} = 0.730$ bit. Vậy một mã cho các từ dài có thể tiết kiệm hơn một phần tư số bit.
:::

Chứng minh của phần đảo cho nhiều hơn những gì ta đã dùng. Với *mỗi* mã, có độ méo trung bình $D'$ bất kỳ, chứng minh nói rằng $\frac{\log M}n \ge \frac12 \log \frac{\sigma^2}D + \frac{\log e}2 (1 - \frac{D'}D)$. Xem như một hàm của $D'$, vế phải là tiếp tuyến của đường cong tại điểm $D$. Mục tiếp theo dùng các đường thẳng như vậy cho một nguồn bất kỳ.

::: check chk:ratd-gaussian
1. Một biến chuẩn có độ lệch chuẩn 8. Sai số bình phương 1 cần bao nhiêu bit cho mỗi số?
2. Bạn thêm một bit cho mỗi số. Độ lớn điển hình của sai số, tức là căn bậc hai của $D$, thay đổi thế nào?
3. Trong phần 2 của chứng minh, $a$ và phân phối của $V$ là gì khi $\sigma = 1$ và $D = \frac14$?
4. Vì sao chứng minh làm tròn $X$? Vì sao ta không thể áp dụng @thm:ratd-coding cho chính $X$?
:::
