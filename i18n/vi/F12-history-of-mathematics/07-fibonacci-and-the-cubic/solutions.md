---
title: Lời giải
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/solutions.md
source_hash: "e7dd0121"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rena-opening
1. $(\sqrt 3 - 1)^3 = 3\sqrt 3 - 9 + 3\sqrt 3 - 1 = 6\sqrt 3 - 10$, và $6\sqrt 3 = \sqrt{108}$.
2. Thương là $x^2 + 2x + 10$ với số dư 0. Vì $x^2 + 2x + 10 = (x + 1)^2 + 9 \ge 9$, thương không có nghiệm thực.
3. Đó là $\sqrt[3]{\sqrt{108} + 10}$: căn bậc ba của toàn bộ tổng.
:::

::: answer chk:rena-fibonacci
1. Hai số đếm tiếp theo là $233 + 377 = 610$ và $377 + 610 = 987$.
2. $f(1.3688) = -0.000171$ và $f(1.3689) = 0.001939$, tới sáu chữ số thập phân. Giá trị đầu âm, nên nghiệm nằm giữa hai số đó.
3. Đa thức là monic. Vậy theo @thm:rrt-rational-root, một nghiệm hữu tỉ là một số nguyên chia hết 20.
:::

::: answer chk:rena-priority
1. Quesiti của Tartaglia cho ngày 25 tháng 3 năm 1539, trong tiêu đề của Quesito XXXIIII ở tờ 120r. Chương XI của Cardano cho “khoảng ba mươi năm trước” ở tờ 29v, tức là khoảng năm 1515.
2. Bài thơ đòi tìm hai số có hiệu bằng số đã cho. Đó là $u^3$ và $v^3$, nên $u$ và $v$ là các căn bậc ba của chúng.
3. Không có nguồn nào mà chúng tôi đã mở cho biết năm đó. Một năm lấy từ một cuốn sách mà chúng tôi chưa mở sẽ là một sự kiện không có nguồn.
:::

::: answer chk:rena-cardano
1. Ở đây $D = 4 + 1 = 5$, nên $u^3 = \sqrt 5 + 2$ và $v^3 = \sqrt 5 - 2$. Bây giờ $\bigl((1 + \sqrt 5)/2\bigr)^3 = (16 + 8\sqrt 5)/8 = 2 + \sqrt 5$. Theo cùng cách đó $v = (\sqrt 5 - 1)/2$, và $u - v = 1$. Kiểm tra: $1 + 3 = 4$.
2. Các số $u$ và $v$ dương cho $uv > 0$, nên $uv = p/3 < 0$ là không thể.
3. Đó là lập phương bằng các vật và một số, loại của chương XII.
:::

::: answer chk:rena-imaginary
1. Tổng là $5 + 5 = 10$. Tích là $25 - (\sqrt{-15})^2 = 25 + 15 = 40$.
2. Ở đây $p = -7$ và $q = 6$, nên $D = 9 - 343/27 = -100/27$. Các nghiệm cho $\Delta = \bigl((1 - 2)(1 + 3)(2 + 3)\bigr)^2 = 400$, và $-108D = 400$.
3. Không. Nó có nghiệm hữu tỉ 1, nên nó khả quy trên $\mathbb{Q}$. Quy tắc vẫn cần $\sqrt D$ với $D < 0$, nhưng các nghiệm là hữu tỉ.
:::

::: answer chk:rena-bombelli
1. Với $a = 2$ và $b = -1$, phần thực là $8 - 6 = 2$ và phần chứa $i$ là $-12 + 1 = -11$. Vậy $(2 - i)^3 = 2 - 11i$.
2. $(-i)(-i) = i^2 = -1$.
3. Tích của hai căn bậc ba là $5\omega$, không phải $p/3 = 5$. Tổng là $1.8660 + 3.2321i$, một số không thực, trong khi phương trình bậc ba có ba nghiệm thực.
:::

::: answer chk:rena-ferrari
1. Nhân với $6x$: $36 + 6x^2 + x^4 = 60x$.
2. Hiệu là $2y(x^2 + 6) + y^2 + 6x^2 + 60x = (2y + 6)x^2 + 60x + y^2 + 12y$, vế phải của @eq:rena-ferrari-square.
3. $(z - 5)^3 + 15(z - 5)^2 + 36(z - 5) = z^3 - 39z + 70$. Cho biểu thức này bằng 450, ta được $z^3 = 39z + 380$.
:::

