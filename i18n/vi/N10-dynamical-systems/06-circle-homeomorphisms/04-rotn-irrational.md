---
title: Số quay vô tỉ
source: content/N10-dynamical-systems/06-circle-homeomorphisms/04-rotn-irrational.md
source_hash: "2ea005e8"
translator: agent
reviewed_by: ""
---

Khi số quay $\rho$ vô tỉ thì không có điểm tuần hoàn nào, và @prop:rotn-order nói rằng mọi quỹ đạo được sắp xếp trên đường tròn như một quỹ đạo của phép quay $R_\rho$. Poincaré rút ra kết luận rằng ánh xạ chính là phép quay nhìn qua một phép đổi tọa độ đơn điệu, phép này có thể co một số cung thành các điểm. Mục này chứng minh định lý của ông và chỉ ra, theo Denjoy, rằng sự co đó có thể xảy ra.

## Thứ tự của một quỹ đạo

@fig:rotn-order so sánh một quỹ đạo của một thành viên của họ Arnold với quỹ đạo của $0$ dưới phép quay có cùng số quay. Các điểm cách nhau khác nhau, nhưng chúng xuất hiện theo cùng thứ tự quanh đường tròn.

::: figure fig:rotn-order {fig=n10-rotn-order panels=2 width=1.0}
$12$ điểm đầu tiên $x_0, \ldots, x_{11}$ của quỹ đạo của $0$ dưới $f_{\omega, K}$ với $K = 0.9$ và $\omega = 0.6084$, tìm bằng phương pháp chia đôi sao cho số quay là $\rho = (\sqrt5 - 1)/2 = 0.6180$ chính xác tới bốn chữ số (a). Hình (b) cho thấy $12$ điểm đầu tiên $j\rho \bmod 1$ của quỹ đạo của $0$ dưới $R_\rho$ (b). Mỗi điểm mang chỉ số $j$ của nó. Đọc quanh đường tròn từ $0$, các chỉ số xuất hiện theo cùng thứ tự trong cả hai hình.
:::

## Phân loại của Poincaré

::: theorem thm:rotn-poincare (Phân loại của Poincaré)
Cho $f$ là một đồng phôi đường tròn có số quay vô tỉ $\rho$.

1. Có một ánh xạ liên tục $h \colon \mathbb{S} \to \mathbb{S}$ bậc $1$, có một phép nâng không giảm, sao cho $h \circ f = R_\rho \circ h$. Vậy $f$ nửa liên hợp với phép quay $R_\rho$.
2. Nếu một quỹ đạo nào đó của $f$ trù mật, thì $h$ là một phép đồng phôi, và $f$ liên hợp với $R_\rho$.
3. Tập $\Omega = \omega(x)$ như nhau với mọi $x \in \mathbb{S}$. Nó hoặc là cả đường tròn, hoặc là một tập đóng không có điểm cô lập và có phần trong rỗng, tức một tập Cantor.
:::

