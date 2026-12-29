---
title: "Định lý Peres cho các nửa không gian"
source: content/D9-boolean-functions/04-noise-stability/07-nstb-peres.md
source_hash: "57c70376"
translator: agent
reviewed_by: ""
---

Hàm đa số ổn định với nhiễu: theo @thm:nstb-majority, với một $\delta$ nhỏ cố định, độ nhạy với nhiễu của nó xấp xỉ $\frac{2}{\pi} \sqrt{\delta}$ với mọi $n$ lớn. Nhiều quy tắc của các cuộc bầu cử thật cho những người bỏ phiếu các trọng số khác nhau. Peres chứng minh rằng mọi quy tắc như vậy đều ổn định với nhiễu, với một cận có cùng dạng $C \sqrt{\delta}$ với mọi $n$.

::: definition def:nstb-halfspace (Hàm ngưỡng tuyến tính) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Một hàm $f \colon \{-1, 1\}^n \to \{-1, 1\}$ là một **hàm ngưỡng tuyến tính**, hay một **nửa không gian**, nếu có các số thực $a_0, a_1, \dots, a_n$ sao cho $a_0 + a_1 x_1 + \dots + a_n x_n \ne 0$ với mọi $x$ trong hình lập phương và
$$ f(x) = \operatorname{sgn}(a_0 + a_1 x_1 + \dots + a_n x_n) . $$
:::

Tên gọi này đến từ nửa không gian $\{t \in \mathbb{R}^n : a_0 + \sum_i a_i t_i > 0\}$, chứa các điểm mà tại đó $f = 1$. Các hàm độc tài, các hàm hằng và hàm đa số của một số lẻ người bỏ phiếu là các nửa không gian. Nếu tổng bằng $0$ tại một số điểm, thì tăng $a_0$ thêm một lượng nhỏ sẽ làm tổng khác $0$ và giữ nguyên mọi giá trị, vì $\operatorname{sgn} 0 = 1$. Một nửa không gian là *đơn điệu theo từng tọa độ*: theo tọa độ $i$, nó tăng nếu $a_i > 0$, giảm nếu $a_i < 0$, và không đổi nếu $a_i = 0$.

