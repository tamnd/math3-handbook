---
title: "Mã và khoảng cách"
source: content/N16-ergodic-theory/09-ornstein-theorem/04-orn-codes.md
source_hash: "4e951532"
translator: agent
reviewed_by: ""
---

## Các mã có cửa sổ

Một **mã khối trượt** có cửa sổ $n$ là một ánh xạ $\varphi : A^{\mathbb{Z}} \to B^{\mathbb{Z}}$ có dạng $\varphi(x)_i = f(x_{i-n}, \dots, x_{i+n})$ với một hàm $f : A^{2n+1} \to B$ và các bảng chữ cái hữu hạn $A$ và $B$. Một ánh xạ như vậy liên tục, và $\varphi \sigma = \sigma \varphi$. Vậy với mỗi độ đo bất biến $\mu$, nó là một ánh xạ nhân tử tới $B^{\mathbb{Z}}$ với độ đo ảnh $\varphi_*\mu$.

Cho $p$ và $q$ là các phân phối của @sec:orn-opening, trên các bảng chữ cái $A$ và $B$. Giả sử $\varphi$ là một đẳng cấu giữa các phép dịch của chúng và hầu khắp nơi bằng một mã khối trượt $f$. Giả sử ánh xạ ngược của nó cũng hầu khắp nơi bằng một mã khối trượt $g$. Tập các $x$ với $g(f(x)) = x$ là đóng và có độ đo $1$. Mỗi tập trụ có độ đo dương, nên tập này trù mật. Do đó $g(f(x)) = x$ với mọi $x$, và tương tự $f(g(y)) = y$ với mọi $y$. Vậy $f$ là một song ánh giao hoán với $\sigma$, và nó đưa các điểm bất động của $\sigma$ lên các điểm bất động của $\sigma$. Đó là các văn bản hằng, $4$ văn bản ở một bên và $5$ ở bên kia, mâu thuẫn.

Một cửa sổ vẫn có thể tới gần mã Meshalkin. Nó chỉ thất bại khi ngoặc bạn nằm ngoài cửa sổ, như trong @fig:orn-code.

::: figure fig:orn-code {fig=n16-orn-code width=0.95}
Văn bản của @ex:orn-twenty và ảnh của nó. Các dấu cho thấy những bit đến từ bên ngoài đoạn này.
:::

