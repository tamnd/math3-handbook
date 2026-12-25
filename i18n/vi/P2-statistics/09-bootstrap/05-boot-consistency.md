---
title: Vì sao bootstrap hoạt động
source: content/P2-statistics/09-bootstrap/05-boot-consistency.md
source_hash: "088b2535"
translator: agent
reviewed_by: ""
---

Bootstrap thay $F$ bằng $F_n$ trong phân phối mẫu của một thống kê. Điều này an toàn khi phân phối mẫu phụ thuộc liên tục vào $F$ theo một nghĩa thích hợp, vì $F_n$ gần $F$. Mục này chứng minh rằng bootstrap của trung bình là vững: phân phối của nó tiến tới phân phối mẫu thật khi $n$ tăng. Sau đó mục này chỉ ra một thống kê mà bootstrap thất bại với mọi $n$.

## Trung bình

Cho $H_n(x) = P\big( \sqrt n (\bar X_n - \mu) \le x \big)$ là hàm phân phối của sai số đã chia tỉ lệ của trung bình. Ước lượng bootstrap của nó là
$$ \hat H_n(x) = P^*\big( \sqrt n (\bar X_n^* - \bar X_n) \le x \big) , $$
một hàm ngẫu nhiên, vì nó phụ thuộc vào dữ liệu $X_1, \dots, X_n$. Ta chứng minh rằng khoảng cách lớn nhất giữa hai hàm này tiến về 0.

::: theorem thm:boot-mean-consistent (Bootstrap của trung bình là vững) {lean="none: Mathlib không có định lý Berry và Esseen"}
Cho $X_1, X_2, \dots$ là i.i.d. với trung bình $\mu$, phương sai $\sigma^2 > 0$ và $\rho = E|X_1 - \mu|^3 < \infty$. Khi đó, hầu chắc chắn,
$$ \sup_{x \in \mathbb{R}} \big| \hat H_n(x) - H_n(x) \big| \to 0 . $$
:::

Chứng minh so sánh cả hai hàm với một hàm phân phối chuẩn. Nó dùng cận Berry-Esseen của P1 hai lần: một lần cho phân phối thật, và một lần cho phân phối $F_n$, khi biết dữ liệu. Ta cần một sự kiện về các phân phối chuẩn với các tỉ lệ khác nhau.

::: lemma lem:boot-normal-scale (Các phân phối chuẩn với tỉ lệ gần nhau)
Với $c > 0$, $\sup_u |\Phi(cu) - \Phi(u)| \le \dfrac{|c - 1|}{\min(1, c) \sqrt{2\pi e}}$.
:::

::: proof
Cố định $u \ne 0$. Theo định lý giá trị trung bình, $\Phi(cu) - \Phi(u) = (c - 1) u \, \varphi(\xi)$ với một $\xi$ nào đó nằm giữa $u$ và $cu$. Với $k = \min(1, c)$ ta có $|\xi| \ge k|u|$, nên $\varphi(\xi) \le \varphi(ku)$. Hàm $y \mapsto |y| \varphi(y)$ có giá trị lớn nhất $\varphi(1) = \frac{1}{\sqrt{2\pi e}}$ tại $y = \pm 1$. Vậy $|u| \varphi(ku) = \frac1k |ku| \varphi(ku) \le \frac{1}{k\sqrt{2\pi e}}$.
:::

::: lean lem:boot-normal-scale
:::

