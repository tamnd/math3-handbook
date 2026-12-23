---
title: "Biến đổi Fourier trên G"
source: content/N8-fourier-analysis/09-finite-abelian-groups/03-fagr-fourier.md
source_hash: "cadeb43f"
translator: agent
reviewed_by: ""
---

Tích $\chi\psi$ của hai đặc trưng của $G$ là một đặc trưng, và $\overline{\chi}$ cũng vậy, với $\chi \overline{\chi} = \chi_0$. Vậy các đặc trưng tạo thành một nhóm abel với phép nhân, trong đó $\chi_0$ giữ vai trò của phần tử không.

::: definition def:fagr-dual-group (Nhóm đối ngẫu)
Ta gọi là **nhóm đối ngẫu của nhóm abel hữu hạn** $G$, hay nhóm đối ngẫu của nó, tập $\hat G$ các đặc trưng của $G$, với phép nhân $(\chi\psi)(x) = \chi(x)\psi(x)$.
:::

::: lean def:fagr-dual-group
:::

Theo @prop:fagr-cyclic-characters, $k \mapsto \chi_k$ là một đồng cấu song ánh từ $\mathbb{Z}/N\mathbb{Z}$ tới [[finite-dual-group|nhóm đối ngẫu]] của nó. Các đồng cấu song ánh được gọi là đẳng cấu, và $G \cong H$ có nghĩa là có một đẳng cấu từ $G$ tới $H$. Vậy đối ngẫu của $\mathbb{Z}/N\mathbb{Z}$ là một bản sao của $\mathbb{Z}/N\mathbb{Z}$. Với một nhóm $G$ tổng quát, trước hết ta đếm các đặc trưng. Chứng minh xây dựng chúng, mỗi lần thêm một phần tử.

::: theorem thm:fagr-dual-size (Số các đặc trưng)
Cho $H$ là một nhóm con của $G$. Mỗi đặc trưng của $H$ là hạn chế của đúng $|G| / |H|$ đặc trưng của $G$. Nói riêng,
$$ |\hat G| = |G| , $$ {#eq:fagr-dual-size}
và với mỗi $x \ne 0$ trong $G$ có một đặc trưng $\chi$ của $G$ với $\chi(x) \ne 1$.
:::

::: proof
Nếu $H \ne G$, chọn $a \in G$ nằm ngoài $H$, và cho $m$ là số nguyên dương nhỏ nhất có $ma \in H$. Cho $K$ là tập mọi $h + ja$ với $h \in H$ và $j \in \mathbb{Z}$. Đây là một nhóm con. Mỗi phần tử của $K$ là $h + ja$ với đúng một cặp có $h \in H$ và $0 \le j < m$. Để có một cặp như vậy, hãy trừ đi các bội của $ma$. Cặp đó là duy nhất: nếu $h + ja = h' + j'a$ với $0 \le j' \le j < m$, thì $(j - j')a \in H$, nên $j = j'$ theo cách chọn $m$, và $h = h'$. Vậy $|K| = m|H|$.

