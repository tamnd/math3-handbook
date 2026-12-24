---
title: "Các đặc trưng"
source: content/N8-fourier-analysis/09-finite-abelian-groups/02-fagr-characters.md
source_hash: "4a4d9bf3"
translator: agent
reviewed_by: ""
---

Một nhóm abel là một tập hợp $G$ với một phép cộng có tính kết hợp và giao hoán, một phần tử không $0$, và một phần tử đối $-x$ của mỗi $x$. Một nhóm con là một tập con chứa $0$ và đóng với phép lấy tổng và phép lấy phần tử đối. Trong chương này $G$ luôn hữu hạn, với $|G|$ phần tử. Ba ví dụ quan trọng nhất là:

- $\mathbb{Z}/N\mathbb{Z}$, các lớp đồng dư modulo $N$ với phép cộng (@def:residue-class);
- tích $G \times H$ của hai nhóm, trong đó các cặp $(x, y)$ được cộng theo từng vị trí;
- $(\mathbb{Z}/q\mathbb{Z})^\times$, các lớp modulo $q$ có nghịch đảo, với phép nhân. Với $q \ge 2$ chúng là các lớp $a$ có $\gcd(a, q) = 1$ (@prop:inverse-mod-n). Ở đây phép toán được viết như một tích, phần tử không của nhóm là lớp của $1$, và phần tử đối của $a$ là $a^{-1}$.

Một đồng cấu là một ánh xạ giữa các nhóm tôn trọng hai phép toán.

