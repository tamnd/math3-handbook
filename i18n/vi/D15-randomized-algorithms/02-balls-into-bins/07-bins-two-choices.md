---
title: "Hai lựa chọn"
source: content/D15-randomized-algorithms/02-balls-into-bins/07-bins-two-choices.md
source_hash: "922e41a1"
translator: agent
reviewed_by: ""
---

Hãy đổi một quy tắc của mô hình. Bây giờ mỗi viên bi nhìn hai hộp được chọn ngẫu nhiên và đi vào hộp chứa ít bi hơn. Việc này tốn thêm một lựa chọn ngẫu nhiên và một phép so sánh cho mỗi viên bi. Trong lần chạy của @sec:bins-opening, tải lớn nhất giảm từ $5$ xuống $3$. Mục này chứng minh rằng mức giảm là lớn với mọi $n$ lớn: tải lớn nhất giảm từ khoảng $\ln n/\ln\ln n$ xuống khoảng $\ln\ln n/\ln 2$. Lợi ích lớn nhờ một lựa chọn thêm được gọi là **sức mạnh của hai lựa chọn**.

::: definition def:bins-two-choices (Bỏ bi vào hộp với $d$ lựa chọn) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Cho $m \ge 0$, $n \ge 1$ và $d \ge 1$ là các số nguyên. Các viên bi $t = 1, \dots, m$ được đặt lần lượt từng viên vào $n$ hộp. Viên bi $t$ chọn $d$ hộp $I_{t,1}, \dots, I_{t,d}$, mỗi hộp được chọn đều ngẫu nhiên trong $n$ hộp, cho phép lặp lại. Tất cả $md$ lựa chọn độc lập. Viên bi $t$ đi vào một trong các hộp nó đã chọn có tải nhỏ nhất tại lúc nó đến. Nếu nhiều hộp được chọn có tải nhỏ nhất này, một quy tắc phá hòa lấy một trong số chúng. Quy tắc phá hòa có thể phụ thuộc vào mọi lựa chọn trước đó và vào các biến ngẫu nhiên thêm $C_1, \dots, C_m$ nhận giá trị trong một tập hữu hạn, trong đó $(C_1, \dots, C_m)$ độc lập với tất cả các lựa chọn; viên bi $t$ được dùng $C_1, \dots, C_t$.
:::

Với $d = 1$, đây là mô hình của @def:bins-model. Trong một bảng băm với hai hàm băm, mỗi khóa được lưu vào chuỗi ngắn hơn trong hai chuỗi của nó. Chương 3 trở lại với cách dùng này. Quy tắc phá hòa có thể là bất kỳ quy tắc nào không nhìn các lựa chọn trong tương lai. Chẳng hạn, nó có thể luôn lấy hộp có số thứ tự nhỏ hơn, hoặc tung một đồng xu.

::: example ex:bins-twenty (Hai mươi viên bi, hai cách)
Bỏ $20$ viên bi vào $20$ hộp với bộ sinh `rand.NewPCG(20, 20)` của Go. Với một lựa chọn, tải của các hộp $1, \dots, 20$ là
$$ 1, 1, 0, 1, 1, 1, 0, 1, 2, 1, 3, 0, 0, 0, 2, 0, 2, 1, 1, 2 , $$
với tải lớn nhất $3$ và $6$ hộp rỗng. Sau đó cùng bộ sinh này, chạy tiếp, bỏ lại các viên bi với hai lựa chọn, và khi hòa thì lấy hộp được chọn đầu tiên. Các tải là
$$ 0, 1, 2, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 2, 1, 0, 1, 2, 2 , $$
với tải lớn nhất $2$ và $4$ hộp rỗng. Trong lần chạy đầu, số cặp viên bi ở cùng một hộp là $4 \cdot 1 + 3 = 7$, còn số cặp kỳ vọng là $\binom{20}{2}/20 = 9.5$ (@exr:bins-pairs).
:::

