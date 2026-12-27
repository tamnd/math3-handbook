---
title: "Lời giải"
source: content/C9-cryptography/10-learning-with-errors/solutions.md
source_hash: "e0ce4193"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:latw-opening
1. Có, vì $3 \cdot 5 = 15 \equiv 4 \pmod{11}$. Các phương trình $a + 3b = 5$ và $3a - 2b = 4$ cho $(5, 4) = 2(1, 3) + (3, -2)$.
2. Có. Định thức của chúng là $4 \cdot 3 - 1 \cdot 1 = 11 = \det L$, nên theo @pit:latw-not-basis chúng tạo thành một cơ sở.
3. $\mathbb{Z}^n$ là đối ngẫu của chính nó, vì $D = I$. Đối ngẫu của $2\mathbb{Z}^n$ là $\frac12 \mathbb{Z}^n$.
:::

::: answer chk:latw-minkowski
1. Điểm $(2, 0)$ có độ dài $2$. Một điểm $a(2, 0) + b(1, 3)$ với $b \ne 0$ có tọa độ thứ hai là $3b$, nên độ dài của nó ít nhất là $3$, và các điểm $(1, 3)$ và $(-1, 3)$ có độ dài $\sqrt{10}$. Mọi điểm với $\lvert b \rvert \ge 2$ có độ dài ít nhất là $6$. Vậy $\lambda_1 = 2$ và $\lambda_2 = \sqrt{10}$.
2. Không. Dàn đó có $\det L = \frac{\sqrt 3}{2}$ và $\lambda_1 = 1$, còn cận là $2\sqrt{\det L/\pi} = 1.0501$, nên tỉ số là $0.9523$. Trong trường hợp tổng quát, lấy một cơ sở với $\lvert b_1 \rvert = \lambda_1$, $\lvert b_1 \rvert \le \lvert b_2 \rvert$ và $\lvert \mu_{21} \rvert \le \frac12$, như phương pháp của Lagrange và Gauss cho. Khi đó $\lvert b_2^* \rvert^2 = \lvert b_2 \rvert^2 - \mu_{21}^2 \lvert b_1 \rvert^2 \ge \frac34 \lambda_1^2$, nên $\det L \ge \frac{\sqrt 3}{2} \lambda_1^2$. Điều này cho $\lambda_1^2 \le \frac{2}{\sqrt 3} \det L$, và $\frac{2}{\sqrt 3} = 1.155 < \frac4\pi = 1.273$.
3. Để điểm gần nhất là duy nhất. Hai điểm của $L$ cách $t$ không quá $d$ thì cách nhau không quá $2d < \lambda_1(L)$, nên chúng trùng nhau.
:::

::: answer chk:latw-lll
1. $b_1^* = (2, 0)$, $\mu_{21} = \frac24 = \frac12$ và $b_2^* = (1, 3) - \frac12 (2, 0) = (0, 3)$. Tích các độ dài là $2 \cdot 3 = 6 = \lvert 2 \cdot 3 - 0 \cdot 1 \rvert$.
2. Cơ sở thứ nhất là rút gọn LLL: $\mu_{21} = 0$ và $1 \ge \frac34 \cdot 1$. Cơ sở thứ hai thì không, vì $\mu_{21} = 1 > \frac12$ vi phạm điều kiện kích thước.
3. Ở đây $b_i^* = b_i$. Bước $i = 2$ làm tròn $-0.7$ thành $c_2 = -1$, và bước $i = 1$ làm tròn $2.4$ thành $c_1 = 2$. Kết quả là $(2, -1)$.
:::

::: answer chk:latw-sis
1. $z = (1, 0, 1)$, vì $2 + 5 = 7 \equiv 0$. Một nghiệm khác là $(1, 1, -1)$, vì $2 + 3 - 5 = 0$.
2. Với $\beta \ge q$, vectơ $(q, 0, \ldots, 0)$ là một nghiệm với mọi $A$, và nghiệm đó không cho biết gì về $A$.
3. $\Lambda_q^{\perp}(I) = \{ z : z \equiv 0 \pmod q \} = q\mathbb{Z}^n$, với định thức $q^n$.
:::

::: answer chk:latw-lwe
1. $\langle (4, 9), (3, 3) \rangle = 39 \equiv 6$, nên $b = 6 + 1 = 7$.
2. Lợi thế $\varepsilon$ của $\mathcal{D}$ là một trung bình trên một bí mật phân phối đều. Khi có phép dịch, các lô mẫu ứng với phỏng đoán đúng có bí mật phân phối đều $s + t$, nên $\mathcal{D}$ thể hiện được lợi thế của nó trên các lô này. Khi không có phép dịch, $\mathcal{D}$ sẽ chỉ thấy một bí mật cố định $s$, và đó có thể là một bí mật mà trên đó $\mathcal{D}$ thất bại.
3. Viết $y = sA + qk$ với các vectơ nguyên $s$ và $k$. Khi đó $\langle y, z \rangle = s A z^{T} + q \langle k, z \rangle \equiv 0 \pmod q$, vì $Az^{T} \equiv 0$.
:::

::: answer chk:latw-regev
1. $u = (20, 7)$ và $v = 2 + 14 = 16$. Khi đó $\langle s, u \rangle = 100 + 77 = 177 \equiv 3$, và $c = 13$. Vì $13 \ge \frac{29}{4}$, kết quả là $1$.
2. Khi đó $u = Ax^{T}$ nhận không quá $2^m < q^n$ giá trị, nên $u$ còn xa mới có phân phối đều, và cận của bổ đề băm phần dư lớn hơn $\frac12$. Bước chuyển từ $H_\mu^1$ sang $H^2$ thất bại. Thật ra khi đó lược đồ không an toàn về nguyên tắc: $u$ thường xác định $x$, và một phép tìm trên $2^m$ vectơ $x$ tìm ra $x$, rồi tìm ra $\mu$ từ $v - \langle b, x \rangle$.
3. Giá trị $\frac{q-1}{2}$ nằm xa $0$ nhất có thể theo môđun $q$, nên cả hai câu trả lời đều có một khoảng dư vào khoảng $\frac q4$ cho nhiễu. Nếu bit được mã hóa thành $1$, nhiễu sẽ phải bằng $0$, và khi đó $b$ cho ra $s$ bằng phép khử.
:::

::: answer chk:latw-gaussian
1. Theo @eq:latw-poisson với $L = L^* = \mathbb{Z}$ và $s = 1$, hai vế là cùng một tổng, nên $\rho_1(\mathbb{Z}) = 1 + \rho_1(\mathbb{Z} \setminus \{0\}) = 1 + 0.0864348 = 1.0864348$. Vậy $D_{\mathbb{Z}, 1}(0) = 1/1.0864348 = 0.920442$.
2. $(2\mathbb{Z})^* = \frac12 \mathbb{Z}$, và $\rho_{1/s}(\frac k2) = e^{-\pi s^2 k^2/4} = \rho_{2/s}(k)$. Vậy $\rho_{1/s}((2\mathbb{Z})^* \setminus \{0\}) \le \varepsilon$ đúng khi và chỉ khi $\rho_{1/(s/2)}(\mathbb{Z} \setminus \{0\}) \le \varepsilon$, tức là khi $s/2 \ge \eta_\varepsilon(\mathbb{Z})$.
3. Lấy $L' = \mathbb{Z}$ và $L = 2\mathbb{Z}$. Cận $\varepsilon/(1 - \varepsilon) \le 0.01$ có nghĩa là $\varepsilon \le \frac{1}{101}$. Tính số cho $\eta_{1/101}(\mathbb{Z}) = 1.29987$, nên mọi $s \ge 2 \cdot 1.29987 = 2.59975$ đều dùng được.
:::

