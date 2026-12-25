---
title: Nội suy Hermite
source: content/C1-numerical-analysis/03-interpolation/06-itp-hermite.md
source_hash: "f1b1879c"
translator: agent
reviewed_by: ""
---

Một chiếc xe đi qua hai cột mốc. Tại mỗi cột mốc, ta biết vị trí và tốc độ của nó. Một quỹ đạo khớp với các vị trí nhưng không khớp với các tốc độ sẽ làm tốc độ của xe nhảy vọt tại các cột mốc. Với hai giá trị và hai hệ số góc, ta có bốn điều kiện, và một đa thức bậc ba có bốn hệ số. Phép nội suy đồng thời các giá trị và các đạo hàm là nội suy Hermite.

## Bài toán

::: definition def:itp-hermite (Nội suy Hermite)
Cho $x_0, \dots, x_n$ phân biệt và cho $f_j$ và $f'_j$ là các số đã cho. **Nội suy Hermite** tìm $p \in \mathcal{P}_{2n + 1}$ với
$$ p(x_j) = f_j \quad \text{và} \quad p'(x_j) = f'_j , \qquad j = 0, \dots, n . $$ {#eq:itp-hermite}
:::

::: lean def:itp-hermite
:::

Có $2n + 2$ điều kiện và $\dim \mathcal{P}_{2n + 1} = 2n + 2$. Định lý sau cho sự tồn tại, tính duy nhất và sai số cùng một lúc.

::: theorem thm:itp-hermite (Nội suy Hermite) {lean="none: Mathlib không có nội suy Hermite, và công thức sai số cần định lý Rolle 2n + 2 lần"}
Bài toán @eq:itp-hermite có đúng một nghiệm. Nếu $f_j = f(x_j)$ và $f'_j = f'(x_j)$ với $f \in C^{2n + 2}[a, b]$, thì với mỗi $x \in [a, b]$ có một $\xi$ trong khoảng nhỏ nhất chứa $x$ và các nút, với
$$ f(x) - p(x) = \frac{f^{(2n + 2)}(\xi)}{(2n + 2)!} \, \ell(x)^2 . $$ {#eq:itp-hermite-error}
:::

::: proof
Ánh xạ $p \mapsto (p(x_0), p'(x_0), \dots, p(x_n), p'(x_n))$ là ánh xạ tuyến tính từ $\mathcal{P}_{2n + 1}$ vào $\mathbb{R}^{2n + 2}$. Nếu $p$ thuộc hạt nhân của nó, mỗi $x_j$ là một không điểm kép của $p$, nên $\ell^2$ chia hết $p$. Vì $\ell^2$ có bậc $2n + 2$, nên $p = 0$. Một ánh xạ tuyến tính đơn ánh giữa hai không gian có cùng số chiều hữu hạn là toàn ánh, nên bài toán có một nghiệm.

Với sai số, cho $x$ khác các nút và chọn $K$ để $g(t) = f(t) - p(t) - K \ell(t)^2$ bằng không tại $t = x$. Khi đó $g$ có $n + 2$ không điểm phân biệt $x_0, \dots, x_n, x$. Theo định lý Rolle (@thm:rolle), $g'$ có $n + 1$ không điểm nằm hẳn giữa chúng, và $g'$ cũng triệt tiêu tại $n + 1$ nút. $2n + 2$ không điểm này của $g'$ là phân biệt. Áp dụng định lý Rolle thêm $2n + 1$ lần nữa cho một $\xi$ với $g^{(2n + 2)}(\xi) = 0$, tức là $f^{(2n + 2)}(\xi) = K (2n + 2)!$.
:::

## Bảng với nút trùng nhau

Dạng Newton dùng được cho dữ liệu Hermite. Liệt kê mỗi nút hai lần, $z_0 = z_1 = x_0$, $z_2 = z_3 = x_1$ và cứ thế, rồi dựng bảng tỉ sai phân với $f[x_j, x_j] = f'_j$ theo @eq:itp-confluent. Đa thức
$$ p(x) = \sum_{k = 0}^{2n + 1} f[z_0, \dots, z_k] \prod_{i = 0}^{k - 1} (x - z_i) $$
giải @eq:itp-hermite: nó là giới hạn của các đa thức nội suy tại các nút phân biệt $z_i$ dồn lại từng cặp, và các đa thức nội suy đó khớp với $f$ và các tỉ sai phân của nó.

::: example ex:itp-hermite-cubic (Một đa thức nội suy Hermite bậc ba)
Lấy $p(0) = 0.2$, $p'(0) = 1.5$, $p(1) = 0.8$ và $p'(1) = -1$. Bảng trên $z = 0, 0, 1, 1$ có cột thứ nhất $f[0, 0] = 1.5$, $f[0, 1] = 0.6$, $f[1, 1] = -1$. Cột tiếp theo là $f[0, 0, 1] = 0.6 - 1.5 = -0.9$ và $f[0, 1, 1] = -1 - 0.6 = -1.6$, và phần tử cuối là $f[0, 0, 1, 1] = -1.6 + 0.9 = -0.7$. Vậy
$$ p(x) = 0.2 + 1.5 x - 0.9 x^2 - 0.7 x^2 (x - 1) , $$
và $p(1) = 0.8$, $p'(1) = 1.5 - 1.8 - 0.7 = -1$. @fig:itp-hermite cho thấy đa thức bậc ba này.
:::

::: figure fig:itp-hermite {fig=c1-itp-hermite width=0.7}
Đa thức nội suy Hermite bậc ba của @ex:itp-hermite-cubic trên $[0, 1]$. Nó bắt đầu tại $0.2$ với hệ số góc $1.5$ và kết thúc tại $0.8$ với hệ số góc $-1$ (các tiếp tuyến nét đứt); đỉnh của nó gần $0.92$.
:::

Trên một khoảng độ dài $h$, @eq:itp-hermite-error với $n = 1$ cho cận sai số $\lVert f^{(4)} \rVert_\infty h^4/384$, vì $\lvert (x - x_0)(x - x_1) \rvert \le h^2/4$. Các mảnh Hermite bậc ba trên một lưới cho một hàm có đạo hàm cấp một liên tục, và chúng cần các hệ số góc của $f$.

## Các loại dữ liệu khác

Một phản ví dụ: không phải mọi tập điều kiện về giá trị và đạo hàm đều có nghiệm. Tìm $p \in \mathcal{P}_2$ với $p(-1) = f_0$, $p'(0) = d$ và $p(1) = f_1$. Với $p(x) = c_0 + c_1 x + c_2 x^2$, các điều kiện là $c_0 - c_1 + c_2 = f_0$, $c_1 = d$, $c_0 + c_1 + c_2 = f_1$. Điều kiện đầu và điều kiện cuối cho $c_1 = (f_1 - f_0)/2$, nên bài toán vô nghiệm trừ khi $d = (f_1 - f_0)/2$, và khi đó có vô số nghiệm. Các bài toán như vậy, với một đạo hàm tại một điểm mà giá trị không được cho, gọi là nội suy Birkhoff. Dữ liệu Hermite, nơi mỗi đạo hàm đi kèm mọi đạo hàm cấp thấp hơn tại cùng một điểm, luôn giải được; chứng minh của @thm:itp-hermite mở rộng được cho $p^{(i)}(x_j)$ với $i < m_j$.

::: pitfall pit:itp-hermite-slopes
Sai số @eq:itp-hermite-error giả thiết các hệ số góc là chính xác. Nếu các hệ số góc đến từ sai phân hữu hạn của dữ liệu, các sai số cỡ $h$ hoặc $h^2$ của chúng đi vào đa thức nội suy nhân với $h$, và bậc $h^4$ bị mất. @sec:itp-splines tránh dùng các hệ số góc.
:::

::: check chk:itp-hermite
1. Viết đa thức nội suy Hermite của $f(x) = x^4$ tại các nút $0$ và $1$.
2. Tìm sai số của đa thức nội suy ở câu 1 tại $x = \frac{1}{2}$, và so sánh với @eq:itp-hermite-error.
3. Bài toán Hermite với các giá trị, đạo hàm cấp một và cấp hai tại $n + 1$ nút có bao nhiêu điều kiện, và $p$ nằm trong không gian nào?
:::
