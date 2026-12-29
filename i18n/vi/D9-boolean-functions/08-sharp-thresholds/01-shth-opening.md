---
title: "Một tính chất xuất hiện nhanh đến mức nào"
source: content/D9-boolean-functions/08-sharp-thresholds/01-shth-opening.md
source_hash: "e9f80505"
translator: agent
reviewed_by: ""
---

Lấy đồ thị ngẫu nhiên $G(n, p)$ của @def:gnp-model trên $n = 100$ đỉnh. Mỗi cặp trong $\binom{100}{2} = 4950$ cặp đỉnh là một cạnh với xác suất $p$, độc lập với các cặp khác. Hai tính chất đồ thị trở nên dễ xảy ra hơn khi $p$ tăng: đồ thị chứa một tam giác, và đồ thị liên thông. Ta hỏi mỗi tính chất xuất hiện nhanh đến mức nào.

Một chương trình trả lời câu hỏi này bằng thực nghiệm. Nó gán cho mỗi cặp một số $U$ có phân phối đều trên $[0, 1]$, và lấy các cặp có $U \le p$ làm cạnh. Với mỗi $p$, ta được $G(n, p)$, và đồ thị lớn dần khi $p$ tăng, như trong @prop:gnp-monotone-coupling. Vậy mỗi mẫu có một giá trị $p$ nhỏ nhất mà tại đó nó chứa một tam giác, và một giá trị $p$ nhỏ nhất mà tại đó nó liên thông. Chương trình lấy $1000$ mẫu cho mỗi $n$ và sắp xếp các giá trị này.

Với $n = 100$, trung vị của giá trị thứ nhất là $1.62/n$. Một phần mười số mẫu có tam giác trước $0.87/n$, và chín phần mười số mẫu có tam giác trước $2.47/n$. Vậy xác suất tăng từ $0.1$ lên $0.9$ trên một khoảng dài bằng trung vị: tỉ số của hai độ dài là $0.99$. Với tính liên thông, trung vị là $(\ln n + 0.34)/n$, và tỉ số là $0.62$. Với $n = 20$, $100$ và $500$, các tỉ số là $1.07$, $0.99$ và $0.94$ với tam giác, và $0.83$, $0.62$ và $0.45$ với tính liên thông. @fig:shth-curves cho thấy sáu đường cong, với $p$ chia cho trung vị.

Khi $n$ tăng, các đường cong của tam giác dần tới một đường cong, và trong @sec:shth-coarse ta chứng minh rằng tỉ số dần tới $0.958$. Các đường cong của tính liên thông dốc dần, và với $n$ lớn, tỉ số của chúng xấp xỉ $3.08/\ln n$. Chương này hỏi những tính chất nào có dáng điệu giống tính chất thứ hai, và vì sao.

## Bit lệch và tập trên

Đồ thị có một bit cho mỗi cặp: $1$ nếu cặp là một cạnh và $0$ nếu cặp không là cạnh. Vậy ta làm việc trên hình lập phương $\{0, 1\}^n$, trong đó mỗi bit bằng $1$ với xác suất $p$. Ta đồng nhất một điểm $x$ với tập $\{ i : x_i = 1 \}$ các vị trí số một của nó. Khi đó độ đo trên $\{0, 1\}^n$ là độ đo tích $\mu_p$ của @eq:corr-product với mọi $p_i = p$, và

$$ \mu_p(A) = \sum_{x \in A} p^{\lvert x \rvert} (1 - p)^{n - \lvert x \rvert} \qquad \text{với } A \subseteq \{0, 1\}^n , $$

trong đó $\lvert x \rvert$ là số các số một trong $x$. Với $p = 0$, độ đo dồn toàn bộ khối lượng vào điểm $0 = (0, \dots, 0)$, và với $p = 1$, vào điểm $1 = (1, \dots, 1)$. Ta viết $x \le y$ khi $x_i \le y_i$ với mỗi $i$. Tập $A$ là một [[up-set|tập trên]] nếu $x \in A$ và $x \le y$ kéo theo $y \in A$. Trong ngôn ngữ tập hợp, đây là @def:corr-up-set. Một tính chất đồ thị mà việc thêm cạnh không thể phá vỡ, như “chứa một tam giác” hay “liên thông”, là một tập trên trên hình lập phương của $\binom{n}{2}$ cặp (@def:gnp-monotone).

Một tập trên $A$ là *không tầm thường* nếu $A \ne \emptyset$ và $A \ne \{0, 1\}^n$. Khi đó $1 \in A$, vì $A$ có một điểm $x$ và $x \le 1$. Ngoài ra $0 \notin A$, vì có một $y$ không thuộc $A$ và $0 \le y$. Vậy $\mu_0(A) = 0$ và $\mu_1(A) = 1$. Chương 12 của D4 chứng minh, bằng một phép ghép cặp, rằng $p \mapsto \mu_p(A)$ là một đa thức tăng ngặt trên $[0, 1]$ (@sec:kkc-opening). Do đó nó nhận mỗi giá trị $t \in [0, 1]$ tại đúng một điểm. Từ đó có xác suất tới hạn của @def:kkc-critical và các điểm sau.

::: definition def:shth-window (Các điểm $p_t$ và cửa sổ) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A \subseteq \{0, 1\}^n$ là một tập trên không tầm thường. Với $0 < t < 1$, cho $p_t(A)$ là số $p \in (0, 1)$ duy nhất có $\mu_p(A) = t$. *Xác suất tới hạn* là $p_c(A) = p_{1/2}(A)$, và ta đặt $\lambda_c(A) = \min(p_c(A), 1 - p_c(A))$. Với $0 < \varepsilon < \frac{1}{2}$, *cửa sổ* của $A$ là

