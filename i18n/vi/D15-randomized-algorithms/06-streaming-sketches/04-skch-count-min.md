---
title: "Truy vấn điểm"
source: content/D15-randomized-algorithms/06-streaming-sketches/04-skch-count-min.md
source_hash: "56fb7444"
translator: agent
reviewed_by: ""
---

Một truy vấn điểm hỏi một số đếm $f_i$, cho một phần tử $i$ được nêu tên sau khi luồng kết thúc. Một câu trả lời chính xác cho mọi $i$ cần cả vectơ $f$. Các bản phác thảo của mục này trả lời mọi truy vấn điểm từ một bảng nhỏ, với một sai số cộng. Bảng có $d$ hàng gồm $w$ bộ đếm, và mỗi hàng có hàm băm riêng của nó vào $\{0, \dots, w - 1\}$.

::: definition def:skch-count-min (Bản phác thảo Count-Min) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $d, w \ge 1$, và cho $h_1, \dots, h_d$ là các hàm băm $[n] \to \{0, \dots, w - 1\}$. **Bản phác thảo Count-Min** là một bảng $C$ gồm $d \times w$ bộ đếm, tất cả bằng $0$ lúc bắt đầu. Một lần cập nhật $(a, c)$ cộng $c$ vào $C[r, h_r(a)]$ với $r = 1, \dots, d$. Ước lượng của $f_i$ là
$$
\hat f_i = \min_{1 \le r \le d} C[r, h_r(i)] .
$$
:::

Khi kết thúc, $C[r, v]$ là tổng của $f_j$ trên các phần tử $j$ có $h_r(j) = v$. Vậy trong mô hình máy tính tiền, trong đó mọi số đếm đều ít nhất là $0$, mỗi hàng cho $C[r, h_r(i)] = f_i + E_r$, với phần thừa $E_r = \sum f_j$ lấy trên các phần tử $j \ne i$ trong cùng ô. Vì $E_r \ge 0$, ước lượng không bao giờ xuống dưới $f_i$. Các hàm băm chỉ quyết định phần thừa lớn đến đâu.

::: example ex:skch-count-min (Một bảng có chiều rộng ba)
Dùng $d = 2$, $w = 3$ và số nguyên tố $p = 7$. Đánh số các chữ cái $\mathtt{a}, \dots, \mathtt{e}$ là $1, \dots, 5$, và lấy $h_1(x) = ((2x + 1) \bmod 7) \bmod 3$ và $h_2(x) = ((3x + 2) \bmod 7) \bmod 3$. Các chữ cái đi vào các ô $(h_1, h_2)$ như sau: $\mathtt{a}$ vào $(0, 2)$, $\mathtt{b}$ vào $(2, 1)$, $\mathtt{c}$ vào $(0, 1)$, $\mathtt{d}$ vào $(2, 0)$ và $\mathtt{e}$ vào $(1, 0)$. Luồng của @sec:skch-opening điền vào bảng
$$
C = \begin{pmatrix} 12 & 2 & 6 \\ 4 & 7 & 9 \end{pmatrix} .
$$
Các ước lượng là $\hat f_{\mathtt{a}} = \min(12, 9) = 9$, $\hat f_{\mathtt{b}} = 6$, $\hat f_{\mathtt{c}} = 7$, $\hat f_{\mathtt{d}} = 4$ và $\hat f_{\mathtt{e}} = 2$. Các số đếm thực là $9, 4, 3, 2, 2$, nên $\mathtt{a}$ và $\mathtt{e}$ là chính xác, còn các chữ cái khác bị ước lượng thừa $2$, $4$ và $2$. @fig:skch-count-min cho thấy bảng này.
:::

::: figure fig:skch-count-min {fig=d15-skch-count-min width=0.8}
Bảng Count-Min của @ex:skch-count-min, có $2$ hàng và $3$ cột. Mỗi ô cho thấy bộ đếm của nó và các chữ cái được băm vào nó. Hai ô của chữ cái $\mathtt{c}$ được đánh dấu; chúng chứa $12$ và $7$, nên ước lượng của $f_{\mathtt{c}} = 3$ là $7$.
:::

