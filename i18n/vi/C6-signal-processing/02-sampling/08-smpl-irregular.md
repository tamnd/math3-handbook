---
title: "Dải tần và thời điểm không đều"
source: content/C6-signal-processing/02-sampling/08-smpl-irregular.md
source_hash: "77ebecdc"
translator: agent
reviewed_by: ""
---

Một đài phát thanh dùng các tần số từ $910$ đến $930$ kHz. Tốc độ Nyquist của tín hiệu của nó là $1860$ kHz, dù dải tần chỉ rộng $20$ kHz. Ta có phải lấy $1860000$ mẫu mỗi giây không? Và nếu thời điểm của các mẫu không đều thì sao?

## Lấy mẫu một dải tần

Một tín hiệu thực còn có dải tần của nó ở các tần số âm. Vì vậy ta xét một hàm có biến đổi bằng $0$ ở ngoài $[-b, -a] \cup [a, b]$. Lấy mẫu nó ở một tốc độ dưới $2b$ là **lấy mẫu thông dải**.

::: proposition prop:smpl-bandpass (Lấy mẫu thông dải) {lean="none: the bandpass sampling formula needs the sampling theorem for functions with a spectrum in two bands, which Mathlib does not have"}
Cho $0 \le a < b$, cho $B = b - a$, và cho $\frac aB$ là một số nguyên. Cho $f \in L^2(\mathbb{R})$ liên tục với $\hat f(\xi) = 0$ tại hầu hết $\xi$ ở ngoài $[-b, -a] \cup [a, b]$. Khi đó với $F = 2B$ và mọi $t$ thực
$$ f(t) = \sum_n f(n/F)\, k(t - n/F) \quad \text{với } k(t) = \frac1B \big( b \operatorname{sinc}(2bt) - a \operatorname{sinc}(2at) \big) , $$ {#eq:smpl-bandpass}
và các tổng trên $|n| \le N$ hội tụ đều theo $t$.
:::

::: proof
Cho $m = \frac aB$ và $T = [-b, -a] \cup [a, b]$. Chia đường thẳng thành các ô $I_j = [jB, (j + 1)B]$ với $j \in \mathbb{Z}$. Khi đó $[a, b] = I_m$ và $[-b, -a] = I_{-m-1}$. Một phép dời đi một bội của $F = 2B$ làm chỉ số của một ô thay đổi một số chẵn. Trong hai số $m$ và $-m - 1$ có một số chẵn và một số lẻ. Vậy các bản sao đã dời của $T$ phủ mỗi ô đúng một lần và chỉ chồng lên nhau tại các đầu mút, vốn tạo thành một tập có độ đo không.

Vậy một hàm trên $T$ cũng chính là một hàm có chu kỳ $F$ trên đường thẳng, sai khác những tập có độ đo không, với tích phân trên $T$ bằng tích phân trên một chu kỳ. Các hàm $F^{-1/2} e^{-2\pi i n\xi/F}$ là một hệ trực chuẩn đầy đủ cho một chu kỳ, và do đó cho $L^2(T)$. Các hệ số của $\hat f$ là $F^{-1/2} \int_T \hat f(\xi)\, e^{2\pi i n\xi/F} \, d\xi = F^{-1/2} f(\frac nF)$, theo công thức nghịch đảo cho hàm liên tục $f$. Vậy $\hat f = \frac1F \sum_n f(\frac nF)\, e^{-2\pi i n\xi/F}$ trong $L^2(T)$, và do đó trong $L^1(T)$, vì $T$ bị chặn. Biến đổi ngược của một số hạng là $f(\frac nF) k(t - \frac nF)$ với $k(t) = \frac1F \int_T e^{2\pi i t\xi} \, d\xi$. Đây là hàm $k$ của @eq:smpl-bandpass. Sự hội tụ trong $L^1(T)$ cho sự hội tụ đều theo $t$.
:::

Các mẫu gập dải tần xuống $[0, B]$. Nếu $\frac aB$ không nguyên thì dải tần nằm vắt qua biên của một ô và gập lên chính nó. Khi đó hãy nới rộng nó ra: cho $m = \lfloor \frac aB \rfloor$ và $a' = \frac{m}{m + 1} b$. Khi đó $a' \le a$, và $\frac{a'}{b - a'} = m$ là một số nguyên. Tốc độ trở thành $2(b - a') = \frac{2b}{m + 1}$.

::: example ex:smpl-radio (Đài phát thanh)
Với $a = 910$ và $b = 930$ kHz, $B = 20$ và $\frac aB = 45.5$. Vậy $m = 45$, và tốc độ là $\frac{1860}{46} = 40.43$ kHz. Số này nhỏ hơn tốc độ Nyquist $46$ lần.
:::

::: pitfall pit:smpl-band-edges
Một âm ở biên của dải tần có thể bị mất. Khi $a = mB$, các mẫu của $\sin(2\pi a t)$ tại các thời điểm $\frac{n}{2B}$ là $\sin(\pi m n) = 0$. Một âm không thuộc $L^2(\mathbb{R})$, nên điều này không mâu thuẫn với @prop:smpl-bandpass. Vì vậy hãy chừa một dải trống ở mỗi bên của dải tần.
:::

## Thời điểm không đều

Bây giờ băng tần lại là $[-\frac W2, \frac W2]$, và các mẫu nằm tại các thời điểm $t_j$, $j \in \mathbb{Z}$, tăng từ $-\infty$ đến $\infty$. Tìm $f$ từ các số $f(t_j)$ là bài toán **lấy mẫu không đều**. Một xấp xỉ ban đầu: giữ mỗi mẫu từ trung điểm trước nó đến trung điểm sau nó, rồi loại bỏ các tần số ở ngoài băng tần. Sau đó trừ các giá trị của xấp xỉ khỏi các mẫu, và làm lại như thế với các hiệu.

Với một hàm liên tục $h$, cho $m_j = \frac{t_j + t_{j+1}}{2}$, và cho $Vh$ là hàm có $Vh(t) = h(t_j)$ khi $m_{j-1} \le t < m_j$. Cho $P_W$ là bộ lọc lý tưởng cho băng tần $[-\frac W2, \frac W2]$ (@def:smpl-prefilter).

::: theorem thm:smpl-irregular (Phép lặp cho các mẫu không đều) {lean="none: the iteration needs the Paley-Wiener space, the projection P_W and the Wirtinger inequality for uneven samples, none of which Mathlib has in this form"}
Cho $f$ liên tục và có băng tần giới hạn trong $[-\frac W2, \frac W2]$. Cho $t_{j+1} - t_j \le \delta$ với mọi $j$, trong đó $\delta W < 1$. Đặt $f_0 = 0$ và
$$ f_{k+1} = f_k + P_W V(f - f_k) \qquad (k \ge 0) . $$ {#eq:smpl-iteration}
Khi đó $\lVert f - f_k \rVert \le (\delta W)^k\, \lVert f \rVert$, và $|f(t) - f_k(t)| \le \sqrt W\, (\delta W)^k\, \lVert f \rVert$ với mọi $t$. Chuẩn ở đây là chuẩn của $L^2(\mathbb{R})$.
:::

::: proof
Cho $h$ liên tục và có băng tần giới hạn trong $[-\frac W2, \frac W2]$. Ta chứng minh rằng $\lVert h - P_W V h \rVert \le \delta W \lVert h \rVert$.

Lấy khoảng từ một thời điểm lấy mẫu $t_j$ đến trung điểm tiếp theo $m_j$. Độ dài của nó là $\ell = \frac{t_{j+1} - t_j}{2} \le \frac\delta2$. Trên khoảng này $Vh = h(t_j)$, nên hiệu $d = h - Vh$ bằng $0$ tại $t_j$. Nó không nhất thiết bằng $0$ tại $m_j$. Hãy lấy đối xứng: đặt $d(m_j + s) = d(m_j - s)$ với $0 \le s \le \ell$. Bây giờ $d$ liên tục và thuộc $C^1$ từng khúc trên một khoảng có độ dài $2\ell \le \delta$, và nó bằng $0$ tại cả hai đầu mút. Theo [[wirtinger-inequality|bất đẳng thức Wirtinger]] (@prop:fwrk-wirtinger-interval), $\int |d|^2 \le \big( \frac{2\ell}{\pi} \big)^2 \int |d'|^2$ trên khoảng dài. Hai nửa đóng góp như nhau vào cả hai tích phân, nên bất đẳng thức cũng đúng trên khoảng ngắn, với $d' = h'$. Điều tương tự đúng trên khoảng từ $m_{j-1}$ đến $t_j$. Cộng tất cả các khoảng: $\lVert h - Vh \rVert \le \frac\delta\pi \lVert h' \rVert$.

Biến đổi của $h'$ là $2\pi i \xi\, \hat h(\xi)$ với $|\xi| \le \frac W2$, nên $\lVert h' \rVert \le \pi W \lVert h \rVert$ theo định lý Plancherel. Kết hợp lại, $\lVert h - Vh \rVert \le \delta W \lVert h \rVert$. Cuối cùng, $h = P_W h$ và $P_W$ không làm tăng chuẩn, nên $\lVert h - P_W V h \rVert = \lVert P_W(h - Vh) \rVert \le \delta W \lVert h \rVert$.

Áp dụng điều này cho $h = f - f_k$, hàm này có băng tần giới hạn theo quy nạp. Theo @eq:smpl-iteration, $f - f_{k+1} = h - P_W V h$. Vậy mỗi bước nhân chuẩn của sai số với một số không quá $\delta W$. Cận tại một điểm là @eq:psum-band-sup.
:::

Vậy mọi khoảng cách giữa hai thời điểm liền nhau phải ngắn hơn $\frac1W$, bước của tốc độ Nyquist. Chương trình `Irregular` trong `examples/C6/sampling/` dùng các hàm có chu kỳ $1$ với các tần số $|k| \le K$. Chứng minh vẫn như vậy, với chuỗi Fourier thay cho phép biến đổi, và với $W = 2K$.

::: algorithm alg:smpl-irregular (Dựng lại từ các mẫu không đều)
1. đầu vào: các thời điểm $t_j$ trong một chu kỳ, các giá trị $y_j = f(t_j)$, một số $K$ sao cho $f$ chỉ có các tần số $|k| \le K$, và số bước cần thực hiện. Khoảng cách lớn nhất giữa hai thời điểm liền nhau, kể cả khoảng vắt qua cuối chu kỳ, nhỏ hơn $\frac{1}{2K}$.
2. Bắt đầu với xấp xỉ bằng $0$.
3. Trong mỗi bước, lấy $y_j$ trừ đi giá trị của xấp xỉ tại $t_j$. Giữ các phần dư này từ trung điểm đến trung điểm, rồi cộng các hệ số Fourier với $|k| \le K$ của hàm bậc thang này vào xấp xỉ.
4. đầu ra: xấp xỉ, có sai số được nhân với nhiều nhất $2K\delta$ sau mỗi bước.
:::

::: example ex:smpl-irregular (Chín mẫu không đều)
Một hàm có chu kỳ $1$ có các tần số $|k| \le 3$, nên $W = 6$. Nó được cho tại chín thời điểm, với khoảng cách lớn nhất $\delta = 0.14$, nên $\delta W = 0.84$. @fig:smpl-irregular cho thấy hai xấp xỉ đầu tiên và các sai số. Sau $8$ bước, cận là $0.84^8 = 0.25$ lần $\lVert f \rVert$, còn sai số thật chỉ là $0.0006$ lần chuẩn đó.
:::

::: figure fig:smpl-irregular {fig=c6-smpl-irregular width=0.95}
(a) Hàm (nét liền), chín mẫu của nó, xấp xỉ thứ nhất (nét chấm) và xấp xỉ thứ hai (nét đứt). (b) Chuẩn của sai số sau $k$ bước chia cho $\lVert f \rVert$ (các chấm), và cận $(\delta W)^k$ (đường xám).
:::

## Cần bao nhiêu mẫu

Cho $T$ là một hợp hữu hạn các khoảng bị chặn có tổng độ dài $|T|$. Cho hai thời điểm $t_j$ bất kỳ cách nhau ít nhất một số $d > 0$ nào đó. Giả sử phép lấy mẫu là ổn định: năng lượng của mọi hàm có phổ nằm trong $T$ không quá một hằng số nhân với tổng bình phương các mẫu của nó. Lấy số thời điểm lấy mẫu nhỏ nhất trong một khoảng bất kỳ có độ dài $R$, rồi chia cho $R$. Landau đã chứng minh rằng giới hạn dưới của thương này khi $R \to \infty$ ít nhất bằng $|T|$ [@landau1967]. Ta phát biểu định lý này mà không chứng minh (@exr:smpl-landau).

Vậy điều quyết định là độ dài của phổ chứ không phải tần số cao nhất của nó. Tốc độ $2B$ trong @prop:smpl-bandpass là tổng độ dài của hai dải, nên không phương pháp ổn định nào dùng được ít mẫu hơn.

::: check chk:smpl-irregular
1. Một tín hiệu nằm trong dải từ $30$ đến $40$ kHz. @prop:smpl-bandpass cho tốc độ nào? Một âm $33$ kHz gập về tần số nào?
2. Thừa số $\delta W$ thay đổi thế nào nếu ta giữ mỗi mẫu cho đến mẫu tiếp theo, chứ không phải từ trung điểm đến trung điểm?
:::
