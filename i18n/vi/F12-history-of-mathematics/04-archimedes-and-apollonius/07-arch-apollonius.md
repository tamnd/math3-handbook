---
title: Apollonius và các tính chất đặc trưng của đường cônic
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/07-arch-apollonius.md
source_hash: "70a6df6a"
translator: agent
reviewed_by: ""
---

Apollonius sinh ở Perga, và ông sống dưới triều Ptolemy Euergetes, triều đại kéo dài từ năm 247 tới năm 222 trước Công nguyên [@heath1896, p. lxviii]. Về tác phẩm Conics của ông, “Chỉ bảy Quyển trong tám Quyển còn lại tới nay, bốn Quyển bằng nguyên bản tiếng Hy Lạp, và ba Quyển trong một bản dịch tiếng Ả Rập” (p. lxviii). Quyển I cắt một hình nón bằng một mặt phẳng và tìm ra một tính chất của mỗi thiết diện trong mặt phẳng của thiết diện đó. Từ Hy Lạp *symptoma* xuất hiện trong một định nghĩa của Proclus, nơi Heath dịch nó là “tính chất” (p. xxxii).

## Apollonius chứng minh điều gì

Các Mệnh đề I.11 tới I.13 lấy một hình nón, một tam giác qua trục của nó, và một mặt phẳng cắt hình nón [@heath1896, pp. 8-12]. Mặt phẳng cắt tam giác theo một đường kính $PM$ của thiết diện, với đỉnh $P$. Một dây cung $QQ'$ của thiết diện, song song với một phương cố định, bị đường kính chia đôi tại $V$. Heath gọi $QV$ là một tung độ và $PV$ là hoành độ của nó. Apollonius cố định một đường thẳng $PL$ vuông góc với $PM$, với một độ dài mà hình nón cho.

- Trong I.11, đường kính song song với một cạnh của tam giác. Khi đó $QV^2 = PL \cdot PV$. Hình vuông trên tung độ là một hình chữ nhật được áp vào $PL$, nên thiết diện được gọi là parabol (p. 9).
- Trong I.12, đường kính cắt cạnh kia của tam giác ở phía bên kia của đỉnh hình nón, tại $P'$. Hình vuông trên tung độ là một hình chữ nhật trên $PL$ vượt ra ngoài $PL$, và thiết diện được gọi là đường hypebol (p. 10).
- Trong I.13, đường kính cắt cả hai cạnh, tại $P$ và $P'$. Hình chữ nhật thiếu hụt so với $PL$, và thiết diện được gọi là đường elip (pp. 11-12).

Heath viết: “Đường thẳng cố định PL được gọi là latus rectum” (p. 9). **Latus rectum (cạnh thẳng)** của một thiết diện là đường thẳng $PL$, và ta viết $\ell$ cho độ dài của nó; Heath viết $p$. Phương trình của một đường cônic ở dạng này, với hình vuông trên tung độ được so sánh với một hình chữ nhật trên latus rectum, là **tính chất đặc trưng của đường cônic** (symptom of a conic).

Ba cái tên đến từ [[application-of-areas|phép áp diện tích]] của @sec:eucl-geometric-algebra. Trong tiếng Hy Lạp, *parabole* nghĩa là sự áp vào, *hyperbole* nghĩa là sự vượt quá và *elleipsis* nghĩa là sự thiếu hụt. Trước Apollonius, các thiết diện có những tên khác. Archimedes gọi parabol là “thiết diện của một hình nón góc vuông” [@heath1912, p. 14]. Heath viết: “Mọi nhà nghiên cứu có thẩm quyền đều đồng ý gán cho Apollonius việc gọi ba đường cônic bằng các tên parabol, elip và hypebol” [@heath1896, p. lxxix]. Từ chỉ đường elip quả thật có ở ba chỗ trong các bản chép tay của Archimedes, nhưng Heath không nghi ngờ rằng “nó không có chỗ ở đó” [@heath1896, p. xlii]. Thuật ngữ *latus rectum* là tiếng Latinh; Heath cũng gọi đường thẳng này là tham số [@heath1896, p. lxxx].

## Các tính chất đặc trưng từ một hình nón tròn xoay

@fig:arch-symptoms cho thấy ba tính chất đặc trưng khi đường kính là một trục của thiết diện. Với một hình nón tròn xoay, đây là trường hợp một mặt phẳng vuông góc với mặt phẳng của tam giác qua trục.

::: figure fig:arch-symptoms {fig=f12-arch-symptoms width=0.8}
Ba tính chất đặc trưng với $PL = \ell = 1$. Với parabol, hình vuông trên $QV$ bằng hình chữ nhật trên $PL$ và $PV$. Với đường elip có $PP' = 3$, nó nhỏ hơn, và với đường hypebol có $PP' = 3$, nó lớn hơn.
:::

Lấy hình nón $x_1^2 + x_2^2 = x_3^2\tan^2\alpha$ với nửa góc ở đỉnh $\alpha$, $0 < \alpha < \pi/2$. Cho $P = (-s\sin\alpha, 0, s\cos\alpha)$ là điểm của một đường sinh ở khoảng cách $s > 0$ tới đỉnh hình nón. Cho mặt phẳng đi qua $P$ và chứa các phương $e_2 = (0, 1, 0)$ và $u = (\sin\varphi, 0, \cos\varphi)$, với $0 < \varphi < \pi - \alpha$. Ở đây $\varphi$ là góc giữa đường kính và trục. Một điểm của mặt phẳng là $P + xu + ye_2$, với hoành độ $x$ và tung độ $y$.

