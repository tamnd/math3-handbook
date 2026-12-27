---
title: "Mã thay cho dàn"
source: content/C9-cryptography/11-post-quantum/09-pqcs-link-d5.md
source_hash: "556393ea"
translator: agent
reviewed_by: ""
---

## Giải mã như một bài toán khó {#sec:pqcs-link-codes link=D5}

Mục này nối chương với các mã của D5, và phần còn lại của sách không phụ thuộc vào mục này. HQC, cơ chế đóng gói khóa mà NIST chọn vào năm 2025, được xây dựng trên các mã sửa lỗi [@nisthqc2025]. Ý tưởng mã hóa khóa công khai từ các mã có trước mọi lược đồ của chương này: McEliece đề xuất ý tưởng đó vào năm 1978 [@mceliece1978]. Ở đây ta trình bày ý tưởng đó, bài toán khó nằm bên dưới, và sự tương đồng của bài toán đó với học với lỗi.

Cho $H$ là một ma trận cỡ $r \times n$ trên $\mathbb{F}_2$ và cho $e \in \mathbb{F}_2^n$ có trọng số $w$. Cột $s = H e^{\mathsf T}$ là hội chứng của $e$ (@def:lcod-syndrome). Tìm $e$ từ $H$ và $s$ chính là giải mã: $e$ là một đại diện lớp kề khi $w$ đủ nhỏ. D5 phát biểu rằng dạng quyết định của bài toán này là NP-khó khi $H$ là một phần của đầu vào (@prop:lcod-hard). Berlekamp, McEliece và van Tilborg đã chứng minh định lý này. Nhưng D5 cũng lưu ý rằng đây là một phát biểu về trường hợp xấu nhất, và phát biểu đó không nói gì về các mã ngẫu nhiên (@rem:lcod-hard-limits). Mật mã học cần nhiều hơn: việc giải mã phải khó với một $H$ ngẫu nhiên và một $e$ ngẫu nhiên có trọng số $w$.

Các phương pháp tổng quát tốt nhất đều đoán. Giải mã theo tập thông tin (@alg:lcod-isd) đoán $k = n - r$ vị trí không có lỗi. Theo @prop:lcod-information-set-decoding, một lần đoán đúng với xác suất không vượt quá $\binom{n - w}{k} / \binom{n}{k}$, và số này không vượt quá $(1 - k/n)^w$. Vậy số lần đoán trung bình tăng ít nhất là như $(1 - R)^{-w}$ với tốc độ $R = k/n$. Khi $w$ tăng tỉ lệ với $n$, chi phí là hàm mũ theo $n$. Có những biến thể tốt hơn của phương pháp, nhưng D5 ghi nhận rằng chưa có phương pháp nào đã biết cho các mã tổng quát loại bỏ được hàm mũ. Một máy tính lượng tử có thể chạy các lần đoán bằng phép tìm kiếm tổng quát của @sec:pqcs-opening.

## Lược đồ của McEliece

Lược đồ giấu một mã có bộ giải mã nhanh sau một ma trận trông như ngẫu nhiên.

1. Sinh khóa: chọn một mã nhị phân $C$ có độ dài $n$ và số chiều $k$ với một bộ giải mã nhanh $D$ sửa $t$ lỗi, và một ma trận sinh $G$ của $C$ (@def:lcod-generator). Chọn một ma trận khả nghịch $S$ cỡ $k \times k$ và một ma trận hoán vị $P$ cỡ $n \times n$. Khóa công khai là $G' = S G P$ và $t$. Khóa bí mật là $S$, $P$ và bộ giải mã.
2. Mã hóa $m \in \mathbb{F}_2^k$: rút một $e \in \mathbb{F}_2^n$ phân phối đều có trọng số $t$, và gửi $y = m G' + e$.
3. Giải mã: tính $y P^{-1} = (m S) G + e P^{-1}$, giải mã từ này bằng $D$ để được từ mã $(mS) G$, đọc ra $mS$, và nhân với $S^{-1}$.

Phép giải mã là đúng. Từ $e P^{-1}$ là $e$ với các vị trí đã được hoán vị, nên từ này có trọng số $t$. Vậy $y P^{-1}$ là một từ mã của $C$ cộng với $t$ lỗi, và $D$ trả về từ mã đó. Vì $G$ có hạng $k$, từ mã xác định $mS$, và sau đó xác định $m$.