::: answer chk:latw-worst-case
1. $\alpha q = 65537/1024 = 64.001 > 32 = 2\sqrt{256}$. Mỗi bước chia độ rộng cho $\alpha q/\sqrt n = 4.0001$.
2. Điểm đó cách $x_{i+1}$ không quá $d/q^i$, và $d/q^i \le d < \lambda_1(L^*)/2$. Vậy đó là điểm duy nhất nằm trong khoảng cách này, như trong lời giải của câu hỏi thứ ba của @chk:latw-minkowski.
3. Bước 6, theo @prop:latw-quantum-step. Bước này chạy thuật toán BDD trên một chồng chập của các đầu vào, rồi áp dụng phép biến đổi Fourier lượng tử, và chưa có phương pháp nào đã biết cho phép một máy tính cổ điển làm việc đó một cách hiệu quả.
:::

::: answer chk:latw-link-n8
1. $(2\mathbb{Z})^* = \frac12 \mathbb{Z}$ và $\det 2\mathbb{Z} = 2$, nên $\rho_1(2\mathbb{Z}) = \frac12 \sum_{w \in \frac12 \mathbb{Z}} \rho_1(w) = \frac12 \sum_{k} e^{-\pi k^2/4}$. Cả hai vế đều bằng $1.0000070$.
2. Chứng minh chặn $\lvert \sum_w \hat f(w) e^{2\pi i \langle w, x \rangle} \rvert$ bởi $\sum_w \hat f(w)$, và điều này cần $\hat f(w) \ge 0$ với mọi $w$. Biến đổi Fourier của hàm Gauss là một hàm Gauss dương. Với một $f$ tổng quát, biến đổi Fourier có thể âm, và khi đó một lớp kề có thể mang khối lượng lớn hơn $L$.
3. Theo @eq:latw-poisson, $\sum_{w \in L^*} \rho_{1/3}(w) = \frac{\det L}{s^2} \rho_3(L) = \frac{11}{9} \cdot 1.087733 = 1.329451$.
:::

::: answer chk:latw-link-t2
1. $\operatorname{covol}(\Lambda) = \lvert \det B \rvert = 11$. Định thức của một ma trận bằng định thức của ma trận chuyển vị của nó, và các cột của $B^{\mathsf T}$ là các hàng của $B$.
2. Điểm $(2, -3)$ nằm trong $L_{13}$, vì $5 \cdot 2 = 10 \equiv -3 \pmod{13}$. Bình phương độ dài của nó là $13 = \det L_{13}$, và theo lập luận của mục, không có điểm khác không nào ngắn hơn, vì bình phương độ dài là một bội dương của $13$. Vậy $13 = 2^2 + 3^2$. Điểm $(3, 2)$ là cùng vectơ đó quay đi một góc vuông.
3. Với $\delta = \frac34$, ta chỉ biết $\lvert b_1 \rvert^2 \le 2\lambda_1(L_p)^2 = 2p$. Bình phương độ dài là một bội của $p$, nên nó có thể bằng $p$ hoặc $2p$, và giá trị $2p$ không bị loại trừ.
:::

## Bài tập

::: solution exr:latw-two-bases
Cả hai cặp đều nằm trong $L$: $14 \equiv 69 = 3 \cdot 23$, $23 \equiv 111 = 3 \cdot 37$, $1 \equiv 12 = 3 \cdot 4$ và $3 = 3 \cdot 1$, tất cả theo môđun $11$. Các định thức là $23 \cdot 23 - 14 \cdot 37 = 11$ và $4 \cdot 3 - 1 \cdot 1 = 11$. Theo @pit:latw-not-basis, hai vectơ độc lập của $L$ có định thức $\pm \det L = \pm 11$ tạo thành một cơ sở. Vậy cả hai cặp đều là cơ sở.

Viết $(23, 14) = a(4, 1) + b(1, 3)$. Khi đó $4a + b = 23$ và $a + 3b = 14$, nên $a = 5$ và $b = 3$. Tương tự, $(37, 23) = 8(4, 1) + 5(1, 3)$. Vậy
$$ U = \begin{pmatrix} 5 & 3 \\ 8 & 5 \end{pmatrix}, \qquad \det U = 25 - 24 = 1 . $$
:::

::: solution exr:latw-dual
1. $\det B = -11$ và
$$ D = (B^{-1})^{\mathsf T} = \frac{1}{11} \begin{pmatrix} 2 & 3 \\ 3 & -1 \end{pmatrix} . $$
Các hàng $(2, 3)$ và $(3, -1)$ thỏa mãn $2 + 9 = 11 \equiv 0$ và $3 - 3 = 0$.

2. Cho $J(x, y) = (-y, x)$ là phép quay một góc vuông. Khi đó $J(1, 3) = (-3, 1)$ và $J(3, -2) = (2, 3)$. Chia cho $11$, ta được $-d_2$ và $d_1$, trong đó $d_1$ và $d_2$ là các hàng của $D$. Đổi dấu không làm thay đổi một cơ sở, nên hai vectơ này tạo thành một cơ sở của $L^*$.

3. Cho $b_1 = (x_1, y_1)$ và $b_2 = (x_2, y_2)$ là một cơ sở của $L$, và $\Delta = x_1 y_2 - y_1 x_2 = \det B$. Khi đó $\langle J b_1, b_1 \rangle = \langle J b_2, b_2 \rangle = 0$, $\langle J b_1, b_2 \rangle = -y_1 x_2 + x_1 y_2 = \Delta$ và $\langle J b_2, b_1 \rangle = -\Delta$. Vậy các vectơ $-J b_2/\Delta$ và $J b_1/\Delta$ thỏa mãn $\langle d_i, b_j \rangle = 1$ khi $i = j$ và bằng $0$ trong trường hợp còn lại. Chúng là các hàng của $D$, nên chúng tạo thành một cơ sở của $L^*$. Dàn $J L/\Delta$ có cơ sở $J b_1/\Delta$, $J b_2/\Delta$, tức là cùng các vectơ đó, chỉ khác thứ tự và dấu. Vì $L = -L$, chia cho $\Delta$ hay chia cho $\lvert \Delta \rvert = \det L$ cho cùng một dàn.
:::

::: solution exr:latw-regev-decrypt
Các cột của $A$ là $a_1 = (3, 14)$, $a_2 = (20, 7)$, $a_3 = (9, 25)$, $a_4 = (16, 2)$, và $b = (25, 2, 1, 16)$.

Với $((23, 21), 12)$: $\langle s, u \rangle = 115 + 231 = 346 \equiv 27$, nên $c = 12 - 27 = -15 \equiv 14$. Vì $14 \ge \frac{29}{4}$, bit là $1$. Ở đây $u = a_1 + a_2$, nên $x = (1, 1, 0, 0)$, và $v = b_1 + b_2 + 14 = 41 \equiv 12$ khớp. Nhiễu là $E = e_1 + e_2 = 1 - 1 = 0$, và quả thật $c = 14 = 0 + \frac{29-1}{2}$.

Với $((25, 27), 17)$: $\langle s, u \rangle = 125 + 297 = 422 \equiv 16$, nên $c = 1$ và bit là $0$. Ở đây $u = a_3 + a_4$, nên $x = (0, 0, 1, 1)$, và $v = b_3 + b_4 = 17$ khớp. Nhiễu là $E = e_3 + e_4 = 0 + 1 = 1 = c$.
:::