Chứng minh dùng các từ sau đây. Độ cao $h(t)$ của viên bi $t$ là tải của hộp chứa nó ngay sau khi viên bi $t$ được đặt. Với $i \ge 0$ và $0 \le t \le m$, gọi $\nu_i(t)$ là số hộp có tải ít nhất là $i$ sau $t$ viên bi. Gọi $\eta_i(t)$ là số viên bi có độ cao ít nhất là $i$ trong $t$ viên bi đầu tiên. Mỗi hộp có tải ít nhất là $i$ chứa đúng một viên bi có độ cao $i$, đó là viên bi thứ $i$ được đặt vào hộp. Vậy

$$ \nu_i(t) \le \eta_i(t) \quad \text{với mọi } i \ge 1 \text{ và } t \ge 0 . $$ {#eq:bins-nu-eta}

Ý chính là như sau. Viên bi $t$ có độ cao ít nhất là $i + 1$ khi và chỉ khi mọi hộp nó chọn đều có tải ít nhất là $i$ trước khi nó đến, dù quy tắc phá hòa là gì. Các lựa chọn của nó độc lập với quá khứ. Vậy, khi biết quá khứ, điều này có xác suất $(\nu_i(t-1)/n)^d$. Với hai lựa chọn, một tỷ lệ nhỏ các hộp đầy cho một tỷ lệ nhỏ hơn nhiều các viên bi nằm trên chúng. Chứng minh biến bình phương này thành một cận bằng **quy nạp theo tầng**: một dãy số $\beta_i$ sao cho, với xác suất cao, $\nu_i \le \beta_i$ đúng cho hết tầng $i$ này đến tầng $i$ khác.

Các số đếm này phụ thuộc nhau, nên ta không thể dùng ngay @thm:bins-chernoff cho $\eta_{i+1}$. Bổ đề sau thay một số đếm như vậy bằng một biến nhị thức.

::: lemma lem:bins-domination (Sự trội bởi một phân phối nhị thức) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Cho $X_1, \dots, X_N$ là các biến ngẫu nhiên, mỗi biến nhận giá trị trong một tập hữu hạn, và cho $0 \le p \le 1$. Với mỗi $t$, cho $Y_t \in \{0, 1\}$ là một hàm của $(X_1, \dots, X_t)$. Giả sử $\mathbb{P}(Y_t = 1 \mid X_1 = x_1, \dots, X_{t-1} = x_{t-1}) \le p$ với mỗi $t$ và mọi giá trị $x_1, \dots, x_{t-1}$ có xác suất dương. Khi đó với mỗi số nguyên $k$,
$$ \mathbb{P}(Y_1 + \dots + Y_N \ge k) \le \mathbb{P}\bigl(\operatorname{Bin}(N, p) \ge k\bigr) . $$
:::

::: proof
Viết $G_N(k) = \mathbb{P}(\operatorname{Bin}(N, p) \ge k)$. Khi đó $G_N(k) = 1$ với $k \le 0$, và $G_N(k)$ không tăng theo $k$. Một biến có phân phối $\operatorname{Bin}(N+1, p)$ là tổng của một biến có phân phối $\operatorname{Bin}(N, p)$ và một đồng xu độc lập bằng $1$ với xác suất $p$, nên
$$ G_{N+1}(k) = (1 - p)\,G_N(k) + p\,G_N(k-1) . $$
Ta chứng minh bổ đề bằng quy nạp theo $N$, cho mọi không gian xác suất cùng một lúc. Với $N = 1$, khẳng định đúng: với $k \le 0$ cả hai vế là $1$, với $k = 1$ vế trái là $\mathbb{P}(Y_1 = 1) \le p$, và với $k \ge 2$ vế trái là $0$.

Giả sử khẳng định đúng cho $N$, và lấy $N + 1$ biến. Cố định một giá trị $x$ của $X_1$ có xác suất dương, và đặt $y = Y_1$ trên biến cố $X_1 = x$. Dưới xác suất có điều kiện $\mathbb{P}(\cdot \mid X_1 = x)$, các biến $X_2, \dots, X_{N+1}$ và các biến chỉ thị $Y_2, \dots, Y_{N+1}$ thỏa mãn các giả thiết của bổ đề với $N$ thay cho $N + 1$. Vậy giả thiết quy nạp cho
$$ \mathbb{P}\bigl(Y_2 + \dots + Y_{N+1} \ge k - y \bigm| X_1 = x\bigr) \le G_N(k - y) . $$
Lấy trung bình theo $x$, và đặt $q = \mathbb{P}(Y_1 = 1) \le p$. Vì $G_N(k-1) \ge G_N(k)$,
$$ \begin{aligned} \mathbb{P}\Bigl(\sum_{t=1}^{N+1} Y_t \ge k\Bigr) &\le (1 - q)\,G_N(k) + q\,G_N(k-1) \\ &\le (1 - p)\,G_N(k) + p\,G_N(k-1) = G_{N+1}(k) . \end{aligned} $$
:::

Ta áp dụng bổ đề với $X_t = (I_{t,1}, I_{t,2}, C_t)$. Ở đây hộp của viên bi $t$ là một hàm của $X_1, \dots, X_t$, và các lựa chọn $(I_{t,1}, I_{t,2})$ độc lập với $X_1, \dots, X_{t-1}$. Cố định $i \ge 1$ và $b$ với $0 \le b \le n$, và đặt $Y_t = 1$ khi $h(t) \ge i + 1$ và $\nu_i(t - 1) \le b$. Khi biết $X_1, \dots, X_{t-1}$, số $\nu_i(t-1)$ cố định, và $Y_t = 1$ có xác suất $(\nu_i(t-1)/n)^2 \le (b/n)^2$ nếu $\nu_i(t-1) \le b$, và $0$ trong trường hợp còn lại. Các số đếm $\nu_i(t)$ không bao giờ giảm theo $t$. Vậy trên biến cố $\nu_i(m) \le b$, mọi viên bi có độ cao ít nhất là $i + 1$ có $Y_t = 1$, và $\eta_{i+1}(m) = Y_1 + \dots + Y_m$. Bổ đề cho, với mỗi $k$,

$$ \mathbb{P}\bigl(\eta_{i+1}(m) \ge k \text{ và } \nu_i(m) \le b\bigr) \le \mathbb{P}\Bigl(\operatorname{Bin}\bigl(m, (b/n)^2\bigr) \ge k\Bigr) . $$ {#eq:bins-step}

Đây là bước của quy nạp theo tầng. Bây giờ cố định $m = n$, và viết $\nu_i = \nu_i(n)$ và $\eta_i = \eta_i(n)$. Các tầng bắt đầu tại $i = 6$, nơi một cận luôn đúng: $n$ viên bi làm nhiều nhất $n/6$ hộp có tải ít nhất là $6$. Đặt

$$ \beta_6 = \frac{n}{2e} , \qquad \beta_{i+1} = \frac{e\,\beta_i^2}{n} , \qquad p_i = \Bigl(\frac{\beta_i}{n}\Bigr)^{2} \qquad (i \ge 6) . $$ {#eq:bins-layers}

Với $r_i = e\beta_i/n$, quy tắc này trở thành $r_{i+1} = r_i^2$ và $r_6 = \frac{1}{2}$. Vậy $\beta_{6+k} = n\,2^{-2^k}/e$ với $k \ge 0$: các tầng giảm theo hàm mũ kép. Ngoài ra $\beta_{i+1} = e\,np_i$, nên tầng tiếp theo bằng $e$ lần trung bình của phân phối nhị thức trong @eq:bins-step, và @eq:bins-chernoff-e áp dụng được cho nó. Các bước dùng được khi trung bình $np_i$ còn ít nhất là $2\ln n$, vì khi đó sai số $e^{-np_i}$ nhiều nhất là $n^{-2}$. Gọi $i^*$ là số $i \ge 6$ nhỏ nhất với $np_i < 2\ln n$. Số này chỉ phụ thuộc $n$.

::: theorem thm:bins-two-choices (Tải lớn nhất với hai lựa chọn) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Bỏ $m = n$ viên bi vào $n \ge 3$ hộp như trong @def:bins-two-choices với $d = 2$ và một quy tắc phá hòa bất kỳ. Khi đó

$$ \mathbb{P}\Bigl(\max_j X_j \ge \lceil \log_2\log_2 n \rceil + 8\Bigr) \le \frac{700 \ln^4 n}{n^2} . $$ {#eq:bins-two-choices}

Vậy tải lớn nhất nhiều nhất là $\ln\ln n/\ln 2 + 8.53$ với xác suất $1 - o(1/n)$.
:::

Kế hoạch của chứng minh có bốn bước.

1. Một viên bi chỉ vượt lên trên mức $i$ nếu cả hai lựa chọn của nó nằm trong $\nu_i$ hộp có tải ít nhất là $i$, và điều này xảy ra với xác suất nhiều nhất là $(\nu_i/n)^2$.
2. Bắt đầu tại $i = 6$, nơi $\nu_6 \le \beta_6$ luôn đúng, và đi từ $\nu_i \le \beta_i$ đến $\nu_{i+1} \le \beta_{i+1}$ bằng @eq:bins-step và @eq:bins-chernoff-e, với sai số nhiều nhất là $n^{-2}$ cho mỗi tầng.
3. Tại tầng $i^*$, trung bình $np_{i^*}$ nhỏ hơn $2\ln n$, và thêm một bước nữa cho $\nu_{i^*+1} \le 6\ln n$, cũng với sai số nhiều nhất là $n^{-2}$.
4. Bước cuối cùng chứng minh rằng nhiều nhất một viên bi có độ cao $i^* + 2$ hoặc hơn, với sai số nhiều nhất là $648\ln^4 n/n^2$; số hạng này là lớn nhất, và nó là nguồn gốc của $o(1/n)$.

::: proof
Gọi $E_i$ là biến cố $\nu_i \le \beta_i$, với $i \ge 6$. Mỗi hộp có tải ít nhất là $6$ chứa ít nhất $6$ viên bi, nên $\nu_6 \le n/6 \le n/(2e) = \beta_6$, vì $2e < 6$. Vậy $E_6$ luôn xảy ra.

Bước 2. Cho $6 \le i < i^*$. Trên $E_i \setminus E_{i+1}$ ta có $\eta_{i+1} \ge \nu_{i+1} > \beta_{i+1}$ theo @eq:bins-nu-eta. Áp dụng @eq:bins-step với $b = \beta_i$; khi đó $(b/n)^2 = p_i$. Vì $\beta_i \le \beta_6 < n$, ta có $0 < p_i < 1$, và phân phối nhị thức có trung bình $np_i > 0$. Theo @eq:bins-chernoff-e với $\mu_H = np_i$ và $e\,np_i = \beta_{i+1}$,
$$ \mathbb{P}(E_i \setminus E_{i+1}) \le \mathbb{P}\bigl(\operatorname{Bin}(n, p_i) \ge \beta_{i+1}\bigr) \le e^{-np_i} \le n^{-2} , $$
trong đó bước cuối dùng $np_i \ge 2\ln n$, điều đúng vì $i < i^*$. Phần bù của $E_{i^*}$ nằm trong hợp của các biến cố $E_i \setminus E_{i+1}$ với $6 \le i < i^*$, vì $E_6$ luôn xảy ra. Vậy $\mathbb{P}(\text{không } E_{i^*}) \le (i^* - 6)/n^2$.

Tiếp theo ta chặn $i^*$. Đặt $k_0 = \lceil \log_2\log_2 n \rceil$. Vì $n \ge 3$, $\log_2 n > 1$ và $k_0 \ge 1$. Theo dạng đóng, $np_{6+k} = \beta_{6+k}^2/n = n\,2^{-2^{k+1}}/e^2$. Với $k = k_0 - 1$ ta có $2^{k+1} = 2^{k_0} \ge \log_2 n$, nên $2^{-2^{k+1}} \le 1/n$ và $np_{5+k_0} \le e^{-2} = 0.135$. Số này nhỏ hơn $2\ln 3 = 2.197 \le 2\ln n$. Vậy $i^* \le 5 + k_0$.

Bước 3. Gọi $F$ là biến cố $\nu_{i^*+1} \le 6\ln n$. Trên $E_{i^*} \setminus F$ ta có $\eta_{i^*+1} > 6\ln n$. Áp dụng @eq:bins-step với $b = \beta_{i^*}$, rồi @thm:bins-chernoff với trung bình $np_{i^*} < 2\ln n$, với $\mu_H = 2\ln n$ và với $\delta = 2$:
$$ \begin{aligned} \mathbb{P}(E_{i^*} \setminus F) &\le \mathbb{P}\bigl(\operatorname{Bin}(n, p_{i^*}) \ge 6\ln n\bigr) \le \Bigl(\frac{e^2}{27}\Bigr)^{2\ln n} \\ &= n^{-2(3\ln 3 - 2)} \le n^{-2} , \end{aligned} $$
vì $2(3\ln 3 - 2) = 2.591674$.

Bước 4. Nếu $6\ln n \ge n$ thì $648\ln^4 n/n^2 \ge n^2/2 > 1$, và @eq:bins-two-choices đúng, vì mọi xác suất nhiều nhất là $1$. Vậy cho $6\ln n < n$, và áp dụng @eq:bins-step với $i^* + 1$ thay cho $i$ và $b = 6\ln n$. Xác suất để một biến nhị thức ít nhất là $2$ nhiều nhất bằng số cặp lần thành công kỳ vọng, nên
$$ \begin{aligned} \mathbb{P}(\eta_{i^*+2} \ge 2 \text{ và } F) &\le \binom{n}{2}\Bigl(\frac{6\ln n}{n}\Bigr)^{4} \\ &\le \frac{n^2}{2} \cdot \frac{1296 \ln^4 n}{n^4} = \frac{648\ln^4 n}{n^2} . \end{aligned} $$
Nếu một hộp nào đó có tải ít nhất là $i^* + 3$, nó chứa hai viên bi có độ cao $i^* + 2$ và $i^* + 3$, nên $\eta_{i^*+2} \ge 2$. Gộp ba cận lại,
$$ \mathbb{P}\Bigl(\max_j X_j \ge i^* + 3\Bigr) \le \frac{i^* - 6}{n^2} + \frac{1}{n^2} + \frac{648\ln^4 n}{n^2} = \frac{i^* - 5 + 648\ln^4 n}{n^2} . $$
Bây giờ $i^* + 3 \le k_0 + 8$, nên biến cố trong @eq:bins-two-choices nằm trong biến cố ở vế trái. Ngoài ra $i^* - 5 \le k_0 \le 1 + \log_2 n \le 1 + 1.45\ln n \le 3\ln n \le 52\ln^4 n$, vì $\ln n \ge \ln 3 > 1$. Điều này cho @eq:bins-two-choices.

Cuối cùng, $\lceil \log_2\log_2 n \rceil + 7 \le \log_2\log_2 n + 8$, và $\log_2\log_2 n = \ln\ln n/\ln 2 - \ln\ln 2/\ln 2 = \ln\ln n/\ln 2 + 0.528766$. Ngoài ra $700\ln^4 n/n^2 = o(1/n)$, vì $\ln^4 n/n \to 0$.
:::

Các hằng số của chứng minh được chọn rộng rãi. Cận trong @eq:bins-two-choices chỉ nhỏ hơn $1/n$ khi $n$ lớn hơn khoảng $7.59 \cdot 10^7$, dù nó nhỏ hơn $1$ với $n \ge 10^4$. Điều quan trọng là hình dạng: các tầng giảm theo hàm mũ kép, nên chúng xuống đến mức $\ln n$ chỉ sau $\log_2\log_2 n + O(1)$ bước.

::: example ex:bins-million (Một triệu viên bi)
Cho $m = n = 10^6$. Các tầng của @eq:bins-layers và các trung bình của chúng như sau.

| $i$ | $\beta_i$ | $np_i$ |
| --- | --- | --- |
| $6$ | $183940$ | $33833.8$ |
| $7$ | $91969.9$ | $8458.46$ |
| $8$ | $22992.5$ | $528.653$ |
| $9$ | $1437.03$ | $2.06505$ |

Ở đây $2\ln n = 27.6310$, nên $i^* = 9$. Chứng minh cho thấy tải lớn nhất nhiều nhất là $i^* + 2 = 11$, với sai số nhiều nhất là $(4 + 648\ln^4 n)/n^2 = 2.36 \cdot 10^{-5}$. Dạng yếu hơn @eq:bins-two-choices cho cận $\lceil \log_2\log_2 n \rceil + 7 = 12$ với sai số nhiều nhất là $700\ln^4 n/n^2 = 2.55 \cdot 10^{-5}$. Các giá trị của $i^*$ là $7$ với $n = 10^3$, và $10$ với $n = 10^9$ và $n = 10^{12}$.

Các tải thật nhỏ hơn nhiều. Một lần chạy với bộ sinh `rand.NewPCG(7, 1000000)` của Go và hai lựa chọn, khi hòa thì lấy hộp được chọn đầu tiên, cho $\nu_1, \dots, \nu_4 = 761719, 229414, 8859, 8$, và tải lớn nhất $4$. Sau đó một lựa chọn, với cùng bộ sinh chạy tiếp, cho $\nu_1, \dots, \nu_9 = 632087, 264527, 80203, 18966, 3543, 575, 84, 14, 1$, và tải lớn nhất $9$. Với hai lựa chọn, các số đếm giảm như phép bình phương ở mỗi bước; với một lựa chọn, chúng giảm theo một thừa số chỉ tăng chậm. @fig:bins-layers cho thấy cùng bức tranh đó với một cặp lần chạy khác có cùng tham số.
:::

::: figure fig:bins-layers {fig=d15-bins-layers width=0.85}
Với $n = 10^6$ viên bi trong $10^6$ hộp, $\log_{10}$ của số $\nu_i$ các hộp có tải ít nhất là $i$, với $i = 1, \dots, 10$. Đường cong nét đứt là một lần chạy với một lựa chọn, và đường cong nét liền là một lần chạy với hai lựa chọn. Cả hai lần chạy dùng bộ sinh `random.Random(7)` của Python, nên chúng không phải là các lần chạy của @ex:bins-million. Đường cong nét chấm cho thấy các tầng $\beta_6, \dots, \beta_9$ của @eq:bins-layers. Cầu thang của hai lựa chọn kết thúc tại $i = 4$, thấp hơn nhiều so với các tầng của chứng minh.
:::

Cùng chứng minh này dùng được cho $m = 2n$ viên bi (@exr:bins-two-n), và cho quy tắc chọn một hộp trong mỗi nửa của các hộp và khi hòa thì lấy bên trái (@exr:bins-left). Bộ sinh của @ex:bins-million, chạy tiếp sau hai lần chạy của nó, cho kết quả sau. Quy tắc với hai nửa cho $\nu_1, \nu_2, \nu_3 = 771932, 223655, 4413$, với tải lớn nhất $3$, và hai lựa chọn với $m = 2 \cdot 10^6$ viên bi cho $\nu_1, \dots, \nu_5 = 964347, 748384, 271114, 16131, 24$, với tải lớn nhất $5$.

::: pitfall pit:bins-two-choices-independence (Lấy điều kiện theo biến cố)
Các số đếm $\eta_{i+1}$ không có phân phối nhị thức. Xác suất để viên bi $t$ vượt lên trên mức $i$ phụ thuộc vào $\nu_i(t-1)$, và số này phụ thuộc vào các viên bi trước đó. Ta dễ muốn nói “trên $E_i$, $\eta_{i+1}$ có phân phối nhị thức với $p_i$”, nhưng biến cố $E_i$ nói về lúc kết thúc của quá trình, và lấy điều kiện theo nó làm thay đổi phân phối của mọi viên bi. Chứng minh tránh điều này. Nó không bao giờ lấy điều kiện theo $E_i$; nó chỉ tính mỗi biến chỉ thị tại các thời điểm mà $\nu_i(t-1) \le \beta_i$ và dùng @lem:bins-domination.
:::

::: check chk:bins-two-choices

1. Vì sao @eq:bins-nu-eta đúng? Bất đẳng thức này có thể ngặt không?
2. Tính $\beta_7$ và $\beta_8$ theo $n$ từ @eq:bins-layers.
3. Với $d = 3$ lựa chọn, xác suất để viên bi $t$ có độ cao ít nhất là $i + 1$, khi biết quá khứ, là bao nhiêu?
:::
