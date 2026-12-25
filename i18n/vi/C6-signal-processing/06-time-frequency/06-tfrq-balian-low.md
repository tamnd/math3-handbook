---
title: "Vì sao không có cơ sở tốt nào"
source: content/C6-signal-processing/06-time-frequency/06-tfrq-balian-low.md
source_hash: "3c467358"
translator: agent
reviewed_by: ""
---

Các nguyên tử $g_{na, mb}$ có thể tạo thành một cơ sở trực chuẩn của $L^2(\mathbb{R})$ với một cửa sổ $g$ có hộp nhỏ không? Một cơ sở như vậy cần $ab = 1$: với $ab > 1$ không có khung nào, và với $ab < 1$ luôn có sự dư thừa [@grochenig2001, Chapter 7]. Ta bắt đầu với hai cơ sở có thật (@fig:tfrq-extremes).

::: example ex:tfrq-extremes (Hai cơ sở trực chuẩn)
Cho $a = b = 1$.

1. Cho $g = \mathbf{1}_{[0, 1)}$. Với $n$ cố định, các hàm $e^{2\pi i m t} \mathbf{1}_{[n, n + 1)}(t)$ là một cơ sở trực chuẩn của $L^2([n, n + 1))$, nên tất cả các hàm này gộp lại là một cơ sở trực chuẩn của $L^2(\mathbb{R})$. Độ phân tán là $\Delta(g) = \frac{1}{\sqrt{12}}$. Nhưng $|\hat g(\xi)| = \frac{|\sin \pi\xi|}{\pi |\xi|}$, và
$$ \int_{-R}^R \xi^2 \, |\hat g(\xi)|^2 \, d\xi = \frac{1}{\pi^2} \int_{-R}^R \sin^2 \pi\xi \, d\xi = \frac{1}{\pi^2} \Big( R - \frac{\sin 2\pi R}{2\pi} \Big) . $$ {#eq:tfrq-box-energy}
Giá trị này tăng không bị chặn, nên $\Delta(\hat g) = \infty$.
2. Cho $g$ là hàm có $\hat g = \mathbf{1}_{[-1/2, 1/2)}$, tức là $g(t) = \frac{\sin \pi t}{\pi t}$. Biến đổi của $g_{n, m}$ là $e^{-2\pi i n \xi} \, \hat g(\xi - m)$, vì $e^{2\pi i n m} = 1$. Vậy theo phần 1 và định lý Plancherel, đây cũng là một cơ sở trực chuẩn. Bây giờ $\Delta(\hat g) = \frac{1}{\sqrt{12}}$ và $\Delta(g) = \infty$.
:::

::: figure fig:tfrq-extremes {fig=c6-tfrq-extremes width=0.95}
Các cửa sổ của hai cơ sở trực chuẩn (bên trái) và các biến đổi của chúng (bên phải). Hàm hộp $\mathbf{1}_{[-1/2, 1/2)}$ (trên) ngắn theo thời gian, và biến đổi của nó chỉ giảm như $\frac{1}{|\xi|}$. Với $\frac{\sin \pi t}{\pi t}$ (dưới) các vai trò đổi chỗ cho nhau.
:::

Một bước nhảy của cửa sổ làm cho độ phân tán của biến đổi của nó thành vô hạn. Một cửa sổ trơn hơn có làm tốt hơn được không? Câu trả lời là **định lý Balian-Low**.

::: theorem thm:tfrq-balian-low (Balian và Low) {lean="none: Mathlib has no Balian-Low theorem, which needs the Zak transform and its zeros"}
Cho $g \in L^2(\mathbb{R})$ và $ab = 1$. Nếu hệ Gabor của $g$ với các bước $a$, $b$ là một cơ sở trực chuẩn của $L^2(\mathbb{R})$ thì
$$ \Delta(g) = \infty \quad \text{hoặc} \quad \Delta(\hat g) = \infty . $$ {#eq:tfrq-balian-low}
:::

::: proof
Chứng minh này là của Battle [@battle1988]. Ta so sánh toán tử vị trí và toán tử tần số trên cơ sở này.

Ánh xạ $f(t) \mapsto \sqrt a \, f(at)$ là unita. Nó biến $g_{na, mb}$ thành $e^{2\pi i m t} \sqrt a \, g(at - na)$, nguyên tử ứng với cửa sổ $\sqrt a \, g(a \, \cdot)$ và các bước $1$ và $1$. Nó chỉ thay đổi hai độ phân tán bằng các thừa số $\frac1a$ và $a$. Vậy ta có thể lấy $a = b = 1$.

Giả sử cả hai độ phân tán hữu hạn. Khi đó các hàm $u(t) = t \, g(t)$ và $v$ với $\hat v(\xi) = \xi \, \hat g(\xi)$ nằm trong $L^2(\mathbb{R})$. Khẳng định thứ nhất là
$$ \langle u, g_{n, m} \rangle = \langle g_{-n, -m}, u \rangle , \qquad \langle v, g_{n, m} \rangle = \langle g_{-n, -m}, v \rangle , \qquad n, m \in \mathbb{Z} . $$ {#eq:tfrq-battle}
Với $t = s + n$ và $e^{2\pi i m n} = 1$,
$$ \langle u, g_{n, m} \rangle = \int_{\mathbb{R}} t \, \overline{g(t)} \, e^{2\pi i m t} g(t - n) \, dt = \int_{\mathbb{R}} (s + n) \, \overline{g(s + n)} \, e^{2\pi i m s} g(s) \, ds = \langle g_{-n, -m}, u \rangle + n \, \langle g_{-n, -m}, g \rangle . $$
Số hạng cuối bằng $0$: với $n = 0$ là do thừa số $n$, và với $n \ne 0$ là vì $g_{-n, -m}$ và $g = g_{0, 0}$ trực giao. Với $v$ ta dùng các biến đổi. Theo định lý Plancherel và phép thế $\xi = \eta + m$,
$$ \langle v, g_{n, m} \rangle = \int_{\mathbb{R}} \xi \, \overline{\hat g(\xi)} \, e^{-2\pi i n \xi} \hat g(\xi - m) \, d\xi = \langle g_{-n, -m}, v \rangle + m \, \langle g_{-n, -m}, g \rangle , $$
và số hạng cuối lại bằng $0$.

Các nguyên tử là một cơ sở trực chuẩn, nên đẳng thức Parseval (@thm:hilb-parseval) và @eq:tfrq-battle cho
$$ \langle u, v \rangle = \sum_{n, m} \langle u, g_{n, m} \rangle \, \langle g_{n, m}, v \rangle = \sum_{n, m} \langle g_{-n, -m}, u \rangle \, \langle v, g_{-n, -m} \rangle = \langle v, u \rangle . $$
Vậy $\langle u, v \rangle$ là số thực. Nhưng hàm có biến đổi $2\pi i \xi \hat g$ là $2\pi i v$, và phần đầu của @eq:uncp-cs với $f = g$ nói rằng
$$ \lVert g \rVert^2 = -2 \operatorname{Re} \langle u, 2\pi i v \rangle = 4\pi \operatorname{Im} \langle u, v \rangle = 0 . $$
Điều này mâu thuẫn với $\lVert g \rVert = 1$.
:::

Định lý cũng đúng với các khung: nếu một hệ Gabor với $ab = 1$ là một khung thì $\Delta(g) = \infty$ hoặc $\Delta(\hat g) = \infty$. Ta phát biểu điều này không kèm chứng minh; xem [@benedetto1994] và [@grochenig2001, Chapter 8]. Nói riêng, lựa chọn của Gabor, cửa sổ Gauss với $ab = 1$, không cho một khung. Với $ab < 1$ trở ngại này biến mất, như @prop:tfrq-smooth-tight cho thấy. Vậy với các hàm mũ, ta phải chọn giữa một cơ sở trực chuẩn và một cửa sổ tốt.

::: check chk:tfrq-balian-low
1. Tính tích phân trong @eq:tfrq-box-energy với $R = 100$.
2. Bướu côsin của @ex:tfrq-cosine-bump có hai độ phân tán hữu hạn. Vì sao nó không mâu thuẫn với định lý?
3. Chứng minh dùng tính đầy đủ của các nguyên tử ở chỗ nào?
:::
