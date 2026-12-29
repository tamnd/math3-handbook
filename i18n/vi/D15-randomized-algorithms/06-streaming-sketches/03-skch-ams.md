---
title: "Mômen bậc hai"
source: content/D15-randomized-algorithms/06-streaming-sketches/03-skch-ams.md
source_hash: "bcc89cff"
translator: agent
reviewed_by: ""
---

Alon, Matias và Szegedy tìm ra một cách ước lượng $F_2$ bằng một bộ đếm và một hạt giống ngẫu nhiên ngắn [@alonmatiasszegedy1999, Theorem 2.2]. Cho mỗi phần tử $i$ một dấu ngẫu nhiên $s_i \in \{-1, +1\}$, và giữ
$$
Z = \sum_{i=1}^{n} s_i f_i .
$$
Bộ đếm này là **bản phác thảo AMS**. Nó bắt đầu ở $0$, và một lần cập nhật $(a_j, c_j)$ cộng $c_j s_{a_j}$ vào nó. Vậy $Z$ là một hàm tuyến tính của $f$, và nó dùng được trong mô hình cửa xoay. Các dấu không được lưu: một hạt giống ngắn tính lại $s_i$ khi $i$ đến. Phép bình phương xóa các dấu trên đường chéo: $Z^2 = \sum_i f_i^2 + \sum_{i \ne j} s_i s_j f_i f_j$. Các số hạng chéo có trung bình $0$ nếu các dấu độc lập từng đôi, nên $\mathbb{E}Z^2 = F_2$.

::: example ex:skch-ams-signs (Hai vectơ dấu trên luồng)
Lấy luồng của @sec:skch-opening, với $f = (9, 4, 3, 2, 2)$. Các dấu $(+, +, -, -, +)$ cho $Z = 9 + 4 - 3 - 2 + 2 = 10$ và $Z^2 = 100$. Các dấu $(+, -, -, -, -)$ cho $Z = 9 - 4 - 3 - 2 - 2 = -2$ và $Z^2 = 4$. Cả hai đều xa $F_2 = 114$, nên một giá trị của $Z^2$ là một ước lượng kém. @fig:skch-signs cho thấy hai tổng này.
:::

::: figure fig:skch-signs {fig=d15-skch-signs width=0.85}
Các số đếm $f = (9, 4, 3, 2, 2)$ với hai vectơ dấu. Một cột hướng lên với dấu $+1$ và hướng xuống với dấu $-1$. Bên trái: các dấu $(+, +, -, -, +)$ cho $Z = 10$. Bên phải: các dấu $(+, -, -, -, -)$ cho $Z = -2$. Trung bình của $Z^2$ trên mọi hạt giống của họ là $F_2 = 114$.
:::

Bổ đề sau tính phương sai. Nó chỉ ra chính xác chỗ nào cần đến bốn dấu cùng một lúc.

::: lemma lem:skch-ams-moments (Các mômen của bản phác thảo AMS) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho các dấu $s_1, \dots, s_n$ độc lập 4-bộ (@def:drnd-k-wise), mỗi dấu phân phối đều trên $\{-1, +1\}$, và cho $Z = \sum_i s_i f_i$ với một vectơ cố định $f \in \mathbb{Z}^n$. Khi đó
$$
\mathbb{E}Z^2 = F_2, \qquad
    \mathrm{Var}(Z^2) = 4\sum_{i<k} f_i^2 f_k^2 \le 2F_2^2 .
$$
:::

::: proof
Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation),
$$
\mathbb{E}Z^4 = \sum_{i, j, k, l} f_i f_j f_k f_l \,
    \mathbb{E}[s_i s_j s_k s_l] ,
