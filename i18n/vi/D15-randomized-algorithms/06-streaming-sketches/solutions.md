---
title: "Lời giải"
source: content/D15-randomized-algorithms/06-streaming-sketches/solutions.md
source_hash: "aac36228"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:skch-opening

1. $f_{\mathtt{a}} = 3$ và $f_{\mathtt{b}} = 1$, nên $F_2 = 10$.
2. Luồng có mỗi chữ cái $4$ lần, với $F_2 = 80$. Theo bất đẳng thức giữa các trung bình, không có các số đếm nào khác với tổng $20$ cho tổng các bình phương nhỏ hơn.
3. Không. Một phần tử đa số cần hơn $10$ vị trí, còn $\mathtt{a}$ chiếm $9$ vị trí.
:::

::: answer chk:skch-model

1. $f = (5, 0, 1)$, nên $F_0 = 2$ và $F_2 = 26$. Có một lần cập nhật âm, nên đây là mô hình cửa xoay, dù các số đếm luôn ít nhất là $0$.
2. Hai thứ tự của $S$ có thể dẫn tới các trạng thái khác nhau. Một thứ tự cố định làm cho trạng thái chỉ phụ thuộc vào $S$.
3. $r = \lfloor 8/4 \rfloor = 2$ và $V = 1 + 8 + 28 = 37$. Vì $2^8/37 \approx 6.92$, bộ mã có ít nhất $7$ từ.
:::

::: answer chk:skch-ams

1. $Z = -9 + 4 + 3 + 2 - 2 = -2$.
2. Chỉ các số hạng $s_i s_j s_k s_l$ với bốn chỉ số khác nhau cần tính độc lập 4-bộ. Các số hạng có một chỉ số xuất hiện ba lần và một chỉ số khác một lần, hoặc có một chỉ số xuất hiện hai lần và hai chỉ số khác một lần, triệt tiêu khi có tính độc lập từng đôi. Các số hạng $s_i^4$ và $s_i^2 s_k^2$ bằng $1$.
3. $\ell = \lceil 16/0.04 \rceil = 400$. Vì $8\ln 20 = 23.97$, số lẻ $g$ nhỏ nhất là $25$.
:::

::: answer chk:skch-count-min

1. Ở hàng $1$ nó ở chung ô $0$ với $\mathtt{a}$, và ở hàng $2$ nó ở chung ô $1$ với $\mathtt{b}$.
2. $w = \lceil 271.83 \rceil = 272$ và $d = \lceil 6.91 \rceil = 7$.
3. Một phần tử xung đột cộng thêm $s(i)s(j)f_j$, số này có thể âm. Vậy một hàng có thể nhỏ hơn $f_i$, và trung vị cũng vậy.
:::

::: answer chk:skch-misra-gries

1. $\{(\mathtt{a}, 1)\}$, $\{(\mathtt{a}, 2)\}$, $\{(\mathtt{a}, 1)\}$, tập rỗng, và $\{(\mathtt{a}, 1)\}$.
2. $N/(k+1) \le N/100$ cần $k = 99$ bộ đếm.
3. Phần tử vừa đến cũng không được lưu, nên nó là đơn vị thứ $k + 1$.
:::

::: answer chk:skch-distinct

1. Nó báo $7/0.01 = 700$.
2. Nó không bao giờ giữ đủ $k$ giá trị, nên nó giữ tất cả $F_0$ giá trị và báo số lượng của chúng.
3. @prop:skch-kmv-mean, cho phân phối beta, trung bình và phương sai. Bất đẳng thức Chebyshev và mẹo trung vị không cần gì thêm.
:::

::: answer chk:skch-morris

1. $X_1 = 1$, và $X_2$ là $1$ hoặc $2$ với xác suất $1/2$ mỗi giá trị. Vậy $\mathbb{E}\,2^{X_2} = (2 + 4)/2 = 3$.
2. $\ell \ge 2/\varepsilon^2 = 200$ bộ đếm.
3. $X$ bắt đầu ở $0$ và tăng nhiều nhất $1$ với mỗi phần tử.
:::

::: answer chk:skch-known

