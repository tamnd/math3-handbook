---
title: "SAT cần thời gian hoặc không gian"
source: content/D14-computational-complexity/04-polynomial-hierarchy/07-phie-fortnow.md
source_hash: "98f22d6e"
translator: agent
reviewed_by: ""
---

Vào ngày 25 tháng 12 năm 2026, chưa ai chứng minh được rằng $\mathrm{SAT}$ cần thời gian $n^{1 + \varepsilon}$, với một $\varepsilon > 0$ nào đó, trên các máy của @def:tihi-machine. Nhưng ta có thể loại trừ một máy dùng đồng thời ít thời gian và ít không gian.

## Mô hình và mã

Mọi máy trong mục này là máy của @def:tihi-machine, với không gian như trong @def:spcx-space. Một máy quyết định một tập *trong thời gian $t$ và không gian $s$* nếu cùng một máy đó giữ được cả hai cận trên mọi đầu vào.

Ta cố định một mã cho các công thức ở dạng chuẩn hội, với năm ký hiệu $0$, $1$, $+$, $-$ và $;$, mỗi ký hiệu được mã bằng ba bit. Một literal là một dấu, $+$ cho một biến và $-$ cho phủ định của biến, theo sau là cách viết nhị phân của số thứ tự của biến, trong đó cho phép có các chữ số $0$ ở đầu. Một mệnh đề tuyển là danh sách các literal của nó, theo sau là $;$, và một literal có thể xuất hiện hai lần. Tập $\mathrm{SAT}$ là tập các mã của những công thức thỏa được. Ta gọi một hàm $f$ là *gọn* nếu có một hằng số $d$ sao cho $f(n) \leq n^d + d$ với mọi $n \geq 1$, và có một máy Turing tính được $\operatorname{bin}(f(n))$ từ $\operatorname{bin}(n)$ trong thời gian đa thức theo $\log n$. Đầu vào có độ dài $0$ được xử lý ngay trong các trạng thái của máy. Tổng và tích của các hàm gọn là các hàm gọn. Các hàm $\lfloor n^r \rfloor$ với $r > 0$ hữu tỉ và $\lceil \log n \rceil^a$ cũng là các hàm gọn, vì phép tìm kiếm nhị phân tìm được một căn.

::: theorem thm:phie-fortnow (Thời gian và không gian cho SAT) {lean="none: Mathlib chưa có những máy như vậy"}
Với mọi hằng số $c$, không có máy nào quyết định $\mathrm{SAT}$ trong thời gian $c \, m^{1.2}$ và không gian $c \, m^{0.2}$, trong đó $m \geq 1$ là độ dài của đầu vào.
:::

Đây là sự [[time-space-tradeoff-sat|**đánh đổi thời gian và không gian cho bài toán thỏa được**]], ở một dạng do Fortnow, và do Fortnow, Lipton, van Melkebeek và Viglas đưa ra (@fortnow1997, @fortnowlipton2005). Để chứng minh, giả sử có một máy $\mathrm{Sol}$ quyết định $\mathrm{SAT}$ trong thời gian $c \, m^{1.2}$ và không gian $c \, m^{0.2}$.

## Bỏ đi một lượng từ

::: lemma lem:phie-solver (Một bộ giải nhanh biến việc đoán thành tất định) {lean="none: Mathlib chưa có những máy như vậy"}
Giả sử có $\mathrm{Sol}$ như trên. Cho $T$ là một hàm gọn và dựng được theo thời gian, và cho $L \in \mathrm{NTIME}(T)$. Khi đó, với một hằng số $a$, có một máy tất định quyết định $L$, trên các đầu vào có độ dài $n \geq 2$, trong thời gian $O(T(n)^{1.2} (\log n)^a)$ và không gian $O(T(n)^{0.2} (\log n)^a)$.
:::

Công thức cho $L$ quá dài so với không gian này. Vì vậy máy tính từng chữ cái mà $\mathrm{Sol}$ đọc, nhờ Phần 3 của @thm:npcr-short-cook-levin.

