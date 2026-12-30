---
title: "Tựa Monte Carlo ngẫu nhiên hóa"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/08-qmcd-randomized.md
source_hash: "26e5b0af"
translator: agent
reviewed_by: ""
---

Một quy tắc tất định cho một con số và không cho ước lượng nào của sai số. Các cận của @sec:qmcd-koksma và @sec:qmcd-lattice cần $V_{\mathrm{HK}}(f)$ hoặc một chuẩn của $f$, mà ta hiếm khi biết, và chúng thường quá lớn. Ngẫu nhiên hóa sửa điều này: ta dịch chuyển các điểm một cách ngẫu nhiên để mỗi điểm có phân phối đều nhưng cấu trúc vẫn được giữ, và các bản sao độc lập của quy tắc cho một khoảng tin cậy, như trong Chương 1.

## Phép dịch ngẫu nhiên

::: definition def:qmcd-random-shift (Phép dịch ngẫu nhiên) {lean="none: not in Mathlib"}
Cho $P = (x_0, \dots, x_{n-1})$ là các điểm trong $[0, 1)^d$ và cho $\Delta$ có phân phối đều trên $[0, 1)^d$. Tập điểm $P + \Delta = (\{x_0 + \Delta\}, \dots, \{x_{n-1} + \Delta\})$ là ảnh của $P$ qua **phép dịch ngẫu nhiên**, và quy tắc dịch là $Q_n^\Delta(f) = \frac{1}{n} \sum_{i<n} f(\{x_i + \Delta\})$. Tổng quát hơn, một quy tắc **tựa Monte Carlo ngẫu nhiên hóa** là một quy tắc ngẫu nhiên hóa của @def:mcin-randomized-rule với các trọng số $1/n$. Mỗi nút của nó có phân phối đều trên $[0, 1)^d$, và các nút giữ một cấu trúc có độ lệch thấp.
:::

Phép dịch chuyển mọi điểm theo cùng một vectơ trên xuyến, nên nó đưa một dàn thành một bản dịch của chính dàn đó. Độ lệch có thể thay đổi, vì các hộp có đỉnh tại $0$ không di chuyển cùng các điểm, nhưng dàn đối ngẫu và công thức sai số vẫn giữ nguyên. @exr:qmcd-shift-structure yêu cầu bạn kiểm tra điều này.

::: proposition prop:qmcd-random-shift (Các quy tắc dàn được dịch) {lean="none: not in Mathlib"}
Cho $f \in L^2([0, 1]^d)$, cho $P$ là một tập điểm bất kỳ và cho $\Delta$ có phân phối đều trên $[0, 1)^d$.

1. Mỗi điểm $\{x_i + \Delta\}$ có phân phối đều trên $[0, 1)^d$, nên $\mathbb{E} \, Q_n^\Delta(f) = \pi(f)$.
2. Nếu $P$ là một dàn hạng 1 với dàn đối ngẫu $L^\perp$, và $f(x) = \sum_h \hat{f}(h) e^{2 \pi i h \cdot x}$ trên $[0, 1]^d$ với $\sum_h \lvert \hat{f}(h) \rvert < \infty$, thì $\operatorname{Var} Q_n^\Delta(f) = \sum_{h \in L^\perp \setminus \{0\}} \lvert \hat{f}(h) \rvert^2$.
3. Cho $\Delta_1, \dots, \Delta_q$ độc lập và có phân phối đều, với $q \ge 2$, đặt $Q_k = Q_n^{\Delta_k}(f)$ và cho $\bar{Q}$ là trung bình của chúng. Khi đó $\mathbb{E} \bar{Q} = \pi(f)$, và $\frac{1}{q(q-1)} \sum_{k=1}^q (Q_k - \bar{Q})^2$ có kỳ vọng bằng $\operatorname{Var} \bar{Q}$.
:::

::: proof
1. Cố định $x \in [0, 1)^d$. Ánh xạ $\Delta \mapsto \{x + \Delta\}$ là một phép tịnh tiến của xuyến, nên nó bảo toàn độ đo Lebesgue, và $\{x + \Delta\}$ có phân phối đều. Do đó mỗi số hạng của $Q_n^\Delta(f)$ có kỳ vọng $\pi(f)$.

