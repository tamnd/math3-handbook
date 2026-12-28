---
title: 'Các nhóm của $\mathcal{O}(m)$'
source: content/G14-cohomology-of-schemes/03-projective-space/02-cpsp-cohomology.md
source_hash: "15779067"
translator: agent
reviewed_by: ""
---

## Số mũ và tập hợp

Cho $A$ là một vành, $n \geq 1$, $S = A[x_0, \dots, x_n]$ và $P = \mathbb{P}^n_A$. Phủ chuẩn $\mathfrak{U}$ gồm các tập $U_i = D_+(x_i)$ với $i = 0, \dots, n$. Với một tập khác rỗng $I \subseteq \{0, \dots, n\}$, gọi $U_I$ là giao của các tập $U_i$ với $i \in I$, và gọi $x_I$ là tích của các biến $x_i$ với $i \in I$. Tập $U_I$ là afin. Theo @def:qcoh-graded và @lem:qcoh-graded-pieces, các lát cắt của $\mathcal{O}(m)$ trên $U_I$ là các phần tử bậc $m$ trong $S_{x_I}$, và phép thu hẹp lên một tập nhỏ hơn $U_J$ là phép bao hàm $S_{x_I} \subseteq S_{x_J}$.

Vậy mọi lát cắt đều là tổ hợp của các đơn thức $x^a = x_0^{a_0} \cdots x_n^{a_n}$ với $a \in \mathbb{Z}^{n+1}$ và bậc $|a| = a_0 + \dots + a_n = m$. Gọi
$$ N(a) = \{ j : a_j < 0 \} $$ {#eq:cpsp-negative}
là tập các vị trí có số mũ âm. Đơn thức $x^a$ là một lát cắt trên $U_I$ khi và chỉ khi $N(a) \subseteq I$. Vi phân của phức Čech cộng và trừ các thu hẹp, nên nó không làm thay đổi đơn thức. Do đó
$$ \check{C}^\bullet(\mathfrak{U}, \mathcal{O}(m)) = \bigoplus_{|a| = m} C_{N(a)}^\bullet \cdot x^a , $$ {#eq:cpsp-split}
trong đó $C_N^p$ là $A$-môđun tự do trên các tập $I$ có $p + 1$ phần tử và chứa $N$. Phức $C_N^\bullet$ phụ thuộc vào $N$ và không phụ thuộc vào $a$.

Với $n = 1$ có ba loại tập $N$ (@fig:cpsp-exponents).

::: figure fig:cpsp-exponents {fig=g14-cpsp-exponents width=0.85}
Các số mũ $(a_0, a_1) \in \mathbb{Z}^2$ đối với $\mathbb{P}^1$, cùng với các đường thẳng $a_0 + a_1 = m$ ứng với $m = 2$ và $m = -4$. Trong miền ở phía trên bên phải, $N$ là rỗng, và các đơn thức là các lát cắt toàn cục. Trong miền ở phía dưới bên trái, $N = \{0, 1\}$, và các đơn thức cho ta $H^1$. Trong hai miền còn lại, $N$ có một phần tử, và các đơn thức không cho ta gì.
:::

Với $n = 2$ có bốn loại tập $N$, và ta đã biết chúng từ @ex:cech-three-pieces. Trong @fig:cpsp-simplex, các tập $I \supseteq N$ được vẽ thành các mặt của một tam giác.

::: figure fig:cpsp-simplex {fig=g14-cpsp-simplex width=0.95}
Các tập chứa $N$, với $n = 2$, được vẽ thành các đỉnh, các cạnh và phần trong của một tam giác. Các mặt được tô màu là các mặt chứa $N$. Dưới mỗi tam giác là các hạng của $C_N^0 \to C_N^1 \to C_N^2$. Với $N = \{0\}$ và $N = \{0, 1\}$, phức là khớp. Với $N = \varnothing$ có một lớp ở bậc $0$, và với $N = \{0, 1, 2\}$ có một lớp ở bậc $2$.
:::

Nếu $N$ không rỗng và cũng không đầy thì có một vị trí $j$ nằm ngoài $N$. Các mặt chứa $N$ được chia thành từng cặp: một tập $I$ không có $j$, và cùng tập đó thêm $j$. Cách ghép cặp này là phép đồng luân trong chứng minh dưới đây.

## Định lý

Về sau ta cần các hệ số trong một môđun. Cho $M$ là một $A$-môđun và $\pi : P \to \operatorname{Spec} A$ là cấu xạ cấu trúc. Ta viết $\mathcal{O}(m) \otimes_A M$ thay cho $\mathcal{O}(m) \otimes_{\mathcal{O}_P} \pi^\ast\widetilde{M}$. Bó này là tựa mạch lạc, và các lát cắt của nó trên một tập mở afin $U$ là $\Gamma(U, \mathcal{O}(m)) \otimes_A M$. Với một đồng cấu $\varphi : M \to M'$, ta có cấu xạ $1 \otimes \varphi$. Mỗi $u \in M$ cho ta một đồng cấu $A \to M$, và do đó cho ta các ánh xạ $H^i(P, \mathcal{O}(m)) \to H^i(P, \mathcal{O}(m) \otimes_A M)$. Kết hợp lại, ta được ánh xạ
$$ H^i(P, \mathcal{O}(m)) \otimes_A M \to H^i(P, \mathcal{O}(m) \otimes_A M) . $$ {#eq:cpsp-coefficients}

Định lý tiếp theo cho ta **đối đồng điều của không gian xạ ảnh** với giá trị trong các bó xoắn Serre.

::: theorem thm:cpsp-cohomology (Đối đồng điều của các bó xoắn Serre) {lean="none: phát biểu dùng đối đồng điều của các bó xoắn Serre trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành, $n \geq 1$, $m \in \mathbb{Z}$ và $M$ là một $A$-môđun. Đặt $S = A[x_0, \dots, x_n]$ và $P = \mathbb{P}^n_A$.

1. Ánh xạ $S_m \otimes_A M \to H^0(P, \mathcal{O}(m) \otimes_A M)$ là một đẳng cấu, trong đó $S_m = 0$ với $m < 0$.
2. Ta có $H^i(P, \mathcal{O}(m) \otimes_A M) = 0$ với mọi $i \neq 0, n$.
3. Môđun $H^n(P, \mathcal{O}(m))$ là một $A$-môđun tự do. Một cơ sở gồm các lớp của các đối xích $x^a$ trên $U_0 \cap \dots \cap U_n$ với $|a| = m$ và $a_j \leq -1$ với mọi $j$. Nếu một đơn thức có một $a_j \geq 0$ nào đó thì lớp của nó bằng $0$.
4. Ánh xạ @eq:cpsp-coefficients là một đẳng cấu với mọi $i$.
5. Cho $A \to B$ là một đồng cấu vành. Phép kéo lùi các lớp cho ta các đẳng cấu $H^i(\mathbb{P}^n_A, \mathcal{O}(m)) \otimes_A B \to H^i(\mathbb{P}^n_B, \mathcal{O}(m))$ với mọi $i$. Các đẳng cấu này gửi $x^a \otimes b$ đến $b\,x^a$.
:::

Chứng minh có bốn bước:

- viết phức Čech với hệ số trong $M$ thành một tổng trực tiếp trên các số mũ $a$;
- với $N \neq \{0, \dots, n\}$, chọn $j \notin N$ và định nghĩa một phép đồng luân $h$ chèn thêm chỉ số $j$;
- đọc ra đối đồng điều của $C_N^\bullet \otimes_A M$ trong ba trường hợp: $N$ rỗng, $N$ đầy, và mọi $N$ còn lại;
- so sánh các kết quả đối với $A$, $M$ và $B$ theo từng đơn thức.

::: proof
*Bước 1.* Lược đồ $P$ là tách, các tập $U_i$ là afin, và bó là tựa mạch lạc. Vậy $\check{C}^\bullet(\mathfrak{U}, \mathcal{O}(m) \otimes_A M)$ tính được đối đồng điều (@thm:cech-compare). Ở mỗi bậc $p$ có hữu hạn tập $I$. Vậy phức này là $\check{C}^\bullet(\mathfrak{U}, \mathcal{O}(m)) \otimes_A M$, và theo @eq:cpsp-split, nó là tổng trực tiếp của các phức $C_{N(a)}^\bullet(M)\,x^a$ với $C_N^\bullet(M) = C_N^\bullet \otimes_A M$. Đối đồng điều giao hoán với các tổng trực tiếp của các phức.

*Bước 2.* Ta viết một đối xích $c \in C_N^p(M)$ như một hàm thay phiên: $c_{i_0 \dots i_p} \in M$ với mọi dãy chỉ số, trong đó $c_{i_0 \dots i_p} = 0$ nếu hai chỉ số bằng nhau hoặc nếu $N \not\subseteq \{i_0, \dots, i_p\}$ (@prop:cech-alternating). Cho $N \neq \{0, \dots, n\}$, và chọn $j \notin N$. Với $p \geq 1$, đặt
$$ (hc)_{i_0 \dots i_{p-1}} = c_{j i_0 \dots i_{p-1}} . $$ {#eq:cpsp-homotopy}
Đối xích này là thay phiên. Nó là một phần tử của $C_N^{p-1}(M)$: nếu một phần tử nào đó của $N$ không có mặt trong $i_0, \dots, i_{p-1}$ thì phần tử đó cũng không có mặt trong $j, i_0, \dots, i_{p-1}$, vì nó khác $j$. Với $p \geq 1$, ta tính
$$ (hdc)_{i_0 \dots i_p} = (dc)_{j i_0 \dots i_p} = c_{i_0 \dots i_p} - \sum_{k=0}^{p} (-1)^k c_{j i_0 \dots \widehat{i_k} \dots i_p} = c_{i_0 \dots i_p} - (dhc)_{i_0 \dots i_p} . $$
Vậy $dh + hd = 1$ ở mọi bậc $p \geq 1$, và mỗi đối chu trình $c$ bậc $p \geq 1$ là đối bờ $d(hc)$. Với $p = 0$, ta có $(hdc)_i = (dc)_{ji} = c_i - c_j$.

*Bước 3.* Nếu $N$ không rỗng và cũng không đầy thì $c_j = 0$ với mỗi $c \in C_N^0(M)$, vì $N \not\subseteq \{j\}$. Vậy $hd = 1$ ở bậc $0$, và $C_N^\bullet(M)$ là khớp. Nếu $N = \varnothing$ thì đối đồng điều bằng $0$ ở các bậc $p \geq 1$. Các đối chu trình bậc $0$ là các họ có $c_i = c_j$ với mọi $i$, nên $H^0 = M$. Nếu $N$ đầy thì chỉ có $I = \{0, \dots, n\}$ chứa $N$. Khi đó phức là $M$ ở bậc $n$ và bằng $0$ ở mọi bậc khác.

Điều này cho ta phần 2. Nó cũng cho ta phần 1, vì các số mũ có $N(a) = \varnothing$ và $|a| = m$ là các đơn thức của $S_m$. Với $M = A$, ta được phần 3.

*Bước 4.* Trên cả $H^0$ và $H^n$, ánh xạ @eq:cpsp-coefficients là tổng trực tiếp của các ánh xạ đồng nhất $A x^a \otimes_A M \to M x^a$. Ở mọi bậc khác, cả hai vế bằng $0$. Đây là phần 4. Trong phần 5, nghịch ảnh của $U_i$ trong $\mathbb{P}^n_B$ là tập chuẩn $U_i$ của $\mathbb{P}^n_B$. Phép kéo lùi các đối xích gửi $x^a$ đến $x^a$, và nó giao hoán với các ánh xạ so sánh $\kappa$ (Mục 2.7, @eq:cech-pullback). Vậy $\check{C}^\bullet(\mathfrak{U}, \mathcal{O}(m)) \otimes_A B$ là phức Čech trên $B$, và phần 4 với $M = B$ cho ta khẳng định.
:::

Định lý không cần giả thiết nào về $A$ và cũng không cần giả thiết nào về $M$. Với các bó khác, một công thức như vậy với $M$ có thể không đúng nếu $M$ không phẳng (@ex:cech-not-flat). Ở đây công thức đúng với mọi $M$, vì phức là một tổng của các mảnh, trong đó mỗi mảnh hoặc là khớp nhờ một phép đồng luân, hoặc có một số hạng ở một bậc.

Với $n = 0$, hai trường hợp “rỗng” và “đầy” không nằm ở hai bậc khác nhau. Lược đồ $\mathbb{P}^0_A$ là $\operatorname{Spec} A$, nó bằng $U_0$, và $H^0(\mathbb{P}^0_A, \mathcal{O}(m)) = A x_0^m$ là tự do hạng $1$ với mọi $m$. Mọi nhóm khác bằng $0$.

## Các con số

::: corollary cor:cpsp-numbers (Các hạng và đặc trưng Euler) {lean="none: phát biểu dùng đối đồng điều của các bó xoắn Serre trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $n \geq 1$, cho $k$ là một trường và đặt $h^i = h^i(\mathbb{P}^n_k, \mathcal{O}(m))$.

1. Ta có $h^0 = \binom{m+n}{n}$ với $m \geq 0$, và $h^0 = 0$ với $m < 0$.
2. Ta có $h^n = \binom{-m-1}{n}$ với $m \leq -n - 1$, và $h^n = 0$ với $m > -n - 1$.
3. Với mọi $m \in \mathbb{Z}$, *đặc trưng Euler* $\chi(\mathcal{O}(m)) = \sum_i (-1)^i h^i$ là
$$ \chi(\mathcal{O}(m)) = \frac{(m + n)(m + n - 1) \cdots (m + 1)}{n!} . $$ {#eq:cpsp-euler}
:::

::: proof
Các đơn thức bậc $m \geq 0$ theo $n + 1$ biến tương ứng với các cách chọn $n$ vị trí trong $m + n$ vị trí: các vị trí được chọn ngăn cách các số mũ. Đây là phần 1. Trong phần 2, đặt $b_j = -1 - a_j$. Khi đó $b_j \geq 0$ và $\sum b_j = -m - n - 1$, nên số các bộ số mũ là $\binom{-m-1}{n}$ theo phần 1.

Trong phần 3 có ba trường hợp. Với $m \geq 0$, vế phải là $\binom{m+n}{n} = h^0$. Với $-n \leq m \leq -1$, một thừa số bằng $0$, và mọi nhóm đều bằng $0$. Với $m \leq -n - 1$, cả $n$ thừa số đều âm, và tích là $(-1)^n (-m-1)(-m-2) \cdots (-m-n)$. Vậy vế phải là $(-1)^n \binom{-m-1}{n} = (-1)^n h^n$.
:::

Ta viết $\binom{m+n}{n}$ cho đa thức @eq:cpsp-euler cả khi $m$ âm. Với $-n \leq m \leq -1$, bó $\mathcal{O}(m)$ hoàn toàn không có đối đồng điều. Nhờ $n$ giá trị này mà nhiều chứng minh thực hiện được, ví dụ như sự phân rã của các phân thớ trong Mục 3.6.

::: example ex:cpsp-plane (Mặt phẳng)
Với $\mathbb{P}^2$, mọi $h^1(\mathcal{O}(m))$ đều bằng $0$, nên $\chi = h^0 + h^2$. Đây là bảng ở đầu chương, trong đó số được ghi là $h^0$ với $m \geq 0$ và là $h^2$ với $m < 0$. Số còn lại bằng $0$.

Với $m = -5$, các bộ $-a$ là các cách viết $5$ thành một tổng của ba số dương theo một thứ tự cố định. Có ba thứ tự của $3 + 1 + 1$ và ba thứ tự của $2 + 2 + 1$. Vậy $H^2(\mathbb{P}^2_A, \mathcal{O}(-5))$ có cơ sở
$$ \frac{1}{x_0^3x_1x_2} , \quad \frac{1}{x_0x_1^3x_2} , \quad \frac{1}{x_0x_1x_2^3} , \quad \frac{1}{x_0^2x_1^2x_2} , \quad \frac{1}{x_0^2x_1x_2^2} , \quad \frac{1}{x_0x_1^2x_2^2} . $$ {#eq:cpsp-minus-five}
:::

::: example ex:cpsp-class (Một lớp và phép rút gọn của nó)
Cho $A = \mathbb{Z}$ và gọi $\alpha \in H^2(\mathbb{P}^2_{\mathbb{Z}}, \mathcal{O}(-5))$ là lớp của $\frac{(x_0 + x_1)^2}{x_0^2x_1^2x_2^3}$. Ta khai triển:
$$ \frac{(x_0 + x_1)^2}{x_0^2x_1^2x_2^3} = \frac{1}{x_1^2x_2^3} + \frac{2}{x_0x_1x_2^3} + \frac{1}{x_0^2x_2^3} . $$
Đơn thức thứ nhất và đơn thức thứ ba có một số mũ bằng $0$, nên các lớp của chúng bằng $0$. Vậy $\alpha = 2 \cdot \bigl[\frac{1}{x_0x_1x_2^3}\bigr]$. Lớp này khác $0$ trên $\mathbb{Z}$, và ảnh của nó trên $\mathbb{F}_2$ bằng $0$. Phần 5 của định lý nói rằng không có gì khác xảy ra: lớp trên $\mathbb{F}_p$ là lớp trên $\mathbb{Z}$ với các tọa độ được lấy modulo $p$.
:::

::: example ex:cpsp-hyperplane (Một siêu phẳng và cấu xạ nối của nó)
Cho $n \geq 2$ và đặt $H = V_+(x_n)$, tức là $\mathbb{P}^{n-1}_A$ với các tọa độ $x_0, \dots, x_{n-1}$. Phép nhân với $x_n$ cho ta dãy khớp
$$ 0 \to \mathcal{O}(m - 1) \xrightarrow{\ x_n\ } \mathcal{O}(m) \to \mathcal{O}_H(m) \to 0 , $$ {#eq:cpsp-hyperplane}
trong đó $\mathcal{O}_H(m)$ là bó $\mathcal{O}(m)$ của $H$. Trên $H^n$, phép nhân với $x_n$ gửi $x^a$ đến $x^ax_n$. Kết quả bằng $0$ khi và chỉ khi $a_n = -1$. Vậy hạt nhân có cơ sở $\frac{x'^{b}}{x_n}$, trong đó $x'^b$ là một đơn thức theo $x_0, \dots, x_{n-1}$ có $|b| = m$ và có mọi số mũ không lớn hơn $-1$. Theo dãy khớp dài, hạt nhân này là ảnh của ánh xạ đơn ánh
$$ \delta : H^{n-1}(H, \mathcal{O}_H(m)) \to H^n(P, \mathcal{O}(m - 1)) , \qquad x'^b \mapsto \pm\frac{x'^b}{x_n} . $$
Để có công thức cuối, ta nâng đối xích $x'^b$ trên $U_0 \cap \dots \cap U_{n-1}$ lên $P$. Xem như một đối xích bậc $n - 1$, nó là $x'^b$ trên tập này và bằng $0$ trên mọi tập khác. Đối bờ của nó là $(-1)^nx'^b$ trên $U_0 \cap \dots \cap U_n$, và ta chia đối bờ này cho $x_n$. Vậy dấu là $(-1)^n$. Tính bằng số, ta được $\binom{-m}{n} - \binom{-m-1}{n} = \binom{-m-1}{n-1}$ với $m \leq -n$.
:::

::: check chk:cpsp-cohomology

1. Cơ sở của $H^3(\mathbb{P}^3, \mathcal{O}(-6))$ có bao nhiêu đơn thức? Viết các đơn thức đó.
2. Trong Bước 2 của chứng minh, cho $n = 2$, $N = \{0\}$ và $j = 2$. Viết $h$ đối với một đối xích $(c_{01}, c_{02})$ và đối với một đối xích $c_{012}$. Kiểm tra $dh + hd = 1$ ở bậc $1$.
3. Môđun $H^2(\mathbb{P}^2_{\mathbb{Z}}, \mathcal{O}(-4) \otimes_{\mathbb{Z}} \mathbb{Z}/6)$ là gì?
4. Với những $m$ nào thì $\chi(\mathbb{P}^3, \mathcal{O}(m)) = -1$?
:::
