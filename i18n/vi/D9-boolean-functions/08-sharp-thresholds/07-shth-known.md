---
title: "Những gì đã được chứng minh và những gì còn mở"
source: content/D9-boolean-functions/08-sharp-thresholds/07-shth-known.md
source_hash: "3b6cb546"
translator: agent
reviewed_by: ""
---

Có hai câu hỏi đứng cạnh câu hỏi về độ rộng của một cửa sổ: cửa sổ nằm ở đâu, và một hàm có tổng độ ảnh hưởng nhỏ trông như thế nào. Mục này tập hợp những gì đã được chứng minh và những gì còn mở. Các khẳng định có thể thay đổi đều có ghi ngày, và chúng tôi đã kiểm tra chúng vào ngày 29 tháng 12 năm 2026.

## Cửa sổ nằm ở đâu

Định lý Park-Pham xác định vị trí của $p_c$: $p_c \le 16 \, q \, (\lfloor \log_2 \ell \rfloor + 1)$, trong đó $q$ là ngưỡng kỳ vọng của @def:kkc-cover và $\ell$ là kích thước lớn nhất của một phần tử tối tiểu (@thm:kkc-park-pham). Định lý không nói gì về độ rộng của cửa sổ. Hai loại kết quả trả lời những câu hỏi khác nhau, và một tính chất có thể cần cả hai.

Chu trình Hamilton cho thấy điều này. Từ định lý Park-Pham, D4 được $p_c \le 32 e (\lfloor \log_2 n \rfloor + 1)/(n - 1)$ (@thm:kkc-hamilton). D4 cũng phát biểu giới hạn chính xác, không chứng minh: tại $p = (\ln n + \ln \ln n + d)/n$, xác suất để có một chu trình Hamilton dần tới $e^{-e^{-d}}$ (@prop:gnp-hamilton). Như với tính liên thông trong @sec:shth-coarse, điều này cho $W(\varepsilon) \ln n/p_c \to d_{1 - \varepsilon} - d_\varepsilon$, một ngưỡng sắc. @thm:shth-friedgut-kalai không chỉ ra được điều này, vì $\ln(1/p_c)/\ln N \to \frac{1}{2}$.

Các đồ thị nhỏ che khuất hiệu ứng này. Trên $6$ đỉnh, $10078$ trong số $2^{15}$ đồ thị có một chu trình Hamilton. Một phép đếm chính xác cho $p_c = 0.5756$ và $W(0.1) = 0.3697$, nên $W(0.1)/\lambda_c = 0.87$ (@exr:shth-hamilton-six). Phải có $n$ lớn thì bạn mới thấy được một cửa sổ co lại như $1/\ln n$.

D4 thuật lại một bản thảo của OpenAI, đề ngày 23 tháng 9 năm 2026 [@openai2026]. Bản thảo tuyên bố một chứng minh của một giả thuyết của Talagrand về một dạng phân số của $q$, với một chứng minh hình thức bằng Lean. D4 ghi chú rằng bản thảo chưa được bình duyệt, và chương này không dùng đến nó (@sec:kkc-open).

## Các hàm toàn cục (global functions)

Với $p$ nhỏ, chứng minh của @thm:shth-kkl yếu đi. Nguyên nhân là bất đẳng thức siêu co: @prop:hypc-biased-noise cần $\rho \le \lambda^{1/4}/2$, và $\lambda = p$ nhỏ. Mất mát này không thể tránh được nếu ta đòi hỏi bất đẳng thức đúng với mọi hàm. Với hàm độc tài $F(x) = x_1$, $\lVert F \rVert_2 = \sqrt{p}$ và $T_\rho F \ge \rho x_1$, nên $\lVert T_\rho F \rVert_4 \ge \rho \, p^{1/4}$. Do đó $\lVert T_\rho F \rVert_4 \le \lVert F \rVert_2$ buộc $\rho \le p^{1/4}$ [@keevashlifshitzlongminzer2023].

