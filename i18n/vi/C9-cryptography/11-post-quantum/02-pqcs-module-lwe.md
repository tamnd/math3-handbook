---
title: "Dàn có cấu trúc"
source: content/C9-cryptography/11-post-quantum/02-pqcs-module-lwe.md
source_hash: "3cfbda03"
translator: agent
reviewed_by: ""
---

Hệ mã hóa Regev (@def:latw-regev) có một khóa công khai gồm $(n + 1)m$ số theo môđun $q$, vì ma trận $A$ có $n$ hàng và $m$ cột và không có gì trong ma trận lặp lại. Với một số chiều chống lại được các tấn công đã biết, khóa này có kích thước vài megabyte. Các lược đồ của FIPS 203 và FIPS 204 dùng các ma trận có một khuôn mẫu: mỗi khối gồm $n \times n$ phần tử được xác định bởi $n$ số. Các khối là các tích trong một vành đa thức có hệ số là các số nguyên theo môđun $q$.

Mục này định nghĩa vành và tích của vành, là quy tắc mà phần còn lại của chương dùng. Sau đó mục này phát biểu bài toán học với lỗi trên vành, mối liên hệ của bài toán với các bài toán của Chương 10, và những gì cấu trúc này tiết kiệm được.

## Vành $R_q$

Cho $q \ge 2$ là một số nguyên, và ký hiệu $\mathbb{Z}_q = \mathbb{Z}/q\mathbb{Z}$. Cho $n$ là một lũy thừa của 2.

::: definition def:pqcs-ring (Vành $R_q$)
Vành $R_q$ là vành thương (@def:rquo-quotient-ring)
$$ R_q = \mathbb{Z}_q[X] / (X^n + 1) $$
của vành đa thức $\mathbb{Z}_q[X]$ theo iđêan sinh bởi $X^n + 1$. Tương tự, $R = \mathbb{Z}[X]/(X^n + 1)$.
:::

Vì $X^n + 1$ là đa thức monic, phép chia có dư cho đa thức này thực hiện được trên mọi vành hệ số. Vậy mỗi lớp trong $R_q$ có đúng một đại diện $a = a_0 + a_1 X + \dots + a_{n-1} X^{n-1}$ có bậc nhỏ hơn $n$. Ta đồng nhất $a$ với vectơ $(a_0, \dots, a_{n-1}) \in \mathbb{Z}_q^n$. Tổng là tổng của các vectơ. Với tích, ta dùng $X^n = -1$ trong $R_q$.

