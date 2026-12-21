---
title: Chứng minh tính nguyên tố bằng đường cong
source: content/T4-elliptic-curves/07-cryptography/05-eccr-ecpp.md
source_hash: "98a0c1b3"
translator: agent
reviewed_by: ""
---

Một phép thử số có lẽ nguyên tố như Miller-Rabin cho biết $N$ là số nguyên tố với độ tin cậy cao, nhưng nó không cho một chứng minh. Phép thử Pocklington (@thm:prt-pocklington) cho một chứng minh khi $N - 1$ có một phần đã phân tích lớn: nó cần $N - 1 = FR$ với $F \geq \sqrt{N}$ và các ước nguyên tố của $F$ đã biết. Với hầu hết các $N$ lớn, không ai phân tích được $N - 1$ đến mức đó. Nhóm $(\mathbb{Z}/N\mathbb{Z})^\times$ chỉ có một cấp $N - 1$, và một lần nữa các đường cong cho ta nhiều cấp.

## Tiêu chuẩn

Bản tương tự cho đường cong thay $N - 1$ bằng một bội $m$ của cấp của một điểm. Nó dùng số học modulo $N$ của @sec:eccr-ecm.

::: theorem thm:eccr-ecpp (Tiêu chuẩn Goldwasser-Kilian)
Cho $N > 1$ với $\gcd(N, 6) = 1$. Cho $E : y^2 = x^3 + ax + b$ với $\gcd(4a^3 + 27b^2, N) = 1$, và cho $P$ là một điểm của $E$ modulo $N$. Cho $m \geq 1$, và cho $q$ là một ước nguyên tố của $m$ với $q > (N^{1/4} + 1)^2$. Giả sử phép tính $P' = (m/q)P$ modulo $N$ cho một điểm afin, phép tính $qP'$ cho $O$, và mọi nghịch đảo trong cả hai phép tính đều tồn tại. Khi đó $N$ là số nguyên tố.
:::

::: proof
Giả sử $N$ là hợp số, và cho $p$ là ước nguyên tố nhỏ nhất của nó, nên $p \leq \sqrt{N}$. Khi đó $p > 3$ và $p \nmid 4a^3 + 27b^2$, nên $E$ modulo $p$ là một đường cong eliptic. Mọi nghịch đảo đều tồn tại, nên theo @sec:eccr-ecm, các phép tính rút gọn modulo $p$ thành luật nhóm của $E(\mathbb{F}_p)$.