::: proposition prop:orn-window (Sai số của một cửa sổ)
Cho $\varphi$ là mã Meshalkin và $\psi : A^{\mathbb{Z}} \to B^{\mathbb{Z}}$ là một mã khối trượt có cửa sổ $n \ge 1$. Khi đó
$$ p^{\mathbb{Z}} \{ \varphi(x)_0 \ne \psi(x)_0 \} \ge \tfrac14 u_n , $$ {#eq:orn-window}
với các số $u_n$ của @eq:orn-open. Với một $\psi$ như vậy, dấu bằng xảy ra.
:::

::: proof
Gọi $E$ là biến cố “tại $0$ có một ngoặc đóng không có ngoặc bạn trong $n$ vị trí trước nó”. Theo @lem:orn-open biến cố này có xác suất $\frac12 u_n$. Trên $E$, bit thứ nhất của $\varphi(x)_0$ là bit tại một vị trí $i < -n$. Cố định các kiểu. Khi đó bit này cân đối và độc lập với các bit trong cửa sổ. Vậy $\psi(x)_0$ sai với xác suất ít nhất là $\frac12$. Để có dấu bằng, cho $\psi$ dùng ngoặc bạn khi cửa sổ cho thấy nó, và dùng bit $0$ thay vào trong các trường hợp khác.
:::

Với $n = 10, 100, 1000$, sai số nhỏ nhất là $0.0615$, $0.0199$ và $0.0063$. Để sai số còn một phần mười, cửa sổ phải dài gấp $100$ lần (@fig:orn-open).

::: figure fig:orn-open {fig=n16-orn-open width=0.85}
Xác suất $u_n$ để một dấu ngoặc không có ngoặc bạn trong phạm vi $n$ vị trí, với $n$ từ $1$ tới $10^4$. Cả hai thang đều là thang lôgarit. Các điểm đi theo đường $\sqrt{2/(\pi n)}$.
:::

## Một khoảng cách giữa các quá trình

Hai quá trình gần nhau nếu chúng có thể chạy song song với nhau sao cho các ký hiệu của chúng chỉ khác nhau tại một tỉ lệ nhỏ các vị trí.

::: definition def:orn-dbar (Khoảng cách d-bar)
Cho $\mu$ và $\nu$ là các độ đo bất biến của phép dịch trên $A^{\mathbb{Z}}$, với $A$ hữu hạn. **Khoảng cách d-bar** $\bar d(\mu, \nu)$ của chúng là giá trị nhỏ nhất của $\lambda \{ (x, y) : x_0 \ne y_0 \}$ trên các độ đo $\lambda$ trên $A^{\mathbb{Z}} \times A^{\mathbb{Z}}$ bất biến dưới $\sigma \times \sigma$ và có các ảnh $\mu$ và $\nu$ qua hai tọa độ.
:::

Giá trị nhỏ nhất tồn tại. Tích $\mu \times \nu$ là một trong các độ đo $\lambda$. Các điều kiện về ảnh là các phương trình cho tích phân của các hàm liên tục, nên theo @prop:uqe-set các độ đo $\lambda$ tạo thành một tập compact. Tập $\{ x_0 \ne y_0 \}$ vừa mở vừa đóng, nên độ đo của nó là một hàm liên tục của $\lambda$.

Nếu $\bar d(\mu, \nu) = 0$, thì $x_0 = y_0$ hầu chắc chắn với $\lambda$ tốt nhất. Theo tính bất biến ta có $x = y$ hầu chắc chắn, và $\mu = \nu$. Khoảng cách này đối xứng, và @exr:orn-triangle chứng minh bất đẳng thức tam giác. Nếu $\varphi$ và $\psi$ là hai ánh xạ nhân tử từ cùng một hệ $(X, \mu, T)$ tới $A^{\mathbb{Z}}$, thì $(\varphi, \psi)_*\mu$ là một trong các độ đo $\lambda$. Vậy $\bar d(\varphi_*\mu, \psi_*\mu) \le \mu \{ \varphi(x)_0 \ne \psi(x)_0 \}$.

::: proposition prop:orn-dbar-iid (Các ký hiệu độc lập)
Cho $p$ và $q$ là hai phân phối trên $A$. Khi đó $\bar d(p^{\mathbb{Z}}, q^{\mathbb{Z}}) = \frac12 \sum_{a \in A} \lvert p(a) - q(a) \rvert$.
:::

Vế phải là [[total-variation-distance|khoảng cách biến phân toàn phần]] của $p$ và $q$.

::: proof
*Cận dưới.* Với mỗi $\lambda$ của định nghĩa, cặp $(x_0, y_0)$ là một [[coupling|phép ghép cặp]] của $p$ và $q$. Theo @lem:coupling-inequality và @prop:markov-tv-formula, biến cố $x_0 \ne y_0$ có xác suất ít nhất là vế phải.

*Cận trên.* Đặt $r(a) = \min(p(a), q(a))$ và $m = \sum_a r(a)$. Ta chọn một cặp $(a, b)$ như sau. Với xác suất $m$, chọn $a$ theo phân phối $r / m$ và cho $b = a$. Với xác suất $1 - m$, chọn $a$ theo $(p - r)/(1 - m)$ và $b$ theo $(q - r)/(1 - m)$, độc lập với nhau. Nếu $m$ là $0$ hoặc $1$, chỉ một trường hợp xảy ra. Khi đó $a$ có phân phối $r + (p - r) = p$, và $b$ có phân phối $q$. Trong trường hợp thứ hai $a \ne b$, vì $p - r$ và $q - r$ không bao giờ cùng dương tại một ký hiệu. Vì $\lvert p - q \rvert = p + q - 2r$, xác suất của $a \ne b$ là $1 - m = \frac12 \sum_a \lvert p(a) - q(a) \rvert$. Gọi $w$ là phân phối của cặp này. Độ đo $w^{\mathbb{Z}}$ trên các dãy cặp là bất biến và có các ảnh $p^{\mathbb{Z}}$ và $q^{\mathbb{Z}}$.
:::

Với các phân phối $(0.5, 0.5)$ và $(0.6, 0.4)$, khoảng cách là $0.1$. @fig:orn-dbar cho thấy phép ghép cặp tốt nhất.

::: figure fig:orn-dbar {fig=n16-orn-dbar width=0.95}
Trái: phép ghép cặp tốt nhất của $(0.5, 0.5)$ và $(0.6, 0.4)$ đặt nhiều khối lượng nhất có thể lên các ký hiệu bằng nhau. Phải: hai văn bản từ phép ghép cặp này. Các dấu cho thấy những vị trí mà chúng khác nhau.
:::

## Entropy liên tục đối với khoảng cách này

::: proposition prop:orn-dbar-entropy (Entropy và khoảng cách)
Cho $A$ có $k \ge 2$ ký hiệu, và đặt $\delta = \bar d(\mu, \nu)$. Khi đó
$$ \lvert h_\mu(\sigma) - h_\nu(\sigma) \rvert \le H(\delta, 1 - \delta) + \delta \log(k - 1) . $$ {#eq:orn-dbar-entropy}
:::

::: proof
Lấy một độ đo $\lambda$ đạt giá trị nhỏ nhất. Gọi $\xi$ là phân hoạch theo $x_0$, gọi $\eta$ là phân hoạch theo $y_0$, và gọi $\zeta$ là phân hoạch thành $\{ x_0 = y_0 \}$ và phần bù của nó. Theo @thm:kse-kolmogorov-sinai entropy của $\sigma$ đối với $\mu$ là entropy của phân hoạch theo $x_0$. Nó chỉ phụ thuộc vào độ đo của các tập trụ, nên nó bằng $h_\lambda(\sigma \times \sigma, \xi)$. Tương tự, $h_\nu(\sigma) = h_\lambda(\sigma \times \sigma, \eta)$. Theo phần 3 của @prop:kse-rate hiệu $h_\mu(\sigma) - h_\nu(\sigma)$ không quá $H(\xi \mid \eta) \le H(\xi \vee \zeta \mid \eta)$. Theo @eq:kse-chain số cuối là $H(\zeta \mid \eta) + H(\xi \mid \eta \vee \zeta)$. Số hạng thứ nhất không quá $H(\zeta) = H(\delta, 1 - \delta)$. Với số hạng thứ hai, hãy nhìn một ô của $\eta \vee \zeta$. Nếu $x_0 = y_0$ trên ô đó, thì ta biết $x_0$ ở đó. Nếu không, $x_0$ có không quá $k - 1$ giá trị, và entropy của nó trên ô này không quá $\log(k - 1)$. Các ô thuộc loại thứ hai có độ đo tổng cộng là $\delta$. Bây giờ đổi vai trò của $\mu$ và $\nu$.
:::

Cận của $H(\xi \mid \eta)$ trong chứng minh này là bất đẳng thức Fano. Vế phải của @eq:orn-dbar-entropy dần tới $0$ cùng với $\delta$. Với hai đồng xu ở trên, các entropy khác nhau $0.029$ bit, và cận là $H(0.1, 0.9)$, tức $0.469$ bit.

::: check chk:orn-codes
1. Ánh xạ $\varphi(x)_i = x_{i+3}$ là một đẳng cấu của phép dịch của $p$ với chính nó. Nó có phải là một mã khối trượt không? Ánh xạ ngược của nó là gì?
2. Tính $\bar d$ cho các phép dịch của $(\frac12, \frac14, \frac14)$ và $(\frac14, \frac14, \frac12)$.
3. Cho $\nu$ là một độ đo bất biến trên $\{0, 1\}^{\mathbb{Z}}$ có entropy $0$. Chứng minh rằng khoảng cách của nó tới phép dịch của $(\frac12, \frac12)$ là $\frac12$.
:::
