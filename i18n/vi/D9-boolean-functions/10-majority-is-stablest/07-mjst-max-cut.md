---
title: "Một phép thử cho lát cắt cực đại"
source: content/D9-boolean-functions/10-majority-is-stablest/07-mjst-max-cut.md
source_hash: "c7a15900"
translator: agent
reviewed_by: ""
---

Cho $\Gamma$ là một đồ thị hữu hạn với tập đỉnh $V$ và $m \ge 1$ cạnh. Một *lát cắt* là một ánh xạ $c \colon V \to \{-1, 1\}$, và *giá trị* của nó là tỉ lệ các cạnh $uw$ có $c(u) \ne c(w)$. Cho $\mathrm{Opt}(\Gamma)$ là giá trị lớn nhất. Một lát cắt ngẫu nhiên có giá trị trung bình $\frac{1}{2}$, và D4 tìm một lát cắt có giá trị ít nhất $\frac{1}{2}$ trong thời gian tuyến tính (@thm:drnd-max-cut). Mục này cải thiện số $\frac{1}{2}$ và, qua độ ổn định của hàm đa số, chỉ ra sự cải thiện phải dừng ở đâu.

## Các vectơ và một siêu phẳng ngẫu nhiên

Ta thay các dấu bằng các vectơ đơn vị. Với $N = \lvert V \rvert$, đặt
$$ \mathrm{SDP}(\Gamma) = \max_{v} \ \frac{1}{m} \sum_{uw \in E} \frac{1 - \langle v_u, v_w \rangle}{2} , $$
trong đó giá trị lớn nhất được lấy trên mọi ánh xạ $v \colon V \to S^{N - 1}$ vào mặt cầu đơn vị của $\mathbb{R}^N$. Giá trị lớn nhất tồn tại, vì tổng liên tục trên một tập compact. Một lát cắt $c$ cho các vectơ $v_u = c(u) e_1$, và với các vectơ này, tổng bằng giá trị của $c$. Vậy $\mathrm{Opt}(\Gamma) \le \mathrm{SDP}(\Gamma)$. Goemans và Williamson làm tròn các vectơ bằng một siêu phẳng ngẫu nhiên: lấy $g \sim \gamma_N$, và gán cho $u$ dấu của $\langle g, v_u \rangle$ [@goemanswilliamson1995]. Con số của phép làm tròn này là giá trị nhỏ nhất của một thương.

