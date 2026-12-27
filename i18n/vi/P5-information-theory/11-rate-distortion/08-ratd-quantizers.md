---
title: "Bộ lượng tử hóa cho một số"
source: content/P5-information-theory/11-rate-distortion/08-ratd-quantizers.md
source_hash: "e180793f"
translator: agent
reviewed_by: ""
---

Các mã của định lý làm việc trên những từ dài, và bảng của các mã đó quá lớn đối với mọi máy. Một cảm biến làm một việc đơn giản hơn nhiều. Cảm biến làm tròn riêng từng số. Cách làm này tốn thêm bao nhiêu?

::: definition def:ratd-quantizer (Bộ lượng tử hóa vô hướng) {lean="none: chưa có trong Mathlib"}
Một **bộ lượng tử hóa vô hướng** cắt $\mathbb{R}$ thành hữu hạn hoặc đếm được khoảng, gọi là các *ô*, và gán cho mỗi ô một điểm. Ánh xạ $Q$ đưa mỗi số đến điểm của ô chứa số đó. Với một số ngẫu nhiên $X$, sai số bình phương trung bình là $\mathbb{E} (X - Q(X))^2$.
:::

Ta đếm số bit theo một trong hai cách. Nếu có $k$ ô và mọi số hiệu của ô có cùng một độ dài thì tốc độ là $\log k$. Nếu sau đó ta dùng một mã của Chương 5 cho các từ dài gồm các số hiệu của ô thì tốc độ gần bằng entropy của số hiệu của ô. Ta gọi cách thứ hai này là *mã lý tưởng*.

## Một lưới với một mã lý tưởng

Bộ lượng tử hóa đơn giản nhất là một lưới. Mọi ô có độ rộng $\Delta$, và điểm của một ô là điểm chính giữa của ô. @fig:ratd-grid cho thấy cái giá của cách này đối với một biến chuẩn.

::: figure fig:ratd-grid {fig=p5-ratd-grid width=0.9}
Phần hao của một lưới với một mã lý tưởng, cho một biến chuẩn có $\sigma = 1$. Phần hao là entropy của số hiệu của ô trừ đi cận $\frac12 \log \frac1D$ tại cùng sai số bình phương $D$. Về bên trái, với các lưới mịn hơn, phần hao dần tới 0.2546 bit.
:::