::: solution exr:latw-no-errors
1. Các phương trình là $5 s_1 + s_2 \equiv 7$ và $2 s_1 + 8 s_2 \equiv 3$. Phương trình thứ nhất cho $s_2 \equiv 7 - 5 s_1$. Khi đó $2 s_1 + 56 - 40 s_1 \equiv 3$, tức là $6 s_1 + 1 \equiv 3$, nên $6 s_1 \equiv 2$. Vì $6 \cdot 2 = 12 \equiv 1$, ta có $s_1 \equiv 4$ và $s_2 \equiv 7 - 20 \equiv 9$. Vậy $s = (4, 9)$.

2. Cùng các bước đó cho $6 s_1 + 48 \equiv 4$, nên $6 s_1 \equiv 0$, $s_1 = 0$ và $s_2 = 6$. Đáp số $(0, 6)$ lệch đi $(0, 6) - (4, 9) \equiv (7, 8)$.

Lý do nằm ở ma trận nghịch đảo. Gọi $A_0$ là ma trận của hai cột. Phép khử tính $b A_0^{-1}$, và
$$ A_0 = \begin{pmatrix} 5 & 2 \\ 1 & 8 \end{pmatrix}, \qquad A_0^{-1} \equiv \begin{pmatrix} 6 & 4 \\ 2 & 1 \end{pmatrix} \pmod{11} . $$
Các lỗi $e = (-1, 1)$ cộng thêm $e A_0^{-1} \equiv (-4, -3) \equiv (7, 8)$ vào $s$. Các phần tử của $A_0^{-1}$ là các số dư tùy ý, nên một lỗi có độ lớn $1$ cũng dịch đáp số đi những số dư tùy ý.
:::

::: solution exr:latw-shortest
Đặt $t = (\det L)^{1/n}$ và, với $\varepsilon > 0$, cho $C_\varepsilon$ là hình lập phương $\lvert x_i \rvert \le (1 + \varepsilon) t$. Hình này lồi và đối xứng, và thể tích của nó là $(1 + \varepsilon)^n 2^n \det L > 2^n \det L$. Theo định lý Minkowski, $C_\varepsilon$ chứa một điểm khác không $v_\varepsilon$ của $L$.

Bất đẳng thức chặt trong định lý là lý do cần đến $\varepsilon$. Mọi điểm $v_\varepsilon$ với $\varepsilon \le 1$ nằm trong $C_1$, và $C_1$ chỉ chứa hữu hạn điểm của $L$ (@sec:latw-minkowski). Vậy có một điểm khác không $v$ bằng $v_\varepsilon$ với những $\varepsilon$ nhỏ tùy ý. Khi đó $\lvert v_i \rvert \le (1 + \varepsilon) t$ với tất cả các $\varepsilon$ này, nên $\lvert v_i \rvert \le t$ với mọi $i$. Do đó $\lvert v \rvert \le \sqrt n\, t = \sqrt n\, (\det L)^{1/n}$.
:::

::: solution exr:latw-regev-correct
Theo @eq:latw-regev-dec, $c \equiv E + \mu \frac{q-1}{2} \pmod q$. Chú ý rằng $\lvert E \rvert < \frac q4 - \frac12 < \frac{q-1}{2}$.

Trường hợp $\mu = 0$. Khi đó $c \equiv E$, và $E$ nằm trong miền giá trị của $c$, nên $c = E$ và $\lvert c \rvert < \frac q4$. Kết quả là $0$.

Trường hợp $\mu = 1$ và $E < 0$. Khi đó $E + \frac{q-1}{2}$ nằm trong miền giá trị, nên $c = \frac{q-1}{2} - \lvert E \rvert > \frac{q-1}{2} - \frac q4 + \frac12 = \frac q4$. Kết quả là $1$.

Trường hợp $\mu = 1$ và $E \ge 0$. Với $E = 0$, $c = \frac{q-1}{2} \ge \frac q4$, vì $q \ge 2$. Với $E \ge 1$, số $E + \frac{q-1}{2}$ nằm trên miền giá trị, nên $c = E + \frac{q-1}{2} - q = E - \frac{q+1}{2}$, và $\lvert c \rvert = \frac{q+1}{2} - E > \frac{q+1}{2} - \frac q4 = \frac q4 + \frac12$. Kết quả là $1$.

Nếu mọi lỗi nằm trong $\{-1, 0, 1\}$ thì $\lvert E \rvert \le m$, và $m < \frac q4 - \frac12$ cho điều kiện cần tìm.

Với $q = 521$ và $E = -130$, trường hợp $E < 0$ cho $c = 260 - 130 = 130$, và $130 < 130.25 = \frac q4$, nên kết quả là $0$. Chứng minh không áp dụng được vì $\lvert E \rvert = 130 > 129.75 = \frac q4 - \frac12$. Trường hợp âm là trường hợp sát nút: ở đó khoảng dư là $\frac{q-1}{2} - \frac q4 = \frac q4 - \frac12$.
:::

::: solution exr:latw-ajtai-hash
(a) $m > n \log_2 q$ có nghĩa là $2^m > q^n$. Khi đó một ánh xạ từ một tập có $2^m$ phần tử vào một tập có $q^n$ phần tử không thể là đơn ánh.

(b) Đặt $z = x - x'$. Các phần tử của $z$ nằm trong $\{-1, 0, 1\}$, $z$ khác không, và $Az = Ax - Ax' \equiv 0$. Độ dài của $z$ không vượt quá $\sqrt m$, nên $z$ là một nghiệm của $\mathrm{SIS}_{n, q, \sqrt m, m}$.

(c) Đặt $x_i = 1$ tại những chỗ $z_i = 1$ và $x'_i = 1$ tại những chỗ $z_i = -1$, và mọi phần tử khác bằng $0$. Khi đó $x, x' \in \{0, 1\}^m$, $x - x' = z \ne 0$, và $f_A(x) - f_A(x') = Az \equiv 0$.

Với $A = (1, 2, 4, 7)$ và $q = 11$, mười sáu tổng tập con theo môđun $11$ là $0, 1, 2, 4, 7, 3, 5, 8, 6, 9, 0, 7, 10, 1, 2, 3$, ứng với các tập con $\emptyset$, $\{1\}$, $\{2\}$, $\{4\}$, $\{7\}$, $\{1, 2\}$, $\{1, 4\}$, $\{1, 7\}$, $\{2, 4\}$, $\{2, 7\}$, $\{4, 7\}$, $\{1, 2, 4\}$, $\{1, 2, 7\}$, $\{1, 4, 7\}$, $\{2, 4, 7\}$, $\{1, 2, 4, 7\}$. Ngoài hai cặp của @ex:latw-sis, còn ba cặp nữa va chạm: $\{1\}$ và $\{1, 4, 7\}$ tại $1$, $\{2\}$ và $\{2, 4, 7\}$ tại $2$, và $\{1, 2\}$ và $\{1, 2, 4, 7\}$ tại $3$. Chẳng hạn $x = (1, 0, 0, 0)$ và $x' = (1, 0, 1, 1)$. Mỗi cặp trong ba cặp này lại cho hiệu $\pm(0, 0, 1, 1)$.
:::

::: solution exr:latw-transference
Theo @cor:latw-shortest, $\lambda_1(L) \le \sqrt n\, (\det L)^{1/n}$. Dàn đối ngẫu $L^*$ là một dàn hạng đầy đủ với $\det L^* = 1/\det L$ (@sec:latw-opening), nên cũng có $\lambda_1(L^*) \le \sqrt n\, (\det L)^{-1/n}$. Nhân hai cận với nhau.

Với dàn xuyên suốt, $\lambda_1(L) = \sqrt{10}$ và $\lambda_1(L^*) = \sqrt{10}/11$ (@ex:latw-dual), nên tích là $\frac{10}{11} = 0.909$, so với cận $n = 2$.
:::

