---
title: "Các dãy Pell"
source: content/F5-computability/13-hilberts-tenth-problem/03-mrdp-pell.md
source_hash: "f0c1c0dc"
translator: agent
reviewed_by: ""
---

Con đường từ đa thức đến phép lũy thừa đi qua một họ phương trình, $x^2 - (a^2 - 1) y^2 = 1$. Các nghiệm của nó tăng như các lũy thừa, và số dư của chúng tuân theo những quy tắc đủ chặt để có thể viết thành phương trình.

## Các dãy

Cố định $a \ge 2$ và đặt $d = a^2 - 1$. Vì $(a - 1)^2 < d < a^2$, $d$ không là số chính phương, nên $\sqrt{d}$ là số vô tỉ và $r + s \sqrt{d}$ với các số nguyên $r, s$ xác định $r$ và $s$.

::: definition def:mrdp-pell-sequence (Dãy Pell)
Với $a \ge 2$ và $n \ge 0$, các số tự nhiên $x_n(a)$ và $y_n(a)$ được định nghĩa bởi
$$ x_n(a) + y_n(a) \sqrt{d} = (a + \sqrt{d})^n , \qquad d = a^2 - 1 . $$
:::

::: lean def:mrdp-pell-sequence
:::

Đây là **các dãy Pell** của $a$. Ta viết $x_n$ và $y_n$ khi $a$ đã cố định. Như vậy $x_0 = 1$, $y_0 = 0$, $x_1 = a$ và $y_1 = 1$. Với $a = 2$ các cặp là $(1, 0)$, $(2, 1)$, $(7, 4)$, $(26, 15)$, $(97, 56)$.

Ánh xạ $r + s \sqrt{d} \mapsto r - s \sqrt{d}$ bảo toàn tổng và tích, nên $x_n - y_n \sqrt{d} = (a - \sqrt{d})^n$. Nhân hai đẳng thức với nhau cho $x_n^2 - d y_n^2 = (a^2 - d)^n = 1$. Vì $(a + \sqrt{d})^{-1} = a - \sqrt{d}$, so sánh $(a + \sqrt{d})^{m \pm n}$ với tích của các lũy thừa cho ta các công thức cộng
$$ x_{m \pm n} = x_m x_n \pm d \, y_m y_n , \qquad y_{m \pm n} = x_n y_m \pm x_m y_n , $$
với $n \le m$ khi lấy dấu trừ. Cộng các công thức cho $m + 1$ và $m - 1$ cho ta các hệ thức truy hồi
$$ x_{m + 1} = 2a \, x_m - x_{m - 1} , \qquad y_{m + 1} = 2a \, y_m - y_{m - 1} . $$
Theo công thức cộng, $y_{m + 1} = x_m + a y_m > y_m$, nên $y_n$ tăng và $y_n \ge n$, và tương tự $x_n$ tăng. Khi đó hệ thức truy hồi cho $(2a - 1) y_m \le y_{m + 1} \le 2a \, y_m$, nên $(2a - 1)^n \le y_{n + 1} \le (2a)^n$ (@fig:mrdp-growth). Một ước chung của $x_n$ và $y_n$ chia hết $x_n^2 - d y_n^2 = 1$, nên $\gcd(x_n, y_n) = 1$.

::: figure fig:mrdp-growth {fig=f5-mrdp-growth width=0.9}
$y_n(a)$ với $a = 2, 4, 10$ và $1 \le n \le 12$, trên thang lôgarit. Mỗi dãy nằm giữa hai đường $(2a - 1)^{n - 1}$ và $(2a)^{n - 1}$, nên độ dốc cho biết $a$.
:::

::: theorem thm:mrdp-pell-solutions (Mọi nghiệm)
Cho $a \ge 2$. Các nghiệm $(x, y) \in \mathbb{N}^2$ của $x^2 - (a^2 - 1) y^2 = 1$ chính là các cặp $(x_n(a), y_n(a))$ với $n \ge 0$.
:::

::: proof
Các cặp này là nghiệm. Với chiều ngược lại, ta dùng quy nạp mạnh theo $y$, với bất biến rằng mọi nghiệm có thành phần thứ hai nhỏ hơn $y$ đều là một $(x_m, y_m)$ nào đó. Cho $(x, y)$ là một nghiệm. Nếu $y = 0$ thì $x = 1 = x_0$. Nếu $y \ge 1$, đặt
$$ x' + y' \sqrt{d} = (x + y \sqrt{d})(a - \sqrt{d}) , \quad \text{that is,} \quad x' = a x - d y , \; y' = a y - x . $$
Khi đó $x'^2 - d y'^2 = 1$ theo cùng quy tắc như trên. Ta có $y' < y$, vì $(a - 1)^2 y^2 < 1 + d y^2 = x^2$ do $(a - 1)^2 < d$. Ta có $y' \ge 0$, vì $x^2 = 1 + d y^2 \le a^2 y^2$ do $y \ge 1$. Và $x' > 0$, vì $d^2 y^2 < a^2 (1 + d y^2) = a^2 x^2$ do $d < a^2$. Theo bất biến, $(x', y') = (x_m, y_m)$ với $m$ nào đó, và $x + y \sqrt{d} = (x_m + y_m \sqrt{d})(a + \sqrt{d})$ cho $(x, y) = (x_{m + 1}, y_{m + 1})$.
:::