Cho $\psi$ là một đặc trưng của $H$. Nếu một đặc trưng $\chi$ của $K$ mở rộng $\psi$, thì $z = \chi(a)$ thỏa mãn $z^m = \chi(ma) = \psi(ma)$, và $\chi(h + ja) = \psi(h) z^j$, nên $z$ xác định $\chi$. Ngược lại, cho $z$ là một trong $m$ số có $z^m = \psi(ma)$; chúng có môđun $1$. Đặt $\chi(h + ja) = \psi(h) z^j$ với $h \in H$ và $0 \le j < m$. Hãy cộng $h + ja$ và $h' + j'a$. Nếu $j + j' < m$, thì giá trị tại tổng là $\psi(h + h') z^{j + j'}$, tích của hai giá trị. Nếu $j + j' \ge m$, thì tổng là $(h + h' + ma) + (j + j' - m)a$, và giá trị của nó $\psi(h + h') \psi(ma) z^{j + j' - m} = \psi(h) \psi(h') z^{j + j'}$ lại là tích đó. Vậy $\chi$ là một đặc trưng của $K$, và $\psi$ có đúng $m = |K|/|H|$ mở rộng lên $K$.

Nếu $K \ne G$, lặp lại bước này với $K$ thay cho $H$. Các nhóm con lớn dần, nên sau hữu hạn bước chúng đạt tới $G$. Các số mở rộng nhân với nhau, và tích của chúng là $|G|/|H|$. Nhóm con $H = \{0\}$ có một đặc trưng, và điều này cho @eq:fagr-dual-size.

Bây giờ cho $x \ne 0$ có cấp $m \ge 2$, và cho $H = \{0, x, \dots, (m - 1)x\}$. Hàm $\psi(jx) = e^{2\pi i j/m}$ là một đặc trưng của $H$ với $\psi(x) \ne 1$, và nó mở rộng được lên $G$.
:::

::: lean thm:fagr-dual-size
:::

Các hàm $G \to \mathbb{C}$ tạo thành một không gian vectơ có số chiều $|G|$. Theo @thm:fagr-orthogonality các đặc trưng là trực chuẩn trong đó, và theo @eq:fagr-dual-size số của chúng bằng số chiều. Vậy các đặc trưng tạo thành một cơ sở trực chuẩn của các hàm trên $G$.

## Biến đổi và nghịch đảo của nó

::: definition def:fagr-fourier (Biến đổi Fourier trên $G$)
Phép **biến đổi Fourier trên nhóm abel hữu hạn** được định nghĩa như sau. Trên $G$, nó đưa một hàm $f : G \to \mathbb{C}$ tới hàm $\hat f : \hat G \to \mathbb{C}$ với
$$ \hat f(\chi) = \langle \chi, f \rangle = \frac{1}{|G|} \sum_{x \in G} f(x) \, \overline{\chi(x)} . $$ {#eq:fagr-transform}
:::

::: lean def:fagr-fourier
:::

Trên $G = \mathbb{Z}/N\mathbb{Z}$, ta viết $\hat f(k)$ thay cho $\hat f(\chi_k)$. Khi đó $\hat f(k) = \frac1N \sum_j f(j) e^{-2\pi i jk/N}$. Theo biến đổi của A2 trong @eq:fagr-unitary, áp dụng cho vectơ các giá trị, $\hat f(k) = \frac{1}{\sqrt N} X_k$. Theo các tổng không có thừa số $A_k$ của các thuật toán, $\hat f(k) = \frac1N A_k$.

::: theorem thm:fagr-inversion (Nghịch đảo Fourier)
Với mỗi hàm $f$ trên $G$ và mỗi $x \in G$
$$ f(x) = \sum_{\chi \in \hat G} \hat f(\chi) \, \chi(x) . $$ {#eq:fagr-inversion}
:::

::: proof
Các đặc trưng tạo thành một cơ sở, nên $f = \sum_\psi c_\psi \psi$ với các số $c_\psi$. Lấy tích trong với $\chi$: theo tính trực giao, $\hat f(\chi) = \langle \chi, f \rangle = \sum_\psi c_\psi \langle \chi, \psi \rangle = c_\chi$.
:::

::: lean thm:fagr-inversion
:::

::: theorem thm:fagr-plancherel (Đẳng thức Plancherel)
Với mọi hàm $f, g$ trên $G$
$$ \frac{1}{|G|} \sum_{x \in G} \overline{f(x)} \, g(x) = \sum_{\chi \in \hat G} \overline{\hat f(\chi)} \, \hat g(\chi) , \qquad \frac{1}{|G|} \sum_{x \in G} |f(x)|^2 = \sum_{\chi \in \hat G} |\hat f(\chi)|^2 . $$ {#eq:fagr-plancherel}
:::

::: proof
Khai triển $f$ và $g$ bằng @eq:fagr-inversion. Vế trái là $\langle f, g \rangle = \sum_{\chi, \psi} \overline{\hat f(\chi)} \hat g(\psi) \langle \chi, \psi \rangle$, và theo tính trực giao chỉ còn các số hạng có $\psi = \chi$. Công thức thứ hai là trường hợp $g = f$.
:::

::: lean thm:fagr-plancherel
:::

::: example ex:fagr-four (Bốn điểm)
Cho $f(j) = j + 1$ với $j = 0, 1, 2, 3$ trên $\mathbb{Z}/4\mathbb{Z}$. Khi đó $\hat f = \big( \frac52, \frac{-1 + i}{2}, -\frac12, \frac{-1 - i}{2} \big)$, một nửa của vectơ $X$ trong Mục 9.1. Trung bình của $|f|^2$ là $\frac{1 + 4 + 9 + 16}{4} = \frac{15}{2}$, và $\sum_k |\hat f(k)|^2 = \frac{25}{4} + \frac12 + \frac14 + \frac12 = \frac{15}{2}$. Công thức nghịch đảo tại $j = 1$ cho $\frac52 + \frac{-1 + i}{2} i + \frac12 + \frac{-1 - i}{2}(-i) = 3 - \frac12 - \frac12 = 2$.
:::

Một khối lượng điểm cho thấy hai mặt của biến đổi. Cho $\delta_a$ bằng $1$ tại $a$ và bằng $0$ ở những chỗ khác. Khi đó $\hat \delta_a(\chi) = \frac{1}{|G|} \overline{\chi(a)}$ có cùng môđun tại mỗi $\chi$, và công thức nghịch đảo cho dạng thứ hai của tính trực giao,
$$ \frac{1}{|G|} \sum_{\chi \in \hat G} \overline{\chi(a)} \, \chi(x) = \begin{cases} 1 & \text{nếu } x = a , \\ 0 & \text{nếu không.} \end{cases} $$ {#eq:fagr-dual-orthogonality}

## Tích chập

::: definition def:fagr-convolution (Tích chập trên $G$)
Tích chập của hai hàm $f, g$ trên $G$ là
$$ (f * g)(x) = \frac{1}{|G|} \sum_{y \in G} f(x - y) \, g(y) . $$ {#eq:fagr-convolution}
:::

::: lean def:fagr-convolution
:::

Như trên đường tròn (@thm:fser-convolution), nó là một trung bình của các bản tịnh tiến của $f$ với các trọng số $g(y)$.

::: proposition prop:fagr-convolution (Tích chập trở thành tích)
Cho $f, g$ là các hàm trên $G$, cho $a \in G$, và cho $\chi \in \hat G$.

1. Biến đổi của $x \mapsto f(x - a)$ tại $\chi$ là $\overline{\chi(a)} \hat f(\chi)$.
2. $\widehat{f * g}(\chi) = \hat f(\chi) \, \hat g(\chi)$. Vậy $f * g = g * f$.
3. $\widehat{fg}(\chi) = \sum_{\psi \in \hat G} \hat f(\psi) \, \hat g(\chi \overline{\psi})$.
:::

::: proof
1. Đặt $x = u + a$ trong $\frac{1}{|G|} \sum_x f(x - a) \overline{\chi(x)}$. Vì $\overline{\chi(u + a)} = \overline{\chi(u)} \, \overline{\chi(a)}$, tổng này là $\overline{\chi(a)} \hat f(\chi)$.
2. Hàm $f * g$ là trung bình theo $y$ của các bản tịnh tiến $f(\,\cdot - y)$ nhân với $g(y)$. Biến đổi là tuyến tính, nên phần 1 cho $\widehat{f * g}(\chi) = \frac{1}{|G|} \sum_y g(y) \overline{\chi(y)} \hat f(\chi) = \hat f(\chi) \hat g(\chi)$. Vế phải không đổi khi đổi chỗ $f$ và $g$, và theo công thức nghịch đảo, biến đổi xác định hàm.
3. Theo công thức nghịch đảo, $fg = \sum_\psi \hat f(\psi) \, \psi g$. Biến đổi của $\psi g$ tại $\chi$ là $\langle \chi, \psi g \rangle = \langle \chi \overline{\psi}, g \rangle = \hat g(\chi \overline{\psi})$.
:::

::: lean prop:fagr-convolution
:::

## Đối ngẫu của đối ngẫu

Một phần tử $x \in G$ cho một hàm trên $\hat G$, phép lấy giá trị $e_x(\chi) = \chi(x)$. Nó có môđun $1$, và $e_x(\chi\psi) = \chi(x)\psi(x) = e_x(\chi) e_x(\psi)$. Vậy $e_x$ là một đặc trưng của $\hat G$.

::: theorem thm:fagr-double-dual (Đối ngẫu lần hai)
Ánh xạ $x \mapsto e_x$ là một đẳng cấu từ $G$ tới nhóm đối ngẫu của $\hat G$.
:::

::: proof
Nó là một đồng cấu, vì $e_{x + y}(\chi) = \chi(x + y) = \chi(x)\chi(y) = e_x(\chi) e_y(\chi)$. Nếu $e_x = e_y$, thì $\chi(x - y) = 1$ với mỗi $\chi$, và phần cuối của @thm:fagr-dual-size cho $x = y$. Vậy ánh xạ là đơn ánh. Theo @eq:fagr-dual-size, dùng cho $G$ và cho $\hat G$, cả hai nhóm có $|G|$ phần tử, nên ánh xạ là song ánh.
:::

::: lean thm:fagr-double-dual
:::

Nếu ta biến đổi hai lần và đọc kết quả trên $G$, ta được
$$ \hat{\hat f}(e_x) = \frac{1}{|\hat G|} \sum_{\chi \in \hat G} \hat f(\chi) \, \overline{\chi(x)} = \frac{1}{|G|} f(-x) , $$ {#eq:fagr-twice}
vì $\overline{\chi(x)} = \chi(-x)$ và công thức nghịch đảo đúng tại $-x$. Với các tổng không có thừa số trên $\mathbb{Z}/N\mathbb{Z}$, mỗi biến đổi trong hai biến đổi lớn hơn $N$ lần, nên biến đổi hai lần của $f$ là $N f(-j)$.

Đẳng cấu của @thm:fagr-double-dual đi kèm với $G$; không có lựa chọn nào phải làm. Các nhóm $G$ và $\hat G$ cũng đẳng cấu, nhưng điều này ít trực tiếp hơn. Định lý cấu trúc nói rằng mỗi nhóm abel hữu hạn đẳng cấu với một tích của các nhóm cyclic $\mathbb{Z}/N_1\mathbb{Z} \times \dots \times \mathbb{Z}/N_r\mathbb{Z}$. Ta phát biểu nó ở đây; tập A3 về nhóm chứng minh nó. Cùng với @prop:fagr-cyclic-characters và @prop:fagr-product, nó cho $\hat G \cong G$. Đẳng cấu này phụ thuộc vào cách viết $G$ thành một tích. Không chứng minh nào ở trên dùng định lý cấu trúc.

::: check chk:fagr-fourier
1. Một nhóm con $H$ của $G$ có $4$ phần tử và $|G| = 24$. Có bao nhiêu đặc trưng của $G$ nhận giá trị $1$ trên toàn bộ $H$?
2. $\hat \chi$ là gì với một đặc trưng $\chi$ của $G$?
3. Hàm $g$ nào có $f * g = f$ với mọi $f$?
:::