$$
lấy trên mọi $(i, j, k, l) \in [n]^4$, và tương tự $\mathbb{E}Z^2 = \sum_{i, j} f_i f_j \mathbb{E}[s_i s_j]$. Một tích của nhiều nhất bốn dấu có nhiều nhất bốn chỉ số khác nhau, nên các dấu khác nhau trong đó độc lập. Do đó trung bình của tích là tích của các trung bình $\mathbb{E}[s^\mu]$, mỗi trung bình ứng với một chỉ số xuất hiện $\mu$ lần. Vì $\mathbb{E}[s^\mu]$ là $1$ với $\mu$ chẵn và là $0$ với $\mu$ lẻ, một số hạng còn lại khi và chỉ khi mỗi chỉ số xuất hiện một số chẵn lần.

Với $\mathbb{E}Z^2$, điều này để lại $i = j$, nên $\mathbb{E}Z^2 = F_2$. Với $\mathbb{E}Z^4$, nó để lại hai loại số hạng. Nếu $i = j = k = l$ thì số hạng là $f_i^4$. Nếu hai chỉ số khác nhau, mỗi chỉ số xuất hiện hai lần, thì bốn vị trí được chia thành hai cặp theo $3$ cách, và mỗi cách cho $\sum_{i \ne k} f_i^2 f_k^2$. Vậy
$$
\mathbb{E}Z^4 = \sum_i f_i^4 + 6\sum_{i<k} f_i^2 f_k^2 .
$$
Vì $F_2^2 = \sum_i f_i^4 + 2\sum_{i<k} f_i^2 f_k^2$, ta được $\mathrm{Var}(Z^2) = \mathbb{E}Z^4 - F_2^2 = 4\sum_{i<k} f_i^2 f_k^2$. Số này nhiều nhất là $2F_2^2$, vì $2F_2^2 - 4\sum_{i<k} f_i^2 f_k^2 = 2\sum_i f_i^4 \ge 0$.
:::

Các số hạng có một chỉ số xuất hiện ba lần và một chỉ số khác xuất hiện một lần, hoặc có một chỉ số xuất hiện hai lần và hai chỉ số khác xuất hiện một lần, đã triệt tiêu ngay khi có tính độc lập từng đôi. Chỉ các số hạng $s_i s_j s_k s_l$ với bốn chỉ số khác nhau cần bốn dấu cùng một lúc. @exr:skch-three-wise cho thấy tính độc lập 3-bộ là không đủ.

Các dấu có tính chất này đến từ @prop:hash-polynomial, mệnh đề đúng với mọi trường hữu hạn $F$ có $q$ phần tử. Cho $F$ là một trường có $q = 2^u$ phần tử, $q \ge \max(n, 4)$, và cố định một song ánh giữa $F$ và các xâu $u$ bit. Cố định một đơn ánh từ $[n]$ vào $F$, và rút đều một hạt giống $\omega = (\omega_0, \omega_1, \omega_2, \omega_3) \in F^4$. Đặt $h_\omega(x) = \omega_0 + \omega_1 x + \omega_2 x^2 + \omega_3 x^3$, và đặt $s_i = +1$ nếu bit cuối của $h_\omega(i)$ là $0$, còn $s_i = -1$ nếu không. Theo @prop:hash-polynomial, các giá trị $h_\omega(i)$ phân phối đều trên $F$ và độc lập 4-bộ. Đúng một nửa trong $2^u$ xâu kết thúc bằng $0$, nên mỗi $s_i$ phân phối đều, và các hàm của các giá trị độc lập thì độc lập. Hạt giống có $4u$ bit.

::: example ex:skch-ams-field (Mọi hạt giống trên tám phần tử)
Lấy $F = \mathbb{F}_2[x]/(x^3 + x + 1)$, có $8$ phần tử, và cho các chữ cái $\mathtt{a}, \dots, \mathtt{e}$ ứng với các phần tử viết theo hệ nhị phân là $001, \dots, 101$. Các hạt giống $(3, 5, 0, 0)$ và $(1, 2, 3, 4)$, viết dưới dạng số, cho hai vectơ dấu của @ex:skch-ams-signs. Trên cả $8^4 = 4096$ hạt giống, trung bình của $Z^2$ đúng bằng $114$ và phương sai của nó đúng bằng $12\,132 = 4\sum_{i<k} f_i^2 f_k^2$. Vậy một bản sao có độ lệch chuẩn khoảng $110$.

