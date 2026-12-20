---
title: "Ánh xạ giữa các mặt xuyến"
source: content/T4-elliptic-curves/08-complex-tori/06-ctor-maps.md
source_hash: "bdb5a661"
translator: agent
reviewed_by: ""
---

Ta gọi một ánh xạ $f : \mathbb{C}/\Lambda \to \mathbb{C}/\Lambda'$ là *chỉnh hình* nếu nó được cảm sinh bởi một hàm nguyên $F$, tức là $f(z + \Lambda) = F(z) + \Lambda'$ với mọi $z$. Các ánh xạ chỉnh hình địa phương đều nâng lên được một hàm $F$ như vậy, nhưng ta lấy điều này làm định nghĩa.

::: theorem thm:ctor-maps (Ánh xạ giữa các mặt xuyến)
Cho $f : \mathbb{C}/\Lambda \to \mathbb{C}/\Lambda'$ chỉnh hình với $f(0) = 0$. Khi đó có duy nhất một $\alpha \in \mathbb{C}$ với $\alpha\Lambda \subseteq \Lambda'$ và $f(z) = \alpha z$ modulo $\Lambda'$. Ngược lại, mỗi $\alpha$ như vậy cho một ánh xạ chỉnh hình. Nếu $\alpha \neq 0$ thì $f$ là một đồng cấu toàn ánh, và hạt nhân $\alpha^{-1}\Lambda'/\Lambda$ của nó có cấp $[\Lambda' : \alpha\Lambda]$.
:::

::: proof
Cho $F$ cảm sinh $f$. Với $\omega \in \Lambda$, hàm $z \mapsto F(z + \omega) - F(z)$ liên tục và nhận giá trị trong tập rời rạc $\Lambda'$, nên nó là hằng. Do đó $F'(z + \omega) = F'(z)$. Vậy $F'$ là hàm eliptic đối với $\Lambda$ và không có cực điểm, nên nó là hằng theo @thm:ell-liouville-constant. Như thế $F(z) = \alpha z + \beta$, và $f(0) = 0$ cho $\beta \in \Lambda'$. Khi đó $\alpha\omega = F(\omega) - F(0) \in \Lambda'$ với mọi $\omega \in \Lambda$. Nếu $\alpha$ và $\alpha'$ cho cùng một $f$ thì $(\alpha - \alpha')z \in \Lambda'$ với mọi $z$, nên $\alpha = \alpha'$. Chiều ngược lại là hiển nhiên.

Nếu $\alpha \neq 0$ thì $f$ cộng tính và toàn ánh, với hạt nhân $\alpha^{-1}\Lambda'/\Lambda$. Phép nhân với $\alpha$ biến hạt nhân lên $\Lambda'/\alpha\Lambda$, một nhóm hữu hạn vì $\alpha\Lambda$ có hạng 2 bên trong $\Lambda'$.
:::

