---
title: "Các hệ Toeplitz"
source: content/C6-signal-processing/03-discrete-fourier-transform/06-fftp-toeplitz.md
source_hash: "21b0365c"
translator: agent
reviewed_by: ""
---

Phép lọc là một tích ma trận, $y = Tx$, trong đó phần tử của $T$ ở hàng $j$ và cột $k$ là $h[j - k]$. Nếu biết $y$ và cần tìm $x$, ta phải giải một hệ. Những hệ như vậy xuất hiện khi ta hoàn tác một bộ lọc và khi ta dự đoán một tín hiệu từ quá khứ của nó (Chương 4). Phép khử tốn một số phép toán cỡ $N^3$ với $N$ ẩn. Ma trận chỉ có $2N - 1$ phần tử khác nhau, và ta có thể làm tốt hơn.

::: definition def:fftp-toeplitz (Ma trận Toeplitz và ma trận tuần hoàn)
Các hàng và các cột của một ma trận $N \times N$ được đánh số từ $0$ đến $N - 1$. Một **ma trận Toeplitz** có các phần tử $T_{jk} = t[j - k]$ chỉ phụ thuộc vào $j - k$. Một **ma trận tuần hoàn** có các phần tử $C_{jk} = c[(j - k) \bmod N]$ với một tín hiệu $c$ độ dài $N$, chính là cột đầu tiên của nó.
:::

::: lean def:fftp-toeplitz
:::

Một ma trận Toeplitz không đổi dọc theo mỗi đường chéo. Trong một ma trận tuần hoàn, mỗi cột là cột đứng trước nó dời xuống một chỗ theo vòng tròn. Với $N = 3$:
$$ T = \begin{pmatrix} t[0] & t[-1] & t[-2] \\ t[1] & t[0] & t[-1] \\ t[2] & t[1] & t[0] \end{pmatrix} , \qquad C = \begin{pmatrix} c[0] & c[2] & c[1] \\ c[1] & c[0] & c[2] \\ c[2] & c[1] & c[0] \end{pmatrix} . $$

::: proposition prop:fftp-toeplitz-product (Tích với ma trận Toeplitz) {lean="none: thư viện này chỉ có phần (a) về ma trận vòng, chưa có tích với ma trận Toeplitz"}
(a) Một ma trận tuần hoàn có cột đầu tiên $c$ thỏa mãn $Cx = c \circledast x$. Với mỗi $k$, vectơ có các phần tử $e^{2\pi i jk/N}$, $0 \le j < N$, là một vectơ riêng của $C$, và trị riêng là phần tử $k$ của biến đổi của $c$.

(b) Cho $T$ là một ma trận Toeplitz có các phần tử $t[j - k]$, và cho $L \ge 2N - 1$. Đặt $c[n] = t[n]$ và $c[L - n] = t[-n]$ ở các chỗ $0 \le n < N$ và $1 \le n < N$, và $0$ ở các chỗ khác. Khi đó $T$ là khối $N \times N$ phía trên bên trái của ma trận tuần hoàn của $c$, và $Tx$ gồm $N$ phần tử đầu tiên của $c \circledast (x, 0)$.
:::

Chứng minh là @exr:fftp-toeplitz-product, và (a) cũng là một trường hợp của @prop:fagr-circulant. Vậy tích $Cx$ tốn hai phép biến đổi nếu các trị riêng được lưu sẵn, và nghiệm của $Cz = r$ cũng vậy: chia cho các trị riêng thay vì nhân. Với $Tx$, ta lấy một lũy thừa của 2 có $L \ge 2N - 1$. Một tích tốn một số phép toán cỡ $N \log N$, và ta không bao giờ phải lưu ma trận.

## Một tiền điều kiện tuần hoàn

Cho $T$ đối xứng và [[positive-definite|xác định dương]]. Phương pháp gradient liên hợp cần một tích với $T$ ở mỗi bước. Nó cần bao nhiêu bước? Theo @cor:cgm-kappa-bound, một [[condition-number|số điều kiện]] nhỏ là đủ. Với các ma trận Toeplitz, ta có thể đọc các trị riêng từ một hàm.