::: lean thm:mrdp-pell-solutions
:::

@fig:mrdp-pell minh họa các bước với $a = 2$.

::: figure fig:mrdp-pell {fig=f5-mrdp-pell width=0.9}
Hyperbol $x^2 - 3 y^2 = 1$ cùng các nghiệm $(1, 0)$, $(2, 1)$, $(7, 4)$, $(26, 15)$ của nó trong $\mathbb{N}^2$. Mỗi mũi tên nhân $x + y \sqrt{3}$ với phần tử khả nghịch $2 + \sqrt{3}$, phép này đưa $(x, y)$ thành $(2x + 3y, x + 2y)$.
:::

## Đồng dư thức

::: proposition prop:mrdp-congruences (Các đồng dư thức của các dãy Pell)
Cho $a \ge 2$ và $n, t \ge 0$.

1. $y_n \equiv n \pmod{a - 1}$ và $y_n \equiv n \pmod 2$.
2. Nếu $b \ge 2$ và $a \equiv b \pmod c$ thì $x_n(a) \equiv x_n(b)$ và $y_n(a) \equiv y_n(b) \pmod c$.
3. Nếu $1 \le m \le a$ thì $x_n - y_n (a - m) \equiv m^n \pmod{2am - m^2 - 1}$.
4. Nếu $n \ge 1$ thì $y_n \mid y_t$ đúng khi $n \mid t$, và $y_n^2 \mid y_t$ kéo theo $y_n \mid t$.
5. Nếu $n \ge 1$ thì $x_{2n + j} \equiv -x_j$ và $x_{4n + j} \equiv x_j \pmod{x_n}$ với mọi $j \ge 0$, và $x_{2n - j} \equiv -x_j$ và $x_{4n - j} \equiv x_j \pmod{x_n}$ với $0 \le j \le 2n$.
:::

::: proof
Với các phần 1 đến 3, hai vế nhận cùng giá trị tại $n = 0$ và $n = 1$, và cả hai đều thỏa mãn $u_{n + 1} \equiv 2a \, u_n - u_{n - 1}$ theo môđun đang xét, nên chúng trùng nhau theo quy nạp theo $n$. Với phần 1, $n + 1 = 2n - (n - 1)$ và $2a \equiv 2 \pmod{a - 1}$, còn theo môđun $2$ cả hai vế thỏa mãn $u_{n + 1} \equiv u_{n - 1}$. Với phần 2, các hệ thức truy hồi cho $a$ và cho $b$ trùng nhau theo môđun $c$. Với phần 3, các giá trị tại $0$ và $1$ là $1$ và $a - (a - m) = m$, và $m^{n + 1} = 2a \, m^n - m^{n - 1} + m^{n - 1} (m^2 - 2am + 1)$.

Với phần 4, nếu $t = n l$ thì $y_n \mid y_{nl}$ theo quy nạp theo $l$, từ $y_{n(l + 1)} = x_n y_{nl} + x_{nl} y_n$. Ngược lại, giả sử $y_n \mid y_t$, và viết $t = q n + r$ với $0 \le r < n$. Khi đó $y_t = x_r y_{qn} + x_{qn} y_r$, nên $y_n \mid x_{qn} y_r$. Một số nguyên tố chia hết cả $y_n$ và $x_{qn}$ sẽ chia hết cả $y_{qn}$ và $x_{qn}$, nên $y_n \mid y_r$. Vì $y_r < y_n$, ta có $y_r = 0$ và $r = 0$. Với khẳng định thứ hai, đặt $t = nl$ và khai triển $(x_n + y_n \sqrt{d})^l$ theo định lý nhị thức. Các số hạng chứa $y_n^3$ hoặc lũy thừa cao hơn bị triệt tiêu theo môđun $y_n^3$, nên $y_{nl} \equiv l \, x_n^{l - 1} y_n \pmod{y_n^3}$. Bây giờ $y_n^2 \mid y_{nl}$ cho $y_n \mid l \, x_n^{l - 1}$, nên $y_n \mid l$ và $y_n \mid t$.

Với phần 5, các công thức cộng cho $x_{2n} = 2 x_n^2 - 1 \equiv -1$ và $y_{2n} = 2 x_n y_n \equiv 0 \pmod{x_n}$. Vậy $x_{2n + j} = x_{2n} x_j + d \, y_{2n} y_j \equiv -x_j$ với mọi $j \ge 0$, và $x_{2n - j} = x_{2n} x_j - d \, y_{2n} y_j \equiv -x_j$ với $j \le 2n$. Dùng dấu cộng thêm một lần nữa, $x_{4n \pm j} = x_{2n + (2n \pm j)} \equiv -x_{2n \pm j} \equiv x_j$.
:::

