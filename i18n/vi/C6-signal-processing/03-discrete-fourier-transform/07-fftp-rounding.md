---
title: "Sai số làm tròn"
source: content/C6-signal-processing/03-discrete-fourier-transform/07-fftp-rounding.md
source_hash: "e7deea27"
translator: agent
reviewed_by: ""
---

Một biến đổi độ dài $2^{20}$ cần khoảng $10^8$ phép toán trong số học dấu phẩy động, và gần như phép nào cũng làm tròn. Các sai số có lớn dần lên cho đến khi chẳng còn lại gì không? Không: sai số tương đối chỉ tăng như số giai đoạn, $\log_2 N$.

Ta dùng mô hình của C3 (@lem:bks-gamma-rules). Mỗi phép toán thực trả về kết quả chính xác nhân với $1 + \delta$, trong đó $\lvert \delta \rvert \le u$, $u$ là [[unit-roundoff|đơn vị làm tròn]], và $\gamma_n = \frac{nu}{1 - nu}$. Không có số nào tràn trên hay tràn dưới. Các hệ số xoay cũng được tính, và ta phải nói rõ chúng được tính tốt đến đâu. Ta giả thiết rằng mỗi hệ số $\hat w$ được tính cho một hệ số chính xác $w$ thỏa mãn $\lvert \hat w - w \rvert \le \mu$. Nếu phần thực và phần ảo là các giá trị chính xác được làm tròn đúng thì có thể lấy $\mu = u$.

