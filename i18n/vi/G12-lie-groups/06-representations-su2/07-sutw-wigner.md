---
title: "Ma trận của các phép quay"
source: content/G12-lie-groups/06-representations-su2/07-sutw-wigner.md
source_hash: "7023337d"
translator: agent
reviewed_by: ""
---

::: definition def:sutw-wigner (Ma trận Wigner) {lean="none: định nghĩa dùng các biểu diễn V_m của SU(2), mà thư viện này chưa định nghĩa"}
**Ma trận Wigner** $D^m(g)$ là ma trận của $g \in SU(2)$ trên $V_m$ trong cơ sở $p_0, \dots, p_m$ của @eq:sutw-basis, với các hàng và các cột đánh số từ $0$:
$$ gp_k = \sum_{j=0}^m D^m_{jk}(g) \, p_j . $$ {#eq:sutw-wigner}
:::

Vậy $D^m(gh) = D^m(g)D^m(h)$, và $D^m(g)$ là unita (@prop:sutw-scalar-product). Theo @ex:sutw-small $D^1(g) = g$. Theo @eq:sutw-torus-action, $D^m(d(t))$ là ma trận đường chéo với các phần tử $e^{i(m-2j)t}$. Tích $d(\alpha/2)\,r(\beta)\,d(\gamma/2)$ có $a = e^{i(\alpha+\gamma)/2}\cos\frac\beta2$ và $b = -e^{i(\alpha-\gamma)/2}\sin\frac\beta2$. Vậy mỗi $g$ có dạng này với $0 \le \beta \le \pi$ và $\alpha$, $\gamma$ thực. Đây là các góc Euler của $\rho(g)$ (so sánh với @ex:lhaa-euler). Do đó $D^m_{jk}(g) = e^{i(m-2j)\alpha/2}\,D^m_{jk}(r(\beta))\,e^{i(m-2k)\gamma/2}$, và chỉ các phép xoay $r(\beta)$ quanh trục $y$ cần tính toán.

::: theorem thm:sutw-wigner-formula (Các phần tử) {lean="none: phát biểu dùng ma trận Wigner, mà thư viện này chưa định nghĩa"}
Với $g$ như trong @eq:sutw-element
$$ D^m_{jk}(g) = \sqrt{(m-j)!\,j!\,(m-k)!\,k!} \; \sum_s \frac{a^{m-k-s}\,(-\bar b)^s\,\bar a^{\,j-s}\,b^{k-j+s}}{(m-k-s)!\;s!\;(j-s)!\;(k-j+s)!} , $$ {#eq:sutw-wigner-formula}
ở đó $s$ chạy qua các số nguyên mà không giai thừa nào có đối số âm. Với $r(\beta)$, đặt $a = \cos\frac\beta2$ và $b = -\sin\frac\beta2$.
:::

::: proof
Viết $u = -z_1$. Theo @eq:sutw-action, $g$ thay $z_2$ bằng $az_2 - \bar bu$ và $u$ bằng $bz_2 + \bar au$. Vậy
$$ gp_k = \frac{(az_2 - \bar bu)^{m-k}(bz_2 + \bar au)^k}{\sqrt{(m-k)!\,k!}} . $$
Ta lấy $u$ từ $s$ nhân tử của lũy thừa thứ nhất và từ $j - s$ nhân tử của lũy thừa thứ hai. Vậy hệ số của $z_2^{m-j}u^j$ trong tử số là $\sum_s \binom{m-k}{s}\binom{k}{j-s}\,a^{m-k-s}(-\bar b)^s\,b^{k-j+s}\,\bar a^{\,j-s}$. Vì $z_2^{m-j}u^j = \sqrt{(m-j)!\,j!}\,p_j$, điều này cho @eq:sutw-wigner-formula.
:::

Các ma trận $D^m(r(\beta))$ là thực, nên chúng trực giao. Với phép xoay góc $90^\circ$ và $m = 4$
$$ D^4\big( r(\tfrac\pi2) \big) = \begin{pmatrix} \frac14 & -\frac12 & \frac{\sqrt6}4 & -\frac12 & \frac14 \\ \frac12 & -\frac12 & 0 & \frac12 & -\frac12 \\ \frac{\sqrt6}4 & 0 & -\frac12 & 0 & \frac{\sqrt6}4 \\ \frac12 & \frac12 & 0 & -\frac12 & -\frac12 \\ \frac14 & \frac12 & \frac{\sqrt6}4 & \frac12 & \frac14 \end{pmatrix} . $$ {#eq:sutw-ninety}

## Các phần tử ở giữa

Đa thức Legendre bậc $l$ là $P_l(x) = \frac{1}{2^l\,l!}\,\frac{d^l}{dx^l}(x^2 - 1)^l$. Vậy $P_0 = 1$, $P_1 = x$ và $P_2 = \frac12(3x^2 - 1)$.

::: proposition prop:sutw-middle (Các phần tử ở giữa) {lean="none: phát biểu dùng ma trận Wigner, mà thư viện này chưa định nghĩa"}
1. $D^{2l}_{ll}(r(\beta)) = P_l(\cos\beta)$.
2. Hàm $P_l(z)$ trên $S^2$ nằm trong $\mathcal{H}_l$, và sai khác một hằng số nhân, nó là phần tử duy nhất của $\mathcal{H}_l$ mà mọi phép xoay quanh trục $z$ bảo toàn.
:::

::: proof
*Phần 1.* Cho $x = \cos\beta$, nên $\cos^2\frac\beta2 = \frac{1+x}2$ và $\sin^2\frac\beta2 = \frac{1-x}2$. Với $m = 2l$ và $j = k = l$, công thức là
$$ D^{2l}_{ll}(r(\beta)) = \frac{1}{2^l} \sum_{s=0}^l \binom ls^2 (x+1)^{l-s}(x-1)^s . $$
Quy tắc tích cho đạo hàm cấp $l$ của $(x-1)^l(x+1)^l$ cho cùng tổng đó đối với $P_l(x)$.

*Phần 2.* Cho $\mathbf{e}_3 = (0, 0, 1)$ và định nghĩa $f_j(\rho(g)\mathbf{e}_3) = \overline{D^{2l}_{jl}(g)}$ với $j = 0, \dots, 2l$. Các phép quay giữ cố định $\mathbf{e}_3$ đến từ các $d(t)$. Chúng tác động lên $p_l$ bởi $1$, nên cột $l$ của $D^{2l}(g\,d(t))$ là cột đó của $D^{2l}(g)$, và $f_j$ được định nghĩa tốt. Với $h \in SU(2)$ ta có $D^{2l}(h^{-1}g) = D^{2l}(h)^*D^{2l}(g)$, nên $hf_j = \sum_k D^{2l}_{kj}(h)f_k$. Do đó $p_j \mapsto f_j$ là một $G$-ánh xạ từ $V_{2l}$ vào các hàm liên tục trên $S^2$. Nó khác $0$, vì $f_l(\mathbf{e}_3) = 1$. Vậy ảnh của nó đẳng cấu với $V_{2l}$. Theo @lem:sutw-orthogonal, ảnh này trực giao với $\mathcal{H}_k$ khi $k \ne l$, và theo @thm:sutw-harmonics, nó nằm trong $\mathcal{H}_l$. Hàm $f_l$ ứng với $p_l$, nên các phép xoay quanh trục $z$ bảo toàn nó. Tại độ cao $z = \cos\beta$, giá trị của nó là $P_l(z)$, theo phần 1, vì các góc $\alpha$ và $\gamma$ không làm thay đổi một phần tử ở giữa. Trọng $0$ xuất hiện một lần trong $V_{2l}$, nên hàm này là duy nhất.
:::

::: example ex:sutw-ninety (Phép xoay góc $90^\circ$ trên $\mathcal{H}_2$)
Phần tử ở giữa của ma trận $5 \times 5$ là $P_2(0) = -\frac12$. Ta kiểm tra nó bằng các đa thức. Phép xoay đưa $2z^2 - x^2 - y^2$ đến $2x^2 - y^2 - z^2 = -\frac12(2z^2 - x^2 - y^2) + \frac32(x^2 - y^2)$. @fig:sutw-wigner cho thấy các phần tử với mọi góc.
:::

::: figure fig:sutw-wigner {fig=g12-sutw-wigner width=1.0}
Các phần tử của $D^4(r(\beta))$ với $0 \le \beta \le \pi$. Trái: hàng $j = 0$, với $k = 0, \dots, 4$. Phải: hàng giữa $j = 2$. Phần tử của nó với $k = 2$ là $P_2(\cos\beta)$, có giá trị $-\frac12$ tại $\beta = 90^\circ$ (chấm). Các đường cong đứt nét ứng với $k = 3$ và $k = 4$. Ở bên phải, các đường cong với $k = 0$ và $k = 4$ trùng nhau.
:::

::: pitfall pit:sutw-conventions (Bảng của các sách khác)
Trước khi dùng một bảng in sẵn, hãy kiểm thử nó với $m = 1$. Các sách khác nhau ở thứ tự và dấu của các vectơ cơ sở, và ở chiều của phép xoay. Mỗi thay đổi thay $D^m$ bằng một ma trận khác, thường là ma trận chuyển vị của nó.
:::

::: check chk:sutw-wigner
1. Tính $D^2_{11}(r(\beta))$ từ @eq:sutw-wigner-formula và từ @prop:sutw-middle.
2. Các phần tử nào của $D^m(r(\beta))$ khác $0$ tại $\beta = 0$, và các phần tử nào khác không tại $\beta = \pi$?
3. $\chi_m(g)$ là gì theo $D^m(g)$? Kiểm thử điều đó với $m = 4$ và phép xoay góc $90^\circ$ quanh trục $y$.
:::