::: proof (Chứng minh định lý)
Cố định dữ liệu. Dưới $P^*$, các $X_j^*$ là i.i.d. từ $F_n$, với trung bình $\bar X_n$, phương sai $\hat\sigma_n^2$ và mômen trung tâm tuyệt đối bậc ba $\hat\rho_n = \frac1n \sum_i |X_i - \bar X_n|^3$. Khi $\hat\sigma_n > 0$, cận Berry-Esseen (@prop:berry-esseen) cho phân phối này cho
$$ \sup_y \Big| P^*\Big( \frac{\sqrt n (\bar X_n^* - \bar X_n)}{\hat\sigma_n} \le y \Big) - \Phi(y) \Big| \le \frac{C \hat\rho_n}{\hat\sigma_n^3 \sqrt n} . $$
Đặt $y = \frac{x}{\hat\sigma_n}$. Khi $x$ chạy trên $\mathbb{R}$ thì $y$ cũng vậy, nên $\sup_x |\hat H_n(x) - \Phi(\frac{x}{\hat\sigma_n})| \le \frac{C\hat\rho_n}{\hat\sigma_n^3 \sqrt n}$. Tương tự, cận cho phân phối thật cho $\sup_x |H_n(x) - \Phi(\frac{x}{\sigma})| \le \frac{C\rho}{\sigma^3 \sqrt n}$.

Bây giờ cho dữ liệu thay đổi. Theo luật mạnh số lớn (@thm:strong-law), $\hat\sigma_n^2 = \frac1n \sum_i X_i^2 - \bar X_n^2 \to \sigma^2$ hầu chắc chắn. Với $\hat\rho_n$, ta dùng bất đẳng thức tam giác cho chuẩn $\|a\| = \big( \frac1n \sum_i |a_i|^3 \big)^{1/3}$ trên $\mathbb{R}^n$, tức bất đẳng thức Minkowski. Với $a_i = X_i - \mu$ và vectơ hằng có các thành phần $\bar X_n - \mu$, nó cho
$$ \hat\rho_n^{1/3} \le \Big( \frac1n \sum_{i=1}^n |X_i - \mu|^3 \Big)^{1/3} + |\bar X_n - \mu| \to \rho^{1/3} + 0 $$
hầu chắc chắn, lại theo luật mạnh. Vậy $\hat\rho_n$ bị chặn, $\hat\sigma_n$ tách xa 0, và $\frac{C\hat\rho_n}{\hat\sigma_n^3\sqrt n} \to 0$ hầu chắc chắn.

Cuối cùng, đặt $u = \frac{x}{\sigma}$ và $c = \frac{\sigma}{\hat\sigma_n}$ trong @lem:boot-normal-scale. Vì $c \to 1$ hầu chắc chắn, $\sup_x |\Phi(\frac{x}{\hat\sigma_n}) - \Phi(\frac{x}{\sigma})| \to 0$. Theo bất đẳng thức tam giác, $\sup_x |\hat H_n(x) - H_n(x)|$ không vượt quá tổng của ba khoảng cách, và mỗi khoảng cách tiến về 0 hầu chắc chắn.
:::

Chứng minh cho một khoảng cách bậc $\frac{1}{\sqrt n}$, cùng bậc với sai số của xấp xỉ chuẩn. Một phân tích tinh hơn cho thấy bootstrap của trung bình chuẩn hóa Student làm tốt hơn xấp xỉ chuẩn với các phân phối lệch, điều này phù hợp với xác suất phủ của khoảng bootstrap-t ở @fig:boot-coverage. Ta không chứng minh điều này. @fig:boot-consistency so sánh hai hàm với các mẫu từ phân phối mũ.

::: figure fig:boot-consistency {fig=p2-boot-consistency width=0.82}
Hàm phân phối thật của $\sqrt n(\bar X_n - 1)$ với phân phối mũ có trung bình 1 (màu đen) và hàm phân phối bootstrap từ một mẫu, với $B = 4000$ (màu xanh lam), với $n = 10$, 50 và 250. Các khoảng cách theo chiều dọc lớn nhất vào khoảng 0.065, 0.038 và 0.010.
:::

## Giá trị lớn nhất

Cho $X_1, \dots, X_n$ có phân phối đều trên $(0, \theta)$. Giá trị lớn nhất $X_{(n)}$ ước lượng $\theta$, và sai số $\theta - X_{(n)}$ của nó có bậc $\frac1n$ (Chương 3). Bản sao bootstrap của sai số là $X_{(n)} - X_{(n)}^*$, trong đó $X_{(n)}^*$ là giá trị lớn nhất của một mẫu lấy lại.