::: solution exr:latw-primal
(a) Ánh xạ $s \mapsto sA \bmod q$ từ $\mathbb{Z}_q^n$ vào $\mathbb{Z}_q^m$ là tuyến tính, và là đơn ánh vì $A$ có hạng $n$ trên trường $\mathbb{Z}_q$. Vậy $\Lambda_q(A)/q\mathbb{Z}^m$, chính là ảnh của ánh xạ này, có $q^n$ phần tử. Nhóm $\mathbb{Z}^m/q\mathbb{Z}^m$ có $q^m$ phần tử, nên $\Lambda_q(A)$ có chỉ số $q^{m-n}$ trong $\mathbb{Z}^m$. Theo @prop:fab-index-det, chỉ số này là $\det \Lambda_q(A)$.

(b) Cho $z \in \Lambda_q^{\perp}(A)$ và $y = sA + qk \in \Lambda_q(A)$. Khi đó $\langle y, z \rangle = s A z^{T} + q\langle k, z \rangle \equiv 0 \pmod q$, nên $\langle y, z/q \rangle$ là một số nguyên, và $\frac1q \Lambda_q^{\perp}(A) \subseteq \Lambda_q(A)^*$. Ngược lại, cho $w \in \Lambda_q(A)^*$. Vì $q e_i \in \Lambda_q(A)$, mỗi $q w_i$ là một số nguyên, nên $z = qw \in \mathbb{Z}^m$. Với mỗi hàng $a$ của $A$, $\langle a, z \rangle = q \langle a, w \rangle \equiv 0 \pmod q$, nên $Az^{T} \equiv 0$ và $z \in \Lambda_q^{\perp}(A)$.

(c) $b - e \equiv sA \pmod q$, nên $y = b - e$ nằm trong $\Lambda_q(A)$, và $\operatorname{dist}(b, \Lambda_q(A)) \le \lvert b - y \rvert = \lvert e \rvert$. Nếu $\lvert e \rvert < \lambda_1/2$ thì $b$ thỏa mãn lời hứa của $\mathrm{BDD}$ với $d = \lvert e \rvert$, và điểm gần nhất là duy nhất (@sec:latw-minkowski), nên điểm đó là $y$. Chọn $n$ cột của $A$ độc lập theo môđun $q$. Các phần tử tương ứng của $y \equiv sA$ tạo thành một hệ phương trình với ma trận khả nghịch, và phép khử theo môđun số nguyên tố $q$ cho ra $s$.
:::

::: solution exr:latw-regev-numbers
1. Nhiễu thỏa mãn $\lvert E \rvert \le m = 20 < \frac{97}{4} - \frac12 = 23.75$, nên theo @prop:latw-regev-correct mọi lần giải mã đều đúng. Cận là $\delta = \frac12 \sqrt{97^5/2^{20}} = 45.25$. Mọi khoảng cách biến phân toàn phần đều không vượt quá $1$, nên cận này không nói được gì.

2. Ta cần $\frac12 \sqrt{97^5/2^m} \le 2^{-20}$, tức là $m \ge 38 + 5 \log_2 97 = 38 + 32.9996 = 70.9996$. Vậy $m = 71$, với $\delta = 9.5353 \cdot 10^{-7} < 2^{-20} = 9.5367 \cdot 10^{-7}$. Bảo đảm giải mã đúng cần $m \le 23$. Chỉ riêng $\delta < 1$ đã cần $m > 5 \log_2 97 - 2 = 31.0$. Vậy không có $m$ nào cho được cả hai.

3. $\log_2 n = 8$, nên $\alpha = 1/(16 \cdot 64) = 1/1024$ và $\alpha q = 64.001$, lớn hơn $2\sqrt n = 32$. Tiếp theo, $(n + 1) \log_2 q = 257 \cdot 16.00002 = 4112.006$, nên $m$ nhỏ nhất để $c$ gần $0$ là $4113$. Cận theo độ rộng là $\alpha q \sqrt m = 64.001 \cdot 64.13 = 4104.6$, bằng một phần tư của $\frac q4 = 16384.25$. Nhiễu thật còn nhỏ hơn. Một bản mã cộng khoảng $m/2 = 2056$ lỗi, mỗi lỗi có độ lệch chuẩn $\alpha q/\sqrt{2\pi} = 25.53$, nên $E$ có độ lệch chuẩn vào khoảng $25.53 \sqrt{2056} = 1158$, và $\frac q4$ vào khoảng $14$ lần độ lệch chuẩn. Thừa số của định lý là $\tilde O(n/\alpha)$ với $n/\alpha = 2^{18}$.
:::

::: solution exr:latw-quadratic-form
1. Một điểm của dàn có $y = 3x + 11k$, nên $2x^2 + y^2 \equiv 2x^2 + 9x^2 = 11x^2 \equiv 0 \pmod{11}$.

2. Elip $2x^2 + y^2 < 22$ có các bán trục $\sqrt{11}$ và $\sqrt{22}$, nên diện tích của nó là $\pi \sqrt{242} = 48.87 > 44 = 4 \det L$. Elip này lồi và đối xứng. Theo định lý Minkowski, nó chứa một điểm khác không $(x, y)$ của $L$. Khi đó $0 < 2x^2 + y^2 < 22$, và theo phần 1, giá trị này là một bội của $11$, nên nó bằng $11$. Chẳng hạn $(1, 3)$.

3. Cho $r^2 \equiv -2 \pmod p$ và $L_p = \{ (x, y) \in \mathbb{Z}^2 : y \equiv r x \pmod p \}$, với cơ sở $(1, r)$, $(0, p)$ và $\det L_p = p$. Trên $L_p$, $2x^2 + y^2 \equiv x^2 (2 + r^2) \equiv 0 \pmod p$. Elip $2x^2 + y^2 < 2p$ có diện tích $\pi \sqrt{p \cdot 2p} = \sqrt 2\, \pi p = 4.443 p > 4p$, nên nó chứa một điểm khác không của $L_p$, và như trong phần 2, $2x^2 + y^2 = p$.
:::

::: solution exr:latw-babai
Viết $\beta_i = \lvert b_i^* \rvert^2$. Giả thiết cho $\beta_j \le 2^{i - j} \beta_i$ với $j \le i$. Cho $v$ là một điểm của $L$ gần $t$ nhất, nên $\lvert t - v \rvert = \operatorname{dist}(t, L)$. Nếu $w = v$ thì không có gì phải chứng minh. Trong trường hợp còn lại, viết $w = \sum_i c_i b_i$ và $v = \sum_i a_i b_i$, và cho $k$ là chỉ số lớn nhất với $c_k \ne a_k$.

Thứ nhất, $\lvert t - v \rvert \ge \frac12 \sqrt{\beta_k}$. Cho $u$ là giá trị của $u$ trong @alg:latw-babai khi bước ứng với $k$ bắt đầu, tức là $u = t - \sum_{i > k} c_i b_i$, và đặt $\tau = \langle u, b_k^* \rangle/\beta_k$. Bước đó chọn $c_k$ là số nguyên gần $\tau$ nhất. Vì $c_i = a_i$ với $i > k$ và $b_i \perp b_k^*$ với $i < k$, ta được $\langle t - v, b_k^* \rangle = (\tau - a_k) \beta_k$. Vì $a_k \ne c_k$ là một số nguyên khác, $\lvert \tau - a_k \rvert \ge \frac12$. Theo bất đẳng thức Cauchy-Schwarz, $\lvert t - v \rvert \ge \lvert \langle t - v, b_k^* \rangle \rvert/\sqrt{\beta_k} \ge \frac12 \sqrt{\beta_k}$.

