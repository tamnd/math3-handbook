---
title: "Lời giải"
source: content/C9-cryptography/11-post-quantum/solutions.md
source_hash: "f6f73126"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pqcs-opening
1. Ở đây $x = 10$ và $y = 5$, nên có vấn đề khi $15 > z$, tức là với mọi $z$ dưới 15 năm.
2. Phép kiểm tra năm 2025 diễn ra khi chưa ai có thể giả mạo, nên vào lúc đó nó đã cho thấy rằng chủ của khóa đã ký. Một kẻ giả mạo về sau không thể thay đổi sự kiện đã qua đó. Bản mã của năm 2025 thì khác: một bản sao được giữ từ năm 2025 có thể bị giải mã vào năm 2040.
3. Hạng 3.
:::

::: answer chk:pqcs-module-lwe
1. Ta có $X^3 (1 + X) = X^3 + X^4 = -1 + X^3$, tức là $16 + X^3$.
2. Các cột là các vectơ của $a$, $Xa$, $X^2 a$ và $X^3 a = -2 + X^3$, nên
$$ M_a = \begin{pmatrix} 1 & 0 & 0 & -2 \\ 2 & 1 & 0 & 0 \\ 0 & 2 & 1 & 0 \\ 0 & 0 & 2 & 1 \end{pmatrix} . $$
3. Nếu $z^8 = -1$ thì $z^{16} = 1$ và $z^8 \ne 1$, nên cấp của $z$ là ước của 16 nhưng không là ước của 8, và cấp đó bằng 16. Ngược lại, nếu $z$ có cấp 16 thì $z^8$ có cấp 2, nên $z^8 = -1$. Cả hai tập đều có 8 phần tử.
4. Ma trận $A$ có $km = 4$ phần tử trong $R_q$, và mỗi phần tử được xác định bởi $n = 4$ hệ số của nó, nên 16 số xác định ma trận này. Ma trận $\bar A$ có cỡ $kn \times mn = 8 \times 8$, nên có 64 phần tử.
:::

::: answer chk:pqcs-ntt
1. Đa thức $X^{64} + 1$ là $\Phi_{128}$, và đa thức này phân tích được thành các nhân tử bậc nhất theo môđun $q$ khi và chỉ khi $q \equiv 1 \pmod{128}$. Số dư của 17, 97, 193 và 257 theo môđun 128 là 17, 97, 65 và 1. Vậy chỉ có 257 thỏa mãn.
2. Thuật toán tốn $(1024/2) \log_2 1024 = 512 \cdot 10 = 5120$ phép nhân.
3. Với $j = 3$, các lũy thừa $\psi^{-6i}$ là $1, 4, 16, 13$. Tổng là $4 \cdot 1 + 0 \cdot 4 + 15 \cdot 16 + 2 \cdot 13 = 270 \equiv 15$. Thừa số là $n^{-1} \psi^{-3} = 13 \cdot 9^3 \equiv 8$, và $8 \cdot 15 = 120 \equiv 1$. Kết quả này là hệ số của $X^3$ trong $1 + 6X + X^3$.
:::

::: answer chk:pqcs-ml-kem
1. Với ML-KEM-512 ta có $k = 2$, $d_u = 10$ và $d_v = 4$. Phần $c_1$ có $2 \cdot 256 = 512$ số 10 bit, nên chiếm 640 byte, và phần $c_2$ có 256 số 4 bit, nên chiếm 128 byte. Bản mã có $768 = 32(10 \cdot 2 + 4)$ byte.
2. Ta có $\mathrm{Compress}_1(24) = \lfloor 48/97 + \frac12 \rfloor \bmod 2 = 0$, vì $48/97 + \frac12 < 1$. Và $\mathrm{Compress}_1(25) = 1$, vì $1 \le 50/97 + \frac12 < 2$. Điều này khớp với khoảng từ 25 đến 72 trong ví dụ.
3. Đầu vào của bài toán cho $\mathcal{B}_1$ các giá trị $u$ và $v_0$, và các giá trị này đã chứa $y$. Thuật toán chỉ cộng thêm $\lceil q/2 \rfloor m_\beta$ rồi nén, và cả hai bước đều là các hàm công khai không cần bí mật nào.
:::

::: answer chk:pqcs-fo
1. Số hạng $2Q\delta$ có mặt vì lược đồ có thể thất bại, và số hạng $Q/(\lvert \mathcal{M} \rvert - 1)$ có mặt vì tập các thông điệp có thể nhỏ.
2. Cặp này là $(1925, 1150)$, bản mã của $530$ với các đồng xu $458$. Cặp này giải mã thành $1150 \cdot 1925^{-123} \equiv 530$. Lần mã hóa thứ hai cho $(1777, 930)$, khác với cặp đó, nên phép mở gói trả về $H'(s, (1925, 1150))$.
3. Khoảng $2^{64}/2^{256} = 2^{-192}$.
:::

::: answer chk:pqcs-ml-dsa
1. Người ký giữ $z$ khi $\lvert z \rvert \le 20 - 5 = 15$, nên các câu trả lời được giữ có phân phối đều trên $\{-15, \dots, 15\}$. Một lần thử qua được với xác suất $31/41$.
2. Mỗi câu trả lời có trung bình $c s = 2$, nên trung bình của các câu trả lời có giá trị kỳ vọng bằng 2.
3. Điều kiện không được thỏa mãn với $z = -7$ và $v = 2$, vì $-9 \notin Y$. Vậy câu trả lời $-7$ không bao giờ xuất hiện với khóa $s = 2$, còn với $s = -1$ thì nó xuất hiện, từ số dùng một lần $-6$. Câu trả lời được giữ sẽ cho thấy khóa nào được dùng.
4. Ở đây $k = 6$, nên khóa có $32 + 32 \cdot 6 \cdot 10 = 1952$ byte. Nếu chứa toàn bộ $t$ thì khóa có $32 + 32 \cdot 6 \cdot 23 = 4448$ byte.
:::

::: answer chk:pqcs-slh
1. Ở đây $n = 32$, nên có $\mathrm{len} = 67$ dây, và một chữ ký dùng một lần có $67 \cdot 32 = 2144$ byte.
2. Đó là cây $2 \cdot 4 + 3 = 11$ của tầng 0.
3. Một chữ ký FORS cho thấy một giá trị bí mật của mỗi cây, trong số $t$ giá trị. Một chữ ký giả mạo cần các giá trị đã lộ ra phủ hết $k$ số của một thông điệp mới, và điều đó khó xảy ra sau vài chữ ký. Một chữ ký Winternitz thứ hai trên một giá trị băm mới cho thấy mỗi dây tại một vị trí thứ hai. Mọi bước sau của một dây đều suy ra được từ vị trí thấp hơn, nên kẻ giả mạo có thể ký mọi giá trị băm mà các chữ số, kể cả tổng kiểm tra, đều lớn hơn hoặc bằng các giá trị nhỏ nhất này. Tổng kiểm tra chỉ ngăn được việc giả mạo này khi khóa đã ký đúng một lần.
:::

