---
title: "ML-KEM"
source: content/C9-cryptography/11-post-quantum/04-pqcs-ml-kem.md
source_hash: "a3cb6c52"
translator: agent
reviewed_by: ""
---

FIPS 203 xây dựng cơ chế của mình theo hai tầng. Tầng trong là một hệ mã hóa, K-PKE, an toàn trước tấn công chọn bản rõ. Hệ này là hệ mã hóa Regev trên $R_q$, ở dạng mà Lyubashevsky, Peikert và Regev đã đưa ra cho các vành [@lpr2013]. Tầng ngoài là biến thể của phép biến đổi Fujisaki-Okamoto mà @sec:pqcs-fo xét. Mục này trình bày tầng trong, các lần thất bại, độ an toàn và các kích thước của tầng trong, rồi đến toàn bộ cơ chế.

## Hệ mã hóa

Cố định $n = 256$ và $q = 3329$, như trong FIPS 203, và ký hiệu $R_q$ là vành của @def:pqcs-ring. Ba công cụ biến hệ mã hóa Regev thành lược đồ của tiêu chuẩn.

Công cụ thứ nhất là một phân phối nhỏ. Với một số nguyên $\eta \ge 1$, phân phối nhị thức căn giữa $B_\eta$ là phân phối của $\sum_{i=1}^{\eta} (a_i - b_i)$, trong đó các $a_i$ và $b_i$ là các bit độc lập, có phân phối đều. Phân phối này nhận các giá trị $-\eta, \dots, \eta$, và giá trị $x$ có xác suất $\binom{2\eta}{\eta + x}/4^\eta$. Một phần tử của $R$ rút từ $B_\eta$ có $n$ hệ số độc lập, có phân phối này. FIPS 203 rút các phần tử như vậy từ các bit do một hàm băm tạo ra [@fips203, Thuật toán 8].