Về các hàm băm, ta lấy họ của @thm:dst-universal. Cố định một số nguyên tố $p > \max(n, w)$, và xem các phần tử là các số $1, \dots, n$. Với $w \ge 2$, các hàm $h_{a,b}(x) = ((ax + b) \bmod p) \bmod w$, với $a \in \{1, \dots, p - 1\}$ và $b \in \{0, \dots, p - 1\}$, tạo thành một họ phổ quát (@def:dst-universal-family): hai phần tử cố định xung đột với xác suất nhiều nhất là $1/w$. Một hàm của họ này được lưu dưới dạng cặp $(a, b)$, trong $2\lceil \log_2 p \rceil$ bit. Theo định đề Bertrand, được chứng minh trong T1 Lý thuyết số sơ cấp, có một số nguyên tố thỏa mãn $\max(n, w) < p \le 2\max(n, w)$.

::: theorem thm:skch-count-min (Cận Count-Min) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $0 < \varepsilon < 1$ và $0 < \delta < 1$, và đặt $w = \lceil e/\varepsilon \rceil$ và $d = \lceil \ln(1/\delta) \rceil$. Rút $h_1, \dots, h_d$ độc lập từ họ phổ quát ở trên. Khi đó với mọi luồng có các số đếm $f_j \ge 0$ và mọi phần tử $i$,
$$
f_i \le \hat f_i, \qquad
    \mathbb{P}\bigl(\hat f_i > f_i + \varepsilon F_1\bigr) \le \delta .
$$
Bộ nhớ là $dw$ bộ đếm và $d$ hàm băm.
:::

::: proof
Bất đẳng thức thứ nhất đã được chứng minh ở trên. Nếu $F_1 = 0$ thì không còn gì phải chứng minh, nên giả sử $F_1 > 0$. Cố định một hàng $r$. Vì $\varepsilon < 1$, ta có $w \ge 3$, nên họ này là phổ quát. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation),
$$
\mathbb{E}E_r = \sum_{j \ne i} f_j \,\mathbb{P}\bigl(h_r(j) = h_r(i)\bigr)
    \le \frac{F_1}{w} \le \frac{\varepsilon F_1}{e} .
$$
Bất đẳng thức Markov (@thm:markov-inequality) cho $\mathbb{P}(E_r \ge \varepsilon F_1) \le \mathbb{E}E_r/(\varepsilon F_1) \le 1/e$.

Ước lượng vượt quá $f_i + \varepsilon F_1$ chỉ khi mọi hàng đều có $E_r > \varepsilon F_1$. Phần thừa $E_r$ chỉ phụ thuộc vào $h_r$, nên $d$ phần thừa độc lập (@def:independent-random-variables). Do đó xác suất nhiều nhất là $e^{-d} \le \delta$, vì $d \ge \ln(1/\delta)$.
:::

Với $\varepsilon = 0.1$ và $\delta = 0.01$, bảng có $d = 5$ hàng gồm $w = 28$ bộ đếm. Chứng minh chỉ dùng việc hai phần tử xung đột với xác suất nhiều nhất là $1/w$. Cormode và Muthukrishnan phát biểu cận này với các hàm băm độc lập từng đôi [@cormodemuthukrishnan2005]. Giá trị nhỏ nhất cần $E_r \ge 0$, nên nó chỉ đúng khi các số đếm vẫn ít nhất là $0$. Với các số đếm âm, giá trị nhỏ nhất có thể xuống thấp hơn $f_i$ rất nhiều; @exr:skch-turnstile-cm cho một ví dụ và một cách sửa.

## Các dấu và trung vị

Count Sketch, của Charikar, Chen và Farach-Colton [@charikarchenfarachcolton2004], thêm một dấu ngẫu nhiên cho mỗi phần tử trong mỗi hàng. Tính trung bình, các xung đột có dấu triệt tiêu nhau, nên phần thừa có trung bình $0$. Độ lớn của nó phụ thuộc vào chuẩn $\|f\|_2 = \sqrt{F_2}$ thay cho $F_1$.

::: definition def:skch-count-sketch (Count Sketch) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $h_1, \dots, h_d$ là các hàm băm $[n] \to \{0, \dots, w - 1\}$, và cho $s_1, \dots, s_d$ là các hàm dấu $[n] \to \{-1, +1\}$. **Count Sketch** là một bảng $C$ gồm $d \times w$ bộ đếm, tất cả bằng $0$ lúc bắt đầu. Một lần cập nhật $(a, c)$ cộng $c\,s_r(a)$ vào $C[r, h_r(a)]$ với $r = 1, \dots, d$. Ước lượng của $f_i$ là trung vị theo $r$ của $X_r = s_r(i)\,C[r, h_r(i)]$.
:::