1. Một ước lượng ngẫu nhiên hóa của $F_6$ có sai số không quá $0.1F_6$ cần $\Omega(n^{1/6})$ bit, vì $1 - 5/6 = 1/6$. Với $F_0$, $O(\varepsilon^{-2} + \log n)$ bit là đủ.
2. Mệnh đề 3.7 của Alon, Matias và Szegedy: một ước lượng tất định của $F_2$ có sai số không quá $0.1F_2$ cần $\Omega(n)$ bit. @thm:skch-ams dùng $O(\log n + \log N)$ bit với $\varepsilon$ và $\delta$ cố định.
3. Nó quyết định bằng các đồng xu của chính nó khi một phần tử đến. Một lần xuất hiện sau bị bỏ ra rồi được quyết định lại, nên các lần xuất hiện không cần một giá trị ngẫu nhiên chung.
:::

## Bài tập

::: solution exr:skch-moments-small
Luồng này có $f = (2, 2, 5, 1)$. Vậy $F_0 = 4$, $F_1 = 10$, $F_2 = 4 + 4 + 25 + 1 = 34$ và $F_\infty = 5$. Một phần tử đa số cần hơn $5$ trong $10$ vị trí, còn $\mathtt{c}$ có đúng $5$ vị trí, nên không có phần tử đa số.
:::

::: solution exr:skch-exact-count
Với $0 \le j \le N$, luồng gồm $j$ lần phần tử $1$ cần đầu ra $j$. Vậy $N + 1$ luồng này dẫn tới các trạng thái khác nhau, và $2^s \ge N + 1$. Vì $s$ là số nguyên, $s \ge \lceil \log_2(N+1) \rceil$. Một bộ đếm nhị phân với chừng ấy bit chứa được mọi độ dài $0, \dots, N$.
:::

::: solution exr:skch-boyer-moore
Với $k = 1$, tập $T$ rỗng hoặc chứa một cặp $(x, \hat f_x)$. Bước 3 tăng bộ đếm khi $x$ đến, bước 4 đặt một cặp mới khi $T$ rỗng, và bước 5 giảm bộ đếm và làm rỗng $T$ tại $0$. Đây là các trường hợp của phép bỏ phiếu đa số, với “số đếm $0$” thay cho “$T$ rỗng”.

Chứng minh trực tiếp. Một bước giảm bỏ đi phần tử vừa đến và một lần xuất hiện trước đó của ứng viên, tức là hai phần tử khác nhau. Khi kết thúc, các đơn vị không bị bỏ đi đều là các lần xuất hiện của ứng viên. Nếu $x$ không phải là ứng viên khi kết thúc, hoặc $T$ rỗng, thì mỗi lần xuất hiện của $x$ nằm trong một cặp bị bỏ đi. Mỗi cặp chứa nhiều nhất một lần xuất hiện của $x$, và có nhiều nhất $N/2$ cặp, nên $f_x \le N/2$.
:::

::: solution exr:skch-morris-small
Sau một phần tử, $X_1 = 1$. Khi đó $X_2$ là $1$ hoặc $2$ với xác suất $1/2$ mỗi giá trị, và $\mathbb{E}\,2^{X_2} = 3$. Từ $1$ bộ đếm tăng với xác suất $1/2$, và từ $2$ với xác suất $1/4$. Vậy
$$
\mathbb{P}(X_3 = 1) = \tfrac14, \quad
    \mathbb{P}(X_3 = 2) = \tfrac14 + \tfrac12 \cdot \tfrac34
    = \tfrac58, \quad
    \mathbb{P}(X_3 = 3) = \tfrac18 ,
$$
và $\mathbb{E}\,2^{X_3} = \frac{2}{4} + \frac{4 \cdot 5}{8} + \frac{8}{8} = 4$.
:::

::: solution exr:skch-cm-never-less
Khi kết thúc, $C[r, h_r(i)] = f_i + \sum f_j$, lấy tổng trên các phần tử $j \ne i$ có $h_r(j) = h_r(i)$. Mọi $f_j$ ít nhất là $0$, nên mỗi hàng ít nhất là $f_i$, và giá trị nhỏ nhất cũng vậy. Nếu trong một hàng nào đó không có phần tử $j \ne i$ nào với $f_j > 0$ ở chung ô của $i$ thì hàng đó bằng $f_i$, nên giá trị nhỏ nhất bằng $f_i$.
:::

