---
title: "Các phép quay của các nhóm compact"
source: content/N16-ergodic-theory/05-invariant-measures/04-uqe-groups.md
source_hash: "f842b763"
translator: agent
reviewed_by: ""
---

Một nhóm mêtric compact là một [[topological-group|nhóm tôpô]] mà tôpô của nó compact và được cho bởi một mêtric. Ta viết phép toán của nhóm dưới dạng tích, với phần tử đơn vị $e$. Xuyến là một ví dụ, với tổng đóng vai trò của tích.

::: definition def:uqe-group-rotation (Phép quay của nhóm)
Cho $G$ là một nhóm mêtric compact và $a \in G$. **Phép quay của nhóm** theo $a$ là ánh xạ $R_a(x) = ax$ của $G$.
:::

Đó là một đồng phôi với ánh xạ ngược $R_{a^{-1}}$.

::: lemma lem:uqe-closure (Các lũy thừa dương là đủ)
Cho $G$ là một nhóm mêtric compact và $a \in G$. Bao đóng $H$ của $\{ a^n : n \ge 1 \}$ là một nhóm con abel của $G$.
:::

::: proof
Giới hạn của các tích là tích của các giới hạn, nên $H$ đóng với phép lấy tích, và hai phần tử bất kỳ của $H$ giao hoán. Theo tính compact có $n_1 < n_2 < \dots$ sao cho $a^{n_j}$ hội tụ tới một $h$ nào đó. Ta có thể lấy $n_{j+1} - n_j \ge 2$. Khi đó $a^{n_{j+1} - n_j} \to h h^{-1} = e$ và $a^{n_{j+1} - n_j - 1} \to a^{-1}$. Mọi số mũ này đều dương, nên $H$ chứa $e$ và $a^{-1}$, và do đó chứa mỗi lũy thừa $a^n$ với $n \in \mathbb{Z}$. Nếu $h' = \lim a^{m_j}$ là một phần tử bất kỳ của $H$, thì $h'^{-1} = \lim a^{-m_j}$ cũng nằm trong $H$.
:::

N6 phát biểu mà không chứng minh rằng mỗi nhóm compact có một [[haar-measure|độ đo Haar]] (@thm:rmk-haar). Trong định lý tiếp theo, độ đo này đến từ phép quay.

::: theorem thm:uqe-group-rotation (Các phép quay của một nhóm compact)
Cho $G$ là một nhóm mêtric compact và $a \in G$. Các điều sau tương đương.

1. Các lũy thừa $a^n$ với $n \ge 1$ trù mật trong $G$.
2. Phép quay $R_a$ là ergodic duy nhất.
3. Có một độ đo xác suất Borel trên $G$ mà mỗi phép tịnh tiến trái $x \mapsto gx$ bảo toàn và $R_a$ là ergodic đối với nó.

Trong trường hợp này $G$ là nhóm abel, và phần tử duy nhất của $M(G, R_a)$ là độ đo Haar $m$ của $G$ với $m(G) = 1$.
:::

::: proof
*Từ 1 suy ra phần còn lại.* Theo @lem:uqe-closure $G$ là nhóm abel. Cho $\mu \in M(G, R_a)$, một độ đo tồn tại theo @prop:uqe-set. Cho $g \in G$ và $f \in C(G)$. Theo 1 có các $n_j \ge 1$ với $a^{n_j} \to g$. Tích phân của $f(a^{n_j} x)$ là $\int f \, d\mu$, và $f(a^{n_j} x) \to f(gx)$ với mỗi $x$. Theo định lý hội tụ bị trội $f(gx)$ có cùng tích phân, và theo @prop:mps-integral phép tịnh tiến theo $g$ bảo toàn $\mu$. Vậy $\mu$ là một độ đo Haar của $G$ như trong @def:rmk-haar.