::: proposition prop:ratd-quarter-bit (Một phần tư bit) {lean="none: chưa có trong Mathlib"}
Cho $X$ có phân phối $\mathcal{N}(0, \sigma^2)$. Với $\Delta > 0$, lấy các ô $[k \Delta, (k + 1) \Delta)$ với mọi số nguyên $k$, cùng với trung điểm của chúng. Gọi $H_\Delta$ là entropy của số hiệu của ô và $D_\Delta$ là sai số bình phương trung bình. Khi $\Delta \to 0$, ta có
$$ \frac{D_\Delta}{\Delta^2 / 12} \to 1 \qquad \text{và} \qquad H_\Delta - \frac12 \log \frac{\sigma^2}{D_\Delta} \to \frac12 \log \frac{2 \pi e}{12} = 0.2546 . $$ {#eq:ratd-quarter-bit}
:::

::: proof
Gọi $f$ là mật độ của $X$ và $p_k$ là xác suất của ô $B_k = [k \Delta, (k + 1) \Delta)$. Theo định lý giá trị trung bình cho tích phân, $p_k = \Delta f(\xi_k)$ với một $\xi_k$ nào đó trong ô đóng.

*Entropy.* Ta có $- p_k \log p_k = p_k \log \frac1\Delta - \int_{B_k} f(x) \log f(\xi_k) \, dx$. Cộng theo $k$ và trừ đi $h(X) = - \int f \log f$, ta được
$$ H_\Delta - \log \frac1\Delta - h(X) = \sum_k \int_{B_k} f(x) \log \frac{f(x)}{f(\xi_k)} \, dx . $$ {#eq:ratd-grid-entropy}
Ở đây $\log f$ là một hàm bậc hai. Với $x$ trong ô $B_k$, ta có
$$ \Big| \log \frac{f(x)}{f(\xi_k)} \Big| = \frac{\log e}{2 \sigma^2} \, \lvert \xi_k - x \rvert \, \lvert \xi_k + x \rvert \le \frac{\log e}{2 \sigma^2} \, \Delta \, (2 \lvert x \rvert + \Delta) . $$
Vậy vế phải của @eq:ratd-grid-entropy có giá trị tuyệt đối không vượt quá $\frac{\log e}{2 \sigma^2} \Delta \, (2 \, \mathbb{E} \lvert X \rvert + \Delta)$. Mọi chuỗi đều hội tụ, và cận này dần tới 0 cùng với $\Delta$.

*Sai số.* Gọi $c_k$ là điểm chính giữa của $B_k$. Khi đó $\int_{B_k} (x - c_k)^2 \, dx = \frac{\Delta^3}{12}$, và $\sum_k f(\xi_k) \frac{\Delta^3}{12} = \frac{\Delta^2}{12} \sum_k p_k = \frac{\Delta^2}{12}$. Trên ô này $(x - c_k)^2 \le \frac{\Delta^2}4$, và $\lvert f(x) - f(\xi_k) \rvert$ không vượt quá tích phân của $\lvert f' \rvert$ trên ô. Vậy
$$ \Big| D_\Delta - \frac{\Delta^2}{12} \Big| \le \sum_k \frac{\Delta^2}4 \cdot \Delta \int_{B_k} \lvert f'(x) \rvert \, dx = \frac{\Delta^3}4 \cdot 2 f(0) , $$
vì $f$ tăng đến $f(0)$ rồi lại giảm. Chia cho $\frac{\Delta^2}{12}$, ta được khẳng định thứ nhất.

*Kết hợp lại.* Theo hai bước trên, ta có
$$ H_\Delta - \frac12 \log \frac{\sigma^2}{D_\Delta} = \Big( H_\Delta - \log \frac1\Delta \Big) + \frac12 \log \frac{D_\Delta}{\sigma^2 \Delta^2} \to h(X) + \frac12 \log \frac1{12 \sigma^2} . $$
Thay $h(X) = \frac12 \log (2 \pi e \sigma^2)$ từ @eq:gchn-normal-entropy vào.
:::

Với $D_\Delta \le \sigma^2$, số $\frac12 \log \frac{\sigma^2}{D_\Delta}$ là $R(D_\Delta)$, theo @thm:ratd-gaussian. Vậy mệnh đề so sánh hai phương pháp có cùng sai số. Giới hạn không phụ thuộc vào $\sigma$. Phần hao đến gần giới hạn từ sớm, như chương trình cho thấy với $\sigma = 1$. Cột cuối cùng được làm tròn từ hiệu chính xác.

| $\Delta$ | entropy $H_\Delta$ | sai số bình phương $D_\Delta$ | cận $R(D_\Delta)$ | phần hao |
| --- | --- | --- | --- | --- |
| 1 | 2.105 | 0.08333 | 1.792 | 0.312 |
| $\frac12$ | 3.062 | 0.02083 | 2.792 | 0.269 |
| $\frac14$ | 4.051 | 0.00521 | 3.792 | 0.258 |

Vậy từ 12 bit trở lên, không ai cần một bảng các từ ngẫu nhiên. Phép làm tròn cùng với một mã tốt cho các số hiệu của ô chỉ hao khoảng 2 phần trăm. Với một hoặc hai bit, phần hao chiếm một phần đáng kể của toàn bộ số bit.

## Ít ô

Khi có ít ô, cách chọn các ô là quan trọng. Ta bắt đầu với hai ô.

::: proposition prop:ratd-two-cells (Hai ô tốt nhất) {lean="none: chưa có trong Mathlib"}
Cho $X$ có phân phối chuẩn với phương sai 1. Một bộ lượng tử hóa cắt $\mathbb{R}$ tại một điểm $t$ có sai số bình phương trung bình ít nhất là $1 - \frac2\pi = 0.3634$. Giá trị này đạt được với $t = 0$ và các điểm $\pm \sqrt{2 / \pi}$.
:::

::: proof
Gọi $\varphi$ là mật độ của $X$ và $\Phi$ là hàm phân phối của $X$. Do tính đối xứng, ta có thể lấy $t \ge 0$. Với một ô $B$ có xác suất $P$, điểm tốt nhất là trung bình $m = \frac1P \int_B x \varphi(x) \, dx$, và sai số của ô là $\int_B x^2 \varphi(x) \, dx - P m^2$. Vì $\int_t^\infty x \varphi(x) \, dx = \varphi(t)$, sai số của hai ô với các điểm tốt nhất của chúng là
$$ 1 - \frac{\varphi(t)^2}{1 - \Phi(t)} - \frac{\varphi(t)^2}{\Phi(t)} = 1 - \frac{\varphi(t)^2}{\Phi(t) (1 - \Phi(t))} . $$ {#eq:ratd-two-cells}
Với $t = 0$, phân số này là $\frac{1/(2 \pi)}{1/4} = \frac2\pi$, và các điểm là $\pm 2 \varphi(0) = \pm \sqrt{2/\pi}$.

Với $t > 0$, đặt $u = \mathbb{P}(\lvert X \rvert \le t) = 2 \Phi(t) - 1$, nên $\Phi(t) (1 - \Phi(t)) = \frac{1 - u^2}4$. Cho $Y$ là một biến chuẩn thứ hai cùng phân phối, độc lập với $X$. Khi đó $u^2$ là xác suất để $(X, Y)$ nằm trong hình vuông $[-t, t]^2$. Hình vuông này nằm trong đĩa có bán kính $t \sqrt 2$, và theo @ex:jd-polar-normal, đĩa này có xác suất $1 - e^{-t^2}$. Vậy $1 - u^2 \ge e^{-t^2} = 2 \pi \varphi(t)^2$, và phân số trong @eq:ratd-two-cells không vượt quá $\frac2\pi$.
:::

Điều này chứng minh con số 0.363 của @ex:ratd-one-bit. Cả hai ô có xác suất $\frac12$, nên một mã lý tưởng cũng không thể tiết kiệm được gì.

Với nhiều ô hơn, không có công thức nào như vậy. Trong một bản ghi nhớ năm 1957, Stuart Lloyd mô tả một phương pháp lặp lại hai bước [@lloyd1982].

1. Giữ nguyên các điểm, và gán mỗi số cho một điểm gần nhất. Các ô mới là các khoảng.
2. Giữ nguyên các ô, và chuyển mỗi điểm đến trung bình của $X$ trong ô của điểm đó. Một ô có xác suất 0 giữ nguyên điểm của mình.

::: proposition prop:ratd-lloyd (Các bước của Lloyd) {lean="none: chưa có trong Mathlib"}
Cho $X$ là một số ngẫu nhiên với $\mathbb{E} X^2 < \infty$. Không có bước nào của phương pháp làm tăng sai số bình phương trung bình, nên các sai số hội tụ. Nếu bước thứ hai chuyển các điểm $c_i$ của các ô $B_i$ đến các điểm $m_i$ thì sai số giảm đúng một lượng bằng
$$ \sum_i \mathbb{P}(X \in B_i) \, (c_i - m_i)^2 . $$ {#eq:ratd-lloyd}
:::

::: proof
Trong bước thứ nhất, $(X - Q(X))^2$ trở thành $\min_i (X - c_i)^2$, và không có cách chọn ô nào làm cho số này nhỏ hơn, với bất kỳ giá trị nào của $X$. Với bước thứ hai, đặt $P = \mathbb{P}(X \in B_i) > 0$, và lấy trung bình theo phân phối của $X$ trong ô $B_i$. Trong ô này $\mathbb{E}(X - c_i)^2 = \mathbb{E} (X - m_i)^2 + (c_i - m_i)^2$, vì $m_i$ là trung bình của $X$. Nhân với $P$ và cộng trên các ô. Các sai số không tăng và không âm, nên có một giới hạn.
:::

@fig:ratd-lloyd cho thấy phương pháp bắt đầu thế nào từ những điểm không tốt.

::: figure fig:ratd-lloyd {fig=p5-ratd-lloyd width=1.0 panels=3}
Phương pháp Lloyd cho một biến chuẩn và bốn điểm. (a) Lúc bắt đầu, với các điểm 0, 1, 2, 3 và các ô của chúng. (b) Sau một vòng lặp. (c) Sau mười vòng lặp. Sai số bình phương giảm từ 0.542 xuống 0.312 rồi xuống 0.136.
:::

Sau 200 vòng lặp, các điểm là $\pm 0.4528$ và $\pm 1.5104$ với bốn chữ số thập phân, và sai số là 0.1175. Với hai bit, cận $R(D) = 2$ cho $D = \frac1{16} = 0.0625$.

Mệnh đề không nói rằng các điểm hội tụ, và cũng không nói rằng giới hạn là bộ lượng tử hóa tốt nhất. Phương pháp có thể dừng quá sớm.

::: example ex:ratd-lloyd-stuck (Hai chỗ dừng)
Cho $X$ có phân phối đều trên ba số 0, 4, 9, và lấy hai điểm. Các điểm 2 và 9 có các ô $\{0, 4\}$ và $\{9\}$. Mỗi điểm là trung bình của ô của nó, nên không có gì di chuyển. Sai số là $\frac{4 + 4 + 0}3 = 2.67$.

Các điểm 0 và 6.5 có các ô $\{0\}$ và $\{4, 9\}$, vì điểm chính giữa hai điểm này là 3.25. Một lần nữa, không có gì di chuyển. Nhưng sai số là $\frac{2 \cdot 2.5^2}3 = 4.17$. Khi dùng phương pháp này, người ta thử nhiều điểm xuất phát và giữ kết quả tốt nhất.
:::

## Một mã khối làm bộ lượng tử hóa

Đối với bit, một bộ lượng tử hóa cho một chữ cái là vô ích: bộ này giữ bit hoặc làm mất bit. Vậy ta làm tròn một từ. Một mã sửa lỗi có thể làm việc này khi các vai trò của nó được đổi chỗ.

::: example ex:ratd-hamming (Bảy bit trong bốn bit)
Mã Hamming của @ex:ccth-hamming có 16 từ gồm 7 bit, và hai từ bất kỳ trong số đó khác nhau tại ít nhất 3 vị trí. Vậy 16 hình cầu có bán kính 1 không giao nhau. Mỗi hình cầu có 8 từ, và $16 \cdot 8 = 128$. Các hình cầu phủ mọi từ, và không có từ nào được phủ hai lần.

Thay một từ bằng tâm của hình cầu chứa từ đó, và lưu số thứ tự của tâm trong 4 bit. Với các bit cân đối, 7 trong 8 từ có một bit sai. Vậy tốc độ là $\frac47 = 0.571$, và tỉ lệ sai là $\frac18 = 0.125$.

Với tốc độ $\frac47$, phương trình $1 - h(D) = \frac47$ cho cận $D = 0.0876$. Với tỉ lệ $\frac18$, cận chỉ đòi hỏi $1 - h(\frac18) = 0.456$ bit. Một bảng ngẫu nhiên có 16 từ gồm 7 bit có tỉ lệ sai trung bình 0.179, theo @eq:ratd-random-table. Vậy mã Hamming tốt hơn nhiều so với một bảng ngẫu nhiên cùng độ dài, nhưng vẫn chưa đạt tới cận.
:::

::: check chk:ratd-quantizers
1. Một cảm biến cho các số có phân phối chuẩn với $\sigma = 1$, và ta làm tròn theo một lưới có $\Delta = 0.1$. Một mã lý tưởng cần khoảng bao nhiêu bit cho mỗi số?
2. Cho $X$ có phân phối đều trên $[0, 1]$, và lấy các điểm 0 và $\frac12$ cùng với các ô gồm những số gần mỗi điểm nhất. Bước thứ hai của phương pháp Lloyd làm giảm sai số một lượng bao nhiêu?
3. Vì sao phần hao của một lưới chỉ phụ thuộc vào $\frac\Delta\sigma$?
:::