::: answer chk:pqcs-next
1. Lược đồ mới có thể bị phá bởi một tấn công dùng máy tính thông thường, như Rainbow và SIDH đã bị phá. Khi cả hai bí mật cùng đi vào phép suy ra khóa, các khóa vẫn giữ được bí mật chừng nào một trong hai phép trao đổi còn đứng vững.
2. Tổng là $1216 + 1120 = 2336$ byte, trong đó $32 + 32 = 64$ byte đến từ X25519.
3. Falcon là lược đồ chữ ký, xây dựng trên các dàn có cấu trúc. HQC là một cơ chế đóng gói khóa, xây dựng trên các mã sửa lỗi.
:::

::: answer chk:pqcs-link-d5
1. Ma trận $P^{-1}$ là một ma trận hoán vị, nên $e P^{-1}$ có các tọa độ của $e$ ở các vị trí khác. Số các số 1 không thay đổi.
2. Bản mã đó là $y + g_1$, trong đó $g_1$ là hàng đầu tiên của $G'$. Vectơ này bằng $(m + (1, 0, \dots, 0)) G' + e$.
3. @prop:lcod-hard là một phát biểu về trường hợp xấu nhất, với một ma trận là một phần của đầu vào. Lược đồ cần việc giải mã là khó với ma trận $G'$ của một mã Goppa được che giấu và với các lỗi ngẫu nhiên. Lược đồ cũng cần $G'$ trông giống một ma trận ngẫu nhiên.
4. Ta có $sA = (4, 8, 12) \equiv (4, 1, 5)$, nên $b = (5, 1, 4)$ theo môđun 7. Cả hai hàng của $H$ đều trực giao với $(1, 2, 3)$, vì $5 + 2 = 7$ và $4 + 3 = 7$, và hai cột cuối của $H$ tạo thành ma trận đơn vị, nên $H$ có hạng 2. Vậy $H$ là một ma trận kiểm tra chẵn lẻ của mã $C_A$, một mã $[3, 1]_7$. Khi đó $H b^{\mathsf T} = (26, 24)^{\mathsf T} \equiv (5, 3)^{\mathsf T}$, và ta cũng có $H e^{\mathsf T} = (5, 3)^{\mathsf T}$. Lỗi có trọng số Hamming 2 trên 3, nhưng các tọa độ của nó nhỏ.
:::

## Bài tập

::: solution exr:pqcs-multiply
1. Tích trong $\mathbb{Z}_{17}[X]$ là $3 + X + 12X^2 + 9X^3 + X^4 + 8X^5 + 2X^6$. Với $X^4 = -1$, $X^5 = -X$ và $X^6 = -X^2$, tích này bằng $(3 - 1) + (1 - 8) X + (12 - 2) X^2 + 9X^3$, nên $ab = 2 + 10X + 10X^2 + 9X^3$.
2. Phần tử ở hàng $k$ và cột $j$ là $a_{k-j}$ khi $k \ge j$ và là $-a_{4+k-j}$ khi $k < j$, với $(a_0, a_1, a_2, a_3) = (3, 1, 0, 2)$:
$$ M_a = \begin{pmatrix} 3 & -2 & 0 & -1 \\ 1 & 3 & -2 & 0 \\ 0 & 1 & 3 & -2 \\ 2 & 0 & 1 & 3 \end{pmatrix}, \qquad M_a \begin{pmatrix} 1 \\ 0 \\ 4 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 \\ -7 \\ 10 \\ 9 \end{pmatrix} . $$
Vì $-7 \equiv 10$, vectơ thu được là vectơ của $ab$.
3. Ta có $X \cdot (-X^3) = -X^4 = 1$. Vậy $X$ là một phần tử khả nghịch, với nghịch đảo $-X^3 = 16 X^3$.
:::

::: solution exr:pqcs-transform
Các giá trị của $1 + X$ tại $2, 8, 15, 9$ là $3, 9, 16, 10$, và các giá trị của $X$ là $2, 8, 15, 9$. Theo @thm:pqcs-ntt, $\mathrm{NTT}(X + X^2) = \mathrm{NTT}(1 + X) \odot \mathrm{NTT}(X) = (6, 72, 240, 90) \equiv (6, 4, 2, 5)$.

Với phép biến đổi ngược, $n^{-1} = 13$, $\psi^{-1} = 9$ và $\psi^{-2} = 13$. Với $j = 0, 1, 2, 3$, các lũy thừa $\psi^{-2ij}$, với $i = 0, \dots, 3$, là $(1, 1, 1, 1)$, $(1, 13, 16, 4)$, $(1, 16, 1, 16)$ và $(1, 4, 16, 13)$. Các tổng $\sum_i \hat a_i \psi^{-2ij}$ là $17$, $6 + 52 + 32 + 20 = 110$, $6 + 64 + 2 + 80 = 152$ và $6 + 16 + 32 + 65 = 119$. Theo môđun 17, các tổng này là $0, 8, 16, 0$. Các thừa số $n^{-1} \psi^{-j}$ là $13, 15, 16, 8$. Vậy các hệ số là $0$, $15 \cdot 8 = 120 \equiv 1$, $16 \cdot 16 = 256 \equiv 1$ và $0$, và đa thức là $X + X^2$.
:::

::: solution exr:pqcs-ml-kem-1024-bytes
- Khóa đóng gói: vectơ $\hat t$ có $4 \cdot 256 = 1024$ số 12 bit, nên chiếm $1536$ byte. Cùng với $\rho$, khóa có $1568$ byte.
- Bản mã: phần $c_1$ có $1024$ số $11$ bit, nên chiếm $1408$ byte, và phần $c_2$ có $256$ số $5$ bit, nên chiếm $160$ byte. Bản mã có $1568$ byte.
- Khóa mở gói: $1536 + 1568 + 32 + 32 = 3168$ byte.

Các số này là các giá trị trong Bảng 3 của FIPS 203 [@fips203]. Với 12 bit cho một hệ số, $u$ và $v$ sẽ chiếm $5 \cdot 256 \cdot 12/8 = 1920$ byte. Vậy phép nén tiết kiệm được $352$ byte của bản mã.
:::