::: lean prop:mrdp-congruences
:::

Theo phần 5, $x_t \bmod x_n$ tuần hoàn theo $t$ với chu kỳ $4n$. Theo phần 2, các số dư theo môđun $c$ chỉ phụ thuộc vào $a \bmod c$ (@fig:mrdp-congruence).

::: figure fig:mrdp-congruence {fig=f5-mrdp-congruence width=1.0}
$x_n(3)$ và $x_n(8)$ theo môđun $5$ với $n \le 23$. Vì $3 \equiv 8 \pmod 5$, hai hàng trùng nhau, theo phần 2 của @prop:mrdp-congruences. Cả hai đều lặp lại khối $1, 3, 2, 4, 2, 3$ có độ dài $6$.
:::

Sự kiện cuối cùng là cốt lõi của lập luận của Matiyasevich. Nó khôi phục một chỉ số từ một số dư, như @fig:mrdp-step-down minh họa với $a = 2$.

::: proposition prop:mrdp-step-down (Bổ đề bước xuống)
Cho $n \ge 1$, $0 < i \le n$ và $0 \le j < 4n$. Nếu $x_i \equiv x_j \pmod{x_n}$ thì $j = i$ hoặc $j = 4n - i$.
:::

::: proof
Trước hết, $2 x_{n - 1} < x_n$ trừ khi $a = 2$ và $n = 1$. Với $n \ge 2$, hệ thức truy hồi cho $x_n \ge (2a - 1) x_{n - 1} \ge 3 x_{n - 1}$, và với $n = 1$ thì $x_0 = 1$ và $x_1 = a$. Khi đó các số dư của $x_0 < \cdots < x_{n - 1}$ nằm trong $(0, x_n / 2)$, số dư của $x_n$ là $0$, và theo phần 5 của @prop:mrdp-congruences các số dư của $x_{n + 1}, \dots, x_{2n}$ là $x_n - x_{n - 1}, \dots, x_n - x_0$, nằm trong $(x_n / 2, x_n)$. Vậy $x_0, \dots, x_{2n}$ đôi một không đồng dư theo môđun $x_n$. Với $a = 2$ và $n = 1$ các số dư của $x_0, x_1, x_2$ là $1, 0, 1$, và sự trùng nhau duy nhất là giữa các chỉ số $0$ và $2$.

Nếu $j \le 2n$, điều này cho $j = i$, vì $0 < i \le n$ giữ $i$ nằm ngoài sự trùng nhau đó. Nếu $2n < j < 4n$ thì $x_j \equiv x_{4n - j}$ theo phần 5, với $0 < 4n - j < 2n$, nên $4n - j = i$.
:::

::: lean prop:mrdp-step-down
:::

::: figure fig:mrdp-step-down {fig=f5-mrdp-step-down width=1.0}
Bổ đề bước xuống với $a = 2$ và $n = 3$, với $x_3 = 26$. Hàng trên: $j = 0, \dots, 11$. Hàng dưới: $x_j \bmod 26$. Hàng này đối xứng, $x_j \equiv x_{12 - j}$ với $0 < j < 12$, và không có số dư nào khác lặp lại, nên $x_2 \equiv x_j$ chỉ khi $j = 2$ và $j = 10$.
:::

## Kiểm tra các sự kiện

::: algorithm alg:mrdp-pell (Các dãy Pell và các đồng dư thức của chúng)
Đầu vào: $a \ge 2$ và một cận $N$.

1. Đặt $x_0 = 1$, $x_1 = a$, $y_0 = 0$, $y_1 = 1$, và tính $x_k, y_k$ với $k \le N$ theo các hệ thức truy hồi, bằng số nguyên lớn.
2. Kiểm tra $x_k^2 - d y_k^2 = 1$, các công thức cộng, các cận của $y_k$, và các phần 1, 3 và 4 của @prop:mrdp-congruences với mọi chỉ số đến $N$. Kiểm tra phần 5 và @prop:mrdp-step-down theo môđun $x_m$ với mỗi $m$ có $4m \le N$.
:::

`CheckPell` chạy các phép kiểm tra với mọi $a \le 20$ với $N = 50$ và không gặp lỗi nào, và `TestShift` kiểm tra phần 2.

::: check chk:mrdp-pell
1. Hãy tính $x_3(3)$ và $y_3(3)$, và kiểm tra rằng chúng là nghiệm của $x^2 - 8 y^2 = 1$.
2. $y_{10}(5) \bmod 4$ bằng bao nhiêu?
3. Vì sao bổ đề bước xuống giả thiết $i > 0$?
:::