::: proof
*Công thức.* Giả sử $N$ quyết định $L$ trong thời gian $c_0 T$. Phần 3 của @thm:npcr-short-cook-levin áp dụng được, vì $T$ là một hàm gọn. Theo chứng minh của phần đó, từ $\operatorname{bin}(n)$, một máy Turing tính được số $K$ các mệnh đề tuyển của $\Phi_n$ trong thời gian đa thức theo $\log n$. Máy cũng tính được một số $b = O(\log n)$ sao cho $b$ chữ số là đủ để viết số thứ tự của mọi biến của $\Phi_n$. Gọi $w_x$ là mã của $\varphi_x$ với ba thay đổi. Thứ nhất, $n$ mệnh đề tuyển cố định $z_1 \cdots z_n = x$ đứng đầu, theo đúng thứ tự này. Thứ hai, mỗi mệnh đề tuyển có đúng ba literal, bằng cách lặp lại một literal. Thứ ba, mỗi số thứ tự được viết với đúng $b$ chữ số. Khi đó mã của mỗi mệnh đề tuyển có cùng một độ dài $W = 3 (3(b + 1) + 1)$, và $w_x$ có độ dài $m' = (n + K) W = O(T(n) (\log n)^2)$. Theo Phần 1, $x \in L$ khi và chỉ khi $w_x \in \mathrm{SAT}$.

*Các băng.* Máy $D$ có các băng làm việc của $\mathrm{Sol}$, một băng chứa vị trí $h$ của đầu đọc trên băng đầu vào của $\mathrm{Sol}$ ở dạng nhị phân, và các băng để tính một mệnh đề tuyển. Máy $D$ chạy $\mathrm{Sol}$ trên $w_x$ từng bước một mà không viết ra $w_x$. Nếu các mệnh đề tuyển được đánh số từ $0$, thì chữ cái của $w_x$ ở vị trí $h$ nằm trong mệnh đề tuyển số $j = \lfloor (h - 1)/W \rfloor$, ở vị trí $h - 1 - jW$ bên trong mệnh đề tuyển đó.

*Các chữ cái.* Nếu $j \geq n$, máy $D$ tính mệnh đề tuyển thứ $j - n + 1$ của $\Phi_n$ theo Phần 3 trong thời gian đa thức theo $\log n$. Nếu $j < n$, mệnh đề tuyển này cố định $z_{j+1}$, và $D$ cần chữ cái $x_{j+1}$ của đầu vào của chính nó. Vì đầu đọc của $\mathrm{Sol}$ dịch không quá một ô trong một bước, $j$ thay đổi không quá $1$. Vì vậy $D$ giữ đầu đọc trên băng đầu vào của mình ở ô $j + 1$ chừng nào $j < n$, và ở ô $n + 1$ sau đó. Với mỗi bước của $\mathrm{Sol}$, đầu đọc này dịch không quá một ô. Các vị trí $h = 0$ và $h = m' + 1$ cho ký hiệu trống.

*Chi phí.* Trước hết $D$ đếm các chữ cái của $x$ trong thời gian $O(n)$. Sau đó mỗi bước của $\mathrm{Sol}$ tốn thời gian đa thức theo $\log n$. Vậy thời gian là $O(n + m'^{1.2} (\log n)^{a_0}) = O(T(n)^{1.2} (\log n)^{2.4 + a_0})$, và không gian là $O(m'^{0.2} + (\log n)^{a_0}) = O(T(n)^{0.2} (\log n)^{a_0})$, với một hằng số $a_0$.
:::

## Thêm vào một lượng từ

Để kiểm tra lần chạy của một máy, một người chơi nêu các cấu hình ở hai đầu của $k$ phần, và người chơi kia chọn một phần (@fig:phie-speedup).

::: figure fig:phie-speedup {fig=d14-phie-speedup width=0.95}
Lần chạy của một máy với thời gian $t$ và không gian $s$, được cắt thành $k$ phần. Người chơi thứ nhất nêu $C_1, \dots, C_{k-1}$. Người chơi thứ hai chọn một phần, ở đây là phần thứ ba, và một máy kiểm tra rằng $C_2$ dẫn tới $C_3$.
:::

