---
title: "Cây quyết định, và những gì khó học"
source: content/D9-boolean-functions/05-testing-and-learning/09-tlrn-one-norm.md
source_hash: "23628d5f"
translator: agent
reviewed_by: ""
---

Phép tìm kiếm của @sec:tlrn-goldreich-levin tìm các hệ số lớn của một hàm Boole bất kỳ. Nó cho một thuật toán học khi các hệ số nhỏ gộp lại chỉ mang ít trọng lượng. Điều này đúng với các hàm có tổng các giá trị tuyệt đối của các hệ số nhỏ, và nói riêng với các cây quyết định nhỏ. Ở cuối mục, ta xét các giới hạn: một hàm chẵn lẻ của nhiều bit đánh bại thuật toán bậc thấp, và một số câu hỏi vẫn còn mở.

::: definition def:tlrn-one-norm (1-chuẩn Fourier) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
**1-chuẩn Fourier** của $f \colon \{-1, 1\}^n \to \mathbb{R}$ là

$$ \lVert \hat{f} \rVert_1 = \sum_{S \subseteq [n]} \lvert \hat{f}(S) \rvert . $$
:::

Với $f$ là hàm Boole, đẳng thức Parseval cho $1 = \sum_S \hat{f}(S)^2 \le \max_S \lvert \hat{f}(S) \rvert \cdot \lVert \hat{f} \rVert_1 \le \lVert \hat{f} \rVert_1$, nên $\lVert \hat{f} \rVert_1 \ge 1$. Một hàm chẵn lẻ $\pm \chi_S$ có $\lVert \hat{f} \rVert_1 = 1$. Hàm bent $\mathrm{IP}_{2k}$ có $4^k$ hệ số $\pm 2^{-k}$, nên 1-chuẩn của nó là $2^k$. Chương trình tìm ra $\lVert \widehat{\mathrm{AND}_n} \rVert_1 = 3 - 2^{2-n}$ với $n \le 6$ (@exr:tlrn-and-norm).

::: proposition prop:tlrn-one-norm (Cây có 1-chuẩn nhỏ) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Nếu $f \colon \{-1, 1\}^n \to \{-1, 1\}$ được tính bởi một cây quyết định có kích thước $s$, thì $\lVert \hat{f} \rVert_1 \le s$.
:::

::: proof
Bỏ các câu hỏi lặp lại trên mỗi đường đi, như trong @sec:tlrn-concentration; việc này không thêm lá. Khi đó $f = \sum_P v_P \mathbf{1}_P$, lấy trên các đường đi $P$, có nhiều nhất là $s$ đường đi như vậy, với $v_P = \pm 1$. Theo @eq:tlrn-path, $\mathbf{1}_P$ có $2^\ell$ hệ số, mỗi hệ số bằng $\pm 2^{-\ell}$, nên $\lVert \widehat{\mathbf{1}_P} \rVert_1 = 1$. Các hệ số của một tổng là các tổng của các hệ số, nên theo bất đẳng thức tam giác cho giá trị tuyệt đối, $\lVert \hat{f} \rVert_1 \le \sum_P \lVert \widehat{\mathbf{1}_P} \rVert_1 \le s$.
:::

::: example ex:tlrn-selector-norm (Một cây có bốn lá)
Hàm của @ex:wcub-selector bằng $x_2$ khi $x_1 = 1$ và bằng $x_3$ khi $x_1 = -1$. Cây của nó hỏi $x_1$, rồi hỏi $x_2$ hoặc $x_3$, nên nó có $4$ lá. Các hệ số của hàm là $\frac{1}{2}$ tại $\{2\}$, $\{3\}$ và $\{1, 2\}$, và $-\frac{1}{2}$ tại $\{1, 3\}$. Vậy $\lVert \hat{f} \rVert_1 = 2 \le 4$. Hàm chỉ thị của mỗi đường đi có 1-chuẩn bằng $1$, nhưng bốn hàm chỉ thị có chung một số tập, và một số hệ số triệt tiêu nhau trong tổng.
:::

::: lemma lem:tlrn-small-coefficients (Các hệ số nhỏ) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $\tau > 0$. Khi đó

$$ \sum_{S : \lvert \hat{f}(S) \rvert < \tau} \hat{f}(S)^2 \le \tau \lVert \hat{f} \rVert_1 . $$
:::

