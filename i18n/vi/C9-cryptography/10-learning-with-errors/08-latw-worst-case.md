---
title: "Từ trường hợp xấu nhất đến trường hợp trung bình"
source: content/C9-cryptography/10-learning-with-errors/08-latw-worst-case.md
source_hash: "304fe975"
translator: agent
reviewed_by: ""
---

@thm:latw-regev-secure nói rằng lược đồ của Regev an toàn ngang với bài toán quyết định LWE. Nhưng vì sao LWE lại khó? Regev trả lời bằng một **phép quy dẫn từ trường hợp xấu nhất về trường hợp trung bình**: một thuật toán giải LWE với các bí mật ngẫu nhiên và các ma trận ngẫu nhiên cho ta một thuật toán giải các bài toán dàn trên mọi dàn [@regev2009]. Điều kiện kèm theo là thuật toán thứ hai chạy trên một máy tính lượng tử. Mục này phát biểu định lý, chứng minh nửa cổ điển của nó từ một số kết quả mà ta nêu rõ, và mô tả nửa lượng tử. Đây là cột mốc của cuốn sách: một hệ mã có độ an toàn dựa trên một bài toán khó trong trường hợp xấu nhất.

Trong cả mục, $\alpha \in (0, 1)$ và $q \ge 2$. Phân phối lỗi $\bar\Psi_\alpha$ là phân phối của $\lfloor y \rceil \bmod q$, trong đó $y$ có phân phối chuẩn với độ rộng $\alpha q$, tức là có mật độ $(\alpha q)^{-1} \rho_{\alpha q}$. Bài toán tìm kiếm $\mathrm{LWE}_{q, \alpha}$ là bài toán tìm kiếm LWE với phân phối lỗi này và với số mẫu bằng số mẫu mà thuật toán yêu cầu. Bài toán lấy mẫu Gauss rời rạc $\mathrm{DGS}_\varphi$ yêu cầu, với một dàn $L$ và một độ rộng $r > \varphi(L)$, một mẫu của $D_{L, r}$.

## Định lý

::: theorem thm:latw-regev-worst-case (Định lý Regev)
(a) Cho $q = q(n)$ là một số nguyên và $\alpha = \alpha(n) \in (0, 1)$ với $\alpha q > 2 \sqrt n$. Nếu một thuật toán hiệu quả giải được bài toán tìm kiếm $\mathrm{LWE}_{q, \alpha}$ trong số chiều $n$ thì có một thuật toán lượng tử hiệu quả giải được $\mathrm{SIVP}_\gamma$ và $\mathrm{GapSVP}_\gamma$ trên mọi dàn hạng $n$, với một $\gamma = \tilde O(n/\alpha)$ nào đó.

(b) Cho $q$ là một số nguyên tố nằm giữa $n^2$ và $2n^2$, cho $\alpha = 1/(\sqrt n \log_2^2 n)$ và cho $m \ge (1 + c)(n + 1) \log_2 q$ với một hằng số $c > 0$. Giả sử một kẻ tấn công hiệu quả phân biệt được các bản mã của $0$ với các bản mã của $1$ trong lược đồ của Regev với các lỗi $\bar\Psi_\alpha$, với lợi thế không phải là không đáng kể. Khi đó có một thuật toán lượng tử hiệu quả giải được $\mathrm{SIVP}_\gamma$ và $\mathrm{GapSVP}_\gamma$ trên mọi dàn hạng $n$, với một $\gamma = \tilde O(n^{3/2})$ nào đó.
:::

