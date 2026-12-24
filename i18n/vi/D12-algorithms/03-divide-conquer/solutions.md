---
title: "Lời giải"
source: content/D12-algorithms/03-divide-conquer/solutions.md
source_hash: "3f527cb9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dac-pattern
1. Mức $j$ có $2^j$ nút có kích thước $n/2^j$, nên tổng của nó là $2^j (n/2^j)^2 = n^2/2^j$. Các tổng giảm một nửa từ mức này sang mức tiếp theo, nên gốc chiếm ưu thế và $T(n) = \Theta(n^2)$.
2. $4^k = n^2$ lá, mỗi lá ứng với một đường đi gồm $k$ lựa chọn trong 4 con.
3. $L = 3$ và $R = 1, 2$, không có nghịch thế nào. Phép trộn chuyển 1 đi trong khi 3 chờ và chuyển 2 đi trong khi 3 chờ, nên số đếm là 2.
:::

::: answer chk:dac-closest-pair
1. Sắp xếp dải trong mỗi lời gọi tốn $\Theta(n \log n)$ bước, và $T(n) = 2T(n/2) + \Theta(n \log n)$ cho $\Theta(n \log^2 n)$. Phép trộn hai nửa đã sắp xếp chỉ tốn $O(n)$.
2. Thứ tự theo $x$ là $(0, 0), (1, 0), (3, 0), (3, 1)$, nên $m = 2$ và $x_m = 3$. Khi đó $\delta_L = 1$, $\delta_R = 1$ và $\delta = 1$. Dải $|x - 3| < 1$ chứa $(3, 0)$ và $(3, 1)$, cách nhau 1, nên $\delta = 1$.
3. Không, nếu chúng đến từ cùng một nửa: các điểm của $P_L$ cách nhau ít nhất $\delta_L \ge \delta$, và các điểm của $P_R$ cách nhau ít nhất $\delta_R \ge \delta$.
:::

::: answer chk:dac-akra-bazzi
1. $4 \cdot 2^{-p} = 1$ cho $p = 2$. $2 \cdot 2^{-p} = 1$ cho $p = 1$.
2. Có: với $bx \le u \le x$ và $x$ lớn, $u^2 \log u$ nằm giữa $b^2 x^2 \cdot \frac12 \log x$ và $x^2 \log x$. Không: $g(x/2)/g(x) = e^{-2 \ln 2 \ln x + (\ln 2)^2}$ dần tới 0, với $\log = \ln$.
3. Không lớn hơn cũng không nhỏ hơn: $\frac12 + \frac13 + \frac16 = 1$, nên $p = 1$, và $T(x) = \Theta(x \log x)$.
:::

::: answer chk:dac-akra-examples
1. $2 \cdot 4^{-p} = 1$ cho $p = \frac12$, và $\int_1^x u^{1/2} u^{-3/2} \, du = \ln x$. Vậy $T(x) = \Theta(\sqrt{x} \log x)$.
2. $\varphi(1) = \frac78 < 1$, nên $p < 1$, và $T(x) = \Theta(x)$ như trong @ex:dac-median-recurrence.
3. $p = 1$ và $\int_1^x u \ln u / u^2 \, du = \frac12 (\ln x)^2$. Vậy $T(x) = \Theta(x \log^2 x)$.
:::

::: answer chk:dac-karatsuba
1. $z_2 = 1 \cdot 3 = 3$, $z_0 = 2 \cdot 4 = 8$ và $z_1 = 3 \cdot 7 = 21$. Số hạng giữa là $21 - 8 - 3 = 10$, và $3 \cdot 100 + 10 \cdot 10 + 8 = 408$.
2. $3^6 = 729$ với $s = 1$. Với $s = 8$ có $3^3 = 27$ lời gọi có kích thước 8, mỗi lời gọi 64 tích, vậy là 1,728.
3. Các hệ số giữ chính xác và các tổng giữ độ dài $n - h$. Nếu nhớ trước, các tổng sẽ có thêm một chữ số, và số hạng giữa sẽ cần xử lý cẩn thận.
:::

::: answer chk:dac-point-value
1. $2 + 2(3 + 2(-1 + 2 \cdot 4)) = 36$, với 3 phép nhân và 3 phép cộng.
2. $1 - 3x + 2x^2$.
3. Tích có bậc 6, nên cần 7 điểm.
:::

::: answer chk:dac-fft
1. $(10, -2 - 2i, -2, -2 + 2i)$.
2. $a_0, a_8, a_4, a_{12}, a_2, a_{10}, a_6, a_{14}, a_1, a_9, a_5, a_{13}, a_3, a_{11}, a_7, a_{15}$.
3. $\frac{1024}{2} \cdot 10 = 5120$ phép nhân, so với khoảng $1024^2 = 1048576$ theo định nghĩa.
:::

## Bài tập

