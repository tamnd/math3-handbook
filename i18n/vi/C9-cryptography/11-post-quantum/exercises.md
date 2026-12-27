---
title: "Bài tập"
source: content/C9-cryptography/11-post-quantum/exercises.md
source_hash: "db2ca35d"
translator: agent
reviewed_by: ""
---

::: exercise exr:pqcs-multiply {level=1}
Cho $n = 4$ và $q = 17$, và cho $a = 3 + X + 2X^3$ và $b = 1 + 4X^2 + X^3$ trong $R_q$.

1. Tính $ab$ theo quy tắc của @eq:pqcs-negacyclic.
2. Viết ma trận $M_a$ của @sec:pqcs-module-lwe và tính $M_a b$.
3. Chỉ ra rằng $X$ là một phần tử khả nghịch của $R_q$, và tìm nghịch đảo của $X$.
:::

::: exercise exr:pqcs-transform {level=1}
Lấy $n = 4$, $q = 17$ và $\psi = 2$, như trong @ex:pqcs-ntt-small. Tính $\mathrm{NTT}(1 + X)$ và $\mathrm{NTT}(X)$. Dùng @thm:pqcs-ntt để tìm $\mathrm{NTT}(X + X^2)$ mà không tính giá trị của $X + X^2$, và lấy lại các hệ số bằng @eq:pqcs-intt.
:::

::: exercise exr:pqcs-ml-kem-1024-bytes {level=1}
Với ML-KEM-1024, $k = 4$, $d_u = 11$ và $d_v = 5$. Đếm số byte của khóa đóng gói, bản mã và khóa mở gói, như trong @ex:pqcs-ml-kem-768-bytes. Bản mã sẽ có bao nhiêu byte nếu $u$ và $v$ được gửi với 12 bit cho một hệ số?
:::

::: exercise exr:pqcs-evaluation-at-one {level=2}
Bài tập này chỉ ra vì sao các vành của các tiêu chuẩn dùng $X^n + 1$ chứ không dùng $X^n - 1$. Đặt $S_q = \mathbb{Z}_q[X]/(X^n - 1)$ với $q$ nguyên tố. Rút $a \in S_q$ theo phân phối đều, và rút $s$ và $e$ với các hệ số độc lập, có phân phối đều trên $\{-1, 0, 1\}$. Đặt $b = s a + e$.

1. Chỉ ra rằng $a \mapsto a(1)$ là một đồng cấu vành được xác định tốt từ $S_q$ lên $\mathbb{Z}_q$.
2. Chỉ ra rằng $b(1) = s(1) a(1) + e(1)$ với $\lvert s(1) \rvert \le n$ và $\lvert e(1) \rvert \le n$.
3. Một phép kiểm định chấp nhận $(a, b)$ nếu có một số nguyên $\sigma$ với $\lvert \sigma \rvert \le n$ cho $\lvert b(1) - \sigma a(1) \rvert \le n$, với giá trị tuyệt đối của @sec:pqcs-ml-dsa. Chỉ ra rằng phép kiểm định chấp nhận mọi cặp $(a, sa + e)$, và chấp nhận một cặp $(a, u)$ với $u$ phân phối đều với xác suất không vượt quá $(2n + 1)^2 / q$.
4. Tính lợi thế với $n = 256$ và $q = 8380417$.
5. Trong $R_q$ với $q \equiv 1 \pmod{2n}$, phép lấy giá trị tại một nghiệm $\psi$ của $X^n + 1$ cũng là một đồng cấu lên $\mathbb{Z}_q$, theo @sec:pqcs-ntt. Vì sao cùng phép kiểm định đó thất bại ở đây?
:::

::: exercise exr:pqcs-no-512 {level=2}
1. Chỉ ra rằng không có phần tử nào của $\mathbb{Z}_{3329}^\times$ có cấp 512.
2. Chỉ ra rằng $X^2 - 17$ không có nghiệm theo môđun 3329.
3. Tìm số nguyên tố nhỏ nhất $q$ với $q \equiv 1 \pmod{512}$. Đa thức $X^{256} + 1$ phân tích thế nào theo môđun số nguyên tố này?
:::

::: exercise exr:pqcs-kyber-split {level=2}
Chứng minh @prop:pqcs-kyber-split. Đặt $\zeta = 17$ và $Y = X^2$, và trước hết phân tích $Y^{128} + 1$.
:::

::: exercise exr:pqcs-tries-one-coefficient {level=2}
Bài tập này suy ra số lần thử của @sec:pqcs-ml-dsa từ một hệ số.