::: answer chk:rena-viete
1. Ở đây $m = 1$ và $\cos\theta = 2/2 = 1$, nên $\theta = 0$. Các nghiệm là $2$ và $-1$, và $-1$ là một nghiệm kép: $(x - 2)(x + 1)^2 = x^3 - 3x - 2$.
2. Ở đây $m = \sqrt 2$, nên $2m^3 = 4\sqrt 2 = 5.657 < 20$. Khi đó $\cos\theta = 20/5.657 > 1$, và không có góc nào như vậy. Phương trình bậc ba chỉ có một nghiệm thực.
3. $B$ đại diện cho một đại lượng đã cho. $A$ và $E$ là các nguyên âm, nên chúng đại diện cho các đại lượng cần tìm.
:::

::: answer chk:rena-notation
1. $x^3 = 15x + 4$.
2. Bằng lời là “cubus & 6 positiones, aequantur 20” (tờ 30r). Với các ký hiệu của tờ 74r, đó là “1 cubus p: 6 positionibus aequantur 20”.
3. “bởi vì không có .2. thứ nào có thể bằng nhau hơn”.
:::

## Bài tập

::: solution exr:rena-six-twenty
Ở đây $a^3 - b^3 = (\sqrt{108} + 10) - (\sqrt{108} - 10) = 20$ và $(ab)^3 = 108 - 100 = 8$, nên $ab = 2$. Đặt $x = a - b$. Khi đó $x^3 = a^3 - b^3 - 3ab(a - b) = 20 - 6x$, nên $x$ là một nghiệm của $x^3 + 6x = 20$. Theo @chk:rena-opening, phương trình bậc ba này có một nghiệm thực duy nhất là 2, nên $a - b = 2$.
:::

::: solution exr:rena-parts
Hai phần $x$ và $10 - x$ có tích $x(10 - x) = 40$, nên $x^2 - 10x + 40 = 0$. Công thức nghiệm cho $x = 5 \pm \sqrt{25 - 40} = 5 \pm \sqrt{-15}$. Tích của chúng là $25 - (-15) = 40$. Đây là bài toán của Cardano ở tờ 66r.
:::

::: solution exr:rena-two-i
$(2 + i)^3 = 8 + 12i + 6i^2 + i^3 = 8 + 12i - 6 - i = 2 + 11i$. Lấy liên hợp ta được $(2 - i)^3 = 2 - 11i$. Vì $\sqrt{-121} = 11i$, cách chọn $2 + i$ và $2 - i$ cho các căn bậc ba cho tổng bằng 4. Tích của chúng là $5 = p/3$, như quy tắc đòi hỏi.
:::

::: solution exr:rena-rabbits
Cho $c_n$ là số đếm sau tháng $n$, với $c_0 = 1$ và $c_1 = 2$. Cặp đầu tiên sinh con ngay, và một cặp ra đời trong tháng $k$ sinh con từ tháng $k + 2$ trở đi. Vậy các cặp sinh con trong tháng $n$ là các cặp đã sống sau tháng $n - 2$. Do đó $c_n = c_{n-1} + c_{n-2}$. Các số đếm là 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233 và 377, và số đếm thứ mười hai là 377.
:::

::: solution exr:rena-flos-shift
Với $x = y - \frac23$, ta được $x^3 = y^3 - 2y^2 + \frac43y - \frac{8}{27}$ và $2x^2 = 2y^2 - \frac83y + \frac89$. Ngoài ra $10x = 10y - \frac{20}{3}$. Tổng trừ đi 20 là $y^3 + \frac{26}{3}y - \frac{704}{27}$. Vậy $p = \frac{26}{3}$, $q = \frac{704}{27}$, và $(q/2)^2 + (p/3)^3 = \frac{123904}{729} + \frac{17576}{729} = \frac{141480}{729} = \frac{5240}{27}$.
:::

::: solution exr:rena-flos-candidates
Các giá trị là $f(1) = -7$, $f(-1) = -29$, $f(2) = 16$, $f(-2) = -40$, $f(4) = 116$ và $f(-4) = -92$. Tiếp theo $f(5) = 205$, $f(-5) = -145$, $f(10) = 1280$, $f(-10) = -920$, $f(20) = 8980$ và $f(-20) = -7420$. Không giá trị nào bằng 0.
:::