Bây giờ cho $\mu, \nu \in M(G, R_a)$. Ta lấy tích phân của $f(xy) = f(yx)$ theo $x$ đối với $\mu$ và theo $y$ đối với $\nu$, theo cả hai thứ tự (@thm:fub-fubini). Vì các phép tịnh tiến bảo toàn cả hai độ đo, một thứ tự cho $\int f \, d\nu$ và thứ tự kia cho $\int f \, d\mu$. Vậy $\mu = \nu$. Điều này chứng minh 2 và khẳng định cuối. Theo @thm:uqe-extreme phần tử duy nhất của $M(G, R_a)$ là ergodic, nên 3 đúng.

*Từ 2 suy ra 1.* Giả sử bao đóng $H$ của các lũy thừa không phải là $G$, và cho $g \in G \setminus H$. Vì $H$ là một nhóm con, $H$ và $Hg$ rời nhau. Cả hai đều compact, và $R_a$ đưa mỗi tập vào chính nó. Vậy $R_a$ có hai độ đo bất biến, theo @prop:uqe-set.

*Từ 3 suy ra 1.* Cho $m$ là độ đo ở 3. Một tập mở khác rỗng $U$ có $m(U) > 0$, vì $G$ là hợp của hữu hạn tập tịnh tiến $gU$ có cùng độ đo. Theo @thm:uqe-generic có một $x \in G$ là điểm điển hình của $m$. Khi đó các điểm $a^n x$ với $n \ge 0$ gặp mỗi tập $U$ như vậy. Thật vậy, nếu không thì một hàm liên tục $f \ge 0$ bằng $0$ bên ngoài $U$ và không đồng nhất bằng $0$ sẽ có các trung bình bằng $0$, trong khi $\int f \, dm > 0$. Vậy các điểm $a^n x$ trù mật, và các lũy thừa $a^n = (a^n x) x^{-1}$ cũng vậy. Chúng nằm trong $H$, nên $H = G$.
:::

Trong trường hợp 1 mỗi quỹ đạo của $R_a$ đều trù mật. Vậy với các phép quay của các nhóm compact, ba tính chất sau có cùng nghĩa: [[minimal-set|cực tiểu]], ergodic đối với độ đo Haar, và ergodic duy nhất.

::: example ex:uqe-torus (Các phép quay của xuyến)
Cho $R_\alpha x = x + \alpha$ trên $\mathbb{T}^d$. Nếu $f \in L^2(m)$ có các hệ số Fourier $c_k$, thì các hệ số của $f \circ R_\alpha$ là $e^{2\pi i k \cdot \alpha} c_k$. Vậy $R_\alpha$ là ergodic đối với $m$ khi và chỉ khi $k \cdot \alpha$ không là số nguyên với mỗi $k \in \mathbb{Z}^d$ mà $k \ne 0$. Theo @thm:uqe-group-rotation đây cũng là điều kiện cho tính ergodic duy nhất. Với $\alpha = (\sqrt2, \sqrt3)$ điều kiện này đúng. Thật vậy, nếu $k_1 \sqrt2 + k_2 \sqrt3$ là một số nguyên, thì bình phương của nó cho thấy $2 k_1 k_2 \sqrt6$ là một số nguyên. Vậy $k_1$ hoặc $k_2$ là $0$, và khi đó số kia cũng vậy.
:::

## Đếm có nhớ

Cho một máy đếm trong cơ số $k$ có vô hạn chữ số, và viết chữ số hàng đơn vị trước. Vậy $x = x_0x_1x_2\ldots \in \Sigma_k$ biểu diễn $x_0 + x_1 k + x_2 k^2 + \dots$. Đặt $r_n(x) = x_0 + x_1 k + \dots + x_{n-1} k^{n-1}$ trong $\mathbb{Z} / k^n\mathbb{Z}$. Các dãy $(r_n)$ mà ta nhận được là các dãy có $r_{n+1} \equiv r_n \bmod k^n$ với mỗi $n \ge 1$. Chúng tạo thành một nhóm con đóng của tích của các nhóm hữu hạn này, và tích ấy là một nhóm mêtric compact. Ánh xạ $x \mapsto (r_n(x))_n$ là đơn ánh và liên tục trên không gian compact $\Sigma_k$, nên nó là một đồng phôi lên nhóm con này. Nó biến $\Sigma_k$ thành một nhóm abel compact, với phép cộng có nhớ sang bên phải.