::: proof
Mỗi số hạng thỏa $\hat{f}(S)^2 = \lvert \hat{f}(S) \rvert \cdot \lvert \hat{f}(S) \rvert \le \tau \lvert \hat{f}(S) \rvert$. Lấy tổng, rồi cộng thêm các số hạng còn thiếu $\tau \lvert \hat{f}(S) \rvert \ge 0$ của các tập khác.
:::

## Học với các câu hỏi

::: theorem thm:tlrn-kushilevitz-mansour (Kushilevitz và Mansour) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $s \ge 1$, $0 < \varepsilon < 1$ và $0 < \eta < 1$. Các hàm $f \colon \{-1, 1\}^n \to \{-1, 1\}$ có $\lVert \hat{f} \rVert_1 \le s$ là học được với các câu hỏi, với sai số $\varepsilon$ và xác suất thất bại $\eta$, bằng thuật toán sau.

1. Chạy phép tìm kiếm của @thm:tlrn-goldreich-levin với $\theta = \varepsilon/(2s)$ và xác suất thất bại $\frac{\eta}{2}$. Nếu nó thất bại, đưa ra hàm hằng $1$. Nếu không, cho $L$ là danh sách của nó.
2. Với mỗi $U \in L$, ước lượng $\hat{f}(U)$ bằng $a_U$ từ $m_2$ ví dụ ngẫu nhiên mới, với
$$ m_2 = \Big\lceil \frac{64 s^2}{\varepsilon^3} \ln \frac{64 s^2}{\varepsilon^2 \eta} \Big\rceil . $$
3. Đưa ra $h = \operatorname{sgn} g$, với $g = \sum_{U \in L} a_U \chi_U$ và $\operatorname{sgn} 0 = 1$.

Thuật toán đặt nhiều nhất là $(64 n s^2/\varepsilon^2) \, m + (16 s^2/\varepsilon^2) \, m_2$ câu hỏi, với $m = \lceil (512 s^4/\varepsilon^4) \ln (128 n s^2/(\varepsilon^2 \eta)) \rceil$, và dùng $O(n)$ bước cho mỗi câu hỏi.
:::

::: proof
Một ví dụ ngẫu nhiên là một câu hỏi tại một điểm ngẫu nhiên đều, nên bước 2 có thể dùng các câu hỏi. Đặt $\theta = \varepsilon/(2s) \le \frac{1}{2}$. Với $\theta$ này và xác suất thất bại $\frac{\eta}{2}$, số $m$ của @thm:tlrn-goldreich-levin là số trong phát biểu, và cận $(16n/\theta^2) m$ của định lý đó cho số câu hỏi là $(64 n s^2/\varepsilon^2) m$.

*Phép tìm kiếm.* Với xác suất ít nhất là $1 - \frac{\eta}{2}$, phép tìm kiếm không thất bại, $L$ chứa mọi $U$ có $\lvert \hat{f}(U) \rvert \ge \theta$, và $\lvert L \rvert < 4/\theta^2 = 16 s^2/\varepsilon^2$. Gọi biến cố này là $G_1$.

*Các ước lượng.* Đặt $\gamma^2 = \varepsilon^3/(32 s^2)$. Khi đó $m_2 \gamma^2 / 2 \ge \ln(64 s^2/(\varepsilon^2 \eta))$. Khi đã biết $L$, các ví dụ của bước 2 là mới, nên theo @lem:tlrn-one-coefficient, mỗi $a_U$ lệch ít nhất $\gamma$ với xác suất nhiều nhất là $2 \varepsilon^2 \eta/(64 s^2)$. Trên $G_1$ có ít hơn $16 s^2/\varepsilon^2$ ước lượng, nên theo cận hợp, mọi ước lượng đều lệch ít hơn $\gamma$, trừ với xác suất nhiều nhất là $\frac{\eta}{2}$. Gọi biến cố tốt này là $G_2$.

*Sai số.* Khi cả $G_1$ và $G_2$ xảy ra, điều có xác suất ít nhất là $1 - \eta$, đẳng thức Parseval cho

$$ \begin{aligned} \mathbb{E}[(f - g)^2] &= \sum_{U \in L} (\hat{f}(U) - a_U)^2 + \sum_{U \notin L} \hat{f}(U)^2 \\ &< \frac{16 s^2}{\varepsilon^2} \cdot \frac{\varepsilon^3}{32 s^2} + \sum_{U : \lvert \hat{f}(U) \rvert < \theta} \hat{f}(U)^2 \le \frac{\varepsilon}{2} + \theta s = \varepsilon , \end{aligned} $$

