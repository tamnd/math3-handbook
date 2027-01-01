---
title: "Tính toán"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/09-hhgp-computing.md
source_hash: "c8ff9c2a"
translator: agent
reviewed_by: ""
---

Mục này tính hai số nguyên bằng cách đếm. Số thứ nhất là bậc của một ánh xạ đơn hình giữa các mặt cầu đã được tam giác phân. Số thứ hai là số móc nối của hai thớ của ánh xạ $(z, w) \mapsto [z^a : w^b]$ trên các điểm $[c : 1]$ với $c \ne 0$. Với các thớ này, chương trình tìm được $a b$ sai khác một dấu, đó là bất biến Hopf của @ex:hhgp-hopf-ab. Gói Go `examples/G10/degrees` thực hiện cả hai phép tính.

## Bậc từ một phép tam giác phân

Lấy đường tròn dưới dạng một lục giác và dưới dạng một tam giác, với các đỉnh $0, \ldots, 5$ và $0, 1, 2$. Ánh xạ đỉnh $v \mapsto v \bmod 3$ gửi mỗi cạnh của lục giác thành một cạnh của tam giác, nên nó định nghĩa một ánh xạ giữa các đường tròn. Mỗi cạnh của tam giác là ảnh của hai cạnh, cả hai theo cùng một chiều. Vậy ánh xạ quấn lục giác hai lần quanh tam giác, và bậc của nó là $2$. Quy tắc tổng quát đếm các đơn hình cao nhất nằm trên một đơn hình cao nhất, mỗi đơn hình với một dấu.

