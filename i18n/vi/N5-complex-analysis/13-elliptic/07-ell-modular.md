---
title: Dàn sai khác phép co giãn và nhóm modula
source: content/N5-complex-analysis/13-elliptic/07-ell-modular.md
source_hash: "9d89f391"
translator: agent
reviewed_by: ""
---

Hai dàn $\Lambda$ và $c\Lambda$ với $c \ne 0$ cho cùng một lý thuyết: $z \mapsto cz$ ánh xạ xuyến này lên xuyến kia và chuyển các hàm eliptic thành các hàm eliptic. Mục này mô tả các dàn sai khác một phép co giãn như vậy. Câu trả lời là một thương của nửa mặt phẳng trên theo một nhóm các ánh xạ Möbius, và hàm $j$ trên nó.

## Phép co giãn

Mỗi số hạng của @eq:ell-wp và @eq:ell-eisenstein thay đổi theo phép co giãn một cách đơn giản. Với $c \ne 0$,
$$ \begin{gathered} \wp(cz; c\Lambda) = c^{-2} \wp(z; \Lambda) , \qquad G_k(c\Lambda) = c^{-k} G_k(\Lambda) , \\ g_2(c\Lambda) = c^{-4} g_2(\Lambda) , \qquad g_3(c\Lambda) = c^{-6} g_3(\Lambda) . \end{gathered} $$ {#eq:ell-scaling}
Ta gọi $\Lambda$ và $c\Lambda$ là *đồng dạng*. Mọi dàn $\mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$ đồng dạng với $\omega_1^{-1} \Lambda = \mathbb{Z} + \mathbb{Z} \tau$ với $\tau = \omega_2/\omega_1$. Nếu $\operatorname{Im} \tau < 0$, ta đổi chỗ $\omega_1$ và $\omega_2$. Vậy có thể lấy $\tau$ trong nửa mặt phẳng trên $\mathbb{H} = \{ \tau : \operatorname{Im} \tau > 0 \}$, và ta viết $\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau$.

Các $\tau$ khác nhau có thể cho các dàn đồng dạng, vì một dàn có nhiều cơ sở. Chẳng hạn $\Lambda_{\tau + 1} = \Lambda_\tau$ và $\Lambda_{-1/\tau} = \tau^{-1} \Lambda_\tau$.

::: definition def:ell-modular-group (Nhóm modula)
**Nhóm modula** $\mathrm{SL}_2(\mathbb{Z})$ là nhóm các ma trận $2 \times 2$ $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ có các phần tử nguyên và $ad - bc = 1$. Nó tác động lên $\mathbb{H}$ bằng các ánh xạ Möbius (@def:conf-mobius)
$$ g \tau = \frac{a \tau + b}{c \tau + d} , \qquad \operatorname{Im} (g\tau) = \frac{\operatorname{Im} \tau}{|c\tau + d|^2} . $$ {#eq:ell-modular-action}
:::

::: lean def:ell-modular-group
:::

Công thức cho phần ảo suy ra từ $\operatorname{Im} \frac{a\tau + b}{c\tau + d} = \frac{\operatorname{Im}((a\tau + b)(c\bar\tau + d))}{|c\tau + d|^2}$ và $ad - bc = 1$. Vậy $g$ ánh xạ $\mathbb{H}$ vào chính nó, và theo @thm:conf-mobius-group tác động này tôn trọng tích. Các ma trận $\pm I$ tác động như ánh xạ đồng nhất. Hai phần tử đóng vai trò đặc biệt:
$$ T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} , \quad T\tau = \tau + 1 , \qquad S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} , \quad S\tau = -\frac{1}{\tau} . $$

::: proposition prop:ell-similar-lattices (Các dàn đồng dạng) {lean="none: needs a change between the bases of two lattices with the sign of the determinant; the proof is long"}
Với $\tau, \tau' \in \mathbb{H}$, các dàn $\Lambda_\tau$ và $\Lambda_{\tau'}$ đồng dạng khi và chỉ khi $\tau' = g\tau$ với một $g \in \mathrm{SL}_2(\mathbb{Z})$ nào đó.
:::

::: proof
Cho $\tau' = g\tau$. Khi đó $(c\tau + d) \Lambda_{\tau'} = \mathbb{Z}(a\tau + b) + \mathbb{Z}(c\tau + d)$. Ma trận $g$ khả nghịch trên $\mathbb{Z}$, nên đây là $\Lambda_\tau$.