::: theorem thm:nstb-peres (Định lý Peres) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $f$ là một hàm ngưỡng tuyến tính, cho $0 < \delta \le \frac{1}{2}$ và $m = \lfloor 1/\delta \rfloor$. Khi đó
$$ \operatorname{NS}_\delta[f] \le \frac{1}{\sqrt{m}} \le \sqrt{\frac{3\delta}{2}} . $$ {#eq:nstb-peres}
:::

Chứng minh đi theo kế hoạch sau.

1. $\operatorname{NS}_\delta$ tăng theo $\delta$, nên chỉ cần chặn $\operatorname{NS}_{1/m}$.
2. Chia $n$ bit vào $m$ nhóm ngẫu nhiên, với các dấu ngẫu nhiên, và lật cả một nhóm. Cách này tạo ra một cặp đầu vào tương quan ứng với $\delta = \frac{1}{m}$.
3. Khi các nhóm và các dấu đã cố định, $f$ trở thành một nửa không gian $g$ của $m$ bit, và việc lật một nhóm là việc lật một bit của $g$.
4. Vậy $\operatorname{NS}_{1/m}[f]$ là một trung bình của $\frac{1}{m} \mathbf{I}[g]$, và tổng độ ảnh hưởng của một hàm tăng của $m$ bit không vượt quá $\sqrt{m}$.
5. So sánh $\frac{1}{\sqrt{m}}$ với $\sqrt{\delta}$.

::: proof
*Bước 1.* Theo @eq:nstb-sensitivity, $\operatorname{NS}_\delta[f] = \frac{1}{2} \sum_k (1 - (1 - 2\delta)^k) W^k[f]$. Với $0 \le \delta \le \frac{1}{2}$, số $1 - 2\delta$ nằm trong $[0, 1]$ và giảm theo $\delta$, nên mỗi số hạng tăng theo $\delta$. Vì $m \le 1/\delta$, ta có $\delta \le \frac{1}{m} \le \frac{1}{2}$, và $\operatorname{NS}_\delta[f] \le \operatorname{NS}_{1/m}[f]$.

*Bước 2.* Lấy các đối tượng ngẫu nhiên độc lập sau: một ánh xạ $\pi \colon [n] \to [m]$ với các giá trị $\pi(i)$ độc lập và có phân phối đều trên $[m]$; một $z \in \{-1, 1\}^n$ có phân phối đều; một $w \in \{-1, 1\}^m$ có phân phối đều; và một $J \in [m]$ có phân phối đều. Cho $w'$ là $w$ với tọa độ $J$ bị đổi dấu. Đặt $x_i = z_i w_{\pi(i)}$ và $x'_i = z_i w'_{\pi(i)}$. Vậy $x'$ là $x$ với tất cả các bit của nhóm $\pi^{-1}(J)$ bị đổi dấu, như trong @fig:nstb-groups.

Ta chỉ ra rằng $(x, x')$ là một cặp đầu vào tương quan với hệ số $1 - \frac{2}{m}$. Cố định $w$ và $J$. Khi đó các cặp $(z_i, \pi(i))$ ứng với các $i$ khác nhau là độc lập, và các cặp $(x_i, x'_i)$ cũng vậy, vì chúng là hàm của các cặp kia. Khi biết $\pi(i)$, bit $x_i = z_i w_{\pi(i)}$ có phân phối đều, vì $z_i$ có phân phối đều. Vậy $x_i$ độc lập với $\pi(i)$, và $x'_i = -x_i$ khi và chỉ khi $\pi(i) = J$, một biến cố có xác suất $\frac{1}{m}$. Phân phối này không phụ thuộc vào $w$ và $J$. Vậy $\Pr[x_i = a, x'_i = b]$ bằng $\frac{1}{2}(1 - \frac{1}{m})$ với $b = a$ và bằng $\frac{1}{2m}$ với $b = -a$. Đây là các số của @eq:nstb-correlated với $\rho = 1 - \frac{2}{m}$, nên
$$ \operatorname{NS}_{1/m}[f] = \Pr[f(x) \ne f(x')] . $$

*Bước 3.* Cho $f(x) = \operatorname{sgn}(a_0 + \sum_i a_i x_i)$. Cố định $\pi$ và $z$, và đặt $g(w) = f(x)$. Khi đó
$$ g(w) = \operatorname{sgn} \Big( a_0 + \sum_{j=1}^m b_j w_j \Big) , \qquad b_j = \sum_{i \colon \pi(i) = j} a_i z_i . $$
Tổng này không bao giờ bằng $0$, vì nó là tổng của $f$ tại điểm $x$ của hình lập phương. Vậy $g$ là một nửa không gian trên $m$ bit, và $f(x') = g(w')$. Vì $w$ và $J$ có phân phối đều và độc lập với $\pi$ và $z$,
$$ \Pr[f(x) \ne f(x') \mid \pi, z] = \frac{1}{m} \sum_{j=1}^m \Pr[g(w) \ne g(w^{\oplus j})] = \frac{1}{m} \mathbf{I}[g] , $$
trong đó $w^{\oplus j}$ là $w$ với tọa độ $j$ bị đổi dấu.

*Bước 4.* Đặt $\sigma_j = -1$ nếu $b_j < 0$ và $\sigma_j = 1$ trong trường hợp còn lại. Hàm $g^+(w) = g(\sigma_1 w_1, \dots, \sigma_m w_m) = \operatorname{sgn}(a_0 + \sum_j |b_j| w_j)$ là hàm tăng. Ánh xạ $w \mapsto (\sigma_j w_j)_j$ là một song ánh của hình lập phương, và nó biến các cặp $w$, $w^{\oplus j}$ thành các cặp có cùng dạng. Vậy $\operatorname{Inf}_j[g^+] = \operatorname{Inf}_j[g]$. Theo @prop:infl-monotone và phần 1 của @thm:infl-majority,
$$ \mathbf{I}[g] = \sum_{j=1}^m \hat{g^+}(\{j\}) \le \mathbb{E}|w_1 + \dots + w_m| \le \sqrt{\mathbb{E}[(w_1 + \dots + w_m)^2]} = \sqrt{m} , $$
theo @thm:cauchy-schwarz-expectation và $\mathbb{E}[w_j w_k] = 0$ với $j \ne k$. Cùng với Bước 3, ta có $\Pr[f(x) \ne f(x') \mid \pi, z] \le m^{-1/2}$. Lấy trung bình theo $\pi$ và $z$, và dùng Bước 1 và Bước 2. Ta được cận thứ nhất của @eq:nstb-peres.

*Bước 5.* Từ $m \le 1/\delta < m + 1$, ta có $\delta > \frac{1}{m + 1} \ge \frac{2}{3m}$, trong đó bước cuối là $3m \ge 2m + 2$, đúng với $m \ge 2$. Vậy $\frac{1}{m} < \frac{3\delta}{2}$, và ta được cận thứ hai.
:::

::: figure fig:nstb-groups {fig=d9-nstb-groups width=0.9}
Các nhóm ngẫu nhiên trong chứng minh của @thm:nstb-peres, với $n = 12$ bit và $m = 4$ nhóm. Ánh xạ $\pi$ đặt mỗi bit vào một nhóm, và các dấu ngẫu nhiên $z_i$ được ghi dưới các bit. Đổi dấu bit nhóm $w_3$ thì đổi dấu mọi bit của nhóm 3 cùng một lúc, nên nửa không gian chỉ thấy bốn bit nhóm.
:::

Hằng số $\sqrt{3/2} \approx 1.22$ không phải là hằng số tốt nhất với $\delta$ nhỏ. Bước 4 chặn $\mathbf{I}[g]$ bởi $\mathbb{E}|w_1 + \dots + w_m|$, và số này xấp xỉ $\sqrt{2m/\pi}$ với $m$ lớn. Vậy với $\delta$ nhỏ, cận này xấp xỉ $\sqrt{2/\pi} \, \sqrt{\delta} \approx 0.80 \sqrt{\delta}$ [@odonnell2014, Remark 5.36]. Với hàm đa số, với một $\delta$ nhỏ cố định và mọi $n$ lớn, giá trị này xấp xỉ $\frac{2}{\pi} \sqrt{\delta} \approx 0.64 \sqrt{\delta}$.

::: example ex:nstb-weighted (Một cuộc bỏ phiếu có trọng số)
Năm người bỏ phiếu có các trọng số $3, 2, 2, 1, 1$, và $f(x) = \operatorname{sgn}(3 x_1 + 2 x_2 + 2 x_3 + x_4 + x_5)$. Tổng các trọng số là $9$, một số lẻ, nên tổng trong dấu ngoặc không bao giờ bằng $0$. Một chương trình tính các hệ số của $f$. Trung bình bằng $0$, và các trọng lượng ở các mức 1, 3 và 5 là $\frac{45}{64}$, $\frac{9}{32}$ và $\frac{1}{64}$. Các độ ảnh hưởng là $\frac{5}{8}$, $\frac{3}{8}$, $\frac{3}{8}$, $\frac{1}{8}$ và $\frac{1}{8}$, nên người bỏ phiếu 1 có nhiều quyền lực nhất. Tại $\delta = \frac{1}{10}$, $\operatorname{NS}_{1/10}[f] = \frac{14419}{100000} = 0.14419$. Cận @eq:nstb-peres cho $10^{-1/2} = 0.31623$.

Hàm đa số $\mathrm{Maj}_5$ có cùng trọng lượng $\frac{45}{64}$ ở mức 1, nhưng $\operatorname{NS}_{1/10}[\mathrm{Maj}_5] = \frac{15571}{100000} = 0.15571$. Vậy cuộc bỏ phiếu có trọng số này ổn định hơn hàm đa số của cùng năm người bỏ phiếu. Nó cũng cho vòng quẩn ít thường xuyên hơn: trong mô hình văn hóa vô tư, kết quả của nó là hợp lý với xác suất $\frac{605}{648}$, còn với $\mathrm{Maj}_5$ giá trị này là $\frac{67}{72} = \frac{603}{648}$.
:::

::: check chk:nstb-peres

1. Hàm chẵn lẻ $\chi_{[2]} = x_1 x_2$ có phải là một nửa không gian không? Hãy dùng các giá trị của nó tại bốn điểm.
2. @eq:nstb-peres cho gì với $\delta = \frac{1}{4}$?
3. Ở Bước 2, vì sao các dấu $z_i$ phải là ngẫu nhiên?
:::