Thứ hai, tách $t - w$ theo cơ sở trực giao $b_1^*, \ldots, b_n^*$. Vectơ $w - v$ nằm trong không gian sinh bởi $b_1, \ldots, b_k$, nên với $i > k$, các thành phần của $t - w$ và của $t - v$ theo $b_i^*$ bằng nhau. Với $i \le k$, @prop:latw-babai (a) chặn thành phần đó bởi $\frac14 \beta_i$. Vậy
$$ \lvert t - w \rvert^2 \le \frac14 \sum_{i \le k} \beta_i + \lvert t - v \rvert^2 \le \frac14 \sum_{i \le k} 2^{k - i} \beta_k + \lvert t - v \rvert^2 = \frac{2^k - 1}{4} \beta_k + \lvert t - v \rvert^2 . $$
Theo bước thứ nhất, $\beta_k \le 4 \lvert t - v \rvert^2$, nên $\lvert t - w \rvert^2 \le 2^k \lvert t - v \rvert^2 \le 2^n \lvert t - v \rvert^2$. Lấy căn bậc hai.
:::

::: solution exr:latw-normal-form
Từ $b_1 = s A_1 + e_1$ ta được $s = (b_1 - e_1) A_1^{-1}$. Khi đó
$$ b_2 = s A_2 + e_2 = (b_1 - e_1) A_1^{-1} A_2 + e_2 = -(b_1 - e_1) A' + e_2 , $$
nên $b' = b_1 A' + b_2 = e_1 A' + e_2$, tất cả theo môđun $q$.

Phân phối của $A'$. Lấy điều kiện theo $A_1$. Ma trận $A_2$ có phân phối đều và độc lập với $A_1$ và với $e$, và $A_2 \mapsto -A_1^{-1} A_2$ là một song ánh của $\mathbb{Z}_q^{n \times m}$. Vậy $A'$ có phân phối đều và độc lập với $e$. Do đó $(A', b')$ là một đầu vào của LWE với bí mật $e_1$, có các phần tử theo phân phối $\chi$, và với các lỗi $e_2$. Nếu $b$ có phân phối đều thì $b_2$ có phân phối đều và độc lập với $A$ và $b_1$, nên $b' = b_1 A' + b_2$ có phân phối đều.

Một thuật toán tìm được bí mật ngắn $e_1$ của $(A', b')$ cho ra $s = (b_1 - e_1) A_1^{-1}$. Phép đổi này tốn $n$ mẫu của $(A_1, b_1)$. Nếu $A_1$ không khả nghịch, điều xảy ra với xác suất nhỏ hơn $1/(q - 1)$, thì rút thêm $n$ mẫu và thử lại. Với $q \ge 3$, mỗi lần thử thành công với xác suất lớn hơn $(q-2)/(q-1)$, nên trung bình số mẫu bị dùng hết ít hơn $n(q-1)/(q-2)$. Với $q = 2$, một lần thử thành công với xác suất $\prod_{i \ge 1} (1 - 2^{-i}) > 0.288$, nên trung bình số mẫu bị dùng hết ít hơn $3.5n$. Theo câu cuối của mệnh đề, một thuật toán quyết định cho đầu vào mới cũng quyết định được đầu vào cũ.
:::

::: solution exr:latw-subset-sum
1. Vì $b = \langle s, a \rangle \bmod q$, có một số nguyên $k$ với $\langle s, a \rangle - b = kq$. Khi đó
$$ \sum_i s_i (e_i, 0, K a_i) - (0, 1, K b) - k (0, 0, K q) = (s, -1, K(\langle s, a \rangle - b - kq)) = (s, -1, 0) . $$
Bình phương độ dài của vectơ này là $\lvert s \rvert^2 + 1 \le n + 1$.

2. Có một phần tử $y_j$ khác không với $\lvert y_j \rvert < q$, nên $y_j \not\equiv 0$, và vì $q$ là số nguyên tố, $y_j$ khả nghịch theo môđun $q$. Khi đã biết các phần tử khác của $a$, số hạng $y_j a_j$ có phân phối đều trên $\mathbb{Z}_q$, nên $\langle y, a \rangle$ có phân phối đều và bằng $0$ với xác suất $1/q$.

3. Một vectơ của $L$ có dạng $(y, -t, K(\langle y, a \rangle - t b - k q))$ với $y \in \mathbb{Z}^n$ và $t, k \in \mathbb{Z}$. Phần tử cuối của nó bằng $0$ khi và chỉ khi $\langle y, a \rangle \equiv t b \equiv t \langle s, a \rangle$, tức là khi $\langle y - ts, a \rangle \equiv 0 \pmod q$. Giả sử vectơ có độ dài không quá $R$, nên $\lvert y_i \rvert \le R$ và $\lvert t \rvert \le R$. Nếu $y = ts$ thì vectơ là $t(s, -1, 0)$. Trong trường hợp còn lại, $y' = y - ts$ khác không với $\lvert y'_i \rvert \le 2R < q$, và theo phần 2, biến cố xấu $\langle y', a \rangle \equiv 0$ có xác suất $1/q$. Có không quá $(2R + 1)^{n+1}$ cặp $(y, t)$, và theo @thm:union-bound, xác suất để một biến cố xấu nào đó xảy ra không vượt quá $(2R + 1)^{n+1}/q$.

4. Dàn có hạng đầy đủ $n + 2$, vì ma trận cơ sở của nó là ma trận tam giác với đường chéo $1, \ldots, 1, Kq$. Theo phần 1, $\lambda_1(L) \le \sqrt{n + 1}$, nên theo @thm:latw-lll, vectơ đầu ra thứ nhất $b_1$ có $\lvert b_1 \rvert \le 2^{(n+1)/2} \sqrt{n+1} = R$. Phần tử cuối của nó là một bội của $K$, và $K > R$, nên phần tử cuối bằng $0$. Theo phần 3, trừ khi xảy ra một biến cố có xác suất không quá $(2R+1)^{n+1}/q$, ta có $b_1 = t(s, -1, 0)$ với một số nguyên $t \ne 0$. Một vectơ của một cơ sở không thể là một bội $t \cdot y$ của một vectơ $y$ của dàn với $\lvert t \rvert \ge 2$, nên $t = \pm 1$, và $s$ là $n$ phần tử đầu tiên của $\mp b_1$.

Xác suất thất bại dần về $0$. Lôgarit cơ số $2$ của nó không vượt quá $(n+1) \log_2(2R + 1) - n^2 = \frac{(n+1)^2}{2} + O(n \log n) - n^2$, bằng $-9.4$ với $n = 10$ và bằng $-312$ với $n = 30$.
:::

::: solution exr:latw-many-bits
1. Tính $c = v - S u \bmod q$, từng phần tử trong khoảng $[-\frac{q-1}{2}, \frac{q-1}{2}]$, và giải mã mỗi phần tử như trong @def:latw-regev. Vì
$$ c = B x^{T} + \mu^{T} \tfrac{q-1}{2} - S A x^{T} = E x^{T} + \mu^{T} \tfrac{q-1}{2} , $$
phần tử thứ $i$ là $\langle E_i, x \rangle + \mu_i \frac{q-1}{2}$, trong đó $E_i$ là hàng thứ $i$ của $E$. Đây là @eq:latw-regev-dec cho khóa $(A, B_i)$, nên theo @prop:latw-regev-correct, bit $\mu_i$ được giải mã đúng khi $\lvert \langle E_i, x \rangle \rvert < \frac q4 - \frac12$.

