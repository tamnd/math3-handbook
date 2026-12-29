---
title: "Quy tắc ngẫu nhiên và trường hợp xấu nhất của chúng"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/08-mcin-randomized.md
source_hash: "6529fb26"
translator: agent
reviewed_by: ""
---

@sec:mcin-dimension đã so sánh một trường hợp xấu nhất theo $f$ với một trung bình theo các điểm ngẫu nhiên. Bây giờ ta cho các quy tắc ngẫu nhiên một trường hợp xấu nhất của riêng chúng. Khi đó ta có thể đặt câu hỏi của @sec:mcin-opening dưới dạng chính xác: một quy tắc ngẫu nhiên có thể vượt tốc độ $n^{-1/2}$ trên mọi hàm có phương sai bị chặn không?

::: definition def:mcin-randomized-rule (Quy tắc tuyến tính ngẫu nhiên hóa) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Một **quy tắc cầu phương ngẫu nhiên hóa** với $n$ nút trên $[0, 1]^d$ là một họ các nút ngẫu nhiên $X_1, \dots, X_n$ trong $[0, 1]^d$ và các trọng số thực ngẫu nhiên $W_1, \dots, W_n$ trên một không gian xác suất. Nó cho $Q(f) = \sum_{i=1}^{n} W_i f(X_i)$ với mỗi hàm Borel $f$. Các nút và trọng số không phụ thuộc vào $f$. *Sai số xấu nhất* của nó trên một lớp $F$ là

$$ e_{\mathrm{ran}}(Q, F) = \sup_{f \in F} \Big( \mathbb{E} \Big\lvert \int_{[0,1]^d} f(x) \, dx - Q(f) \Big\rvert^2 \Big)^{1/2} . $$
:::

Ước lượng thô là quy tắc có các nút đều độc lập và $W_i = 1/n$. Một quy tắc tất định là trường hợp các nút và trọng số là hằng số. Gọi $G_d$ là lớp các hàm Borel $f$ trên $[0, 1]^d$ thỏa $\int f^2 < \infty$ và $\operatorname{Var} f = \int f^2 - (\int f)^2 \le 1$. Lớp này chứa mọi hàm hằng.

::: proposition prop:mcin-randomized-error (Monte Carlo là tối ưu trên các hàm có phương sai 1) {lean="none: not in Mathlib"}
Cho $d, n \ge 1$.

1. Ước lượng thô có $e_{\mathrm{ran}}(Q, G_d) = 1/\sqrt{n}$.
2. Cho $Q$ là một quy tắc ngẫu nhiên hóa với $n$ nút và $e_{\mathrm{ran}}(Q, G_d) < \infty$. Khi đó $\sum_i W_i = 1$ hầu chắc chắn, và $e_{\mathrm{ran}}(Q, G_d) \ge 1/\sqrt{n}$.
:::

::: proof
1. Theo @prop:mcin-consistency, sai số bình phương trung bình tại $f$ là $\operatorname{Var} f/n \le 1/n$. Dấu bằng xảy ra với $f = 1_A - 1_{A^c}$, trong đó $A = [0, 1/2) \times [0, 1]^{d-1}$; hàm này có $\int f = 0$ và $\int f^2 = 1$.
2. Đặt $e = e_{\mathrm{ran}}(Q, G_d)$ và $S = \sum_i W_i$. *Tổng các trọng số bằng 1.* Mỗi hằng số $c$ thuộc $G_d$, và sai số tại $c$ là $c(1 - S)$. Vậy $c^2 \, \mathbb{E}(1 - S)^2 \le e^2$ với mọi $c$. Cho $c \to \infty$: khi đó $\mathbb{E}(1 - S)^2 = 0$, nên $S = 1$ hầu chắc chắn.

   *Dấu ngẫu nhiên trên các ô.* Cố định một số nguyên $N \ge n$. Cắt hình lập phương thành các lát $C_j = [(j - 1)/N, j/N) \times [0, 1]^{d-1}$ với $j < N$ và $C_N = [(N - 1)/N, 1] \times [0, 1]^{d-1}$. Chúng rời nhau, phủ hình lập phương, và mỗi lát có thể tích $1/N$. Với một vectơ dấu $\epsilon \in \{-1, 1\}^N$, đặt $f_\epsilon = \sum_j \epsilon_j 1_{C_j}$. Khi đó $\int f_\epsilon^2 = 1$ và $\int f_\epsilon = \frac{1}{N} \sum_j \epsilon_j$, nên $\operatorname{Var} f_\epsilon \le 1$ và $f_\epsilon \in G_d$. Gọi $V_j$ là tổng các $W_i$ có $X_i \in C_j$, và đặt $A_j = 1/N - V_j$. Sai số tại $f_\epsilon$ là $\sum_j \epsilon_j A_j$.

   *Lấy trung bình theo các dấu.* Trường hợp xấu nhất ít nhất bằng trung bình trên tất cả $2^N$ vectơ dấu. Với $j$ và $l$ khác nhau, trung bình của $\epsilon_j \epsilon_l$ trên các vectơ dấu bằng 0, và trung bình của $\epsilon_j^2$ bằng 1. Đổi thứ tự của trung bình hữu hạn và $\mathbb{E}$:

   $$ e^2 \ge \frac{1}{2^N} \sum_{\epsilon} \mathbb{E} \Big( \sum_j \epsilon_j A_j \Big)^2 = \mathbb{E} \sum_{j=1}^{N} A_j^2 . $$

   *Đếm các ô có nút.* Cố định một kết quả có $S = 1$. Gọi $J$ là tập các ô chứa một nút, và $m = \lvert J \rvert$, nên $1 \le m \le n$. Ngoài $J$, $V_j = 0$. Trong $J$, $\sum_{j \in J} V_j = S = 1$, nên $\sum_{j \in J} A_j = m/N - 1$. Theo bất đẳng thức Cauchy-Schwarz,

   $$ \sum_{j=1}^{N} A_j^2 \ge \sum_{j \in J} A_j^2 \ge \frac{1}{m} \Big( \sum_{j \in J} A_j \Big)^2 = \frac{(1 - m/N)^2}{m} \ge \frac{(1 - n/N)^2}{n} . $$

   Bước cuối đúng vì $g(m) = 1/m - 2/N + m/N^2$ có $g'(m) = 1/N^2 - 1/m^2 \le 0$ với $m \le N$, nên $g$ giảm trên $[1, N]$. Vậy $e^2 \ge (1 - n/N)^2/n$ với mọi $N \ge n$. Cho $N \to \infty$, ta được $e^2 \ge 1/n$.