$$ W_A(\varepsilon) = p_{1 - \varepsilon}(A) - p_\varepsilon(A) . $$
:::

Khi tập đã rõ, ta viết $p_t$, $p_c$, $\lambda_c$ và $W(\varepsilon)$. Vì $\mu_p(A)$ tăng, $p_\varepsilon < p_c < p_{1 - \varepsilon}$, và $W(\varepsilon) > 0$. Giá trị $\varepsilon = 0.1$ là giá trị của thực nghiệm trên. @fig:shth-window cho thấy ba điểm này với một tập trên trên $16$ bit.

::: figure fig:shth-window {fig=d9-shth-window width=0.85}
Xác suất $\mu_p(A)$ với tập trên $A$ gồm các điểm của $\{0, 1\}^{16}$ có $4$ số một liên tiếp trên một vòng tròn. Bit $16$ đứng cạnh bit $1$. Tập này có $29217$ điểm. Các đường chấm đánh dấu các mức $0.1$, $0.5$ và $0.9$. Chúng cắt đường cong tại $p_{0.1} = 0.3103$, $p_c = 0.5228$ và $p_{0.9} = 0.7209$, nên $W(0.1) = 0.4106$.
:::

::: example ex:shth-dictator-or (Một hàm độc tài và hàm OR)
Cho $A = \{ x : x_1 = 1 \}$, tức là hàm độc tài. Khi đó $\mu_p(A) = p$, nên $p_t = t$, $p_c = \frac{1}{2}$ và $W(\varepsilon) = 1 - 2\varepsilon$. Điều này đúng với mỗi $n \ge 1$, và cửa sổ không co lại.

Cho $A = \{ x : x \ne 0 \}$, tức là hàm OR của $n$ bit. Khi đó $\mu_p(A) = 1 - (1 - p)^n$, và từ $\mu_p(A) = t$ ta được $p_t = 1 - (1 - t)^{1/n}$. Vậy $p_c = 1 - 2^{-1/n}$ và $W(\varepsilon) = (1 - \varepsilon)^{1/n} - \varepsilon^{1/n}$. Với $a^{1/n} = e^{(\ln a)/n} = 1 + (\ln a)/n + O(1/n^2)$, ta được

$$ n p_c \to \ln 2 , \qquad n W(\varepsilon) \to \ln \frac{1 - \varepsilon}{\varepsilon} , \qquad \frac{W(\varepsilon)}{p_c} \to \frac{1}{\ln 2} \ln \frac{1 - \varepsilon}{\varepsilon} . $$

Cửa sổ dần tới $0$, nhưng $p_c$ cũng dần tới $0$ nhanh như vậy. Với $\varepsilon = 0.1$, giới hạn cuối cùng là $3.17$.
:::

Hàm OR cho thấy nên đo một cửa sổ như thế nào. Riêng độ dài của cửa sổ thì nói lên ít điều, vì chính $p_c$ có thể nhỏ. Vậy ta so sánh $W(\varepsilon)$ với $\lambda_c$. Khi $p_c \le \frac{1}{2}$, như với phần lớn các tính chất đồ thị, ta có $\lambda_c = p_c$. Theo cách đo này, ngưỡng của hàm OR không sắc, và ngưỡng của tam giác cũng vậy. Trong @sec:shth-friedgut-kalai, ta định nghĩa chính xác các từ *sắc* và *thô* cho các dãy tập trên.

## Kế hoạch của chương

@sec:shth-basis dựng cơ sở Fourier của hình lập phương với các bit lệch. @sec:shth-russo chứng minh công thức Margulis-Russo: đạo hàm của $\mu_p(A)$ là số kỳ vọng các tọa độ mà việc đổi giá trị của chúng đưa $x$ vào hoặc ra khỏi $A$. @sec:shth-kkl chứng minh định lý Kahn-Kalai-Linial cho các bit lệch, với cận siêu co của Chương 6 (@prop:hypc-biased-noise). @sec:shth-friedgut-kalai ghép hai kết quả. Nếu mọi tọa độ đóng vai trò như nhau đối với $A$, thì $W_A(\varepsilon)/\lambda_c$ không vượt quá một hằng số nhân với $\ln(1/\varepsilon) \ln(1/\lambda_c)/\ln n$. Vậy một tập trên như vậy có ngưỡng sắc nếu xác suất tới hạn của nó không quá nhỏ.

Cận này không phân biệt được tam giác với tính liên thông. @sec:shth-coarse phân biệt chúng, và phát biểu những điều đã biết về nguyên nhân: một ngưỡng thô đến từ cấu trúc địa phương, chẳng hạn một đồ thị con nhỏ. @sec:shth-known nêu những điều đã được chứng minh kể từ đó và những điều còn mở.

::: check chk:shth-opening

1. Cho $A = \{ x \in \{0, 1\}^n : x_1 = x_2 = 1 \}$ với $n \ge 2$. Tìm $p_t$, $p_c$ và $W(0.1)$.
2. Vì sao $\mu_p(A) = 0$ với mọi $p$ khi $A = \emptyset$, và vì sao @def:shth-window cần $A$ không tầm thường?
3. Với hàm OR của $n$ bit, tính $p_c$ và $W(0.1)/p_c$ khi $n = 10$, và so sánh với giới hạn $3.17$.
:::