::: solution exr:skch-three-wise
Khi biết $s_1$ và $s_2$, dấu $s_4 = s_1 s_2 s_3$ phân phối đều, vì $s_3$ phân phối đều và độc lập với chúng. Vậy $s_1, s_2, s_4$ độc lập, và các bộ ba khác cũng tương tự.

Gọi $t$ là số dấu $-1$ trong $s_1, s_2, s_3$. Khi đó $s_4 = (-1)^t$, và $Z$ là $4$, $0$, $0$, $-4$ với $t = 0, 1, 2, 3$. Vậy $Z$ nhận các giá trị $4$, $0$, $-4$ với các xác suất $1/8$, $3/4$, $1/8$. Khi đó $\mathbb{E}Z^2 = 4 = F_2$, $\mathbb{E}Z^4 = 64$ và $\mathrm{Var}(Z^2) = 48 > 2F_2^2 = 32$. Nguyên nhân là $\mathbb{E}[s_1 s_2 s_3 s_4] = 1$: $24$ số hạng có thứ tự với bốn chỉ số khác nhau cộng thêm $24$ vào giá trị $\mathbb{E}Z^4 = 40$ của trường hợp độc lập 4-bộ.
:::

::: solution exr:skch-inner-product
Theo tính độc lập từng đôi, $\mathbb{E}[Z_f Z_g] = \sum_i f_i g_i$. Tiếp theo, $\mathbb{E}[(Z_f Z_g)^2] = \sum f_i g_j f_k g_l\, \mathbb{E}[s_i s_j s_k s_l]$, và như trong chứng minh của @lem:skch-ams-moments, một số hạng còn lại khi và chỉ khi mỗi chỉ số xuất hiện một số chẵn lần. Đặt $R = \sum_i f_i^2 g_i^2$. Các số hạng có $i = j = k = l$ cho $R$. Mỗi cách ghép cặp $i = j \ne k = l$ và $i = l \ne j = k$ cho $(f \cdot g)^2 - R$, và $i = k \ne j = l$ cho $F_2(f)F_2(g) - R$. Vậy
$$
\mathbb{E}[(Z_f Z_g)^2] = F_2(f)F_2(g) + 2(f \cdot g)^2 - 2R ,
$$
và trừ đi $(f \cdot g)^2$ thì được phương sai. Bất đẳng thức Cauchy-Schwarz, $(f \cdot g)^2 \le F_2(f)F_2(g)$, cho cận. Các phép thử kiểm tra công thức này trên tất cả $4096$ hạt giống của trường có $8$ phần tử.
:::

::: solution exr:skch-turnstile-cm
Lấy $f_1 = 1$ và $f_2 = -K$ với $K \ge 1$, và cho hai phần tử này ở chung ô trong mọi hàng. Khi đó mọi hàng chứa $1 - K$, tức là $f_1 - \lVert f \rVert_1 + 1$.

Với trung vị, đặt $X_r = C[r, h_r(i)] - f_i$, là tổng các $f_j$ với $j \ne i$ và $h_r(j) = h_r(i)$. Mỗi xung đột có xác suất nhiều nhất là $1/w$, nên $\mathbb{E}|X_r| \le \lVert f \rVert_1/w \le \varepsilon\lVert f \rVert_1/4$. Nếu $f = 0$ thì mọi thứ đều chính xác. Nếu không, bất đẳng thức Markov cho $\mathbb{P}(|X_r| > \varepsilon\lVert f \rVert_1) \le 1/4$. Các hàng độc lập, nên @prop:bins-median-trick, với $\theta = f_i$ và độ chính xác $\varepsilon\lVert f \rVert_1$, cho xác suất thất bại nhiều nhất là $e^{-d/8} \le \delta$.
:::

::: solution exr:skch-beta-moments
Theo @prop:skch-kmv-mean, $V_{(k)} \sim \operatorname{Beta}(k, m - k + 1)$, nên $\alpha + \beta = m + 1$. Theo @prop:cl-beta-moments,
$$
\mathbb{E}V_{(k)} = \frac{k}{m+1}, \qquad
    \mathrm{Var}V_{(k)} = \frac{k(m + 1 - k)}{(m+1)^2(m+2)} .