::: solution exr:rena-flos-root
Ở đây $D = 5240/27 = 194.0740740741$. Quy tắc cho $y = \sqrt[3]{\sqrt D + q/2} - \sqrt[3]{\sqrt D - q/2}$, và $x = y - 2/3 = 1.3688081078214$. Bước Newton là $x \mapsto x - f(x)/f^{\prime}(x)$ với $f^{\prime}(x) = 3x^2 + 4x + 10$. Bắt đầu từ $x = 1$, nó đạt tới cùng 13 chữ số thập phân đó. Các phân số chính xác cho $1;22,7,42,33,4,40 = 1.3688081078532\dots$. Hiệu với nghiệm, tính tới 40 chữ số, là $3.19 \cdot 10^{-11}$.
:::

::: solution exr:rena-flos-field
Tính bất khả quy là phần 2 của @prop:rena-flos: một nhân tử bậc 1 sẽ cho một nghiệm hữu tỉ. Cho $\alpha$ là nghiệm. Nếu $\alpha \in K = \mathbb{Q}(\sqrt a, \sqrt b)$, thì $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt a) \subseteq K$ là một tháp trong đó mỗi bước có bậc 1 hoặc 2. Vậy $[K : \mathbb{Q}]$ chia hết 4. Công thức tháp cho rằng $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 3$ chia hết $[K : \mathbb{Q}]$. Điều này sai.
:::

::: solution exr:rena-casus-example
Ở đây $p = -3$ và $q = 1$, nên $D = \frac14 - 1 = -\frac34$. Đặt $t = 2\cos\varphi$. Khi đó $t^3 - 3t + 1 = 2(4\cos^3\varphi - 3\cos\varphi) + 1 = 2\cos 3\varphi + 1$. Biểu thức này bằng 0 khi $\cos 3\varphi = -\frac12$, vậy với $3\varphi = \frac{2\pi}{3}, \frac{4\pi}{3}, \frac{8\pi}{3}$. Các góc này cho ba số phân biệt $2\cos\frac{2\pi}{9} = 1.5320888862$, $2\cos\frac{4\pi}{9} = 0.3472963553$ và $2\cos\frac{8\pi}{9} = -1.8793852416$. Khi đó $-4p^3 - 27q^2 = 108 - 27 = 81$. Tích các hiệu của ba số có giá trị tuyệt đối $9.0000000000$, và bình phương của nó là 81.
:::

::: solution exr:rena-casus-identity
Với $r_3 = -(r_1 + r_2)$, ta được $p = r_1r_2 + (r_1 + r_2)r_3 = -(r_1^2 + r_1r_2 + r_2^2)$ và $q = -r_1r_2r_3 = r_1r_2(r_1 + r_2)$. Đặt $s = r_1 + r_2$ và $d = r_1 - r_2$. Khi đó $r_1 - r_3 = 2r_1 + r_2$ và $r_2 - r_3 = r_1 + 2r_2$, nên $(r_1 - r_3)(r_2 - r_3) = 2s^2 + r_1r_2$. Với $r_1r_2 = (s^2 - d^2)/4$, biểu thức này là $(9s^2 - d^2)/4$. Vậy vế trái là $d^2(9s^2 - d^2)^2/16$. Ở vế phải, $p = -(3s^2 + d^2)/4$ và $q = s(s^2 - d^2)/4$. Vậy
$$ -4p^3 - 27q^2 = \frac{(3s^2 + d^2)^3 - 27s^2(s^2 - d^2)^2}{16} . $$
Tử số khai triển thành $d^6 - 18s^2d^4 + 81s^4d^2$, tức là $d^2(9s^2 - d^2)^2$. Một chương trình xác nhận đẳng thức tại các điểm ngẫu nhiên.
:::

::: solution exr:rena-viete-exact
Ở đây $m = \sqrt 5$ và $\cos\theta = 2/(5\sqrt 5)$. Cho $\varphi = \theta/3$, nên $0 \le \varphi \le \pi/3$. Khi đó $c = \cos\varphi$ nằm trong $[1/2, 1]$, và $4c^3 - 3c = \cos\theta$ theo công thức côsin của góc gấp ba. Số $c = 2/\sqrt 5$ là một nghiệm, vì $4c^3 - 3c = (32/5 - 6)/\sqrt 5 = 2/(5\sqrt 5)$. Đạo hàm $12c^2 - 3$ dương khi $c > 1/2$, nên $4c^3 - 3c$ tăng trên $[1/2, 1]$, và không có $c$ nào khác trong đoạn đó là nghiệm. Vậy $\cos\varphi = 2/\sqrt 5$, và khi đó $\sin\varphi = 1/\sqrt 5$. Nghiệm thứ nhất là $2\sqrt 5 \cdot 2/\sqrt 5 = 4$. Theo công thức côsin của một hiệu,
$$ 2\sqrt 5\cos\left(\varphi - \frac{2\pi}{3}\right) = 2\sqrt 5\left(-\frac12 \cdot \frac{2}{\sqrt 5} + \frac{\sqrt 3}{2} \cdot \frac{1}{\sqrt 5}\right) = -2 + \sqrt 3 . $$
Góc thứ ba $\varphi - 4\pi/3$ có sin bằng $-\sqrt 3/2$ trong cùng công thức, nên nó cho $-2 - \sqrt 3$.
:::