::: solution exr:pqcs-evaluation-at-one
1. Phép lấy giá trị tại 1 là một đồng cấu vành từ $\mathbb{Z}_q[X]$ lên $\mathbb{Z}_q$, và đồng cấu này là toàn ánh vì các hằng số được ánh xạ thành chính chúng. Vì $1^n - 1 = 0$ nên iđêan $(X^n - 1)$ nằm trong hạt nhân của đồng cấu. Vậy $a(1)$ không phụ thuộc vào đại diện của $a$, và ánh xạ này cảm sinh một đồng cấu từ $S_q$ lên $\mathbb{Z}_q$.
2. Áp dụng đồng cấu cho $b = sa + e$. Giá trị $s(1)$ là tổng của $n$ hệ số của $s$, xem như một số nguyên trước khi rút gọn theo môđun $q$. Mỗi hệ số nằm trong $\{-1, 0, 1\}$, nên $\lvert s(1) \rvert \le n$. Điều tương tự đúng với $e(1)$.
3. Ta có thể giả sử $(2n + 1)^2 < q$, vì trong trường hợp ngược lại cận không nói lên điều gì. Khi đó $n < q/2$. Với một cặp $(a, sa + e)$, lấy $\sigma = s(1)$. Khi đó $b(1) - \sigma a(1) = e(1)$ trong $\mathbb{Z}_q$. Vì $\lvert e(1) \rvert \le n < q/2$ nên số nguyên $e(1)$ chính là đại diện căn giữa của nó, và phép kiểm định chấp nhận. Bây giờ cho $u$ có phân phối đều. Với các hệ số $u_1, \dots, u_{n-1}$ cố định, giá trị $u(1)$ bằng $u_0$ cộng một hằng số, nên nó có phân phối đều trên $\mathbb{Z}_q$, và nó độc lập với $a$. Cố định $a$. Phép kiểm định chấp nhận khi và chỉ khi $u(1)$ nằm trong tập $\{\sigma a(1) + t : \lvert \sigma \rvert \le n, \lvert t \rvert \le n\}$, và tập này có nhiều nhất là $(2n + 1)^2$ phần tử. Vậy phép kiểm định chấp nhận với xác suất không vượt quá $(2n + 1)^2/q$.
4. Ta có $(2n + 1)^2/q = 263169/8380417 \approx 0.0314$. Phép kiểm định luôn chấp nhận các cặp thật, và chấp nhận các cặp phân phối đều với xác suất không vượt quá $0.0314$. Vậy lợi thế của nó ít nhất là $0.9686$, và nó cần một phép lấy giá trị và $2n + 1 = 513$ lần thử $\sigma$. Điều tương tự đúng trong mọi vành mà đa thức môđun có nhân tử $X - 1$.
5. Phép kiểm định cần $s(\psi)$ và $e(\psi)$ nhỏ. Bây giờ $e(\psi) = \sum_i e_i \psi^i$, và vì $\psi$ có cấp $2n$ nên $n$ lũy thừa $\psi^0, \dots, \psi^{n-1}$ là các phần tử phân biệt của $\mathbb{Z}_q$, trải ra trên toàn bộ $\mathbb{Z}_q$. Một chương trình đã tính phân phối của $e(\psi)$ với $n = 256$, $q = 8380417$ và nghiệm $\psi = 1753$ của FIPS 204 [@fips204, Mục 2.5], như tích chập của 256 phân phối của các $e_i \psi^i$. Chương trình đã kiểm tra rằng $\psi^{256} = -1$. Trong phạm vi mà chương trình nhìn thấy được, phân phối này là đều trên $\mathbb{Z}_q$: chương trình tìm được khoảng cách khoảng $2 \cdot 10^{-16}$ tới phân phối đều, và đó là sai số của các số dấu phẩy động. Khoảng cách thật nhỏ hơn rất nhiều. Vì $e$ độc lập với $a$ và $s$ nên giá trị $b(\psi) = s(\psi) a(\psi) + e(\psi)$ khi đó có phân phối đều với mỗi $a$. Vậy không có phép kiểm định nào chỉ nhìn $a(\psi)$ và $b(\psi)$ mà phân biệt được hai trường hợp. Nói riêng, một cặp thật qua được phép kiểm định của phần 3 với xác suất nhỏ xấp xỉ như một cặp phân phối đều.
:::

::: solution exr:pqcs-no-512
1. Nhóm $\mathbb{Z}_{3329}^\times$ có $3328 = 2^8 \cdot 13$ phần tử. Theo định lý Lagrange, cấp của mỗi phần tử là ước của 3328, còn $512 = 2^9$ không phải là ước của 3328.
2. Giả sử $x^2 = 17$. Khi đó $x^{256} = 17^{128} = -1$ và $x^{512} = 17^{256} = 1$, theo các phép bình phương trong @sec:pqcs-ntt. Vậy cấp của $x$ là ước của 512 nhưng không là ước của 256, nên cấp đó bằng 512. Điều này mâu thuẫn với phần 1.
3. Các số cần xét là $1 + 512 j$. Với $j = 1, \dots, 14$, các số này có ước nhỏ: $513 = 3^3 \cdot 19$, $1025 = 5^2 \cdot 41$, $1537 = 29 \cdot 53$, $2049 = 3 \cdot 683$, $2561 = 13 \cdot 197$, $3073 = 7 \cdot 439$, $3585 = 3 \cdot 5 \cdot 239$. Ngoài ra $4097 = 17 \cdot 241$, $4609 = 11 \cdot 419$, $5121 = 3^2 \cdot 569$, $5633 = 43 \cdot 131$, $6145 = 5 \cdot 1229$, $6657 = 3 \cdot 7 \cdot 317$ và $7169 = 67 \cdot 107$. Với $j = 15$, không có số nguyên tố nào nhỏ hơn hoặc bằng 87 là ước của $7681$, và $88^2 > 7681$, nên 7681 là số nguyên tố. Vì $7681 \equiv 1 \pmod{512}$ nên @eq:pqcs-linear-split phân tích $X^{256} + 1$ theo môđun 7681 thành 256 nhân tử bậc nhất phân biệt.
:::

::: solution exr:pqcs-kyber-split
Các phép bình phương trong @sec:pqcs-ntt cho $\zeta^{128} = -1$ và $\zeta^{256} = 1$, nên $\zeta$ có cấp 256. @exr:pqcs-no-512 chỉ ra rằng không có phần tử nào có cấp 512.

