---
title: "Đường cong kín và các bước bằng nhau"
source: content/N24-integral-equations/12-numerical-methods/05-nyst-periodic.md
source_hash: "837a5d4b"
translator: agent
reviewed_by: ""
---

Trên một đường cong kín, mọi hàm của tham số $t$ có chu kỳ $2\pi$. Với các hàm như vậy, công thức cầu phương đơn giản nhất cũng là công thức tốt nhất: $N$ bước bằng nhau với các trọng số bằng nhau,
$$ T_N f = \frac{2\pi}{N} \sum_{j=0}^{N-1} f \Big( \frac{2\pi j}{N} \Big) \approx \int_0^{2\pi} f(t) \, dt . $$ {#eq:nyst-equal}
Đây là công thức hình thang, vì hai giá trị ở hai đầu bằng nhau. Lý thuyết của @sec:nyst-convergence đúng nguyên vẹn cho không gian các hàm liên tục có chu kỳ $2\pi$. Hai đầu của đoạn không có vai trò gì ở đó.

## Một tích phân

Theo @prop:num-trapezoid-expansion, sai số của công thức hình thang có số hạng chính $\frac{h^2}{12} \big( f'(b) - f'(a) \big)$. Với một hàm tuần hoàn, số hạng này bằng 0, và nhiều số hạng khác cùng loại cũng bằng 0. Chuỗi Fourier cho ta thấy ngay toàn bộ sai số.

::: theorem thm:nyst-periodic (Các bước bằng nhau với hàm tuần hoàn) {lean="none: thư viện không có công thức hình thang cho hàm tuần hoàn"}
Cho $f$ liên tục và có chu kỳ $2\pi$.

1. Giả sử $f$ có $p \ge 2$ đạo hàm liên tục. Khi đó
$$ \Big| T_N f - \int_0^{2\pi} f(t) \, dt \Big| \le \frac{4 \pi \, \zeta(p)}{N^p} \, \max |f^{(p)}| . $$
2. Cho $a > 0$. Giả sử $f$ thác triển được thành một hàm chỉnh hình trong dải $|\operatorname{Im} t| < a$ với $|f| \le M$ trong dải này. Khi đó
$$ \Big| T_N f - \int_0^{2\pi} f(t) \, dt \Big| \le \frac{4 \pi M}{e^{aN} - 1} . $$ {#eq:nyst-periodic-bound}
:::

::: proof
Đặt $c_m = \frac{1}{2\pi} \int_0^{2\pi} f(t) e^{-imt} \, dt$. Trong cả hai phần, ta sẽ thấy rằng $\sum |c_m| < \infty$. Khi đó $f(t) = \sum_m c_m e^{imt}$, và ta có thể áp dụng $T_N$ cho từng số hạng. Tổng của $N$ số $e^{2\pi i m j / N}$ bằng $N$ nếu $N$ chia hết $m$, và bằng 0 trong các trường hợp khác. Vậy $T_N e^{imt}$ bằng $2\pi$ hoặc 0, và
$$ T_N f - \int_0^{2\pi} f(t) \, dt = 2\pi \sum_{l \ne 0} c_{lN} . $$ {#eq:nyst-aliasing}
Số hạng ứng với $l = 0$ là tích phân.

*Phần 1.* Lấy tích phân từng phần $p$ lần, ta được $|c_m| \le |m|^{-p} \max |f^{(p)}|$ với $m \ne 0$. Vế phải của @eq:nyst-aliasing không vượt quá $2\pi \cdot 2 \sum_{l \ge 1} (lN)^{-p} \max |f^{(p)}|$.

*Phần 2.* Thác triển cũng có chu kỳ $2\pi$, vì $f(t + 2\pi) - f(t)$ chỉnh hình trong dải và bằng 0 với $t$ thực. Cho $0 < b < a$ và $m > 0$. Ta dời đường lấy tích phân từ trục thực đến $\operatorname{Im} t = -b$. Hai phần thẳng đứng của hình chữ nhật triệt tiêu nhau, vì hàm dưới dấu tích phân tuần hoàn. Trên đường mới, $|e^{-imt}| = e^{-mb}$. Vậy $|c_m| \le M e^{-mb}$, và với $m < 0$, đường $\operatorname{Im} t = b$ cho $|c_m| \le M e^{-|m| b}$. Điều này đúng với mọi $b < a$, nên $|c_m| \le M e^{-|m| a}$. Vế phải của @eq:nyst-aliasing không vượt quá $4\pi M \sum_{l \ge 1} e^{-alN}$, và chuỗi hình học này cho @eq:nyst-periodic-bound.
:::

Công thức @eq:nyst-aliasing là dạng tuần hoàn của @prop:cif-trapezoid-error, nơi cùng hiện tượng chồng phổ xảy ra với một đường tròn. Bài báo [@trefethen2014] theo dõi công thức cầu phương này qua nhiều phần của giải tích, cùng với lịch sử của nó. Cận trên có đúng độ lớn của sai số, như ví dụ tiếp theo cho thấy.

::: example ex:nyst-strip (Nhân tại một điểm)
Cho $f(t) = \frac{1}{5 - 3 \cos t}$. Mẫu số bằng 0 khi $\cos t = \frac53$, tức là khi $e^{it} = 3$ hoặc $e^{it} = \frac13$. Vậy các cực điểm gần trục thực nhất là $\pm i \log 3$, và $a$ có thể là một số dương bất kỳ nhỏ hơn $\log 3$. Chuỗi hình học cho
$$ f(t) = \frac14 \sum_{m \in \mathbb{Z}} 3^{-|m|} e^{imt} , \qquad T_N f - \frac\pi2 = \frac\pi2 \cdot \frac{2}{3^N - 1} = \frac{\pi}{3^N - 1} . $$
Với $N = 20$, sai số là $9.0 \cdot 10^{-10}$. Mỗi nút thêm vào chia sai số cho 3. @fig:nyst-strip vẽ dải này cùng với các cực điểm.
:::

::: figure fig:nyst-strip {fig=n24-nyst-strip width=0.95}
Trái: dải $|\operatorname{Im} t| < \log 3$ của hàm $\frac{1}{5 - 3 \cos t}$ trên ba chu kỳ, cùng với các cực điểm. Phải: các sai số của phương trình trên elip theo $N$, đối với mật độ $\varphi$ và đối với giá trị của thế vị tại $(.5, .3)$. Hệ số góc của các đường nét đứt ứng với các độ rộng $\log 3$ và $.370$.
:::

## Phương trình trên một đường cong

::: corollary cor:nyst-closed-curve (Phương pháp Nyström với các bước bằng nhau) {lean="none: thư viện không có công thức cầu phương cho phương trình tích phân"}
Cho $k(t, \tau)$ liên tục và có chu kỳ $2\pi$ theo cả hai biến, và giả sử $\varphi = K\varphi$ chỉ có nghiệm 0. Cho $\varphi = g + K\varphi$ với một hàm $g$ liên tục và tuần hoàn, và cho $\varphi_N$ là nghiệm của phương pháp Nyström với $N$ bước bằng nhau. Các cận sau đúng với mọi $N \ge N_0$, với một số $C$ không phụ thuộc vào $N$.

1. Nếu $k$ và $g$ có $p \ge 2$ đạo hàm liên tục, thì $\lVert \varphi_N - \varphi \rVert \le C N^{-p}$.
2. Giả sử với mọi $t$, $\tau$ thực, các hàm $g$, $k(\cdot, \tau)$ và $k(t, \cdot)$ thác triển được thành các hàm chỉnh hình trong dải $|\operatorname{Im} t| < a$ với một cận chung, và giả sử $k$ liên tục trên tích của dải này với $\mathbb{R}$. Khi đó $\lVert \varphi_N - \varphi \rVert \le C e^{-aN}$.
3. Giả sử thêm rằng một hàm liên tục và tuần hoàn $d$ thác triển được thành một hàm chỉnh hình bị chặn trong dải $|\operatorname{Im} t| < a'$ với $a' \le a$. Khi đó $\big| T_N(d \varphi_N) - \int_0^{2\pi} d(t) \varphi(t) \, dt \big| \le C e^{-a'N}$.
:::

::: proof
Trong phần 1, ta có thể lấy đạo hàm của $\varphi = g + K\varphi$ dưới dấu tích phân, nên $\varphi$ có $p$ đạo hàm liên tục. Trong phần 2, tích phân $\int_0^{2\pi} k(t, \tau) \varphi(\tau) \, d\tau$ tồn tại với mọi $t$ trong dải. Tích phân này là một hàm chỉnh hình bị chặn của $t$, theo định lý Morera (@thm:cif-morera). Vậy $\varphi$ cũng thác triển được lên dải. Trong cả hai phần, @thm:nyst-periodic chặn cùng một lúc sai số của công thức cầu phương đối với mọi hàm $\tau \mapsto k(t, \tau) \varphi(\tau)$, và @thm:nyst-anselone cho các phần 1 và 2. Với $N$ lớn, ta đã dùng $\frac{1}{e^{aN} - 1} \le 2 e^{-aN}$. Trong phần 3, ta viết
$$ T_N(d \varphi_N) - \int_0^{2\pi} d \varphi \, dt = T_N \big( d (\varphi_N - \varphi) \big) + \Big( T_N(d \varphi) - \int_0^{2\pi} d \varphi \, dt \Big) . $$
Số hạng thứ nhất không vượt quá $2\pi \max |d| \, \lVert \varphi_N - \varphi \rVert$, và số hạng thứ hai có cận ứng với dải $|\operatorname{Im} t| < a'$.
:::

Hệ quả này chứng minh rằng @alg:layr-dirichlet cho bài toán Dirichlet hội tụ, và cho biết tốc độ hội tụ. Phương trình $(K - \frac12) \varphi = f$ của thuật toán đó là $\varphi = 2K\varphi - 2f$, và phương trình này có đúng một nghiệm theo @thm:layr-dirichlet. Nếu $\gamma$ có $p + 2$ đạo hàm liên tục, thì nhân có $p$ đạo hàm liên tục. Để thấy điều này ở gần đường chéo, ta chia tử số và mẫu số của nhân cho $(t - \tau)^2$ và viết cả hai thương bằng công thức Taylor. Khi đó mẫu số khác 0, vì $\gamma' \ne 0$.

::: example ex:nyst-ellipse (Elip của Mục 5.1)
Nhân @eq:layr-ellipse-kernel của elip có các bán trục $A > B$ có cực điểm tại những chỗ mà $\cos(t + \tau) = \frac{A^2 + B^2}{A^2 - B^2}$. Điều này có nghĩa là $e^{\pm i(t + \tau)} = \frac{A + B}{A - B}$. Vậy
$$ a = \log \frac{A + B}{A - B} $$
là độ rộng ứng với nhân. Với $A = 2$ và $B = 1$, độ rộng này là $\log 3$. Với một đường tròn, nhân là hằng số và không gây ra hạn chế nào. Một elip dẹt với $B \to 0$ có độ rộng $a \approx \frac{2B}{A}$, và cần $N$ tỉ lệ với $\frac AB$.

Dữ kiện của @sec:layr-opening là $f = e^{x_1} \cos x_2$ trên đường cong. Đây là một hàm nguyên của $t$, nên nó không làm cho dải hẹp đi. Mật độ $\varphi$ phải có sai số vào khoảng $C \cdot 3^{-N}$. Bảng cho sai số lớn nhất tại 256 tham số cách đều. Nghiệm với 64 nút được dùng thay cho $\varphi$, và $\max |\varphi| = 11.1$.

| $N$ | 8 | 12 | 16 | 20 | 24 | 28 |
| --- | --- | --- | --- | --- | --- | --- |
| sai số của $\varphi_N$ | $2.8 \cdot 10^{-2}$ | $3.8 \cdot 10^{-4}$ | $4.7 \cdot 10^{-6}$ | $5.9 \cdot 10^{-8}$ | $7.3 \cdot 10^{-10}$ | $9.1 \cdot 10^{-12}$ |

Bốn nút thêm vào chia sai số cho khoảng 80, và $3^4 = 81$.

Tại một điểm $x = (x_1, x_2)$ ở phía trong, bước cuối cùng lấy tích phân của $\varphi$ nhân với nhân $\frac{(x - y) \cdot n(y)}{2\pi |x - y|^2}$. Đặt $z = x_1 + i x_2$. Mẫu số bằng 0 tại các số phức $t$ thỏa mãn $2 \cos t + i \sin t = z$, hoặc thỏa mãn cùng phương trình ấy với $\overline{z}$. Với $w = e^{it}$, ta được
$$ \tfrac32 w^2 - z w + \tfrac12 = 0 , \qquad a' = \min \big| \log |w| \big| . $$ {#eq:nyst-inner-width}
Với điểm $(.5, .3)$, độ rộng là $a' = .370$, và với $(1.9, 0)$, độ rộng là $.112$. Vậy mật độ có 11 chữ số đúng với $N = 28$, nhưng thế vị tại $(.5, .3)$ cần $N = 64$ để được như thế. Các sai số trong bảng của @sec:layr-opening là $3.8 \cdot 10^{-6}$ với $N = 32$ và $1.6 \cdot 10^{-11}$ với $N = 64$. Các số $e^{-.370N}$ là $7.2 \cdot 10^{-6}$ và $5.2 \cdot 10^{-11}$. Ở đây các cực điểm không nằm trên trục ảo, nên sai số còn đổi dấu một cách không đều đặn. Tại $(1.9, 0)$, các sai số với $N = 64$ và $N = 128$ cho thấy mỗi nút thêm vào nhân sai số với hệ số $e^{-.112}$. Cả hai kết quả đều phù hợp với @eq:nyst-inner-width.
:::

Số điều kiện của ma trận ứng với elip là $3.33$ theo chuẩn cực đại, với mọi $N$ từ 16 đến 64. Vậy hệ không xấu đi khi $N$ tăng.

Độ rộng cuối cùng là số nhỏ hơn trong hai độ rộng, của nhân và của dữ kiện. Nếu $f(x) = \log |x - p|$ với một điểm $p$ ở phía ngoài elip, thì $f$ có một điểm kỳ dị ở chỗ mà $\gamma(t) = p$ với $t$ phức, và @eq:nyst-inner-width với $z = p_1 + ip_2$ cho khoảng cách của điểm kỳ dị này đến trục thực. Một điểm $p$ ở sát đường cong làm cho dải hẹp, giống như một điểm ở phía trong.

Trong thực hành, không ai tính độ rộng trước. Một chương trình lấy $N$, $2N$, $4N$ và cứ thế tiếp tục cho đến khi hai kết quả khớp nhau. Nếu sai số là $C e^{-aN}$, thì hiệu của các kết quả với $N$ và $2N$ gần như là toàn bộ sai số của kết quả thứ nhất. Kết quả thứ hai có số chữ số đúng nhiều gấp khoảng hai lần. Với một đường cong có điểm gãy, phép thử này cho thấy sự hội tụ chậm, và @sec:nyst-logarithm có các nút tốt hơn cho trường hợp này.

::: check chk:nyst-periodic
1. Với những $m$ nào thì công thức có $N = 8$ bước tính đúng tích phân của $\cos mt$?
2. Cần bao nhiêu nút để được sai số nhỏ hơn $10^{-12}$ với $f(t) = \frac{1}{5 - 3 \cos t}$?
3. Cho elip có các bán trục 10 và 1. Tìm độ rộng $a$ của nhân, và cho biết mỗi nút thêm vào chia sai số của mật độ cho bao nhiêu.
:::