$$
Với $m = 5$ và $k = 2$, hai số này là $1/3$ và $2 \cdot 4/(36 \cdot 7) = 2/63$. Hơn nữa, $V_{(2)} \le 1/2$ khi và chỉ khi ít nhất hai trong năm giá trị nhiều nhất là $1/2$, nên $\mathbb{P}(V_{(2)} \le 1/2) = 1 - 6/32 = 13/16$.
:::

::: solution exr:skch-zipf-compute
Phép thử `TestZipfCompute` của mã trong chương thực hiện các lần chạy này, trong khoảng một phút trên máy thử nghiệm của chúng tôi. Luồng có $F_0 = 10\,000$ và $F_2 = 1.72594 \cdot 10^{10}$, với $f_1 = 102\,716$ và $f_{10} = 10\,175$.

1. AMS: trên $100$ lần chạy, sai số tương đối của $F_2$ có trung bình $0.0603$, trung vị $0.0549$ và giá trị lớn nhất $0.1966$. Một trung bình của $64$ bản sao có $\varepsilon = 0.5$ trong @thm:skch-ams, nên cận của bất đẳng thức Chebyshev ở đây còn xa mới chặt.
2. Count-Min: với $w = 272 = \lceil e/0.01 \rceil$ và $d = 3$, @thm:skch-count-min chặn xác suất của một sai số lớn hơn $0.01N$ bởi $e^{-3} = 0.0498$ với mỗi phần tử. Tỷ lệ quan sát được, lấy trung bình trên các lần chạy, là $0.00009$, và sai số lớn nhất là $0.0351N$. Không ước lượng nào nhỏ hơn số đếm của nó.
3. KMV: $k = 66 = \lceil 4/0.25^2 \rceil + 2$. Sai số tương đối của trung vị có trung bình $0.0340$, trung vị $0.0248$ và giá trị lớn nhất $0.1225$, dưới $0.25$ trong mọi lần chạy.
:::

::: solution exr:skch-equality-reduction
Alice giữ $x$ và Bob giữ $y$ trong $\{0, 1\}^L$. Alice chạy thuật toán trên $S_x$, với các phần tử nằm trong $[2L] \subseteq [n]$, và gửi trạng thái của nó bằng $s$ bit. Bob chạy tiếp với $S_y$ và được $F_0$ của luồng $S_x S_y$. Bob gửi $1$ nếu $F_0 = L$ và gửi $0$ nếu không. Trong cây, $s$ mức đầu thuộc về Alice và mức cuối thuộc về Bob.

Các phần tử $2j - 1 + x_j$ và $2j - 1 + y_j$ bằng nhau khi và chỉ khi $x_j = y_j$, và các phần tử ứng với các $j$ khác nhau thì khác nhau. Vậy $F_0 = L + \mathrm{dist}(x, y)$, bằng $L$ khi và chỉ khi $x = y$. Giao thức có chi phí $s + 1$, nên theo @prop:fing-equality-lower, $s + 1 \ge L + 1$. Đây là một nửa cận trong phần 1 của @prop:skch-deterministic-lower.
:::

::: solution exr:skch-copies
Với $\delta = 0.01$: $8\ln 100 = 36.84$, nên $g = 37$, và với $\ell = 1600$, định lý dùng $g\ell = 59\,200$ bản phác thảo. Với $\delta = 10^{-6}$: $8\ln 10^6 = 110.52$, nên $g = 111$ và $g\ell = 177\,600$.

Theo bất đẳng thức Chebyshev, một trung bình của $\ell$ bản sao thất bại với xác suất nhiều nhất là $2/(\ell\varepsilon^2)$. Vậy nó cần $\ell \ge 2/(\varepsilon^2\delta)$, tức là $20\,000$ bản sao với $\delta = 0.01$ và $2 \cdot 10^8$ bản sao với $\delta = 10^{-6}$. Một trung bình thì rẻ hơn với $\delta = 0.01$. Trung vị thắng khi $\delta$ nhỏ, vì chi phí của nó tăng như $\ln(1/\delta)$ chứ không như $1/\delta$.
:::