Hàm $\mathrm{BitRev}_7$ là một hoán vị của $\{0, \dots, 127\}$, nên các số mũ $2\,\mathrm{BitRev}_7(i) + 1$ chạy qua các số lẻ $1, 3, \dots, 255$, mỗi số đúng một lần. Đặt $\gamma_i = \zeta^{2\,\mathrm{BitRev}_7(i) + 1}$. Khi đó $\gamma_i^{128} = (\zeta^{128})^{2\,\mathrm{BitRev}_7(i) + 1} = -1$. Các $\gamma_i$ phân biệt, vì $\zeta$ có cấp 256 và các số mũ là các số phân biệt nhỏ hơn 256. Vậy 128 số $\gamma_i$ là các nghiệm của $Y^{128} + 1$, một đa thức có nhiều nhất là 128 nghiệm trong trường $\mathbb{Z}_q$, và
$$ Y^{128} + 1 = \prod_{i=0}^{127} (Y - \gamma_i) . $$
Đặt $Y = X^2$. Ta được @eq:pqcs-kyber-split, và các nhân tử $X^2 - \gamma_i$ phân biệt vì các $\gamma_i$ phân biệt.

Một đa thức bậc 2 trên một trường là khả quy khi và chỉ khi nó có nghiệm. Giả sử $x^2 = \gamma_i$. Khi đó $x^{256} = \gamma_i^{128} = -1$ và $x^{512} = 1$, nên $x$ có cấp 512, và điều này không thể xảy ra. Vậy mỗi nhân tử là bất khả quy.
:::

::: solution exr:pqcs-tries-one-coefficient
1. Giá trị $y + v$ có phân phối đều trên $2\gamma_1$ số nguyên liên tiếp từ $-\gamma_1 + 1 + v$ đến $\gamma_1 + v$. Điều kiện $\lvert y + v \rvert < \gamma_1 - \beta$ đòi hỏi $y + v$ là một trong $2(\gamma_1 - \beta) - 1$ số nguyên từ $-(\gamma_1 - \beta - 1)$ đến $\gamma_1 - \beta - 1$. Tất cả các số đó đều nằm trong miền giá trị của $y + v$, vì $-\gamma_1 + 1 + v \le -(\gamma_1 - \beta - 1)$ và $\gamma_1 + v \ge \gamma_1 - \beta > \gamma_1 - \beta - 1$. Vậy xác suất là $(2(\gamma_1 - \beta) - 1)/(2\gamma_1)$, bất kể $v$ là bao nhiêu. Tất cả các số nguyên này đều nhỏ hơn $q/2$ rất nhiều, nên giá trị tuyệt đối của $\mathbb{Z}_q$ trùng với giá trị tuyệt đối của $\mathbb{Z}$.
2. Cố định $c$ và $s_1$. Câu thách đấu $c$ có $\tau$ hệ số $\pm 1$, và mỗi hệ số của $s_1$ có giá trị tuyệt đối không vượt quá $\eta$. Vậy mỗi hệ số của $c s_1$ là tổng của $\tau$ số hạng có giá trị tuyệt đối không vượt quá $\eta$, nên có giá trị tuyệt đối không vượt quá $\tau\eta = \beta$. Các hệ số của $y$, gồm $n\ell$ hệ số, độc lập và có phân phối đều. Theo phần 1, mỗi hệ số của $z = y + c s_1$ qua được với cùng một xác suất, độc lập với các hệ số khác. Vậy $p_z = \big((2(\gamma_1 - \beta) - 1)/(2\gamma_1)\big)^{n\ell}$, và điều này đúng với mọi $c$ và $s_1$. Một chương trình dùng phân số chính xác cho các số lần thử trung bình $1/p_z = 1.8468$, $1.6158$, $1.5097$ và $1/p_r = 2.3267$, $3.1674$, $2.5665$ với ML-DSA-44, ML-DSA-65 và ML-DSA-87. Trong cả ba bộ, phép kiểm tra trên $r_0$ tốn nhiều lần thử hơn phép kiểm tra trên $z$. Lý do là $\gamma_2 < \gamma_1$, và $r_0$ có $nk$ hệ số với $k \ge \ell$.
3. Hàm $e^{-x}$ lồi, và $1 - x$ là tiếp tuyến của nó tại $0$. Vậy $1 - x \le e^{-x}$ với mọi số thực $x$. Với $0 \le x \le 1$, cả hai vế đều không âm, và lấy lũy thừa bậc $m$ ta được $(1 - x)^m \le e^{-mx}$. Bây giờ $p_z = (1 - x_1)^{n\ell}$ với $x_1 = (2\beta + 1)/(2\gamma_1) \ge \beta/\gamma_1$, và $p_r = (1 - x_2)^{nk}$ với $x_2 = (2\beta + 1)/(2\gamma_2) \ge \beta/\gamma_2$. Vậy $p_z \le e^{-n\ell\beta/\gamma_1}$ và $p_r \le e^{-nk\beta/\gamma_2}$, và $1/(p_z p_r) \ge e^{n\beta(\ell/\gamma_1 + k/\gamma_2)}$. Cả hai bước của phép xấp xỉ đều làm giá trị nhỏ đi, nên giá trị cho bởi @eq:pqcs-tries nhỏ hơn trung bình của mô hình, như bảng của @sec:pqcs-ml-dsa cho thấy.
:::

::: solution exr:pqcs-slh-sizes
Một chữ ký có ba phần, như trong @sec:pqcs-slh-dsa. Giá trị ngẫu nhiên hóa $R$ có $n$ byte. Chữ ký FORS có, với mỗi cây trong $k$ cây, một giá trị bí mật và một đường đi gồm $a$ giá trị băm, nên có $k(1 + a)\,n$ byte. Chữ ký siêu cây có, với mỗi tầng trong $d$ tầng, một chữ ký dùng một lần gồm $\mathrm{len}$ giá trị và một đường đi gồm $h'$ giá trị băm. Vì $d h' = h$ nên chữ ký siêu cây có $(d \cdot \mathrm{len} + h)\,n$ byte. Mỗi giá trị và mỗi giá trị băm có $n$ byte, và theo @eq:pqcs-len ta có $\mathrm{len} = 2n + 3$. Cộng lại ta được @eq:pqcs-slh-size.

Với 128f ta có $n = 16$ và $\mathrm{len} = 35$, nên $(1 + 33 \cdot 7 + 66 + 22 \cdot 35) \cdot 16 = (1 + 231 + 66 + 770) \cdot 16 = 1068 \cdot 16 = 17088$. Với 256f ta có $n = 32$ và $\mathrm{len} = 67$, nên $(1 + 35 \cdot 10 + 68 + 17 \cdot 67) \cdot 32 = (1 + 350 + 68 + 1139) \cdot 32 = 1558 \cdot 32 = 49856$. Cả hai đều khớp với bảng. Phép kiểm thử `TestSLHSizes` của gói `postquantum` kiểm tra cả sáu bộ.
:::

