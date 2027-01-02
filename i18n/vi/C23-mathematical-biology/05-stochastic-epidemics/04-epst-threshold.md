---
title: Nhỏ hay lớn
source: content/C23-mathematical-biology/05-stochastic-epidemics/04-epst-threshold.md
source_hash: "0dada392"
translator: agent
reviewed_by: ""
---

Trong thị trấn của @sec:epst-opening, các quy mô cuối cùng tách thành các quy mô nhỏ và các quy mô gần $n z$, và trong @fig:epst-triangle phân phối với $n = 60$ và $R_0 = 3$ có hai đỉnh. Sự tách này có trở nên sắc nét khi $n \to \infty$ không, và với các xác suất nào?

## Quá trình phân nhánh của giai đoạn đầu

Lúc đầu gần như mọi lần tiếp xúc đều đến một người dễ nhiễm. Một người đang lây nhiễm với thời gian lây nhiễm $I$ tiếp xúc với tổng tốc độ $\lambda$. Với điều kiện $I$, số người mà người đó lây cho có một phân phối gần với phân phối Poisson có trung bình $\lambda I$. Cho $\xi$ có phân phối Poisson hỗn hợp
$$ P(\xi = j) = E\Big[ e^{-\lambda I} \frac{(\lambda I)^j}{j!} \Big] , \qquad j = 0, 1, 2, \dots $$
Hàm sinh xác suất và trung bình của nó là
$$ f(s) = E s^{\xi} = E e^{-\lambda I (1 - s)} = \varphi(\lambda (1 - s)) , \qquad f'(1) = \lambda E I = R_0 . $$
Xét quá trình phân nhánh của P4 (@def:brp-offspring) với $m$ cá thể gốc và phân phối số con là phân phối của $\xi$. Gọi $N_m$ là tổng số con cháu của nó, tính cả các cá thể gốc, như trong @def:brp-progeny. Gọi $q$ là xác suất tuyệt chủng của quá trình có một cá thể gốc. Các dòng dõi của $m$ cá thể gốc độc lập với nhau, và $N_m$ hữu hạn khi và chỉ khi mọi dòng dõi đó đều tuyệt chủng, nên $P(N_m < \infty) = q^m$. Vì $p_0 = f(0) = \varphi(\lambda) > 0$, ta có $p_1 < 1$. Vậy @thm:brp-criticality và @thm:extinction-probability áp dụng được: $q$ là nghiệm nhỏ nhất của $f(s) = s$ trong $[0, 1]$, $q = 1$ nếu $R_0 \le 1$, và $q < 1$ nếu $R_0 > 1$.

Việc so sánh một dịch bệnh với một quá trình phân nhánh là chủ đề của @thm:brp-epidemic trong P4. Định lý đó xử lý [[reed-frost-model|mô hình Reed-Frost]], với một cận cho khoảng cách giữa các phân phối. Ta chỉ lấy từ nó ý tưởng về một danh sách các trường hợp còn mở, và ta cho một chứng minh mới phù hợp với mô hình dịch bệnh chuẩn.

## Định lý ngưỡng

::: theorem thm:epst-threshold (Định lý ngưỡng cho mô hình dịch bệnh chuẩn) {lean="none: chứng minh ghép các thống kê thứ tự với một quá trình phân nhánh và dùng định lý Glivenko-Cantelli, các điều này chưa có dạng Lean trong bộ sách này"}
Cố định $m \ge 1$, $\lambda > 0$ và một phân phối $L$ với $0 < E I < \infty$. Với mỗi $n$, gọi $T_n$ là quy mô cuối cùng của mô hình dịch bệnh chuẩn với $n$ người dễ nhiễm và $m$ người đang nhiễm.

1. Với mỗi $k \ge 0$, $P(T_n = k) \to P(N_m = k + m)$ khi $n \to \infty$.
2. Nếu $R_0 \le 1$, thì $T_n$ hội tụ theo phân phối tới $N_m - m$, biến này hữu hạn hầu chắc chắn. Nói riêng, $(T_n)$ bị chặn theo xác suất: với mỗi $\varepsilon > 0$ có một $K$ sao cho $P(T_n > K) < \varepsilon$ với mọi $n$.
3. Nếu $R_0 > 1$, gọi $z \in (0, 1)$ là nghiệm của $1 - z = e^{-R_0 z}$. Khi đó với mỗi $\varepsilon \in (0, z)$
$$ P(T_n \le \varepsilon n) \to q^m , \qquad P\big( |T_n/n - z| < \varepsilon \big) \to 1 - q^m . $$
:::