Cho $\mathcal{K}$ là một phức đơn hình hữu hạn có thứ tự (@def:shom-simplicial-complex). Như trong G5, nó là một phức Delta, và đơn hình $n$ chiều $\sigma = [v_0, \ldots, v_n]$ của nó với $v_0 < \cdots < v_n$ có ánh xạ đặc trưng $\sigma(t) = \sum_i t_i e_{v_i}$ trên $\Delta^n$. Một ánh xạ đơn hình $f \colon \mathcal{K} \to \mathcal{L}$ là một ánh xạ giữa các đỉnh gửi mỗi đơn hình lên một đơn hình. Ánh xạ không gian $|f| \colon |\mathcal{K}| \to |\mathcal{L}|$ của nó là hạn chế của ánh xạ tuyến tính $e_v \mapsto e_{f(v)}$, nên nó liên tục. Cho $\sigma$ là một đơn hình $n$ chiều có $n + 1$ đỉnh với các ảnh phân biệt. Khi đó $f(\sigma)$ là một đơn hình $n$ chiều $\tau = [w_0, \ldots, w_n]$, và có một hoán vị $\pi_\sigma$ của $\{ 0, \ldots, n \}$ với $f(v_i) = w_{\pi_\sigma(i)}$. Cho $A_\pi \colon \Delta^n \to \Delta^n$ là ánh xạ tuyến tính với $e_i \mapsto e_{\pi(i)}$. Khi đó
$$ |f| \circ \sigma = \tau \circ A_{\pi_\sigma} , $$ {#eq:hhgp-simplex-image}
vì cả hai vế đều gửi $t$ thành $\sum_i t_i e_{w_{\pi_\sigma(i)}}$.

::: lemma lem:hhgp-simplex-permutation (Hoán vị các đỉnh của một đơn hình) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $n \ge 1$, và cho $\pi$ là một hoán vị của $\{ 0, \ldots, n \}$. Khi đó $A_\pi$ cảm sinh phép nhân với dấu của $\pi$ trên $H_n(\Delta^n, \partial \Delta^n)$.
:::

::: proof
Ta có $A_{\pi \rho} = A_\pi A_\rho$, và dấu có tính nhân. Mỗi hoán vị là một tích các phép chuyển vị, nên ta có thể cho $\pi$ đổi chỗ $i$ và $j$. Khi đó $A = A_\pi$ đổi chỗ các tọa độ $t_i$ và $t_j$, và nó gửi $\partial \Delta^n$ vào chính nó. Vì $\Delta^n$ co rút được, dãy của cặp (@prop:exc-pair-sequence) cho một đẳng cấu $\partial \colon H_n(\Delta^n, \partial \Delta^n) \to \tilde{H}_{n-1}(\partial \Delta^n)$, và $\partial$ giao hoán với $A_*$ theo @thm:exc-long-exact. Vậy chỉ cần chỉ ra rằng $A_* = -1$ trên $\tilde{H}_{n-1}(\partial \Delta^n)$.

Với $n = 1$, tập $\partial \Delta^1$ là $\{ e_0, e_1 \}$. Nhóm $\tilde{H}_0$ được sinh bởi $e_1 - e_0$, và $A$ gửi nó thành $e_0 - e_1$. Cho $n \ge 2$, cho $b$ là trọng tâm của $\Delta^n$, và cho $P$ là mặt phẳng $\sum_k t_k = 1$ chứa $\Delta^n$. Phép chiếu xuyên tâm $\rho(x) = b + (x - b) / |x - b|$ gửi $\partial \Delta^n$ một cách đồng phôi lên mặt cầu đơn vị $S$ của $P$ tâm $b$, như trong chứng minh của @lem:exc-simplex-pair. Ánh xạ $A$ là một phép đẳng cự của $\mathbb{R}^{n+1}$ giữ cố định $b$, nên $A \rho = \rho A$. Trên $S$, ánh xạ $A$ là phép đối xứng qua siêu phẳng $t_i = t_j$ của $P$, siêu phẳng này chứa $b$. Lấy một phép đẳng cự từ $P$ lên $\mathbb{R}^n$ gửi $b$ thành $0$. Sau phép đó, $A$ là một phép đối xứng của $S^{n-1}$ qua một siêu phẳng đi qua $0$, nên nó có bậc $-1$ theo phần 6 của @thm:cell-degree-properties. Vậy $A_* = \rho_*^{-1} (-1) \rho_* = -1$.
:::

::: proposition prop:hhgp-simplicial-degree (Bậc từ các nghịch ảnh có dấu) {lean="none: phát biểu dùng đồng điều đơn hình và đồng điều kỳ dị, mà Mathlib không có"}
Cho $n \ge 1$, và cho $\mathcal{K}$ là một phức đơn hình hữu hạn có thứ tự, có số chiều $n$, với không gian đồng phôi với $S^n$.

1. Nhóm $H^\Delta_n(\mathcal{K}) \cong \mathbb{Z}$ được sinh bởi một chu trình $c_{\mathcal{K}} = \sum_\sigma \varepsilon_\sigma \sigma$ với $\varepsilon_\sigma = \pm 1$ với mỗi đơn hình $n$ chiều $\sigma$.
2. Cho $\mathcal{L}$ là một phức thứ hai như vậy, và cho $f \colon \mathcal{K} \to \mathcal{L}$ là một ánh xạ đơn hình. Cho $|\mathcal{K}|$ và $|\mathcal{L}|$ các phần tử sinh $\theta_*[c_{\mathcal{K}}]$ và $\theta_*[c_{\mathcal{L}}]$. Khi đó với mỗi đơn hình $n$ chiều $\tau$ của $\mathcal{L}$,
$$ \deg |f| = \varepsilon_\tau \sum_{f(\sigma) = \tau} \varepsilon_\sigma \operatorname{sign}(\pi_\sigma) , $$ {#eq:hhgp-simplicial-degree}
trong đó tổng chạy trên các đơn hình $n$ chiều $\sigma$ của $\mathcal{K}$ với $f(\sigma) = \tau$.
:::

::: proof
*Phần 1.* Không có đơn hình nào có số chiều $n + 1$, nên $H^\Delta_n(\mathcal{K})$ là nhóm các chu trình bậc $n$. Theo @thm:shom-simplicial-singular và @thm:exc-spheres, nó là nhóm cyclic vô hạn. Cho $c = \sum_\sigma m_\sigma \sigma$ sinh ra nó, cố định một đơn hình $n$ chiều $\tau$, và cho $y = \tau(b)$ với trọng tâm $b$. Các đơn hình mở rời nhau, nên $y$ không nằm trong đơn hình đóng $n$ chiều nào khác $\tau$. Cho $U$ là đơn hình mở của $\Delta^n$, và $U' = \tau(U)$. Tập này mở trong $|\mathcal{K}|$, vì phần bù của nó là hợp của các đơn hình đóng còn lại, và $\tau$ gửi $U$ một cách đồng phôi lên $U'$. Xét
$$ H_n(\Delta^n, \partial \Delta^n) \to H_n(\Delta^n, \Delta^n \setminus b) \xleftarrow{} H_n(U, U \setminus b) \xrightarrow{\tau_*} H_n(U', U' \setminus y) \to H_n(|\mathcal{K}|, |\mathcal{K}| \setminus y) . $$
Ánh xạ thứ nhất là một đẳng cấu: phép chiếu xuyên tâm từ $b$ co rút biến dạng $\Delta^n \setminus b$ về $\partial \Delta^n$, nên có thể áp dụng @thm:shom-homotopy-invariance, các dãy của hai cặp và @prop:exc-five-lemma. Ánh xạ thứ hai và ánh xạ thứ tư là các đẳng cấu theo @thm:exc-excision, và ánh xạ thứ ba được cảm sinh bởi một phép đồng phôi. Vì $\tau$ đơn ánh, hợp của các đẳng cấu này gửi $[\mathrm{id}_n]$ thành lớp của đơn hình kỳ dị $\tau$, nên lớp này sinh ra $H_n(|\mathcal{K}|, |\mathcal{K}| \setminus y)$ theo @lem:exc-simplex-pair. Ánh xạ $j \colon H_n(|\mathcal{K}|) \to H_n(|\mathcal{K}|, |\mathcal{K}| \setminus y)$ của @eq:cell-local-groups là một đẳng cấu. Nó gửi phần tử sinh $\theta_*[c]$ thành $m_\tau [\tau]$, vì mỗi $\sigma \ne \tau$ nằm trong $|\mathcal{K}| \setminus y$. Vậy $m_\tau = \pm 1$.

*Phần 2.* Cho $\mathcal{K}^{n-1}$ là hợp của các đơn hình có số chiều nhỏ hơn $n$, và tương tự với $\mathcal{L}$. Ánh xạ $F = |f|$ gửi $\mathcal{K}^{n-1}$ vào $\mathcal{L}^{n-1}$. Theo chứng minh của @thm:shom-simplicial-singular, $H_n(|\mathcal{L}|, \mathcal{L}^{n-1})$ là nhóm tự do trên các lớp $[\tau]$ của các đơn hình $n$ chiều. Cho $\sigma$ là một đơn hình $n$ chiều của $\mathcal{K}$. Nếu hai đỉnh của nó có cùng ảnh thì $F \circ \sigma$ có ảnh nằm trong $\mathcal{L}^{n-1}$, và lớp của nó bằng $0$. Nếu không, theo @eq:hhgp-simplex-image và @lem:hhgp-simplex-permutation,
$$ F_*[\sigma] = \tau_* (A_{\pi_\sigma})_* [\mathrm{id}_n] = \operatorname{sign}(\pi_\sigma) \, [\tau] \qquad \text{với } \tau = f(\sigma) . $$
Cho $d = \deg F$, sao cho $F_* \theta_*[c_{\mathcal{K}}] = d \, \theta_*[c_{\mathcal{L}}]$. Chuyển cả hai vế sang $H_n(|\mathcal{L}|, \mathcal{L}^{n-1})$. Điều này cho
$$ \sum_\sigma \varepsilon_\sigma \operatorname{sign}(\pi_\sigma) \, [f(\sigma)] = d \sum_\tau \varepsilon_\tau [\tau] , $$
trong đó tổng bên trái chạy trên các $\sigma$ có các đỉnh với ảnh phân biệt. So sánh các hệ số của $[\tau]$ và nhân với $\varepsilon_\tau = \pm 1$.
:::

Vế phải của @eq:hhgp-simplicial-degree không phụ thuộc vào $\tau$. Nếu $\mathcal{L} = \mathcal{K}$ thì $\deg |f|$ là bậc của một tự ánh xạ và không phụ thuộc vào phần tử sinh, nên cùng các dấu dùng được cho cả hai phía. Nếu $\mathcal{L} \ne \mathcal{K}$, việc đổi dấu của $c_{\mathcal{L}}$ làm đổi dấu của bậc.

Các dấu $\varepsilon_\sigma$ đến từ biên. Cho mặt $d_i \sigma$ của $\sigma$ là mặt $d_j \sigma'$ của một đơn hình $n$ chiều thứ hai $\sigma'$. Nếu không có đơn hình $n$ chiều nào khác có mặt này, hệ số của nó trong $\partial c$ là $\varepsilon_\sigma (-1)^i + \varepsilon_{\sigma'} (-1)^j$, nên $\varepsilon_{\sigma'} = -(-1)^{i+j} \varepsilon_\sigma$. Khi đó một cách chọn $\varepsilon$ tại một đơn hình cho các dấu của các đơn hình láng giềng của nó. Một vectơ các dấu $\pm 1$ là một chu trình thì bằng $\pm c_{\mathcal{K}}$, vì mỗi chu trình là một bội nguyên của $c_{\mathcal{K}}$.

::: algorithm alg:hhgp-simplicial-degree (Bậc của một ánh xạ đơn hình giữa các mặt cầu)
1. đầu vào: các đơn hình $n$ chiều của $\mathcal{K}$ và $\mathcal{L}$ dưới dạng các danh sách đỉnh tăng dần, ánh xạ đỉnh $f$, và một đơn hình $n$ chiều $\tau$ của $\mathcal{L}$
2. với $\mathcal{K}$ và với $\mathcal{L}$: đặt $\varepsilon = 1$ tại đơn hình đầu tiên, và cho mỗi đơn hình láng giềng qua các mặt $d_i \sigma = d_j \sigma'$ dấu $\varepsilon_{\sigma'} = -(-1)^{i+j} \varepsilon_\sigma$. Dừng với một lỗi nếu một mặt không nằm trong đúng hai đơn hình, nếu hai dấu không khớp nhau, hoặc nếu một đơn hình không nhận được dấu nào
3. $D \leftarrow 0$. Với mỗi đơn hình $n$ chiều $\sigma = [v_0, \ldots, v_n]$ của $\mathcal{K}$: nếu $f(v_0), \ldots, f(v_n)$ phân biệt và danh sách đã sắp xếp của chúng là $\tau$ thì cộng $\varepsilon_\sigma (-1)^N$ vào $D$. Ở đây $N$ là số các cặp $i < k$ với $f(v_i) > f(v_k)$.
4. trả về $\varepsilon_\tau D$
:::

Số $(-1)^N$ là dấu của $\pi_\sigma$, vì việc sắp xếp danh sách $f(v_0), \ldots, f(v_n)$ bằng các phép đổi chỗ hai phần tử kề nhau cần $N$ bước. Nếu bước 2 thành công thì các dấu tạo thành một chu trình, nên chúng bằng $\pm c$ và mệnh đề áp dụng được. Các hàm `Orientation` và `Degree` trong `examples/G10/degrees/degrees.go` làm theo thuật toán. Với $s$ đơn hình trong $\mathcal{K}$, thời gian tỉ lệ với $s n^2$.

::: example ex:hhgp-cross-polytope (Các ánh xạ của đa diện chéo)
Biên của đa diện chéo trong $\mathbb{R}^{n+1}$ là một phép tam giác phân của $S^n$. Các đỉnh của nó là $\pm e_0, \ldots, \pm e_n$, và $2^{n+1}$ đơn hình cao nhất của nó chọn một trong $\pm e_i$ với mỗi $i$. Chương trình tìm được bậc $-1$ cho phép đổi chỗ $e_j$ và $-e_j$, một phép đối xứng, và bậc $(-1)^{n+1}$ cho ánh xạ xuyên tâm đối, như phần 6 của @thm:cell-degree-properties dự đoán. Ánh xạ gửi $-e_0$ thành $e_0$ gấp mặt cầu lên một nửa, và bậc của nó là $0$. Các kết quả này đúng với $1 \le n \le 4$, tại mọi đơn hình cao nhất $\tau$. Các phép kiểm thử cũng đặt lại tên các đỉnh một cách ngẫu nhiên, điều này thay đổi thứ tự của các đỉnh và do đó thay đổi các dấu $(-1)^N$, và phép đối xứng vẫn có bậc $-1$. Phép quấn lục giác quanh tam giác có bậc $2$. Các phép treo đơn hình của nó, với một đỉnh trên và một đỉnh dưới mới, có bậc $\pm 2$ trên $S^2$ và $S^3$, với dấu tùy theo các phần tử sinh đã chọn.
:::

## Số móc nối

Cho $p$ và $q$ là các đường cong đóng có định hướng rời nhau trong $\mathbb{R}^3$. Số móc nối của chúng đếm số lần $q$ quấn quanh $p$. Ta dùng hai công thức cho nó, và chương trình kiểm tra rằng chúng khớp nhau trên các ví dụ của nó. Công thức thứ nhất là tích phân Gauss
$$ \operatorname{lk}(p, q) = \frac{1}{4 \pi} \oint_p \oint_q \frac{(x - y) \cdot (dx \times dy)}{|x - y|^3} . $$ {#eq:hhgp-gauss-link}
Công thức thứ hai xem bóng của các đường cong trên mặt phẳng $x_3 = 0$, nhìn từ trên xuống. Tại một điểm bắt chéo của $p$ với $q$, cho $u$ là hướng của sợi ở phía trước và $v$ là hướng của sợi ở phía sau. Điểm bắt chéo có dấu của $u_1 v_2 - u_2 v_1$, và $\operatorname{lk}(p, q)$ bằng một nửa tổng các dấu của mọi điểm bắt chéo của $p$ với $q$.

Ví dụ, cho $p$ là đường tròn đơn vị trong mặt phẳng $x_3 = 0$, chạy ngược chiều kim đồng hồ. Cho $q$ là đường tròn có tâm $(1, 0, 0)$ và bán kính $1$ trong mặt phẳng $x_2 = 0$, chạy từ $(2, 0, 0)$ đi lên. Khi đó $q$ đi qua hình tròn mà $p$ bao quanh đúng một lần, theo chiều đi xuống tại gốc tọa độ. Cả hai công thức cho $-1$ với các đường cong này, sau một phép quay nhỏ để bóng của $q$ không phải là một đoạn thẳng. Đảo chiều $q$ cho $+1$.

::: algorithm alg:hhgp-linking (Số móc nối của hai đa giác)
1. đầu vào: các đa giác đóng $p_0, \ldots, p_{k-1}$ và $q_0, \ldots, q_{l-1}$ trong $\mathbb{R}^3$ có các bóng chỉ gặp nhau tại các điểm trong của các cạnh, và không bao giờ gặp nhau dọc theo một đoạn thẳng
2. Gauss: $G \leftarrow \frac{1}{4\pi} \sum_{i, j} (x_i - y_j) \cdot (\Delta p_i \times \Delta q_j) / |x_i - y_j|^3$, với các vectơ cạnh $\Delta p_i = p_{i+1} - p_i$, $\Delta q_j = q_{j+1} - q_j$ và các trung điểm $x_i$, $y_j$ của chúng
3. các điểm bắt chéo: $C \leftarrow 0$; với mỗi cặp cạnh có các bóng cắt nhau, cộng dấu của điểm bắt chéo vào $C$
4. trả về $G$ và $C / 2$
:::

Các hàm `GaussLink` và `CrossLink` trong `examples/G10/degrees/link.go` làm theo thuật toán. Bước 2 thay tích phân bằng một tổng trên các cặp cạnh, nên $G$ gần với số móc nối, chứ không bằng nó. Bước 3 chỉ dùng các phép so sánh và các tích, và với các đa giác nó cho một số nguyên. Cả hai bước cần thời gian tỉ lệ với $k l$.

## Các thớ của các ánh xạ [z^a : w^b]

Cho $a, b \ge 1$, cho $g = \gcd(a, b)$, $a' = a / g$ và $b' = b / g$, và cho $c \in \mathbb{C}$ với $c \ne 0$. Điểm $(z, w) \in S^3$ nằm trong thớ của $g_{a,b}$ trên $[c : 1]$ khi và chỉ khi $z^a = c \, w^b$. Viết $r = |z|$ và $s = |w|$. Khi đó $r^a = |c| \, s^b$ và $r^2 + s^2 = 1$. Trên $(0, 1)$, hàm $r \mapsto r^a / (1 - r^2)^{b/2}$ tăng từ $0$ đến $\infty$, nên $r$ có một giá trị. Với $z = r e^{i \alpha}$ và $w = s e^{i \beta}$, điều kiện là $a \alpha - b \beta \equiv \arg c \pmod{2\pi}$. Với $k = 0, \ldots, g - 1$, đường cong
$$ t \mapsto (\alpha_k + 2 \pi b' t, \; 2 \pi a' t) , \qquad \alpha_k = \frac{\arg c + 2 \pi k}{a} , \quad 0 \le t \le 1 , $$
là đường cong đóng và thỏa mãn điều kiện. Nó gặp đường tròn $\beta = 0$ tại các điểm $\alpha = (\arg c + 2 \pi m) / a$ với $m \equiv k \pmod g$, vì $b'$ nguyên tố cùng nhau với $a'$. Vậy $g$ đường cong này rời nhau, và cùng nhau chúng phủ thớ. Thớ là $g$ đường tròn rời nhau trên mặt xuyến $|z| = r$, mỗi đường tròn quấn $b'$ lần theo hướng $z$ và $a'$ lần theo hướng $w$. Ta định hướng chúng theo chiều $t$ tăng và đưa chúng vào $\mathbb{R}^3$ bằng phép chiếu nổi
$$ (x_1 + i x_2, \; x_3 + i x_4) \mapsto \frac{(x_1, x_2, x_3)}{1 + x_4} $$ {#eq:hhgp-stereo}
từ điểm $(0, -i)$, điểm này không nằm trên thớ nào trên $[c : 1]$ với $c \ne 0$.

::: example ex:hhgp-fibre-link (Các thớ móc vào nhau ab lần)
Với $a = b = 1$, thớ trên $[1 : 0]$ là $\{ w = 0 \}$, và @eq:hhgp-stereo gửi nó thành đường tròn đơn vị trong mặt phẳng $x_3 = 0$. Thớ trên $[1 : 1]$ là đường tròn $z = w = e^{i \theta} / \sqrt{2}$, với ảnh $(\cos \theta, \sin \theta, \cos \theta) / (\sqrt{2} + \sin \theta)$. Nó gặp mặt phẳng $x_3 = 0$ tại nơi $\cos \theta = 0$. Tại $\theta = \frac{\pi}{2}$, điểm $(0, \sqrt{2} - 1, 0)$ nằm bên trong hình tròn đơn vị, và tại $\theta = -\frac{\pi}{2}$, điểm $(0, -\sqrt{2} - 1, 0)$ nằm bên ngoài. Vậy đường tròn thứ hai đi qua hình tròn của đường tròn thứ nhất đúng một lần, và hai thớ của $\eta$ có số móc nối $\pm 1$ (@fig:hhgp-opening-fibres).

Với $a$ và $b$ tổng quát, chương trình lấy các thớ trên $[1 : 1]$ và $[-\frac12 + 2 i : 1]$, với $200 (a + b)$ đỉnh trên mỗi đường tròn, và cộng các số móc nối của mọi cặp thành phần. Với $(a, b) = (1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (2, 2), (3, 4), (4, 6)$, cả hai phương pháp đều cho $-a b$. Phép đếm điểm bắt chéo là chính xác, và tổng Gauss cách nó không quá $10^{-3}$. Với định hướng còn lại của $\mathbb{R}^3$, hoặc của một thớ, dấu thay đổi. Vậy giá trị tuyệt đối là $a b = H(g_{a,b})$ theo @ex:hhgp-hopf-ab.
:::

Tập sách này không chứng minh một quan hệ tổng quát nào giữa số móc nối của hai thớ và bất biến Hopf. Chương trình chỉ so sánh hai số này với các ánh xạ đó.

::: check chk:hhgp-computing
1. Dùng @eq:hhgp-simplicial-degree để tìm bậc của ánh xạ lục giác $v \mapsto v \bmod 3$ tại mỗi cạnh trong ba cạnh của tam giác.
2. Vì sao phép gấp của đa diện chéo cho $0$ tại mọi đơn hình cao nhất, và công thức cho gì tại một đơn hình không có nghịch ảnh?
3. Chỉ ra rằng một thớ của $g_{2,2}$ có hai thành phần, và tìm số lần mỗi thành phần quấn quanh mặt xuyến theo mỗi hướng.
:::
