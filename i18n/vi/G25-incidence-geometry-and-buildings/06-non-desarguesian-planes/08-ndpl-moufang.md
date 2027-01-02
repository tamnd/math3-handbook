---
title: "Mặt phẳng Moufang"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/08-ndpl-moufang.md
source_hash: "c08617a4"
translator: agent
reviewed_by: ""
---

Một mặt phẳng Desargues là $(C, l)$-bắc cầu với mọi điểm $C$ và mọi đường thẳng $l$ (@cor:dsrg-all). Một mặt phẳng tịnh tiến là $(C, l)$-bắc cầu với các điểm $C$ của một đường thẳng $l$. Giữa hai loại này có một lớp mang tên Ruth Moufang: các mặt phẳng là $(C, l)$-bắc cầu mỗi khi $C$ nằm trên $l$. Mục này chứng minh rằng các số octonion của Mục 6.7 cho một mặt phẳng như vậy, và mặt phẳng này không phải là mặt phẳng Desargues.

::: definition def:ndpl-moufang (Mặt phẳng Moufang) {lean="none: Mathlib has no central collineations of a plane; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Một mặt phẳng xạ ảnh là một **mặt phẳng Moufang** nếu mặt phẳng đó là $(C, l)$-bắc cầu (@def:dsrg-transitive) với mỗi đường thẳng $l$ và mỗi điểm $C$ trên $l$.
:::

Vậy một mặt phẳng là một mặt phẳng Moufang khi và chỉ khi mỗi đường thẳng của nó là một đường thẳng tịnh tiến. Theo @thm:dsrg-baer, một mặt phẳng là một mặt phẳng Moufang khi và chỉ khi mặt phẳng đó là $(C, l)$-Desargues với mỗi điểm $C$ trên một đường thẳng $l$. Mỗi mặt phẳng Desargues là một mặt phẳng Moufang.

## Vành chia thay phiên

::: definition def:ndpl-alternative (Vành chia thay phiên) {lean="none: Mathlib has no alternative rings; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Một **vành chia thay phiên** là một tập $D$ với hai phép toán $+$ và $\cdot$, trong đó ta viết $xy$ thay cho $x \cdot y$, có các tính chất sau.

1. $(D, +)$ là một nhóm abel với phần tử trung hòa $0$.
2. $a(x + y) = ax + ay$ và $(x + y)a = xa + ya$ với mọi $a$, $x$, $y$.
3. Có một phần tử $1 \ne 0$ thỏa $1x = x1 = x$ với mỗi $x$.
4. $x(xy) = x^2 y$ và $(yx)x = y x^2$ với mọi $x$, $y$, trong đó $x^2 = xx$.
5. Nếu $a \ne 0$, thì với mỗi $b$, mỗi phương trình $ax = b$ và $ya = b$ có đúng một nghiệm.
:::

Mỗi vành chia là một vành chia thay phiên. Giả sử $C$ là một phép nhân đôi Cayley-Dickson trong đó $N(x) \ne 0$ với mỗi $x \ne 0$. Khi đó $C$ là một vành chia thay phiên: tích của $C$ song tuyến tính, phần 4 của @thm:ndpl-doubling cho tính chất 4, và @eq:ndpl-doubling-inverse cho tính chất 5. Nói riêng, $\mathbb{O}$ là một vành chia thay phiên, và theo @ex:ndpl-octonions, $\mathbb{O}$ không có tính kết hợp.

Định nghĩa không đòi hỏi các nghịch đảo thỏa $a^{-1}(ab) = b$. Trong $\mathbb{O}$, ta tìm được các nghịch đảo này bằng chuẩn. Trong trường hợp tổng quát, các nghịch đảo đến từ các luật, như sau. Kết hợp tử của $x$, $y$, $z$ là
$$ (x, y, z) = (xy)z - x(yz) . $$
Theo tính chất 2, kết hợp tử bảo toàn phép cộng theo mỗi vị trí trong ba vị trí của nó. Tính chất 4 nói rằng $(x, x, y) = 0$ và $(y, x, x) = 0$.

::: lemma lem:ndpl-inverse (Nghịch đảo trong một vành chia thay phiên) {lean="none: Mathlib has no alternative rings"}
Giả sử $D$ là một vành chia thay phiên và $a \in D$, $a \ne 0$. Có đúng một phần tử $a^{-1}$ thỏa $a a^{-1} = 1$, và phần tử đó cũng thỏa $a^{-1} a = 1$. Với mỗi $b \in D$,
$$ a^{-1}(ab) = b = (ba)a^{-1} , \qquad a(a^{-1} b) = b = (b a^{-1}) a . $$
:::

::: proof
*Bước 1.* Với mọi $x$, $y$, $z$,
$$ 0 = (x + z, x + z, y) = (x, x, y) + (x, z, y) + (z, x, y) + (z, z, y) = (x, z, y) + (z, x, y) . $$
Tương tự, $(y, x, z) + (y, z, x) = 0$. Vậy kết hợp tử đổi dấu khi ta đổi chỗ hai vị trí đầu hoặc hai vị trí cuối. Nói riêng, $(x, y, x) = -(x, x, y) = 0$, tức là $(xy)x = x(yx)$. Ta viết $xyx$ cho phần tử này.

*Bước 2.* Với mọi $w$, $x$, $y$, $z$,
$$ (wx, y, z) - (w, xy, z) + (w, x, yz) = w(x, y, z) + (w, x, y)z . $$ {#eq:ndpl-teichmuller}
Thật vậy, khi ta khai triển sáu kết hợp tử, các số hạng $(wx)(yz)$ triệt tiêu nhau, và cả hai vế trở thành $((wx)y)z - (w(xy))z + w((xy)z) - w(x(yz))$.

*Bước 3.* Đặt $w = x$ trong @eq:ndpl-teichmuller. Vì $(x, x, yz) = 0$ và $(x, x, y) = 0$, ta được
$$ (x, xy, z) = (x^2, y, z) - x(x, y, z) . $$ {#eq:ndpl-teich-square}

*Bước 4.* Ta chứng minh rằng $(xyx)z = x(y(xz))$ với mọi $x$, $y$, $z$. Ta có
$$ (xyx)z - x(y(xz)) = \big((xy)x\big)z - (xy)(xz) + (xy)(xz) - x\big(y(xz)\big) = (xy, x, z) + (x, y, xz) . $$
Theo bước 1, biểu thức này bằng $-(x, xy, z) - (x, xz, y)$. Theo @eq:ndpl-teich-square, một lần với $y$ và một lần với $z$, biểu thức này bằng
$$ -(x^2, y, z) - (x^2, z, y) + x\big((x, y, z) + (x, z, y)\big) = 0 , $$
vì cả hai tổng đều đổi dấu khi đổi chỗ hai vị trí cuối, và do đó bằng $0$.

*Bước 5.* Cho $u$ là nghiệm của $ua = 1$. Theo bước 1, $(au)a = a(ua) = a = 1a$. Phương trình $ya = a$ chỉ có một nghiệm, nên $au = 1$. Bây giờ bước 4 với $x = a$ và $y = u$ cho $az = \big(a(ua)\big)z = a\big(u(az)\big)$ với mỗi $z$. Phương trình $aw = az$ chỉ có một nghiệm, nên $u(az) = z$. Nếu cũng có $av = 1$, thì $v = u(av) = u1 = u$. Vậy $a^{-1} = u$ là phần tử duy nhất thỏa $a a^{-1} = 1$, và $a^{-1}(ab) = b$.

*Bước 6.* Cho $D^{\mathrm{op}}$ là tập $D$ với tích $x * y = yx$. Các tính chất 1 đến 5 đúng với $D^{\mathrm{op}}$, vì các tính chất này đi thành từng cặp mà tích mới đổi chỗ cho nhau. Nghịch đảo của $a$ trong $D^{\mathrm{op}}$ vẫn là $a^{-1}$, nên bước 5 trong $D^{\mathrm{op}}$ cho $(ba)a^{-1} = b$. Nghịch đảo của $a^{-1}$ là $a$, nên hai đẳng thức với $a^{-1}$ thay cho $a$ cho $a(a^{-1} b) = b = (b a^{-1}) a$.
:::

Đẳng thức của bước 4 là đồng nhất thức Moufang trái.

## Mặt phẳng trên một vành chia thay phiên

Giả sử $D$ là một vành chia thay phiên. Ta dùng các điểm và các đường thẳng của Mục 6.3: các điểm $(x, y)$, $(m)$ và $(\infty)$, các đường thẳng $[m, b]$ có phương trình $y = mx + b$, các đường thẳng $[c]$ có phương trình $x = c$, và $l_\infty$. Điểm $(m)$ nằm trên $l_\infty$ và trên các đường thẳng $[m, b]$, và $(\infty)$ nằm trên $l_\infty$ và trên các đường thẳng $[c]$.

::: theorem thm:ndpl-moufang (Mặt phẳng trên một vành chia thay phiên) {lean="none: this library has not stated it yet"}
Giả sử $D$ là một vành chia thay phiên.

1. $D$ là một tựa thể, nên $y = mx + b$ xác định một mặt phẳng tịnh tiến $\Pi(D)$ đối với $l_\infty$.
2. $\Pi(D)$ là một mặt phẳng Moufang.
3. $\Pi(D)$ là mặt phẳng Desargues khi và chỉ khi tích của $D$ có tính kết hợp.
:::

Kế hoạch của chứng minh:

1. Phần 1 suy ra từ @thm:ndpl-quasifield.
2. Một phép cộng tuyến biến $l$ thành $l'$ chuyển tính $(C, l)$-bắc cầu thành tính $(C', l')$-bắc cầu.
3. Các phép tịnh tiến, các phép trượt và hai phép đối hợp đưa $l_\infty$ đến mỗi đường thẳng, nên mỗi đường thẳng là một đường thẳng tịnh tiến.
4. Phần 3 suy ra từ @cor:ndpl-desarguesian.

::: proof
*Phần 1.* Ta kiểm tra @def:ndpl-quasifield. Các tính chất 1, 3 và 4 là các tính chất của $D$. Từ $0x = (0 + 0)x = 0x + 0x$, ta được $0x = 0$, và tương tự $x0 = 0$. Tính chất 5 là một phần của tính chất 5 của $D$. Với $m \ne m'$, theo luật phân phối phải, phương trình $mx = m'x + c$ có nghĩa là $(m - m')x = c$, và phương trình này có đúng một nghiệm. Vậy $D$ là một tựa thể, và @thm:ndpl-quasifield cho phần 1.

*Bước chuyển.* Cho $g$ là một phép cộng tuyến, $C$ là một điểm và $l$ là một đường thẳng. Một phép cộng tuyến $\alpha$ cố định mỗi điểm của $l$ và mỗi đường thẳng qua $C$ khi và chỉ khi $g \alpha g^{-1}$ cố định mỗi điểm của $g(l)$ và mỗi đường thẳng qua $g(C)$. Vậy $g \Gamma(C, l) g^{-1} = \Gamma(g(C), g(l))$. Giả sử $\Pi(D)$ là $(C, l)$-bắc cầu, và cho $P'$, $P''$ là các điểm của một đường thẳng qua $g(C)$, khác $g(C)$ và không nằm trên $g(l)$. Có một $\alpha \in \Gamma(C, l)$ biến $g^{-1}(P')$ thành $g^{-1}(P'')$, và khi đó $g \alpha g^{-1}$ biến $P'$ thành $P''$. Vậy $\Pi(D)$ là $(g(C), g(l))$-bắc cầu. Nói riêng, nếu $l$ là một đường thẳng tịnh tiến, thì $g(l)$ là một đường thẳng tịnh tiến.

*Bốn loại phép cộng tuyến.* Mỗi ánh xạ sau là một song ánh của các điểm biến mỗi đường thẳng lên một đường thẳng. Ánh xạ ngược của ánh xạ đó cùng loại, nên ánh xạ đó là một phép cộng tuyến.

- Các phép tịnh tiến $\tau_{u, v}$ của @thm:ndpl-quasifield biến $[m, b]$ thành $[m, b + v - mu]$ và $[c]$ thành $[c + u]$.
- Với $k \in D$, phép trượt $\eta_k$ biến $(x, y)$ thành $(x, y + kx)$ và $(m)$ thành $(m + k)$, và cố định $(\infty)$. Theo luật phân phối phải, $mx + b + kx = (m + k)x + b$. Vậy $\eta_k$ biến $[m, b]$ thành $[m + k, b]$, và cố định mỗi $[c]$ và $l_\infty$. Ánh xạ ngược của $\eta_k$ là $\eta_{-k}$.
- Ánh xạ $\sigma$ biến $(x, y)$ thành $(y, x)$, đổi chỗ $(0)$ và $(\infty)$, và biến $(m)$ thành $(m^{-1})$ với $m \ne 0$. Cho $m \ne 0$. Điểm $(x, mx + b)$ của $[m, b]$ được biến thành $(X, x)$ với $X = mx + b$, và theo @lem:ndpl-inverse, $x = m^{-1}(mx) = m^{-1}X - m^{-1}b$. Khi $x$ chạy khắp $D$, $X$ cũng chạy khắp $D$. Vậy $\sigma$ biến $[m, b]$ thành $[m^{-1}, -m^{-1}b]$. Ánh xạ $\sigma$ biến $[0, b]$ thành $[b]$, $[c]$ thành $[0, c]$, và $l_\infty$ thành $l_\infty$. Ngoài ra $\sigma^2 = 1$.
- Ánh xạ $\tau$ biến $(x, y)$ thành $(x^{-1}, y x^{-1})$ nếu $x \ne 0$, biến $(0, y)$ thành $(y)$ và $(m)$ thành $(0, m)$, và cố định $(\infty)$. Với $x \ne 0$, điểm $(x, mx + b)$ của $[m, b]$ được biến thành $(X, (mx)x^{-1} + bX)$ với $X = x^{-1}$, và theo @lem:ndpl-inverse, $(mx)x^{-1} = m$. Vậy ảnh là điểm $(X, bX + m)$ của $[b, m]$. Hai điểm còn lại $(0, b)$ và $(m)$ của $[m, b]$ được biến thành các điểm $(b)$ và $(0, m)$ của $[b, m]$. Vậy $\tau$ biến $[m, b]$ thành $[b, m]$. Với $c \ne 0$, ánh xạ $\tau$ biến $[c]$ thành $[c^{-1}]$, vì $y \mapsto y c^{-1}$ là một song ánh. Ánh xạ $\tau$ đổi chỗ $[0]$ và $l_\infty$. Ngoài ra, theo @lem:ndpl-inverse, $\tau^2 = 1$, vì $(y x^{-1}) x = y$.

*Phần 2.* Theo phần 1, $l_\infty$ là một đường thẳng tịnh tiến. Bây giờ $\tau$ biến $l_\infty$ thành $[0]$, $\sigma$ biến $[0]$ thành $[0, 0]$, $\eta_m$ biến $[0, 0]$ thành $[m, 0]$, và $\tau_{0, b}$ biến $[m, 0]$ thành $[m, b]$. Ngoài ra $\tau_{c, 0}$ biến $[0]$ thành $[c]$. Vậy mỗi đường thẳng là ảnh của $l_\infty$ qua một phép cộng tuyến, và theo bước chuyển ở trên, mỗi đường thẳng là một đường thẳng tịnh tiến.

*Phần 3.* Theo @cor:ndpl-desarguesian, $\Pi(D)$ là mặt phẳng Desargues khi và chỉ khi tích có tính kết hợp và $(x + y)a = xa + ya$ với mọi $x$, $y$, $a$. Điều kiện thứ hai đúng trong $D$.
:::

Vậy mặt phẳng $\Pi(\mathbb{O})$ trên các số octonion là một mặt phẳng Moufang không phải là mặt phẳng Desargues. Đây là một mặt phẳng vô hạn. Hai sự kiện sau chỉ được phát biểu, không chứng minh.

- Mỗi mặt phẳng Moufang đẳng cấu với $\Pi(D)$ với một vành chia thay phiên $D$. Szilasi phát biểu điều này với định lý Desargues nhỏ làm định nghĩa của một mặt phẳng Moufang, và theo @thm:dsrg-baer, đó là định nghĩa của ta. Về chứng minh, ông dẫn chiếu đến các sách của Hughes và Piper và của Stevenson [@szilasi2023, Sections 1 and 2]. Ông cũng phát biểu định lý của Bruck-Kleinfeld và Skornyakov: một vành chia thay phiên có tính kết hợp, hoặc là một đại số Cayley-Dickson trên một trường.
- Theo định lý Artin-Zorn, mỗi vành chia thay phiên hữu hạn là một trường. Vậy mỗi mặt phẳng Moufang hữu hạn là mặt phẳng Desargues, và thậm chí là mặt phẳng Pappus [@keppens2020, Section 4.3].

Vậy một mặt phẳng hữu hạn không phải là mặt phẳng Desargues có một đường thẳng không phải là đường thẳng tịnh tiến. Các mặt phẳng của các Mục 6.1, 6.3, 6.4 và 6.5 có một đường thẳng tịnh tiến, và các mặt phẳng đối ngẫu của chúng có một điểm tịnh tiến. @exr:ndpl-two-translation-lines cho thấy một đường thẳng tịnh tiến thứ hai buộc điều gì.

::: check chk:ndpl-moufang
1. Trong $\mathbb{O}$, tìm $e_1^{-1}$ và kiểm tra $e_1^{-1}(e_1 e_2) = e_2$.
2. Ánh xạ $\tau$ của chứng minh biến đường thẳng nào thành $[2, 3]$? Phép cộng tuyến nào của chứng minh biến $[0]$ thành $[1, 1]$?
3. Chứng minh của phần 2 của @thm:ndpl-moufang dùng luật nghịch đảo trái $m^{-1}(mx) = x$ ở đâu, và dùng luật nghịch đảo phải ở đâu?
:::
