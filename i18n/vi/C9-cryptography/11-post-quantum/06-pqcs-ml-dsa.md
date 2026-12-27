---
title: "ML-DSA"
source: content/C9-cryptography/11-post-quantum/06-pqcs-ml-dsa.md
source_hash: "14dbe28e"
translator: agent
reviewed_by: ""
---

FIPS 204 đưa ra lược đồ chữ ký ML-DSA, xây dựng từ bản dự tuyển CRYSTALS-Dilithium [@fips204]. Theo lời của tiêu chuẩn, ML-DSA “sử dụng cấu trúc Fiat-Shamir có hủy”. Ngoài bước loại bỏ, phép ký của lược đồ có cấu trúc tương tự chữ ký Schnorr (@def:dsig-schnorr). Mục này nói về bước đó và về lược đồ bao quanh bước đó. Ta chỉ ra vì sao một người ký thuộc loại này đôi lúc phải vứt bỏ câu trả lời của mình, và ta chứng minh rằng các câu trả lời được giữ không cho biết gì về khóa. Sau đó ta đưa ra lược đồ của tiêu chuẩn, chứng minh rằng các chữ ký của lược đồ qua được phép kiểm tra, và suy ra số lần thử và các kích thước của lược đồ.

## Một câu trả lời làm lộ khóa

Trong giao thức Schnorr, câu trả lời là $s = k + e x \bmod q$ với một số dùng một lần $k \in \mathbb{Z}/q\mathbb{Z}$ phân phối đều. Với $x$ và $e$ cố định, ánh xạ $k \mapsto k + e x$ là một song ánh của $\mathbb{Z}/q\mathbb{Z}$. Vậy $s$ có phân phối đều, dù khóa là gì. Câu trả lời che giấu hoàn toàn khóa, và chỉ một số dùng một lần bị lặp lại mới làm lộ khóa (@eq:dsig-extract).

ML-DSA làm việc trong vành $R_q$ của @def:pqcs-ring với $n = 256$ và $q = 8380417$. Khóa $s$ của lược đồ có các hệ số nhỏ, và câu thách đấu $c$ có các hệ số trong $\{-1, 0, 1\}$. Số dùng một lần $y$ được rút với các hệ số trong một khoảng nhỏ hơn $q$ rất nhiều, và bên kiểm tra chỉ chấp nhận một câu trả lời có các hệ số nhỏ (FIPS 204, Mục 3). Câu trả lời là $z = y + c s$. Các hệ số của $z$ là các số nguyên có độ lớn vừa phải, và tổng không bao giờ vòng lại theo môđun $q$. Vậy lập luận cho giao thức Schnorr không dùng được ở đây. Số dùng một lần chỉ có phân phối đều trên một hộp, và $z$ có phân phối đều trên hộp đó sau khi dời đi $c s$. Tiêu chuẩn nói rằng câu trả lời “sẽ bị lệch theo một hướng liên quan đến giá trị riêng tư”. Chỉ một hệ số đã cho thấy hiện tượng này.

::: example ex:pqcs-aborts-one (Bước loại bỏ trong một chiều)
Cho số dùng một lần $y$ có phân phối đều trên $\{-8, \dots, 8\}$, một tập gồm 17 số nguyên. Cho câu thách đấu là $c = 1$, và so sánh hai khóa $s = 2$ và $s = -1$. Khi đó $\lvert c s \rvert \le 2$, nên ta đặt $\beta = 2$.

Không có phép kiểm tra, câu trả lời $z = y + c s$ có phân phối đều trên $\{-6, \dots, 10\}$ với $s = 2$ và trên $\{-9, \dots, 7\}$ với $s = -1$. Các câu trả lời $8$, $9$ và $10$ chỉ xuất hiện với $s = 2$, và các câu trả lời $-9$, $-8$ và $-7$ chỉ xuất hiện với $s = -1$. Ngoài ra, $y$ có trung bình $0$, nên $z$ có trung bình $c s$. Một người quan sát lấy trung bình của nhiều câu trả lời với các câu thách đấu đã biết sẽ biết được khóa.

Bây giờ cho người ký chỉ giữ $z$ khi $\lvert z \rvert \le 8 - 2 = 6$. Với khóa nào trong hai khóa, một câu trả lời được giữ $z$ cũng đến từ đúng một số dùng một lần, $y = z - c s$, và số dùng một lần này nằm trong $\{-8, \dots, 8\}$. Vậy 13 trong 17 số dùng một lần qua được, và mỗi câu trả lời được giữ có xác suất $\frac{1}{13}$. Câu trả lời được giữ có phân phối đều trên $\{-6, \dots, 6\}$ với cả hai khóa. Một lần thử qua được với xác suất $\frac{13}{17}$, và số lần thử trung bình là $\frac{17}{13} \approx 1.31$. @fig:pqcs-aborts minh họa bốn phân phối.
:::

::: figure fig:pqcs-aborts {fig=c9-pqcs-aborts width=1.0}
Phân phối của câu trả lời $z = y + c s$ của @ex:pqcs-aborts-one, với $y$ phân phối đều trên $\{-8, \dots, 8\}$ và $c = 1$. Bên trái: không có phép kiểm tra, các phân phối với hai khóa $s = 2$ và $s = -1$ là các bản dời của nhau; các cột nhạt nằm ngoài dải $\lvert z \rvert \le 6$. Bên phải: các câu trả lời được giữ có cùng phân phối đều trên $\{-6, \dots, 6\}$ với cả hai khóa.
:::

## Phép loại bỏ giúp che giấu khóa