1. Cho $y$ có phân phối đều trên $\{-\gamma_1 + 1, \dots, \gamma_1\}$, và cho $v$ là một số nguyên với $\lvert v \rvert \le \beta < \gamma_1$. Chỉ ra rằng $\lvert y + v \rvert < \gamma_1 - \beta$ xảy ra với xác suất $(2(\gamma_1 - \beta) - 1)/(2\gamma_1)$, với mọi $v$ như vậy.
2. Suy ra $p_z$. Tính số lần thử trung bình $1/p_z$ của riêng phép kiểm tra trên $z$, và $1/p_r$ theo mô hình trong phần lý thuyết, cho ba bộ của ML-DSA. Phép kiểm tra nào tốn nhiều lần thử hơn?
3. Chỉ ra rằng $(1 - x)^m \le e^{-mx}$ với $0 \le x \le 1$ và $m \ge 1$. Suy ra $1/(p_z p_r) \ge e^{n \beta (\ell / \gamma_1 + k / \gamma_2)}$, nên @eq:pqcs-tries chỉ có thể cho số lần thử thấp hơn thực tế.
:::

::: exercise exr:pqcs-slh-sizes {level=2}
Chứng minh @prop:pqcs-slh-sizes: gọi tên các phần của một chữ ký, đếm số byte của mỗi phần, và cộng lại. Sau đó kiểm tra kích thước của các bộ 128f và 256f trong bảng của @sec:pqcs-slh-dsa.
:::

::: exercise exr:pqcs-slh-work {level=2}
Đếm khối lượng công việc của SLH-DSA theo số bước của các dây Winternitz, với $w = 16$, và bỏ qua mọi phép băm khác.

1. Từ hạt giống, người ký tính $d$ cây trên đường đi của mình. Chỉ ra rằng việc này cần $15 \, d \, 2^{h'} \mathrm{len}$ bước dây, và một lần kiểm tra cần nhiều nhất là $15 \, d \, \mathrm{len}$ bước dây. Vậy khối lượng công việc của người ký gấp $2^{h'}$ lần khối lượng công việc của một lần kiểm tra trong trường hợp xấu nhất.
2. Tính cả hai số với các bộ 128s và 128f. Tính cả số $k \, 2^a$ các lá FORS mà người ký băm.
3. Trong hai bộ, bộ nào có chữ ký ngắn hơn, và với bộ nào thì việc ký nhanh hơn? Bộ nào có phép kiểm tra nhanh hơn theo cách đếm này?
:::

::: exercise exr:pqcs-ntt-crt {level=3}
Bài tập này chứng minh @thm:pqcs-ntt bằng định lý phần dư Trung Hoa (@thm:rcrt-crt). Đặt $x_i = \psi^{2i+1}$ với $0 \le i < n$.

1. Chỉ ra rằng các iđêan $(X - x_i)$ của $\mathbb{Z}_q[X]$ đôi một nguyên tố cùng nhau, và tích của chúng là $(X^n + 1)$.
2. Chỉ ra rằng $a \mapsto a(x)$ cảm sinh một đẳng cấu từ $\mathbb{Z}_q[X]/(X - x)$ lên $\mathbb{Z}_q$.
3. Kết luận rằng $\mathrm{NTT}$ là một đẳng cấu vành.
4. Chứng minh của @thm:rcrt-crt dùng các phần tử $e_i$ với $e_i \equiv 1$ theo môđun $X - x_i$ và $e_i \equiv 0$ theo môđun $X - x_j$ với $j \ne i$. Tìm các $e_i$ có bậc nhỏ hơn $n$, và chỉ ra rằng $\sum_i \hat a_i e_i$ cho @eq:pqcs-intt.
:::

::: exercise exr:pqcs-reaction-attack {level=3}
Chứng minh @prop:pqcs-reaction-attack.

1. Cho $c^* = \mathrm{Enc}(pk, m^*; r)$. Chỉ ra rằng $c' \ne c^*$, và $c'$ là bản mã của $m^*$ với các đồng xu $r + 1$.
2. Tính lợi thế của kẻ tấn công trong mệnh đề.
3. Trong @ex:pqcs-reaction-toy, bản mã $c'$ có các đồng xu nào? Vì sao phép kiểm tra của $\mathrm{FO}[\mathrm{PKE}]$ từ chối $c'$?
4. Cùng tấn công đó có thực hiện được với $(u, vg)$ thay cho $c'$ không?
:::

::: exercise exr:pqcs-fo-tight {level=3}
Cho $\mathrm{PKE}$ là tất định, tức là $\mathrm{Enc}(pk, m)$ không dùng đồng xu nào, và giả sử hệ không bao giờ thất bại. Khi đó $\mathcal{R}$ có một phần tử, và $G$ không làm gì cả.