:::

Lớp $G_d$ lớn: nó chứa mọi hằng số và các hàm có bước nhảy dốc. Trên lớp này, Monte Carlo là quy tắc tuyến tính tốt nhất, và phần 2 cho thấy vì sao lớp cần chứa các hằng số. Trên hình cầu đơn vị $\{f : \int f^2 \le 1\}$, trong các hàm hằng chỉ chứa những hàm có $\lvert c \rvert \le 1$, quy tắc thu nhỏ $\frac{1}{n + \sqrt{n}} \sum_i f(X_i)$ làm tốt hơn một chút, với sai số $1/(1 + \sqrt{n})$ [@novak2016, Section 2].

Mệnh đề chỉ bao quát các quy tắc tuyến tính. Chứng minh này không bao quát một quy tắc xử lý các giá trị theo cách phi tuyến, như trung vị của các trung bình. Nó cũng không bao quát một quy tắc chọn các nút sau khi thấy các giá trị trước đó.

## Các lớp trơn hơn

Trên một lớp nhỏ hơn, một quy tắc ngẫu nhiên có thể vượt $n^{-1/2}$. Với lớp $F_d$ của @sec:mcin-dimension, bậc tốt nhất của một quy tắc ngẫu nhiên hóa là $n^{-1/2 - 1/d}$. Chương 3 chứng minh cận trên bằng lấy mẫu phân tầng: một điểm ngẫu nhiên trong mỗi ô của một lưới. @exr:mcin-stratified-one làm trường hợp $d = 1$. Cận dưới bắt nguồn từ Bakhvalov năm 1959 [@bakhvalov2015]. [@novak2016, Theorem 3] phát biểu nó cho các hàm có đạo hàm bị chặn đến cấp $r$, với bậc $n^{-r/d - 1/2}$; trường hợp $r = 1$ cho $n^{-1/2 - 1/d}$. [@novak1988] xét các cận như vậy cho nhiều lớp hàm. Ta không chứng minh cận dưới trong trường hợp tổng quát; @exr:mcin-randomized-lower chứng minh nó cho các quy tắc chọn nút từ trước, bằng các hàm lều của @sec:mcin-dimension và các dấu ngẫu nhiên.

Vậy câu trả lời cho câu hỏi của @sec:mcin-opening có hai phần. Trên các hàm có phương sai bị chặn, không quy tắc ngẫu nhiên tuyến tính nào vượt được $n^{-1/2}$, và thứ duy nhất ta điều chỉnh được là hằng số. Khi có thêm cấu trúc, như độ trơn hay hình dạng của $f$, các chương sau giảm hằng số hoặc thậm chí cải thiện tốc độ.

::: check chk:mcin-randomized

1. Vì sao một hàm hằng thuộc $G_d$?
2. Một quy tắc dùng các trọng số $W_i = 1/(n + 1)$. Sai số của nó trên hàm hằng $c$ là bao nhiêu, và trên $G_d$ là bao nhiêu?
3. Trong chứng minh, bước nào cần $N \ge n$?
:::
