---
title: "Bootstrap"
source: content/P7-mathematical-statistics/06-delta-method/10-dlth-bootstrap.md
source_hash: "767dec37"
translator: agent
reviewed_by: ""
---

[[bootstrap|Bootstrap]] thay phân phối $P$ chưa biết bằng phân phối thực nghiệm $P_n$ và tính phân phối của sai số dưới $P_n$. P2 đã chứng minh rằng cách làm này đúng với một trung bình khi mômen bậc ba hữu hạn (@thm:boot-mean-consistent). Bây giờ ta xét các hàm của trung bình, và chỉ cần mômen bậc hai.

Cho $X_1, X_2, \ldots$ là các vectơ độc lập trong $\mathbb{R}^d$ có cùng một phân phối, với các mômen bậc hai hữu hạn, kỳ vọng $\mu$ và ma trận hiệp phương sai $\Sigma$. Khi biết dữ liệu, cho $X_1^*, \ldots, X_n^*$ là các lần rút độc lập từ $P_n$, với trung bình $\bar X^*$. Ta viết $P^*$ cho xác suất khi biết dữ liệu. Với một hàm đo được $\varphi \colon \mathbb{R}^d \to \mathbb{R}$, đặt
$$ \begin{aligned} H_n(x) &= P \big( \sqrt n \, (\varphi(\bar X) - \varphi(\mu)) \le x \big) , \\ \hat H_n(x) &= P^* \big( \sqrt n \, (\varphi(\bar X^*) - \varphi(\bar X)) \le x \big) . \end{aligned} $$ {#eq:dlth-boot-laws}
**Tính vững của bootstrap** có nghĩa là $\sup_x \lvert \hat H_n(x) - H_n(x) \rvert \to 0$ theo xác suất.

::: theorem thm:dlth-bootstrap (Tính vững đối với các hàm trơn của trung bình) {lean="none: không có trong Mathlib"}
Cho $\varphi$ có đạo hàm $\dot\varphi$ tại $\mu$, và cho $\tau^2 = \dot\varphi \, \Sigma \, \dot\varphi^{\mathsf T} > 0$.

1. Ta có $\sup_x \lvert \hat H_n(x) - H_n(x) \rvert \to 0$ theo xác suất.
2. Nếu $\varphi$ khả vi liên tục gần $\mu$, thì sự hội tụ này đúng hầu chắc chắn.
:::

::: proof
*Trung bình.* Đặt $g_K(x) = (1 + \lvert x \rvert^2) \mathbf{1} \{ \lvert x \rvert > K \}$. Gọi $\Sigma_n$ là ma trận hiệp phương sai của $P_n$. Theo luật mạnh số lớn, $\bar X \to \mu$, $\Sigma_n \to \Sigma$ và $P_n g_K \to P g_K$ với $K = 1, 2, \ldots$, với xác suất $1$. Ta cố định dữ liệu như vậy. Cho $t \in \mathbb{R}^d$. Khi biết dữ liệu, các biến $t^{\mathsf T} (X_i^* - \bar X)/\sqrt n$ độc lập với kỳ vọng $0$, và tổng các phương sai của chúng là $t^{\mathsf T} \Sigma_n t$. Với $n$ lớn, bất đẳng thức $\lvert t^{\mathsf T} (x - \bar X) \rvert > \varepsilon \sqrt n$ kéo theo $\lvert x \rvert > K$. Vậy tổng Lindeberg không vượt quá $2 \lvert t \rvert^2 ( 1 + \lvert \bar X \rvert^2 ) P_n g_K$. Giới hạn của cận này khi $n \to \infty$ là nhỏ với $K$ lớn. Theo @thm:lind-lindeberg-feller và @thm:chf-cramer-wold, khi biết dữ liệu, $\sqrt n \, (\bar X^* - \bar X) \Rightarrow N(0, \Sigma)$. (Nếu $t^{\mathsf T} \Sigma t = 0$, khẳng định cho $t$ là rõ ràng.)

*Khoảng cách đều.* Gọi $\Phi_\tau$ là hàm phân phối của $N(0, \tau^2)$. Nếu các hàm phân phối hội tụ đến $\Phi_\tau$ tại mỗi điểm, thì chúng hội tụ đều, vì chúng đơn điệu và hữu hạn điểm chia $\Phi_\tau$ thành các bước nhỏ hơn $\varepsilon$. Theo @thm:dlth-delta, $\sup_x \lvert H_n - \Phi_\tau \rvert \to 0$. Vậy chỉ cần so sánh $\hat H_n$ với $\Phi_\tau$. Đặt $L_n(x) = P^* ( \dot\varphi \sqrt n \, (\bar X^* - \bar X) \le x )$. Theo bước thứ nhất, $\sup_x \lvert L_n - \Phi_\tau \rvert \to 0$ hầu chắc chắn.

*Phần 1.* Đặt $R(h) = \varphi(\mu + h) - \varphi(\mu) - \dot\varphi h$ và $D_n = \sqrt n \, R(\bar X^* - \mu) - \sqrt n \, R(\bar X - \mu)$. Khi đó
$$ \sqrt n \, \big( \varphi(\bar X^*) - \varphi(\bar X) \big) = \dot\varphi \sqrt n \, (\bar X^* - \bar X) + D_n . $$ {#eq:dlth-boot-split}
Bây giờ ta xét dữ liệu và các lần rút cùng một lúc. Ta có $E \lvert \sqrt n \, (\bar X^* - \bar X) \rvert^2 = E \operatorname{tr} \Sigma_n \le \operatorname{tr} \Sigma$. Vậy $\sqrt n \, (\bar X^* - \mu)$ và $\sqrt n \, (\bar X - \mu)$ là $O_P(1)$, và $D_n = o_P(1)$ theo quy tắc 4 của @lem:dlth-rules. Biến ngẫu nhiên $P^*(\lvert D_n \rvert > \varepsilon)$ có kỳ vọng $P(\lvert D_n \rvert > \varepsilon) \to 0$, nên biến này tiến tới $0$ theo xác suất. Theo @eq:dlth-boot-split,
$$ \begin{aligned} \sup_x \lvert \hat H_n - \Phi_\tau \rvert \le{}& \sup_x \lvert L_n - \Phi_\tau \rvert + P^*(\lvert D_n \rvert > \varepsilon) \\ &+ \sup_x \big( \Phi_\tau(x + \varepsilon) - \Phi_\tau(x - \varepsilon) \big) . \end{aligned} $$
Số hạng cuối cùng không vượt quá $\varepsilon/\tau$, và $\varepsilon > 0$ là tùy ý.

*Phần 2.* Cố định dữ liệu như trong bước thứ nhất. Khi biết dữ liệu, $\bar X^* \to \mu$ theo xác suất. Theo định lý giá trị trung bình, với xác suất tiến tới $1$, ta có $\varphi(\bar X^*) - \varphi(\bar X) = \dot\varphi_\xi (\bar X^* - \bar X)$ với một điểm $\xi$ nằm giữa $\bar X$ và $\bar X^*$. Ở đây $\dot\varphi_\xi \to \dot\varphi_\mu$ theo xác suất. Theo quy tắc 3 của @lem:dlth-rules, $\hat H_n(x) \to \Phi_\tau(x)$ với mỗi $x$.
:::

Trong @fig:dlth-bootstrap, bootstrap thậm chí còn cho thấy rằng phân phối bị lệch.

::: figure fig:dlth-bootstrap {fig=p7-dlth-bootstrap width=0.85}
Các hàm phân phối của trung bình chuẩn hóa Student $\sqrt n \, (\bar X - \mu)/S$ với $n = 20$ biến có phân phối mũ: hàm phân phối thật, tính bằng mô phỏng (nét liền), hàm phân phối của $N(0, 1)$ (nét đứt), và hàm phân phối bootstrap từ một mẫu (đường chấm).
:::

## Những nơi bootstrap thất bại

Điều kiện $\tau^2 > 0$ là cần thiết. Cho $\mu = 0$ và $\varphi(x) = x^2$. Sai số $\bar X^2$ không bao giờ âm. Nhưng $\bar X^{*2} - \bar X^2$ âm với một xác suất không tiến tới $0$ (@exr:dlth-boot-square). Bootstrap còn thất bại trong hai trường hợp khác: giá trị lớn nhất của một mẫu (@thm:boot-max-fails), và trung bình khi phương sai không hữu hạn [@athreya1987].

Tính vững là một phát biểu về các phân phối, không phải về các phương sai. Lấy $\varphi(x) = 1/x$ và dữ liệu $-1, 1, 2, 6$. Các lần rút $-1, -1, 1, 1$ theo thứ tự bất kỳ có trung bình $0$. Vậy $1/\bar X^*$ không xác định với xác suất $\frac{6}{256}$, và sai số chuẩn bootstrap không tồn tại.

## Vì sao khoảng bootstrap-t tốt hơn

Định lý giới hạn trung tâm có sai số cấp $1/\sqrt n$, và phần chính của sai số này do độ xiên gây ra.

::: theorem thm:dlth-edgeworth (Khai triển Edgeworth với một số hạng) {lean="none: không có trong Mathlib"}
Cho $X_1, X_2, \ldots$ độc lập có cùng một phân phối, với phương sai $\sigma^2 > 0$, mômen bậc ba hữu hạn và độ xiên $\gamma = E(X_1 - \mu)^3/\sigma^3$. Giả sử phân phối này không nằm trên một lưới $a + b \mathbb{Z}$ nào. Khi đó, đều theo $x$,
$$ P \Big( \frac{\sqrt n \, (\bar X - \mu)}{\sigma} \le x \Big) = \Phi(x) - \frac{\gamma \, (x^2 - 1)}{6 \sqrt n} \, \varphi_0(x) + o \big( n^{-1/2} \big) . $$ {#eq:dlth-edgeworth}
:::

Đây là **khai triển Edgeworth** với một số hạng. Ta phát biểu khai triển này mà không chứng minh [@feller1971]. Nhiều số hạng hơn cần nhiều mômen hơn và cần *điều kiện Cramér*: ở xa $0$, giá trị tuyệt đối của hàm đặc trưng luôn nhỏ hơn một số $c < 1$.

::: example ex:dlth-exponential (Mười biến có phân phối mũ)
Với phân phối mũ, $\gamma = 2$. Xác suất để trung bình của $10$ giá trị không vượt quá kỳ vọng thật là $0.54207$, theo phân phối gamma. Phân phối chuẩn cho $0.5$, còn @eq:dlth-edgeworth tại $x = 0$ cho $0.5 + \frac{2 \cdot 0.39894}{6 \sqrt{10}} = 0.54205$.
:::

Trung bình chuẩn hóa Student có một khai triển tương tự với một đa thức khác, có các hệ số phụ thuộc vào các mômen. Phân phối bootstrap của trung bình này có cùng khai triển đó, với các mômen của mẫu. Vậy số hạng cấp $1/\sqrt n$ là đúng, sai khác một sai số cấp $1/n$. [[bootstrap-t-interval|Khoảng bootstrap-t]] dùng phân phối này. Với các hàm trơn của trung bình, khi có đủ mômen và có điều kiện Cramér, người ta đã biết các kết quả sau [@hall1992]. Ta phát biểu chúng mà không chứng minh.

- Các cận tin cậy một phía có sai số phủ cấp $1/n$ đối với phương pháp bootstrap-t, và cấp $1/\sqrt n$ đối với phương pháp phân vị và đối với phân phối chuẩn.
- Các khoảng tin cậy hai phía với hai đuôi bằng nhau có sai số phủ cấp $1/n$ đối với cả ba phương pháp.

::: check chk:dlth-bootstrap
1. Trong @eq:dlth-edgeworth, với những $x$ nào độ xiên không ảnh hưởng? Điều này cho biết gì về các khoảng tin cậy hai phía?
2. Chứng minh dùng điều kiện $\tau > 0$ ở chỗ nào?
3. Khi biết dữ liệu, $\sqrt n \, (\bar X^* - \bar X)$ có phân phối nào, nếu mọi dữ liệu bằng nhau?
:::