::: lemma lem:mjst-quotient (Thương của Goemans và Williamson) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Với $-1 \le \rho < 1$, đặt
$$ q(\rho) = \frac{\arccos(\rho)/\pi}{(1 - \rho)/2} . $$ {#eq:mjst-quotient}

1. $q(\rho) \ge 1$ với $0 \le \rho < 1$, và $q(-1) = 1$. Trên $(-1, 0)$, hàm $q$ có đúng một điểm cực tiểu $\rho^* = \cos \theta^*$. Ở đây $\theta^*$ là nghiệm duy nhất trong $(\frac{\pi}{2}, \pi)$ của $1 - \cos \theta = \theta \sin \theta$, tức là của $\tan(\theta/2) = \theta$.
2. Về giá trị số, $\theta^* = 2.33112237$, $\rho^* = -0.68915774$ và giá trị nhỏ nhất là $q^* = q(\rho^*) = 0.87856720$, mỗi số có sai số nhỏ hơn $10^{-8}$.
3. Với mọi đồ thị $\Gamma$ và mọi ánh xạ $v \colon V \to S^{N-1}$, lát cắt sau khi làm tròn có giá trị trung bình ít nhất bằng $q^*$ nhân với tổng trong $\mathrm{SDP}(\Gamma)$. Với $v$ tốt nhất, giá trị trung bình ít nhất là $q^* \, \mathrm{SDP}(\Gamma) \ge q^* \, \mathrm{Opt}(\Gamma)$.
:::

::: proof
*Phần 1.* Đặt $\rho = \cos \theta$ với $0 < \theta \le \pi$. Khi đó $q = 2\theta/(\pi(1 - \cos \theta))$, và $q(-1) = 2\pi/(2\pi) = 1$. Với $0 < \theta \le \frac{\pi}{2}$, hàm $1 - \cos \theta$ lồi, bằng $0$ tại $\theta = 0$ và bằng $1$ tại $\frac{\pi}{2}$. Vậy hàm này nằm dưới dây cung $2\theta/\pi$ của nó, và $q \ge 1$. Trên $(\frac{\pi}{2}, \pi)$,
$$ \frac{dq}{d\theta} = \frac{2}{\pi} \, \frac{k(\theta)}{(1 - \cos \theta)^2} , \qquad k(\theta) = 1 - \cos \theta - \theta \sin \theta . $$
Ở đây $k'(\theta) = -\theta \cos \theta > 0$, $k(\frac{\pi}{2}) = 1 - \frac{\pi}{2} < 0$ và $k(\pi) = 2 > 0$. Vậy $k$ có đúng một không điểm $\theta^*$ trong $(\frac{\pi}{2}, \pi)$, $q$ giảm trước điểm này và tăng sau điểm này. Ánh xạ $\theta \mapsto \cos \theta$ giảm, nên $\rho^*$ là điểm cực tiểu duy nhất trên $(-1, 0)$. Với $1 - \cos \theta = 2 \sin^2(\theta/2)$ và $\sin \theta = 2 \sin(\theta/2) \cos(\theta/2)$, phương trình $k = 0$ trở thành $\tan(\theta/2) = \theta$.

*Phần 2.* Chương trình `examples/D9/stablest` chia đôi khoảng $[\frac{\pi}{2}, \pi]$, khoảng chứa $\theta^*$, theo dấu của $k$ cho đến khi độ dài nhỏ hơn $10^{-15}$. Trên khoảng đó, $1 - \cos \theta \ge 1$ và $\lvert k \rvert \le 2$, nên $\lvert dq/d\theta \rvert \le 4/\pi < 1.3$. Vậy giá trị của $q$ tại trung điểm khác $q^*$ ít hơn $10^{-15}$, không kể sai số làm tròn.

*Phần 3.* Cố định một cạnh $uw$ và đặt $r = \langle v_u, v_w \rangle$. Theo phần 2 của @prop:lind-gaussian-linear, cặp $(\langle g, v_u \rangle, \langle g, v_w \rangle)$ là một vectơ Gauss, với các phương sai $1$ và hiệp phương sai $r$. Nếu $\lvert r \rvert < 1$, cặp này có phân phối chuẩn hai chiều tiêu chuẩn với hệ số tương quan $r$ (@def:lind-gaussian-vector). Theo @lem:nstb-sheppard và tính đối xứng của cặp khi đổi cả hai dấu, hai dấu khác nhau với xác suất $1 - 2(\frac{1}{4} + \frac{\arcsin r}{2\pi}) = \arccos(r)/\pi$. Với $r = \pm 1$, công thức này vẫn đúng, vì khi đó $\langle g, v_w \rangle = r \langle g, v_u \rangle$. Vậy cạnh bị cắt với xác suất $\arccos(r)/\pi = q(r) \frac{1 - r}{2} \ge q^* \frac{1 - r}{2}$, với $r < 1$ theo phần 1 và phần 2. Với $r = 1$, cả hai vế đều bằng $0$. Lấy trung bình theo các cạnh.
:::

Goemans và Williamson cũng chỉ ra, bằng quy hoạch nửa xác định, rằng có thể tìm trong thời gian đa thức các vectơ có tổng gần $\mathrm{SDP}(\Gamma)$ bao nhiêu tùy ý. Ta không chứng minh điều này. Vậy với mỗi $\eta > 0$ cố định, thuật toán tìm được, trong thời gian đa thức, một lát cắt có giá trị trung bình ít nhất là $q^* \mathrm{Opt}(\Gamma) - \eta$ [@goemanswilliamson1995] [@odonnell2014, Theorem 11.72].

## Phép thử

Phép làm tròn cho con số $q^*$. Một phép thử trên hình lập phương cho thấy vì sao có thể không có con số nào tốt hơn. Với $-1 < \rho < 0$, **phép thử hàm độc tài cho lát cắt cực đại** nhận đầu vào $f \colon \{-1, 1\}^n \to \{-1, 1\}$. Phép thử rút một cặp $(x, y)$ tương quan với hệ số $\rho$ (@def:nstb-correlated), và chấp nhận nếu $f(x) \ne f(y)$. Vì $f(x) f(y) = 1 - 2 \cdot \mathbf{1}\{f(x) \ne f(y)\}$,
$$ \Pr[\text{phép thử chấp nhận } f] = \frac{1}{2} - \frac{1}{2} \operatorname{Stab}_\rho[f] = \operatorname{NS}_{(1 - \rho)/2}[f] , $$ {#eq:mjst-accept}
theo @eq:nstb-sensitivity. Một hàm độc tài $f(x) = x_i$ có $\operatorname{Stab}_\rho[f] = \rho$, nên nó qua phép thử với xác suất $\frac{1 - \rho}{2}$. Theo @thm:nstb-majority, hàm đa số qua phép thử với một xác suất dần tới $\frac{1}{2} - \frac{1}{\pi} \arcsin \rho = \arccos(\rho)/\pi$ khi $n \to \infty$. Thương của hai xác suất này là $q(\rho)$. Định lý dưới đây nói rằng hàm đa số là tốt nhất trong các hàm không có bit nào có độ ảnh hưởng lớn.

::: theorem thm:mjst-cut-test (Phép thử lát cắt) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $-1 < \rho < 0$ và $\eta > 0$. Có $\delta > 0$ và một số nguyên $k \ge 0$ có tính chất sau. Cho $n \ge 1$, và cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ có $\operatorname{Inf}_i^{\le k}[f] \le \delta$ với $i = 1, \dots, n$ (@def:mjst-low-degree). Khi đó phép thử chấp nhận $f$ với xác suất không quá $\arccos(\rho)/\pi + \eta$.
:::

::: proof
Với mỗi $\varepsilon \in (0, e^{-e}]$, phần 2 của @cor:mjst-negative cho một bậc $k(\varepsilon)$ và một hằng số $C'_\rho$ có tính chất sau. Nếu $\operatorname{Inf}_i^{\le k(\varepsilon)}[f] \le 4\varepsilon$ với mọi $i$, thì $\operatorname{Stab}_\rho[f] \ge \frac{2}{\pi} \arcsin \rho - 4 C'_\rho \psi(\varepsilon)$. Vì $\psi(\varepsilon) \to 0$ khi $\varepsilon \to 0$, ta có thể chọn $\varepsilon$ sao cho $2 C'_\rho \psi(\varepsilon) \le \eta$. Đặt $\delta = 4\varepsilon$ và $k = k(\varepsilon)$. Theo @eq:mjst-accept,
$$ \Pr[\text{chấp nhận}] \le \frac{1}{2} - \frac{1}{\pi} \arcsin \rho + 2 C'_\rho \psi(\varepsilon) \le \frac{\arccos \rho}{\pi} + \eta . $$
:::

Định lý không đòi hỏi $f$ cân bằng, vì phần 2 của @cor:mjst-negative lấy giá trị nhỏ nhất trên mọi trung bình. Các phép quy dẫn chứng minh độ khó dùng giả thiết của định lý về các độ ảnh hưởng bậc thấp: có không quá $k/\delta$ tọa độ có $\operatorname{Inf}_i^{\le k}[f] > \delta$ (@exr:mjst-few-coordinates), và phép quy dẫn đọc một nhãn từ các tọa độ đó.

@fig:mjst-quotient vẽ hai xác suất và thương của chúng.

::: figure fig:mjst-quotient {fig=d9-mjst-quotient width=0.9 panels=2}
(a) Xác suất $\frac{1 - \rho}{2}$ để một hàm độc tài qua phép thử (nét đứt) và cận $\arccos(\rho)/\pi$ cho các hàm không có bit nào có độ ảnh hưởng lớn (nét liền), với $-1 \le \rho \le 1$. (b) Thương $q(\rho)$ của chúng trên $[-1, 0]$, với giá trị nhỏ nhất $q^* = 0.87857$ tại $\rho^* = -0.689$ và đường nét đứt $q = q^*$.
:::

## Hệ quả về độ khó

Cho $0 \le \alpha \le \beta \le 1$. Một thuật toán là một thuật toán $(\alpha, \beta)$-xấp xỉ cho bài toán lát cắt cực đại nếu trên mỗi đồ thị có $\mathrm{Opt}(\Gamma) \ge \beta$, thuật toán cho ra một lát cắt có giá trị ít nhất $\alpha$ [@odonnell2014, Definition 7.31]. Phép thử trên trở thành một khẳng định như vậy qua giả thuyết trò chơi duy nhất của Khot [@khot2002]. Ta phát biểu giả thuyết theo dạng của O'Donnell [@odonnell2014, Exercise 7.27]. Một thể hiện của trò chơi duy nhất với $M$ nhãn là một đồ thị trong đó mỗi cạnh $uw$ mang một song ánh $\pi_{uw}$ của $\{1, \dots, M\}$. Một cách gán nhãn $L \colon V \to \{1, \dots, M\}$ thỏa mãn cạnh đó nếu $L(u) = \pi_{uw}(L(w))$, và giá trị của thể hiện là tỉ lệ lớn nhất của các cạnh được thỏa mãn.

**Giả thuyết trò chơi duy nhất.** Với mọi $\delta > 0$, có một $M$ sao cho việc $(\delta, 1 - \delta)$-xấp xỉ các trò chơi duy nhất với $M$ nhãn là NP-khó.

Đến ngày 29 tháng 12 năm 2026, giả thuyết này vẫn còn mở, theo nghĩa sau: trong phạm vi mà cuốn sách này đã kiểm tra, chưa có chứng minh nào được bình duyệt. Một bản thảo ngày 23 tháng 9 năm 2026 tuyên bố có một chứng minh bằng một phép quy dẫn từ 3SAT [@openai2026av]. Không chứng minh nào trong cuốn sách này dùng giả thuyết hay tuyên bố đó.

::: theorem thm:mjst-kkmo (Khot, Kindler, Mossel và O'Donnell; chỉ phát biểu) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Giả sử giả thuyết trò chơi duy nhất đúng. Cho $\frac{\pi}{2} < \theta < \pi$, và cho $\delta > 0$ với $\theta/\pi + \delta \le \frac{1}{2} - \frac{1}{2} \cos \theta$. Khi đó việc $(\theta/\pi + \delta, \ \frac{1}{2} - \frac{1}{2} \cos \theta)$-xấp xỉ bài toán lát cắt cực đại là NP-khó.
:::

Định lý này chỉ được phát biểu, không được chứng minh ở đây. Khot, Kindler, Mossel và O'Donnell đưa việc chứng minh định lý này về phép thử lát cắt, và nhằm mục đích đó, họ nêu định lý của @sec:mjst-theorem như một giả thuyết [@khotkindlermosselodonnell2007]. Sách của O'Donnell phát biểu định lý ở dạng này và chứng minh nó từ phép thử của mục này [@odonnell2014, Theorem 11.74]. Với $\theta = \theta^*$, thương của hai số là $q^*$. Vậy giả sử giả thuyết đúng, và cho $c > q^*$. Trừ khi P = NP, không có thuật toán thời gian đa thức nào tìm được trên mọi đồ thị một lát cắt có giá trị ít nhất $c \, \mathrm{Opt}(\Gamma)$. Một bản thảo thứ hai ngày 23 tháng 9 năm 2026 tuyên bố có kết quả về độ khó này mà không cần giả thuyết nào, với mỗi tỉ số cố định lớn hơn $q^*$ [@openai2026ay]. Chúng tôi không biết bản nào đã được bình duyệt, và chúng tôi không dùng kết quả đó.

::: check chk:mjst-max-cut

Cho $\rho = -\frac{1}{2}$. Hãy tìm xác suất để phép thử chấp nhận $f = x_1 x_2$, và xác suất đó với $f = -\mathrm{Maj}_3$. Mỗi hàm thỏa mãn giả thiết nào của @thm:mjst-cut-test?
:::