Ngược lại, cho $\Lambda_{\tau'} = \lambda \Lambda_\tau$. Khi đó $\lambda \tau$ và $\lambda$ là các tổ hợp nguyên của $\tau'$ và $1$, và chiều ngược lại cũng đúng. Vậy $\lambda\tau = a \tau' + b$ và $\lambda = c\tau' + d$ với một ma trận nguyên khả nghịch trên $\mathbb{Z}$, và định thức của nó là $\pm 1$. Khi đó $\tau = h\tau'$ với $h = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, và phép tính của @eq:ell-modular-action cho $\operatorname{Im} \tau = (ad - bc) \operatorname{Im} \tau' / |c\tau' + d|^2$. Cả hai phần ảo đều dương, nên $ad - bc = 1$, và $\tau' = h^{-1} \tau$.
:::

## Miền cơ bản

Kết quả tiếp theo chọn một đại diện cho mỗi dàn sai khác phép đồng dạng, trừ các điểm biên.

::: proposition prop:ell-fundamental-domain (Miền cơ bản)
Cho $F = \{ \tau \in \mathbb{H} : |\operatorname{Re} \tau| \le \frac12, \ |\tau| \ge 1 \}$. Mọi $\tau \in \mathbb{H}$ tương đương dưới $\mathrm{SL}_2(\mathbb{Z})$ với một điểm của $F$. Hai điểm phân biệt của $F$ chỉ tương đương khi chúng nằm trên biên của $F$, và khi đó chúng liên hệ với nhau bởi $T^{\pm 1}$ hoặc bởi $S$.
:::

::: proof
Ta chứng minh khẳng định thứ nhất, với $g$ trong nhóm con $G$ sinh bởi $S$ và $T$. Cố định $\tau$. Với mỗi $y > 0$ chỉ có hữu hạn cặp số nguyên $(c, d)$ thỏa $|c\tau + d| \le y$, vì $\Lambda_\tau$ có hữu hạn điểm trong mỗi đĩa. Theo @eq:ell-modular-action, các giá trị $\operatorname{Im}(g\tau) \ge \operatorname{Im}\tau$ với $g \in G$ đến từ hữu hạn cặp $(c, d)$, nên chúng tạo thành một tập hữu hạn. Vậy có $g \in G$ mà $\operatorname{Im}(g\tau)$ lớn nhất. Một lũy thừa của $T$ không làm thay đổi phần ảo, nên có thể lấy $\tau' = g\tau$ với $|\operatorname{Re}\tau'| \le \frac12$. Nếu $|\tau'| < 1$, thì $\operatorname{Im}(S\tau') = \operatorname{Im}\tau' / |\tau'|^2 > \operatorname{Im}\tau'$, mâu thuẫn với cách chọn $g$. Vậy $\tau' \in F$.

Chứng minh của khẳng định thứ hai so sánh $\operatorname{Im}(g\tau)$ và $\operatorname{Im}\tau$ với $\tau$ và $g\tau$ trong $F$, và xét lần lượt vài giá trị có thể của $c$ [@serre1973, Chapter VII].
:::

::: lean prop:ell-fundamental-domain
:::

@fig:ell-fundamental-domain cho thấy $F$ và ba ảnh của nó. Các ảnh của $F$ dưới toàn bộ nhóm phủ $\mathbb{H}$ mà không chồng lên nhau, trừ các biên. Một hệ quả của chứng minh khẳng định thứ hai là $S$ và $T$ sinh ra $\mathrm{SL}_2(\mathbb{Z})$ sai khác dấu $\pm I$.

::: figure fig:ell-fundamental-domain {fig=n5-ell-fundamental-domain width=0.75}
Miền cơ bản $F$ của nhóm modula, với các ảnh $T(F) = F + 1$ và $T^{-1}(F) = F - 1$ của nó và ảnh $S(F)$ bên trong đường tròn đơn vị. Các điểm được đánh dấu là $i$, được $S$ giữ cố định, và $\rho = e^{2\pi i/3}$, được $ST$ giữ cố định.
:::

## Bất biến j