::: proof
1. Cố định một phép nâng $F$ với $\rho(F) = \rho$ và một điểm $x \in \mathbb{R}$. Đặt $A = \{ F^n(x) + m : n, m \in \mathbb{Z} \}$ và $B = \{ n\rho + m : n, m \in \mathbb{Z} \}$. Theo @prop:rotn-order, ánh xạ $H(F^n(x) + m) = n\rho + m$ là một song ánh tăng được định nghĩa hợp lệ từ $A$ lên $B$. Tập $B$ trù mật trong $\mathbb{R}$, vì quỹ đạo của $0$ dưới $R_\rho$ trù mật theo @thm:orb-irrational-rotation. Mở rộng $H$ lên $\mathbb{R}$ bằng
$$ H(y) = \sup \{ H(a) : a \in A, \ a \le y \} . $$
Khi đó $H$ không giảm, và $H(y + 1) = H(y) + 1$, vì $A + 1 = A$. Giả sử $H$ có bước nhảy tại một điểm $y$, với $H(y^-) < H(y^+)$. Khoảng mở giữa hai giá trị này chứa vô hạn điểm của $B$, và do đó chứa một điểm $b = H(a) \ne H(y)$. Nếu $a < y$ thì $b \le H(y^-)$, và nếu $a > y$ thì $b \ge H(y^+)$; cả hai đều sai. Vậy $H$ liên tục. Vì $F(A) = A$ và $H(F(a)) = H(a) + \rho$ với $a \in A$,
$$ H(F(y)) = \sup \{ H(F(a)) : a \in A, \ F(a) \le F(y) \} = \sup \{ H(a) : a \le y \} + \rho = H(y) + \rho . $$
Vậy $H \circ F = H + \rho$, và $H$ là phép nâng của một ánh xạ $h$ với $h \circ f = R_\rho \circ h$, theo lập luận của @lem:rotn-lift.
2. Nếu quỹ đạo của $\pi(x)$ trù mật, thì $A$ trù mật trong $\mathbb{R}$. Với $y < y'$ có $a < a'$ trong $A$ nằm giữa chúng, và $H(y) \le H(a) < H(a') \le H(y')$. Vậy $H$ tăng chặt, và $h$ là một phép đồng phôi. Nếu một quỹ đạo khác, của $\pi(x')$, trù mật, thì cùng chứng minh đó áp dụng được với $x'$ thay cho $x$.
3. Chứng minh được phác thảo trong @exr:rotn-poincare-limit, cùng với khái niệm khoảng lang thang ở dưới.
:::

Mỗi thớ $h^{-1}(t)$ của phép nửa liên hợp là một điểm hoặc một cung đóng, vì $H$ không giảm. Giả sử $J = h^{-1}(t)$ là một cung. Các ảnh $f^n(J) = h^{-1}(t + n\rho)$ của nó nằm trên các điểm phân biệt $t + n\rho$ của một quỹ đạo của $R_\rho$, nên chúng đôi một rời nhau.

::: definition def:rotn-wandering-interval (Khoảng lang thang)
Một cung mở $I \subseteq \mathbb{S}$ là một **khoảng lang thang** của một đồng phôi đường tròn $f$ nếu các cung $f^n(I)$, $n \in \mathbb{Z}$, đôi một rời nhau.
:::

Vậy phần trong của mỗi thớ của $h$ là một cung thì là một khoảng lang thang. Ngược lại, một khoảng lang thang $I$ không gặp một quỹ đạo trù mật nào hai lần, nên các điểm của nó không có quỹ đạo trù mật, và tập $\Omega$ của phần 3 là phần bù của hợp mọi khoảng lang thang. Hoặc không có khoảng lang thang nào: khi đó mọi quỹ đạo đều trù mật và $f$ liên hợp với $R_\rho$. Hoặc có một khoảng như vậy: khi đó $\Omega$ là một tập Cantor, không quỹ đạo nào trù mật, và $h$ co mỗi khoảng lang thang thành một điểm. Trong trường hợp thứ hai các quỹ đạo của các điểm của $\Omega$ trù mật trong $\Omega$, và các quỹ đạo khác tiến lại gần $\Omega$ qua các khe hở.

Với một ánh xạ có số quay hữu tỉ, các cung giữa một chu trình hút và một chu trình đẩy cũng có thể chứa các khoảng lang thang. Khái niệm này quan trọng nhất khi $\rho$ vô tỉ.

## Ví dụ của Denjoy

Trường hợp thứ hai có thể xảy ra không? Denjoy trả lời là có, bằng một cách dựng thổi phồng một quỹ đạo của một phép quay. Cố định một số vô tỉ $\alpha$ và các số dương $\ell_n$, $n \in \mathbb{Z}$, với $L = \sum_n \ell_n < 1$. Cắt đường tròn tại mỗi điểm $n\alpha$ của quỹ đạo của $0$ và chèn vào đó một cung $I_n$ có độ dài $\ell_n$. Sau đó co kết quả theo hệ số $1 - L$ bên ngoài các cung mới, để lại được một đường tròn có độ dài $1$. Phép quay, vốn gửi $n\alpha$ tới $(n + 1)\alpha$, khi đó cho một ánh xạ gửi mỗi $I_n$ tới $I_{n+1}$.

::: proposition prop:rotn-denjoy-example (Ví dụ của Denjoy)
Với mọi số vô tỉ $\alpha$ có một đồng phôi đường tròn $f$ với $\rho(f) = \alpha$ có một khoảng lang thang. Tập $\Omega$ của nó là một tập Cantor. Nếu $\ell_{n+1}/\ell_n \to 1$ khi $|n| \to \infty$, thì có thể chọn $f$ là một vi phôi $C^1$.
:::

::: proof
Với $\theta \in [0, 1)$ đặt
$$ g(\theta) = (1 - L) \theta + \sum \{ \ell_n : 0 \le \{ n\alpha \} < \theta \} , $$
trong đó $\{ \cdot \}$ là phần lẻ. Hàm $g$ tăng chặt, và nó nhảy một đoạn $\ell_n$ tại $\theta = \{ n\alpha \}$, từ $g(\theta^-)$ tới giá trị $g(\theta^-) + \ell_n$ đạt được từ bên phải. Gọi $I_n$ là khoảng mở giữa hai giá trị này. Các cung $I_n$ rời nhau, và tổng độ dài của chúng là $L$. Định nghĩa $f$ trên bao đóng $C$ của ảnh của $g$ bởi $f(g(\theta)) = g(\theta + \alpha)$, với các đối số lấy theo modulo $1$, và trên mỗi $I_n$ là ánh xạ affine tăng lên $I_{n+1}$. Ánh xạ $f$ tăng và là toàn ánh, nên nó là một đồng phôi đường tròn. Mỗi $I_n$ là một khoảng lang thang, vì $f^k(I_n) = I_{n+k}$.

Ánh xạ $\theta \mapsto g(\theta)$ có ánh xạ ngược là một ánh xạ liên tục không giảm $h$, hằng trên mỗi $\overline{I_n}$, và $h \circ f = R_\alpha \circ h$. Vậy $\rho(f) = \rho(R_\alpha) = \alpha$, theo lập luận của @prop:rotn-conjugacy cho một ánh xạ bậc $1$ chỉ đơn điệu (@exr:rotn-semiconjugate-rho). Tập $\Omega$ là phần bù của hợp các $I_n$, và nó có phần trong rỗng vì quỹ đạo của $0$ dưới $R_\alpha$ trù mật. Với phiên bản $C^1$, ta thay các ánh xạ affine trên $I_n$ bằng các vi phôi có đạo hàm bằng $1$ tại cả hai đầu mút và gần $\ell_{n+1}/\ell_n$ ở bên trong. Điều kiện $\ell_{n+1}/\ell_n \to 1$ làm cho đạo hàm liên tục tại các điểm của $\Omega$. Ta bỏ qua các chi tiết, có trong [@denjoy1932].
:::

Các độ dài $\ell_n = c/((|n| + 2)(|n| + 3))$ thỏa mãn điều kiện này, với một $c > 0$ nhỏ. @fig:rotn-denjoy cho thấy cách dựng với tỉ số vàng $\alpha = (\sqrt5 - 1)/2$, và @fig:rotn-semiconjugacy cho thấy phép nửa liên hợp $h$, một hàm có một bậc phẳng trên mỗi cung được chèn vào, giống hàm Cantor của N3 (@prop:bv-cantor-function).

::: figure fig:rotn-denjoy {fig=n10-rotn-denjoy panels=2 width=1.0}
Cách dựng của Denjoy với $\alpha = (\sqrt5 - 1)/2$, với $\ell_n = c/((|n| + 2)(|n| + 3))$ và $c = \frac35$, sao cho $L = \frac12$. (a) Các cung $I_n$ với $|n| \le 8$, vẽ trên đường tròn thành các cung đậm, các cung với $|n| \le 4$ được ghi nhãn bằng $n$; ánh xạ gửi $I_n$ lên $I_{n+1}$. (b) Đồ thị của ánh xạ $f$ trên $[0, 1)$, affine với hệ số góc $\ell_{n+1}/\ell_n$ trên mỗi $I_n$, cho các cung với $|n| \le 40$.
:::

::: figure fig:rotn-semiconjugacy {fig=n10-rotn-semiconjugacy panels=1 width=0.6}
Phép nửa liên hợp $h$ của ví dụ của Denjoy trong @fig:rotn-denjoy, với $h \circ f = R_\alpha \circ h$. Nó hằng trên mỗi khoảng lang thang $I_n$, tại giá trị $\{ n\alpha \}$, và chỉ tăng trên tập Cantor $\Omega$. Các bậc được vẽ với $|n| \le 40$; chúng phủ $\frac12 - \frac{2c}{43} = 0.47$ độ dài của $[0, 1]$.
:::

Ví dụ của Denjoy không thể làm trơn thêm nhiều được nữa. @sec:rotn-denjoy chỉ ra rằng một vi phôi $C^2$ có số quay vô tỉ không có khoảng lang thang nào.

::: check chk:rotn-irrational
1. Một đồng phôi đường tròn với $\rho = \sqrt2 - 1$ có thể có một điểm $x$ với $f^5(x) = x$ không?
2. Cho $f$ liên hợp với phép quay $R_\rho$ với $\rho$ vô tỉ. Vì sao mọi quỹ đạo của $f$ đều trù mật?
3. Trong ví dụ của Denjoy, $\omega(x)$ bằng gì với một điểm $x$ của $I_0$?
:::
