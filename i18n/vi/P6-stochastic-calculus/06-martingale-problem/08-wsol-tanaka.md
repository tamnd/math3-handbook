---
title: Ví dụ Tanaka
source: content/P6-stochastic-calculus/06-martingale-problem/08-wsol-tanaka.md
source_hash: "015e6a53"
translator: agent
reviewed_by: ""
---

Ta trở lại phương trình của Mục 6.1 với các công cụ của chương này. Nó tách các khái niệm của các Mục 6.2 và 6.3: có một nghiệm yếu và phân phối của nó là duy nhất, nhưng hai nghiệm trên cùng một không gian với cùng một chuyển động Brown có thể khác nhau. Theo @thm:wsol-yamada-watanabe, khi đó tính duy nhất theo quỹ đạo phải không đúng, và ở đây nó không đúng theo cách đơn giản nhất.

::: proposition prop:wsol-tanaka (Phương trình Tanaka)
Với phương trình $dX_t = \operatorname{sgn}(X_t) \, dB_t$ có $X_0 = 0$ của @eq:wsol-tanaka:
1. có một nghiệm yếu;
2. có tính duy nhất theo phân phối, và mọi nghiệm đều là chuyển động Brown;
3. nếu $(X, B)$ là một nghiệm thì $(-X, B)$ cũng là một nghiệm, và không có tính duy nhất theo quỹ đạo.
:::

::: proof
*Phần 1.* Cho $X$ là một chuyển động Brown trên một không gian thỏa mãn các điều kiện thông thường, và đặt $B = \int \operatorname{sgn}(X) \, dX$. Khi đó $B$ là một martingale địa phương liên tục với $\langle B \rangle_t = \int_0^t \operatorname{sgn}(X_s)^2 \, ds = t$, nên nó là một chuyển động Brown theo @thm:bdg-levy. Theo @eq:itoi-associativity, $\int_0^t \operatorname{sgn}(X_s) \, dB_s = \int_0^t \operatorname{sgn}(X_s)^2 \, dX_s = X_t$. Vậy $X$ thích nghi, $X_0 = 0$, và $(X, B)$ là một nghiệm yếu theo nghĩa của @def:wsol-weak-solution.

*Phần 2.* Cho $(X, B)$ là một nghiệm bất kỳ. Khi đó $X = \int \operatorname{sgn}(X) \, dB$ là một martingale địa phương liên tục với $X_0 = 0$ và $\langle X \rangle_t = t$ (@prop:itoi-stopping). Theo @thm:bdg-levy, nó là một chuyển động Brown, nên phân phối của nó là $\mathbb{W}$ với mọi nghiệm.

*Phần 3.* Với $\operatorname{sgn}(0) = -1$, ta có $\operatorname{sgn}(-y) = -\operatorname{sgn}(y) - 2 \cdot \mathbf{1}_{\{y = 0\}}$ với mọi $y$: khi $y \ne 0$ hàm chỉ tiêu bằng $0$, và khi $y = 0$ cả hai vế đều bằng $-1$. Do đó
$$ \int_0^t \operatorname{sgn}(-X_s) \, dB_s = -X_t - 2 \int_0^t \mathbf{1}_{\{X_s = 0\}} \, dB_s . $$
Tích phân cuối cùng là một martingale địa phương liên tục với móc $\int_0^t \mathbf{1}_{\{X_s = 0\}} \, ds$. Theo Phần 2, $X_s$ có phân phối chuẩn với phương sai $s$, nên $\mathbb{P}(X_s = 0) = 0$ với $s > 0$, và theo @thm:fub-fubini, móc có trung bình $0$. Vậy móc bằng $0$, và tích phân bằng $0$ theo @cor:qvs-bracket-zero. Do đó $-X_t = \int_0^t \operatorname{sgn}(-X_s) \, dB_s$, và $(-X, B)$ là một nghiệm trên cùng một không gian với cùng một chuyển động Brown. Vì $\mathbb{P}(X_1 = 0) = 0$, hai nghiệm này khác nhau, và không có tính duy nhất theo quỹ đạo.
:::