2. Chuỗi của $f$ tuần hoàn chu kỳ 1 theo mỗi tọa độ, nên $f(\{x_k + \Delta\}) = \sum_h \hat{f}(h) e^{2 \pi i h \cdot x_k} e^{2 \pi i h \cdot \Delta}$. Lấy trung bình theo $k$. Theo @prop:qmcd-character-sum, $\frac{1}{n} \sum_{k<n} e^{2 \pi i h \cdot x_k}$ bằng $1$ trên $L^\perp$ và bằng $0$ ở những nơi khác, và $\hat{f}(0) = \pi(f)$, nên

   $$ Q_n^\Delta(f) - \pi(f) = \sum_{h \in L^\perp \setminus \{0\}} \hat{f}(h) e^{2 \pi i h \cdot \Delta} . $$

   Chuỗi này hội tụ tuyệt đối và đều theo $\Delta$, và chuỗi kép của bình phương môđun của nó cũng vậy. Lấy tích phân bình phương môđun theo $\Delta$ từng số hạng. Vì $\int_{[0,1]^d} e^{2 \pi i (h - h') \cdot \Delta} \, d\Delta$ bằng $1$ khi $h = h'$ và bằng $0$ trong trường hợp còn lại, nên $\operatorname{Var} Q_n^\Delta(f) = \sum_{h \in L^\perp \setminus \{0\}} \lvert \hat{f}(h) \rvert^2$.

3. Các $Q_k$ là các bản sao độc lập của $Q_n^\Delta(f)$, có kỳ vọng $\pi(f)$ theo phần 1 và có một phương sai $v$. Vậy $\mathbb{E} \bar{Q} = \pi(f)$ và $\operatorname{Var} \bar{Q} = v/q$. Ngoài ra $\sum_k (Q_k - \bar{Q})^2 = \sum_k (Q_k - \pi(f))^2 - q (\bar{Q} - \pi(f))^2$ có kỳ vọng $q v - v = (q - 1) v$. Chia cho $q(q - 1)$.
:::

Hãy so sánh phần 2 với Monte Carlo thô với $n$ điểm. Theo cùng tính trực chuẩn đó, phương sai của Monte Carlo thô với cùng hàm $f$ là $\frac{1}{n} \sum_{h \ne 0} \lvert \hat{f}(h) \rvert^2$. Dàn bỏ đi mọi tần số ngoài $L^\perp$, và chịu trọng số đầy đủ $1$ trên các tần số trong $L^\perp$. Với một hàm trơn $f$ và một dàn tốt, phần bị bỏ đi gần như là toàn bộ phương sai.

## Mười phép dịch của một dàn

Lấy hàm $h_5(x) = \prod_{j \le 5} e^{x_j}/(e - 1)$ của @eq:mcin-exp-product, có tích phân bằng 1, và $n = 1021$. Chương trình dựng $z = (1, 374, 428, 453, 240)$ bằng cách dựng của @sec:qmcd-lattice với $\alpha = 1$ và $\gamma_j = 1/j^2$. Nó rút $q = 10$ phép dịch với hạt giống $(2026, 5)$. Mười ước lượng là

$$ \begin{aligned} &0.996353, \ 1.003269, \ 1.000241, \ 1.000452, \ 0.997650, \\ &0.997934, \ 1.001079, \ 1.002172, \ 0.998453, \ 0.998325 . \end{aligned} $$

Trung bình của chúng là $\bar{Q} = 0.9995929$, và phần 3 cho sai số chuẩn $6.95 \cdot 10^{-4}$. Khoảng tin cậy của @thm:mcin-clt-interval với phân vị chuẩn 1.96 là $[0.9982309, 1.0009550]$. Nó chứa giá trị đúng; sai số là $-4.07 \cdot 10^{-4}$. Với chỉ mười ước lượng, phân vị chuẩn chỉ là một chỉ dẫn thô, nên hãy coi khoảng này là gần đúng.

Monte Carlo thô với cùng khối lượng tính toán, $N = 10 \cdot 1021 = 10210$ điểm và hạt giống $(2026, 6)$, cho $1.004738$ với sai số chuẩn $6.87 \cdot 10^{-3}$, lớn hơn $9.9$ lần. Vậy Monte Carlo cần nhiều điểm hơn khoảng $9.9^2 \approx 98$ lần, mặc dù $h_5$ không tuần hoàn nên dàn không đạt được bậc cao của nó.

@fig:qmcd-error-decay lặp lại phép so sánh với nhiều giá trị $n$. Các sai số Halton và sai số dàn giảm với tốc độ gần $n^{-1}$, so với $n^{-1/2}$ của Monte Carlo.

::: figure fig:qmcd-error-decay {fig=c13-qmcd-error-decay width=0.75}
Các sai số với $h_5$ theo $n$, trên thang lôgarit. Monte Carlo: căn sai số bình phương trung bình chính xác $\sigma/\sqrt{n}$. Halton: sai số tuyệt đối của $n$ điểm Halton đầu tiên. Dàn: sai số chuẩn của mười phép dịch ngẫu nhiên của quy tắc dàn theo cách dựng từng thành phần với $n$ nguyên tố. Các đường nét đứt có hệ số góc $-1/2$ và $-1$.
:::

## Lưới xáo trộn

Nói chung, ảnh của một lưới qua một phép dịch ngẫu nhiên không phải là một lưới: phép dịch đưa các điểm qua biên của các khoảng sơ cấp. Owen [@owen1995] đề xuất một cách ngẫu nhiên hóa giữ được tính chất lưới. Ta theo cách mô tả của [@dick2013, Section 2.10].

::: definition def:qmcd-scrambled-net (Lưới xáo trộn) {lean="none: not in Mathlib"}
Viết mỗi tọa độ của một điểm $x \in [0, 1)^d$ trong cơ số $b$ dưới dạng $x_j = \sum_{k \ge 1} x_{j,k} b^{-k}$. Phép xáo trộn Owen biến $x$ thành $y$ với các chữ số

$$ y_{j,1} = \sigma_j(x_{j,1}) , \qquad y_{j,k} = \sigma_{j, x_{j,1} \dots x_{j,k-1}}(x_{j,k}) \ \ (k \ge 2) , $$

trong đó các $\sigma$ là các hoán vị của $\{0, \dots, b - 1\}$, độc lập và có phân phối đều. Cùng các hoán vị đó tác động lên mọi điểm. Ta gọi ảnh của một lưới $(t, m, d)$ trong cơ số $b$ là một **lưới xáo trộn** (scrambled net).
:::

Trong cơ số 2, mỗi hoán vị đổi chỗ hai nửa của một khoảng hoặc giữ nguyên. $k$ chữ số đầu của $y_j$ chỉ phụ thuộc vào $k$ chữ số đầu của $x_j$, và chúng là một song ánh của các chữ số đó. Vậy phép xáo trộn hoán vị các khoảng sơ cấp của mỗi dạng, và với xác suất 1, lưới xáo trộn lại là một lưới $(t, m, d)$ [@dick2013, Section 2.10]. Mỗi điểm sau khi xáo trộn có phân phối đều trên $[0, 1)^d$ [@dick2013, Proposition 6.18], nên quy tắc không chệch, và các phép xáo trộn độc lập cho một ước lượng của sai số, như trong phần 3 của @prop:qmcd-random-shift.

Lấy một lưới $(0, m, d)$ và các khoảng sơ cấp $[c b^{-m}, (c + 1) b^{-m})$ theo một tọa độ $j$, với $[0, 1)$ theo các tọa độ khác. Mỗi khoảng chứa đúng một điểm. Vậy một lưới $(0, m, d)$ xáo trộn có sự phân tầng của một mẫu siêu lập phương Latin (Chương 3, Mục 3.6): theo mỗi tọa độ, nó đặt một điểm vào mỗi khoảng có độ dài $1/n$. Về phân phối, nó không phải là một mẫu siêu lập phương Latin, vì nó còn giữ tính chất lưới trên các khoảng sơ cấp khác. Ngược lại, lấy mẫu siêu lập phương Latin là phép cầu phương bằng lưới xáo trộn dựng từ một lưới $(0, 1, d)$ trong cơ số $n$ [@owen1997b].

Phương sai của một lưới xáo trộn có một lý thuyết đầy đủ, do Owen [@owen1997a; @owen1997b]. Ta phát biểu ba kết quả từ bài tổng quan của Dick, Kuo và Sloan. Cho $\sigma^2(f)$ là phương sai của $f$ theo $\pi$, cho $n = b^m$, và cho $\hat{Q}$ là quy tắc trên một lưới chữ số $(t, m, d)$ xáo trộn trong cơ số $b$.

1. Với mọi $f \in L^2$, $\operatorname{Var} \hat{Q} \le b^t \big( \frac{b + 1}{b - 1} \big)^d \sigma^2(f)/n$. Điều này suy ra từ [@dick2013, Theorem 6.22]. Định lý đó chặn phương sai bằng thừa số này chia cho $n$, nhân với phần của $\sigma^2(f)$ nằm trên các tần số Walsh $\ell \in \mathbb{N}_0^d$ có $\lvert \ell \rvert_1 > m - t$.
2. Với mọi $f \in L^2$, $n \operatorname{Var} \hat{Q} \to 0$ khi $m \to \infty$ [@dick2013, after Theorem 6.22]. Vậy khi $n$ lớn, lưới xáo trộn tốt hơn Monte Carlo với mọi $f$ bình phương khả tích.
3. Nếu các đạo hàm riêng hỗn hợp $\partial^u f$ liên tục với mọi $u \subseteq \{1, \dots, d\}$, thì $\operatorname{Var} \hat{Q} \le C_f \, n^{-3} (\log n)^{d - 1}$, với một hằng số $C_f$ phụ thuộc vào $f$, $b$, $t$ và $d$ [@dick2013, Theorem 6.25 with $\alpha = 1$]. Vậy căn sai số bình phương trung bình là $O(n^{-3/2} (\log n)^{(d-1)/2})$ [@owen1997a].

Trong cơ số 2, thừa số của mục 1 là $2^t 3^d$. Vậy khi $d = 20$, cam kết của mục 1 cho phép phương sai vượt phương sai Monte Carlo hơn $3 \cdot 10^9$ lần. Các hàm dưới dấu tích phân thực tế hiếm khi đến gần cận này. Phép xáo trộn Owen cần nhiều hoán vị; các phiên bản rẻ hơn dùng ma trận ngẫu nhiên giữ được các tính chất chính của nó [@dick2013, Section 6.12].

::: check chk:qmcd-randomized

1. Vì sao ta không thể ước lượng sai số của một quy tắc dàn được dịch bằng phương sai mẫu của $n$ giá trị hàm của nó?
2. Trong ví dụ, mười phép dịch dùng bao nhiêu giá trị hàm, và lần chạy Monte Carlo dùng bao nhiêu giá trị hàm?
3. Vì sao một phép dịch ngẫu nhiên không giữ tính chất lưới, còn phép xáo trộn Owen thì giữ?
:::