trong đó tổng cuối dùng việc mọi $U \notin L$ đều có $\lvert \hat{f}(U) \rvert < \theta$, rồi dùng @lem:tlrn-small-coefficients. Bước “khoảng cách” trong chứng minh của @thm:tlrn-low-degree cho $\operatorname{dist}(f, h) \le \mathbb{E}[(f - g)^2] < \varepsilon$.

*Các câu hỏi.* Bước 1 đặt nhiều nhất là $(64 n s^2/\varepsilon^2) m$ câu hỏi. Bước 2 đặt $\lvert L \rvert m_2 < (16 s^2/\varepsilon^2) m_2$ câu hỏi.
:::

Theo @prop:tlrn-one-norm, định lý cho một cách học các cây quyết định có kích thước $s$ với các câu hỏi, trong thời gian đa thức theo $n$, $s$, $1/\varepsilon$ và $\log(1/\eta)$. Thuật toán bậc thấp cùng với @prop:tlrn-tree chỉ cần các ví dụ ngẫu nhiên, nhưng thời gian của nó là $n^{O(\log(2s/\varepsilon))}$, và đây không phải là đa thức. Kushilevitz và Mansour đã tìm ra cách dùng phép tìm kiếm này [@kushilevitzmansour1993], [@odonnell2014, Section 3.6].

::: example ex:tlrn-km (Một cây trên sáu bit)
Cho $n = 6$ và cho $f$ bằng $x_4$ khi $x_1 = 1$ và bằng $x_6$ khi $x_1 = -1$. Các hệ số của nó là $\pm \frac{1}{2}$ tại $\{4\}$, $\{1, 4\}$, $\{6\}$ và $\{1, 6\}$, nên $\lVert \hat{f} \rVert_1 = 2$. Lấy $s = 2$, $\varepsilon = 0.5$ và $\eta = 0.1$, nên $\theta = 0.125$. Lần chạy với hạt giống $(6, 4)$ tìm ra đúng bốn tập này, với các ước lượng $0.506$, $0.496$, $0.499$ và $-0.494$. Nó dùng $m_2 = 18{,}912$ và $92{,}161{,}680$ câu hỏi trong phép tìm kiếm. Giả thuyết bằng $f$ tại cả $64$ điểm.
:::

Các con số này cho thấy cái giá của các hằng số trong chứng minh. Phép tìm kiếm đọc hơn chín mươi triệu giá trị của một hàm chỉ có $64$ giá trị. Định lý có ý nghĩa khi $n$ tăng, vì số câu hỏi tăng như $n \log n$ khi $s$, $\varepsilon$ và $\eta$ cố định.

## Một hàm chẵn lẻ của nhiều bit

::: proposition prop:tlrn-parity (Các bậc thấp không thấy được hàm chẵn lẻ) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $0 \le d < k \le n$, cho $\lvert T \rvert = k$, và cho $f = \chi_T$.

1. $\hat{f}(S) = 0$ với mọi $S$ có $\lvert S \rvert \le d$. Mọi $g$ có bậc nhiều nhất là $d$ đều có $\mathbb{E}[(f - g)^2] = 1 + \mathbb{E}[g^2] \ge 1$.
2. Cho $\lvert S \rvert \le d$. Từ $m$ ví dụ ngẫu nhiên của $f$, ước lượng $a_S$ của @lem:tlrn-one-coefficient có cùng phân phối với trung bình của $m$ dấu ngẫu nhiên độc lập có phân phối đều. Phân phối này như nhau với mọi $T$ có kích thước $k$.
:::

::: proof
Phần 1. $S \ne T$, vì hai tập có kích thước khác nhau, và $\hat{\chi}_T(S) = 0$ với $S \ne T$. Với $g$ có bậc nhiều nhất là $d$, $\hat{g}(T) = 0$, nên các hệ số của $f - g$ là $1$ tại $T$ và $-\hat{g}(S)$ tại các tập khác. Đẳng thức Parseval cho $1 + \sum_S \hat{g}(S)^2$.