Ví dụ trên là một trường hợp của một sự kiện tổng quát. Chứng minh đi theo ý tưởng của @thm:rejection-correct, với một tập hữu hạn thay cho một mật độ.

::: theorem thm:pqcs-aborts (Phép loại bỏ giúp che giấu khóa)
Cho $Y$ và $S$ là các tập con hữu hạn khác rỗng của $\mathbb{Z}^m$, và cho $V \subseteq \mathbb{Z}^m$ là một tập các độ dời sao cho $z - v \in Y$ với mọi $z \in S$ và $v \in V$. Cố định $v \in V$. Một lần thử rút $y$ theo phân phối đều từ $Y$, độc lập với mọi lần thử trước đó, và đặt $z = y + v$. Lần thử qua được nếu $z \in S$. Lặp lại các lần thử cho đến lần qua được đầu tiên, gọi $Z$ là câu trả lời của lần thử đó và $N$ là số lần thử. Khi đó:

1. Mỗi lần thử qua được với xác suất $p = \lvert S \rvert / \lvert Y \rvert$, và $N$ có phân phối hình học với tham số $p$. Vậy $\mathbb{E}[N] = \lvert Y \rvert / \lvert S \rvert$.
2. Biến $Z$ có phân phối đều trên $S$.
3. Hai biến $Z$ và $N$ độc lập.

Vậy phân phối đồng thời của $(Z, N)$ là như nhau với mọi độ dời $v \in V$.
:::

