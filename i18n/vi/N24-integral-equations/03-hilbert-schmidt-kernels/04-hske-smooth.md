---
title: "Nhân trơn"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/04-hske-smooth.md
source_hash: "0ead20f0"
translator: agent
reviewed_by: ""
---

Toán tử lấy tích phân $V$ có $s_n(V) = \frac{1}{(n - \frac12) \pi}$, nên nó làm cho hướng thứ $n$ nhỏ đi, với thừa số khoảng $\frac{1}{\pi n}$. Nếu một nhân có $r$ đạo hàm theo $x$, thì ta có thể viết toán tử của nó với $r$ thừa số $V$. Vậy mỗi đạo hàm cho một thừa số $\frac1n$.

::: theorem thm:hske-smooth (Giá trị kỳ dị của nhân trơn) {lean="none: thư viện không có giá trị kỳ dị của toán tử tích phân"}
Cho $r \ge 0$ là một số nguyên, cho $k \in L^2([0, 1] \times I)$, và cho $K \colon L^2(I) \to L^2[0, 1]$ là toán tử với nhân $k$. Với $r \ge 1$, giả sử rằng có một hàm $d \in L^2([0, 1] \times I)$ với tính chất sau. Với hầu khắp $y$, hàm $x \mapsto k(x, y)$ có $r - 1$ đạo hàm liên tục trên $[0, 1]$, đạo hàm cuối cùng liên tục tuyệt đối, và đạo hàm của đạo hàm cuối cùng ấy là $d(x, y)$ với hầu khắp $x$. Với $r = 0$, đặt $d = k$. Khi đó
$$ n^{r + 1/2} \, s_n(K) \to 0 \qquad (n \to \infty) , $$ {#eq:hske-smooth-rate}
$$ s_{(r+1)n}(K) \le \Big( \frac{2}{\pi n} \Big)^r \frac{\lVert d \rVert}{\sqrt n} \qquad (n \ge 1) . $$ {#eq:hske-smooth-bound}
:::

Ta viết $\frac{\partial^r k}{\partial x^r}$ thay cho $d$, và nói rằng đạo hàm này thuộc $L^2$. Điều kiện trên đúng nếu $k$ có các đạo hàm liên tục theo $x$ đến cấp $r$. Điều kiện ấy cũng cho phép đạo hàm cấp $r - 1$ có các điểm gãy.

::: proof
Ta chỉ ra rằng $K = P + V^r D$, trong đó $P$ có hạng không vượt quá $r$ và $D$ có nhân $d$. Sau đó ta dùng @lem:hske-approximation-numbers.

*Bước 1: phân tích thành nhân tử.* Với $r = 0$, lấy $P = 0$ và $D = K$. Cho $r \ge 1$. Theo @prop:bop-volterra-powers, toán tử $V^r D$ có nhân
$$ h(x, y) = \int_0^x \frac{(x - t)^{r - 1}}{(r - 1)!} \, d(t, y) \, dt , $$
vì định lý Fubini cho phép ta đổi thứ tự các tích phân trong $V^r D f$. Nhân này thuộc $L^2([0, 1] \times I)$. Với hầu khắp $y$, công thức Taylor với phần dư dạng tích phân nói rằng
$$ k(x, y) = \sum_{j=0}^{r-1} \frac{1}{j!} \, \frac{\partial^j k}{\partial x^j}(0, y) \, x^j + h(x, y) \qquad \text{với mọi } x \in [0, 1] . $$
Ta được công thức này sau $r$ lần lấy tích phân, theo định lý cơ bản cho các hàm liên tục tuyệt đối (@thm:ldiff-ftc). Vậy với hầu khắp $y$, hàm $p(\cdot, y) = k(\cdot, y) - h(\cdot, y)$ là một đa thức có bậc nhỏ hơn $r$. Ta phải chỉ ra rằng $p$ là một nhân suy biến, với các hệ số trong $L^2(I)$. Cho $\varphi_0, \dots, \varphi_{r-1}$ là các đa thức tạo thành một cơ sở trực chuẩn của không gian các đa thức có bậc nhỏ hơn $r$ trong $L^2[0, 1]$, và đặt $a_j(y) = \int_0^1 \overline{\varphi_j(x)} \, p(x, y) \, dx$. Vì $p \in L^2([0, 1] \times I)$, định lý Fubini nói rằng $a_j$ đo được, và $|a_j(y)| \le \lVert p(\cdot, y) \rVert$ cho thấy $a_j \in L^2(I)$. Với hầu khắp $y$, ta có $p(x, y) = \sum_{j < r} a_j(y) \varphi_j(x)$ với mọi $x$. Vậy toán tử $P$ với nhân $p$ có hạng không vượt quá $r$, và $K = P + V^r D$.

*Bước 2: đếm.* Toán tử $P$ có $s_{r+1}(P) = 0$. Vậy phần 2 của @lem:hske-approximation-numbers, với $m = r$, cho $s_{r + j}(K) \le s_j(V^r D)$ với $j \ge 1$. Ta dùng phần 3 của bổ đề này $r$ lần, mỗi lần với $m = n - 1$, và được
$$ s_{(r+1)n}(K) \le s_{(r+1)(n - 1) + 1}(V^r D) \le s_n(V)^r \, s_n(D) \le \Big( \frac{2}{\pi n} \Big)^r s_n(D) . $$ {#eq:hske-count}
Ở đây $(r + 1) n = r + (r + 1)(n - 1) + 1$, và $s_n(V) = \frac{1}{(n - \frac12) \pi} \le \frac{2}{\pi n}$.

*Bước 3: nửa lũy thừa cuối cùng.* Ta có $\sum s_n(D)^2 = \lVert d \rVert^2 < \infty$ theo @prop:hske-kernel-expansion. Vì các giá trị kỳ dị giảm, $n \, s_n(D)^2 \le \sum_{j \le n} s_j(D)^2 \le \lVert d \rVert^2$, và từ đó suy ra @eq:hske-smooth-bound. Có ít nhất $\frac n2$ số nguyên $j$ thỏa mãn $\frac n2 < j \le n$. Vậy
$$ \frac n2 \, s_n(D)^2 \le \sum_{n/2 < j \le n} s_j(D)^2 \to 0 . $$
Điều này có nghĩa là $\varepsilon_n = \sqrt n \, s_n(D) \to 0$. Với $m \ge r + 1$, lấy $n$ sao cho $(r + 1) n \le m < (r + 1)(n + 1) \le 2 (r + 1) n$. Khi đó
$$ m^{r + 1/2} s_m(K) \le \big( 2 (r + 1) n \big)^{r + 1/2} \Big( \frac{2}{\pi n} \Big)^r \frac{\varepsilon_n}{\sqrt n} = C_r \, \varepsilon_n $$
với một hằng số $C_r$ chỉ phụ thuộc vào $r$. Vậy $m^{r + 1/2} s_m(K) \to 0$.
:::

Theo phần 4 của bổ đề, $s_n(K) = s_n(K^*)$. Vậy chỉ cần nhân trơn theo một trong hai biến, và ta có thể chọn biến tốt hơn. Theo biến còn lại, nhân có thể không trơn.

::: example ex:hske-powers (Nhân có một đạo hàm với bước nhảy)
Với $r \ge 0$, đặt $k(x, y) = \frac{(x - y)^r}{r!}$ với $y < x$ và $k(x, y) = 0$ với $y > x$, trên $[0, 1]^2$. Đây là nhân của $V^{r+1}$. Đạo hàm cấp $r$ của nhân này theo $x$ là nhân của $V$, và nhân của $V$ có một bước nhảy tại $x = y$. Định lý cho $n^{r + 1/2} s_n \to 0$. Các giá trị kỳ dị tính được giảm nhanh hơn.

| $n$ | 1 | 2 | 4 | 8 | 16 |
| --- | --- | --- | --- | --- | --- |
| $r = 0$ | 0.6366 | 0.2122 | 0.09095 | 0.04244 | 0.02054 |
| $r = 1$ | 0.2844 | 0.04538 | 0.00827 | 0.00180 | 0.000422 |
| $r = 2$ | 0.0908 | 0.00903 | 0.000752 | 0.0000764 | 0.00000866 |
| $(\pi n)^2 s_n$ với $r = 1$ | 2.807 | 1.792 | 1.306 | 1.138 | 1.066 |
| $(\pi n)^3 s_n$ với $r = 2$ | 2.816 | 2.239 | 1.493 | 1.214 | 1.100 |

Hai hàng cuối tiến tới 1. Đây là giới hạn @eq:hske-jump ở phần sau, với $a = b = 1$. Vậy $s_n \approx (\pi n)^{-r-1}$ với $n$ lớn. @fig:hske-smooth so sánh các số này với tốc độ của định lý.
:::

::: figure fig:hske-smooth {fig=n24-hske-smooth width=0.8}
Các giá trị kỳ dị của các nhân trong @ex:hske-powers với $r = 0, 1, 2$, với thang lôgarit trên cả hai trục. Mỗi đường nét đứt là một bội của $n^{-r-1/2}$ và bắt đầu tại $s_1$. Các chấm giảm nhanh hơn đường tương ứng, như định lý khẳng định.
:::

Số mũ $r + \frac12$ trong định lý có thể lớn hơn không? Không. Với $r \ge 0$, đặt
$$ c(t) = \sum_{j \ge 1} \frac{e^{2\pi i j t}}{j^{r + 1/2} \log(j + 1)} , \qquad k(x, y) = c(x - y) \quad \text{trên } [0, 1]^2 . $$
Tổng $\sum_j j^{2r} \cdot \frac{1}{j^{2r + 1} \log^2(j + 1)}$ hữu hạn, nên có thể lấy đạo hàm của chuỗi $r$ lần trong $L^2$, và $k$ thỏa mãn giả thiết. Theo phần 2 của @prop:hske-kernel-expansion, với $a_j(x) = e^{2 \pi i j x}$ và $b_j(y) = e^{2 \pi i j y}$, các giá trị kỳ dị là $s_n = \frac{1}{n^{r + 1/2} \log(n + 1)}$. Vậy $n^{r + 1/2 + \varepsilon} s_n \to \infty$ với mỗi $\varepsilon > 0$.

## Tốc độ chính xác cho một bước nhảy trên đường chéo

Trong @ex:hske-powers, nửa lũy thừa chênh lệch giữa $n^{-r-1/2}$ và $n^{-r-1}$ đến từ dạng đơn giản của tính kỳ dị: đạo hàm cấp $r$ trơn ở cả hai phía của đường chéo, và có một bước nhảy tại đường chéo. Với các nhân như vậy, người ta biết số hạng chính. Ta phát biểu kết quả này mà không chứng minh.

Cho $a$ và $b$ là các hàm liên tục trên $[0, 1]$, và đặt
$$ k(x, y) = a(x) \, \frac{(x - y)_+^r}{r!} \, b(y) + k_1(x, y) , \qquad (x - y)_+^r = \begin{cases} (x - y)^r & \text{với } y < x , \\ 0 & \text{với } y > x , \end{cases} $$
trong đó đạo hàm cấp $r + 1$ của $k_1$ theo $x$ thuộc $L^2$. Khi đó $a(x) b(x)$ là bước nhảy của $\frac{\partial^r k}{\partial x^r}$ tại điểm $(x, x)$ của đường chéo, nếu $a$ và $k_1$ trơn, và
$$ \lim_{n \to \infty} n^{r+1} s_n(K) = \Big( \frac1\pi \int_0^1 |a(x) b(x)|^{\frac{1}{r+1}} \, dx \Big)^{r+1} . $$ {#eq:hske-jump}

Đây là một trường hợp của một định lý của Birman và Solomyak về các nhân có tính kỳ dị thuần nhất [@birmansolomyak1970; @birmansolomyak1977]. Chúng tôi lấy dạng trong [@fournaissobolev2026, Định lý 7.7], ở đó $a$ và $b$ bằng 0 tại các đầu của đoạn. Các trường hợp còn lại suy ra được bằng các công cụ của chương này. Sau đây chỉ là một phác thảo. Theo @thm:hske-smooth, $n^{r+1} s_n(K_1) \to 0$. Một dải có độ rộng $\varepsilon$ ở một đầu có các số $s_n = O(\varepsilon^{r+1} n^{-r-1})$, sai khác một toán tử có hạng $r + 1$, vì phép đổi biến $x = \varepsilon x'$, $y = \varepsilon y'$ nhân các giá trị kỳ dị của $V^{r+1}$ với $\varepsilon^{r+1}$. Phần 2 của @lem:hske-approximation-numbers cộng các phần nhỏ này lại.

Với $a = b = 1$, giới hạn là $\pi^{-r-1}$, như trong bảng. Với $V$, giới hạn này khớp với công thức chính xác. Nhân $|x - y|$ trên $[-1, 1]^2$ là $2 (x - y)_+ - (x - y)$. Vậy $r = 1$ và $a = 2$, và với đoạn có độ dài 2, giới hạn của $n^2 s_n$ là $\big( \frac{1}{\pi} \cdot 2 \sqrt2 \big)^2 = \frac{8}{\pi^2} = 0.811$. Ta có thể kiểm tra điều này. Nếu $K u = \mu u$, thì lấy đạo hàm hai lần ta được $\mu u'' = 2 u$. Các hàm riêng là hàm lẻ có dạng $\sin \frac{(n - 1) \pi x}{2}$ với $n = 2, 4, 6, \dots$, và $s_n = \frac{8}{(n - 1)^2 \pi^2}$. Vậy $n^2 s_n$ bằng $1.001$ với $n = 10$, bằng $0.898$ với $n = 20$ và bằng $0.853$ với $n = 40$, và tiến tới $\frac{8}{\pi^2}$.

::: check chk:hske-smooth
1. Với nhân $\min(x, y)$, ta có thể dùng những $r$ nào trong @thm:hske-smooth, và định lý cho kết quả gì? So sánh với các trị riêng chính xác.
2. Cho $k(x, y) = b(y) \cos(xy)$ trên $[0, 1]^2$ với $b \in L^2[0, 1]$. Định lý nói gì về $s_n$?
3. Vì sao toán tử $P$ trong chứng minh chỉ làm thay đổi các số $s_n$ qua một phép dịch chỉ số?
:::
