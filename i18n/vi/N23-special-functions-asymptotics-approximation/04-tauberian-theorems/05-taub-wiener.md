---
title: "Định lý Tauber của Wiener"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/05-taub-wiener.md
source_hash: "2acfcbca"
translator: agent
reviewed_by: ""
---

## Định lý

Cho $h$ là một hàm đo được bị chặn trên $\mathbb{R}$, nhận giá trị thực hoặc phức, và cho $k \in L^1(\mathbb{R})$. Tích chập $(k * h)(x) = \int k(x - y) h(y) \, dy$ tồn tại với mỗi $x$. Nếu $h(x) \to c$ khi $x \to \infty$ thì $(k * h)(x) = \int k(y) h(x - y) \, dy \to c \int k = c \hat k(0)$ theo định lý hội tụ bị trội. Định lý Wiener đi từ một nhân đến mọi nhân khác.

::: theorem thm:taub-wiener (Định lý Tauber của Wiener) {lean="none: Mathlib không có định lý Tauber của Wiener cho các hàm khả tích trên đường thẳng thực"}
Cho $k \in L^1(\mathbb{R})$ thỏa mãn $\hat k(\xi) \ne 0$ với mọi $\xi \in \mathbb{R}$, cho $h \colon \mathbb{R} \to \mathbb{C}$ bị chặn và đo được, và cho $c \in \mathbb{C}$. Nếu
$$ (k * h)(x) \to c \, \hat k(0) \qquad (x \to \infty) , $$
thì $(g * h)(x) \to c \, \hat g(0)$ khi $x \to \infty$ với mỗi $g \in L^1(\mathbb{R})$.
:::

::: proof
Đây là @cor:taub-wiener-family cho tập $\mathcal{K} = \{k\}$. Ta chứng minh trực tiếp hệ quả này, và chứng minh đó không dùng đến định lý.
:::

::: corollary cor:taub-wiener-family (Định lý Wiener cho một họ nhân) {lean="none: Mathlib không có định lý Tauber của Wiener cho các hàm khả tích trên đường thẳng thực"}
Cho $\mathcal{K} \subseteq L^1(\mathbb{R})$ là một tập sao cho với mỗi $\xi \in \mathbb{R}$ có $k \in \mathcal{K}$ thỏa mãn $\hat k(\xi) \ne 0$. Cho $h \colon \mathbb{R} \to \mathbb{C}$ bị chặn và đo được, và cho $c \in \mathbb{C}$. Nếu $(k * h)(x) \to c \, \hat k(0)$ khi $x \to \infty$ với mỗi $k \in \mathcal{K}$ thì $(g * h)(x) \to c \, \hat g(0)$ khi $x \to \infty$ với mỗi $g \in L^1(\mathbb{R})$.
:::

::: proof
Kế hoạch gồm bốn dòng.

- Ta trừ $c$ khỏi $h$, để mọi giới hạn trở thành 0.
- Nếu $\hat g$ bằng 0 ở ngoài một đoạn compact thì theo bổ đề chia, $g$ là một tổng của các hàm $k * u$.
- Với $g = k * u$, khẳng định suy ra từ $g * h = u * (k * h)$.
- Một hàm $g$ tổng quát là giới hạn của các hàm $F_\lambda * g$ trong $L^1(\mathbb{R})$, và $h$ bị chặn.

*Bước 1.* Hàm $h - c$ bị chặn, và $(k * (h - c))(x) = (k * h)(x) - c \hat k(0)$. Vậy ta có thể thay $h$ bằng $h - c$, và ta giả sử $c = 0$. Cho $|h| \le M$.

*Bước 2. Khẳng định cho $g = k * u$ với $k \in \mathcal{K}$ và $u \in L^1(\mathbb{R})$.* Tích phân của $|k(y - z) u(z) h(x - y)|$ theo $y$ và $z$ không vượt quá $M \lVert k \rVert_1 \lVert u \rVert_1$. Vậy ta được phép đổi thứ tự lấy tích phân (@thm:fub-fubini), và được $(g * h)(x) = \int u(z) \, (k * h)(x - z) \, dz$. Với mỗi $z$, thừa số $(k * h)(x - z)$ tiến tới 0 khi $x \to \infty$, và bị chặn bởi $M \lVert k \rVert_1$. Theo @thm:mct-dominated, tích phân tiến tới 0.

*Bước 3. Khẳng định cho $g$ với $\hat g = 0$ ở ngoài một đoạn $[-A, A]$ nào đó.* Theo phần 2 của @lem:taub-division, $g$ là một tổng hữu hạn các hàm $k_j * u_j$ với $k_j \in \mathcal{K}$. Bước 2 áp dụng được cho từng hàm này.

*Bước 4. Hàm $g$ tổng quát.* Cho $\varepsilon > 0$. Theo @eq:taub-fejer-approximation, có $\lambda$ sao cho $\lVert F_\lambda * g - g \rVert_1 \le \varepsilon$. Biến đổi của $F_\lambda * g$ bằng 0 ở ngoài $[-\lambda, \lambda]$, nên bước 3 áp dụng được cho hàm này. Vì $|(g * h)(x) - ((F_\lambda * g) * h)(x)| \le M \varepsilon$ với mọi $x$, giới hạn trên của $|(g * h)(x)|$ khi $x \to \infty$ không vượt quá $M \varepsilon$. Cận này đúng với mỗi $\varepsilon > 0$.
:::