Phần 3 là một dạng của **định lý ngưỡng cho dịch bệnh**. Một đợt bùng phát với $|T_n/n - z| < \varepsilon$ là một **đợt bùng phát lớn**. Vậy với $R_0 > 1$, có một đợt bùng phát lớn với một xác suất gần $1 - q^m$, và trong trường hợp còn lại đợt bùng phát là nhỏ, không có quy mô nào ở giữa. Với $R_0 \le 1$ không có đợt bùng phát lớn nào xảy ra.

Chứng minh dựa trên bốn ý tưởng. Ta viết các ngưỡng đã sắp thứ tự của cả $n$ người qua một dãy duy nhất các biến có phân phối mũ, và điều này ghép các dịch bệnh với mọi $n$ trên một không gian. Khi $n \to \infty$, giai đoạn đầu của dịch bệnh trở thành một danh sách các trường hợp còn mở của quá trình phân nhánh, và điều này cho các phần 1 và 2. Với phần 3, một luật số lớn cho thấy rằng quy mô cuối cùng không thể dừng giữa $\delta n$ và $b n$ với $b < z$, cũng không thể dừng xa phía trên $z n$. Một phép so sánh với một quá trình phân nhánh có tốc độ nhỏ hơn chặn xác suất của một lần dừng trước $\delta n$.

::: proof
1\. Một không gian cho mọi $n$. Cho $E_1, E_2, \dots$ là các biến độc lập có phân phối mũ với trung bình 1, và cho $I_1, I_2, \dots$ độc lập với chúng, có phân phối $L$. Các giá trị đã sắp thứ tự của $n$ biến độc lập có phân phối mũ có hàm mật độ $n! \, e^{-(y_1 + \dots + y_n)}$ trên $\{ 0 < y_1 < \dots < y_n \}$. Đổi sang các khoảng cách $d_i = y_i - y_{i-1}$, với $y_0 = 0$. Phép đổi biến tuyến tính này có định thức 1, và $y_1 + \dots + y_n = \sum_{i=1}^{n} (n - i + 1) d_i$. Vậy các khoảng cách có hàm mật độ $\prod_{i=1}^{n} (n - i + 1) e^{-(n - i + 1) d_i}$: chúng độc lập, và khoảng cách số $i$ có phân phối mũ với tốc độ $n - i + 1$. Do đó
$$ Q^n_{(j)} = \sum_{i=1}^{j} \frac{E_i}{n - i + 1} , \qquad j = 1, \dots, n , $$
có phân phối của các ngưỡng đã sắp thứ tự, với $Q^n_{(n+1)} = \infty$. Đặt $T_n = \min\{ k : n Q^n_{(k+1)} > \lambda W_{k+m} \}$. Theo @cor:epst-final-index, $T_n$ này có phân phối của quy mô cuối cùng. Đặt $\Gamma_j = E_1 + \dots + E_j$. Vì $n/(n - i + 1) \ge 1$, ta có $n Q^n_{(j)} \ge \Gamma_j$, và $n Q^n_{(j)} \to \Gamma_j$ khi $n \to \infty$ với mỗi $j$ cố định.