::: solution exr:dac-tree-draw
Mức $j$ có $3^j$ nút có kích thước $n/4^j$, với tổng $(\frac34)^j n$: các mức cho $n$, $\frac34 n$ và $\frac{9}{16} n$. Các tổng giảm theo cấp số nhân, nên gốc chiếm ưu thế và $T(n) = \Theta(n)$. Tổng của mọi mức nhỏ hơn $4n$ cộng với các lá, và có $3^k = n^{\log_4 3}$ lá, ít hơn $n$.
:::

::: solution exr:dac-exponents
1. $z + 2z^2 = 1$ cho $z = \frac12$ và $p = 1$. Tích phân là $\ln x$, nên $T(x) = \Theta(x \log x)$.
2. $4z + z^2 = 1$ cho $z = \sqrt5 - 2 \approx 0.236$ và $p = -\log_2(\sqrt5 - 2) \approx 2.083$. Vì $p > 1$, tích phân bị chặn, và $T(x) = \Theta(x^p)$.
3. $2z + 8z^2 = 1$ cho $z = \frac14$ và $p = 2$. Tích phân là $\ln x$, nên $T(x) = \Theta(x^2 \log x)$.
:::

::: solution exr:dac-karatsuba-hand
Với $x_1 = 12$, $x_0 = 34$, $y_1 = 56$ và $y_0 = 78$: $z_2 = 672$, $z_0 = 2652$ và $z_1 = 46 \cdot 134 = 6164$. Số hạng giữa là $6164 - 2652 - 672 = 2840$, và $672 \cdot 10^4 + 2840 \cdot 10^2 + 2652 = 7006652 = 1234 \cdot 5678$.
:::

::: solution exr:dac-transform-4
Theo định nghĩa, $y_k = 2 - i^k + i^{3k}$, và điều này cho $(2, 2 - 2i, 2, 2 + 2i)$. Qua các nửa: phần chẵn $(2, 0)$ có biến đổi $e = (2, 2)$ với căn $-1$, và phần lẻ $(-1, 1)$ có $d = (0, -2)$. Khi đó $y_0 = e_0 + d_0 = 2$, $y_2 = e_0 - d_0 = 2$, $y_1 = e_1 + i d_1 = 2 - 2i$ và $y_3 = e_1 - i d_1 = 2 + 2i$.
:::

::: solution exr:dac-count-run
Bốn phép trộn các cặp đếm được 1, 1, 1 và 1. Phép trộn $3, 6$ với $1, 8$ đếm được 2, và phép trộn $2, 5$ với $4, 7$ đếm được 1. Phép trộn cuối của $1, 3, 6, 8$ với $2, 4, 5, 7$ đếm được $3 + 2 + 2 + 1 = 8$. Tổng là 15, và đếm qua cả 28 cặp cũng cho 15.
:::

::: solution exr:dac-n-log-n
Ở đây $p = 1$ và $\int_1^x u \ln u / u^2 \, du = \frac12 (\ln x)^2$, nên $T(x) = \Theta(x \log^2 x)$. Trong cây, mức $j < k$ có $2^j$ nút có kích thước $n/2^j$ và tổng $n \ln(n/2^j) = n (k - j) \ln 2$. Lấy tổng theo $j = 0, \dots, k - 1$, ta được $n \ln 2 \cdot k(k+1)/2$, và các lá thêm $\Theta(n)$. Vậy $T(n) = \Theta(n \log^2 n)$.
:::

::: solution exr:dac-closest-line
Cho $x_i < x_l < x_j$. Khi đó $x_j - x_i > x_l - x_i$, nên một cặp không láng giềng không bao giờ là cặp gần nhất duy nhất. Sắp xếp trong $O(n \log n)$ bước và kiểm tra $n - 1$ cặp láng giềng. Trong dải, các điểm của $P_L$ nằm trong $(x_m - \delta, x_m]$, một khoảng nửa mở có độ dài $\delta$. Hai điểm trong đó cách nhau ít hơn $\delta$, nên có nhiều nhất một điểm của $P_L$ ở đó, và điều tương tự đúng với $P_R$. Vậy dải chứa nhiều nhất hai điểm.
:::

::: solution exr:dac-inverse-4
$a_j = \frac14 \cdot 4 \cdot i^{-j} = i^{-j}$, nên $a = (1, -i, -1, i)$. Kiểm tra: $y_k = \sum_j i^{j(k-1)}$, bằng 4 với $k = 1$ và bằng 0 trong các trường hợp còn lại.
:::

::: solution exr:dac-product-values
Tại $0, 1, -1, 2, -2, 3, -3$, các giá trị của $A$ là $1, 2, 0, 9, -7, 28, -26$, và các giá trị của $B$ là $-1, 0, -2, 7, -9, 26, -28$. Các tích là $-1, 0, 0, 63, 63, 728, 728$, và đây là các giá trị của $x^6 - 1$. Theo @prop:dac-interpolation với 7 điểm, có đúng một đa thức bậc nhỏ hơn 7 có các giá trị này.
:::