Cho $t$ là một tín hiệu thực có $t[-k] = t[k]$ và $\sum_k \lvert t[k] \rvert < \infty$, tức là một phần tử chẵn của [[wiener-algebra|đại số Wiener]] trong N7. Biến đổi $\hat t(\omega) = \sum_k t[k]\, e^{-ik\omega}$ của nó thực và liên tục. Cho $m$ và $M$ là giá trị nhỏ nhất và giá trị lớn nhất của biến đổi này, và cho $T_N$ là ma trận Toeplitz $N \times N$ có các phần tử $t[j - k]$. Với một vectơ $x \in \mathbb{C}^N$, xem như một tín hiệu cắt,
$$ x^* T_N\, x = \sum_{j,k} \overline{x[j]}\, t[j - k]\, x[k] = \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat t(\omega)\, \lvert \hat x(\omega) \rvert^2 \, d\omega . $$ {#eq:fftp-toeplitz-form}
Để thấy điều này, hãy thế chuỗi của $\hat t$, vốn hội tụ đều, và dùng việc $\frac{1}{2\pi} \int e^{-i\ell\omega} \, d\omega$ bằng 1 với $\ell = 0$ và bằng 0 với các số nguyên khác. Với $\hat t = 1$, công thức nói rằng trung bình của $\lvert \hat x \rvert^2$ là $\lVert x \rVert^2$. Vì thế tích phân nằm giữa $m \lVert x \rVert^2$ và $M \lVert x \rVert^2$. Vậy mọi trị riêng của $T_N$ nằm trong $[m, M]$ theo @thm:man-courant-fischer. Nếu $\hat t > 0$ thì mọi $T_N$ đều xác định dương với số điều kiện không quá $\frac Mm$.

Số này có thể lớn. Năm 1986, Strang đề xuất dùng làm [[preconditioner|bộ tiền điều kiện]] ma trận tuần hoàn có cùng các đường chéo ở giữa với $T_N$. Nó có cột đầu tiên
$$ c_N[n] = \begin{cases} t[n] & \text{nếu } 0 \le n \le \frac N2 , \\ t[N - n] & \text{nếu } \frac N2 < n < N . \end{cases} $$ {#eq:fftp-strang}
Một **tiền điều kiện tuần hoàn** là một ma trận tuần hoàn $C$ gần $T$ được dùng trong @alg:pcd-pcg. Khi đó mỗi bước tốn hai biến đổi độ dài $L \ge 2N - 1$ cho $T$, hai biến đổi độ dài $N$ cho $C$, và một số phép cộng. Định lý tiếp theo cho biết ma trận của Strang gần đến mức nào.

::: theorem thm:fftp-circulant-preconditioner (Tiền điều kiện của Strang) {lean="none: Mathlib has no clustering of the eigenvalues of a product of a Toeplitz matrix and the inverse of a circulant one, nor the Wielandt or Weyl bounds in this form"}
Cho $t$ thực với $t[-k] = t[k]$, $\sum_k \lvert t[k] \rvert < \infty$ và $\hat t(\omega) > 0$ với mọi $\omega$. Cho $m$ và $M$ là giá trị nhỏ nhất và giá trị lớn nhất của $\hat t$. Cho $0 < \varepsilon \le \frac12$, và chọn $K$ đủ lớn để
$$ \sum_{\lvert k \rvert > K} \lvert t[k] \rvert \le \varepsilon m . $$ {#eq:fftp-tail}
Khi đó với mọi $N > 2K$:

(a) Ma trận tuần hoàn $C_N$ có cột đầu tiên @eq:fftp-strang đối xứng và xác định dương, với các trị riêng trong $[\frac m2, 2M]$.

(b) Mọi trị riêng của $C_N^{-1} T_N$ nằm trong $[\frac{m}{2M}, \frac{2M}{m}]$, và nhiều nhất $2K$ trị riêng trong số đó nằm ngoài $[1 - \varepsilon, 1 + \varepsilon]$.

Số $K$ phụ thuộc vào $t$ và $\varepsilon$ nhưng không phụ thuộc vào $N$.
:::

::: proof
Có một $K$ như vậy vì $m > 0$ và chuỗi hội tụ.

(a) Theo định nghĩa, $c_N[N - n] = c_N[n]$ với $1 \le n < N$, nên $C_N$ đối xứng. Theo @prop:fftp-toeplitz-product, các trị riêng của nó là $\lambda_j = \sum_n c_N[n]\, e^{-2\pi i jn/N}$. Thay $n > \frac N2$ bằng $n - N$. Khi đó $\lambda_j$ trở thành tổng của $t[k]\, e^{-2\pi i jk/N}$ trên các số nguyên $k$ có $-\frac N2 < k \le \frac N2$. Các số hạng còn thiếu so với $\hat t(\frac{2\pi j}{N})$ có $\lvert k \rvert \ge \frac N2 > K$. Vậy $\lvert \lambda_j - \hat t(\frac{2\pi j}{N}) \rvert \le \varepsilon m \le \frac m2$, và $\frac m2 \le \lambda_j \le M + \frac m2 \le 2M$.

(b) Đặt $d = \lvert j - k \rvert$. Các phần tử của $T_N$ và $C_N$ trùng nhau nếu $d \le \frac N2$. Với $d > \frac N2$, hiệu $T_N - C_N$ có phần tử $t[d] - t[N - d]$. Vì $N > 2K$, ta có $N - K > \frac N2$. Tách $T_N - C_N = E + F$, trong đó $F$ gồm các phần tử có $d \ge N - K$ và $E$ gồm các phần tử có $\frac N2 < d < N - K$.

*$F$ có hạng nhỏ.* Một phần tử có $d \ge N - K$ nằm ở một trong $K$ hàng đầu hoặc một trong $K$ hàng cuối. Vậy hạng của $F$ không quá $2K$.

*$E$ nhỏ.* Trong một hàng $j$, các phần tử có $d > \frac N2$ đều nằm bên trái đường chéo hoặc đều nằm bên phải, vì $j > \frac N2$ và $N - 1 - j > \frac N2$ không thể cùng đúng. Vậy tổng độ lớn của các phần tử của $E$ trong một hàng không quá
$$ \sum_{N/2 < d < N - K} \big( \lvert t[d] \rvert + \lvert t[N - d] \rvert \big) \le \sum_{k > K} \lvert t[k] \rvert \le \frac{\varepsilon m}{2} , $$
vì các số $d$ và $N - d$ là các số nguyên khác nhau lớn hơn $K$. Hãy cộng các độ lớn trong từng hàng của một ma trận đối xứng. Độ lớn của mỗi trị riêng không vượt quá tổng lớn nhất trong các tổng đó: hãy xét hàng mà ở đó vectơ riêng có phần tử lớn nhất. Vậy $\lVert E \rVert_2 \le \frac{\varepsilon m}{2}$.

*Phép đếm.* Cho $R = C_N^{-1/2}$, căn bậc hai dương của ma trận nghịch đảo, với $\lVert R \rVert_2 \le (\frac m2)^{-1/2}$. Ma trận $C_N^{-1} T_N = R (R T_N R) R^{-1}$ có các trị riêng của ma trận đối xứng $S = R T_N R = I + E' + F'$, trong đó $E' = RER$ và $F' = RFR$. Khi đó $\lVert E' \rVert_2 \le \frac2m \cdot \frac{\varepsilon m}{2} = \varepsilon$, và $F'$ có hạng không quá $2K$.

Cho $V$ là bao tuyến tính của các vectơ riêng của $S$ có trị riêng thỏa mãn $\lvert \lambda - 1 \rvert > \varepsilon$. Với $v \in V$ và $v \ne 0$, ta có $\lVert (S - I) v \rVert > \varepsilon \lVert v \rVert$. Với $v$ có $F'v = 0$, ta có $\lVert (S - I) v \rVert = \lVert E'v \rVert \le \varepsilon \lVert v \rVert$. Vậy $V$ chỉ cắt hạt nhân của $F'$ tại $0$, và $\dim V \le \operatorname{rank} F' \le 2K$.

Cuối cùng, các trị riêng của $S$ là các giá trị của $\frac{x^* T_N x}{x^* C_N x}$. Với $\lVert x \rVert = 1$, tử số nằm trong $[m, M]$ và mẫu số nằm trong $[\frac m2, 2M]$.
:::

Bây giờ lập luận của @prop:cgm-cluster chặn số bước. Cho $\lambda'_1, \dots, \lambda'_r$ với $r \le 2K$ là các trị riêng nằm ngoài $[1 - \varepsilon, 1 + \varepsilon]$, và lấy đa thức
$$ q(\lambda) = (1 - \lambda)^s \prod_{i=1}^{r} \Big( 1 - \frac{\lambda}{\lambda'_i} \Big) , \qquad q(0) = 1 . $$
Nó bằng $0$ tại các trị riêng nằm ngoài. Tại các trị riêng còn lại, $\lvert 1 - \lambda \rvert \le \varepsilon$ và $\lvert 1 - \lambda/\lambda'_i \rvert \le \frac{4M}{m}$ theo (b). Vậy theo @eq:cgm-minmax và @prop:pcd-pcg, sai số sau $2K + s$ bước không quá
$$ \Big( \frac{4M}{m} \Big)^{2K} \varepsilon^s $$ {#eq:fftp-steps}
nhân với sai số đầu tiên, theo chuẩn $\lVert e \rVert_{T_N}$. Với một độ chính xác cố định, số bước không phụ thuộc vào $N$. Khi đó toàn bộ việc giải hệ tốn một số phép toán cỡ $N \log N$.

::: example ex:fftp-toeplitz-system (Các phần tử $0.9^{\lvert j-k \rvert}$)
Cho $t[k] = \rho^{\lvert k \rvert}$ với $\rho = 0.9$. Hai chuỗi hình học cho $\hat t(\omega) = \frac{1 - \rho^2}{1 - 2\rho \cos \omega + \rho^2}$, với giá trị nhỏ nhất $m = \frac{1 - \rho}{1 + \rho} = \frac{1}{19}$ và giá trị lớn nhất $M = 19$. Vậy số điều kiện nhỏ hơn $361$ với mọi $N$. Với $N = 1024$, nó là $360.7$.

Với ma trận của Strang và $\varepsilon = 0.01$, đúng 2 trị riêng nằm ngoài $[0.99, 1.01]$, khi $N = 256$ cũng như khi $N = 1024$. Chúng gần $\frac{10}{19} = 0.5263$ và gần $10$. Ở đây chứng minh cho một cận khá rộng: @eq:fftp-tail cần $K = 100$, nên định lý cho phép tới 200.

Ta giải $T_N x = b$ với $b = (1, \dots, 1)$ cho đến khi phần dư chỉ còn bằng $10^{-10}$ lần $b$. Nghiệm là $\frac{10}{19}$ ở hai đầu và $\frac{1}{19}$ ở giữa.

| $N$ | 64 | 256 | 1024 |
| --- | --- | --- | --- |
| số bước khi không có bộ tiền điều kiện | 40 | 92 | 144 |
| số bước với ma trận của Strang | 3 | 3 | 2 |

Hàng đầu có thể thay đổi chút ít tùy cách làm tròn trên máy của bạn. Với vế phải gồm các số ngẫu nhiên và $N = 1024$, số bước là khoảng $201$ và $3$. @fig:fftp-eigenvalues cho thấy các trị riêng trước và sau.
:::

::: figure fig:fftp-eigenvalues {fig=c6-fftp-eigenvalues width=1}
Các trị riêng với $t[k] = 0.9^{\lvert k \rvert}$, mỗi trị riêng là một dấu trên một trục lôgarit. Với mỗi $N$, hàng trên (vòng tròn rỗng) ứng với $T_N$ và hàng dưới (chấm đặc) ứng với $C_N^{-1} T_N$. Hai chấm đặc đứng tách khỏi 1 (đường chấm chấm), tại $0.526$ và tại $10$, và vị trí của chúng không thay đổi theo $N$.
:::

Định lý cần $\hat t > 0$ trên cả đường tròn. Nếu $\hat t$ có một không điểm thì số điều kiện của $T_N$ tăng theo $N$, và $C_N$ có thể suy biến. Tốc độ giảm của $t$ cũng quan trọng: @eq:fftp-strang bỏ đi các góc của $T_N$, nên các góc đó phải nhỏ.

::: remark rem:fftp-other-preconditioners (Một lựa chọn khác)
T. F. Chan đề xuất ma trận tuần hoàn gần $T_N$ nhất theo chuẩn Frobenius [@chan1988]. Nó có cột đầu tiên $\frac{(N - n)\, t[n] + n\, t[n - N]}{N}$, và nó xác định dương mỗi khi $T_N$ xác định dương.
:::

::: check chk:fftp-toeplitz
1. Có phải mọi ma trận tuần hoàn đều là ma trận Toeplitz không? Tích của hai ma trận tuần hoàn có tuần hoàn không?
2. Cho $t[0] = 2$, $t[\pm 1] = -1$ và $t[k] = 0$ trong mọi trường hợp khác. Tìm $\hat t$. Giả thiết nào của @thm:fftp-circulant-preconditioner không đúng, và $C_N \cdot (1, \dots, 1)$ là gì với $N \ge 3$?
3. Cho $t$ như trong định lý, với $t[k] = 0$ khi $\lvert k \rvert > K$. Có bao nhiêu trị riêng của $C_N^{-1} T_N$ có thể khác 1, với $N > 2K$?
:::