Phần 2. Ở đây $f(x) \chi_S(x) = \chi_T(x) \chi_S(x) = \chi_{T \mathbin{\triangle} S}(x)$, và $T \mathbin{\triangle} S \ne \emptyset$. Lấy $i \in T \mathbin{\triangle} S$. Ánh xạ $x \mapsto x^{\oplus i}$ là một song ánh của hình lập phương làm đổi dấu của $\chi_{T \mathbin{\triangle} S}$. Vậy với $x$ ngẫu nhiên đều, giá trị là $1$ hoặc $-1$, mỗi giá trị với xác suất $\frac{1}{2}$. Các ví dụ là độc lập, nên $m$ giá trị là các dấu ngẫu nhiên độc lập có phân phối đều.
:::

Vậy @thm:tlrn-low-degree không cho kết quả gì với một hàm chẵn lẻ của $k$ bit khi $d < k$. Mỗi ước lượng riêng lẻ trông giống như các lần tung đồng xu, dù $T$ là gì, và $g$ xa $f$ theo trung bình bình phương. Điều này không làm cho các hàm chẵn lẻ khó học bằng các cách khác. Mỗi ví dụ cho một phương trình tuyến tính trên trường có hai phần tử, với ẩn là vectơ chỉ thị của $T$. Khi các phương trình xác định được $T$, phép khử Gauss tìm ra nó; với số ví dụ nhiều hơn $n$ một chút, điều này xảy ra với xác suất cao. Ta không chứng minh điều này. Ở đây cấu trúc của lớp hàm có tính đại số, không có tính phổ.

## Junta, và một câu hỏi mở

Một hàm là một *$k$-junta* nếu nó phụ thuộc vào nhiều nhất $k$ tọa độ. Cho $f$ không phụ thuộc vào $x_i$, và cho $i \in S$. Song ánh $x \mapsto x^{\oplus i}$ giữ nguyên $f$ và đổi dấu $\chi_S$, nên $\hat{f}(S) = -\hat{f}(S) = 0$. Vậy một $k$-junta có bậc nhiều nhất là $k$. Thuật toán bậc thấp với $d = k$ học các $k$-junta với sai số $\varepsilon$ trong thời gian $n^{O(k)} \varepsilon^{-1} \log(1/\eta)$. Mossel, O'Donnell và Servedio [@mosselodonnellservedio2004] đã tìm ra một phương pháp nhanh hơn. Theo cách trình bày của O'Donnell, với $k \le O(\log n)$, các $k$-junta có thể học chính xác từ các ví dụ ngẫu nhiên trong thời gian $n^{(3/4) k} \operatorname{poly}(n)$ [@odonnell2014, Theorem 6.36]. Ta không chứng minh điều này.

Các bình phương $\hat{f}(S)^2$ của một hàm Boole $f$ tạo thành một phân phối xác suất trên các tập. Entropy của nó, $H[f] = \sum_S \hat{f}(S)^2 \log_2 (1/\hat{f}(S)^2)$, với $0 \log_2(1/0) = 0$, đo mức độ trải rộng của trọng lượng. Friedgut và Kalai [@friedgutkalai1996] đã hỏi liệu có $H[f] \le C \, \mathbf{I}[f]$ với một hằng số phổ quát $C$ hay không. Câu hỏi này được gọi là giả thuyết entropy-độ ảnh hưởng Fourier. Tính đến ngày 29 tháng 12 năm 2026, nó vẫn còn mở trong trường hợp tổng quát. Một câu trả lời khẳng định sẽ cho một họ gồm nhiều nhất là $2^{C \mathbf{I}[f]/\varepsilon}$ tập mang toàn bộ trọng lượng, trừ một phần nhiều nhất là $\varepsilon$, theo bất đẳng thức Markov cho $\log_2(1/\hat{f}(S)^2)$.

Các cận của chương này kiểm soát trọng lượng ở các bậc cao. Chúng không kiểm soát được một hàm bậc thấp có thể lớn đến đâu tại một điểm, hay các mômen bậc cao hơn của nó. Chương 6 cho một cận như vậy: với $f$ có bậc nhiều nhất là $k$, $\mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2$.

::: check chk:tlrn-one-norm

1. Tính $\lVert \hat{f} \rVert_1$ cho $\mathrm{Maj}_3$.
2. Cho $\lVert \hat{f} \rVert_1 \le 3$ và $\tau = 0.01$. Hãy chặn trọng lượng trên các hệ số có $\lvert \hat{f}(S) \rvert < \tau$.
3. Vì sao phần 2 của @prop:tlrn-parity cần $\lvert S \rvert \le d < k$?
:::