Một hàm của các dàn không thay đổi dưới phép co giãn là một hàm trên $\mathbb{H}$ bất biến dưới nhóm modula. Theo @eq:ell-scaling, thương $g_2^3 / (g_2^3 - 27 g_3^2)$ là một hàm như vậy, vì cả hai số hạng đều thay đổi theo thừa số $c^{-12}$.

::: definition def:ell-j-invariant (Bất biến j)
**Bất biến j** của một dàn $\Lambda$ là
$$ j(\Lambda) = 1728 \, \frac{g_2^3}{g_2^3 - 27 g_3^2} , $$ {#eq:ell-j}
và ta viết $j(\tau) = j(\Lambda_\tau)$ với $\tau \in \mathbb{H}$.
:::

::: lean def:ell-j-invariant
:::

Mẫu số khác $0$ theo @prop:ell-distinct-roots. Vậy $j(c\Lambda) = j(\Lambda)$, và $j(g\tau) = j(\tau)$ với $g \in \mathrm{SL}_2(\mathbb{Z})$ theo @prop:ell-similar-lattices. Hàm $j$ chỉnh hình trên $\mathbb{H}$. Các chuỗi $G_k(\tau) = \sum (m + n\tau)^{-k}$ hội tụ đều trên mỗi tập compact trong $\mathbb{H}$, vì độ cao @eq:ell-height của $\Lambda_\tau$ có một cận dưới dương ở đó. Theo @thm:cif-weierstrass, các tổng chỉnh hình.

Hai giá trị suy ra từ tính đối xứng. Dàn vuông thỏa $i \Lambda_i = \Lambda_i$, nên $G_6(i) = i^{-6} G_6(i) = -G_6(i)$, và $g_3 = 0$. Vậy $j(i) = 1728$. Với $\rho = e^{2\pi i/3}$, $\rho \Lambda_\rho = \Lambda_\rho$, nên $G_4(\rho) = \rho^{-4} G_4(\rho)$ với $\rho^{-4} = \rho^2 \ne 1$, và $g_2 = 0$. Vậy $j(\rho) = 0$.

::: theorem thm:ell-uniformization (Mọi đường cong eliptic đều đến từ một dàn) {lean="none: the surjectivity of the modular function j is not in Mathlib; the proof is long"}
Hàm $j$ ánh xạ $\mathbb{H}$ lên $\mathbb{C}$, và $j(\tau) = j(\tau')$ khi và chỉ khi $\tau' = g\tau$ với một $g \in \mathrm{SL}_2(\mathbb{Z})$ nào đó. Với mọi $g_2, g_3 \in \mathbb{C}$ thỏa $g_2^3 - 27 g_3^2 \ne 0$, có một dàn với các bất biến $g_2$ và $g_3$.
:::

Ta không chứng minh rằng $j$ là toàn ánh và có các thớ như đã nêu. Chứng minh đếm các không điểm của $j - w$ trong $F$ bằng nguyên lý acgumen, dọc biên của $F$ bị cắt tại một độ cao lớn [@serre1973, Chapter VII]. Khẳng định cuối suy ra từ khẳng định đầu. Lấy $\tau$ với $j(\tau) = 1728 g_2^3 / (g_2^3 - 27 g_3^2)$. Nếu $g_2 \ne 0$ và $g_3 \ne 0$, chọn $c$ với $g_2(c\Lambda_\tau) = g_2$ theo @eq:ell-scaling. Khi đó $j$ bằng nhau cho $g_3(c\Lambda_\tau)^2 = g_3^2$, và thay $c$ bởi $ic$ đổi dấu $g_3$ nhưng không đổi $g_2$. Các trường hợp $g_2 = 0$ hoặc $g_3 = 0$ tương tự.

Vậy các đường cong eliptic trên $\mathbb{C}$ của @def:ell-elliptic-curve chính là các xuyến $\mathbb{C}/\Lambda$, và hai trong số chúng đẳng cấu khi và chỉ khi các bất biến $j$ của chúng bằng nhau.

::: check chk:ell-modular
(a) Tìm một điểm của $F$ tương đương với $\tau = \frac{1 + i}{2}$, và cho $j(\frac{1 + i}{2})$. (b) Chứng minh rằng $\Lambda_{\tau + 1} = \Lambda_\tau$ mà không dùng @prop:ell-similar-lattices. (c) Điểm nào của $F$ tương đương với $\tau = 5 + 3i$?
:::
