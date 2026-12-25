---
title: "Các lớp hàm trơn"
source: content/P8-high-dimensional-probability/10-chaining/06-chn-smooth.md
source_hash: "273b90c9"
translator: agent
reviewed_by: ""
---

Ta ước lượng tích phân $Pf$ bằng trung bình $P_N f$ trên một mẫu $\xi_1, \ldots, \xi_N$ có phân phối $P$ trên $[0, 1]$. Với một hàm có các giá trị trong $[0, 1]$, kỳ vọng của sai số không vượt quá $\frac{1}{2\sqrt N}$. Một mẫu có thể dùng cho mọi hàm trơn cùng một lúc không? Theo @ex:chn-processes, các sai số nhân với $\sqrt N$, tức là $\sqrt N (P_N f - Pf)$, thỏa mãn @eq:chn-exponential với khoảng cách $\lVert f - h \rVert_\infty$.

Một hàm là $L$-Lipschitz nếu $\lvert f(x) - f(y) \rvert \le L \lvert x - y \rvert$ với mọi $x$ và $y$.

::: proposition prop:chn-lipschitz-entropy (Entropy của các hàm Lipschitz) {lean="none: Mathlib không có entropy mêtric của một lớp hàm số"}
Cho $\mathcal{F}$ là lớp các hàm $1$-Lipschitz $f : [0, 1] \to [0, 1]$. Khi đó
$$ \log N(\mathcal{F}, \lVert \cdot \rVert_\infty, \varepsilon) \le \frac6\varepsilon \quad (\varepsilon > 0) , \qquad \log N(\mathcal{F}, \lVert \cdot \rVert_\infty, \varepsilon) \ge \frac{\log 2}{8 \varepsilon} \quad \big( 0 < \varepsilon \le \tfrac14 \big) . $$ {#eq:chn-lipschitz-entropy}
:::

Ý tưởng: làm tròn các giá trị trên một lưới bước $h$ đến các bội của $h$. Khi đó chỉ có thể có ba loại bước (@fig:chn-lipschitz).

::: figure fig:chn-lipschitz {fig=p8-chn-lipschitz width=0.9 panels=2}
(a) Một hàm $1$-Lipschitz (nét mảnh) và đường đã làm tròn của hàm này (nét đậm) trên lưới bước $\frac18$. (b) Ba bước có thể có từ mỗi giá trị trên lưới. Có $40503$ đường như vậy trên lưới này.
:::

::: proof
*Cận trên.* Với $\varepsilon > 1$, một hình cầu là đủ. Cho $\varepsilon \le 1$, $m = \lceil 2/\varepsilon \rceil$, $h = 1/m$ và $x_i = ih$. Với $f \in \mathcal{F}$, đặt $v_i = h \lfloor f(x_i)/h \rfloor$. Khi đó $0 \le f(x_i) - v_i < h$, và $v_{i+1} - v_i$ là một bội của $h$ có giá trị tuyệt đối nhỏ hơn $2h$. Vậy hiệu này là $-h$, $0$ hoặc $h$. Cho $\tilde f$ là hàm có $\tilde f(x_i) = v_i$ và tuyến tính giữa các điểm lưới. Hàm này thuộc $\mathcal{F}$. Mỗi điểm $x$ có khoảng cách không vượt quá $h/2$ đến một điểm lưới $x_i$, nên
$$ \lvert f(x) - \tilde f(x) \rvert \le \lvert f(x) - f(x_i) \rvert + \lvert f(x_i) - v_i \rvert + \lvert v_i - \tilde f(x) \rvert < \tfrac h2 + h + \tfrac h2 = 2h \le \varepsilon . $$
Có $m + 1$ giá trị cho $v_0$ và nhiều nhất ba giá trị cho mỗi bước. Vậy $N(\mathcal{F}, \lVert \cdot \rVert_\infty, \varepsilon) \le (m + 1) 3^m \le 6^m$. Vì $m \le 2/\varepsilon + 1 \le 3/\varepsilon$, lôgarit không vượt quá $3 \log 6/\varepsilon < 6/\varepsilon$.

*Cận dưới.* Chia $[0, 1]$ thành chừng $\frac{1}{4\varepsilon}$ đoạn. Trên mỗi đoạn, đặt một hàm hình lều nhỏ hoặc không đặt gì. Đây là @exr:chn-lipschitz-lower.
:::

::: theorem thm:chn-lipschitz-law (Luật đều cho các hàm Lipschitz) {lean="none: dựa trên thm:chn-dudley"}
Cho $P$ là một phân phối trên $[0, 1]$, và cho $P_N$ là độ đo thực nghiệm của $N$ điểm độc lập có phân phối $P$. Với $L > 0$ và $N \ge 1$
$$ \mathbb{E} \sup \big\{ \lvert P_N f - Pf \rvert : f : [0, 1] \to \mathbb{R} \text{ là } L\text{-Lipschitz} \big\} \le \frac{20 L}{\sqrt N} . $$ {#eq:chn-lipschitz-law}
:::

::: proof
Sai số $P_N f - Pf$ không thay đổi nếu ta cộng một hằng số vào $f$, và được nhân với $L$ nếu $f$ được nhân với $L$. Vậy cho $L = 1$ và $\min f = 0$. Khi đó $f \le 1$, và $f$ thuộc lớp $\mathcal{F}$ của @prop:chn-lipschitz-entropy. Cùng với $f$, hàm $1 - f$ cũng thuộc $\mathcal{F}$, và sai số của hàm này là $-(P_N f - Pf)$. Vậy cận trên đúng của các giá trị tuyệt đối là cận trên đúng của $P_N f - Pf$.

Quá trình $X_f = \sqrt N (P_N f - Pf)$ là quy tâm và thỏa mãn @eq:chn-exponential với $d(f, h) = \lVert f - h \rVert_\infty$. Với mỗi mẫu, quá trình liên tục theo $f$, nên cận trên đúng là một biến ngẫu nhiên. Đường kính của $\mathcal{F}$ là $1$. Theo @thm:chn-dudley với nhân tử $4 \sqrt2$
$$ \mathbb{E} \sup_{f \in \mathcal{F}} X_f \le 4 \sqrt 2 \int_0^{1/2} \sqrt{\frac6\varepsilon} \, d\varepsilon = 4 \sqrt 2 \cdot \sqrt 6 \cdot \sqrt 2 = 8 \sqrt 6 < 20 . $$
:::

Trong trường hợp một chiều, ta có thể so sánh cận này với một công thức chính xác. Với $f(x) = f(0) + \int_0^1 f'(t) \mathbf{1}\{t < x\} \, dt$ và với các hàm phân phối $F$ của $P$ và $F_N$ của $P_N$, ta được $P_N f - Pf = -\int_0^1 f'(t) ( F_N(t) - F(t) ) \, dt$. Với cách chọn tốt nhất $f' = \pm 1$, ta có
$$ \sup_f \lvert P_N f - Pf \rvert = \int_0^1 \lvert F_N(t) - F(t) \rvert \, dt \qquad (L = 1) . $$ {#eq:chn-kantorovich}
Kỳ vọng của số này không vượt quá $\frac{1}{2\sqrt N}$, vì $F_N(t)$ là trung bình của $N$ hàm chỉ. Vậy cỡ trong định lý là đúng, và hằng số của định lý lớn hơn cần thiết bốn mươi lần. @fig:chn-rates cho thấy sai số với phân phối đều.

::: figure fig:chn-rates {fig=p8-chn-rates width=0.7}
Sai số lớn nhất trên mọi hàm $1$-Lipschitz với các mẫu từ phân phối đều trên $[0, 1]$, theo $N$. Các chấm là bốn mẫu cho mỗi $N$. Đường nét liền là $0.313/\sqrt N$, giới hạn của kỳ vọng, và đường nét đứt là cận $\frac{1}{2\sqrt N}$. Cả hai trục có thang lôgarit.
:::

::: example ex:chn-thousand (Một nghìn tích phân từ một mẫu)
Ta lấy $N = 10000$ điểm có phân phối đều một lần, và dùng các điểm này cho $1000$ hàm gấp khúc ngẫu nhiên có các hệ số góc $\pm 1$. Cận hợp (@prop:sgv-maximum) cho biết rằng kỳ vọng của sai số lớn nhất không vượt quá $\sqrt{\log(2{,}000)/(2N)} = 0.0195$. Theo @eq:chn-kantorovich, kỳ vọng này không vượt quá $0.005$ cho mọi hàm $1$-Lipschitz cùng một lúc, dù ta dùng bao nhiêu hàm. Trong một lần chạy, sai số lớn nhất trên $1000$ hàm là $0.0013$, và giá trị của @eq:chn-kantorovich với mẫu này là $0.0025$.
:::

## Số chiều lớn hơn

Trên hình lập phương $[0, 1]^n$, cùng cách làm tròn với khoảng $\varepsilon^{-n}$ ô cho
$$ \log N(\mathcal{F}_n, \lVert \cdot \rVert_\infty, \varepsilon) \le C_n \varepsilon^{-n} \qquad (0 < \varepsilon \le \sqrt n) $$ {#eq:chn-cube-entropy}
với lớp $\mathcal{F}_n$ gồm các hàm $1$-Lipschitz $f$ có $f(0) = 0$. Với $n \ge 2$, tích phân của $\varepsilon^{-n/2}$ tại $0$ là vô hạn. Nhưng chuỗi không cần phải đi đến tận cùng. Nếu chuỗi dừng lại ở một lưới bán kính $a$ thì bước cuối làm sai số $P_N f - Pf$ tăng không quá $2a$, vì $\lvert P_N f - P_N h \rvert \le \lVert f - h \rVert_\infty$. Vậy với $0 < a \le \sqrt n$
$$ \mathbb{E} \sup_{f \in \mathcal{F}_n} ( P_N f - Pf ) \le 2a + \frac{4 \sqrt 2}{\sqrt N} \int_{a/4}^{\sqrt n} \sqrt{C_n \varepsilon^{-n}} \, d\varepsilon . $$ {#eq:chn-truncated}

::: proposition prop:chn-higher-dimension (Hàm Lipschitz trên một hình lập phương) {lean="none: dựa trên thm:chn-dudley"}
Cho $P$ là một phân phối trên $[0, 1]^n$, và cho $E_N$ là kỳ vọng của số $\lvert P_N f - Pf \rvert$ lớn nhất trên mọi hàm $1$-Lipschitz trên hình lập phương.

1. Nếu $n = 2$ thì $E_N \le C (\log N)/\sqrt N$ với $N \ge 2$.
2. Nếu $n \ge 3$ thì $E_N \le C_n N^{-1/n}$ với $N \ge 1$. Với phân phối đều, ta cũng có $E_N \ge c_n N^{-1/n}$.
:::

Phần 1 là @eq:chn-truncated với $a = 1/\sqrt N$, và phần 2 là cùng cận đó với $a = N^{-1/n}$. @exr:chn-cube trình bày chi tiết cho $n = 3$. Với cận dưới, lấy hàm $f(x) = \min_i \lvert x - \xi_i \rvert$. Trung bình của hàm này trên mẫu là $0$, nhưng phần lớn các điểm của hình lập phương có khoảng cách khoảng $N^{-1/n}$ đến mẫu. Với số chiều $2$, cỡ chính xác cho phân phối đều là $\sqrt{(\log N)/N}$, theo định lý của Miklós Ajtai, János Komlós và Gábor Tusnády [@ajtai1984]. Ba ông ghép các điểm của hai mẫu với nhau, và chúng tôi không chứng minh bước đi từ đó đến $E_N$.

::: check chk:chn-smooth
1. Cho $P$ là phân phối có $P(\{0\}) = P(\{1\}) = \frac12$. Hãy tính @eq:chn-kantorovich theo số các điểm tại $0$.
2. Một lớp có $\log N(\varepsilon) \le C \varepsilon^{-a}$. Với những $a > 0$ nào, @thm:chn-dudley cho tốc độ $1/\sqrt N$?
3. Với số chiều $10$, ta cần bao nhiêu điểm để $N^{-1/n}$ bằng $0.1$?
:::