::: solution exr:pqcs-slh-work
1. Một cây có chiều cao $h'$ có $2^{h'}$ lá, và mỗi lá là khóa công khai của một khóa dùng một lần. Để tính gốc của một cây, ta cần tất cả các lá của cây đó. Một khóa công khai dùng một lần có $\mathrm{len}$ dây, và theo @alg:dsig-winternitz, đầu cuối của một dây là $f^{15}(x_i)$, tốn 15 bước. Vậy $d$ cây tốn $15 \, d \, 2^{h'} \mathrm{len}$ bước. Các chữ ký dùng một lần $f^{a_i}(x_i)$ nằm trên các dây này và không tốn thêm bước nào. Một lần kiểm tra một chữ ký dùng một lần tính $f^{15 - a_i}(\sigma_i)$ cho mỗi dây, và mỗi dây tốn nhiều nhất là 15 bước. Với $d$ tầng, việc này tốn nhiều nhất là $15 \, d \, \mathrm{len}$ bước. Thương của hai số đếm là $2^{h'}$.
2. Một chương trình cho các số sau. Với 128s, với $d = 7$, $h' = 9$ và $\mathrm{len} = 35$, người ký tốn $15 \cdot 7 \cdot 512 \cdot 35 = 1881600$ bước, một lần kiểm tra tốn nhiều nhất là $15 \cdot 7 \cdot 35 = 3675$ bước, và có $14 \cdot 2^{12} = 57344$ lá FORS. Với 128f, với $d = 22$ và $h' = 3$, người ký tốn $15 \cdot 22 \cdot 8 \cdot 35 = 92400$ bước, một lần kiểm tra tốn nhiều nhất là $15 \cdot 22 \cdot 35 = 11550$ bước, và có $33 \cdot 2^6 = 2112$ lá FORS.
3. Bộ 128s có chữ ký ngắn hơn, 7856 byte so với 17088 byte. Với bộ 128f, việc ký nhanh hơn: người ký tốn ít bước dây hơn khoảng 20 lần, và ít lá FORS hơn 27 lần. Theo cách đếm này, phép kiểm tra nhanh hơn với 128s, vì bộ này có 7 tầng chứ không phải 22. Chữ f chỉ việc ký nhanh (fast), và cái giá phải trả là kích thước.
:::

::: solution exr:pqcs-ntt-crt
1. Với $i \ne j$, hiệu $(X - x_j) - (X - x_i) = x_i - x_j$ là một phần tử khác $0$ của trường $\mathbb{Z}_q$, nên nó khả nghịch, và hai iđêan nguyên tố cùng nhau. Tích của các iđêan chính được sinh bởi tích của các phần tử sinh. Vậy tích của các iđêan được sinh bởi $\prod_i (X - x_i) = X^n + 1$, theo @eq:pqcs-linear-split.
2. Phép lấy giá trị tại $x$ là một đồng cấu vành từ $\mathbb{Z}_q[X]$ lên $\mathbb{Z}_q$, và đồng cấu này là toàn ánh vì các hằng số được ánh xạ thành chính chúng. Phép chia cho $X - x$ cho $a = (X - x) h + a(x)$, nên $a(x) = 0$ khi và chỉ khi $X - x$ là ước của $a$. Hạt nhân là $(X - x)$, và theo @thm:rquo-first-isomorphism ta được đẳng cấu.
3. Theo phần 1 và @thm:rcrt-crt, ánh xạ $a \mapsto (a \bmod (X - x_i))_i$ là một đẳng cấu từ $R_q$ lên $\prod_i \mathbb{Z}_q[X]/(X - x_i)$. Theo phần 2, mỗi nhân tử là $\mathbb{Z}_q$, và ánh xạ hợp là $a \mapsto (a(x_0), \dots, a(x_{n-1})) = \mathrm{NTT}(a)$.
4. Đặt $e_i = n^{-1} \sum_{l=0}^{n-1} x_i^{-l} X^l$. Khi đó $e_i(x_i) = n^{-1} \cdot n = 1$. Với $j \ne i$ ta có $e_i(x_j) = n^{-1} \sum_l \omega^{(j-i)l}$ với $\omega = \psi^2$, và $\omega^{j-i} \ne 1$, nên tổng này là tổng $S_{j-i} = 0$ trong chứng minh của @thm:pqcs-ntt. Hiệu của hai phần tử như vậy có bậc nhỏ hơn $n$ và là một bội của $X^n + 1$, nên $e_i$ là phần tử duy nhất như vậy. Phần tử $a = \sum_i \hat a_i e_i$ có $a(x_j) = \hat a_j$ với mọi $j$, nên $a = \mathrm{NTT}^{-1}(\hat a)$. Hệ số của $X^l$ trong phần tử này là $n^{-1} \sum_i \hat a_i x_i^{-l} = n^{-1} \psi^{-l} \sum_i \hat a_i \psi^{-2il}$, và đó chính là @eq:pqcs-intt.
:::

::: solution exr:pqcs-reaction-attack
1. Theo @def:dlgc-elgamal, $c^* = (u, v) = (g^r, m^* h^r)$ với $r = G(m^*)$. Khi đó $c' = (ug, vh) = (g^{r+1}, m^* h^{r+1})$, tức là bản mã của $m^*$ với các đồng xu $r + 1$. Vì $g \ne 1$ nên $ug \ne u$, do đó $c' \ne c^*$. Phép giải mã cho $(vh)(ug)^{-a} = v u^{-a} \cdot h g^{-a} = m^*$, vì $h = g^a$. Vậy $\mathrm{FO}^-[\mathrm{PKE}]$ trả lời $H(m^*) = K_0$.
2. Nếu $b = 0$ thì câu trả lời bằng $K_b = K_0$, và kẻ tấn công trả về 0, là kết quả đúng. Nếu $b = 1$ thì kẻ tấn công trả về 0 khi và chỉ khi $K_1 = K_0$. Khóa $K_1$ có phân phối đều và độc lập với $K_0$, nên điều này xảy ra với xác suất $1/\lvert \mathcal{K} \rvert$. Vậy $\Pr[b' = b] = \frac12 + \frac12 (1 - 1/\lvert \mathcal{K} \rvert)$, và lợi thế là $\frac12 - 1/(2 \lvert \mathcal{K} \rvert)$. Trong $\mathrm{FO}[\mathrm{PKE}]$, lần mã hóa thứ hai của $m^*$ với các đồng xu $G(m^*)$ cho $c^* \ne c'$, nên câu trả lời là $H'(s, c')$.
3. Các đồng xu là $457 = 456 + 1$. Thật vậy, $4^{457} \equiv 991$ và $530 \cdot 572^{457} \equiv 1820$ theo môđun 2039. Phép kiểm tra tính $\mathrm{Enc}(pk, 530; G(530)) = (1777, 930)$. Kết quả này không phải là $c'$, nên phép kiểm tra từ chối.
4. Không. Cặp $(u, vg)$ giải mã thành $m^* g \ne m^*$, và trong nhóm ví dụ giá trị này là $530 \cdot 4 \equiv 81$. Câu trả lời $H(m^* g)$ là một giá trị của máy tiên tri ngẫu nhiên tại một điểm khác $m^*$. Vậy nó độc lập với $K_0$ và $K_1$, trừ khi kẻ tấn công đã hỏi $H$ tại $m^* g$, mà kẻ tấn công không biết $m^*$. Khi đó quy tắc của phần 2 đoán đúng với xác suất $\frac12$.
:::