::: theorem thm:boot-max-fails (Bootstrap của giá trị lớn nhất thất bại) {lean="none: thư viện này chỉ có xác suất để mẫu lặp lại giữ giá trị lớn nhất, chưa có sự so sánh với luật thật"}
Cho $X_1, \dots, X_n$ là i.i.d. có phân phối đều trên $(0, \theta)$. Với mọi mẫu có các giá trị phân biệt,
$$ P^*\big( X_{(n)}^* = X_{(n)} \big) = 1 - \Big( 1 - \frac1n \Big)^n \ge 1 - e^{-1} , $$
và xác suất này tiến tới $1 - e^{-1} \approx 0.632$. Phân phối thật của $n(\theta - X_{(n)})$ không có nguyên tử: với $0 \le t \le n\theta$,
$$ P\big( n(\theta - X_{(n)}) \le t \big) = 1 - \Big( 1 - \frac{t}{n\theta} \Big)^n \to 1 - e^{-t/\theta} . $$
Vậy hàm phân phối bootstrap của $n(X_{(n)} - X_{(n)}^*)$ khác hàm phân phối thật của $n(\theta - X_{(n)})$ ít nhất $1 - e^{-1}$ tại điểm 0, với mọi $n$.
:::

::: proof
Mẫu lấy lại bỏ sót giá trị dữ liệu lớn nhất khi và chỉ khi không chỉ số nào trong $n$ chỉ số độc lập $J_j$ trỏ tới nó. Mỗi chỉ số bỏ sót nó với xác suất $1 - \frac1n$, nên $P^*(X_{(n)}^* < X_{(n)}) = (1 - \frac1n)^n$. Vì $\ln(1 - u) \le -u$, ta có $(1 - \frac1n)^n \le e^{-1}$, và @lem:clt-exp-limit với $c_n = -1$ cho giới hạn $e^{-1}$.

Với phân phối thật, $n(\theta - X_{(n)}) > t$ khi và chỉ khi mọi $X_i < \theta - \frac tn$. Điều này có xác suất $(1 - \frac{t}{n\theta})^n$, và @lem:clt-exp-limit với $c_n = -\frac t\theta$ cho giới hạn. Tại $t = 0$, hàm phân phối thật bằng 0, trong khi hàm phân phối bootstrap bằng $P^*(X_{(n)}^* = X_{(n)}) \ge 1 - e^{-1}$.
:::

@fig:boot-max cho thấy bước nhảy tại 0 với một mẫu.

::: figure fig:boot-max {fig=p2-boot-max width=0.68}
Với một mẫu đều có $n = 50$ và $\theta = 1$: hàm phân phối bootstrap của $n(X_{(n)} - X_{(n)}^*)$, một hàm bậc thang có bước nhảy 0.636 tại 0, và hàm phân phối thật $1 - (1 - \frac tn)^n$ của $n(1 - X_{(n)})$.
:::

Sự thất bại có một nguyên nhân đơn giản. Phiếm hàm $T(F)$, đầu mút phải của giá của $F$, không phụ thuộc liên tục vào $F$: một khối lượng rất nhỏ ở xa bên phải làm nó thay đổi một lượng lớn. Phân phối bootstrap bám chặt vào giá trị dữ liệu lớn nhất. Có hai cách sửa. Mục 6 lấy mẫu lại từ một phân phối đều đã khớp thay vì từ $F_n$. Một cách sửa khác rút các mẫu lấy lại có cỡ $m$ nhỏ hơn nhiều so với $n$, cách mà ta không trình bày. Sự thất bại tương tự xảy ra với các thống kê khác phụ thuộc vào một vài giá trị cực đoan.

::: check chk:boot-consistency
1. Với $n = 20$, xác suất để một mẫu lấy lại chứa giá trị dữ liệu lớn nhất là bao nhiêu?
2. Trong chứng minh của @thm:boot-mean-consistent, vì sao $\hat\rho_n$ không bằng $\frac1n \sum_i |X_i - \mu|^3$?
3. @thm:boot-max-fails có phụ thuộc vào việc phân phối là đều không? Phần đầu của nó cần gì?
:::