::: definition def:fagr-character (Đặc trưng)
Một **đặc trưng của nhóm abel hữu hạn** $G$ là một hàm $\chi : G \to \mathbb{C}$ với $|\chi(x)| = 1$ và
$$ \chi(x + y) = \chi(x) \chi(y) \quad \text{với mọi } x, y \in G . $$ {#eq:fagr-character}
:::

::: lean def:fagr-character
:::

Vậy một [[finite-abelian-character|đặc trưng]] là một đồng cấu từ $G$ tới các số có môđun $1$ với phép nhân. Từ @eq:fagr-character ta được $\chi(0) = \chi(0)^2$, nên $\chi(0) = 1$, và khi đó $\chi(-x) = \chi(x)^{-1} = \overline{\chi(x)}$. Hàm có giá trị $1$ ở mọi nơi là một đặc trưng. Ta viết nó là $\chi_0$ và gọi nó là tầm thường.

Với $x \in G$, các tổng $x, 2x, 3x, \dots$ không thể đôi một khác nhau. Nếu $jx = lx$ với $j < l$, thì $(l - j)x = 0$. Số $m \ge 1$ nhỏ nhất có $mx = 0$ là cấp của $x$. Khi đó $\chi(x)^m = \chi(mx) = 1$, nên các giá trị của một đặc trưng là các căn của đơn vị (@def:uni-root-of-unity).

::: proposition prop:fagr-cyclic-characters (Các đặc trưng của $\mathbb{Z}/N\mathbb{Z}$)
Với mỗi $k \in \mathbb{Z}/N\mathbb{Z}$, hàm
$$ \chi_k(j) = e^{2\pi i jk/N} $$ {#eq:fagr-cyclic}
là một đặc trưng của $\mathbb{Z}/N\mathbb{Z}$. Các đặc trưng này, có $N$ cái, đôi một khác nhau, không có đặc trưng nào khác, và $\chi_k \chi_l = \chi_{k+l}$.
:::

::: proof
Giá trị $e^{2\pi i jk/N}$ không đổi khi $j$ hoặc $k$ thay đổi một bội của $N$, nên $\chi_k$ là một hàm trên $\mathbb{Z}/N\mathbb{Z}$ chỉ phụ thuộc vào lớp của $k$. Quy luật lũy thừa cho @eq:fagr-character và $\chi_k \chi_l = \chi_{k+l}$. Các giá trị $\chi_k(1) = e^{2\pi i k/N}$ với $k = 0, \dots, N - 1$ khác nhau, nên các đặc trưng khác nhau.

Cho $\chi$ là một đặc trưng bất kỳ và $z = \chi(1)$. Khi đó $z^N = \chi(N) = \chi(0) = 1$. Các căn bậc $N$ của đơn vị là các số $e^{2\pi i k/N}$, nên $z = e^{2\pi i k/N}$ với một $k$ nào đó, và $\chi(j) = \chi(1)^j = e^{2\pi i jk/N} = \chi_k(j)$.
:::

::: lean prop:fagr-cyclic-characters
:::

Phần thực của bốn đặc trưng của $\mathbb{Z}/16\mathbb{Z}$ được vẽ trong @fig:fagr-characters. Một đặc trưng với $k$ lớn không nhất thiết là một sóng nhanh: $\chi_{13} = \chi_{-3} = \overline{\chi_3}$, và tại các điểm $j$ phần thực của nó bằng phần thực của $\chi_3$. Sóng nhanh nhất là $\chi_8(j) = (-1)^j$.

::: figure fig:fagr-characters {fig=n8-fagr-characters width=1.0}
Các số $\operatorname{Re} \chi_k(j) = \cos \frac{2\pi jk}{16}$ với $j = 0, \dots, 15$ và $k = 1, 3, 8, 13$, cùng các đường côsin đi qua chúng. Các đường của $k = 3$ và $k = 13$ khác nhau, nhưng giá trị của chúng tại mười sáu điểm thì như nhau.
:::

## Tích của các nhóm

::: proposition prop:fagr-product (Các đặc trưng của một tích) {lean="none: Mathlib has no description of the characters of a product of finite abelian groups"}
Cho $G$ và $H$ là các nhóm abel hữu hạn. Nếu $\chi$ và $\psi$ là các đặc trưng của $G$ và $H$, thì
$$ (\chi \otimes \psi)(x, y) = \chi(x) \psi(y) $$ {#eq:fagr-product}
là một đặc trưng của $G \times H$. Mỗi đặc trưng của $G \times H$ có dạng này với đúng một cặp $(\chi, \psi)$.
:::

::: proof
Tích trong @eq:fagr-product có môđun $1$, và nó thỏa mãn @eq:fagr-character vì cả hai thừa số đều thỏa mãn. Cho $\eta$ là một đặc trưng của $G \times H$. Khi đó $\chi(x) = \eta(x, 0)$ và $\psi(y) = \eta(0, y)$ là các đặc trưng của $G$ và $H$. Vì $(x, y) = (x, 0) + (0, y)$, ta được $\eta = \chi \otimes \psi$. Cặp này là duy nhất, vì $(\chi \otimes \psi)(x, 0) = \chi(x)$ và $(\chi \otimes \psi)(0, y) = \psi(y)$.
:::

::: example ex:fagr-two-four (Nhóm $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$)
Theo @prop:fagr-cyclic-characters, các đặc trưng của $\mathbb{Z}/2\mathbb{Z}$ là $(-1)^{kx}$ và các đặc trưng của $\mathbb{Z}/4\mathbb{Z}$ là $i^{ly}$. Vậy nhóm này có tám đặc trưng $(-1)^{kx} i^{ly}$ với $k \in \{0, 1\}$ và $l \in \{0, 1, 2, 3\}$. Chúng là các hàng của @fig:fagr-product. Bảng đó cho thấy nhóm này khác $\mathbb{Z}/8\mathbb{Z}$: mọi đặc trưng của nó có giá trị trong số $1, i, -1, -i$, còn $\chi_1$ trên $\mathbb{Z}/8\mathbb{Z}$ nhận giá trị $e^{2\pi i/8}$.
:::

::: figure fig:fagr-product {fig=n8-fagr-product width=0.95}
Các đặc trưng của $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$. Hàng $(k, l)$ có các giá trị của $(-1)^{kx} i^{ly}$ tại tám phần tử $(x, y)$. Trong nửa dưới, phần bên phải là phần bên trái với các dấu ngược lại.
:::

## Tính trực giao

Với các hàm $f, g : G \to \mathbb{C}$, ta dùng tích trong
$$ \langle f, g \rangle = \frac{1}{|G|} \sum_{x \in G} \overline{f(x)} \, g(x) , \qquad \lVert f \rVert_2^2 = \langle f, f \rangle . $$ {#eq:fagr-inner}
Nó là một trung bình trên nhóm, như trên đường tròn trong Chương 3.

::: theorem thm:fagr-orthogonality (Tính trực giao của các đặc trưng)
Cho $\chi$ là một đặc trưng của $G$. Khi đó
$$ \frac{1}{|G|} \sum_{x \in G} \chi(x) = \begin{cases} 1 & \text{nếu } \chi = \chi_0 , \\ 0 & \text{nếu không.} \end{cases} $$ {#eq:fagr-sum-rule}
Vậy các đặc trưng của $G$ là trực chuẩn: $\langle \chi, \chi \rangle = 1$, và $\langle \chi, \psi \rangle = 0$ khi $\chi \ne \psi$.
:::

::: proof
Với $\chi = \chi_0$, mọi số hạng đều bằng $1$. Nếu không, có $a \in G$ với $\chi(a) \ne 1$. Khi $x$ chạy khắp $G$ thì $x + a$ cũng vậy, vì $x \mapsto x - a$ là ánh xạ ngược. Vậy $S = \sum_x \chi(x)$ thỏa mãn
$$ S = \sum_x \chi(x + a) = \chi(a) \sum_x \chi(x) = \chi(a) S , $$
và $(1 - \chi(a)) S = 0$ cho $S = 0$.

Với hai đặc trưng $\chi$ và $\psi$, hàm $\overline{\chi} \psi$ là một đặc trưng, và $\langle \chi, \psi \rangle$ là trung bình của nó. Nó tầm thường khi và chỉ khi $\psi(x) = \overline{\chi(x)}^{-1} = \chi(x)$ với mọi $x$.
:::

::: lean thm:fagr-orthogonality
:::

Với $G = \mathbb{Z}/N\mathbb{Z}$ và $\chi = \chi_m$, quy tắc tổng @eq:fagr-sum-rule nói rằng $\sum_j \omega^{jm} = N$ nếu $N$ chia hết $m$, và bằng $0$ nếu không, với $\omega = e^{2\pi i/N}$. Đây là tổng các lũy thừa của S23 (@prop:uni-power-sums), và trường hợp $m = 1$ nói rằng, với $N \ge 2$, các căn bậc $N$ của đơn vị có tổng bằng không (@thm:uni-sum-zero). S23, Chương 10 đã nói rằng quy tắc này là nền tảng của biến đổi rời rạc. Mục tiếp theo cho thấy vì sao.

::: check chk:fagr-characters
1. Vì sao $\chi(-x) = \overline{\chi(x)}$ với một đặc trưng $\chi$?
2. Nhóm $\mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$ có bao nhiêu đặc trưng, và chúng nhận những giá trị nào?
3. Trung bình của $\overline{\chi_2} \chi_5$ trên $\mathbb{Z}/8\mathbb{Z}$ bằng bao nhiêu?
:::