Về các dấu, ta dùng các bit của @prop:drnd-pairwise-bits. Cho $b$ là số nguyên nhỏ nhất thỏa mãn $2^b - 1 \ge n$, và rút $b$ bit cân đối. Cho phần tử $i$ ứng với tập $S_i \subseteq [b]$ gồm các vị trí của các bit $1$ trong dạng nhị phân của $i$, và đặt $s(i) = (-1)^{Y_{S_i}}$. Các dấu này phân phối đều và độc lập từng đôi, và chúng cần $b$ bit ngẫu nhiên.

::: proposition prop:skch-count-sketch (Cận Count Sketch) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $0 < \varepsilon < 1$ và $0 < \delta < 1$. Đặt $w = \lceil 4/\varepsilon^2 \rceil$, và cho $d$ là số nguyên lẻ nhỏ nhất thỏa mãn $d \ge 8\ln(1/\delta)$. Rút $h_1, \dots, h_d$ từ họ phổ quát và $s_1, \dots, s_d$ từ họ dấu ở trên, cả $2d$ lần rút độc lập. Khi đó với mọi vectơ $f \in \mathbb{Z}^n$ và mọi phần tử $i$, ước lượng $\hat f_i$ của Count Sketch thỏa mãn
$$
\mathbb{P}\bigl(|\hat f_i - f_i| > \varepsilon \|f\|_2\bigr) \le \delta .
$$
:::

::: proof
Cố định một hàng, và bỏ chỉ số $r$. Vì $s(i)^2 = 1$,
$$
X = f_i + Y, \qquad
    Y = \sum_{j \ne i} [h(j) = h(i)]\, s(i)s(j)\, f_j ,
$$
trong đó $[\,\cdot\,]$ là $1$ nếu điều kiện đúng và là $0$ nếu không. Trước hết, cố định $h$ và lấy trung bình theo các dấu. Với $j \ne l$, tính độc lập từng đôi cho $\mathbb{E}[s(j)s(l)] = 0$. Trong $Y^2$, các số hạng với $j \ne l$ chứa $s(i)^2 s(j)s(l) = s(j)s(l)$, nên chúng triệt tiêu, và
$$
\mathbb{E}[Y^2 \mid h] = \sum_{j \ne i} [h(j) = h(i)]\, f_j^2 .
$$
Bây giờ lấy trung bình theo $h$. Mỗi xung đột có xác suất nhiều nhất là $1/w$, nên $\mathbb{E}Y^2 \le \|f\|_2^2/w \le \varepsilon^2\|f\|_2^2/4$. Nếu $f = 0$ thì $Y = 0$. Nếu không, bất đẳng thức Markov cho $Y^2$ cho
$$
\mathbb{P}\bigl(|Y| > \varepsilon\|f\|_2\bigr)
    \le \frac{\mathbb{E}Y^2}{\varepsilon^2\|f\|_2^2} \le \frac14 .
$$
Các hàng dùng các lần rút độc lập, nên $X_1, \dots, X_d$ độc lập. Theo @prop:bins-median-trick với $\theta = f_i$, độ chính xác $\varepsilon\|f\|_2$ và $2k + 1 = d$, trung vị lệch hơn $\varepsilon\|f\|_2$ với xác suất nhiều nhất là $e^{-d/8} \le \delta$.
:::

Chứng minh không bao giờ dùng $f_j \ge 0$, nên Count Sketch dùng được trong mô hình cửa xoay. Vì $\|f\|_2 \le \|f\|_1$, và $\|f\|_1 = F_1$ khi mọi số đếm đều ít nhất là $0$, cận sai số của nó không bao giờ tệ hơn cận của Count-Min. Nó tốt hơn nhiều khi vài phần tử chiếm phần lớn luồng. Cái giá là chiều rộng, $O(1/\varepsilon^2)$ thay cho $O(1/\varepsilon)$. Cận này đúng cho một phần tử cố định. Để có cận cho cả $n$ phần tử cùng một lúc, hãy thay $\delta$ bằng $\delta/n$ và dùng cận hợp (@thm:union-bound). Charikar, Chen và Farach-Colton chứng minh một dạng chặt hơn, trong đó các số đếm lớn nhất được bỏ ra khỏi chuẩn [@charikarchenfarachcolton2004].

::: check chk:skch-count-min

1. Trong @ex:skch-count-min, ở mỗi hàng, những chữ cái nào ở chung ô với $\mathtt{c}$?
2. Tìm $w$ và $d$ của @thm:skch-count-min với $\varepsilon = 0.01$ và $\delta = 0.001$.
3. Vì sao ước lượng của Count Sketch có thể nhỏ hơn $f_i$?
:::