2\. Giới hạn là một quá trình phân nhánh. Đặt $T_\infty = \min\{ k \ge 0 : \Gamma_{k+1} > \lambda W_{k+m} \}$, với $T_\infty = \infty$ nếu không có $k$ nào như vậy. Các điểm $\Gamma_1 < \Gamma_2 < \dots$ là các thời điểm đến của một quá trình Poisson có tốc độ 1, nên các số đếm của nó trên các khoảng rời nhau độc lập và có phân phối Poisson (@thm:mkv-poisson-increments). Đặt $W_0 = 0$ và gọi $\xi_j$ là số điểm $\Gamma_i$ trong $(\lambda W_{j-1}, \lambda W_j]$. Với điều kiện các $I_j$, các khoảng này cố định, rời nhau và có các độ dài $\lambda I_j$, nên các $\xi_j$ độc lập và có các phân phối $\operatorname{Poisson}(\lambda I_j)$. Do đó các $\xi_j$ độc lập, và mỗi biến có phân phối của $\xi$. Bây giờ $\Gamma_{k+1} > x$ đúng khi và chỉ khi nhiều nhất $k$ điểm nằm trong $(0, x]$. Vậy
$$ T_\infty = \min\{ k \ge 0 : \xi_1 + \dots + \xi_{k+m} \le k \} . $$
Đặt $X_j = m + \sum_{i=1}^{j} (\xi_i - 1)$. Khi đó $X_j \ge m - j > 0$ với $j < m$, và $X$ giảm nhiều nhất 1 ở mỗi bước, nên $T_\infty + m = \min\{ j \ge 0 : X_j = 0 \}$. Đây là danh sách các trường hợp còn mở của P4 với $m$ cá thể gốc trong danh sách lúc đầu. Ở mỗi bước một cá thể rời danh sách và $\xi_j$ con của nó vào danh sách, và $X_j$ là độ dài của danh sách. Như trong @eq:brp-hitting, là trường hợp $m = 1$, danh sách trở thành rỗng lần đầu tại bước $N_m$. Vậy $T_\infty + m$ có phân phối của $N_m$.

3\. Các phần 1 và 2. Cố định $k$, và cho $n > k$. Biến cố $T_n = k$ nói rằng $n Q^n_{(j+1)} \le \lambda W_{j+m}$ với $j < k$ và $n Q^n_{(k+1)} > \lambda W_{k+m}$. Khi $n \to \infty$, $n Q^n_{(j)} \to \Gamma_j$ với $j \le k + 1$. Các biến cố $\Gamma_{j+1} = \lambda W_{j+m}$ có xác suất 0, vì $\Gamma_{j+1}$ có một hàm mật độ và độc lập với $W_{j+m}$. Vậy $1\{T_n = k\} \to 1\{T_\infty = k\}$ hầu chắc chắn, và định lý hội tụ bị trội cho $P(T_n = k) \to P(T_\infty = k) = P(N_m = k + m)$. Đây là phần 1. Nếu $R_0 \le 1$, thì $q = 1$ và $N_m < \infty$ hầu chắc chắn. Vậy $P(T_n \le K) \to P(N_m \le K + m)$, và số này gần 1 khi $K$ lớn. Cho trước $\varepsilon$, chọn $K$ với $P(N_m \le K + m) > 1 - \varepsilon/2$, và sau đó chọn $n_0$ với $P(T_n \le K) > 1 - \varepsilon$ với $n \ge n_0$. Vì $T_n \le n$, số $K' = \max(K, n_0)$ cho $P(T_n > K') < \varepsilon$ với mọi $n$. Sự hội tụ của các xác suất của mỗi số nguyên tới một phân phối trên các số nguyên là sự hội tụ theo phân phối, và đây là phần 2.