Đây là **định lý Tauber của Wiener**. Điều kiện đối với $\hat k$ là không thể bỏ, dù chỉ tại một điểm.

::: example ex:taub-zero (Một nhân mà biến đổi có không điểm)
Cho $k$ là hàm chỉ thị của $[0, 1]$. Khi đó $(k * h)(x) = \int_{x-1}^{x} h(y) \, dy$ là trung bình của $h$ trên đoạn có độ dài 1 ngay trước $x$. Biến đổi là
$$ \hat k(\xi) = \int_0^1 e^{-2\pi i x \xi} \, dx = e^{-\pi i \xi} \, \frac{\sin \pi \xi}{\pi \xi} , $$
và biến đổi này bằng 0 tại mỗi số nguyên $\xi \ne 0$. Đặt $h(x) = e^{2 \pi i x}$. Hàm này bị chặn, và $k * h = 0$, vì mỗi trung bình được lấy trên một chu kỳ trọn vẹn. Nhưng với $g \in L^1(\mathbb{R})$ thỏa mãn $\hat g(1) \ne 0$, ta có $(g * h)(x) = \hat g(1) e^{2\pi i x}$, và hàm này không có giới hạn.

Phần thực $\cos 2\pi x$ bị chặn, liên tục đều, và do đó giảm chậm. Vậy trung bình trên các khoảng có độ dài 1 không kiểm soát được ngay cả một hàm trơn như thế. Nếu ta biết thêm các trung bình trên các khoảng có độ dài $\sqrt2$ thì dạng cho một họ nhân áp dụng được. Biến đổi của hàm chỉ thị của $[0, \sqrt2]$ chỉ bằng 0 tại các điểm $\frac{m}{\sqrt2}$ với $m \ne 0$ nguyên, và không điểm nào trong số đó là số nguyên.
:::

## Các tịnh tiến của một hàm

Định lý có một dạng tương đương không chứa $h$. Dạng này nói về các tịnh tiến $k(\cdot - y)$ của một hàm.

::: theorem thm:taub-closure (Định lý Wiener về các tịnh tiến) {lean="none: Mathlib không có định lý của Wiener về bao đóng của không gian sinh bởi các tịnh tiến trong L^1"}
Cho $k \in L^1(\mathbb{R})$. Các tổ hợp tuyến tính hữu hạn, với hệ số phức, của các tịnh tiến $k(\cdot - y)$, $y \in \mathbb{R}$, trù mật trong $L^1(\mathbb{R})$ khi và chỉ khi $\hat k(\xi) \ne 0$ với mọi $\xi \in \mathbb{R}$.
:::

::: proof
*Một không điểm ngăn cản tính trù mật.* Cho $\hat k(\xi_0) = 0$. Biến đổi của $k(\cdot - y)$ là $e^{-2\pi i y \xi} \hat k(\xi)$, nên biến đổi của mỗi tổ hợp tuyến tính $v$ bằng 0 tại $\xi_0$. Với $g(x) = e^{2\pi i x \xi_0} F_1(x)$ ta có $\hat g(\xi_0) = 1$. Do đó $1 = |\hat g(\xi_0) - \hat v(\xi_0)| \le \lVert g - v \rVert_1$ với mỗi $v$.

*Nếu không có không điểm thì các tổ hợp trù mật.* Cho $g \in L^1(\mathbb{R})$ và $\varepsilon > 0$. Theo @eq:taub-fejer-approximation và @lem:taub-division, có $u \in L^1(\mathbb{R})$ sao cho $\lVert g - k * u \rVert_1 \le \varepsilon$. Theo @thm:lsp-dense, có một hàm bậc thang $v$ với $\lVert u - v \rVert_1 \le \varepsilon$, và khi đó $\lVert k * u - k * v \rVert_1 \le \varepsilon \lVert k \rVert_1$. Vậy chỉ cần xấp xỉ $k * v$ với $v$ là hàm chỉ thị của một khoảng $[a, b)$. Chia khoảng này thành $n$ khoảng $[y_{j-1}, y_j)$ có độ dài $\frac{b - a}{n}$. Khi đó
$$ (k * v)(x) - \sum_{j=1}^{n} \frac{b - a}{n} \, k(x - y_j) = \sum_{j=1}^{n} \int_{y_{j-1}}^{y_j} \big( k(x - y) - k(x - y_j) \big) \, dy . $$
Theo @thm:fub-tonelli, chuẩn trong $L^1(\mathbb{R})$ của hiệu này không vượt quá $(b - a) \sup \{ \lVert k(\cdot - z) - k \rVert_1 : |z| \le \frac{b - a}{n} \}$. Cận này tiến tới 0 khi $n \to \infty$ theo @prop:lsp-translation.
:::