Điểm $P'$ là afin, nên $P' \bmod p \neq O$, trong khi $q(P' \bmod p) = O$. Vì $q$ nguyên tố, $P' \bmod p$ có cấp $q$, và $q \leq \#E(\mathbb{F}_p)$. Chặn Hasse (@thm:ecff-hasse) cho $\#E(\mathbb{F}_p) \leq p + 1 + 2\sqrt{p} = (\sqrt{p} + 1)^2$. Với $\sqrt{p} \leq N^{1/4}$, điều này cho $q \leq (N^{1/4} + 1)^2$, mâu thuẫn.
:::

Định lý này có dạng của phép thử Pocklington. Số nguyên tố $q$ đóng vai trò của phần đã phân tích $F$, và chặn $(N^{1/4} + 1)^2$, cỡ $\sqrt{N}$, có cùng độ lớn. Nhưng bản thân $q$ cũng phải được chứng minh là nguyên tố. Nó nhỏ hơn $N$, nên chứng minh có thể đệ quy.

## Các chứng chỉ

Goldwasser và Kilian biến định lý thành một thuật toán [@goldwasser1999]. Bắt đầu với một số có lẽ nguyên tố $N$.

1. Chọn một đường cong ngẫu nhiên và đếm $\#E(\mathbb{F}_N)$ bằng thuật toán Schoof, thuật toán này chạy trong thời gian đa thức theo $\log N$.
2. Lặp lại cho đến khi $\#E(\mathbb{F}_N) = kq$ với $k$ nhỏ và $q$ là một số có lẽ nguyên tố lớn hơn $(N^{1/4} + 1)^2$.
3. Tìm một điểm $P$ với $kP \neq O$; khi đó $q(kP) = O$. Nếu một phép tính thất bại, $N$ là hợp số.
4. Chứng minh $q$ nguyên tố theo cùng cách.

Bước 2 cần bao nhiêu đường cong? Các cấp phân bố trên khoảng của @thm:ecff-hasse. Cho $k$ là phần của cấp gồm các số nguyên tố dưới một chặn nhỏ, sao cho $q$ gần $N/k$. Theo [[prime-number-theorem|định lý số nguyên tố]], một số ngẫu nhiên cỡ đó là số nguyên tố với xác suất khoảng $1/\ln N$, và cao hơn khi các ước nhỏ của nó đã bị loại bỏ. Vậy cuộc tìm kiếm thử cỡ $\ln N$ đường cong, mỗi đường cong với số điểm riêng của nó.

Mỗi bước chia số đó cho khoảng $k$, nên chuỗi có khoảng $\log N$ mắt xích. Nó kết thúc tại một số nguyên tố đủ nhỏ để dùng phép chia thử. Danh sách các mắt xích, cùng các đường cong và các điểm, là một chứng chỉ **chứng minh tính nguyên tố bằng đường cong eliptic**. Ai cũng có thể kiểm tra nó bằng vài phép nhân bội cho mỗi mắt xích, nhanh hơn nhiều so với việc tìm ra nó.

::: example ex:eccr-ecpp-chain (Một chuỗi bắt đầu từ $10^9 + 7$)
Cho $N = 1000000007$, đường cong $y^2 = x^3 + 3x + 1$ và $P = (0, 1)$. Các bước 1 đến 6 của @alg:ecff-order tìm được $m = 1000037829$ với $mP = O$. Cấp của $P$ là $7q$, lớn hơn nhiều so với $4\sqrt{N}$, nên theo @prop:ecff-bsgs-order, $m = \#E(\mathbb{F}_N)$. Ở đây $m = 21q$ với $q = 47620849$ nguyên tố, và $q$ lớn hơn $(N^{1/4} + 1)^2 \approx 31979$. Điểm $21P$ là afin, và $q \cdot 21P = O$. Vậy $N$ là số nguyên tố khi $q$ là số nguyên tố.

Chuỗi tiếp tục với các đường cong $y^2 = x^3 + ax + 1$ và $P = (0, 1)$ với các giá trị khác của $a$, xuống đến 37 (@fig:eccr-ecpp).
:::

Việc tìm một mắt xích thì chậm, nhưng kiểm tra một mắt xích thì nhanh. Ví dụ tiếp theo kiểm tra mắt xích cuối bằng tay.

::: example ex:eccr-ecpp-check (Kiểm tra mắt xích cuối)
Mắt xích cuối của @fig:eccr-ecpp chứng minh 197 nguyên tố từ 37. Đường cong là $y^2 = x^3 + x + 1$ modulo 197, với $P = (0, 1)$ và $k = 6$. Nhân đôi $P$ dùng hệ số góc $1/2 \equiv 99$ và cho $2P = (148, 122)$. Rồi $3P = (72, 20)$, và $P' = 6P = (90, 83)$ là afin. Phương pháp nhân đôi và cộng theo $37 = 100101_2$ cho $36P' = (90, 114)$. Vì $83 + 114 = 197$, điểm này là $-P'$, nên $37P' = O$.

Mọi nghịch đảo dọc đường đều tồn tại. Chặn là $(197^{1/4} + 1)^2 \approx 22.5 < 37$. Vậy @thm:eccr-ecpp chứng minh 197 nguyên tố khi 37 nguyên tố, và 37 nguyên tố theo phép chia thử.
:::

::: figure fig:eccr-ecpp {fig=t4-eccr-ecpp width=0.95}
Một chứng chỉ cho $10^9 + 7$ theo @thm:eccr-ecpp. Mỗi mũi tên từ $N$ tới $q$ mang đường cong $y^2 = x^3 + ax + 1$ với $P = (0, 1)$, cho bởi $a$, và thừa số $k = m/q$. Bảy số nguyên tố là $1000000007$, $47620849$, $2380373$, $1189703$, $10631$, $197$ và $37$, và số cuối là nguyên tố theo phép chia thử.
:::

Goldwasser và Kilian chứng minh rằng phương pháp của họ chạy trong thời gian kỳ vọng đa thức với mọi số nguyên tố trừ một tỉ lệ triệt tiêu. Bước tốn kém là việc đếm điểm. Atkin và Morain tránh được bước đó [@atkin1993]. Họ viết $4N = t^2 + |D|s^2$ với một biệt thức nhỏ $D < 0$, rồi dựng một đường cong có đúng $N + 1 - t$ điểm trên $\mathbb{F}_N$. Đường cong có phép nhân phức bởi một vành bậc hai ảo có biệt thức $D$, và cách dựng nó dùng các đa thức lớp của Chương 10.

::: check chk:eccr-ecpp
1. Kiểm tra chặn của @thm:eccr-ecpp cho mắt xích của @fig:eccr-ecpp từ 10631 tới 197.
2. Vì sao $q$ phải là số nguyên tố trong @thm:eccr-ecpp? Chỉ ra bước của chứng minh sẽ thất bại nếu không như vậy.
3. Trong @ex:eccr-ecpp-chain, $m$ được tìm ra với giả định $N$ nguyên tố. Vì sao điều đó không làm yếu chứng minh?
:::