Công cụ thứ hai là phép làm tròn. Với $1 \le d < 12$ và $x \in \mathbb{Z}_q$ được lấy trong $\{0, \dots, q - 1\}$, đặt
$$ \mathrm{Compress}_d(x) = \Big\lceil \tfrac{2^d}{q} x \Big\rfloor \bmod 2^d , \qquad \mathrm{Decompress}_d(y) = \Big\lceil \tfrac{q}{2^d} y \Big\rfloor , $$ {#eq:pqcs-compress}
trong đó $\lceil z \rfloor = \lfloor z + \frac12 \rfloor$ là số nguyên gần nhất, với các giá trị nửa được làm tròn lên [@fips203, Mục 4.2.1]. Theo một nghĩa nào đó, phép nén giữ $d$ bit cao nhất của $x$, và phép giải nén trả về một điểm của $\mathbb{Z}_q$ gần $x$. Cả hai phép đều tác động lên từng hệ số của một đa thức. Với $d = 1$, ta có $\mathrm{Decompress}_1(1) = \lceil q/2 \rfloor = 1665$, và $\mathrm{Compress}_1(x) = 1$ đúng khi $q/4 \le x < 3q/4$.

Công cụ thứ ba là một thông điệp $n$ bit. Một xâu $m \in \{0, 1\}^{256}$ là đa thức $m(X) = \sum_i m_i X^i$, và lược đồ giấu $\lceil q/2 \rfloor m$, mỗi hệ số một bit.

::: definition def:pqcs-k-pke (Lược đồ K-PKE)
Cho $k$, $\eta_1$, $\eta_2$, $d_u$ và $d_v$ là các số nguyên dương với $d_u, d_v < 12$. Các vectơ trong $R_q^k$ là hàng. Lược đồ K-PKE có ba thuật toán.

1. Sinh khóa: rút $A \in R_q^{k \times k}$ theo phân phối đều, và $s, e \in R^k$ với các phần tử rút từ $B_{\eta_1}$. Đặt $t = sA + e \bmod q$. Khóa công khai là $(A, t)$ và khóa bí mật là $s$.
2. Mã hóa $m \in \{0, 1\}^{256}$: rút $y \in R^k$ với các phần tử rút từ $B_{\eta_1}$, $e_1 \in R^k$ với các phần tử rút từ $B_{\eta_2}$, và $e_2 \in R$ rút từ $B_{\eta_2}$. Đặt
$$ u = y A^{\mathsf T} + e_1 , \qquad v = y t^{\mathsf T} + e_2 + \lceil q/2 \rfloor m , $$ {#eq:pqcs-kpke-enc}
cả hai theo môđun $q$. Bản mã là $(c_1, c_2) = (\mathrm{Compress}_{d_u}(u), \mathrm{Compress}_{d_v}(v))$.
3. Giải mã $(c_1, c_2)$: đặt $u' = \mathrm{Decompress}_{d_u}(c_1)$ và $v' = \mathrm{Decompress}_{d_v}(c_2)$, tính $w = v' - s u'^{\mathsf T}$, và trả về $\mathrm{Compress}_1(w)$.
:::

Ở đây $y t^{\mathsf T} = \sum_j y_j t_j$ và $s u'^{\mathsf T} = \sum_i s_i u'_i$ là các tổng của các tích trong $R_q$. FIPS 203 viết các vectơ thành cột, theo ký hiệu của tiêu chuẩn là $t = \hat A s + e$, nên ma trận của tiêu chuẩn là $A^{\mathsf T}$ của chúng ta. Ba bộ tham số của tiêu chuẩn là ML-KEM-512, ML-KEM-768 và ML-KEM-1024:

| Bộ | $k$ | $\eta_1$ | $\eta_2$ | $d_u$ | $d_v$ |
|---|---|---|---|---|---|
| ML-KEM-512 | 2 | 3 | 2 | 10 | 4 |
| ML-KEM-768 | 3 | 2 | 2 | 10 | 4 |
| ML-KEM-1024 | 4 | 2 | 2 | 11 | 5 |

Đây là các giá trị của Bảng 2 trong FIPS 203 [@fips203]. Lược đồ khác hệ mã hóa Regev (@def:latw-regev) ở ba điểm. Các phần tử nằm trong $R_q$, nên một bản mã mang 256 bit. Vectơ $x \in \{0, 1\}^m$ trở thành vectơ nhỏ $y$, với các lỗi mới $e_1$ và $e_2$, nên ma trận là ma trận vuông, và chứng minh dưới đây dùng module-LWE hai lần thay cho bổ đề băm phần dư. Và bản mã được làm tròn, việc này tiết kiệm byte với cái giá là thêm nhiễu.

## Giải mã đúng

Gọi $c_u = u' - u$ và $c_v = v' - v$ là các lỗi làm tròn, với các hệ số được lấy giữa $-q/2$ và $q/2$. Vì $t = sA + e$, ta có $y t^{\mathsf T} = y A^{\mathsf T} s^{\mathsf T} + y e^{\mathsf T}$ và $s u^{\mathsf T} = s A y^{\mathsf T} + s e_1^{\mathsf T}$. Hai tích với $A$ là cùng một phần tử của $R_q$, vì $R_q$ giao hoán. Vậy
$$ w = v' - s u'^{\mathsf T} = \lceil q/2 \rfloor m + N , \qquad N = e y^{\mathsf T} - s (e_1 + c_u)^{\mathsf T} + e_2 + c_v . $$ {#eq:pqcs-noise}
Nhiễu $N$ là một tổng của các tích của các đa thức nhỏ và các lỗi làm tròn.

::: proposition prop:pqcs-correctness (K-PKE giải mã đúng)
(a) Cho $q$ lẻ. Nếu mỗi hệ số $N_i$ của nhiễu trong @eq:pqcs-noise, được lấy giữa $-q/2$ và $q/2$, thỏa mãn $\lvert N_i \rvert < q/4 - \frac12$, thì phép giải mã trả về $m$. Với $q = 3329$, điều kiện là $\lvert N_i \rvert \le 831$.

(b) Với ML-KEM-512, ML-KEM-768 và ML-KEM-1024, xác suất để một lần mở gói thất bại là $2^{-138.8}$, $2^{-164.8}$ và $2^{-174.8}$ [@fips203, Bảng 1]. Các giá trị này đúng với xác suất lấy trên các lựa chọn ngẫu nhiên của các khóa và của lần đóng gói, theo lập luận kinh nghiệm rằng các hàm băm hoạt động như các hàm ngẫu nhiên.
:::

::: proof
(a) Hệ số $i$ của $w$ là $x = \lceil q/2 \rfloor m_i + N_i \bmod q$, và $\lceil q/2 \rfloor = (q + 1)/2$ vì $q$ lẻ. Lấy $x$ trong $\{0, \dots, q - 1\}$. Khi đó $\mathrm{Compress}_1(x) = \lfloor 2x/q + \frac12 \rfloor \bmod 2$, giá trị này bằng $1$ khi $q/4 \le x < 3q/4$ và bằng $0$ trong các trường hợp còn lại, vì $2x/q + \frac12 < \frac52$.

Cho $m_i = 0$. Nếu $N_i \ge 0$, thì $x = N_i < q/4$. Nếu $N_i < 0$, thì $x = q + N_i > 3q/4$. Trong cả hai trường hợp, đầu ra là $0$.

Cho $m_i = 1$. Khi đó $x = (q + 1)/2 + N_i$, và các cận của $N_i$ cho $q/4 < x < 3q/4$, nên đầu ra là $1$. Với $q = 3329$, ta có $q/4 - \frac12 = 831.75$.

(b) Đây là phép tính của FIPS 203 và các nguồn của tiêu chuẩn, ở đây ta không lặp lại đầy đủ phép tính này. Đoạn văn sau chứng minh này trình bày phương pháp của phép tính đó.
:::

Phương pháp đằng sau (b) là một tích chập của các phân phối nhỏ. Cố định một hệ số của $N$. Một hệ số của $e y^{\mathsf T}$ là một tổng của $kn$ tích $\pm e_{j,a} y_{j,b}$, và trong tổng đó mỗi hệ số của $e$ và của $y$ xuất hiện một lần. Vậy hệ số này là một tổng của $kn$ tích độc lập của hai giá trị có phân phối $B_{\eta_1}$. Điều tương tự đúng với $s(e_1 + c_u)^{\mathsf T}$ nếu ta xem các lỗi làm tròn là độc lập với mọi thứ khác. Đó là lập luận kinh nghiệm: $u$ và $v$ gần với phân phối đều, và khi đó $c_u$ và $c_v$ có phân phối của $\mathrm{Decompress}_d(\mathrm{Compress}_d(x)) - x$ với $x \in \mathbb{Z}_q$ phân phối đều. Khi đó phân phối của một hệ số của $N$ là tích chập của các phân phối này. Một lần giải mã chỉ thất bại nếu có một hệ số nào đó với $\lvert N_i \rvert \ge 832$, nên 256 lần phần đuôi của phân phối là một cận trên của xác suất thất bại. @fig:pqcs-noise cho thấy phân phối với ML-KEM-768, và @exr:pqcs-failure-convolution yêu cầu thực hiện phép tính này.

::: figure fig:pqcs-noise {fig=c9-pqcs-noise width=1.0}
Phân phối của một hệ số $N_i$ của nhiễu trong @eq:pqcs-noise với ML-KEM-768, theo thang lôgarit, được tính bằng tích chập theo lập luận kinh nghiệm ở trên. Các dải tô bóng là các giá trị $\lvert N_i \rvert \ge 832$ có thể làm cho phép giải mã thất bại. Chương trình tính được rằng 256 lần khối lượng xác suất của các dải này là $2^{-164.8}$, đúng giá trị của FIPS 203.
:::

Các lỗi làm tròn chiếm ưu thế. Với $d_v = 4$, lỗi $c_v$ nhận các giá trị có giá trị tuyệt đối đến $104$, trong khi các số hạng tích là các tổng của nhiều số nhỏ, có độ phân tán vào khoảng $\sqrt{kn}$ lần độ lớn của chính các số đó. Các tham số $d_u$ và $d_v$ đánh đổi số byte lấy nhiễu.

::: example ex:pqcs-toy-kpke (Một K-PKE thu nhỏ với $n = 4$)
Lấy $n = 4$, $q = 97$, $k = 2$, $\eta_1 = \eta_2 = 1$, $d_u = 4$ và $d_v = 2$. Ta viết $(c_0, c_1, c_2, c_3)$ thay cho $c_0 + c_1 X + c_2 X^2 + c_3 X^3$. Ma trận $A$ có các phần tử $a_{11} = (30, 38, 13, 92)$, $a_{12} = (50, 61, 19, 11)$, $a_{21} = (8, 2, 51, 70)$ và $a_{22} = (37, 7, 28, 66)$.

Khóa: $s = (-X^3, -X^2)$ và $e = (0, -X^2)$. Khi đó $t_1 = s_1 a_{11} + s_2 a_{21} + e_1$. Ở đây $-X^3 a_{11} = 38 + 13X + 92X^2 - 30X^3$ và $-X^2 a_{21} = 51 + 70X - 8X^2 - 2X^3$, nên $t_1 = (89, 83, 84, 65)$ theo môđun 97. Tương tự, $t_2 = (89, 85, 70, 40)$.

Mã hóa $m = (1, 0, 1, 1)$, với $\lceil 97/2 \rfloor = 49$: rút $y = (1, 1 - X^2)$, $e_1 = (-1, 1 + X + X^3)$ và $e_2 = 1$. Khi đó $u_1 = (1, 13, 79, 42)$, $u_2 = (74, 76, 42, 33)$ và $v = (7, 14, 17, 69)$. Phép nén với $d_u = 4$ và $d_v = 2$ cho $c_1 = ((0, 2, 13, 7), (12, 13, 7, 5))$ và $c_2 = (0, 1, 1, 3)$, tổng cộng $32 + 8 = 40$ bit.

Giải mã: $u'_1 = (0, 12, 79, 42)$, $u'_2 = (73, 79, 42, 30)$ và $v' = (0, 24, 24, 73)$. Khi đó $s_1 u'_1 + s_2 u'_2 = (54, 109, -31, -79)$, và $w = v' - (54, 109, -31, -79) = (43, 12, 55, 55)$ theo môđun 97. Các giá trị từ 25 đến 72 cho bit 1, nên đầu ra là $(1, 0, 1, 1) = m$.

Nhiễu là $N = w - 49m = (-6, 12, 6, 6)$, nằm sâu bên trong miền $\lvert N_i \rvert \le 23$. Các phần của nhiễu là $e y^{\mathsf T} = (-1, 0, -1, 0)$, $s(e_1 + c_u)^{\mathsf T} = (-1, -2, 0, -2)$, $e_2 = (1, 0, 0, 0)$ và $c_v = (-7, 10, 7, 4)$, nên phép làm tròn $v$ cho phần lớn nhất. Với các tham số rất nhỏ này, phương pháp của @fig:pqcs-noise cho một xác suất thất bại vào khoảng $0.0018$ cho mỗi thông điệp.
:::

## Độ an toàn trước tấn công chọn bản rõ

Trò chơi là trò chơi của @def:rsac-pke-security, với các thông điệp trong $\{0, 1\}^{256}$. Có hai trường hợp của module-LWE (@def:pqcs-module-lwe) tham gia, cả hai đều có bí mật nhỏ. Trường hợp thứ nhất là $\mathrm{MLWE}_{n, k, q, \psi, \chi, m}$ với $\psi = \chi = B_{\eta_1}$ và $m = k$ mẫu. Trường hợp thứ hai có phân phối bí mật $\psi = B_{\eta_1}$, phân phối lỗi $\chi = B_{\eta_2}$ và $m = k + 1$ mẫu.

::: theorem thm:pqcs-pke-secure (K-PKE che giấu thông điệp)
Với mọi kẻ tấn công $\mathcal{A}$ chống lại K-PKE trong trò chơi chọn bản rõ, có các thuật toán $\mathcal{B}_0$ cho trường hợp thứ nhất và $\mathcal{B}_1$ cho trường hợp thứ hai, mỗi thuật toán chạy $\mathcal{A}$ một lần và thực hiện thêm $O(k^2 n^2)$ phép toán theo môđun $q$, sao cho
$$ \mathrm{Adv}^{\mathrm{cpa}}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{B}_0) + \mathrm{Adv}(\mathcal{B}_1) . $$
:::

::: proof
Xét ba trò chơi. Mỗi trò chơi rút $\beta \leftarrow \{0, 1\}$, đưa một khóa công khai cho $\mathcal{A}$, nhận $m_0$ và $m_1$, đưa ra một bản mã thách đấu, và nhận câu trả lời $\beta'$. Gọi $p_i$ là xác suất của $\beta' = \beta$ trong trò chơi $i$.

- Trò chơi 0 là trò chơi thật. Khóa là $(A, t)$ với $t = sA + e$, và bản mã thách đấu là bản mã của $m_\beta$.
- Trò chơi 1 giống như vậy, nhưng $t$ có phân phối đều trong $R_q^k$, độc lập với $A$.
- Trò chơi 2 giống trò chơi 1, nhưng $u$ và $v$ có phân phối đều trong $R_q^k$ và $R_q$, và bản mã thách đấu là $(\mathrm{Compress}_{d_u}(u), \mathrm{Compress}_{d_v}(v))$.

Từ trò chơi 0 đến trò chơi 1. Thuật toán $\mathcal{B}_0$ nhận $(A, b)$, một đầu vào của trường hợp thứ nhất, với $b \in R_q^k$. Thuật toán $\mathcal{B}_0$ đưa $(A, b)$ cho $\mathcal{A}$ làm khóa công khai. Thuật toán rút $\beta$, mã hóa $m_\beta$ dưới $(A, b)$ theo @def:pqcs-k-pke, và trả về $1$ nếu $\mathcal{A}$ trả lời $\beta$. Nếu $b = sA + e$ với $s$ và $e$ rút từ $B_{\eta_1}$, thì $\mathcal{A}$ thấy trò chơi 0. Nếu $b$ có phân phối đều, thì $\mathcal{A}$ thấy trò chơi 1. Vậy $\lvert p_0 - p_1 \rvert = \mathrm{Adv}(\mathcal{B}_0)$.

Từ trò chơi 1 đến trò chơi 2. Thuật toán $\mathcal{B}_1$ nhận $(A', b')$ với $A' \in R_q^{k \times (k+1)}$ và $b' \in R_q^{k+1}$, một đầu vào của trường hợp thứ hai. Thuật toán $\mathcal{B}_1$ lấy $A^{\mathsf T}$ là $k$ cột đầu tiên của $A'$ và $t^{\mathsf T}$ là cột cuối cùng, và đưa $(A, t)$ cho $\mathcal{A}$. Vì $A'$ có phân phối đều, $A$ và $t$ có phân phối đều và độc lập, như trong trò chơi 1. Thuật toán rút $\beta$, tách $b' = (u, v_0)$ với $u \in R_q^k$, và đặt $v = v_0 + \lceil q/2 \rfloor m_\beta$. Bản mã thách đấu là $(\mathrm{Compress}_{d_u}(u), \mathrm{Compress}_{d_v}(v))$, và $\mathcal{B}_1$ trả về $1$ nếu $\mathcal{A}$ trả lời $\beta$.

Nếu $b' = y A' + (e_1, e_2)$ với $y$ rút từ $B_{\eta_1}$ và $e_1$, $e_2$ rút từ $B_{\eta_2}$, thì $u = y A^{\mathsf T} + e_1$ và $v_0 = y t^{\mathsf T} + e_2$. Đây là các giá trị của @eq:pqcs-kpke-enc, nên $\mathcal{A}$ thấy trò chơi 1. Nếu $b'$ có phân phối đều, thì $u$ có phân phối đều, và $v$ có phân phối đều vì việc cộng thêm một giá trị cố định giữ nguyên phân phối đều trên $R_q$. Vậy $\mathcal{A}$ thấy trò chơi 2, và $\lvert p_1 - p_2 \rvert = \mathrm{Adv}(\mathcal{B}_1)$.

Trong trò chơi 2, không có gì mà $\mathcal{A}$ thấy phụ thuộc vào $\beta$: khóa có phân phối đều, và bản mã thách đấu là một hàm của $u$ và $v$ phân phối đều đã được rút mà không dùng $\beta$. Vậy $p_2 = \frac12$. Khi đó
$$ \mathrm{Adv}^{\mathrm{cpa}}(\mathcal{A}) = \Big\lvert p_0 - \tfrac12 \Big\rvert \le \lvert p_0 - p_1 \rvert + \lvert p_1 - p_2 \rvert = \mathrm{Adv}(\mathcal{B}_0) + \mathrm{Adv}(\mathcal{B}_1) . $$
Mỗi thuật toán $\mathcal{B}_j$ tính nhiều nhất là $k^2 + k$ tích trong $R_q$, mỗi tích gồm $n^2$ phép nhân trong $\mathbb{Z}_q$ theo @eq:pqcs-negacyclic, và hai phép làm tròn.
:::

Chứng minh này là chứng minh của @thm:latw-regev-secure, với bổ đề băm phần dư được thay bằng một lần dùng thứ hai của giả thiết. Lyubashevsky, Peikert và Regev đã đưa ra chứng minh ở dạng này cho $k = 1$, như là “hai ứng dụng dễ dàng của tính giả ngẫu nhiên của ring-LWE” [@lpr2013]. Phép làm tròn không đóng vai trò gì trong độ an toàn. Phép làm tròn là một hàm công khai của bản mã, nên mọi kẻ tấn công chống lại lược đồ có làm tròn cũng là một kẻ tấn công chống lại lược đồ không làm tròn.

FIPS 203 không rút trực tiếp $A$, $s$, $e$, $y$, $e_1$ và $e_2$. Tiêu chuẩn khai triển $A$ từ một hạt giống công khai $\rho$ gồm 32 byte bằng SHAKE128, và khai triển các phần tử nhỏ từ các hạt giống bí mật bằng SHAKE256. Khi đó định lý cần các hàm này hoạt động như các hàm ngẫu nhiên. Những người thiết kế phát biểu cận với giả thiết này và thêm một số hạng cho hàm giả ngẫu nhiên [@kyberspec2021, Định lý 1].

::: pitfall pit:pqcs-k-pke-cca (K-PKE cần phép biến đổi)
K-PKE là dễ uốn, giống như hệ mã hóa Regev (@pit:latw-regev-malleable). Việc cộng $2^{d_v - 1}$ theo môđun $2^{d_v}$ vào hệ số $i$ của $c_2$ làm $v'$ ở hệ số đó dịch đi khoảng $q/2$, và việc này lật bit $i$ của thông điệp, trừ khi xảy ra một trường hợp có xác suất rất nhỏ. Tệ hơn nữa, một câu trả lời cho biết một bản mã đã bị thay đổi có còn giải mã ra cùng thông điệp hay không sẽ làm lộ khóa từng bit một, như @prop:pqcs-reaction-attack chỉ ra cho một lược đồ thu nhỏ. FIPS 203 nói rằng K-PKE “không được dùng như một lược đồ mật mã độc lập” [@fips203, Mục 3.3]. Lược đồ này chỉ được phê duyệt bên trong ML-KEM.
:::

## Cơ chế

**ML-KEM** của FIPS 203 là K-PKE cùng với các hạt giống, một định dạng byte cố định, và phép biến đổi của @sec:pqcs-fo. Ký hiệu $\mathbb{B}$ là tập các byte. Các hàm băm là SHA3-256 cho $H$, SHA3-512 cho $G$ với đầu ra được tách thành hai nửa 32 byte, và 32 byte đầu tiên của SHAKE256 trên $x$ cho $J(x)$ [@fips203, Mục 4.1]. Mọi tích trong $R_q$ được thực hiện trong miền đã biến đổi của @sec:pqcs-ntt, và $\mathrm{NTT}$ là ánh xạ của @prop:pqcs-kyber-split.

::: algorithm alg:pqcs-ml-kem (ML-KEM)
Sinh khóa, không có đầu vào.

1. Rút $d, z \in \mathbb{B}^{32}$. Đặt $(\rho, \sigma) = G(d \,\|\, k)$, trong đó $k$ là một byte.
2. Với $0 \le i, j < k$, gọi $\hat a_{ij}$ là đầu ra của SampleNTT$(\rho \,\|\, i \,\|\, j)$, tức là biến đổi của một phần tử phân phối đều của $R_q$ do SHAKE128 tạo ra [@fips203, Thuật toán 7].
3. Rút $s$ và $e$ từ $B_{\eta_1}$ với các bit SHAKE256$(\sigma \,\|\, N)$ cho $N = 0, 1, \dots, 2k - 1$. Tính $\hat t = \mathrm{NTT}(sA + e)$ trong miền đã biến đổi.
4. Đặt $ek = \mathrm{ByteEncode}_{12}(\hat t) \,\|\, \rho$ và $dk = \mathrm{ByteEncode}_{12}(\mathrm{NTT}(s)) \,\|\, ek \,\|\, H(ek) \,\|\, z$. Trả về $(ek, dk)$.

Đóng gói với $ek$.

5. Kiểm tra rằng $ek$ có $384k + 32$ byte và các số của khóa này nhỏ hơn $q$.
6. Rút $m \in \mathbb{B}^{32}$. Đặt $(K, r) = G(m \,\|\, H(ek))$.
7. Mã hóa $m$ dưới $ek$ theo @def:pqcs-k-pke, với $A$ lấy từ $\rho$ như ở bước 2 và với $y$, $e_1$, $e_2$ được rút bằng các bit SHAKE256$(r \,\|\, N)$ cho $N = 0, \dots, 2k$. Viết kết quả thành $c = \mathrm{ByteEncode}_{d_u}(c_1) \,\|\, \mathrm{ByteEncode}_{d_v}(c_2)$. Trả về $(K, c)$.

Mở gói $c$ với $dk$.

8. Kiểm tra độ dài của $c$ và $dk$, và kiểm tra rằng bản sao của $H(ek)$ trong $dk$ là đúng.
9. Giải mã $c$ thành $m'$. Đặt $(K', r') = G(m' \,\|\, H(ek))$ và $\bar K = J(z \,\|\, c)$.
10. Mã hóa lại $m'$ với các lựa chọn ngẫu nhiên $r'$, được $c'$. Nếu $c' \ne c$, trả về $\bar K$. Trong trường hợp còn lại, trả về $K'$.
:::

Thuật toán này đi theo các Thuật toán 13 đến 21 của FIPS 203, viết bằng ký hiệu của chúng ta [@fips203]. Ở bước 2, tiêu chuẩn gọi phần tử này là $\hat A[j, i]$ của ma trận của tiêu chuẩn, vì ma trận của tiêu chuẩn là $A^{\mathsf T}$ của chúng ta. Ánh xạ $\mathrm{ByteEncode}_d$ viết mỗi hệ số trong 256 hệ số của một đa thức bằng $d$ bit, bit thấp nhất trước, nên một đa thức chiếm $32d$ byte. Các bước 9 và 10 là lần mã hóa thứ hai và việc bác bỏ ngầm của @def:pqcs-fo. Chỉ một hàm băm $G$ cho cả khóa lẫn các lựa chọn ngẫu nhiên, trong khi @def:pqcs-fo dùng hai hàm băm $H$ và $G$. Tiêu chuẩn yêu cầu kết quả của phép so sánh ở bước 10 phải được giữ bí mật [@fips203, Mục 6.3]. Một chương trình Go cho thuật toán nằm trong `examples/C9/postquantum/mlkem.go`. Với ML-KEM-768 và ML-KEM-1024, chương trình cho cùng các khóa, bản mã và khóa chung từ cùng các hạt giống như gói `crypto/mlkem` của thư viện Go.

::: example ex:pqcs-ml-kem-768-bytes (Các byte của ML-KEM-768)
Với ML-KEM-768, ta có $k = 3$, $d_u = 10$ và $d_v = 4$. Một số theo môđun $q = 3329$ chiếm 12 bit.

- Khóa đóng gói: $\hat t$ có $3 \cdot 256 = 768$ số 12 bit, tức là $768 \cdot 12/8 = 1152$ byte. Cùng với hạt giống $\rho$ gồm 32 byte, khóa có $1184$ byte.
- Bản mã: $c_1$ có $768$ số $d_u = 10$ bit, tức là $960$ byte. Phần $c_2$ có $256$ số $d_v = 4$ bit, tức là $128$ byte. Bản mã có $1088$ byte.
- Khóa mở gói: $\mathrm{NTT}(s)$ chiếm $1152$ byte, rồi đến $ek$, $H(ek)$ và $z$, tức là $1152 + 1184 + 32 + 32 = 2400$ byte.
- Khóa chung $K$ có $32$ byte.

Tổng quát, $\lvert ek \rvert = 384k + 32$, $\lvert c \rvert = 32(d_u k + d_v)$ và $\lvert dk \rvert = 768k + 96$. Đây là các giá trị của Bảng 3 trong FIPS 203 [@fips203]. Nếu không làm tròn, bản mã sẽ chứa $1024$ số 12 bit, tức là $1536$ byte.
:::

::: check chk:pqcs-ml-kem
1. Đếm số byte của một bản mã ML-KEM-512 từ các tham số của bộ này.
2. Trong @ex:pqcs-toy-kpke, phép $\mathrm{Compress}_1$ cho bit nào với các giá trị 24 và 25?
3. Trong chứng minh của @thm:pqcs-pke-secure, vì sao $\mathcal{B}_1$ tạo được bản mã thách đấu mà không cần bí mật $y$?
:::