::: solution exr:dac-akra-power
Với $c \ne p$, $J_i(x) = \int_{b_i x}^x u^{c-p-1} \, du = x^{c-p} (1 - b_i^{c-p})/(c - p)$. Vậy $E(x) = x^p \sum_i a_i b_i^p J_i(x) = x^c \sum_i a_i (b_i^p - b_i^c)/(c - p)$, tức là $d x^c$ với $d = (1 - \sum_i a_i b_i^c)/(c - p)$. Vì $\varphi$ giảm, $\varphi(c) < 1$ khi $c > p$ và $\varphi(c) > 1$ khi $c < p$. Vậy tử số và mẫu số cùng dấu, và $d > 0$. Với $c = p$, $J_i(x) = \ln(1/b_i)$ và $d = \sum_i a_i b_i^p \ln(1/b_i) > 0$. Bây giờ $d_1 = d_2 = d$ đúng với mọi $x > x_0$, và phép quy nạp của chứng minh dùng được với $C \ge 1/d$ và $c \le 1/d$.
:::

::: solution exr:dac-seven-points
1. Gọi $\delta^*$ là giá trị của $\delta$ sau dòng 4. Nếu $s_j$ đứng sau $s_i$ hơn bảy vị trí, thì $y(s_j) \ge y(s_i) + \delta^*$ theo @prop:dac-strip. Vậy $|s_i - s_j| \ge \delta^*$, và cặp này không thể làm $\delta$ giảm xuống dưới $\delta^*$. Khi đó chứng minh của @thm:dac-closest-pair vẫn đúng.
2. Nếu mọi điểm có $x = x_m$, phép tách theo giá trị đặt tất cả chúng vào một phần, và lời gọi không bao giờ kết thúc. Phép tách theo vị trí luôn cho các phần có kích thước $\lfloor n/2 \rfloor$ và $\lceil n/2 \rceil$. Chứng minh chỉ cần $x \le x_m$ trong $P_L$ và $x \ge x_m$ trong $P_R$, và điều này đúng với phép tách theo vị trí.
:::

::: solution exr:dac-toom-3
Cho $c = c_0 + c_1 t + \dots + c_4 t^4$, với các tích $P_0 = c(0)$, $P_1 = c(1)$, $P_{-1} = c(-1)$, $P_2 = c(2)$ và $P_\infty = a_2 b_2 = c_4$. Khi đó $c_0 = P_0$ và $c_2 = (P_1 + P_{-1})/2 - c_0 - c_4$. Đặt $S = (P_1 - P_{-1})/2 = c_1 + c_3$ và $R = P_2 - c_0 - 4c_2 - 16c_4 = 2c_1 + 8c_3$. Khi đó $c_3 = (R - 2S)/6$ và $c_1 = S - c_3$, và mọi phép chia này đều chia hết. Các giá trị $a(1)$, $a(-1)$ và $a(2)$ có $n/3 + O(1)$ chữ số, nên $T(n) = 5T(n/3 + O(1)) + O(n)$. Số mũ là $p = \log_3 5 > 1$, và $T(n) = \Theta(n^{\log_3 5})$.
:::

::: solution exr:dac-padding
1. $N$ là lũy thừa nhỏ nhất của 2 với $N \ge 2n - 1$, nên $N/2 < 2n - 1$ và $N < 4n$. Ba phép biến đổi cần $O(N \log N) = O(n \log n)$ phép toán.
2. $A(x) = A_0(x^3) + x A_1(x^3) + x^2 A_2(x^3)$, trong đó $A_r$ có các hệ số với chỉ số đồng dư $r$ theo môđun 3. Bây giờ $\omega^3$ là một căn nguyên thủy bậc $(n/3)$ của đơn vị, và $y_k = A_0(\omega^{3k}) + \omega^k A_1(\omega^{3k}) + \omega^{2k} A_2(\omega^{3k})$. Ba giá trị lặp lại với chu kỳ $n/3$ theo $k$, nên chúng đến từ ba phép biến đổi độ dài $n/3$. Vậy $T(n) = 3T(n/3) + O(n) = O(n \log n)$.
3. Các giá trị $A(e^{2\pi i k/N})$ tại các căn bậc $N$ của đơn vị, không phải các giá trị tại các căn bậc $n$.
:::