::: proof
Xét một lần thử. Với $z \in S$, câu trả lời là $z$ đúng khi $y = z - v$, và $z - v \in Y$ theo điều kiện trên $S$. Vậy
$$ \Pr[\text{lần thử qua được với câu trả lời } z] = \Pr[y = z - v] = \frac{1}{\lvert Y \rvert} \quad \text{với mỗi } z \in S . $$ {#eq:pqcs-abort-one-try}
Các giá trị $z$ phân biệt cho các số dùng một lần phân biệt, nên các biến cố này rời nhau. Tổng của chúng trên $z \in S$ cho xác suất $p = \lvert S \rvert / \lvert Y \rvert$ để lần thử qua được.

Các lần thử dùng các số dùng một lần độc lập, nên chúng là các phép thử độc lập, mỗi phép thử thành công với xác suất $p$. Số thứ tự $N$ của lần thành công đầu tiên có phân phối hình học với tham số $p$ (@def:geometric), với trung bình $1/p$ (@prop:dl-geometric-mean-variance). Đây là phần 1.

Với $n \ge 1$ và $z \in S$, biến cố $\{N = n, Z = z\}$ nói rằng các lần thử $1$ đến $n - 1$ thất bại và lần thử $n$ qua được với câu trả lời $z$. Theo tính độc lập và @eq:pqcs-abort-one-try,
$$ \Pr[N = n, \ Z = z] = (1 - p)^{n-1} \cdot \frac{1}{\lvert Y \rvert} = (1 - p)^{n-1} p \cdot \frac{1}{\lvert S \rvert} . $$
Lấy tổng theo $n$, ta được $\Pr[Z = z] = 1/\lvert S \rvert$, và đây là phần 2. Xác suất đồng thời là tích của $\Pr[N = n]$ và $\Pr[Z = z]$, và đây là phần 3. Cả $p$ lẫn phân phối của $Z$ đều không chứa $v$, và điều này cho khẳng định cuối cùng.
:::

Theo ngôn ngữ của @def:rejection-sampler, mật độ mục tiêu là phân phối đều trên $S$, mật độ đề xuất là phân phối của $y + v$, và $M = \lvert Y \rvert / \lvert S \rvert$. Tỉ số $f / (M g)$ bằng $1$ trên $S$ và bằng $0$ ngoài $S$. Vậy phép kiểm tra không cần thêm đồng xu nào: phép kiểm tra chỉ hỏi điều kiện $z \in S$ có đúng không.

Cách chọn các tập thường dùng là một cặp hộp. Đặt $Y = \{-\gamma, \dots, \gamma\}^m$, cho $V$ là tập các $v$ với $\lVert v \rVert_\infty \le \beta$, trong đó $\beta < \gamma$, và đặt $S = \{-(\gamma - \beta), \dots, \gamma - \beta\}^m$. Nếu $\lvert z_i \rvert \le \gamma - \beta$ và $\lvert v_i \rvert \le \beta$ thì $\lvert z_i - v_i \rvert \le \gamma$, nên điều kiện được thỏa mãn. Một lần thử qua được với xác suất
$$ p = \Big( \frac{2(\gamma - \beta) + 1}{2\gamma + 1} \Big)^m = (1 - x)^m , \qquad x = \frac{2\beta}{2\gamma + 1} . $$ {#eq:pqcs-abort-box}
Số mũ $m$ làm cho xác suất này nhỏ, trừ khi $\gamma$ lớn so với $m \beta$. Theo bất đẳng thức Bernoulli, $(1 - x)^m \ge 1 - m x$. Nếu $\gamma \ge 2 m \beta$ thì $x < \beta / \gamma \le 1/(2m)$, nên $p > \frac12$ và $\mathbb{E}[N] < 2$. Cái giá là một câu trả lời lớn hơn: các hệ số của câu trả lời đạt tới $\gamma - \beta$, lớn hơn rất nhiều so với các hệ số $\beta$ của $c s$.

FIPS 204 dùng các tập thuộc loại này. Tiêu chuẩn rút các hệ số của $y$ từ $\{-\gamma_1 + 1, \dots, \gamma_1\}$, và loại bỏ khi $\lVert z \rVert_\infty \ge \gamma_1 - \beta$ (Thuật toán 7, dòng 23). Ở đây $\beta = \tau \eta$ là một cận cho các hệ số của $c s$; giá trị của $\beta$ là $78$, $196$ và $120$ với ba bộ tham số. Tập $S$ các câu trả lời với $\lVert z \rVert_\infty < \gamma_1 - \beta$ thỏa mãn điều kiện của @thm:pqcs-aborts. Vòng lặp của tiêu chuẩn cũng kiểm tra các giá trị khác trong cùng lần thử (Thuật toán 7, các dòng 23 và 28).

## Fiat-Shamir có hủy

Lyubashevsky đã biến ý tưởng này thành một phương pháp tạo chữ ký [@lyubashevsky2009]. Ta bắt đầu từ một lược đồ định danh (@def:dsig-identification) mà bên chứng minh có thể từ chối trả lời sau khi thấy câu thách đấu. Một lần từ chối kết thúc lần chạy, và một lần chạy mới bắt đầu với một cam kết mới. Bên kiểm tra chỉ thấy các lần chạy kết thúc bằng một câu trả lời. **Fiat-Shamir có hủy** là lược đồ chữ ký mà ta nhận được từ một giao thức như vậy bằng phương pháp của Fiat và Shamir, với câu thách đấu được tính bằng giá trị băm của cam kết và thông điệp. Với một khóa $s$, một ánh xạ công khai $y \mapsto w$ cho cam kết và một hàm băm $H$, việc ký một thông điệp $\mu$ diễn ra như sau.

1. Rút một số dùng một lần mới $y$ theo phân phối đều từ $Y$, và tính cam kết $w$ từ $y$.
2. Tính câu thách đấu $c = H(w, \mu)$.
3. Tính $z = y + c s$. Nếu $z \notin S$, vứt bỏ $y$, $w$, $c$ và $z$, và quay lại bước 1.
4. Trả về chữ ký, gồm $z$ và $c$ hoặc $w$.

Trong giao thức tương tác, bên kiểm tra rút $c$ độc lập với $y$. Khi đó @thm:pqcs-aborts áp dụng được với mỗi $c$ cố định, với $v = c s$. Trong chữ ký, $c = H(w, \mu)$ được tính từ $y$. Ta mô hình hóa $H$ như một máy tiên tri ngẫu nhiên (@def:hmsg-random-oracle). Nếu điểm $(w, \mu)$ chưa được hỏi trước đó thì $c$ có phân phối đều và độc lập với $y$, và định lý lại áp dụng được với mỗi giá trị của $c$.

Ba quy tắc suy ra từ định lý và từ Chương 8.

- Một câu trả lời bị loại không bao giờ được rời khỏi người ký. Các câu trả lời được giữ và bị loại gộp lại có phân phối đã dời của @ex:pqcs-aborts-one, và phân phối đó làm lộ khóa.
- Mỗi lần thử cần một số dùng một lần mới. Hai câu trả lời $z = y + c s$ và $z' = y + c' s$ với cùng một số dùng một lần cho $z - z' = (c - c') s$. Đây chính là cách làm lộ khóa đã thấy ở @eq:dsig-extract. FIPS 204 nói rằng “người ký bắt đầu lại từ một giá trị mới của” $y$.
- Số lần thử có thể bị nhìn thấy, chẳng hạn qua thời gian ký. Mỗi lần thử qua được với xác suất $\lvert S \rvert / \lvert Y \rvert$, dù câu thách đấu và khóa là gì. Vậy phân phối của $N$ không cho biết gì về $s$, và theo phần 3 của định lý, $N$ cũng không cho biết gì về câu trả lời được giữ.

Về sau Lyubashevsky dùng các phân phối chuẩn thay cho hộp đều [@lyubashevsky2012]. Khi đó tỉ số $f / (M g)$ nhận các giá trị giữa $0$ và $1$, không chỉ hai giá trị này, nên phép kiểm tra cần thêm đồng xu của @def:rejection-sampler. ML-DSA giữ hộp đều, và với hộp đều phép kiểm tra là một phép so sánh các số nguyên.

## Lược đồ của FIPS 204

**ML-DSA** là lược đồ chữ ký của FIPS 204. Lược đồ là Fiat-Shamir có hủy trên vành $R_q$ với $n = 256$ và số nguyên tố $q = 8380417 = 2^{23} - 2^{13} + 1$, với học với lỗi trên môđun cho khóa [@fips204, Mục 3.2]. Vì 512 chia hết $q - 1$, các tích trong $R_q$ dùng phép biến đổi đầy đủ của @sec:pqcs-ntt.

Ta viết các vectơ dưới dạng hàng, như trong @sec:pqcs-ml-kem. Một hạt giống $\rho$ cho ma trận công khai $A \in R_q^{\ell \times k}$. Khóa bí mật chứa $s_1 \in R^{\ell}$ và $s_2 \in R^k$ với các hệ số trong $\{-\eta, \dots, \eta\}$, và $t = s_1 A + s_2$. Vậy $(A, t)$ là một đầu vào của bài toán trong @def:pqcs-module-lwe, với bí mật nhỏ và các lỗi nhỏ. FIPS 204 viết $t = A s_1 + s_2$ với các cột, nên ma trận của tiêu chuẩn là $A^{\mathsf T}$ của chúng ta.

Hai ý tưởng làm cho lược đồ ngắn hơn phương pháp đơn giản của mục trước. Thứ nhất, khóa công khai không chứa toàn bộ $t$. Mỗi hệ số được tách thành $t = t_1 2^d + t_0$ với $d = 13$ và $\lvert t_0 \rvert \le 2^{12}$, và khóa công khai chỉ chứa $t_1$. Thứ hai, chữ ký không chứa cam kết $w = y A$. Hàm băm chỉ thấy phần cao $w_1$ của $w$, và bên kiểm tra tính lại $w_1$ từ $z$, $c$, $t_1$ và một gợi ý ngắn.

Các ánh xạ cho các bước này tác động lên từng hệ số của từng đa thức. Với $x \in \mathbb{Z}_q$, ký hiệu $\lvert x \rvert$ là giá trị tuyệt đối của đại diện của $x$ trong $\{-(q-1)/2, \dots, (q-1)/2\}$, và ký hiệu $\lVert v \rVert_\infty$ là giá trị $\lvert x \rvert$ lớn nhất trên các hệ số $x$ của $v$. Với $r \in \mathbb{Z}_q$, gọi $r^+$ là đại diện của $r$ trong $\{0, \dots, q - 1\}$.

- Power2Round$(r) = (r_1, r_0)$, trong đó $r_0 \equiv r^+ \pmod{2^d}$ với $-2^{d-1} < r_0 \le 2^{d-1}$, và $r_1 = (r^+ - r_0)/2^d$ [@fips204, Thuật toán 35].
- Đặt $\alpha = 2 \gamma_2$, là một ước của $q - 1$, và đặt $m = (q - 1)/\alpha$. Cho $r_0 \equiv r^+ \pmod \alpha$ với $-\gamma_2 < r_0 \le \gamma_2$. Decompose$(r)$ là $(0, r_0 - 1)$ nếu $r^+ - r_0 = q - 1$, và là $((r^+ - r_0)/\alpha, r_0)$ trong trường hợp còn lại [@fips204, Thuật toán 36]. HighBits và LowBits là phần thứ nhất và phần thứ hai của Decompose.
- MakeHint$(z, r)$ bằng $1$ nếu $\mathrm{HighBits}(r + z) \ne \mathrm{HighBits}(r)$, và bằng $0$ trong trường hợp còn lại. Với $(r_1, r_0) = \mathrm{Decompose}(r)$, UseHint$(h, r)$ là $(r_1 + 1) \bmod m$ nếu $h = 1$ và $r_0 > 0$, là $(r_1 - 1) \bmod m$ nếu $h = 1$ và $r_0 \le 0$, và là $r_1$ nếu $h = 0$ [@fips204, Thuật toán 39 và 40].

Ở đây $m = 44$ với ML-DSA-44 và $m = 16$ với hai bộ còn lại. Trong mọi trường hợp, $r \equiv r_1 \alpha + r_0 \pmod q$ với $0 \le r_1 < m$ và $\lvert r_0 \rvert \le \gamma_2$. Ngoại lệ trong Decompose dành cho các $r^+$ gần $q - 1$. Ở đó quy tắc đơn giản sẽ cho $r_1 = m$, và vì $m \alpha = q - 1 \equiv -1$, các giá trị $r$ này nhận $r_1 = 0$ và một phần thấp giảm đi 1.

::: proposition prop:pqcs-rounding (Các bit cao dưới các thay đổi nhỏ)
Cho $r, s, z \in \mathbb{Z}_q$, và cho $0 \le \beta < \gamma_2$.

1. Nếu $\lvert s \rvert \le \beta$ và $\lvert \mathrm{LowBits}(r) \rvert < \gamma_2 - \beta$ thì $\mathrm{HighBits}(r + s) = \mathrm{HighBits}(r)$.
2. Nếu $\lvert z \rvert \le \gamma_2$ thì $\mathrm{UseHint}(\mathrm{MakeHint}(z, r), r) = \mathrm{HighBits}(r + z)$.
:::

::: proof
Đặt $O_0 = \{-\gamma_2, \dots, \gamma_2\}$, và đặt $O_j = \{-\gamma_2 + 1, \dots, \gamma_2\}$ với $1 \le j < m$. Trước hết ta chứng minh sự kiện sau.

(\*) Với $0 \le j < m$ và một số nguyên $e$: nếu $r \equiv j \alpha + e \pmod q$ và $e \in O_j$ thì $\mathrm{Decompose}(r) = (j, e)$. Ngoài ra, $\mathrm{LowBits}(r) \in O_{\mathrm{HighBits}(r)}$ với mọi $r$.

Nếu $j \ge 1$ hoặc $e \ge 0$ thì $0 \le j \alpha + e \le (m - 1)\alpha + \gamma_2 = q - 1 - \gamma_2$. Vậy $r^+ = j \alpha + e$, và $r_0 = e$ vì $-\gamma_2 < e \le \gamma_2$. Khi đó $r^+ - r_0 = j \alpha < q - 1$, và Decompose cho $(j, e)$. Nếu $j = 0$ và $e < 0$ thì $r^+ = q + e = m \alpha + 1 + e$ với $-\gamma_2 < 1 + e \le 0$. Vậy $r_0 = 1 + e$ và $r^+ - r_0 = m \alpha = q - 1$, và Decompose cho $(0, e)$. Với khẳng định cuối, phần thứ hai của Decompose$(r)$ nằm trong $\{-\gamma_2 + 1, \dots, \gamma_2\}$ ngoài trường hợp ngoại lệ. Trong trường hợp ngoại lệ, phần này là $r^+ - q$ với $q - 1 - \gamma_2 < r^+ \le q - 1$, nên phần này nằm trong $\{-\gamma_2, \dots, -1\}$, và phần thứ nhất là $0$.

Phần 1. Đặt $(j, e) = \mathrm{Decompose}(r)$. Khi đó $r + s \equiv j \alpha + (e + s)$ và $\lvert e + s \rvert < \gamma_2$, nên $e + s \in O_j$. Theo (\*), $\mathrm{HighBits}(r + s) = j$.

Phần 2. Đặt $(j, e) = \mathrm{Decompose}(r)$, nên $e \in O_j$, và lấy đại diện của $z$ với $\lvert z \rvert \le \gamma_2$. Khi đó $r + z \equiv j \alpha + (e + z)$. Nếu $e + z \in O_j$ thì $\mathrm{HighBits}(r + z) = j$ theo (\*). Vậy gợi ý là $0$, và UseHint cho $j$. Bây giờ giả sử $e + z \notin O_j$.

Nếu $e > 0$ thì $1 - \gamma_2 \le e + z \le 2 \gamma_2$, nên $e + z > \gamma_2$. Đặt $e' = e + z - \alpha$, để $-\gamma_2 < e' \le 0$ và $r + z \equiv (j + 1)\alpha + e'$. Nếu $j + 1 < m$ thì $e' \in O_{j+1}$, và $\mathrm{HighBits}(r + z) = j + 1$ theo (\*). Nếu $j + 1 = m$ thì $(j + 1)\alpha = q - 1 \equiv -1$, nên $r + z \equiv e' - 1$ với $e' - 1 \in O_0$, và $\mathrm{HighBits}(r + z) = 0$. Trong cả hai trường hợp, $\mathrm{HighBits}(r + z) = (j + 1) \bmod m$.

Nếu $e \le 0$ thì $-2 \gamma_2 \le e + z \le \gamma_2$. Với $j \ge 1$, điều này cho $e + z \le -\gamma_2$. Khi đó $r + z \equiv (j - 1)\alpha + (e + z + \alpha)$ với $0 \le e + z + \alpha \le \gamma_2$, nên $\mathrm{HighBits}(r + z) = j - 1$ theo (\*). Với $j = 0$, điều này cho $e + z < -\gamma_2$. Vì $(m - 1)\alpha = q - 1 - \alpha \equiv -\alpha - 1$, ta có $r + z \equiv (m - 1)\alpha + (e + z + \alpha + 1)$ với $1 \le e + z + \alpha + 1 \le \gamma_2$. Vậy $\mathrm{HighBits}(r + z) = m - 1$. Trong cả hai trường hợp, $\mathrm{HighBits}(r + z) = (j - 1) \bmod m$.

Vì $m \ge 2$, trong hai trường hợp này $\mathrm{HighBits}(r + z) \ne j$. Vậy gợi ý là $1$, và UseHint cho $(j + 1) \bmod m$ khi $e > 0$ và $(j - 1) \bmod m$ khi $e \le 0$. Giá trị này là $\mathrm{HighBits}(r + z)$.
:::

Phần 1 là Bổ đề 2 và phần 2 là một phần của Bổ đề 1 trong đặc tả của Dilithium [@dilithiumspec2021, Mục 2.4]. Bây giờ ta trình bày lược đồ. Các tham số của lược đồ nằm trong bảng sau thuật toán. Ở đây $H$ là SHAKE256 với số byte đã nêu [@fips204, Mục 3.7], và $\beta = \tau \eta$.

::: algorithm alg:pqcs-ml-dsa (ML-DSA)
Sinh khóa, không có đầu vào.

1. Rút $\xi \in \mathbb{B}^{32}$. Gọi $\rho$, $\rho'$ và $K$ là 32, 64 và 32 byte của $H(\xi \,\|\, k \,\|\, \ell)$, trong đó $k$ và $\ell$ mỗi số chiếm một byte.
2. Với $0 \le i < \ell$ và $0 \le j < k$, gọi $a_{ij} \in R_q$ là đa thức phân phối đều do SHAKE128 tạo ra từ $\rho \,\|\, i \,\|\, j$. Rút $s_1$ và $s_2$ với các hệ số trong $\{-\eta, \dots, \eta\}$ bằng các bit của SHAKE256 trên $\rho'$ và một bộ đếm.
3. Tính $t = s_1 A + s_2$ và $(t_1, t_0) = \mathrm{Power2Round}(t)$.
4. Đặt $pk = (\rho, t_1)$ và $tr = H(pk)$ với 64 byte. Trả về $pk$ và $sk = (\rho, K, tr, s_1, s_2, t_0)$.

Ký một thông điệp $M$ bằng $sk$.

5. Đặt $\mu = H(tr \,\|\, M)$ và $\rho'' = H(K \,\|\, rnd \,\|\, \mu)$, cả hai với 64 byte, trong đó $rnd$ là 32 byte ngẫu nhiên mới, hoặc 32 byte không khi ký không dùng tính ngẫu nhiên.
6. Rút $y \in R^{\ell}$ với các hệ số trong $\{-\gamma_1 + 1, \dots, \gamma_1\}$ bằng các bit của SHAKE256 trên $\rho''$ và một bộ đếm tăng lên sau mỗi lần thử. Tính $w = y A$ và $w_1 = \mathrm{HighBits}(w)$.
7. Đặt $\tilde c = H(\mu \,\|\, w_1)$ với $\lambda/4$ byte. Gọi $c \in R$ là đa thức tạo ra từ $\tilde c$ có đúng $\tau$ hệ số trong $\{-1, 1\}$ và mọi hệ số khác bằng $0$.
8. Tính $z = y + c s_1$ và $r_0 = \mathrm{LowBits}(w - c s_2)$. Nếu $\lVert z \rVert_\infty \ge \gamma_1 - \beta$ hoặc $\lVert r_0 \rVert_\infty \ge \gamma_2 - \beta$, quay lại bước 6.
9. Tính $h = \mathrm{MakeHint}(-c t_0, w - c s_2 + c t_0)$. Nếu $\lVert c t_0 \rVert_\infty \ge \gamma_2$ hoặc $h$ có nhiều hơn $\omega$ số một, quay lại bước 6.
10. Trả về $\sigma = (\tilde c, z, h)$.

Kiểm tra $\sigma = (\tilde c, z, h)$ trên $M$ bằng $pk$.

11. Nếu $\lVert z \rVert_\infty \ge \gamma_1 - \beta$ hoặc $h$ có nhiều hơn $\omega$ số một, bác bỏ. Đặt $\mu = H(H(pk) \,\|\, M)$, và tạo $c$ từ $\tilde c$ như ở bước 7.
12. Tính $w_1' = \mathrm{UseHint}(h, z A - c t_1 2^d)$.
13. Chấp nhận nếu $\tilde c = H(\mu \,\|\, w_1')$, và bác bỏ trong trường hợp còn lại.
:::

Thuật toán này đi theo các Thuật toán 6, 7 và 8 của FIPS 204, viết bằng ký hiệu của chúng ta [@fips204]. Ở bước 2, tiêu chuẩn gọi phần tử này là $\hat A[j, i]$ của ma trận của tiêu chuẩn và tạo phần tử đó trong miền đã biến đổi. Các ánh xạ của các bước 2, 6 và 7 là ExpandA, ExpandS, ExpandMask và SampleInBall của tiêu chuẩn, và các cách mã hóa $pk$, $sk$ và $\sigma$ là các cách trong Mục 7.2 của tiêu chuẩn. Trước khi ký hoặc kiểm tra, tiêu chuẩn đặt trước $M$ một byte $0$, độ dài của một chuỗi ngữ cảnh và chính chuỗi đó [@fips204, Thuật toán 2 và 3].

| Bộ | $(k, \ell)$ | $\eta$ | $\tau$ | $\beta$ | $\gamma_1$ | $\gamma_2$ | $\omega$ | $\lambda$ |
|---|---|---|---|---|---|---|---|---|
| ML-DSA-44 | $(4, 4)$ | 2 | 39 | 78 | $2^{17}$ | $(q-1)/88$ | 80 | 128 |
| ML-DSA-65 | $(6, 5)$ | 4 | 49 | 196 | $2^{19}$ | $(q-1)/32$ | 55 | 192 |
| ML-DSA-87 | $(8, 7)$ | 2 | 60 | 120 | $2^{19}$ | $(q-1)/32$ | 75 | 256 |

Đây là các giá trị của Bảng 1 trong FIPS 204, với $d = 13$ cho cả ba bộ [@fips204]. Tiêu chuẩn xếp các bộ vào các Hạng 2, 3 và 5 của @sec:pqcs-opening [@fips204, Mục 4].

::: proposition prop:pqcs-ml-dsa-correct (Các chữ ký trung thực qua được phép kiểm tra)
Một chữ ký mà bước 10 của @alg:pqcs-ml-dsa trả về trên $M$ qua được các bước 11 đến 13 với $pk$ và $M$.
:::

::: proof
Bước 11 qua được, vì bước 8 và bước 9 đã kiểm tra cùng các cận, và bên kiểm tra tạo ra cùng $\mu$ và $c$, vì $tr = H(pk)$. Với bước 12, đặt $u = w - c s_2$. Với $z = y + c s_1$, $w = y A$ và $t = s_1 A + s_2 = t_1 2^d + t_0$,
$$ z A - c t_1 2^d = y A + c s_1 A - c (t - t_0) = w - c s_2 + c t_0 = u + c t_0 . $$
Bước 9 cho $\lVert c t_0 \rVert_\infty < \gamma_2$. Theo phần 2 của @prop:pqcs-rounding với $r = u + c t_0$ và thay đổi $-c t_0$, mỗi hệ số của $w_1'$ là phần cao của hệ số tương ứng của $u$, nên $w_1' = \mathrm{HighBits}(u)$. Câu thách đấu $c$ có $\tau$ hệ số $\pm 1$, và $X^n \equiv -1$ trong $R$. Vậy mỗi hệ số của $c s_2$ là một tổng của $\tau$ hệ số của $s_2$, mỗi hệ số mang một dấu, và $\lVert c s_2 \rVert_\infty \le \tau \eta = \beta$. Bước 8 cho $\lVert \mathrm{LowBits}(u) \rVert_\infty < \gamma_2 - \beta$. Theo phần 1 với $r = u$ và $s = c s_2$, ta có $\mathrm{HighBits}(w) = \mathrm{HighBits}(u + c s_2) = \mathrm{HighBits}(u)$. Vậy $w_1' = w_1$, và bước 13 chấp nhận.
:::

Phép kiểm tra trên $z$ ở bước 8 là phép loại bỏ của @thm:pqcs-aborts. Với một $c$ cố định, lấy $Y = \{-\gamma_1 + 1, \dots, \gamma_1\}^{n\ell}$, cho $V$ là tập các vectơ với $\lVert v \rVert_\infty \le \beta$, và cho $S$ là tập các vectơ với $\lVert z \rVert_\infty \le \gamma_1 - \beta - 1$. Với $z \in S$ và $v \in V$, các hệ số của $z - v$ nằm trong $\{-\gamma_1 + 1, \dots, \gamma_1 - 1\}$, nên điều kiện của định lý được thỏa mãn với $v = c s_1$. Các phép kiểm tra còn lại xét $w - c s_2$ và $c t_0$. Vì $w - c s_2 = z A - c t$, các phép kiểm tra đó chỉ phụ thuộc vào $z$, $c$, $t$ và $t_0$. Độ an toàn của Dilithium không dựa vào việc $t_0$ được giữ bí mật [@dilithiumspec2021, Phụ lục B], nên các phép kiểm tra này không thêm sự phụ thuộc mới nào vào $s_1$ và $s_2$. Tiêu chuẩn dựa độ an toàn của ML-DSA trên học với lỗi trên môđun và trên SelfTargetMSIS, một biến thể trên môđun của SIS (@def:latw-sis) [@fips204, Mục 3.2]. Ta không chứng minh điều đó ở đây.

## Số lần thử kỳ vọng

Một lần thử của bước 8 qua được phép kiểm tra trên $z$ với xác suất $\lvert S \rvert / \lvert Y \rvert$ của @thm:pqcs-aborts. Mỗi hệ số trong $n \ell$ hệ số có $2(\gamma_1 - \beta) - 1$ giá trị tốt trong $2 \gamma_1$ giá trị, nên
$$ p_z = \Big( \frac{2(\gamma_1 - \beta) - 1}{2 \gamma_1} \Big)^{n \ell} . $$
Giá trị này chính xác và như nhau với mọi khóa. Với phép kiểm tra trên $r_0$, đặc tả của Dilithium giả thiết rằng các hệ số của $\mathrm{LowBits}(w - c s_2)$ có phân phối đều theo môđun $2\gamma_2$ [@dilithiumspec2021, Mục 3.4]. Khi đó mỗi hệ số trong $n k$ hệ số có $2(\gamma_2 - \beta) - 1$ giá trị tốt trong $2 \gamma_2$ giá trị, nên
$$ p_r = \Big( \frac{2(\gamma_2 - \beta) - 1}{2 \gamma_2} \Big)^{n k} . $$
Đây là một mô hình, không phải một định lý. Theo cùng đặc tả đó, các tham số làm cho phép kiểm tra của bước 9 thất bại trong 1 đến 2 phần trăm số trường hợp, cũng theo một lập luận kinh nghiệm, và ta bỏ qua phép kiểm tra này. Theo mô hình này, một lần thử qua được với xác suất $p_z p_r$, và số lần thử có phân phối hình học với trung bình $1/(p_z p_r)$. Với $1 - x \approx e^{-x}$ và $(2\beta + 1)/(2\gamma_i) \approx \beta / \gamma_i$, đặc tả nhận được
$$ \frac{1}{p_z p_r} \approx e^{n \beta (\ell / \gamma_1 + k / \gamma_2)} , $$ {#eq:pqcs-tries}
là đẳng thức (5) của đặc tả.

::: example ex:pqcs-tries-44 (Các lần thử của ML-DSA-44)
Ở đây $n = 256$, $k = \ell = 4$, $\beta = 39 \cdot 2 = 78$, $\gamma_1 = 2^{17} = 131072$ và $\gamma_2 = 95232$. Khi đó
$$ p_z = \Big( \frac{261987}{262144} \Big)^{1024} \approx 0.5415 , \qquad p_r = \Big( \frac{190307}{190464} \Big)^{1024} \approx 0.4298 . $$
Vậy $1/(p_z p_r) \approx 4.297$. Số mũ trong @eq:pqcs-tries là $256 \cdot 78 \cdot (4/131072 + 4/95232) \approx 1.4481$, và $e^{1.4481} \approx 4.255$.
:::

Với cả ba bộ:

| Bộ | $p_z$ | $p_r$ | $1/(p_z p_r)$ | theo @eq:pqcs-tries | FIPS 204 |
|---|---|---|---|---|---|
| ML-DSA-44 | 0.5415 | 0.4298 | 4.297 | 4.255 | 4.25 |
| ML-DSA-65 | 0.6189 | 0.3157 | 5.118 | 5.094 | 5.1 |
| ML-DSA-87 | 0.6624 | 0.3896 | 3.875 | 3.852 | 3.85 |

Cột cuối là dòng “repetitions” (số lần lặp) của Bảng 1 trong FIPS 204, mà tiêu chuẩn lấy từ đẳng thức (5) của đặc tả Dilithium [@fips204]. Cột này là @eq:pqcs-tries đã làm tròn. Các tích $1/(p_z p_r)$ cao hơn khoảng 0.5 đến 1 phần trăm, vì $1 - x < e^{-x}$ và $(2\beta + 1)/(2\gamma_i) > \beta / \gamma_i$. Một bản cài đặt có thể dừng vòng lặp sau một số lần thử cố định, ít nhất là 814 [@fips204, Phụ lục C]. Tiêu chuẩn lấy trung bình 5.1, để hơn 814 lần thử xảy ra với xác suất không vượt quá $(4.1/5.1)^{814} < 2^{-256}$. Với trung bình $5.118$ của bảng, cùng cận đó vào khoảng $2^{-255.3}$.

Một chương trình Go cho thuật toán nằm trong `examples/C9/postquantum/mldsa.go`. Chương trình giữ các bước của @alg:pqcs-ml-dsa nhưng không giữ các định dạng byte, và với $n = 64$, $k = \ell = 2$, $\eta = 2$, $\tau = 16$, $d = 8$, $\omega = 20$, $\gamma_1 = 2^{13}$ và $\gamma_2 = 2^{12}$, chương trình không bảo vệ được gì. Khi đó $1/(p_z p_r) \approx 4.611$. Dưới một khóa, chương trình đã tạo 10000 chữ ký với tổng cộng 45929 lần thử, tức là trung bình 4.593 lần thử, thấp hơn mô hình 0.4 phần trăm. Mọi chữ ký đều qua được phép kiểm tra.

## Kích thước và tham số

Các kích thước tính bằng byte suy ra từ các cách mã hóa của FIPS 204, trong đó $\mathrm{bitlen}(x)$ là số bit của $x$ [@fips204, Thuật toán 1 đến 3 và Mục 7.2]:
$$ \lvert pk \rvert = 32 + 32 k (23 - d), \qquad \lvert \sigma \rvert = \frac{\lambda}{4} + 32 \ell \, (1 + \mathrm{bitlen}(\gamma_1 - 1)) + \omega + k , $$
$$ \lvert sk \rvert = 32 + 32 + 64 + 32 \big( (k + \ell) \, \mathrm{bitlen}(2 \eta) + d k \big) . $$
Trong $pk$, hạt giống $\rho$ có 32 byte, và mỗi hệ số trong $256 k$ hệ số của $t_1$ có $23 - d = 10$ bit. Trong $\sigma$, mỗi hệ số của $z$ có $1 + \mathrm{bitlen}(\gamma_1 - 1)$ bit. Gợi ý chiếm $\omega + k$ byte: các vị trí của các số một của gợi ý, nhiều nhất là $\omega$ số, và với mỗi đa thức trong $k$ đa thức, số các số một tính đến đa thức đó.

::: example ex:pqcs-ml-dsa-44-bytes (Các byte của ML-DSA-44)
Với ML-DSA-44, $k = \ell = 4$, $\eta = 2$, $\gamma_1 = 2^{17}$, $\omega = 80$ và $\lambda = 128$.

- Khóa công khai: $32 + 32 \cdot 4 \cdot 10 = 1312$ byte. Nếu chứa toàn bộ $t$, với 23 bit cho một hệ số, khóa sẽ có $32 + 32 \cdot 4 \cdot 23 = 2976$ byte.
- Chữ ký: $\tilde c$ có $128/4 = 32$ byte. Một hệ số của $z$ chiếm $1 + 17 = 18$ bit, nên $z$ chiếm $32 \cdot 4 \cdot 18 = 2304$ byte. Gợi ý chiếm $80 + 4 = 84$ byte. Tổng cộng là $2420$ byte.
- Khóa bí mật: $\mathrm{bitlen}(4) = 3$, nên khóa có $128 + 32 \, (8 \cdot 3 + 13 \cdot 4) = 2560$ byte.
:::

Cùng các công thức đó cho $1952$, $3309$ và $4032$ byte với ML-DSA-65 và $2592$, $4627$ và $4896$ byte với ML-DSA-87. Đây là các giá trị của Bảng 2 trong FIPS 204 [@fips204], và @fig:pqcs-sizes của @sec:pqcs-next so sánh chúng với các lược đồ khác.

Các yêu cầu đối với tham số kéo về những hướng khác nhau. Câu trả lời $z$ phải che giấu $c s_1$, và theo @eq:pqcs-abort-box, tỉ lệ $p_z$ các lần thử tốt vào khoảng $e^{-n \ell \beta / \gamma_1}$. Vậy $\gamma_1$ không được nhỏ so với $n \ell \beta$. Một giá trị $\gamma_1$ lớn làm cho $z$ dài hơn, và làm cho việc tạo chữ ký giả mạo dễ hơn, vì kẻ giả mạo phải tìm một vectơ ngắn, và một cận lớn hơn thì dễ đạt hơn. Đặc tả của Dilithium đưa ra sự đánh đổi [@dilithiumspec2021, Mục 6.5]. Nếu cả $k$ và $\ell$ cùng tăng thêm 1, khóa công khai tăng khoảng 300 byte, chữ ký tăng khoảng 700 byte, và độ an toàn tăng khoảng 30 bit. Nếu chia đôi cả $\gamma_1$ và $\gamma_2$, số mũ trong @eq:pqcs-tries tăng gấp đôi, nên số lần thử trung bình được bình phương. Vậy tiêu chuẩn tăng $(k, \ell)$ từ bộ này sang bộ kia. Tiêu chuẩn chỉ tăng $\gamma_1$ và $\gamma_2$ một lần, từ ML-DSA-44 lên ML-DSA-65.

::: check chk:pqcs-ml-dsa
1. Trong @ex:pqcs-aborts-one, thay tập các số dùng một lần bằng $\{-20, \dots, 20\}$ và lấy $\beta = 5$. Người ký giữ những câu trả lời nào? Một lần thử qua được với xác suất bao nhiêu?
2. Trong cùng ví dụ, không có phép kiểm tra, người ký công bố 1000 câu trả lời với khóa $s = 2$ và câu thách đấu $c = 1$. Giá trị kỳ vọng của trung bình của chúng là bao nhiêu?
3. Vì sao điều kiện $z - v \in Y$ với mọi $z \in S$ và $v \in V$ không được thỏa mãn với $S = \{-7, \dots, 7\}$ trong @ex:pqcs-aborts-one?
4. Một khóa công khai của ML-DSA-65 có bao nhiêu byte? Nếu chứa toàn bộ $t$, với 23 bit cho một hệ số, khóa sẽ có bao nhiêu byte?
:::