So sánh diện tích các hình bình hành cơ bản, ta có $[\Lambda' : \alpha\Lambda] = |\alpha|^2 A(\Lambda)/A(\Lambda')$, trong đó $A(\Lambda)$ là diện tích một hình bình hành cơ bản của $\Lambda$. Qua $\Phi$, mỗi $f$ trở thành một ánh xạ $E_\Lambda \to E_{\Lambda'}$ với $O \mapsto O$. Một ánh xạ như vậy được cho bởi các hàm hữu tỉ, và Chương 9 gọi các ánh xạ này là các đẳng giống [@silverman2009, Theorem VI.4.1]. Ta không chứng minh phần đó. Khi $\alpha\Lambda = \Lambda'$, ánh xạ là một đẳng cấu, và ta trở lại @prop:ctor-homothetic-iso.

## Phép nhân với n

Với $\alpha = n$, định lý cho $[n]$, với hạt nhân $E[n]$ có cấp $n^2$, như trong @thm:ctor-torsion.

::: proposition prop:ctor-multiplication-n (Phép nhân với n)
Với $n \geq 1$ có một hàm hữu tỉ $R_n$ bậc $n^2$ sao cho $\wp(nz) = R_n(\wp(z))$. Với một phương trình Weierstrass rút gọn $y^2 = x^3 + ax + b$, ở dạng dàn $X = x$, hàm này là $R_n = \phi_n/\psi_n^2$.
:::

::: proof
Hàm $\wp(nz)$ là hàm eliptic đối với $\Lambda$ và là hàm chẵn. Theo @thm:ell-rational-in-wp, nó có dạng $R_1(\wp) + \wp'R_2(\wp)$, và lấy trung bình trên $z$ và $-z$ sẽ loại bỏ phần lẻ, nên $\wp(nz) = R_n(\wp(z))$. Viết $R_n = A/B$ ở dạng tối giản với các bậc $a$ và $b$. Với mỗi $c$, hàm $\wp - c$ có hai không điểm, tính cả bội. Vậy $R_n(\wp)$ có $2b$ cực điểm tại các không điểm của $B(\wp)$, và một cực điểm cấp $2(a - b)$ tại $0$ khi $a > b$. Tổng cộng nó có $2\max(a, b)$ cực điểm. Mặt khác, $\wp(nz)$ có một cực điểm kép tại mỗi điểm trong $n^2$ điểm của $\tfrac1n\Lambda/\Lambda$. Do đó $\max(a, b) = n^2$. Với dạng rút gọn, phần 3 của @prop:tors-division-recursion cho $x(nP) = \phi_n/\psi_n^2$ trên tập trù mật các $P$ với $P, nP \neq O$, nên hai hàm hữu tỉ trùng nhau. Chương 3 chứng minh phần đó với $n = 2$ và trích dẫn nó cho trường hợp tổng quát.
:::

## Các ánh xạ bổ sung

Giả sử $\alpha \notin \mathbb{Z}$ thỏa $\alpha\Lambda \subseteq \Lambda$. Phép co giãn không làm thay đổi tập các $\alpha$ như vậy, nên ta cho $\Lambda = \mathbb{Z} + \mathbb{Z}\tau$. Viết $\alpha = a + b\tau$ và $\alpha\tau = c + d\tau$ với các số nguyên $a, b, c, d$. Khi đó
$$ \alpha\begin{pmatrix}1\\ \tau\end{pmatrix} = \begin{pmatrix}a & b\\ c & d\end{pmatrix}\begin{pmatrix}1\\ \tau\end{pmatrix} , $$
nên $\alpha$ là một trị riêng của một ma trận nguyên và là một nghiệm của $T^2 - (a + d)T + (ad - bc)$. Vì $\alpha \notin \mathbb{Z}$ nên $b \neq 0$, do đó $\tau = (\alpha - a)/b$, và $\alpha \notin \mathbb{R}$ vì $\tau \notin \mathbb{R}$. Vậy $\alpha$ là một số nguyên bậc hai ảo, và $\tau$ nằm trong $\mathbb{Q}(\alpha)$. Như vậy, với hầu hết các dàn, các số nguyên là những $\alpha$ duy nhất như thế.

Có hai dàn có những ánh xạ bổ sung như vậy.

1. Dàn vuông $\Lambda = \varpi(\mathbb{Z} + \mathbb{Z}i)$ của $y^2 = x^3 - x$ có $i\Lambda = \Lambda$. Theo @eq:ell-scaling, $\wp(iz) = -\wp(z)$ và $\wp'(iz) = i\wp'(z)$. Với $X = x$ và $Y = 2y$, đây là tự đẳng cấu $(x, y) \mapsto (-x, iy)$ của đường cong.
2. Dàn lục giác $\mathbb{Z} + \mathbb{Z}\rho$, với $\rho = e^{2\pi i/3}$, có $\rho\Lambda = \Lambda$. Đường cong của nó có $g_2 = 0$, nên nó có dạng $y^2 = x^3 + b$ nào đó, và $\wp(\rho z) = \rho\wp(z)$, $\wp'(\rho z) = \wp'(z)$ cho $(x, y) \mapsto (\rho x, y)$.

Các ánh xạ này không nhất thiết là đẳng cấu. Trên dàn vuông, $\alpha = 1 + i$ có hạt nhân $(1 + i)^{-1}\Lambda/\Lambda$ cấp $|1 + i|^2 = 2$. Phần tử khác không của nó là $\varpi(1 + i)/2$, nên hạt nhân là $\{O, (0, 0)\}$. Giữa hai dàn, $\alpha = 1$ biến $\mathbb{C}/\Lambda$ lên $\mathbb{C}/u\Lambda$ với $u = (1 + i)/2$ của @fig:ctor-homothety, vì $\Lambda = (1 - i)u\Lambda \subseteq u\Lambda$. Đây là một ánh xạ bậc 2 từ $y^2 = x^3 - x$ lên $y^2 = x^3 + 4x$, một lần nữa với hạt nhân $\{O, (0, 0)\}$. Các đường cong có dàn mang ánh xạ bổ sung là các đường cong có nhân phức, chủ đề của Chương 10.

::: check chk:ctor-maps
1. Với $\Lambda = \mathbb{Z} + \mathbb{Z}i$, những $\alpha$ nào cho các ánh xạ chỉnh hình $\mathbb{C}/\Lambda \to \mathbb{C}/\Lambda$ là đẳng cấu?
2. Bậc của $R_2$ là bao nhiêu, và $R_2$ bằng gì với $y^2 = x^3 + ax + b$?
3. Với những $\alpha$ nào thì $\alpha\Lambda \subseteq \Lambda$ khi $\Lambda = \mathbb{Z} + \mathbb{Z}\sqrt2\,i$?
:::