Trung bình của $\ell$ bản sao với các hạt giống độc lập có phương sai $12\,132/\ell$. Bảng dưới đây đếm, trong $1000$ lần chạy, số lần trung bình này lệch khỏi $114$ hơn $57$, tức là một nửa của $F_2$. Các lần chạy cho $\ell$ bản sao dùng bộ sinh PCG của Go với hạt giống $(6, \ell)$. Với $1000$ lần chạy, mỗi tỷ lệ nằm trong phạm vi chừng $\pm 0.03$ quanh giá trị thực của nó, tức là hai lần sai số chuẩn. Bất đẳng thức Chebyshev chặn tỷ lệ thực bởi $12\,132/(57^2 \ell) = 3.734/\ell$.

| số bản sao $\ell$ | $1$ | $4$ | $16$ | $64$ |
| --- | --- | --- | --- | --- |
| tỷ lệ các lần chạy lệch hơn $57$ | $0.630$ | $0.285$ | $0.044$ | $0$ |
| cận Chebyshev | $3.734$ | $0.934$ | $0.233$ | $0.058$ |

Với $\ell = 1$, phân phối của $Z$ cho tỷ lệ chính xác $0.625$.
:::

Các trung bình làm cho sai số nhỏ, và trung vị làm cho xác suất thất bại nhỏ. Chứng minh của định lý sau có bốn bước.

1. Một bản sao có trung bình $F_2$ và phương sai nhiều nhất là $2F_2^2$ (@lem:skch-ams-moments).
2. Một trung bình của $\ell = \lceil 16/\varepsilon^2 \rceil$ bản sao có sai số không quá $\varepsilon F_2$ với xác suất ít nhất là $7/8$, theo Chebyshev.
3. Trung vị của $g$ trung bình độc lập thất bại với xác suất nhiều nhất là $e^{-g/8} \le \delta$, theo mẹo trung vị.
4. Bộ nhớ là $g\ell$ hạt giống và $g\ell$ bộ đếm.

::: theorem thm:skch-ams (Ước lượng AMS của mômen bậc hai) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $0 < \varepsilon < 1$ và $0 < \delta < 1$, và cho trước một trường $F$ có $q = 2^u \ge \max(n, 4)$ phần tử. Đặt $\ell = \lceil 16/\varepsilon^2 \rceil$, và cho $g$ là số nguyên lẻ nhỏ nhất thỏa mãn $g \ge 8\ln(1/\delta)$. Giữ $g\ell$ bản phác thảo $Z_{t,v}$, với $1 \le t \le g$ và $1 \le v \le \ell$, với các hạt giống độc lập phân phối đều trong $F^4$ của họ đa thức ở trên. Cho $Y$ là trung vị theo $t$ của các trung bình $M_t = \frac{1}{\ell}\sum_v Z_{t,v}^2$. Khi đó với mọi luồng cập nhật,
$$
\mathbb{P}\bigl(|Y - F_2| > \varepsilon F_2\bigr) \le \delta .
$$
Với các luồng đơn giản có độ dài nhiều nhất là $N$, bộ nhớ là $g\ell\,(4u + 1 + \lceil \log_2(N + 1) \rceil)$ bit. Nếu $u = \lceil \log_2 \max(n, 4) \rceil$ thì bộ nhớ này là $O(\varepsilon^{-2}\log(2/\delta)(\log n + \log N))$.
:::

::: proof
Nếu $F_2 = 0$ thì $f = 0$, mọi $Z_{t,v}$ là $0$, và $Y = 0 = F_2$. Giả sử $F_2 > 0$.

Bước 1 là @lem:skch-ams-moments, vì mỗi $Z_{t,v}$ có các dấu phân phối đều, độc lập 4-bộ.