::: solution exr:pqcs-fo-tight
1. Kẻ tấn công gửi hai thông điệp $m_0 \ne m_1$, tự tính $\mathrm{Enc}(pk, m_0)$, và trả về 0 khi và chỉ khi giá trị này bằng bản mã thách đấu. Kẻ tấn công luôn đúng, vì $\mathrm{Enc}(pk, m_1)$ giải mã thành $m_1$ nên khác $\mathrm{Enc}(pk, m_0)$. Lợi thế của nó là $\frac12$. Vậy giả thiết của khẳng định cuối cùng trong @thm:pqcs-fujisaki-okamoto không bao giờ đúng với một lược đồ như vậy.
2. Cố định một cặp khóa. Bước 3 tốn $Q_{H'}/\lvert \mathcal{S} \rvert$. Ở đây $\delta_0 = 0$, nên $\mathrm{Good}(m) = \mathcal{R}$ với mọi $m$, và Bước 4 và Bước 7 không tốn gì. Bước 5 vẫn đúng như đã viết: $\mathrm{PKE}_1 = \mathrm{Enc}(pk, \cdot)$ là đơn ánh. Bước 6 cho $\lvert \Pr_3[b' = b] - \frac12 \rvert \le \Pr_4[E]$, trong đó $E$ là biến cố $\mathcal{A}$ truy vấn $H$ tại $m^*$. Bây giờ ta xây dựng $\mathcal{B}_1$ như sau: thuật toán nhận $pk$ và $c^* = \mathrm{Enc}(pk, m^*)$, và chạy $\mathcal{A}$ như trong Bước 8. Với mỗi truy vấn $H(m)$, thuật toán tính $c = \mathrm{Enc}(pk, m)$, giá trị mà dù sao thuật toán cũng cần để có câu trả lời $L(c)$. Nếu $c = c^*$ thì $m = m^*$ do tính đơn ánh, và $\mathcal{B}_1$ dừng lại và trả về $m$. Cho đến khi biến cố $E$ xảy ra, kẻ tấn công $\mathcal{A}$ thấy cùng phân phối như trong $\mathsf{G}_4$, nên $\Pr[\mathcal{B}_1 \text{ thắng}] \ge \Pr_4[E]$. Lấy trung bình trên các cặp khóa ta được cận. Thời gian chạy là thời gian của $\mathcal{A}$, cộng với $Q_H$ lần mã hóa và các bảng. Thừa số $Q$ đến từ phép đoán trong Bước 8, và lần mã hóa thứ hai thay phép đoán bằng một phép thử. Thừa số 2 đến từ Bước 1, và bước này không cần ở đây.
3. Khi có đồng xu, bản mã thách đấu là $\mathrm{Enc}(pk, m^*; r^*)$ với các đồng xu $r^*$ của người thách đấu. Để thử một ứng viên $m$, kẻ tấn công sẽ phải tính $\mathrm{Enc}(pk, m; r^*)$, mà nó không biết $r^*$. Trong phép mô phỏng, đồng xu $r^*$ đóng vai trò của $G(m^*)$, và không có gì cho $\mathcal{B}_1$ biết truy vấn nào là $m^*$.
:::

::: solution exr:pqcs-fors-count
1. Cố định $i$ và số mới $b_i$. Mỗi số trong $r$ số trước đó của cây $i$ khác $b_i$ với xác suất $1 - 1/t$, một cách độc lập. Vậy số $b_i$ đã lộ ra với xác suất $1 - (1 - 1/t)^r$. Tất cả các số đều độc lập, nên $k$ cây cho tích $p_r$.
2. Theo bất đẳng thức Bernoulli, $(1 - 1/t)^r \ge 1 - r/t$. Vậy $1 - (1 - 1/t)^r \le r/t$, và $p_r \le (r/t)^k$.
3. Ở đây $t = 4096$. Một chương trình cho $\log_2 p_{175} = -64.11$ và $\log_2 p_{176} = -64.00$, lớn hơn $-64$ một chút, nên đáp án thứ nhất là $r = 176$. Chương trình cũng cho $\log_2 p_{12410} = -1.00007$ và $\log_2 p_{12411} = -0.9998$, nên đáp án thứ hai là $r = 12411$. Cận của phần 2 khá sát khi $r$ nhỏ, như $\log_2 p_8 = -126.02$ cho thấy.
4. Mỗi lần thử thắng với xác suất $p_8$. Theo cận hợp, sau $2^{64}$ lần thử, xác suất thắng không vượt quá $2^{64} p_8 \le 2^{64} \cdot 2^{-126} = 2^{-62}$. Một khóa FORS của SLH-DSA trung bình được dùng nhiều nhất là khoảng hai lần, thấp hơn rất nhiều so với các số chữ ký này.
:::