::: solution exr:dac-real-transform
$y_{n-k} = \sum_j a_j \omega^{-jk} = \overline{\sum_j a_j \omega^{jk}} = \overline{y_k}$, vì các $a_j$ là số thực và $\overline{\omega} = \omega^{-1}$. Gọi $A_k$ và $B_k$ là các biến đổi của $a$ và $b$, nên $Y_k = A_k + i B_k$. Khi đó $\overline{Y_{n-k}} = \overline{A_{n-k}} - i \overline{B_{n-k}} = A_k - i B_k$, với chỉ số $n - k$ lấy theo môđun $n$. Vậy $A_k = (Y_k + \overline{Y_{n-k}})/2$ và $B_k = (Y_k - \overline{Y_{n-k}})/(2i)$.
:::

::: solution exr:dac-akra-sum
Với một số nguyên $j \ge 1$ và $j \le u \le j + 1$, tăng trưởng đa thức với $b = \frac12$ cho $g(u) = \Theta(g(j))$ với $j$ lớn, và $u^{-p-1} = \Theta(j^{-p-1})$. Vậy $\int_j^{j+1} g(u) u^{-p-1} \, du = \Theta(g(j) j^{-p-1})$. Lấy tổng theo $j$: tổng và tích phân chênh nhau một hằng số đến từ các số hạng đầu và $O(g(x) x^{-p-1})$ đến từ các số hạng cuối. Cả hai đều là $O(1 + \int_{x/2}^x g(u) u^{-p-1} \, du)$, nên hai dạng có cùng bậc. Với $T(x) = T(x/2) + T(x/3) + x^2$, $\varphi(0) = 2$ và $\varphi(1) = \frac56$, nên $0 < p < 1$, và $p \approx 0.788$. Cả $\int_1^x u^{1-p} \, du$ và $\sum_{u < x} u^{1-p}$ đều là $\Theta(x^{2-p})$, nên $T(x) = \Theta(x^2)$.
:::

::: solution exr:dac-gauss-split
Với $\omega^n = 1$, $\omega^{jk} = \omega^{j_1 k_2} \omega_1^{j_1 k_1} \omega_2^{j_2 k_2}$, trong đó $\omega_1 = \omega^{r_2}$ và $\omega_2 = \omega^{r_1}$ là các căn nguyên thủy có cấp $r_1$ và $r_2$. Vậy
$$
y_{k_2 + r_2 k_1} = \sum_{j_1 < r_1} \omega_1^{j_1 k_1} \Bigl( \omega^{j_1 k_2} \sum_{j_2 < r_2} a_{j_1 + r_1 j_2} \omega_2^{j_2 k_2} \Bigr) .
$$
Các tổng bên trong là $r_1$ phép biến đổi độ dài $r_2$, các thừa số $\omega^{j_1 k_2}$ là $n$ tích, và các tổng bên ngoài là $r_2$ phép biến đổi độ dài $r_1$. Theo các định nghĩa, điều này cần $r_1 r_2^2 + n + r_2 r_1^2 = n(r_1 + r_2 + 1)$ phép nhân. Với $n = 12 = 3 \cdot 4$, số đó là 96, so với 144.
:::

::: solution exr:dac-binary-carry
$(x_0 + x_1)(y_0 + y_1) = \alpha\beta 2^{2h} + (\alpha v + \beta u) 2^h + uv$, trong đó $y_0 + y_1 = \beta 2^h + v$. Tích $uv$ là một tích của các số $h$ bit. Các số hạng $\alpha v$ và $\beta u$ bằng 0 hoặc là một bản sao, và các phép dịch và các phép cộng cần $O(h)$ phép toán bit. Số hạng giữa $z_1 - z_0 - z_2 = x_0 y_1 + x_1 y_0$ không âm, nên các phép trừ vẫn nằm trong các số tự nhiên. Vậy $T(n) = 3T(n/2) + O(n)$ phép toán bit với $n = 2^k$, và $T(n) = O(n^{\log_2 3})$ theo @thm:master-theorem. Các $n$ khác được thêm số không cho tới lũy thừa tiếp theo của 2.
:::

::: solution exr:dac-crossover
Trên một lõi của một máy chủ dùng chung, với $s = 32$, phương pháp ở trường thắng tại 128 chữ số và phương pháp Karatsuba thắng từ 256 chữ số. Nó cần khoảng 76 micrô giây so với khoảng 110 tại $n = 256$, và 12 đến 14 mili giây so với 24 đến 26 tại $n = 4096$. Với $s = 1$, phương pháp Karatsuba vẫn chậm hơn khoảng 4 lần tại $n = 4096$. Tỉ số giảm từ khoảng 7 tại $n = 512$ xuống 3.8 tại $n = 4096$, nên theo xu hướng này $s = 1$ chỉ thắng khi vượt quá khoảng $10^5$ chữ số. Mỗi lời gọi cấp phát các slice và thực hiện các phép cộng, và với $s = 1$, phần lớn trong $3^k$ lời gọi làm việc trên một hoặc hai chữ số, nơi chi phí phụ này lớn hơn nhiều so với một tích. Các số liệu khác nhau giữa các máy.
:::