Bước 2. Với một $t$ cố định, $\ell$ giá trị $Z_{t,v}^2$ độc lập, nên theo @thm:variance-of-sum
$$
\mathrm{Var}(M_t) = \frac{\mathrm{Var}(Z^2)}{\ell} \le \frac{2F_2^2}{\ell}
    \le \frac{\varepsilon^2 F_2^2}{8} .
$$
Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho $\mathbb{P}(|M_t - F_2| \ge \varepsilon F_2) \le \mathrm{Var}(M_t)/(\varepsilon F_2)^2 \le 1/8$.

Bước 3. Các trung bình $M_1, \dots, M_g$ dùng các tập hạt giống rời nhau, nên chúng độc lập. Mỗi trung bình là tốt với xác suất ít nhất là $7/8 \ge 3/4$. Theo @prop:bins-median-trick với $\theta = F_2$, độ chính xác $\varepsilon F_2$ và $2k + 1 = g$, trung vị thất bại với xác suất nhiều nhất là $e^{-g/8}$. Số này nhiều nhất là $\delta$, vì $g \ge 8\ln(1/\delta)$.

Bước 4. Mỗi bản phác thảo giữ một hạt giống $4u$ bit và bộ đếm $Z$. Với một luồng đơn giản có độ dài nhiều nhất là $N$, ta có $|Z| \le N$, nên một bit dấu và $\lceil \log_2(N + 1) \rceil$ bit chứa được $Z$. Cuối cùng, $g \le 8\ln(1/\delta) + 2 \le 11\ln(2/\delta)$ và $\ell \le 17/\varepsilon^2$.
:::

Một trường có $2^u$ phần tử tồn tại với mọi $u \ge 1$: theo A4 Vành, $\mathbb{F}_2[x]$ có một đa thức bất khả quy bậc $u$, và các thặng dư theo môđun đa thức đó tạo thành một trường như vậy. Không chứng minh nào trong chương này dùng kết quả này. Với $u = 3$, $16$ và $31$, chương này nêu tên các đa thức $x^3 + x + 1$, $x^{16} + x^{12} + x^3 + x + 1$ và $x^{31} + x^3 + 1$. Các phép thử của chương kiểm tra bằng phép kiểm tra Rabin rằng mỗi đa thức này là bất khả quy. Khi đó các thặng dư theo môđun đa thức ấy tạo thành một trường có $2^u$ phần tử. Thật vậy, phép chia có dư trong $\mathbb{F}_2[x]$ cho bổ đề Euclid với một đa thức bất khả quy. Vậy $2^u$ thặng dư tạo thành một vành hữu hạn không có ước của không. Trong một vành như vậy, phép nhân với một phần tử khác không là đơn ánh, do đó là toàn ánh, nên mọi phần tử khác không có nghịch đảo.

Bước 2 cho xác suất $7/8$, nhiều hơn mức mà mẹo trung vị cần. Hằng số $8$ thay cho $16$ sẽ cho $3/4$ và giảm một nửa bộ nhớ. Ta giữ $16$, hằng số của Alon, Matias và Szegedy. Với $\varepsilon = 0.1$ và $\delta = 0.01$, định lý đòi hỏi $\ell = 1600$ và $g = 37$, tức là $59\,200$ bộ đếm. @exr:skch-copies so sánh con số này với một trung bình duy nhất và bất đẳng thức Chebyshev.

::: check chk:skch-ams

1. Tính $Z$ cho các dấu $(-, +, +, +, -)$ và các số đếm $f = (9, 4, 3, 2, 2)$.
2. Những số hạng nào của $\mathbb{E}Z^4$ cần tính độc lập 4-bộ, và những số hạng nào chỉ cần tính độc lập từng đôi?
3. Tìm $\ell$ và $g$ của @thm:skch-ams với $\varepsilon = 0.2$ và $\delta = 0.05$.
:::