Ở đây $\tilde O(f)$ nghĩa là không vượt quá $f$ nhân với một lũy thừa của $\log n$. Phần (a) không cần một cận đa thức cho $q$, vì phép quy dẫn chỉ dùng bài toán tìm kiếm và không bao giờ dùng sự tương đương của @thm:latw-search-decision [@regev2009, Định lý 3.1]. Các mẫu phải có độ dài đa thức, nên trên thực tế $q \le 2^{\mathrm{poly}(n)}$ [@peikert2016]. Phần (b) suy ra từ phần (a). @thm:latw-regev-secure biến kẻ tấn công thành một bộ phân biệt cho bài toán quyết định LWE với lợi thế không phải là không đáng kể, vì $\delta$ của @eq:latw-leftover bằng $2^{-\Omega(n \log n)}$ với $m$ này. @thm:latw-search-decision biến bộ phân biệt đó thành một thuật toán cho bài toán tìm kiếm LWE, vì $q$ là một số nguyên tố có cỡ đa thức. Sau đó áp dụng (a) với $n/\alpha = n^{3/2} \log_2^2 n$. Về tính giải mã đúng, nhiễu của một bản mã là một tổng của không quá $m$ lỗi có độ rộng $\alpha q$. Độ rộng của nhiễu không vượt quá $\alpha q \sqrt m$, có bậc $q \sqrt{\log n}/\log_2^2 n$, nhỏ hơn rất nhiều so với $q/4$ khi $n$ lớn. Vậy phép giải mã thất bại với xác suất không đáng kể. @exr:latw-regev-numbers đưa các con số vào.

Phần còn lại của mục nói về phần (a).

## Kế hoạch

Chứng minh làm việc với các mẫu Gauss của một dàn $L$ và làm cho chúng hẹp dần từng bước. Một mẫu của $D_{L, r}$ với $r$ nhỏ là một vectơ ngắn của $L$, và $n$ mẫu độc lập giải được $\mathrm{SIVP}$. Các mẫu rộng thì dễ tạo, còn các mẫu hẹp thì khó. Mỗi bước của chứng minh có hai nửa.