::: solution exr:skch-base
Đặt $b = 1 + a$. Như trong chứng minh của @prop:skch-morris, trạng thái tiếp theo $X'$ sau $X = x$ có
$$
\mathbb{E}\,b^{X'} = b^x + a, \qquad
    \mathbb{E}\,b^{2X'} = b^{2x} + (b^2 - 1)b^x .
$$
Vậy $\mathbb{E}\,b^{X_n} = 1 + an$, và giá trị báo có trung bình $n$. Khi đó
$$
\mathbb{E}\,b^{2X_n} = 1 + (b^2 - 1)\sum_{j=0}^{n-1}(1 + aj)
    = 1 + (2a + a^2)\Bigl(n + \frac{a\,n(n-1)}{2}\Bigr) .
$$
Trừ đi $(1 + an)^2$ còn lại $a^2 n + (2 + a)a^2 n(n-1)/2 - a^2 n^2 = a^3 n(n-1)/2$. Chia cho $a^2$ thì được phương sai $a\,n(n-1)/2$.

Theo bất đẳng thức Markov, $\mathbb{P}(b^{X_n} \ge b^\lambda(1 + an)) \le b^{-\lambda}$ với $\lambda > 0$. Vậy với xác suất ít nhất là $1 - b^{-\lambda}$, $X_n < \log_b(1 + an) + \lambda$, và giá trị này chứa được trong $\lceil \log_2(\log_b(1 + an) + \lambda + 1) \rceil$ bit. Vì $\ln(1 + a) \ge a/2$ với $0 < a \le 1$, số này là $\log_2\log_2 n + \log_2(1/a) + O(1)$ bit với $\lambda$ cố định. Phương sai $\varepsilon^2 n^2/8$ cần $a = \varepsilon^2/4$, và điều này tốn thêm $O(\log(1/\varepsilon))$ bit so với cơ số $2$.
:::

::: solution exr:skch-least-hash
Theo @prop:skch-kmv-mean với $k = 1$, $V_{(1)}$ có mật độ $m(1 - x)^{m-1}$, ít nhất là $m2^{1-m}$ trên $(0, 1/2]$. Vậy $\mathbb{E}[1/V_{(1)}] \ge \int_0^{1/2} m2^{1-m} x^{-1}\,dx = \infty$.

Tất cả $m$ giá trị vượt quá $t$ với xác suất $(1 - t)^m \le e^{-tm}$. Vậy $\mathbb{P}(V_{(1)} \le 1/(2m)) = 1 - (1 - 1/(2m))^m \ge 1 - e^{-1/2} = 0.3935$. Hơn nữa $\mathbb{P}(V_{(1)} \ge \lambda/m) \le e^{-\lambda}$ với $\lambda \le m$, và xác suất này là $0$ với $\lambda > m$. Vậy một giá trị nhỏ nhất cho biết bậc độ lớn của $m$ với xác suất hằng số, nhưng không cho một ước lượng trong phạm vi $1 \pm \varepsilon$. Flajolet và Martin lấy trung bình của nhiều bản sao; còn @thm:skch-kmv dùng giá trị thứ $k$.
:::

::: solution exr:skch-cvm
Bước 1. Một lần giảm một nửa giữ lại tất cả $T$ phần tử với xác suất $2^{-T}$. Có nhiều nhất một lần giảm một nửa cho mỗi phần tử, nên thất bại có xác suất nhiều nhất là $N2^{-T}$, và số này nhiều nhất là $\delta/8$ vì $T \ge \log_2(8N/\delta)$.

Bước 2. Nếu tỷ lệ là $2^{-k}$ khi một phần tử đến, cho nó vào $X$ khi và chỉ khi $k$ đồng xu đầu tiên của nó đều ngửa. Tại một lần giảm một nửa từ $2^{-k}$ xuống $2^{-k-1}$, cho một phần tử của $X$ ở lại khi và chỉ khi đồng xu thứ $k + 1$ của nó ngửa. Mỗi bước có đúng xác suất cần có. Bằng quy nạp theo $j$, nếu $p = 2^{-k}$ sau phần tử $j$ thì $X = Y_{k,j}$. Các lần đến cuối cùng của các phần tử khác nhau dùng các đồng xu khác nhau, nên các phần tử nằm trong $Y_{k,j}$ một cách độc lập, mỗi phần tử với xác suất $2^{-k}$.

Bước 3. Vì $F_0 \ge T$, ta có $\kappa \ge 2$ và $F_0/2^\kappa < T/2$. Nếu $p$ lần đầu xuống dưới $2^{-\kappa}$ tại phần tử $j$ thì $p = 2^{-\kappa}$ và $|X| = T$ ngay trước lần giảm một nửa đó, nên $|Y_{\kappa,j}| = T$. Bây giờ $|Y_{\kappa,j}|$ là một tổng của các biến chỉ thị độc lập với trung bình dưới $T/2$. Theo @thm:bins-chernoff với $\mu_H = T/2$ và $\delta = 1$,
$$
\mathbb{P}\bigl(|Y_{\kappa,j}| \ge T\bigr)
    \le \Bigl(\frac{e}{4}\Bigr)^{T/2} \le e^{-0.193\,T} .
$$
Vì $T \ge 17.31\ln(8N/\delta)$, số này nhiều nhất là $(8N/\delta)^{-3.3} \le \delta/(8N)$. Cận hợp trên các $j$ cho nhiều nhất là $\delta/8 \le \delta/4$.

Bước 4. Nếu không, khi kết thúc $p = 2^{-q}$ với một $q \le \kappa$, và giá trị báo là $2^q|Y_{q,N}|$. Tổng $|Y_{q,N}|$ có các số hạng độc lập và trung bình $\mu_q = F_0/2^q \ge T/4$. Theo các phần 1 và 3 của @cor:bins-chernoff-forms, nó lệch hơn $\varepsilon\mu_q$ với xác suất nhiều nhất là $2e^{-\varepsilon^2\mu_q/3}$. Đặt $x = e^{-\varepsilon^2\mu_\kappa/3} \le e^{-\varepsilon^2 T/12}$. Vì $\mu_{\kappa - i} = 2^i\mu_\kappa$ và $2^i \ge i + 1$,
$$
\sum_{q=0}^{\kappa} 2e^{-\varepsilon^2\mu_q/3} \le \sum_{i \ge 0} 2x^{i+1}
    = \frac{2x}{1 - x} \le 4x .
$$
Vì $\varepsilon^2 T/12 \ge \log_2(8N/\delta) \ge \ln(8N/\delta)$, ta có $x \le \delta/(8N) \le 1/2$, nên tổng này nhiều nhất là $\delta/2$.

Bước 5. Một lần chạy không thất bại thì trùng với lần chạy của các bước 2 đến 4. Vậy giá trị báo lệch hơn $\varepsilon F_0$ với xác suất nhiều nhất là $\delta/8 + \delta/4 + \delta/2 < \delta$. Với $\varepsilon = 0.1$, $\delta = 0.01$ và $N = 10^6$, $T = \lceil 1200\log_2(8 \cdot 10^8) \rceil = \lceil 35\,490.5 \rceil = 35\,491$.
:::

::: solution exr:skch-lean
Trước hết chứng minh $(1/2)^k 2^k = 1$, bằng `mul_pow` đọc theo chiều ngược và `norm_num`. Sau `pow_succ`, dấu ngoặc là một tổ hợp tuyến tính của đẳng thức đó, và `linear_combination` kiểm tra rằng nó bằng $2^k + 1$. Sau đó `mul_add`, `Finset.sum_add_distrib`, `mul_one` và `hp` cho vế phải.

```lean
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

open Finset

theorem morris_step (K : ℕ) (p : ℕ → ℝ)
    (hp : ∑ k ∈ range (K + 1), p k = 1) :
    ∑ k ∈ range (K + 1),
        p k * ((1 - (1 / 2 : ℝ) ^ k) * 2 ^ k + (1 / 2 : ℝ) ^ k * 2 ^ (k + 1))
      = ∑ k ∈ range (K + 1), p k * 2 ^ k + 1 := by
  have key : ∀ k : ℕ, (1 / 2 : ℝ) ^ k * 2 ^ k = 1 := by
    intro k
    rw [← mul_pow]
    norm_num
  have inner : ∀ k : ℕ,
      (1 - (1 / 2 : ℝ) ^ k) * 2 ^ k + (1 / 2 : ℝ) ^ k * 2 ^ (k + 1)
        = 2 ^ k + 1 := by
    intro k
    rw [pow_succ]
    linear_combination key k
  simp only [inner, mul_add, mul_one, sum_add_distrib, hp]
```

Chúng tôi đã kiểm tra mã này với Lean 4.36.0 và Mathlib.
:::