::: solution exr:pqcs-hybrid-oracle
1. Vì $b$ là một đồng xu cân đối nên $\Pr[b' = b] = \frac12 \Pr[b' = 1 \mid b = 1] + \frac12 \Pr[b' = 0 \mid b = 0]$. Vậy $\Pr[b' = b] - \frac12 = \frac12 \big(\Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0]\big)$.

   Đặt cả hai trò chơi trên cùng một không gian xác suất. Rút $S_1$, $S_2$, $T$, các đồng xu của $\mathcal{A}$, một hàm ngẫu nhiên $F$ và một xâu $U$ dài 32 byte có phân phối đều, độc lập với các giá trị kia. Đặt $x^* = (S_1, S_2, T)$, và gọi $F'$ là hàm thu được từ $F$ khi thay giá trị tại $x^*$ bằng $U$. Khi đó $F'$ cũng là một hàm ngẫu nhiên có phân phối đều, độc lập với $S_1$, $S_2$ và $T$, và $F'(x^*) = U$. Vậy trò chơi với $b = 1$ là lần chạy của $\mathcal{A}$ trên $(S_1, T, U)$ với máy tiên tri $F'$. Trò chơi với $b = 0$ là lần chạy trên $(S_1, T, U)$ với máy tiên tri $F$, vì $U$ có phân phối đều và độc lập với $F$.

   Hai hàm $F$ và $F'$ trùng nhau ngoài điểm $x^*$. Vậy hai lần chạy giống nhau cho đến truy vấn đầu tiên tại $x^*$, và truy vấn này đến ở cùng một bước trong cả hai lần chạy. Gọi $E$ là biến cố $\mathcal{A}$ hỏi $F$ tại $x^*$ trong lần chạy thứ hai; đó cũng là biến cố tương ứng của lần chạy thứ nhất. Khi đó các biến cố $\{b' = 1\}$ của hai lần chạy chỉ khác nhau trên $E$, và @lem:secd-difference cho $\lvert \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \rvert \le \Pr[E]$.

   Trong lần chạy thứ hai, giá trị $S_2$ không được dùng ở đâu cả. Lần chạy này là một hàm của $S_1$, $T$, $U$, $F$ và các đồng xu, và tất cả những giá trị này đều độc lập với $S_2$. Vậy mỗi truy vấn độc lập với $S_2$, và phần thứ hai của truy vấn bằng $S_2$ với xác suất $1/N$. Theo cận hợp trên các truy vấn, với nhiều nhất là $q$ truy vấn, ta được $\Pr[E] \le q/N$. Gộp lại, ta có $\lvert \Pr[b' = b] - \frac12 \rvert \le q/(2N)$.

   Trong một phép trao đổi thật, bản ghi $T$ chứa bản mã, và bản mã xác định $S_2$. Khi đó tính độc lập không còn đúng, và độ an toàn của phép trao đổi thứ hai phải thay thế nó, như trong @sec:pqcs-next.

2. Ta có $q/(2N) = 2^{64}/2^{257} = 2^{-193}$.
3. Với khóa $F(S_1, T)$, kẻ tấn công hỏi $F$ tại $(S_1, T)$ và đưa ra 1 khi và chỉ khi câu trả lời bằng $Z$. Nếu $b = 1$ thì nó luôn đúng. Nếu $b = 0$ thì nó chỉ sai khi giá trị $Z$ phân phối đều bằng câu trả lời, với xác suất $2^{-256}$. Vậy $\Pr[b' = b] = \frac12 + \frac12 (1 - 2^{-256})$, và lợi thế là $\frac12 - 2^{-257}$. Với khóa $S_1 \| S_2$, kẻ tấn công đưa ra 1 khi và chỉ khi 32 byte đầu của $Z$ bằng $S_1$. Nó không cần truy vấn nào, và cùng cách đếm cho lợi thế $\frac12 - 2^{-257}$. Trong cả hai trường hợp, việc phá được phép trao đổi thứ nhất sẽ phá được khóa phiên, và đó là lý do phép suy ra khóa lấy cả hai bí mật và băm chúng.
:::

::: solution exr:pqcs-gauss-reject
1. Ta có $f(z)/g_v(z) = \exp\big((z - v)^2/(2\sigma^2) - z^2/(2\sigma^2)\big) = \exp\big((v^2 - 2zv)/(2\sigma^2)\big)$. Với $v \ne 0$, biểu thức này tiến tới vô cùng khi $z v \to -\infty$.
2. Nếu $v = 0$ thì $f = g_v$ và $B$ rỗng, vì $M > 1$. Giả sử $v \ne 0$ và $z \in B$. Khi đó $v^2 - 2zv > 2kT\sigma + T^2$, và $v^2 \le T^2$, nên $-zv > kT\sigma$. Chia cho $\lvert v \rvert \le T$ ta được $-z \,\mathrm{sign}(v) > k\sigma T/\lvert v \rvert \ge k\sigma$. Dưới phân phối $f$ ta có $z = \sigma X$, và $-X$ có cùng phân phối với $X$. Vậy $\int_B f \le \Pr[X > k] = \eta$.
3. Một vòng rút $z$ theo mật độ $g_v$ và chấp nhận nó với xác suất $\min(1, f(z)/(M g_v(z)))$. Vậy vòng đó chấp nhận và trả về một điểm của $A$ với xác suất $\int_A u$, trong đó $u = \min(g_v, f/M)$. Như trong chứng minh của @thm:rejection-correct, các vòng độc lập, nên đầu ra nằm trong $A$ với xác suất $\int_A u / P$, trong đó $P = \int u$.
Bây giờ $f/M - u$ bằng $f/M - g_v$ trên $B$ và bằng 0 ở những chỗ khác. Đặt $\varepsilon_A = \int_A (f/M - u)$. Khi đó $0 \le \varepsilon_A \le \int_B f/M \le \eta/M$. Vậy $P = 1/M - \varepsilon$ với $\varepsilon = \varepsilon_{\mathbb{R}}$, và $(1 - \eta)/M \le P \le 1/M$. Đặt $F = \int_A f$. Khi đó
$$ \frac{\int_A u}{P} - F = \frac{F - M\varepsilon_A}{1 - M\varepsilon} - F = \frac{F M \varepsilon - M \varepsilon_A}{1 - M\varepsilon} . $$
Cả $F M \varepsilon$ và $M \varepsilon_A$ đều nằm trong $[0, \eta]$, và $1 - M\varepsilon \ge 1 - \eta$. Vậy giá trị tuyệt đối của hiệu không vượt quá $\eta/(1 - \eta)$.
4. Với $x \ge k$ ta có $1 \le x/k$, và $\varphi_1'(x) = -x \varphi_1(x)$. Vậy $\eta = \int_k^\infty \varphi_1(x)\,dx \le \int_k^\infty (x/k)\,\varphi_1(x)\,dx = \varphi_1(k)/k$. Với $k = 12$ và $\sigma = 12T$ ta có $M = \exp(1 + 1/288) \approx 2.728$. Cận là $e^{-72}/(12\sqrt{2\pi}) \approx 2^{-108.8}$. Vậy số vòng trung bình không vượt quá $M/(1 - \eta) \approx 2.73$. Phân phối của câu trả lời chênh lệch so với $f$ ít hơn $2^{-108}$ trên mọi biến cố, và $f$ không phụ thuộc vào $v$.
Trong $\mathbb{R}^m$ với $\lVert v \rVert \le T$, cùng chứng minh đó vẫn đúng, với $\langle z, v \rangle$ thay cho $zv$. Dưới phân phối $f$, tích $\langle z, v \rangle$ có phân phối chuẩn với độ lệch chuẩn $\sigma \lVert v \rVert$. Vậy hằng số $M$ không tăng theo $m$, trong khi hộp của @eq:pqcs-abort-box phải tăng theo $m$.
:::

::: solution exr:pqcs-quantum-queries
1. Bước 3 đếm các truy vấn tới $H'$ và chặn xác suất để một truy vấn trong số đó rơi vào $s$ bởi $1/\lvert \mathcal{S} \rvert$ cho mỗi truy vấn. Bước 4 và Bước 7 rút các đồng xu của $G$ tại mỗi điểm mới khi điểm đó được hỏi, và đếm các điểm này để được $Q\delta_0$. Bước 6 dùng biến cố $E$, tức là biến cố $\mathcal{A}$ hỏi $H$ tại $m^*$. Bước 8 giữ danh sách các điểm được gửi tới $G$ và tới $H$, và trả về một điểm trong số đó.
2. Một truy vấn lượng tử đưa một trạng thái $\sum_x \alpha_x \lvert x, y \rangle$ thành $\sum_x \alpha_x \lvert x, y \oplus H(x) \rangle$. Một truy vấn có thể chạm tới mọi điểm cùng một lúc. Vậy một truy vấn không gắn với một điểm cụ thể nào, không có danh sách các điểm, và biến cố “$\mathcal{A}$ hỏi $H$ tại $m^*$” không được định nghĩa. Để đọc một điểm, phép quy dẫn phải đo trạng thái, và một phép đo làm thay đổi trạng thái và có thể làm thay đổi việc $\mathcal{A}$ làm tiếp theo. Các đồng xu chỉ được rút khi một điểm được hỏi lần đầu cũng không thể có. Khi đó chi phí của Bước 4 và Bước 7 phải đếm tất cả các điểm có đồng xu xấu, chứ không phải $Q$ điểm. Vậy các Bước 3, 4, 6, 7 và 8 không đứng vững như đã viết.
3. Bước 1 không dùng máy tiên tri nào, và Bước 2 chỉ cố định cặp khóa. Bước 5 thay đổi cách định nghĩa các máy tiên tri, nhưng các hàm mới có cùng phân phối đồng thời với các hàm cũ. Khi đó mọi thuật toán, với bất kỳ kiểu truy cập nào, đều thấy cùng một phân phối, nên Bước 5 vẫn đúng mà không cần thay đổi. Một chứng minh cho các truy vấn lượng tử phải thay các bước còn lại bằng những công cụ khác, và [@hhk2017] đưa ra những chứng minh như vậy.
:::

::: solution exr:pqcs-failure-convolution
Các số sau đây được tính bằng một chương trình Python, dùng số nguyên chính xác cho các ánh xạ làm tròn và hàm tích chập của numpy cho các tổng. Các phân phối $B_\eta$ là các phân phối của FIPS 203, và các tham số là $(k, \eta_1, \eta_2, d_u, d_v) = (2, 3, 2, 10, 4)$, $(3, 2, 2, 10, 4)$ và $(4, 2, 2, 11, 5)$ [@fips203, Bảng 2].

1. Với $d = 10$, sai số lấy các giá trị $-2, \dots, 2$, với phương sai $0.9240$. Với $d = 4$, sai số lấy các giá trị $-104, \dots, 104$, với phương sai $3607.665$. Các trung bình là $0.0006$ và $0.0312$, chứ không bằng 0, vì $q$ lẻ. Với ML-KEM-1024, giá trị $d = 11$ cho các giá trị $-1, 0, 1$ và phương sai $0.3848$, và giá trị $d = 5$ cho $-52, \dots, 52$ và phương sai $902.04$.
2. Phân phối $B_\eta$ có phương sai $\eta/2$, nên phương sai bằng 1 với $\eta = 2$. Với ML-KEM-768, ba phần có các phương sai $768 \cdot 1 \cdot 1 = 768$, rồi $768 \cdot 1 \cdot (1 + 0.9240) = 1477.63$, và $1 + 3607.665 = 3608.66$. Tổng là $5854.30$, với độ lệch chuẩn $76.513$. Phép tích chập cũng cho độ lệch chuẩn $76.513$. Hai kết quả khớp nhau vì các phần độc lập, với các trung bình gần 0.
3. Với ML-KEM-768 ta có $\log_2(256 \Pr[\lvert N_i \rvert \ge 832]) = -164.81$, và số này làm tròn thành giá trị $-164.8$ của FIPS 203. Với ML-KEM-512, chương trình cho $-138.77$, với độ lệch chuẩn $78.98$, và với ML-KEM-1024 chương trình cho $-174.76$, với độ lệch chuẩn $57.84$. Các số này làm tròn thành $-138.8$ và $-174.8$, các giá trị của @prop:pqcs-correctness.
4. Một bit $m_i$ cho $x = \mathrm{Decompress}_1(m_i) + N_i$, với $\mathrm{Decompress}_1(0) = 0$ và $\mathrm{Decompress}_1(1) = 1665$. Theo chứng minh của @prop:pqcs-correctness, ta có $\mathrm{Compress}_1(x) = 1$ khi và chỉ khi $833 \le x \le 2496$. Vậy một bit 0 được giải mã đúng khi $-832 \le N_i \le 832$, và một bit 1 được giải mã đúng khi $-832 \le N_i \le 831$. Cả hai bit đều được giải mã đúng với 1664 giá trị $-832 \le N_i \le 831$, và chương trình cũng kiểm tra điều này. Vậy một hệ số với $\lvert N_i \rvert \le 831$ luôn đúng, và thất bại chỉ có thể xảy ra khi $\lvert N_i \rvert \ge 832$. Cận hợp trên 256 hệ số cho thừa số 256. Cận này đếm thừa một chút, vì giá trị $N_i = -832$ không bao giờ gây thất bại và giá trị $N_i = 832$ chỉ gây thất bại với bit 1.
:::

::: solution exr:pqcs-lean
```lean
example : orderOf (17 : ZMod 3329) = 256 := by
  have h : orderOf (17 : ZMod 3329) = 2 ^ (7 + 1) :=
    orderOf_eq_prime_pow (by decide) (by decide)
  simpa using h
```
Số nguyên tố là $p = 2$ và số mũ là $n = 7$. Lean suy ra cả hai từ kiểu $2^{7+1}$, và Mathlib biết rằng 2 là số nguyên tố. Lệnh `decide` thứ nhất tính $17^{128} = 3328 \ne 1$ trong `ZMod 3329`, và lệnh thứ hai tính $17^{256} = 1$. Sau đó `simpa` biến $2^{7+1}$ thành 256. Hai phép tính này cho đúng hai kết quả của @sec:pqcs-ntt, và bổ đề thay thế lập luận rằng cấp là ước của 256 nhưng không là ước của 128.
:::