::: solution exr:rena-resolvent
Cộng $2y(x^2 + 6) + y^2$ vào cả hai vế. Vế trái là $(x^2 + 6 + y)^2$, và vế phải là $(2y + 6)x^2 + 60x + y^2 + 12y$. Một tam thức bậc hai $Ax^2 + Bx + C$ với $A \ne 0$ là bình phương của một đa thức bậc 1 khi và chỉ khi $B^2 = 4AC$. Vậy $3600 = 4(2y + 6)(y^2 + 12y)$. Đây là $2y^3 + 30y^2 + 72y = 900$, và chia cho 2 ta được phương trình bậc ba.
:::

::: solution exr:rena-ferrari-compute
Ở đây $190^2 - 13^3 = 33903$ và $\sqrt{33903} = 184.1276730967$. Các căn bậc ba của $190 \pm 184.1276730967$ là $7.2056518964$ và $1.8041393321$, nên $z = 9.0097912285$ và $y_0 = 4.0097912285$. Khi đó $\lambda = 3.7442732882$ và $\mu = 8.0122356705$. Nhân tử $x^2 - \lambda x + 6 + y_0 - \mu$ có các nghiệm $3.0998744240$ và $0.6443988642$. Nhân tử kia có các nghiệm $-1.8721366 \pm 3.8101353i$.

Bản in có $287\frac12$ ở chỗ của 190 và $80449\frac14$ ở chỗ của 33903. Nó cũng trừ đi 5. Giá trị của nó là $4.866081554$, và nó cho 645.58 ở vế trái của phương trình bậc ba. Bây giờ $287\frac12 = 575/2$, và $287\frac12^2 - 13^3 = 80459\frac14$. Vậy biểu thức in ra cũng không phải là quy tắc cho $z^3 = 39z + 575$. Các nguồn mà chúng tôi đã mở không nói các số đó đã xuất hiện như thế nào.
:::

::: solution exr:rena-cube-four
Ở đây $u = \sqrt[3]{4} = 1.5874010520$ và $x = u - 1 = 0.5874010520$. Quy tắc cần $uv = p/3$ và $u^3 - v^3 = q$, nên $p = 3u = 4.7622031559$ và $q = 3$. Hình lập phương cạnh $u$ được cắt thành một hình lập phương cạnh $x$, một hình lập phương cạnh 1, ba hình hộp $x \times x \times 1$ và ba hình hộp $x \times 1 \times 1$. Thể tích của chúng là $x^3 = 0.2026768565$, $1$, $x^2 = 0.3450399959$ cho mỗi hình hộp trong ba hình hộp loại thứ nhất và $x = 0.5874010520$ cho mỗi hình hộp trong ba hình hộp loại sau. Tổng là $0.2026768565 + 1 + 1.0351199876 + 1.7622031559 = 4.0000000000$. Và $x^3 + px = 0.2026768565 + 2.7973231435 = 3$.
:::

::: solution exr:rena-real-roots
Viết quy tắc dưới dạng $t = u + v$ với $u^3 = -q/2 + \sqrt D$, $v^3 = -q/2 - \sqrt D$ và $uv = -p/3$, như trong @thm:rrt-cardano. Với mọi $u$ và $v$ như vậy, $t^3 = u^3 + v^3 + 3uv(u + v) = -q - pt$, nên $t$ là một nghiệm.

Giả sử phương trình bậc ba có đúng một nghiệm thực. Nếu $p = q = 0$, nghiệm là 0 và quy tắc cho 0. Nếu không, các trường hợp của @prop:rena-casus cho $D > 0$. Khi đó $u^3$ và $v^3$ là thực. Lấy các căn bậc ba thực. Vì $u^3v^3 = q^2/4 - D = -(p/3)^3$, số thực $uv$ bằng $-p/3$. Vậy $u + v$ là một nghiệm thực, và nó là nghiệm thực duy nhất.