1. Nửa cổ điển: các mẫu của $D_{L, r}$ cùng với thuật toán cho LWE giải được BDD trên dàn đối ngẫu $L^*$ ở khoảng cách $d = \alpha q/(\sqrt 2\, r)$.
2. Nửa lượng tử: một thuật toán cho BDD trên $L^*$ ở khoảng cách $d$ cho các mẫu của $D_{L, r'}$ với $r' = \sqrt n/(\sqrt 2\, d) = r \sqrt n/(\alpha q)$.

Vì $\alpha q > 2\sqrt n$, độ rộng mới là $r' < r/2$. @fig:latw-iteration minh họa phép lặp.

## Nửa cổ điển

Ta dùng ba kết quả từ bài báo của Regev và chứng minh phần còn lại.

*Kết quả A (phân phối lỗi).* Cho $L$ có cơ sở $B$, cho $r \ge \sqrt 2\, q\, \eta_\varepsilon(L)$ với $\varepsilon$ không đáng kể, và cho $x = y + x'$ với $y \in L^*$ và $\lvert x' \rvert \le \alpha q/(\sqrt 2\, r)$. Rút $v$ từ $D_{L, r}$ và một $e$ có phân phối chuẩn với độ rộng $\alpha q/\sqrt 2$. Khi đã biết lớp $a = vB^{-1} \bmod q$ của $v$, phân phối của $\langle x', v \rangle + e$ cách một phân phối chuẩn có độ rộng $\beta q$ một khoảng cách biến phân toàn phần không đáng kể, với một $\beta \le \alpha$ nào đó phụ thuộc vào $\lvert x' \rvert$ [@regev2009, Hệ quả 3.10].

*Kết quả B (độ rộng chưa biết).* Một thuật toán cho bài toán tìm kiếm $\mathrm{LWE}_{q, \alpha}$ cho ta một thuật toán tìm được $s$ từ các mẫu với các lỗi $\bar\Psi_\beta$, với mọi $\beta \le \alpha$ chưa biết, với xác suất gần $1$ theo hàm mũ [@regev2009, Bổ đề 3.7]. Thuật toán này cộng thêm nhiễu chuẩn với nhiều độ rộng thử, để một lần thử đưa độ rộng về gần $\alpha q$, và kiểm tra từng câu trả lời.

*Kết quả C (từ các mẫu đến các vectơ ngắn).* Một thuật toán cho $\mathrm{DGS}_\varphi$ với $\varphi \ge \sqrt 2\, \eta_\varepsilon(L)$ cho ta một thuật toán cho $\mathrm{SIVP}$ với hệ số $2\sqrt n\, \varphi(L)/\lambda_n(L)$. Một thuật toán cho $\mathrm{DGS}$ ở độ rộng $\sqrt{2n}\, \eta_\varepsilon(L)/\alpha$ cũng cho ta một thuật toán cho $\mathrm{GapSVP}_{O(n/\alpha)}$ [@regev2009, Bổ đề 3.17 và 3.20].

::: proposition prop:latw-bdd-lwe (Từ LWE đến BDD)
Giả sử có một thuật toán $\mathcal{W}$ giải bài toán tìm kiếm $\mathrm{LWE}_{q, \alpha}$. Cho $L$ là một dàn hạng đầy đủ trong $\mathbb{R}^n$, cho $\varepsilon$ không đáng kể và cho $r \ge \sqrt 2\, q\, \eta_\varepsilon(L)$. Khi có một số đa thức mẫu của $D_{L, r}$, có một thuật toán cổ điển hiệu quả giải $\mathrm{BDD}_d$ trên $L^*$ với $d = \alpha q/(\sqrt 2\, r)$, với xác suất gần $1$ theo hàm mũ.
:::

::: proof
Trước hết, $d$ là một khoảng cách hợp lệ cho BDD. Vì $\varepsilon$ không đáng kể, $\varepsilon < 0.01$ khi $n$ lớn, và @lem:latw-smoothing (d) cho $\eta_\varepsilon(L) \ge \sqrt{\ln 200/\pi}/\lambda_1(L^*) > 1.29/\lambda_1(L^*)$. Vậy $d \le \alpha q/(2 q\, \eta_\varepsilon(L)) < \alpha \lambda_1(L^*)/2.58 < \lambda_1(L^*)/2$. Cho $D = (B^{-1})^{T}$ là cơ sở đối ngẫu, khi đó $\langle wD, aB \rangle = \langle w, a \rangle$ với mọi vectơ nguyên $w$ và $a$.

Bước 1: điểm đối ngẫu gần nhất theo môđun $q$. Cho $x$ cách $L^*$ không quá $d$, với điểm gần nhất $y = wD$, và đặt $x' = x - y$. Rút $v$ từ $D_{L, r}$, viết $v = \bar a B$ với $\bar a \in \mathbb{Z}^n$, đặt $a = \bar a \bmod q$, và đưa ra cặp
$$ \bigl( a,\ b \bigr), \qquad b = \lfloor \langle x, v \rangle + e \rceil \bmod q , $$
trong đó $e$ có phân phối chuẩn với độ rộng $\alpha q / \sqrt 2$. Vì $\langle y, v \rangle = \langle w, \bar a \rangle$ là một số nguyên,
$$ b \equiv \langle w \bmod q, a \rangle + \lfloor \langle x', v \rangle + e \rceil \pmod q . $$
Theo @lem:latw-smoothing (c), áp dụng cho $q L \subseteq L$ với $r \ge \eta_\varepsilon(qL) = q\, \eta_\varepsilon(L)$, lớp $a$ cách phân phối đều trên $\mathbb{Z}_q^n$ không quá $\varepsilon/(1 - \varepsilon)$. Theo Kết quả A, khi đã biết $a$, lỗi cách $\bar\Psi_\beta$ một khoảng cách không đáng kể, với một $\beta \le \alpha$ nào đó. Vậy, sai khác một khoảng cách không đáng kể, các cặp này là các mẫu LWE với bí mật $s = w \bmod q$. Theo Kết quả B, thuật toán tìm được $w \bmod q$.

Bước 2: toàn bộ $w$. Đặt $x_1 = x$ và $w_1 = w$. Khi $x_i$ cách điểm $w_i D$ không quá $d/q^{i-1}$, Bước 1 áp dụng cho $x_i$ (điểm này cũng cách $L^*$ không quá $d$) cho $c_i = w_i \bmod q$. Đặt
$$ x_{i+1} = \frac{x_i - c_i D}{q}, \qquad w_{i+1} = \frac{w_i - c_i}{q} \in \mathbb{Z}^n . $$
Khi đó $x_{i+1} - w_{i+1} D = (x_i - w_i D)/q$, nên $x_{i+1}$ cách điểm đối ngẫu $w_{i+1} D$ không quá $d/q^i$. Điểm này là điểm gần nhất, vì $d/q^i < \lambda_1(L^*)/2$.

Sau $n$ bước, khoảng cách không vượt quá $d/q^n < \lambda_1(L^*)/(2 q^n) \le 2^{-n} \lambda_1(L^*)/2$. Chạy @alg:latw-lll trên $D$ (đã nhân lên để có các phần tử nguyên). Theo @eq:latw-lll-decay và điều 2 của @sec:latw-lll, cơ sở đã rút gọn có $\lvert b_i^* \rvert^2 \ge 2^{1-i} \lvert b_1 \rvert^2 \ge 2^{1-n} \lambda_1(L^*)^2$ với mọi $i$. Vậy khoảng cách $d/q^n$ nhỏ hơn $\frac12 \min_i \lvert b_i^* \rvert$, và @prop:latw-babai (b) trả về điểm gần nhất $w_{n+1} D$. Bây giờ đi ngược lên: $w_i = q w_{i+1} + c_i$ với $i = n, n-1, \ldots, 1$. Câu trả lời là $y = w_1 D$.

Mỗi lần gọi trong $n$ lần gọi Bước 1 thất bại với xác suất nhỏ theo hàm mũ, và toàn bộ thuật toán cũng vậy.
:::

Bước 2 chính là phép đệ quy mà việc khai triển theo cơ số $q$ dùng. Mỗi lần gọi thuật toán cho LWE đọc một chữ số của các hệ số của $y$, và phép chia cho $q$ đưa chữ số tiếp theo vào đúng chỗ. Chứng minh chỉ dùng LWE qua bí mật theo môđun $q$, và đó là lý do LWE, một bài toán theo môđun $q$, giải được một bài toán trên các số thực.

## Nửa lượng tử

::: proposition prop:latw-quantum-step (Từ BDD đến các mẫu)
Có một thuật toán lượng tử hiệu quả mà, khi nhận một dàn $L$ hạng đầy đủ trong $\mathbb{R}^n$, một số $d < \lambda_1(L^*)/2$ và một thuật toán giải $\mathrm{BDD}_d$ trên $L^*$, đưa ra một mẫu của $D_{L, \sqrt n/(\sqrt 2\, d)}$ [@regev2009, Bổ đề 3.14].
:::

Ta không chứng minh mệnh đề này, nhưng đây là ý tưởng của nó. Một máy tính lượng tử có thể chuẩn bị một chồng chập các điểm của $\mathbb{R}^n$, trong đó mỗi điểm $y$ gần $L^*$ xuất hiện với một biên độ cho bởi một hàm Gauss có độ rộng khoảng $d$ quanh các điểm của dàn. Mỗi điểm như vậy là tổng $y = w + x'$ của một điểm đối ngẫu $w$ và một độ lệch ngắn $x'$. Thuật toán cho BDD tính $w$ từ $y$, nên máy tính có thể trừ đi $w$ và chỉ giữ lại $x'$, tức là một hàm Gauss theo $x'$ đặt trên mọi điểm của $L^*$. Sau đó biến đổi Fourier lượng tử biến hàm Gauss tuần hoàn này trên $L^*$ thành một hàm Gauss trên dàn đối ngẫu của $L^*$, tức là $L$, với độ rộng $1/d$, sai khác các hằng số. Đây lại là @prop:latw-poisson, lần này được thực hiện bởi một thiết bị vật lý. Phép đo cho ta mẫu. Bước trừ đi $w$ cần thuật toán cho BDD chạy trên một chồng chập các đầu vào, điều mà một máy tính lượng tử cho phép còn một máy tính cổ điển thì không. Chưa ai biết cách làm bước này bằng máy tính cổ điển.

## Ghép hai nửa lại

::: algorithm alg:latw-iteration (Phép lặp của Regev)
1. đầu vào: một dàn $L$ hạng $n$, một độ rộng đích $r > \sqrt{2n}\, \eta_\varepsilon(L)/\alpha$, và thuật toán $\mathcal{W}$ cho bài toán tìm kiếm $\mathrm{LWE}_{q, \alpha}$
2. đặt $r_i = r (\alpha q/\sqrt n)^i$ và chọn $k$ với $r_k > 2^{2n} \lambda_n(L)$
3. tạo một số đa thức mẫu của $D_{L, r_k}$ bằng máy tính cổ điển, từ một cơ sở LLL của $L$
4. với $i = k, k - 1, \ldots, 1$:
5. $\quad$ với các mẫu của $D_{L, r_i}$, giải BDD trên $L^*$ ở khoảng cách $\alpha q/(\sqrt 2\, r_i)$ theo @prop:latw-bdd-lwe
6. $\quad$ với thuật toán đó, tạo một số đa thức mẫu của $D_{L, r_{i-1}}$ theo @prop:latw-quantum-step
7. trả về các mẫu của $D_{L, r_0} = D_{L, r}$
:::

Bước 3 dựa trên việc một hàm Gauss rộng hầu như không thấy dàn: rút một điểm của hàm Gauss liên tục và chuyển điểm đó về một điểm của dàn nhờ ô của cơ sở LLL. Với $r_k > 2^{2n} \lambda_n(L)$, kết quả cách $D_{L, r_k}$ không quá $2^{-\Omega(n)}$ [@regev2009, Bổ đề 3.2]. Regev chỉ ra rằng $k = 3n$ là đủ. Ở bước 5, điều kiện $r_i \ge \sqrt 2\, q\, \eta_\varepsilon(L)$ của @prop:latw-bdd-lwe đúng với mọi $i \ge 1$, vì $r_i \ge r_1 = r \alpha q/\sqrt n > \sqrt 2\, q\, \eta_\varepsilon(L)$. Ở bước 6, độ rộng mới là $\sqrt n/(\sqrt 2 \cdot \alpha q/(\sqrt 2\, r_i)) = r_i \sqrt n/(\alpha q) = r_{i-1}$.

Mỗi bước tạo các mẫu mới từ các mẫu cũ, và các mẫu mới đến từ các lần chạy lượng tử mới. Vậy một số đa thức mẫu ở mỗi độ rộng là đủ cho mọi bước. Cuối cùng, Kết quả C biến các mẫu của $D_{L, r}$, với $r$ hơi lớn hơn $\sqrt{2n}\, \eta_\varepsilon(L)/\alpha$, thành $n$ vectơ độc lập có độ dài không quá $2\sqrt n\, r$. Theo @eq:latw-smoothing-upper với $\varepsilon = 2^{-n}$, ta có $\eta_\varepsilon(L) \le \sqrt{n}\, \lambda_n(L)$ khi $n$ lớn, nên độ dài không vượt quá khoảng $2\sqrt 2\, n^{3/2} \lambda_n(L)/\alpha$. Phép đếm chặt hơn của Regev, với $\varepsilon$ chỉ hơi không đáng kể, cho $\tilde O(n/\alpha)$. Điều này chứng minh phần (a) của @thm:latw-regev-worst-case, khi đã có ba kết quả và @prop:latw-quantum-step.

::: figure fig:latw-iteration {fig=c9-latw-iteration width=0.86}
Các độ rộng $r_i$ của phép lặp của Regev trên một thang lôgarit, với $n = 256$, $q = 65537$ và $\alpha = 1/(\sqrt n \log_2^2 n) = 1/1024$. Khi đó $\alpha q = 64 > 2\sqrt n = 32$, và mỗi bước chia độ rộng cho $\alpha q/\sqrt n = 4$. Phép lặp bắt đầu tại $2^{2n} \lambda_n = 2^{512} \lambda_n$, nơi LLL lấy mẫu được, và đạt đến độ rộng đích $\sqrt{2n}\, \eta_\varepsilon/\alpha \approx 2^{17.4} \lambda_n$ (với $\varepsilon = 2^{-n}$) sau $248$ bước.
:::

## Một phép quy dẫn cổ điển

Có thể bỏ bước lượng tử được không? Peikert đã tìm ra một phép quy dẫn cổ điển, nhưng phải trả giá [@peikert2009].

::: theorem thm:latw-peikert (Định lý Peikert)
Cho $\alpha \in (0, 1)$ và $q \ge 2^{n/2}$. Nếu một thuật toán hiệu quả giải được bài toán tìm kiếm $\mathrm{LWE}_{q, \alpha}$ trong số chiều $n$ thì có một thuật toán cổ điển hiệu quả giải được $\mathrm{GapSVP}_\gamma$ trên mọi dàn hạng $n$, với mọi $\gamma \ge n/(\alpha \sqrt{\log n})$.
:::

Vậy hệ số lại là $\tilde O(n/\alpha)$. Cái giá có hai phần. Môđun là hàm mũ theo $n$, nên các mẫu dài, và bài toán dàn chỉ là $\mathrm{GapSVP}$, không phải $\mathrm{SIVP}$. Bài báo của Peikert phát biểu một dạng tổng quát hơn với các môđun nhỏ hơn cho một biến thể của $\mathrm{GapSVP}$ [@peikert2009, Định lý 3.1]. Các công trình sau đó đã quy dẫn bài toán $\mathrm{GapSVP}$ thông thường bằng máy tính cổ điển về LWE với môđun đa thức, trong một số chiều lớn hơn, bằng cách thay đổi số chiều và môđun của các đầu vào LWE [@peikert2016].

Chứng minh giữ nguyên nửa cổ điển và thay nửa lượng tử bằng hai ý tưởng. Thứ nhất, các mẫu của $D_{L, r}$ đến từ một bộ lấy mẫu cổ điển làm việc từ một cơ sở LLL. Một cơ sở như vậy kém, nên bộ lấy mẫu cần một độ rộng $r$ có thể lớn hơn $\eta_\varepsilon(L)$ theo hàm mũ. Khoảng cách $d = \alpha q/(\sqrt 2\, r)$ của @prop:latw-bdd-lwe chỉ có ích khi nó là một phần đáng kể của $1/\eta_\varepsilon(L)$, nên $q$ phải lớn cỡ $r/\eta_\varepsilon(L)$. Thứ hai, thuật toán cho BDD được dùng trên các điểm $y + z$ với một điểm đối ngẫu $y$ mà chính phép quy dẫn đã chọn. Nếu $\lambda_1(L^*)$ lớn, thuật toán phải trả về $y$. Nếu $\lambda_1(L^*)$ nhỏ so với $\lvert z \rvert$ thì $y$ bị nhiễu che khuất, và mọi thuật toán đều thường xuyên thất bại. Vậy tỉ lệ thành công phân biệt được hai trường hợp. Điều này giải được $\mathrm{GapSVP}$ trên $L^*$, và $L^*$ có thể là một dàn bất kỳ, vì $L$ có thể là một dàn bất kỳ. @exr:latw-peikert đề nghị bạn làm rõ phép kiểm tra này.

::: pitfall pit:latw-reduction-parameters (Một phép quy dẫn không phải là một cách chọn tham số)
Các phép quy dẫn nói rằng LWE khó khi $n$ lớn nếu các bài toán dàn trong trường hợp xấu nhất là khó. Chúng mất các thừa số đa thức, và chỉ đúng với các lỗi có một dạng cụ thể. Các lược đồ đang được dùng chọn $n$, $q$ và các lỗi theo chi phí của các tấn công tốt nhất đã biết, như trong @rem:latw-sis-attack, và các tham số của chúng thường nằm ngoài miền mà định lý áp dụng được. Định lý là lý do để tin vào họ bài toán này, chứ không phải là một giấy chứng nhận cho một cỡ khóa cụ thể.
:::

::: check chk:latw-worst-case
1. Với $n = 256$, $q = 65537$ và $\alpha = 1/1024$, kiểm tra rằng $\alpha q > 2\sqrt n$, và tìm thừa số mà mỗi bước chia độ rộng cho.
2. Trong Bước 2 của chứng minh của @prop:latw-bdd-lwe, vì sao điểm đối ngẫu $w_{i+1} D$ là điểm gần $x_{i+1}$ nhất?
3. Bước nào của @alg:latw-iteration cần một máy tính lượng tử, và vì sao?
:::