2. Cố định $\mu \in \{\mu_0, \mu_1\}$. Với $j = 0, \ldots, \ell$, cho $H_\mu^j$ là thế giới trong đó $j$ hàng đầu tiên của $B$ có phân phối đều, các hàng còn lại là $S_i A + E_i$, và bản mã mã hóa $\mu$. Với $j = 1, \ldots, \ell$, thuật toán $\mathcal{B}_{\mu, j}$ nhận một đầu vào $(A, b)$ của bài toán quyết định LWE. Nó cho các hàng $1, \ldots, j - 1$ phân phối đều, đặt $b$ vào hàng $j$, tạo các hàng $j + 1, \ldots, \ell$ dưới dạng $S_i A + E_i$ với các bí mật và các lỗi của riêng nó, mã hóa $\mu$ và chạy $\mathcal{A}$. Với một đầu vào LWE, $\mathcal{A}$ thấy $H_\mu^{j-1}$, và với một đầu vào phân phối đều, $\mathcal{A}$ thấy $H_\mu^j$. Trong $H_\mu^\ell$, ma trận $A'$ gồm các hàng của $A$ và của $B$ có phân phối đều, cỡ $(n + \ell) \times m$, và họ $x \mapsto A' x^{T}$ là phổ dụng như trong @sec:latw-regev. Vậy $H_\mu^\ell$ cách thế giới mà mọi phần đều có phân phối đều không quá $\delta' = \frac12 \sqrt{q^{n + \ell}/2^m}$, và thế giới đó không phụ thuộc vào $\mu$. Như trong chứng minh của @thm:latw-regev-secure,
$$ \operatorname{Adv}(\mathcal{A}) \le \sum_{\mu \in \{\mu_0, \mu_1\}} \sum_{j=1}^{\ell} \operatorname{Adv}(\mathcal{B}_{\mu, j}) + 2\delta' . $$

3. $\delta' \le 2^{-20}$ có nghĩa là $m \ge 38 + 8 \log_2 521 = 110.2$, nên $m = 111$, với $\delta' = 7.23 \cdot 10^{-7}$. Nhiễu của mỗi phần tử không vượt quá $111 < 129.75$, nên phép giải mã luôn đúng.

4. Khóa có $(n + \ell) m$ số theo môđun $q$ và một bản mã có $n + \ell$ số. Với $\ell$ bản sao của lược đồ một bit, khóa có $\ell (n + 1) m$ số và các bản mã có $\ell(n + 1)$ số. Với $n = \ell = 4$ và $q = 521$, một bản sao cần $m \ge 38 + 5 \log_2 521 = 83.1$, nên $m = 84$. Khi đó khóa có $8 \cdot 111 = 888$ số, so với $4 \cdot 5 \cdot 84 = 1680$, và một bản mã có $8$ số, so với $20$. Với $\ell$ lớn, phần lợi là một thừa số gần $n + 1$ ở bản mã.
:::

::: solution exr:latw-search-decision
1. $nq + 1 = 389$ và $\ln(2 \cdot 389/0.01) = \ln 77800 = 11.262$. Vậy $N = \lceil 32 \cdot 11.262/0.01 \rceil = 36039$. Thuật toán chạy $\mathcal{D}$ tất cả $389 N = 14\,019\,171$ lần và dùng $nqNm = 388 \cdot 36039 \cdot 20 = 279\,662\,640$ mẫu.

2. Cho $q$ là một số nguyên tố nhỏ, cho $m$ lớn, và cho $\mathcal{D}$ trả lời $1$ khi có một $s'$ với $s'_1 = 0$ làm cho mọi phần tử của $b - s'A$ nằm trong $\{-1, 0, 1\}$. Trên các mẫu LWE với bí mật phân phối đều, $\mathcal{D}$ trả lời $1$ ít nhất là khi $s_1 = 0$, tức là với xác suất $1/q$. Trên các mẫu phân phối đều, $\mathcal{D}$ trả lời $1$ với xác suất không quá $q^{n-1} (3/q)^m$, một số rất nhỏ. Vậy lợi thế của $\mathcal{D}$ vào khoảng $1/q$. Khi không có $t$, một bí mật với $s_1 \ne 0$ làm cho $\mathcal{D}$ trả lời như trên các mẫu phân phối đều với mọi phỏng đoán, kể cả phỏng đoán đúng, và không có phỏng đoán nào vượt qua phép kiểm định. Khi có $t$, phỏng đoán đúng cho các lô với bí mật phân phối đều $s + t$, và trên các lô đó $\mathcal{D}$ có lợi thế của nó.

3. Bước dành cho $g \ne s_1$ thất bại. Bước này cần $r(g - s_1)$ có phân phối đều trên $\mathbb{Z}_{16}$, và điều đó chỉ đúng khi $g - s_1$ lẻ. Với $g - s_1$ chẵn và khác không, $r(g - s_1)$ có phân phối đều trên nhóm con sinh bởi $g - s_1$, nhóm con có $2$, $4$ hoặc $8$ phần tử, và các lô không có phân phối đều. Vậy bảy phỏng đoán sai $g = s_1 + 2, s_1 + 4, \ldots, s_1 + 14$ có thể vượt qua phép kiểm định. Chẳng hạn với $g - s_1 = 8$, $b'$ là một giá trị LWE cộng với $0$ hoặc $8$, và $\mathcal{D}$ có thể nhận ra rằng $b' \bmod 8$ đến từ LWE.
:::

::: solution exr:latw-ajtai
1. $Az \equiv 0$ nói rằng $\sum_i z_i (v_i B^{-1}) \in q\mathbb{Z}^n$, vì $v_i B^{-1}$ là một vectơ nguyên có lớp là $a_i$. Vậy $\sum_i z_i v_i = cB$ với $c \in q\mathbb{Z}^n$, nên tổng này nằm trong $qL$, và $w = \frac1q \sum_i z_i v_i$ nằm trong $L$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \lvert w \rvert \le \frac1q \sum_i \lvert z_i \rvert \lvert v_i \rvert \le \frac1q \lvert z \rvert \sqrt m \max_i \lvert v_i \rvert \le \frac{\beta \sqrt m}{q} \max_i \lvert v_i \rvert . $$

2. Ánh xạ $v \mapsto v B^{-1} \bmod q$ đồng nhất $L/qL$ với $\mathbb{Z}_q^n$. Theo @lem:latw-smoothing (c) với các dàn $qL \subseteq L$ và $s \ge \eta_\varepsilon(qL) = q\, \eta_\varepsilon(L)$, mỗi cột $a_i$ cách phân phối đều không quá $\varepsilon/(1 - \varepsilon)$. Có $m$ cột độc lập, và khoảng cách biến phân toàn phần giữa hai phân phối tích không vượt quá tổng các khoảng cách giữa các thừa số, theo một lập luận lai như trong @thm:secd-hybrid. Vậy $A$ cách phân phối đều không quá $m \varepsilon/(1 - \varepsilon)$, và thuật toán SIS vẫn thành công với xác suất không phải không đáng kể.

3. Lấy $s = \ell \sqrt{\ln n}$, độ rộng nhỏ nhất mà $S$ cho phép. Khi đó $\max_i \lvert v_i \rvert \le s \sqrt n = \ell \sqrt{n \ln n}$, và phần 1 cho $\lvert w \rvert \le \beta \sqrt m\, \ell \sqrt{n \ln n}/q$. Số này không vượt quá $\ell/2$ khi $q \ge 2 \beta \sqrt{m n \ln n}$, và đó là đa thức $p(n)$ của định lý.