Cho $a, b \in R_q$ và $c = ab$. Trong $\mathbb{Z}_q[X]$, tích $\sum_{i,j} a_i b_j X^{i+j}$ có bậc không vượt quá $2n - 2$. Một số hạng với $i + j = k + n$, trong đó $k \ge 0$, trở thành $X^{k+n} = -X^k$. Vậy với $0 \le k < n$,
$$ c_k = \sum_{i=0}^{k} a_i \, b_{k-i} \; - \sum_{i=k+1}^{n-1} a_i \, b_{n+k-i} . $$ {#eq:pqcs-negacyclic}
Tổng thứ nhất chứa các cặp với $i + j = k$, và tổng thứ hai chứa các cặp với $i + j = n + k$. Đây là tích của một phép tích chập vòng, nhưng có một dấu trừ ở mỗi số hạng bị vòng lại. Tích này được gọi là tích phản vòng.

Quy tắc này có một hình ảnh dưới dạng ma trận. Phép nhân với $X$ biến $(a_0, \dots, a_{n-1})$ thành $(-a_{n-1}, a_0, \dots, a_{n-2})$: mỗi hệ số dịch lên một bậc, và hệ số cao nhất quay về bậc 0 với một dấu trừ. Vì $ab = \sum_j b_j \, X^j a$, vectơ của $ab$ là $M_a b$, trong đó cột $j$ của ma trận $M_a$ cỡ $n \times n$ là vectơ của $X^j a$. Phần tử ở hàng $k$ và cột $j$ của ma trận là $a_{k-j}$ khi $k \ge j$ và $-a_{n+k-j}$ khi $k < j$. @fig:pqcs-ring minh họa ma trận này với $n = 4$.

::: figure fig:pqcs-ring {fig=c9-pqcs-ring width=0.8}
Tích $c = ab$ trong $R_q$ với $n = 4$, viết thành một ma trận nhân với một cột. Cột $j$ chứa các hệ số của $X^j a$. Các phần tử được tô bóng phía trên đường chéo là các hệ số đã bị vòng lại, và mỗi phần tử đó mang một dấu trừ vì $X^4 = -1$.
:::

::: example ex:pqcs-ring-product (Một tích trong $\mathbb{Z}_{17}[X]/(X^4 + 1)$)
Lấy $n = 4$, $q = 17$, $a = 3 + 5X^3$ và $b = 2X + X^2$. Trong $\mathbb{Z}[X]$,
$$ ab = 6X + 3X^2 + 10X^4 + 5X^5 . $$
Ta có $X^4 = -1$ và $X^5 = -X$, nên $ab = -10 + (6 - 5)X + 3X^2 = 7 + X + 3X^2$ theo môđun 17. Theo @eq:pqcs-negacyclic, hệ số $c_0 = a_0 b_0 - (a_1 b_3 + a_2 b_2 + a_3 b_1) = 0 - (0 + 0 + 5 \cdot 2) = -10 \equiv 7$, cùng giá trị đó.
:::

Ma trận $M_a$ có $n^2$ phần tử, nhưng ma trận được xác định bởi cột đầu tiên của nó, tức là $n$ hệ số của $a$. Việc lưu ma trận, gửi ma trận hoặc suy ra ma trận từ một hạt giống tốn $n$ số, không phải $n^2$ số. Theo @eq:pqcs-negacyclic, một tích với ma trận này tốn $n^2$ phép nhân trong $\mathbb{Z}_q$, và @sec:pqcs-ntt hạ chi phí này xuống khoảng $n \log_2 n$. Sự tiết kiệm này là lý do của cấu trúc.

## Vì sao là $X^n + 1$

Đa thức $X^n + 1$ không phải là một lựa chọn tùy ý. Với $n$ là một lũy thừa của 2, đa thức này là một đa thức chia đường tròn.

Cho $n = 2^m$. Một số phức $z$ là nghiệm của $X^n + 1$ đúng khi $z^n = -1$. Khi đó $z^{2n} = 1$ và $z^n \ne 1$, nên cấp của $z$ chia hết $2n = 2^{m+1}$ nhưng không chia hết $n = 2^m$. Ước duy nhất như vậy là chính $2^{m+1}$. Vậy các nghiệm của $X^n + 1$ đúng là $n$ căn nguyên thủy của đơn vị cấp $2n$, và vì có $\varphi(2n) = n$ căn như vậy,
$$ X^n + 1 = \Phi_{2n} . $$
Theo @thm:cycl-irreducible, đa thức này bất khả quy trên $\mathbb{Q}$. Vậy $\mathbb{Q}[X]/(X^n + 1)$ là một trường, đẳng cấu với $\mathbb{Q}(\zeta_{2n})$. Vành $R_q$ là rút gọn của $R$ theo môđun $q$.

Trên $\mathbb{Z}_q$, cùng đa thức đó có thể phân tích được. Khi $q$ là một số nguyên tố lẻ, nên $q \nmid 2n$, đa thức $\Phi_{2n}$ phân tích theo môđun $q$ như @thm:cycl-mod-q mô tả, và @sec:pqcs-ntt dùng sự phân tích này để tính nhanh các tích.

## Học với lỗi trên môđun

Chương 10 lấy ma trận $A$ của LWE với các phần tử trong $\mathbb{Z}_q$. Bây giờ các phần tử của ma trận là các phần tử của $R_q$, và bí mật cùng các lỗi cũng vậy. Ta giữ các quy ước của @def:latw-lwe: các vectơ là hàng, và mỗi cột của $A$ cho một mẫu.

Một phân phối trên $R$ là nhỏ khi các hệ số của một phần tử rút từ phân phối đó là các số nguyên nhỏ. Trong các tiêu chuẩn, các hệ số độc lập, mỗi hệ số có một phân phối cố định trên một khoảng ngắn các số nguyên quanh $0$.

::: definition def:pqcs-module-lwe (Học với lỗi trên môđun)
Cho $n$ là một lũy thừa của 2, cho $q \ge 2$ và $k, m \ge 1$ là các số nguyên, cho $\psi$ là một phân phối trên $R_q$, và cho $\chi$ là một phân phối nhỏ trên $R$. Rút $A \in R_q^{k \times m}$ theo phân phối đều, rút $s \in R_q^{k}$ với các phần tử độc lập, có phân phối $\psi$, và rút $e \in R^m$ với các phần tử độc lập, có phân phối $\chi$. Đặt
$$ b = sA + e \bmod q . $$ {#eq:pqcs-mlwe}
Trong bài toán tìm kiếm của **học với lỗi trên môđun**, $\mathrm{MLWE}_{n, k, q, \psi, \chi, m}$, đầu vào là $(A, b)$ và nhiệm vụ là tìm $s$. Trong bài toán quyết định, đầu vào là $(A, b)$ hoặc $(A, u)$ với $u \in R_q^m$ phân phối đều, mỗi trường hợp với xác suất $\frac12$, và nhiệm vụ là nói đó là trường hợp nào. Lợi thế của một thuật toán $\mathcal{D}$ cho bài toán quyết định là $\lvert \Pr[\mathcal{D}(A, b) = 1] - \Pr[\mathcal{D}(A, u) = 1] \rvert$.
:::

Phần tử $j$ của $b$ là $b_j = \sum_{i=1}^{k} s_i a_{ij} + e_j$, một phương trình tuyến tính xấp xỉ trên $R_q$. Khi $\psi$ là phân phối đều trên $R_q$, bí mật có phân phối đều như trong @def:latw-lwe. Khi $\psi = \chi$, bí mật là nhỏ, như trong dạng chuẩn tắc của @prop:latw-normal-form. Chứng minh của mệnh đề đó vẫn đúng trên $R_q$ mà không cần thay đổi, miễn là $k$ cột đầu tiên của $A$ tạo thành một ma trận khả nghịch trên $R_q$. Các tiêu chuẩn dùng bí mật nhỏ. Ta viết tắt là module-LWE.

Hai trường hợp là các bài toán cũ. Với $k = 1$, môđun chính là vành, và bài toán là học với lỗi trên vành, tức là ring-LWE của Lyubashevsky, Peikert và Regev [@lpr2013]. Với $n = 1$, vành là $\mathbb{Z}_q[X]/(X + 1) \cong \mathbb{Z}_q$, và bài toán là LWE của @def:latw-lwe với số chiều $k$.

Tổng quát, mỗi đầu vào của bài toán module-LWE là một đầu vào của bài toán LWE thông thường, với ma trận có một khuôn mẫu. Theo hình ảnh ma trận ở trên, vectơ của $s_i a_{ij}$ là hàng $s_i M_{a_{ij}}^{\mathsf T}$, trong đó ta cũng viết $s_i$ cho hàng gồm $n$ hệ số của nó. Vậy gọi $\bar A$ là ma trận cỡ $kn \times mn$ có khối ở vị trí $(i, j)$ là $M_{a_{ij}}^{\mathsf T}$. Khi đó các hàng hệ số của $s$, $b$ và $e$ thỏa mãn
$$ \bar b = \bar s \bar A + \bar e \bmod q , $$
đây là @eq:latw-lwe với số chiều $kn$ và $mn$ mẫu. Ma trận $\bar A$ có $kmn^2$ phần tử, nhưng $kmn$ số xác định ma trận này. Mọi tấn công lên LWE đều áp dụng được cho ma trận này, và dàn của @prop:latw-primal cũng vậy.

## Độ khó từ trường hợp xấu nhất

Langlois và Stehlé đã chứng minh cho module-LWE điều mà @thm:latw-regev-worst-case nói cho LWE [@langloisstehle2015]. Trường hợp xấu nhất bây giờ là một dàn có cấu trúc môđun. Một dàn môđun hạng $k$ là ảnh của một môđun con của $K^k$, trong đó $K = \mathbb{Q}[X]/(X^n + 1)$, qua một phép nhúng vào $\mathbb{R}^{kn}$ do tài liệu gốc cố định. Số chiều của dàn là $N = kn$.

::: proposition prop:pqcs-module-worst-case (Langlois và Stehlé)
Cho $n$ là một lũy thừa của 2, cho $k \ge 1$ và $N = kn$, và cho $\alpha \in (0, 1)$ và một số nguyên $q \ge 2$ mà ta biết các thừa số, sao cho $\alpha q > 2\sqrt{k} \, \omega(\sqrt{\log n})$.

(a) Giả sử một thuật toán hiệu quả giải được bài toán tìm kiếm module-LWE hạng $k$ với môđun $q$ và các lỗi có phân phối chuẩn với độ rộng không vượt quá $\alpha q$. Khi đó có một thuật toán lượng tử hiệu quả làm việc sau trên mọi dàn môđun $L$ hạng $k$. Thuật toán tìm $N$ vectơ độc lập của $L$ có độ dài không vượt quá $\gamma \, \eta_\varepsilon(L)$, với $\gamma = \tilde O(k \sqrt n / \alpha)$ và một $\varepsilon$ không đáng kể.

(b) Nếu thêm vào đó $q$ là một số nguyên tố với $q \le \mathrm{poly}(N)$ và $q \equiv 1 \pmod{2n}$, thì một thuật toán hiệu quả cho bài toán quyết định cho một thuật toán hiệu quả cho bài toán tìm kiếm.
:::

Ở đây $\omega(\sqrt{\log n})$ là một hàm cố định tăng nhanh hơn $\sqrt{\log n}$, $\tilde O$ là ký hiệu của Mục 10.8, và $\eta_\varepsilon$ là tham số làm trơn của @def:latw-smoothing. Bài toán của (a) là một dạng của $\mathrm{SIVP}_\gamma$ với $\eta_\varepsilon(L)$ thay cho $\lambda_N(L)$. Ta không chứng minh mệnh đề này. Đây là Định lý 4.7 của tài liệu gốc, và chứng minh của định lý đi theo kế hoạch của Mục 10.8 với các dàn môđun thay cho mọi dàn [@langloisstehle2015, Định lý 4.7]. Trong tài liệu gốc, các lỗi có phân phối chuẩn liên tục với độ rộng có thể khác nhau theo từng tọa độ, và bí mật nằm trong một bản sao co giãn $\frac1n R$ của vành [@lpr2013]. Với $k = N$ và $n = 1$, hệ số là $\gamma = \tilde O(N/\alpha)$, đúng bằng hệ số của @thm:latw-regev-worst-case.

Mệnh đề không bao gồm các tham số của các tiêu chuẩn. Các lỗi của các tiêu chuẩn không có phân phối chuẩn, và $q = 3329$ không đồng dư với $1$ theo môđun $512$, nên (b) như được phát biểu không áp dụng cho số này. Định lý 4.8 của tài liệu gốc chuyển sang các môđun khác, với cái giá phải trả ở độ rộng của các lỗi. Cũng như định lý của Regev (@pit:latw-reduction-parameters), mệnh đề này ủng hộ việc chọn bài toán, không ủng hộ các con số trong bài toán. Những người thiết kế ML-KEM ước lượng độ an toàn của lược đồ bằng độ an toàn của LWE thông thường với số chiều $kn$. Theo lời của họ, “các tấn công tốt nhất đã biết lên bài toán MLWE nền tảng trong Kyber không sử dụng cấu trúc trong dàn” [@kyberspec2021, Mục 5.1].

## Cấu trúc tiết kiệm được gì

Ta đếm số byte ở số chiều của ML-KEM-768, là $kn = 3 \cdot 256 = 768$, với $q = 3329$. Một số theo môđun $q$ chiếm 12 bit, vì $q < 2^{12}$.

Lấy hệ mã hóa Regev của @def:latw-regev với $n = 768$, và cho $m$ là số mẫu nhỏ nhất làm cho $\delta$ của @eq:latw-leftover không vượt quá $2^{-128}$. Số đó là $m = 9252$. Khóa công khai có $(n + 1)m = 7114788$ số, tức là $10672182$ byte. Mỗi bit của thông điệp tốn một bản mã gồm $n + 1$ số. Với một ma trận gồm 256 bí mật như trong @exr:latw-many-bits, cận của bổ đề băm phần dư cần $m = 12236$, và khóa tăng lên $18794496$ byte, trong khi một bản mã cho 256 bit giảm xuống $1536$ byte. Ngay cả khi $A$ đến từ một hạt giống 32 byte, các hàng của $B$ vẫn chiếm $4698624$ byte.

ML-KEM-768 làm việc với $k = 3$ và $n = 256$. Ma trận $A$ của lược đồ có 9 phần tử trong $R_q$, nên $2304$ số đại diện cho $768^2 = 589824$ phần tử của $\bar A$, tức là ít hơn $n = 256$ lần. Ma trận đến từ một hạt giống 32 byte. Phần còn lại của khóa là một vectơ trong $R_q^3$, gồm $768$ số. Khóa có $1184$ byte, và một bản mã cho 256 bit có $1088$ byte, như @sec:pqcs-ml-kem đếm.

| Lược đồ với số chiều 768, $q = 3329$ | Khóa công khai (byte) | Bản mã cho 256 bit (byte) |
|---|---|---|
| Regev, một bit cho mỗi bản mã, $m = 9252$ | 10672182 | 295296 |
| Regev với 256 bí mật, $m = 12236$ | 18794496 | 1536 |
| ML-KEM-768 | 1184 | 1088 |

Lược đồ của ML-KEM không giống hệt hệ mã hóa Regev. Lược đồ không cần cận của bổ đề băm phần dư, nên $m$ bằng $k$ chứ không gần $(n + 1)\log_2 q$, và lược đồ làm tròn bản mã. @sec:pqcs-ml-kem trình bày các thay đổi này.

::: check chk:pqcs-module-lwe
1. Trong $\mathbb{Z}_{17}[X]/(X^4 + 1)$, tính $X^3 \cdot (1 + X)$.
2. Viết ma trận $M_a$ với $a = 1 + 2X$ và $n = 4$.
3. Chỉ ra rằng các nghiệm của $X^8 + 1$ trong $\mathbb{C}$ là các căn nguyên thủy của đơn vị cấp 16.
4. Cho $k = 2$ và $n = 4$. Có bao nhiêu số theo môđun $q$ xác định ma trận $A$ của @def:pqcs-module-lwe với $m = 2$, và ma trận $\bar A$ của cùng đầu vào đó, khi xem là đầu vào của LWE thông thường, có bao nhiêu phần tử?
:::