::: lemma lem:phie-cut (Cắt một lần chạy thành nhiều phần) {lean="none: Mathlib chưa có những máy như vậy"}
Giả sử một máy tất định $D$ quyết định $L$ trong thời gian $t$ và không gian $s$, và cho $k \geq 2$. Giả sử $t$, $s$ và $k$ là các hàm gọn, $s(n) \geq \log n$, và $t(n) \leq k(n)^2 s(n)$. Khi đó có một hàm gọn $\lambda$ với $\lambda(n) = O(k(n) s(n))$ và một tập $Q \in \mathrm{NTIME}(m + 1)$, trong đó $m$ là độ dài của đầu vào, sao cho với mọi $x$ có độ dài ít nhất là $1$
$$ x \in L \iff \exists C \in \{0, 1\}^{\lambda(|x|)} \; \langle x, C \rangle \notin Q . $$
:::

::: proof
Ta viết $t$, $s$, $k$ và $\lambda$ thay cho các giá trị của những hàm này tại $n$. Ta có thể cho $D$ xóa các băng và đưa các đầu đọc về ô $0$ trước khi chấp nhận, để $D$ có đúng một cấu hình chấp nhận $C_{\mathrm{acc}}$. Việc này nhân $t$ với một hằng số. Ta viết $t$ cho cận mới, nên $t \leq e_0 k^2 s$ với một hằng số $e_0$. Mã mỗi cấu hình của $D$ trên một đầu vào có độ dài $n$ bằng một từ có độ dài đúng bằng $e s$, với một hằng số $e$, trong đó vị trí của đầu đọc trên băng đầu vào được viết ở dạng nhị phân. Việc này dùng điều kiện $s \geq \log n$. Đặt $\lambda = (k - 1) e s$ và $u = \lceil t/k \rceil$.

Gọi $C_0$ là cấu hình đầu trên $x$, và đặt $C_k = C_{\mathrm{acc}}$. Ta quy định $\langle x, C \rangle \notin Q$ nếu $C$ là một danh sách gồm $k - 1$ mã của các cấu hình $C_1, \dots, C_{k-1}$ với $|C| = \lambda$, và $D$ đi từ $C_{i-1}$ tới $C_i$ trong $u$ bước với mỗi $i \leq k$. Một lần chạy đã dừng được coi là đứng yên tại chỗ. Mọi từ khác đều thuộc $Q$.

Nếu $x \in L$, gọi $C_i$ là cấu hình của $D$ trên $x$ sau $i u$ bước. Khi đó $C_k = C_{\mathrm{acc}}$, vì $k u \geq t$, và $\langle x, C_1 \cdots C_{k-1} \rangle \notin Q$. Nếu $\langle x, C \rangle \notin Q$, thì các phần nối lại thành một lần chạy của $D$ trên $x$ từ cấu hình đầu tới $C_{\mathrm{acc}}$, nên $x \in L$.

Một máy không tất định quyết định $Q$ như sau. Máy đếm $n$ và tính $\lambda$, $k$, $u$ và $e s$ trong thời gian $O(n)$. Máy kiểm tra dạng của đầu vào trong thời gian $O(m)$, và chấp nhận nếu dạng này sai. Nếu dạng đúng, máy đoán $i$, chép $C_{i-1}$ sang các băng làm việc của mình, đưa đầu đọc trên băng đầu vào của mình tới chữ cái của $x$ dưới đầu đọc trên băng đầu vào của $D$, rồi chạy $D$ trong $u$ bước. Máy chấp nhận nếu kết quả khác với $C_i$. Việc này mất thời gian $O(m + u)$. Vì $k - 1 \geq k/2$, ta có $u \leq t/k + 1 \leq e_0 k s + 1 = O(\lambda + 1)$, và $\lambda \leq m$ trên các nhánh có chạy $D$. Vậy mọi nhánh dừng trong thời gian $O(m + 1)$.
:::

## Chứng minh

::: example ex:phie-exponents (Các số mũ)
Cho $L \in \mathrm{NTIME}(n^2)$. Nếu bỏ qua các lũy thừa của $\log n$, @lem:phie-solver cho một máy quyết định $L$ với thời gian $t \approx n^{2.4}$ và không gian $s \approx n^{0.4}$. Với $k \approx n$ phần, các từ $C$ có độ dài khoảng $k s \approx n^{1.4}$, và mỗi phần có $t/k \approx n^{1.4}$ bước. Vậy $Q$ được quyết định trong thời gian không tất định tuyến tính trên các đầu vào có độ dài $m \approx n^{1.4}$, và theo @lem:phie-solver, $Q$ được quyết định một cách tất định trong thời gian khoảng $m^{1.2} \approx n^{1.68}$. Vậy một máy đoán $C$ quyết định $L$ trong thời gian không tất định khoảng $n^{1.68}$, nhỏ hơn $n^2$.
:::