Chương 11 của N7 phát biểu định lý này mà không chứng minh, và suy ra định lý Tauber từ đó. Con đường ở đó đi qua các iđêan tối đại của một [[banach-algebra|đại số Banach]]. Trong $L^2(\mathbb{R})$, câu hỏi dễ hơn nhiều và câu trả lời khác hẳn: $\hat k$ được phép có không điểm, miễn là các không điểm tạo thành một tập có độ đo 0 (@exr:taub-closure-l2).

## Dạng của Pitt

Định lý Wiener cho giới hạn của mọi trung bình của $h$. Để có giới hạn của chính $h$, ta dùng các trung bình trên những khoảng ngắn, và ta cần $h$ không đi xuống nhanh.

::: theorem thm:taub-pitt (Định lý Pitt) {lean="none: Mathlib không có định lý Tauber của Wiener cho các hàm khả tích trên đường thẳng thực"}
Cho $h \colon \mathbb{R} \to \mathbb{R}$ bị chặn, đo được và giảm chậm tại $+\infty$, và cho $c \in \mathbb{R}$. Giả sử một trong các điều kiện sau đúng.

1. Có $k \in L^1(\mathbb{R})$ thỏa mãn $\hat k(\xi) \ne 0$ với mọi $\xi \in \mathbb{R}$ và $(k * h)(x) \to c \, \hat k(0)$ khi $x \to \infty$.
2. Có một tập $\mathcal{K} \subseteq L^1(\mathbb{R})$ sao cho $(k * h)(x) \to c \, \hat k(0)$ khi $x \to \infty$ với mỗi $k \in \mathcal{K}$, và sao cho với mỗi $\xi \in \mathbb{R}$ có một $k \in \mathcal{K}$ thỏa mãn $\hat k(\xi) \ne 0$.

Khi đó $h(x) \to c$ khi $x \to \infty$.
:::

::: proof
Cho $\varepsilon > 0$, và lấy $\delta$ và $X$ như trong @def:taub-slowly-decreasing. Theo @thm:taub-wiener hoặc @cor:taub-wiener-family, ta biết các giới hạn đối với các nhân $\frac1\delta \mathbf{1}_{[-\delta, 0]}$ và $\frac1\delta \mathbf{1}_{[0, \delta]}$, vốn có tích phân bằng 1:
$$ \frac1\delta \int_x^{x + \delta} h(y) \, dy \to c , \qquad \frac1\delta \int_{x - \delta}^{x} h(y) \, dy \to c \qquad (x \to \infty) . $$
Với $x \ge X$ và $x \le y \le x + \delta$ ta có $h(x) \le h(y) + \varepsilon$. Lấy trung bình theo $y$, ta được $h(x) \le \frac1\delta \int_x^{x+\delta} h \, dy + \varepsilon$, nên giới hạn trên của $h$ không vượt quá $c + \varepsilon$. Với $x \ge X + \delta$ và $x - \delta \le y \le x$ ta có $h(x) \ge h(y) - \varepsilon$. Cũng như vậy, giới hạn dưới của $h$ ít nhất là $c - \varepsilon$. Vì $\varepsilon$ tùy ý, $h(x) \to c$.
:::

Đây là **định lý Pitt**, ở dạng mà ta cần. Muốn dùng định lý cho một bài toán cụ thể, ta kiểm tra ba điều: $h$ bị chặn, $h$ giảm chậm, và $\hat k$ không có không điểm. Điều thứ nhất rất dễ bị quên.

::: pitfall pit:taub-bounded (Một hàm không bị chặn)
Đặt $a_n = (-1)^n n$ và $h(u) = s(e^u)$ với $s(t) = \sum_{0 \le n \le t} a_n$. Theo @eq:taub-abel-convolution, các trung bình Abel là $k * h$ với một nhân $k$ mà biến đổi không có không điểm, như ta sẽ thấy trong @prop:taub-abel-kernel. Các trung bình Abel này tiến tới $-\frac14$. Nếu định lý Wiener đúng cho hàm $h$ này thì các trung bình cộng $\frac1t \int_0^t s(y) \, dy$ cũng phải tiến tới $-\frac14$. Nhưng hết lần này đến lần khác, các trung bình cộng này đến gần $0$ rồi đến gần $-\frac12$. Định lý không áp dụng được, vì $|h|$ đạt đến cỡ $\frac12 e^u$.
:::

::: check chk:taub-wiener
1. Cho $h$ bị chặn và đo được, và giả sử $\int_{\mathbb{R}} e^{-|x - y|} h(y) \, dy \to 6$ khi $x \to \infty$. Giới hạn của $\int_x^{x+1} h(y) \, dy$ bằng bao nhiêu?
2. Cho $h$ bị chặn và liên tục đều. Để đi từ các trung bình đến $h(x) \to c$, có còn cần một điều kiện như “giảm chậm” không?
3. Phần nào của @thm:taub-closure cho thấy các tổ hợp tuyến tính của các tịnh tiến của $\mathbf{1}_{[0, 1]}$ không trù mật?
:::