McEliece dùng các mã Goppa nhị phân, mà D5 định nghĩa trong @sec:rsb-subfield và có một bộ giải mã nhanh [@mceliece1978]. Ví dụ của McEliece có độ dài $n = 2^{10} = 1024$ và $t = 50$ lỗi, từ một đa thức Goppa bậc 50 trên $\mathbb{F}_{2^{10}}$, nên số chiều vào khoảng $1024 - 50 \cdot 10 = 524$ [@mceliece1978]. Với một mã ngẫu nhiên có các số này, cận của D5 cho trung bình ít nhất là $2^{53.6}$ lần đoán, theo @eq:lcod-isd-bound với $n = 1024$, $k = 524$ và $w = 50$. Với thừa số $0.2888$ của @ex:lcod-isd, là xác suất để một ma trận nhị phân vuông ngẫu nhiên khả nghịch, số lần đoán vào khoảng $2^{55.4}$, và mỗi lần đoán tốn một phép khử. Các biến thể tốt hơn của phương pháp hạ con số này xuống.

Độ an toàn của lược đồ dựa trên hai giả thiết. Giả thiết thứ nhất là không thể phân biệt $G'$ với một ma trận sinh ngẫu nhiên: cấu trúc của mã Goppa phải được giữ kín. Giả thiết thứ hai là việc giải mã một mã ngẫu nhiên là khó. Nếu cả hai giả thiết đúng, kẻ tấn công thấy một mã ngẫu nhiên và một từ có $t$ lỗi, và đó là bài toán ở trên.

Lược đồ có các khiếm khuyết mà @sec:pqcs-fo xử lý. Lược đồ không an toàn trước tấn công chọn bản rõ. Với một phỏng đoán $m^*$, bất kỳ ai cũng có thể tính $y + m^* G' = (m + m^*) G' + e$. Nếu $m^* = m$, từ này là $e$, có trọng số $t$. Trong trường hợp còn lại, từ này là một từ mã khác $0$ cộng với $e$. Mã sửa được $t$ lỗi, nên một từ mã khác $0$ có trọng số ít nhất là $2t + 1$, và tổng có trọng số ít nhất là $t + 1$. Lược đồ cũng dễ uốn: với mọi $m'$, từ $y + m' G'$ bằng $(m + m') G' + e$, nên từ này là một bản mã của $m + m'$ với cùng các lỗi. Vậy một lược đồ dựa trên mã cần chống lại tấn công chọn bản mã được dùng như một cơ chế đóng gói khóa bên trong một phép biến đổi thuộc loại của @def:pqcs-fo.

Cái giá là kích thước của khóa. Một ma trận sinh ở dạng hệ thống (@thm:lcod-systematic) là $[\, I_k \mid A \,]$, và chỉ cần gửi $A$. Với ví dụ của McEliece, đó là $524 \cdot 500 = 262000$ bit, tức là 32750 byte. Khóa đóng gói của ML-KEM-768 có 1184 byte [@fips203]. Một mã tuyến tính ngẫu nhiên không có cấu trúc nào làm cho ma trận của nó ngắn. Một ma trận có các hàng là các dịch chuyển vòng của một hàng được xác định bởi hàng đó, nên các mã có các ma trận như vậy có khóa ngắn hơn nhiều, giống như vành $R_q$ giúp khóa của các lược đồ dựa trên dàn ngắn lại.

## Học với lỗi như việc giải mã

Bài toán nằm dưới ML-KEM và ML-DSA cũng là một bài toán giải mã. Cho $q$ là một số nguyên tố, khi đó $\mathbb{Z}_q$ là trường $\mathbb{F}_q$, và cho $A \in \mathbb{F}_q^{n \times m}$ có hạng $n$. Các hàng của $A$ sinh ra mã tuyến tính $C_A = \{ sA : s \in \mathbb{F}_q^n \}$, một mã $[m, n]_q$ với ma trận sinh $A$ (@def:lcod-linear-code, @def:lcod-generator). Một mẫu $b = sA + e$ của @def:latw-lwe là từ mã $sA$ được cộng thêm lỗi $e$. Tìm $s$ chính là giải mã $b$ trong một mã tuyến tính ngẫu nhiên, như Regev ghi nhận [@regev2009, Mục 1]. Dàn $\Lambda_q(A)$ của @eq:latw-primal là tập các vectơ nguyên có phần dư theo môđun $q$ nằm trong $C_A$.

Các phép kiểm tra cũng khớp nhau. Cho $H$ là một ma trận kiểm tra chẵn lẻ của $C_A$ (@def:lcod-parity-check). Mỗi từ mã $sA$ thỏa mãn $H (sA)^{\mathsf T} = 0$, nên $H b^{\mathsf T} = H e^{\mathsf T}$. Hội chứng của $b$ (@def:lcod-syndrome) là hội chứng của lỗi, như với các mã ở trên. Mã đối ngẫu của $C_A$ là $\{ x \in \mathbb{F}_q^m : A x^{\mathsf T} = 0 \}$, và các từ của mã đối ngẫu, đọc như các vectơ nguyên, là các vectơ của $\Lambda_q^{\perp}(A)$ trong @eq:latw-perp. Một nghiệm của SIS là một từ ngắn của mã đối ngẫu. Tấn công sau @prop:latw-primal dùng nghiệm đó như một phương trình kiểm tra trên $b$, vì $\langle b, z \rangle \equiv \langle e, z \rangle$.