::: proof (của @thm:phie-fortnow)
Đặt $g(n) = n^2 + 2$ và $f(n) = \lfloor n^{19/10} \rfloor + 2$. Cả hai là hàm gọn và dựng được theo thời gian: một máy đếm độ dài đầu vào của mình và tính cách viết nhị phân bằng phép tìm kiếm nhị phân cho căn. Hàm $f$ không giảm, và $f(n + 1) = o(g(n))$. Theo @thm:tihi-ntime-hierarchy, có một tập $L \in \mathrm{NTIME}(g) \setminus \mathrm{NTIME}(f)$. Ta chỉ ra rằng $L \in \mathrm{NTIME}(f)$, và đó là một mâu thuẫn.

Theo @lem:phie-solver, một máy tất định $D$ quyết định $L$ trong thời gian $t(n) = c_1 (\lfloor n^{12/5} \rfloor + 1) (\lceil \log n \rceil + 1)^a$ và không gian $s(n) = c_1 (\lfloor n^{2/5} \rfloor + 1) (\lceil \log n \rceil + 1)^a$, với các hằng số $c_1$ và $a$, trong đó $c_1$ cũng đủ lớn cho độ dài $1$. Ở đây ta dùng $(n^2 + 2)^{1.2} \leq 2 n^{2.4}$ với $n$ lớn. Đặt $k(n) = c_2 (n + 1)$ với một hằng số $c_2$ lớn đến mức $t(n) \leq k(n)^2 s(n)$. @lem:phie-cut cho $\lambda(n) = O(n^{1.4} (\log n)^a)$ và $Q \in \mathrm{NTIME}(m + 1)$. Hàm $m + 1$ là hàm gọn và dựng được theo thời gian. Theo @lem:phie-solver, một máy tất định quyết định $Q$, và do đó cả phần bù của $Q$, trong thời gian $O(m^{1.2} (\log m)^{a'})$.

Một máy không tất định cho $L$ tính $\lambda(n)$, đoán $C$ có độ dài này, viết $\langle x, C \rangle$ lên một băng làm việc, rồi chạy máy cho phần bù của $Q$ trên từ này. Ở đây $m = 2n + 2 + \lambda(n) = O(n^{1.4} (\log n)^a)$. Vậy thời gian là $O(n + m^{1.2} (\log m)^{a'}) = O(n^{1.68} (\log n)^{1.2 a + a'})$, không vượt quá một hằng số nhân với $f(n)$, vì $1.68 < 1.9$. Vậy $L \in \mathrm{NTIME}(f)$.
:::

Cùng chứng minh này dùng được với thời gian $n^c$ và không gian $n^{\varepsilon}$, miễn là $c (c + \varepsilon) < 2$ (@exr:phie-root-two). Với nhiều lần luân phiên hơn, bốn tác giả đã loại trừ thời gian $n^c$ cùng với không gian $n^{o(1)}$ với mọi $c < (1 + \sqrt{5})/2 \approx 1.618$ (@fortnowlipton2005). Vào ngày 25 tháng 12 năm 2026, kết quả tốt nhất đã biết cho không gian $n^{o(1)}$ là của Williams: kết quả này đúng với mọi $c < 2 \cos(\pi/7) \approx 1.8019$ (@williams2008). Buss và Williams chứng minh rằng các chứng minh chỉ đánh đổi những lần luân phiên theo cách này không thể cho một số mũ lớn hơn (@busswilliams2015).

::: check chk:phie-fortnow
1. Trong chứng minh của @lem:phie-solver, vì sao $D$ đặt $n$ mệnh đề tuyển cho $x$ lên đầu?
2. Trong @ex:phie-exponents, các từ $C$ có độ dài bao nhiêu nếu $k \approx n^{1/2}$, và khi đó máy cuối cùng cần bao nhiêu thời gian?
3. Vì sao mâu thuẫn được lập với $f(n) = \lfloor n^{19/10} \rfloor + 2$ chứ không phải với $f(n) = n^{1.68}$?
:::