4\. Không dừng ở giữa. Cho $R_0 > 1$, và đặt $g(x) = 1 - e^{-R_0 x} - x$. Khi đó $g(0) = 0$, $g'(0) = R_0 - 1 > 0$, $g'' < 0$ và $g(1) < 0$, nên $g > 0$ trên $(0, z)$ và $g < 0$ trên $(z, 1]$. Gọi $C_n(a)$ là số các $j \le n$ với $Q^n_{(j)} \le a$. Khi đó $Q^n_{(k+1)} > a$ đúng khi và chỉ khi $C_n(a) \le k$, nên $T_n = \min\{ k : D_n(k) \le 0 \}$ với $D_n(k) = C_n(\lambda W_{k+m}/n) - k$. Phân phối của $C_n$ là phân phối của số đếm các biến trong $n$ biến độc lập có phân phối mũ nằm dưới $a$, nên @prop:slaw-glivenko-cantelli cho $\sup_a |C_n(a)/n - (1 - e^{-a})| \to 0$ theo xác suất. Theo luật mạnh số lớn, $W_k/k \to E I$ hầu chắc chắn, và điều này cho $\sup_{x \le 1} |\lambda W_{\lfloor xn \rfloor + m}/n - R_0 x| \to 0$ hầu chắc chắn. Thật vậy, cho trước $\eta > 0$ có một $K$ với $|W_k - k E I| \le \eta k$ với $k \ge K$, nên cận trên đúng nhiều nhất bằng $\lambda(\eta (n + m) + W_K + (K + m + 1) E I)/n$, và số này nhỏ hơn $2 \lambda \eta$ khi $n$ lớn. Vì $a \mapsto 1 - e^{-a}$ có hằng số Lipschitz 1,
$$ \Delta_n = \sup_{0 \le x \le 1} \Big| \frac{D_n(\lfloor xn \rfloor)}{n} - g(x) \Big| \to 0 \quad \text{theo xác suất.} $$
Cố định các số $0 < \delta < b < z$ và $\varepsilon > 0$. Gọi $\eta_1 > 0$ là giá trị nhỏ nhất của $g$ trên $[\delta, b]$. Nếu $z + \varepsilon/2 < 1$, gọi $-\eta_2 < 0$ là giá trị lớn nhất của $g$ trên $[z + \varepsilon/2, 1]$; trong trường hợp ngược lại $T_n \le n < (z + \varepsilon) n$ và không có gì phải chứng minh cho các quy mô lớn. Trên biến cố $\Delta_n < \min(\eta_1, \eta_2)$, ta có $D_n(k)/n \ge g(k/n) - \Delta_n > 0$ với $\delta n \le k \le b n$, và $D_n(k) < 0$ với $k = \lceil (z + \varepsilon/2) n \rceil$. Vậy $T_n$ không nằm trong $[\delta n, b n]$, và $T_n \le \lceil (z + \varepsilon/2) n \rceil < (z + \varepsilon) n$ khi $n$ lớn. Do đó
$$ P\big( \delta n \le T_n \le b n \big) + P\big( T_n \ge (z + \varepsilon) n \big) \to 0 . $$ {#eq:epst-no-middle}

5\. Một lần dừng trước $\delta n$. Với $j \le \delta n$ ta có $n - i + 1 > (1 - \delta) n$ với mọi $i \le j$, nên $n Q^n_{(j)} \le \Gamma_j/(1 - \delta)$. Nếu $T_n = k$ với $k + 1 \le \delta n$, thì $\lambda W_{k+m} < n Q^n_{(k+1)} \le \Gamma_{k+1}/(1 - \delta)$, nên $\Gamma_{k+1} > \lambda' W_{k+m}$ với $\lambda' = (1 - \delta) \lambda$. Phần 2 với $\lambda'$ thay cho $\lambda$ cho thấy rằng $k$ đầu tiên như vậy hữu hạn với xác suất $q(\lambda')^m$, trong đó $q(\lambda')$ là xác suất tuyệt chủng với phân phối số con ứng với $\lambda'$. Vậy
$$ P(T_n + 1 \le \delta n) \le q\big( (1 - \delta) \lambda \big)^m \quad \text{với mọi } n . $$
Từ phía dưới, $P(T_n \le \varepsilon n) \ge P(T_n \le K)$ với $n \ge K/\varepsilon$, và $P(T_n \le K) \to P(N_m \le K + m)$ theo phần 1, và số này dần tới $q^m$ khi $K \to \infty$.

6\. Tốc độ $\lambda'$ dần tới $\lambda$. Đặt $f_\lambda(s) = \varphi(\lambda(1 - s))$. Hàm $h = f_\lambda - \text{id}$ lồi trên $[0, 1]$, với $h(q) = h(1) = 0$ và $h'(1) = R_0 - 1 > 0$. Vậy $h(u) < 0$ với một $u < 1$ nào đó gần 1. Nếu $h(s) \ge 0$ với một $s \in (q, 1)$ nào đó, lấy một $u$ như vậy trong $(s, 1)$. Khi đó $s$ nằm giữa $q$ và $u$, và tính lồi cho $h(s) < 0$, điều này mâu thuẫn. Vậy $f_\lambda(s) < s$ với mọi $s \in (q, 1)$. Hàm $\varphi$ liên tục, theo định lý hội tụ bị trội. Cố định $s \in (q, 1)$. Với $\lambda'$ gần $\lambda$ ta có $f_{\lambda'}(s) < s$, trong khi $f_{\lambda'}(0) > 0$. Vậy $f_{\lambda'}$ có một điểm bất động trong $(0, s)$, và $q(\lambda') < s$. Do đó $\limsup_{\lambda' \to \lambda} q(\lambda') \le q$.

7\. Kết thúc chứng minh. Cho $0 < \delta < \varepsilon$. Nếu $T_n + 1 > \delta n$, thì $T_n \ge \delta n/2$ với $n \ge 2/\delta$. Vậy phần 5 và @eq:epst-no-middle, với $\delta/2$ thay cho $\delta$ và $b = \varepsilon$, cho
$$ \limsup_{n} P(T_n \le \varepsilon n) \le q\big((1 - \delta)\lambda\big)^m + \limsup_n P\big( \delta n/2 \le T_n \le \varepsilon n \big) = q\big((1 - \delta)\lambda\big)^m . $$
Cho $\delta \to 0$. Theo phần 6, cận này dần tới một giá trị nhiều nhất bằng $q^m$, và cùng với cận dưới của phần 5, $P(T_n \le \varepsilon n) \to q^m$. Cuối cùng, $|T_n/n - z| < \varepsilon$ không đúng khi và chỉ khi $T_n \le (z - \varepsilon) n$ hoặc $T_n \ge (z + \varepsilon) n$. Biến cố thứ nhất có một xác suất dần tới $q^m$, theo điều ta đã chứng minh với $z - \varepsilon \in (0, z)$ thay cho $\varepsilon$. Biến cố thứ hai có một xác suất dần tới 0 theo @eq:epst-no-middle. Vậy $P(|T_n/n - z| < \varepsilon) \to 1 - q^m$.
:::

Với $n = 60$ và phân phối mũ, ta đã thấy được điều định lý nói. Với $R_0 = 3$, bảng của @sec:epst-exact-law cho $P(T \le 5) = 0.3345$, và $q = 1/3$, như hệ quả dưới đây cho thấy. Với $R_0 = 1.5$ bảng cho $0.6135$ so với $q = 2/3$. Ở đây một đợt bùng phát nhỏ vẫn có thể tăng lên hơn 5 ca bệnh rồi mới biến mất.

## Xác suất của một đợt bùng phát nhỏ

::: corollary cor:epst-extinction (Các xác suất tuyệt chủng với ba phân phối) {lean="none: phát biểu dựa trên định lý ngưỡng, định lý này chưa có dạng Lean trong bộ sách này"}
Cho $R_0 > 1$. Xác suất $q^m$ của phần 3 của @thm:epst-threshold có $q$ bằng nghiệm nhỏ nhất trong $[0, 1]$ của $\varphi(\lambda(1 - s)) = s$.

1. Với một thời gian lây nhiễm có phân phối mũ, $q = 1/R_0$.
2. Với một thời gian lây nhiễm hằng số, $q = e^{-R_0 (1 - q)}$, nên $1 - q = z$.
3. Trong mọi phân phối có cùng $R_0$, phân phối hằng số có $q$ nhỏ nhất.
:::

::: proof
1\. Với phân phối mũ có trung bình $E I$, $\varphi(\theta) = 1/(1 + \theta E I)$. Phương trình $1/(1 + R_0 (1 - s)) = s$ là $R_0 s^2 - (1 + R_0) s + 1 = 0$, tức là $(s - 1)(R_0 s - 1) = 0$. Nghiệm nhỏ nhất của nó là $1/R_0$.

2\. Với $I = c$, $\varphi(\theta) = e^{-\theta c}$, và phương trình là $s = e^{-R_0 (1 - s)}$. Với $x = 1 - s$ nó là $1 - x = e^{-R_0 x}$, phương trình quy mô cuối cùng, có các nghiệm là $0$ và $z$. Vậy $s$ nhỏ nhất là $1 - z$.

3\. Vì $x \mapsto e^{-x}$ lồi, bất đẳng thức Jensen cho $\varphi(\theta) \ge e^{-\theta E I}$. Vậy hàm $f(s) = \varphi(\lambda(1 - s))$ của một phân phối bất kỳ thỏa mãn $f(s) \ge g(s) = e^{-R_0 (1 - s)}$, là hàm của phân phối hằng số. Tại nghiệm nhỏ nhất $q_f$ của $f(s) = s$, ta được $g(q_f) \le f(q_f) = q_f$, trong khi $g(0) > 0$. Vậy $g(s) - s$ đổi dấu trên $[0, q_f]$, và nghiệm nhỏ nhất của $g(s) = s$ nhiều nhất bằng $q_f$. Nếu $I$ không phải hằng số, bất đẳng thức Jensen là ngặt tại $\theta = \lambda(1 - q_f)$, số này dương vì $q_f < 1$. Khi đó $g(q_f) < q_f$, và nghiệm nhỏ nhất này nằm dưới $q_f$.
:::

::: example ex:epst-three-laws (Ba phân phối với $R_0 = 2$)
Với phân phối mũ, $q = 1/2$, là giá trị mà thị trấn của @sec:epst-opening đã cho thấy. Với phân phối hằng số, phép lặp $s \mapsto e^{-2(1 - s)}$ từ $s = 0$ cho $q = 0.203188$, và $1 - q = 0.796812 = z$. Với phân phối gamma có tham số hình dạng 2, $\varphi(\theta) = (1 + \theta E I/2)^{-2}$, và phương trình là $s (2 - s)^2 = 1$, tức là $(s - 1)(s^2 - 3s + 1) = 0$. Nghiệm nhỏ nhất của nó là $q = (3 - \sqrt 5)/2 = 0.381966$. Cùng một $R_0$ cho các đợt bùng phát lớn với các xác suất $0.50$, $0.80$ và $0.62$. Trong cả ba trường hợp, một đợt bùng phát lớn lây nhiễm cho tỉ phần $z = 0.797$.
:::

Vậy quy mô cuối cùng của một đợt bùng phát lớn chỉ phụ thuộc vào $R_0$, nhưng khả năng xảy ra một đợt bùng phát lớn phụ thuộc vào toàn bộ phân phối của $I$. Phân phối càng biến động thì càng có nhiều người hồi phục trước khi kịp lây cho ai. @fig:epst-extinction cho thấy $1 - q$ theo $R_0$ với phân phối mũ và phân phối hằng số. Chương trình tìm $q$ bằng phép lặp của P1, dãy lặp này tăng từ $0$ tới nghiệm nhỏ nhất.

```go file=examples/C23/stochastic/stochastic.go region=extinction
// Extinction returns the smallest root in [0, 1] of phi(lambda (1-s)) = s: the probability
// that the branching process with the offspring law Poisson(lambda I) dies out.
func Extinction(lambda float64, law Law) float64 {
    s := 0.0
    for range 10000000 {
        t := law.Laplace(lambda * (1 - s))
        if math.Abs(t-s) < 1e-15 {
            return t
        }
        s = t
    }
    return s
}
```

::: pitfall pit:epst-many-starts (Nhiều ca bệnh đầu tiên)
Định lý giữ $m$ cố định. Với $m$ ca bệnh đầu tiên, xác suất của một đợt bùng phát nhỏ là $q^m$, bằng $2^{-10} \approx 0.001$ với $q = 1/2$ và $m = 10$. Nếu $m$ tăng tỉ lệ với $n$, một đợt bùng phát nhỏ có một xác suất dần tới 0, và quy mô cuối cùng có một phân phối chuẩn quanh trung bình của nó, như @sec:epst-final-size-clt cho thấy.
:::

::: check chk:epst-threshold
1. Với phân phối mũ và $R_0 = 3$, xác suất của một đợt bùng phát lớn từ hai ca bệnh đầu tiên là bao nhiêu?
2. Trong phần 1 của chứng minh, vì sao $n Q^n_{(j)} \ge \Gamma_j$, và điều đó nói gì về $T_n$ và $T_\infty$?
3. Vì sao phần 3 của @thm:epst-threshold cần $\varepsilon < z$?
:::