Bây giờ giả sử các nghiệm là thực và phân biệt. Theo @prop:rena-casus, $D < 0$. Vậy $\sqrt D$ không thực, và $u^3 = -q/2 + \sqrt D$ không thực với cả hai cách chọn căn bậc hai. Một số $u$ thực có lập phương thực. Vậy mọi căn bậc ba $u$ đều không thực, và điều tương tự đúng cho $v$.
:::

::: solution exr:rena-poem
Các nguồn đã mở trả lời câu hỏi thứ nhất. Viết $p$ cho số các vật và $q$ cho số. Bài thơ ở tờ 120v có ba trường hợp [@tartaglia1554, fol. 120v].

1. “Quando chel cubo con le cose appresso / Se agguaglia à qualche numero”: đây là $x^3 + px = q$. Tìm $U$ và $V$ với $U - V = q$ và $UV = (p/3)^3$. Khi đó “Delli lor lati cubi ben sottratti”, hiệu các căn bậc ba của chúng, là vật: $x = \sqrt[3]{U} - \sqrt[3]{V}$. Đây là loại của chương XI, “De cubo & rebus aequalibus numero” [@cardano1545, fol. 29v].
2. “Quando che'l cubo restasse lui solo”, khi lập phương đứng một mình ở một vế: đây là $x^3 = px + q$. Chia số thành hai phần $U$ và $V$ có tích bằng $(p/3)^3$, nên $U + V = q$. Khi đó “Torrai li lati cubi insieme gionti”, hãy lấy các căn bậc ba cộng lại với nhau: $x = \sqrt[3]{U} + \sqrt[3]{V}$. Đây là loại của chương XII, “De cubo aequali rebus & numero” [@cardano1545, fol. 31r].
3. “El terzo poi de questi nostri conti / Se solue col secondo”: trường hợp thứ ba được giải nhờ trường hợp thứ hai. Bài thơ không nêu tên loại đó. Loại duy nhất còn lại có một lập phương, các vật và một số là $x^3 + q = px$. Đây là loại của chương XIII, “De cubo & numero aequalibus rebus”, và chứng minh của chương này bắt đầu bằng “Hoc capitulum ex praecedenti trahitur”, chương này được rút ra từ chương trước [@cardano1545, fol. 31v]. Vậy cả hai văn bản đều giải loại thứ ba nhờ loại thứ hai.

Mỗi văn bản cho những điều mà văn bản kia thiếu. Bài thơ không nói cách tìm $U$ và $V$. Quy tắc của chương XI thì nói. Hãy nâng một phần ba số các vật lên lập phương, cộng thêm bình phương của một nửa số, và lấy căn bậc hai. Rồi cộng một nửa số vào căn đó và trừ một nửa số khỏi căn đó [@cardano1545, fol. 30r]. Bài thơ không có chứng minh và không có ví dụ. Sau bài thơ, Tartaglia viết rằng Cardano sẽ hiểu tất cả “senz'altro essempio”, không cần ví dụ nào khác [@tartaglia1554, fol. 120v]. Chương XI có chứng minh bằng phép cắt hình lập phương, rồi quy tắc và hai ví dụ. Chương XII cho một điều kiện mà bài thơ không cho. Quy tắc của chương đúng khi lập phương của một phần ba số các vật không lớn hơn bình phương của một nửa số. Khi lập phương đó lớn hơn, Cardano chỉ người đọc tới “quaestionem Alizam” [@cardano1545, fol. 31r and 31v]. Đây là trường hợp của @sec:rena-imaginary. Bài thơ cho điều mà Ars Magna không cho: một năm và một nơi chốn cho việc Tartaglia tìm ra quy tắc.

Có hai điều còn để ngỏ. Thứ nhất, không có nguồn đã mở nào cho thấy del Ferro hoặc Tartaglia đã tìm ra quy tắc như thế nào. Cardano chỉ nói rằng cuộc thi với Fior đã cho Tartaglia dịp để tìm ra nó [@cardano1545, fol. 29v]. Thứ hai, chúng tôi đã mở bản in lại năm 1554, không phải ấn bản đầu tiên năm 1546, nên chúng tôi không biết các chữ của bài thơ có thay đổi hay không.
:::