::: definition def:uqe-odometer (Máy đếm cộng một có nhớ)
Cho $k \ge 2$. **Máy đếm cộng một có nhớ** (tiếng Anh: odometer) trong cơ số $k$ là phép quay $\tau(x) = x + 1$ của nhóm $\Sigma_k$, trong đó $1$ chỉ dãy $1000\ldots$
:::

Theo các chữ số, $\tau$ thay chữ số đầu tiên $x_j \ne k - 1$ bởi $x_j + 1$ và thay mỗi chữ số đứng trước nó bởi $0$ (@fig:uqe-odometer). Nếu mọi chữ số đều là $k - 1$, thì $\tau(x) = 000\ldots$

::: figure fig:uqe-odometer {fig=n16-uqe-odometer width=0.95}
Máy đếm cộng một có nhớ trong cơ số $2$, trên ba chữ số đầu tiên. Trái: tám tập trụ là các lá của một cây, với chữ số đầu tiên ở gốc. Các mũi tên cho thấy $\tau$, màu đen khi có nhớ. Phải: $\tau$ được xem như một ánh xạ của $[0, 1)$, trong đó $x$ được vẽ tại $\sum x_i 2^{-i-1}$. Ánh xạ này hoán vị các khoảng.
:::

::: proposition prop:uqe-odometer (Máy đếm cộng một có nhớ là ergodic duy nhất)
Máy đếm cộng một có nhớ trong cơ số $k$ là cực tiểu và ergodic duy nhất. Độ đo $m$ của nó có $m([w]) = k^{-l}$ với mỗi từ $w$ có độ dài $l$.
:::

::: proof
Các số $1, 2, \dots, k^l$ có mọi số dư modulo $k^l$, nên các bội của $1$ gặp mỗi tập trụ có độ dài $l$. Do đó chúng trù mật, và ta dùng @thm:uqe-group-rotation. Ánh xạ $\tau$ hoán vị $k^l$ tập trụ có độ dài $l$ theo một chu trình duy nhất, vì $r_l(\tau(x)) = r_l(x) + 1$. Vậy chúng đều có cùng độ đo.
:::

::: example ex:uqe-trailing-zeros (Các chữ số bằng không ở cuối)
Trong cơ số $2$, số các chữ số bằng không ở cuối của $n$ là số $v(n)$ các chữ số bằng không ở đầu của $n \cdot 1 \in \Sigma_2$. Các $x$ có đúng $j$ chữ số bằng không ở đầu tạo thành một tập trụ có độ dài $j + 1$, và hàm chỉ thị của nó liên tục. Vậy tỉ lệ các $n \le N$ có $v(n) = j$ dần tới $2^{-j-1}$.

Hàm $v$ không bị chặn, và @thm:erg-unique-uniform không cho trung bình của nó. Nhưng có $\lfloor N / 2^j \rfloor$ bội của $2^j$ không vượt quá $N$, nên $\sum_{n \le N} v(n) = \sum_{j \ge 1} \lfloor N / 2^j \rfloor$. Tổng này nằm giữa $N - \log_2 N - 1$ và $N$. Vậy trung bình của $v$ dần tới $1$. Với $N = 1000$ trung bình là $0.994$.
:::

::: check chk:uqe-groups
1. Cho $G$ là nhóm gồm sáu hoán vị của ba vật. Vì sao không phép quay nào của $G$ là ergodic đối với độ đo có khối lượng $\frac16$ tại mỗi điểm?
2. Tính $\tau(x)$ với $x = 2201\ldots$ trong cơ số $3$. Điểm nào được đưa tới $000\ldots$?
3. Phép quay của $\mathbb{T}^2$ theo $(\sqrt2, \sqrt2 + \frac12)$ có ergodic duy nhất không?
:::