::: proposition prop:arch-symptoms (Các tính chất đặc trưng từ một hình nón) {lean="none: an identity of trigonometric polynomials in coordinates, and the cone and the plane are not set up in the library for this use"}
Điểm $P + xu + ye_2$ nằm trên hình nón khi và chỉ khi
$$ y^2 = \ell x + c x^2, \quad \ell = \frac{2s\sin\alpha\,\sin(\alpha + \varphi)}{\cos\alpha}, \quad c = \frac{\sin(\alpha - \varphi)\sin(\alpha + \varphi)}{\cos^2\alpha}. $$ {#eq:arch-symptom}
Vậy thiết diện là một parabol $y^2 = \ell x$ nếu $\varphi = \alpha$, và khi đó $\ell = 4s\sin^2\alpha$. Đặt $d = 2s\sin\alpha\cos\alpha / |\sin(\varphi - \alpha)|$ nếu $\varphi \ne \alpha$. Thiết diện là một đường elip $y^2 = \ell x - \frac{\ell}{d}x^2$ nếu $\varphi > \alpha$, và là một đường hypebol $y^2 = \ell x + \frac{\ell}{d}x^2$ nếu $\varphi < \alpha$.
:::

::: proof
Điểm có các tọa độ $x_1 = x\sin\varphi - s\sin\alpha$, $x_2 = y$ và $x_3 = s\cos\alpha + x\cos\varphi$. Vậy nó nằm trên hình nón khi và chỉ khi
$$ y^2 = \tan^2\alpha\,(s\cos\alpha + x\cos\varphi)^2 - (x\sin\varphi - s\sin\alpha)^2. $$
Các số hạng $s^2\sin^2\alpha$ triệt tiêu nhau. Hệ số của $x$ là $2s\sin\alpha\,(\tan\alpha\cos\varphi + \sin\varphi)$, và $\tan\alpha\cos\varphi + \sin\varphi = \sin(\alpha + \varphi)/\cos\alpha$. Hệ số của $x^2$ là
$$ \frac{\sin^2\alpha\cos^2\varphi - \cos^2\alpha\sin^2\varphi}{\cos^2\alpha} = \frac{\sin(\alpha - \varphi)\sin(\alpha + \varphi)}{\cos^2\alpha}. $$
Với $\varphi = \alpha$, ta được $c = 0$ và $\ell = 2s\sin\alpha\sin 2\alpha/\cos\alpha = 4s\sin^2\alpha$. Trong trường hợp khác, $\sin(\alpha + \varphi) > 0$, nên $c$ cùng dấu với $\sin(\alpha - \varphi)$, và $|c| = \ell/d$ theo định nghĩa của $d$.
:::

Trong đường elip, $y = 0$ tại $x = d$, nên $d$ là đường kính $PP'$; trong đường hypebol, $P'$ nằm tại $x = -d$. Với $\varphi = \alpha$, tỉ số của I.11 cho $PL : PA = BC^2 : (BA \cdot AC)$, trong đó $PA = s$ và $BC^2 : (BA \cdot AC) = 4\sin^2\alpha$. Vậy $PL = 4s\sin^2\alpha$, điều này khớp với @eq:arch-symptom.

::: example ex:arch-latus-rectum (Latus rectum của một parabol)
Lấy $\alpha = 30^\circ$ và $s = 2$, và cắt song song với một đường sinh. Khi đó $\ell = 4 \cdot 2 \cdot \frac14 = 2$, và thiết diện là $y^2 = 2x$. Chương trình trong examples/F12/archimedes tính $\ell$ và $c$ từ một hình nón và kiểm tra các điểm của thiết diện theo @eq:arch-symptom.
:::

Đặt $\ell = 2b^2/a$ và $d = 2a$ trong tính chất đặc trưng của đường elip. Khi đó $y^2 = \frac{b^2}{a^2}(2ax - x^2)$, và phép đổi biến $x = a + X$ cho $X^2/a^2 + y^2/b^2 = 1$. Đây là phương trình của @thm:con-ellipse-equation. S24 tìm parabol của một nhát cắt song song trong các tọa độ khác, với $1/p$ thay cho $\ell$ (@prop:con-parabola-cut). Các [[conic-section|đường cônic]] của @def:con-conic là các đường cong của Apollonius.

## Các tiêu điểm

Apollonius xác định các tiêu điểm của các đường cônic có tâm, tức là đường elip và đường hypebol. Heath ghi chú rằng ông không nhắc tới tiêu điểm của một parabol [@heath1896, p. xxxix]. G2 tìm các tiêu điểm từ hình nón bằng các mặt cầu Dandelin (@thm:cnq-dandelin), một chứng minh của năm 1822.

## Phát biểu lại làm mất gì

Tính chất đặc trưng $y^2 = \ell x + cx^2$ trông giống một phương trình theo tọa độ, nhưng Apollonius không có tọa độ. Hoành độ và tung độ của ông thuộc về một đường kính của một thiết diện. Với mỗi đường kính có một latus rectum khác, và trong một hình nón tổng quát, các tung độ không vuông góc với đường kính. Phát biểu lại chỉ lấy trường hợp của một trục.

Với Apollonius, latus rectum là một đường thẳng mà hình nón cho, qua tỉ số của I.11. Với chúng ta, nó là một hệ số. Chỉ có ba cái tên còn giữ hình ảnh Hy Lạp về một hình chữ nhật được áp vào một đường thẳng.

::: check chk:arch-apollonius

1. Với $\alpha = 30^\circ$, $s = 2$ và $\varphi = 60^\circ$, tìm $\ell$, $c$ và $d$. Đó là thiết diện nào?
2. Vì sao $\varphi = 0$ là một đường hypebol và không bao giờ là một parabol?
3. Tên nào trong ba tên Hy Lạp mô tả một hình chữ nhật quá lớn?
:::