4. Độ rộng phải thỏa mãn cả $s \ge \ell \sqrt{\ln n}$ lẫn $s \ge q\, \eta_\varepsilon(L)$. Chừng nào $\ell \sqrt{\ln n} \ge q\, \eta_\varepsilon(L)$, cách chọn của phần 3 còn dùng được, và mỗi vòng chia đôi $\ell$. Các vòng chỉ dừng khi $\ell < q\, \eta_\varepsilon(L)/\sqrt{\ln n}$. Theo @eq:latw-smoothing-upper, $\eta_\varepsilon(L) \le \sqrt{\ln(2n(1 + 1/\varepsilon))/\pi}\, \lambda_n(L)$, và với $\varepsilon = 2^{-n}$, vế phải bằng $\sqrt n$ nhân một hằng số nhân $\lambda_n(L)$. Với $q = 2\beta \sqrt{mn \ln n}$, giá trị cuối cùng của $\ell$ không vượt quá $\beta \cdot \mathrm{poly}(n) \cdot \lambda_n(L)$. Điều này cho $\mathrm{SIVP}_\gamma$ với $\gamma = \beta \cdot p'(n)$.

Còn phải chỉ ra rằng các vectơ mới $w$ khác $0$ và có $n$ vectơ trong số đó độc lập tuyến tính, để chúng thay được $S$. Ý tưởng là thuật toán SIS chỉ thấy $A$. Khi đã biết lớp $a_i$, vectơ $v_i$ có phân phối $D_{qL + c_i, s}$, một phân phối Gauss rời rạc trên một lớp kề, và $s \ge q\, \eta_\varepsilon(L)$ lớn hơn tham số làm trơn của $qL$. Một phân phối như vậy trải ra theo mọi hướng, nên với mỗi siêu phẳng $H$, $w$ tránh được $H$ với một xác suất bị chặn dưới, cách xa $0$. Lặp lại vòng này một số đa thức lần thì được $n$ vectơ độc lập với xác suất cao. Đây là phần của chứng minh mà ta không trình bày chi tiết.
:::

::: solution exr:latw-peikert
1. Viết $x = \sum_i t_i b_i$, khi đó $x \bmod P = \sum_i (t_i - \lfloor t_i \rfloor) b_i$ và $u_0 = x - x \bmod P \in M$. Nếu $\operatorname{dist}(x, M) \le d$ thì cũng có $\operatorname{dist}(x \bmod P, M) \le d$, vì $M - u_0 = M$. Vậy $\mathcal{O}$ trả về điểm $v$ của $M$ gần $x \bmod P$ nhất, và $v + u_0$ là điểm gần $x$ nhất. Do đó $\mathcal{O}'$ giải được $\mathrm{BDD}_d$. Với $u \in M$, các điểm $x$ và $x + u$ có cùng đại diện trong $P$, vì $P$ chứa đúng một điểm của mỗi lớp kề của $M$. Vậy $\mathcal{O}'(x + u) = \mathcal{O}(x \bmod P) + x + u - x \bmod P = \mathcal{O}'(x) + u$. Nếu $\mathcal{O}$ dùng các đồng xu ngẫu nhiên, hãy cố định chúng; lập luận đúng với mỗi lựa chọn.

2. Điểm $z$ cách $0 \in M$ không quá $d$, và $d < \lambda_1(M)/2$. Vậy lời hứa của $\mathrm{BDD}_d$ được thỏa mãn, điểm gần nhất là $0$, và $\mathcal{O}'(z) = 0$.

3. Cho $V$ là thể tích của hình cầu bán kính $d$. Hai phân phối đều trên hai tập có cùng thể tích $V$ có khoảng cách biến phân toàn phần là $1 - \mathrm{vol}(\text{phần giao})/V$. Theo bất đẳng thức tam giác, một điểm cách $-u/2$ không quá $d - \lvert u \rvert/2$ thì cách cả $0$ lẫn $-u$ không quá $d$. Vậy phần giao chứa một hình cầu bán kính $d - \lvert u \rvert/2$, và khoảng cách không vượt quá $1 - (1 - \lvert u \rvert/(2d))^n \le n \lvert u \rvert/(2d)$, theo bất đẳng thức Bernoulli $(1 - h)^n \ge 1 - nh$ với $0 \le h \le 1$. (Với $\lvert u \rvert > 2d$, cận lớn hơn $1$, nên nó đúng với mọi phân phối.)