1. Chỉ ra rằng $\mathrm{PKE}$ không an toàn trước tấn công chọn bản rõ khi $\lvert \mathcal{M} \rvert \ge 2$. Vậy định lý không áp dụng được cho hệ này.
2. Xem lại chứng minh của @thm:pqcs-fujisaki-okamoto từ Bước 3 trở đi. Chỉ ra rằng có một kẻ tấn công một chiều $\mathcal{B}_1$, với thời gian chạy bằng thời gian của $\mathcal{A}$ cộng với $Q_H$ lần mã hóa, sao cho
$$ \mathrm{Adv}^{\mathrm{cca}}(\mathcal{A}) \le \mathrm{Adv}^{\mathrm{ow}}(\mathcal{B}_1) + \frac{Q_{H'}}{\lvert \mathcal{S} \rvert} . $$
3. Vì sao $\mathcal{B}_1$ không thể dùng cùng ý tưởng đó cho một lược đồ có đồng xu?
:::

::: exercise exr:pqcs-fors-count {level=3}
Một khóa FORS với các tham số $k$ và $a$, và $t = 2^a$, đã ký $r$ thông điệp có các số $b_i$ độc lập và có phân phối đều. Một kẻ giả mạo nhận một thông điệp mới phân phối đều. Kẻ giả mạo thắng nếu cả $k$ giá trị bí mật của thông điệp đó đều đã lộ ra trong $r$ chữ ký.

1. Chỉ ra rằng kẻ giả mạo thắng với xác suất $p_r = \big(1 - (1 - 1/t)^r\big)^k$.
2. Chỉ ra rằng $p_r \le (r/t)^k$, là cận của @sec:pqcs-slh-dsa.
3. Cho $k = 14$ và $a = 12$, như trong bộ 128s. Tìm $r$ nhỏ nhất với $p_r \ge 2^{-64}$, và $r$ nhỏ nhất với $p_r \ge \frac12$.
4. Giả sử kẻ giả mạo thử $2^{64}$ thông điệp phân phối đều thay cho một thông điệp, với $r = 8$. Tìm một cận cho cơ hội thắng của kẻ giả mạo.
:::

::: exercise exr:pqcs-hybrid-oracle {level=3}
Bài tập này làm cho lập luận về trao đổi khóa lai trong @sec:pqcs-next trở nên chính xác. Cho $F$ là một máy tiên tri ngẫu nhiên (@def:hmsg-random-oracle) với các đầu ra dài 32 byte. Cho $S_1$ và $S_2$ là hai bí mật chung, mỗi bí mật dài 32 byte, và cho $T$ là bản ghi. Khóa phiên là $F(S_1, S_2, T)$. Để đơn giản hóa mô hình, giả sử $S_2$ có phân phối đều trên một tập gồm $N$ giá trị và độc lập với $S_1$ và $T$.

Kẻ tấn công $\mathcal{A}$ nhận $S_1$, $T$ và một giá trị $Z$. Một đồng xu cân đối $b$ được tung, và $Z = F(S_1, S_2, T)$ nếu $b = 1$, còn $Z$ có phân phối đều trên các xâu dài 32 byte nếu $b = 0$. Kẻ tấn công $\mathcal{A}$ hỏi $F$ nhiều nhất là $q$ lần và trả về một phỏng đoán $b'$.

1. Chỉ ra rằng $\lvert \Pr[b' = b] - \frac12 \rvert \le q/(2N)$. Dùng @lem:secd-difference với biến cố $\mathcal{A}$ hỏi $F$ tại điểm $(S_1, S_2, T)$.
2. Tính cận với $N = 2^{256}$ và $q = 2^{64}$.
3. Giả sử khóa phiên là $F(S_1, T)$, không có $S_2$. Nêu một kẻ tấn công chỉ dùng một truy vấn, và tìm lợi thế của kẻ tấn công đó. Làm tương tự với khóa phiên $S_1 \| S_2$ không có $F$, so với một xâu phân phối đều dài 64 byte.
:::

::: exercise exr:pqcs-gauss-reject {level=4 source=lyubashevsky2012}
Lyubashevsky [@lyubashevsky2012] đã thay các hộp của @thm:pqcs-aborts bằng các phân phối chuẩn. Bài tập này trình bày ý tưởng đó trong một chiều, với các mật độ trên $\mathbb{R}$. Đặt $\varphi_\sigma(z) = e^{-z^2/(2\sigma^2)} / (\sigma \sqrt{2\pi})$, cho $T > 0$ và $\lvert v \rvert \le T$, và cho $y$ có mật độ $\varphi_\sigma$. Khi đó $z = y + v$ có mật độ $g_v(z) = \varphi_\sigma(z - v)$. Chạy bộ lấy mẫu của @def:rejection-sampler với mật độ mục tiêu $f = \varphi_\sigma$, mật độ đề xuất $g_v$ và một hằng số $M$. Cho $X$ là một biến ngẫu nhiên chuẩn tắc.

1. Chỉ ra rằng $f/g_v$ không có cận trên khi $v \ne 0$, nên không có $M$ nào thỏa mãn @eq:sim-envelope.
2. Cho $k > 0$ và $M = \exp(kT/\sigma + T^2/(2\sigma^2))$. Gọi $B$ là tập mà trên đó $f > M g_v$. Chỉ ra rằng $\int_B f \le \eta = \Pr[X > k]$.
3. Chỉ ra rằng mỗi vòng chấp nhận với một xác suất nằm giữa $(1 - \eta)/M$ và $1/M$. Chỉ ra rằng với mỗi biến cố $A$, đầu ra nằm trong $A$ với một xác suất chênh lệch so với $\int_A f$ không quá $\eta/(1 - \eta)$.
4. Chỉ ra rằng $\eta \le \varphi_1(k)/k$. Tính $M$ và cận này với $k = 12$ và $\sigma = 12T$.
:::

::: exercise exr:pqcs-quantum-queries {level=4 source=hhk2017}
Một kẻ tấn công lượng tử có thể gửi một chồng chập các đầu vào tới một máy tiên tri ngẫu nhiên, và nhận chồng chập của các câu trả lời. Hofheinz, Hövelmanns và Kiltz cũng đưa ra các cận cho những kẻ tấn công như vậy [@hhk2017]. Trước khi bạn đọc các chứng minh của họ, hãy viết một báo cáo ngắn về chứng minh của @thm:pqcs-fujisaki-okamoto.

1. Liệt kê các bước của chứng minh có dùng các điểm mà tại đó $\mathcal{A}$ truy vấn một máy tiên tri, và nói mỗi bước làm gì với các điểm đó.
2. Giải thích vì sao các bước này không đứng vững với một kẻ tấn công lượng tử.
3. Những bước nào vẫn đúng với một kẻ tấn công lượng tử mà không cần thay đổi, và vì sao?
:::

::: exercise exr:pqcs-failure-convolution {level=2 compute=true}
Tính cận của @prop:pqcs-correctness với ML-KEM-768 bằng tích chập của @sec:pqcs-ml-kem.

1. Với $d = 10$ và $d = 4$, tính phân phối của $\mathrm{Decompress}_d(\mathrm{Compress}_d(x)) - x$ với $x \in \mathbb{Z}_q$ phân phối đều, lấy giá trị trong $\{-1664, \dots, 1664\}$. Cho biết miền giá trị và phương sai của phân phối đó.
2. Tính phân phối của một hệ số của $N$ như một tích chập của ba phần. Phần thứ nhất là một tổng của $kn$ tích của hai giá trị của $B_{\eta_1}$. Phần thứ hai là một tổng của $kn$ tích của một giá trị của $B_{\eta_1}$ với tổng của một giá trị của $B_{\eta_2}$ và một sai số làm tròn cho $d_u$. Phần thứ ba là một giá trị của $B_{\eta_2}$ cộng với một sai số làm tròn cho $d_v$. Kiểm tra rằng phương sai bằng tổng các phương sai của các phần.
3. Tính $\log_2 (256 \Pr[\lvert N_i \rvert \ge 832])$ và so sánh với $-164.8$. Làm tương tự với ML-KEM-512 và ML-KEM-1024.
4. Tìm tập các giá trị $N_i$ mà với chúng cả bit $0$ lẫn bit $1$ đều được giải mã đúng, và giải thích ngưỡng 832.
:::

::: exercise exr:pqcs-lean {level=2 lean=true}
@sec:pqcs-ntt chỉ ra bằng các phép bình phương liên tiếp rằng 17 có cấp 256 theo môđun 3329. Hãy chứng minh điều đó trong Lean. Mathlib có `orderOf_eq_prime_pow`: nếu $x^{p^n} \ne 1$ và $x^{p^{n+1}} = 1$ với một số nguyên tố $p$ thì $x$ có cấp $p^{n+1}$. Hai điều kiện là các phép tính hữu hạn, và `decide` kiểm tra chúng.

```lean
example : orderOf (17 : ZMod 3329) = 256 := by
  sorry
```
:::