::: theorem thm:fftp-rounding (Sai số của biến đổi cơ số 2) {lean="none: Mathlib has no model of floating point arithmetic with unit roundoff, so the error bound for the radix-2 transform has no statement there"}
Cho $N = 2^t$, cho $2u < 1$, và cho $\hat X$ là kết quả của biến đổi cơ số 2 của $x$ trong số học này, với các hệ số xoay có sai số không quá $\mu$. Cho
$$ \eta = (1 + \mu)(1 + \sqrt2\, \gamma_2)(1 + u) - 1 . $$ {#eq:fftp-eta}
Nếu $t\eta < 1$ thì
$$ \lVert \hat X - X \rVert_2 \le \big( (1 + \eta)^t - 1 \big)\, \lVert X \rVert_2 \le \frac{t \eta}{1 - t\eta}\, \lVert X \rVert_2 . $$ {#eq:fftp-round}
Với $\mu = u$, ta có $\eta \approx (2 + 2\sqrt2)\, u \approx 4.83\, u$. Vậy sai số tương đối không quá khoảng $4.83\, u \log_2 N$.
:::

::: proof
Theo @thm:fagr-fft, phép biến đổi sắp xếp lại các phần tử của $x$ rồi đi qua $t$ giai đoạn. Mỗi giai đoạn gồm $\frac N2$ [[butterfly-operation|phép toán cánh bướm]] $(a, b) \mapsto (a + wb, a - wb)$ với $\lvert w \rvert = 1$, và mỗi số đi vào đúng một phép toán trong đó. Ta có
$$ \lvert a + wb \rvert^2 + \lvert a - wb \rvert^2 = 2 \lvert a \rvert^2 + 2 \lvert b \rvert^2 , $$ {#eq:fftp-butterfly}
nên một giai đoạn bằng $\sqrt2$ lần một ánh xạ unita.

*Một phép nhân.* Cho $\hat w = c + is$ và $b = f + ig$. Phần thực được tính của $\hat w b$ là $cf(1 + \theta) - sg(1 + \theta')$ với $\lvert \theta \rvert, \lvert \theta' \rvert \le \gamma_2$, một lần làm tròn cho phép nhân và một lần cho phép cộng. Phần ảo cũng tương tự. Vậy hai sai số không quá $\gamma_2 (\lvert cf \rvert + \lvert sg \rvert)$ và $\gamma_2 (\lvert cg \rvert + \lvert sf \rvert)$. Tổng bình phương của hai cận này là
$$ \gamma_2^2 \big( (c^2 + s^2)(f^2 + g^2) + 4 \lvert cfsg \rvert \big) \le 2 \gamma_2^2\, \lvert \hat w \rvert^2 \lvert b \rvert^2 , $$
vì $2 \lvert cs \rvert \le c^2 + s^2$ và $2 \lvert fg \rvert \le f^2 + g^2$. Vậy tích được tính $q$ thỏa mãn $\lvert q - \hat w b \rvert \le \sqrt2\, \gamma_2 (1 + \mu) \lvert b \rvert$. Cùng với $\lvert \hat w b - wb \rvert \le \mu \lvert b \rvert$, ta được $\lvert q - wb \rvert \le \zeta \lvert b \rvert$, trong đó $1 + \zeta = (1 + \mu)(1 + \sqrt2\, \gamma_2)$.

*Một phép toán cánh bướm.* Cặp $(a + q, a - q)$ khác $(a + wb, a - wb)$ một lượng $(q - wb)(1, -1)$, có chuẩn $\sqrt2\, \lvert q - wb \rvert \le \sqrt2\, \zeta\, \lVert (a, b) \rVert$. Hai tổng phức được làm tròn ở từng phần thực và phần ảo, và việc này thay đổi cặp số một lượng không quá $u$ lần chuẩn của nó. Chuẩn đó là $\sqrt2\, \lVert (a, q) \rVert \le \sqrt2\, (1 + \zeta) \lVert (a, b) \rVert$. Sai số tổng cộng của phép toán cánh bướm không quá $\sqrt2\, (\zeta + u(1 + \zeta)) \lVert (a, b) \rVert = \sqrt2\, \eta\, \lVert (a, b) \rVert$.

*Mọi giai đoạn.* Cho $v_s$ là vectơ chính xác sau $s$ giai đoạn và $\hat v_s$ là vectơ được tính. Giai đoạn chính xác áp dụng cho $\hat v_{s-1} - v_{s-1}$ nhân chuẩn của nó với $\sqrt2$. Sai số mới của giai đoạn không quá $\sqrt2\, \eta\, \lVert \hat v_{s-1} \rVert$, theo phép cộng trên các phép toán cánh bướm. Vì $\lVert v_s \rVert = \sqrt2\, \lVert v_{s-1} \rVert$, các sai số tương đối $\varepsilon_s = \lVert \hat v_s - v_s \rVert / \lVert v_s \rVert$ thỏa mãn
$$ \varepsilon_s \le \varepsilon_{s-1} + \eta (1 + \varepsilon_{s-1}) , \qquad \text{nên} \qquad 1 + \varepsilon_s \le (1 + \eta)(1 + \varepsilon_{s-1}) . $$
Với $\varepsilon_0 = 0$, điều này cho $1 + \varepsilon_t \le (1 + \eta)^t \le e^{t\eta} \le \frac{1}{1 - t\eta}$. (Với $x = 0$, mọi thứ bằng $0$.)
:::

Sai số tăng chậm vì mỗi số chỉ đi qua $t$ giai đoạn, và một ánh xạ unita không khuếch đại các sai số đã có sẵn. Tổng @eq:fftp-dft ở dạng nguyên của nó có những dãy $N$ phép cộng nối tiếp nhau, và một cận cùng loại chứa $N$ ở chỗ của $\log_2 N$.

Trong độ chính xác đơn, $u = 2^{-24}$. Với $N = 2^{16}$, cận là $4.6 \cdot 10^{-6}$. Chứng minh trong [@higham2002, Chapter 24] nhóm các sai số theo cách khác, với $1 + 4\sqrt2$ ở chỗ của $2 + 2\sqrt2$ khi $\mu = u$, và cận trở thành $6.3 \cdot 10^{-6}$. @fig:fftp-rounding so sánh với các sai số đo được trên những tín hiệu phức ngẫu nhiên. Chúng nhỏ hơn khoảng 30 lần, $1.6 \cdot 10^{-7}$ tại $N = 2^{16}$, vì các sai số khác dấu triệt tiêu nhau. Trong độ chính xác kép, một biến đổi độ dài $2^{20}$ có sai số tương đối không quá $1.07 \cdot 10^{-14}$.

::: figure fig:fftp-rounding {fig=c6-fftp-rounding width=0.95}
Sai số tương đối theo chuẩn 2 của biến đổi cơ số 2 trong độ chính xác đơn, với một tín hiệu phức ngẫu nhiên cho mỗi độ dài (các chấm). Đường liền là cận @eq:fftp-round với $\mu = u$. Đường nét đứt là $u \log_2 N$, và đường chấm chấm là $u$. Cả hai trục đều là trục lôgarit.
:::

Định lý nói rằng cả vectơ thì chính xác, chứ không phải từng phần tử. Một phần tử $X[k]$ nhỏ hơn các phần tử khác rất nhiều có thể có sai số tương đối lớn. Một âm nằm sâu dưới $-140$ dB so với chuẩn của cả phổ có thể mất hút trong các sai số có cỡ tương đối $10^{-7}$.

::: pitfall pit:fftp-twiddle-recursion (Hệ số xoay bằng phép nhân lặp)
Thật hấp dẫn nếu tính $w^{k+1} = w^k \cdot w$ để khỏi phải gọi hàm sin và hàm côsin. Nhưng khi đó sai số $\mu$ tăng theo $k$, trong trường hợp xấu nhất là như $ku$. Với $k$ lên đến $\frac N2$, điều này phá hỏng cận, vì @eq:fftp-eta chứa trọn vẹn $\mu$. Hãy tính riêng từng hệ số, hoặc dùng các công thức cần số phép nhân cỡ $\log_2 k$.
:::

::: check chk:fftp-rounding
1. Cận tăng theo thừa số nào từ $N = 2^{10}$ đến $N = 2^{20}$?
2. Biến đổi ngược là cùng thuật toán đó với các hệ số liên hợp và một phép chia cho $N$. Hãy chặn sai số tương đối của một biến đổi theo sau bởi biến đổi ngược của nó, đến bậc nhất theo $u$.
3. Biến đổi của tín hiệu $x[n] = e^{2\pi i n/N}$ bằng $N$ tại ngăn 1 và bằng $0$ ở các ngăn khác. Chương trình in ra môđun $4 \cdot 10^{-4}$ tại ngăn 5, trong độ chính xác đơn với $N = 2^{16}$. Điều này có mâu thuẫn với định lý không?
:::