Keevash, Lifshitz, Long và Minzer tránh được mất mát này với các hàm mà không tập tọa độ nhỏ nào điều khiển. Với $f \colon \{0, 1\}^n \to \mathbb{R}$ và $S \subseteq [n]$, cho $f_{S \to x}$ là $f$ với các tọa độ trong $S$ được cố định bằng $x \in \{0, 1\}^S$. *Độ ảnh hưởng suy rộng* (generalised influence) của họ là
$$ I_S(f) = \mathbb{E}_{\mu_p}\Big[\Big(\sum_{x \in \{0, 1\}^S} (-1)^{|S| - |x|} f_{S \to x}\Big)^2\Big] . $$
Với $S = \{i\}$ và $f = 1_A$, số này là $\operatorname{Inf}_i^{(p)}[A]$. Hàm $f$ có *các độ ảnh hưởng suy rộng $\beta$-nhỏ* nếu $I_S(f) \le \beta \, \mathbb{E}[f^2]$ với mọi $S \subseteq [n]$. Tập $S = \emptyset$ cũng được tính và $I_\emptyset(f) = \mathbb{E}[f^2]$, nên $\beta \ge 1$ trừ khi $f = 0$. *Nhỏ* nghĩa là $\beta$ không tăng khi $p \to 0$. Định lý 1.3 của họ nói: nếu $0 < p \le \frac{1}{2}$ và $f$ có các độ ảnh hưởng suy rộng $\beta$-nhỏ, thì $\lVert T_{1/5} f \rVert_4 \le \beta^{1/4} \lVert f \rVert_2$ [@keevashlifshitzlongminzer2023]. Toán tử $T_\rho$ của họ là toán tử nhiễu của Chương 6, và hệ số $\frac{1}{5}$ không phụ thuộc vào $p$.

Từ đó họ cũng thu được một cận trên cho $p_c$ với các tập trên mà không tập tọa độ nhỏ nào điều khiển (Định lý 1.6 của họ). Ta không phát biểu dạng chính xác của nó, và ta không chứng minh các kết quả này.

## Giả thuyết Friedgut

Friedgut đưa ra giả thuyết rằng @thm:shth-friedgut đúng với mọi hàm đơn điệu, không chỉ với các tính chất đồ thị. Sách của O'Donnell phát biểu giả thuyết ở dạng này và chỉ ra rằng không thể bỏ điều kiện đơn điệu [@odonnell2014, Section 10.5 and Exercise 10.38].

Liu và Meng đã đăng một bản thảo, arXiv:2609.00240, tuyên bố một chứng minh; phiên bản 2 đề ngày 6 tháng 11 năm 2026 [@liumeng2026]. Định lý 1.2 của họ nói như sau. Có một hằng số tuyệt đối $C$ với tính chất sau. Cho $n \ge 1$, $K > 0$, $0 < p \le \frac{1}{2}$ và $0 < \varepsilon < 1$, và cho $A$ là một tập trên với $2p(1 - p) \, \mathbf{I}^{(p)}[A] \le K$. Khi đó có một công thức DNF đơn điệu $g$ có độ rộng nhiều nhất là $\exp(C(K + 1)^2/\varepsilon^2)$ với $\mu_p(A \mathbin{\triangle} \{g = 1\}) \le \varepsilon$. Họ viết rằng từ đó, một phép quy về cho trường hợp $p$ lớn cho ta giả thuyết với mọi $p$. Họ cũng thông báo một bản hình thức hóa bằng Lean của Định lý 1.2 và của giả thuyết. Vào ngày kiểm tra, bản thảo chưa được bình duyệt, và chúng tôi không kiểm tra chứng minh của nó cũng như mã Lean.

Chương này dùng độ ảnh hưởng của từng tọa độ một, và tổng của chúng. Chương 9 hỏi một hàm trông như thế nào khi mọi độ ảnh hưởng của nó đồng thời nhỏ.

::: check chk:shth-known

1. Vì sao @thm:shth-friedgut-kalai không quyết định được chu trình Hamilton có ngưỡng sắc hay không?
2. Cho $F(x) = x_1$ trên $\{0, 1\}^n$ theo $\mu_p$. Tìm chính xác $T_\rho F$, và chỉ ra rằng $\lVert T_\rho F \rVert_4 > \lVert F \rVert_2$ khi $\rho > p^{1/4}$.
3. Liu và Meng giả thiết $2p(1 - p) \, \mathbf{I}^{(p)}[A] \le K$. Viết điều kiện này bằng tổng độ ảnh hưởng của O'Donnell.
:::