Vậy tính duy nhất theo phân phối không kéo theo tính duy nhất theo quỹ đạo, và không thể đảo ngược bước của @thm:wsol-yamada-watanabe đi từ tính duy nhất theo quỹ đạo đến tính duy nhất theo phân phối. Trên lưới, ta nhìn thấy được phép phản xạ. Với quỹ đạo của @ex:wsol-tanaka-path, các tổng trái của $\operatorname{sgn}(X) \, dX$ và của $\operatorname{sgn}(-X) \, d(-X)$ trùng nhau ở mọi bước có $X_{t_k} \ne 0$. Ở bước đầu tiên $X_0 = 0$, nơi cả hai dấu đều là $-1$, các bước là $-X_h$ và $X_h$. Vậy hai quỹ đạo của $B$ trên lưới lệch nhau một hằng số $2 X_h = 0.0474$ sau bước đầu tiên, và khoảng lệch này dần tới $0$ khi bước dần tới không. @fig:wsol-reflection vẽ cả hai quỹ đạo.

::: figure fig:wsol-reflection {fig=p6-wsol-reflection width=0.95 panels=2}
(a) Quỹ đạo $X$ của @ex:wsol-tanaka-path (nét liền) và ảnh phản xạ $-X$ của nó (nét đứt). (b) Các tổng trái của $\operatorname{sgn}(X) \, dX$ (nét liền) và của $\operatorname{sgn}(-X) \, d(-X)$ (nét đứt). Chúng chỉ khác nhau ở bước đầu tiên, với độ lệch $2 X_h = 0.0474$. Trong giới hạn, cả hai nghiệm có cùng một chuyển động Brown $B$.
:::

Có thể kiểm tra trên mẫu bước dùng định lý Lévy của Phần 1. Với bộ sinh của `examples/P6/weaksolutions` và hạt giống $61$, $20000$ quỹ đạo của $X$ với $500$ bước trên $[0, 1]$ cho các giá trị của $B_1$ có trung bình $-0.0041$ (sai số chuẩn $0.0071$) và phương sai $1.0003$ (sai số chuẩn $0.0100$). Tỉ lệ có $B_1 \le 1$ là $0.8444$, so với $\Phi(1) = 0.8413$. Cả ba đều phù hợp với phân phối $N(0, 1)$ của một chuyển động Brown tại thời điểm $1$. Vì các dấu được lấy ở đầu mút trái của mỗi bước, $B_1$ trên lưới có phân phối đúng bằng $N(0, 1)$, nên phép thử này kiểm tra mã chương trình nhiều hơn là kiểm tra định lý.

Phần 3 cho thấy $B$ không phân biệt được $X$ với $-X$. Một điều mạnh hơn cũng đúng. Trong Mục 9.7, công thức Tanaka cho $\lvert X \rvert$ viết $B$ thành một hàm của quỹ đạo $\lvert X \rvert$. Khi đó bộ lọc của $B$ nằm trong bộ lọc của $\lvert X \rvert$, và dấu của $X$ không thể là một hàm của $B$. Vậy không nghiệm nào của @eq:wsol-tanaka, trên bất kỳ không gian nào, thích nghi với bộ lọc đầy đủ hóa của $B$. Engelbert và Schmidt đã tìm ra những phương trình $dX_t = \sigma(X_t) \, dB_t$ nào trong trường hợp một chiều có nghiệm yếu và những phương trình nào có phân phối duy nhất, theo các không điểm của $\sigma$ và tính khả tích địa phương của $\sigma^{-2}$ [@engelbertschmidt1985]. Phương trình Tanaka là trường hợp đơn giản nhất trong đó có một nghiệm, duy nhất theo phân phối, nhưng nghiệm này không phải là một hàm của $B$.

::: check chk:wsol-tanaka
1. $(-X, B)$ có giải phương trình không nếu ta dùng quy ước $\operatorname{sgn}(0) = 0$? Khi đó $X \equiv 0$ có phải là một nghiệm không?
2. Vì sao Phần 2 không cần điều kiện nào trên không gian xác suất?
:::