4. Đặt $p = \Pr[\mathcal{O}'(z) = 0]$, và đặt $z' = z - u$, có phân phối đều trên hình cầu tâm $-u$. Theo phần 1, $\mathcal{O}'(z') = 0$ khi và chỉ khi $\mathcal{O}'(z) = u$. Các biến cố $\mathcal{O}'(z) = 0$ và $\mathcal{O}'(z) = u$ rời nhau, nên $p + \Pr[\mathcal{O}'(z') = 0] \le 1$. Theo @prop:secd-tv-optimal và phần 3, $\lvert p - \Pr[\mathcal{O}'(z') = 0] \rvert \le n \lvert u \rvert/(2d)$. Cộng lại, $2p \le 1 + n \lvert u \rvert/(2d)$, và đó là điều cần chứng minh. Nếu $\lambda_1(M) \le d/n$, lấy $u$ ngắn nhất: khi đó $p \le \frac12 + \frac14 = \frac34$. Nếu $\lambda_1(M) > 2d$ thì $p = 1$ theo phần 2. Chạy phép kiểm định $O(\log(1/\delta))$ lần và so sánh tỉ lệ chấp nhận với $\frac78$; theo @thm:hoeffding, câu trả lời đúng, trừ một biến cố có xác suất $\delta$. Điều này quyết định được $\mathrm{GapSVP}$ trên $M$ với thừa số $2n$. Ngoài phạm vi của lời hứa, $\mathcal{O}$ có thể trả lời bất cứ gì, nhưng phần 1 chỉ dùng định nghĩa của $\mathcal{O}'$, nên cận đúng với mọi câu trả lời.

5. Phép kiểm định cần một thuật toán BDD trên $M = L^*$ tại một khoảng cách $d$ so sánh được với $\lambda_1(M)$, nên $d$ phải vào khoảng $1/\eta_\varepsilon(L)$, sai khác các thừa số đa thức. @prop:latw-bdd-lwe cho một thuật toán như vậy tại khoảng cách $\alpha q/(\sqrt 2\, r)$, từ các mẫu của $D_{L, r}$. Khi không có bước lượng tử, cách đã biết để tạo các mẫu đó bắt đầu từ một cơ sở LLL của $L$. Cách này dùng được với các độ rộng $r$ vào khoảng $2^{n/2}$ lần $\eta_\varepsilon(L)$, vì cơ sở LLL có thể dài hơn cơ sở ngắn nhất đến chừng ấy lần. Vậy $\alpha q/r$ chỉ có bậc $1/\eta_\varepsilon(L)$ khi $q$ vào khoảng $2^{n/2}/\alpha$.
:::

::: solution exr:latw-nonce-compute
Chúng tôi đã chạy gói Go: `NonceRate(1021, m, runs, K)` trên đường cong của @ex:latw-nonce.

1. Với $K = 256$, các tỉ lệ sau 1000 lần thử là bảng của @ex:latw-nonce: $340, 698, 909, 973, 991, 999, 1000$ với $m = 4, \ldots, 10$. Tỉ lệ vượt $95$ phần trăm tại $m = 7$.

2. Với 100 lần thử cho mỗi $m$ (hạt giống 1021):

| $K$ | $m$ | 3 | 4 | 5 | | | |
|---|---|---|---|---|---|---|---|
| 128 | số khóa tìm được | 51 | 95 | 99 | | | |

| $m$ | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| số khóa tìm được, $K = 512$ | 31 | 52 | 73 | 76 | 80 | 85 | 79 | 79 | 84 |

Vậy $K = 128$ cần $4$ chữ ký và $K = 256$ cần $7$ chữ ký. Với $K = 512$, tỉ lệ tăng lên khoảng $80$ phần trăm khi $m = 16$ rồi đứng yên ở đó; cho đến $m = 24$, tỉ lệ không bao giờ đạt $95$ phần trăm.

3. Số khóa sai vẫn khớp, $1020 (K/1021)^m$, bằng $2.0$, $0.25$, $0.03$ với $K = 128$ và $m = 3, 4, 5$, và với $K = 512$ số đó bằng $1.0$ tại $m = 10$, $0.26$ tại $m = 12$ và $0.06$ tại $m = 14$. Với $K = 256$, số đó bằng $1.01$, $0.25$ và $0.06$ tại $m = 5, 6, 7$. Nó xuống dưới $1$ tại $m = 6$, nơi tỉ lệ là $909$ trên $1000$, và $95$ phần trăm đạt được lần đầu tại $m = 7$, với $973$ trên $1000$. Với $K = 128$, số đó xuống dưới $1$ tại $m = 4$, nơi tỉ lệ là $95$ trên $100$, vừa chạm mục tiêu. Vậy trong cả hai trường hợp, $95$ phần trăm đạt được tại $m$ đầu tiên có số khóa sai dưới $1$ hoặc muộn hơn một chữ ký, đúng như phép đếm lượng thông tin dự đoán.

Với $K = 512$, sau $m = 14$ trở ngại không còn là số khóa sai. Trở ngại là khoảng cách giữa vectơ ẩn và các vectơ ngắn khác. $m$ phần tử đầu tiên của vectơ ẩn là $W(k_i - \frac K2)$, có phân phối đều trong $[-M, M]$, nên $\lvert z \rvert \approx M \sqrt{m/3}$. Thể tích của hình cầu dự đoán rằng vectơ ngắn nhất của một dàn có số chiều $m + 2$ và định thức $(WN)^m M$ có độ dài gần $\sqrt{(m+2)/(2\pi e)}\, (WN)^{m/(m+2)} M^{1/(m+2)}$. Với $m$ lớn, tỉ số của hai độ dài vào khoảng $WN\sqrt 3/(M \sqrt{2\pi e})$, tức là $6.7$ với $K = 128$, $3.3$ với $K = 256$ và chỉ $1.7$ với $K = 512$, và tỉ số này không tăng theo $m$. Một khoảng cách $1.7$ lần là quá nhỏ để LLL tìm ra $z$ một cách chắc chắn, dù có bao nhiêu chữ ký. Các tấn công dùng một bit bị lộ trên mỗi chữ ký cần phép rút gọn mạnh hơn hoặc các phương pháp khác.
:::

::: solution exr:latw-lean
Chuyển dàn xuyên suốt lên $\mathbb{Z}^2$ bằng $\varphi(x, y) = (x, (y - 3x)/11)$, ánh xạ tuyến tính có ma trận $M = \begin{pmatrix} 1 & 0 \\ -3/11 & 1/11 \end{pmatrix}$ với $\det M = \frac1{11}$. Ảnh $\varphi(C)$ lồi và đối xứng, có thể tích $\frac{1}{11} \mathrm{vol}(C) > 4$. Định lý Minkowski cho $\mathbb{Z}^2$, như trong T2, cho một điểm nguyên khác không $a = \varphi(x)$ với $x \in C$. Khi đó $x = (a_0, 3a_0 + 11 a_1)$ là một điểm khác không của dàn xuyên suốt.

```lean
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
import Mathlib.Algebra.Module.ZLattice.Basic

open MeasureTheory

theorem minkowski_Z2 (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 4 < volume C) :
    ∃ a : Fin 2 → ℤ, a ≠ 0 ∧ (fun i => (a i : ℝ)) ∈ C := by
  let b := Pi.basisFun ℝ (Fin 2)
  have hfund := ZSpan.isAddFundamentalDomain b volume
  have hcell : volume (ZSpan.fundamentalDomain b) = 1 := by
    rw [ZSpan.fundamentalDomain_pi_basisFun, volume_pi_pi]
    simp
  have hC : volume (ZSpan.fundamentalDomain b) *
      2 ^ Module.finrank ℝ (Fin 2 → ℝ) < volume C := by
    rw [hcell]
    norm_num
    exact hvol
  have : Countable (Submodule.span ℤ (Set.range b)).toAddSubgroup :=
    inferInstanceAs (Countable (Submodule.span ℤ (Set.range b)))
  obtain ⟨x, hx0, hxC⟩ :=
    exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure
      (L := (Submodule.span ℤ (Set.range b)).toAddSubgroup) hfund hsym hconv hC
  have hx := (b.mem_span_iff_repr_mem ℤ (x : Fin 2 → ℝ)).mp x.2
  choose a ha using hx
  have hax : (fun i => (a i : ℝ)) = (x : Fin 2 → ℝ) := by
    ext i
    simpa [b] using ha i
  refine ⟨a, ?_, hax ▸ hxC⟩
  rintro rfl
  apply hx0
  ext i
  simpa using (congrFun hax i).symm

example (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 44 < volume C) :
    ∃ p : Fin 2 → ℤ, p ≠ 0 ∧ (11 : ℤ) ∣ p 1 - 3 * p 0 ∧
      (fun i => (p i : ℝ)) ∈ C := by
  let M : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; -3/11, 1/11]
  let φ := Matrix.toLin' M
  have hdet : LinearMap.det φ = 1 / 11 := by
    simp [φ, M, LinearMap.det_toLin', Matrix.det_fin_two_of]
  have hφ0 : ∀ x : Fin 2 → ℝ, φ x 0 = x 0 := by
    intro x
    simp [φ, M, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hφ1 : ∀ x : Fin 2 → ℝ, φ x 1 = (x 1 - 3 * x 0) / 11 := by
    intro x
    simp [φ, M, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    ring
  have hDsym : ∀ y ∈ φ '' C, -y ∈ φ '' C := by
    rintro _ ⟨x, hx, rfl⟩
    exact ⟨-x, hsym x hx, by simp⟩
  have hDconv : Convex ℝ (φ '' C) := hconv.linear_image φ
  have hDvol : 4 < volume (φ '' C) := by
    rw [MeasureTheory.Measure.addHaar_image_linearMap, hdet]
    have h4 : (4 : ENNReal) = ENNReal.ofReal |1 / 11| * ENNReal.ofReal 44 := by
      rw [← ENNReal.ofReal_mul (abs_nonneg _)]
      norm_num
    rw [h4]
    have h44 : ENNReal.ofReal 44 < volume C := by simpa using hvol
    exact ENNReal.mul_lt_mul_right (by simp) ENNReal.ofReal_ne_top h44
  obtain ⟨a, ha0, x, hxC, hx⟩ := minkowski_Z2 (φ '' C) hDsym hDconv hDvol
  have h0 : x 0 = a 0 := by
    have := congrFun hx 0
    rw [hφ0] at this
    exact this
  have h1 : x 1 = 3 * a 0 + 11 * a 1 := by
    have := congrFun hx 1
    rw [hφ1, h0] at this
    linarith
  refine ⟨![a 0, 3 * a 0 + 11 * a 1], ?_, ?_, ?_⟩
  · intro h
    apply ha0
    have e0 : a 0 = 0 := by simpa using congrFun h 0
    have e1 : a 1 = 0 := by
      have := congrFun h 1
      simp [e0] at this
      exact this
    ext i
    fin_cases i
    · exact e0
    · exact e1
  · simp
  · convert hxC using 1
    ext i
    fin_cases i
    · simp [h0]
    · simp [h1]
```

Định lý `minkowski_Z2` là lời giải của bài tập Lean trong T2, Chương 5. Chứng minh chính chỉ cần sự thay đổi của thể tích qua một ánh xạ tuyến tính, `addHaar_image_linearMap`, và các phép tính số học của `ENNReal`.
:::