Hai bài toán khác nhau ở cách đo lỗi. Một lỗi nhị phân có trọng số nhỏ có ít tọa độ khác $0$. Một lỗi của LWE có nhiều tọa độ khác $0$, và mỗi tọa độ đó nhỏ khi xem như một số nguyên. Với phân phối chuẩn của Regev, trọng số Hamming của $e$ vào khoảng $m(1 - 1/(\alpha q))$, trong khi $b - s'A$ có trọng số vào khoảng $m(1 - 1/q)$ với một $s'$ sai [@regev2009, Mục 1]. Vậy theo trọng số Hamming, từ mã đúng chỉ gần hơn các từ mã khác một chút. Chính độ lớn của các tọa độ mới làm từ mã đúng nổi bật lên.

Một phép đếm ngắn cho thấy điều này với phân phối ví dụ của Chương 10, phân phối đều trên $\{-1, 0, 1\}$. Cho $A$ có phân phối đều, và cho $s' \ne s$. Khi đó $b - s'A = e + xA$ với $x = s - s' \ne 0$. Mỗi tọa độ của $xA$ là $\langle x, a_j \rangle$ với một cột $a_j$ phân phối đều, và một dạng tuyến tính khác $0$ nhận mỗi giá trị của $\mathbb{F}_q$ với cùng số lần. Vậy các tọa độ của $xA$ độc lập và có phân phối đều, kể cả khi đã biết $e$. Mỗi tọa độ của $b - s'A$ nằm trong $\{-1, 0, 1\}$ với xác suất $3/q$, và cả $m$ tọa độ cùng nằm trong đó với xác suất $(3/q)^m$. Theo cận hợp trên $q^n - 1$ vectơ sai, xác suất để có một $s' \ne s$ cho một lỗi với các tọa độ trong $\{-1, 0, 1\}$ nhỏ hơn $q^n (3/q)^m$. Với $m = 2n$, số này là $(9/q)^n$, và giá trị đó nhỏ khi $q > 9$. Nhưng lỗi thật $e$ có trọng số Hamming trung bình là $2m/3$.

Giải mã theo tập thông tin về nguyên tắc vẫn dùng được. Phương pháp đoán $n$ vị trí mà tại đó $e_j = 0$ và giải tìm $s$ bằng phép khử. Với phân phối ví dụ, mỗi vị trí không có lỗi với xác suất $\frac13$, độc lập với nhau, nên một lần đoán $n$ vị trí đúng với xác suất $3^{-n}$. Chi phí là hàm mũ theo $n$, như với các mã.

Với $q = 2$, hai cách đo trùng nhau. Giả sử $\chi$ nhận giá trị $1$ với xác suất $\varepsilon$ và nhận giá trị $0$ trong trường hợp còn lại. Khi đó LWE là bài toán học chẵn lẻ có nhiễu, tức là bài toán giải mã một mã tuyến tính nhị phân ngẫu nhiên với các lỗi ngẫu nhiên [@regev2009, Mục 1]. Các kết quả về độ khó khác nhau. Với các mã, D5 chỉ có tính NP-khó trong trường hợp xấu nhất (@prop:lcod-hard), và @rem:lcod-hard-limits lưu ý rằng điều này không nói gì về các mã ngẫu nhiên. Với LWE, @thm:latw-regev-worst-case là một phép quy dẫn lượng tử từ các bài toán dàn trong trường hợp xấu nhất về các trường hợp ngẫu nhiên, nhưng chỉ khi $\alpha q > 2 \sqrt n$, nên $q > 2 \sqrt n$. Regev nêu độ khó của trường hợp nhị phân như một câu hỏi mở [@regev2009, Mục 1].

::: check chk:pqcs-link-d5
1. Vì sao trọng số của $e P^{-1}$ bằng trọng số của $e$?
2. Trong lược đồ của McEliece, cho một bản mã $y$ của một thông điệp $m$ chưa biết. Viết ra một bản mã của $m + (1, 0, \dots, 0)$ mà không dùng khóa bí mật.
3. Vì sao @prop:lcod-hard không đủ để chỉ ra rằng lược đồ của McEliece an toàn?
4. Cho $q = 7$, $A = (1, 2, 3)$, $s = 4$ và $e = (1, 0, -1)$. Tính $b = sA + e$. Kiểm tra rằng $H = \begin{pmatrix} 5 & 1 & 0 \\ 4 & 0 & 1 \end{pmatrix}$ là một ma trận kiểm tra chẵn lẻ của $C_A$, và so sánh $H b^{\mathsf T}$ với $H e^{\mathsf T}$.
:::
