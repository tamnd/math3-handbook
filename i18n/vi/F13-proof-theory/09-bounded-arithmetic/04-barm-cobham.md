---
title: "Thời gian đa thức không cần máy"
source: content/F13-proof-theory/09-bounded-arithmetic/04-barm-cobham.md
source_hash: "81d0a55e"
translator: agent
reviewed_by: ""
---

Một lý thuyết nói về các số và các hàm, chứ không nói về băng và trạng thái. Mục này mô tả các hàm nhanh mà không cần đến máy: bằng vài hàm cơ sở, phép hợp, và một dạng đệ quy.

## Các hàm có thời gian đa thức

Máy làm việc trên các từ, còn các hàm của ta làm việc trên các số. Ta viết một số theo hệ nhị phân, không có chữ số 0 ở đầu, và viết 0 là từ rỗng. Vậy $x$ là một từ có $|x|$ ký hiệu. Nếu có nhiều số thì ta đặt dấu phẩy giữa chúng.

::: definition def:barm-fp (Các hàm tính được trong thời gian đa thức) {lean="none: dự kiến làm mối nối với các máy của Mathlib có thời gian đa thức, chưa được làm"}
Một hàm $f \colon \mathbb{N}^k \to \mathbb{N}$ là *tính được trong thời gian đa thức* nếu có một máy $M$ với một băng hoặc nhiều băng tính $f$ và có một đa thức $p$ làm cận thời gian. Nghĩa là $M$ dừng trên $x_1, \dots, x_k$ sau nhiều nhất $p(|x_1| + \dots + |x_k|)$ bước. Ta ký hiệu $\mathsf{FP}$ là tập các hàm này.
:::

Dùng nhiều băng chỉ là để cho tiện. Theo @thm:turm-multitape, một máy một băng tính cùng hàm ấy trong $O((n + t)^2)$ bước, trong đó $n$ là độ dài của đầu vào và $t$ là số bước của máy thứ nhất.

Phép cộng thuộc $\mathsf{FP}$: hãy viết hai số trên hai băng và cộng từng chữ số một từ bên phải. Phép nhân cũng thuộc $\mathsf{FP}$. Hàm $2^x$ không thuộc $\mathsf{FP}$, vì máy sẽ phải viết $x + 1$ chữ số.

## Đệ quy theo các chữ số

Đệ quy nguyên thủy tính $f(z)$ từ $f(z - 1)$. Với một số có 100 chữ số, đó là một dây chuyền gồm khoảng $2^{100}$ bước. Nhưng ta cũng có thể đi từ $z$ đến $\lfloor z / 2 \rfloor$. Trong mục này ta viết $z'$ cho số ấy. Đó là $z$ bỏ đi chữ số cuối, nên sau $|z|$ bước ta về đến 0. @fig:barm-cobham cho thấy một dây chuyền như vậy.

::: figure fig:barm-cobham {fig=f13-barm-cobham width=0.95}
Đệ quy theo các chữ số của $z = 99$. Trên đường đi xuống, mỗi bước bỏ đi chữ số cuối, và bảy bước dẫn đến 0. Trên đường đi lên, giá trị của $f$ được tính từ giá trị tại một nửa của số ấy.
:::

Có phải mọi phép đệ quy như vậy đều nhanh không? Nó có ít bước, nhưng một bước có thể làm cho giá trị dài ra rất nhiều.

::: example ex:barm-unbounded (Một phép đệ quy ngắn với một giá trị dài)
Đặt $f(0) = 1$ và $f(z) = 2 \cdot f(z')^2$ với $z > 0$. Các giá trị dọc theo dây chuyền là $1, 2, 8, 128, 32768, \dots$, các lũy thừa của hai với các số mũ $0, 1, 3, 7, 15, \dots$. Nếu $|z| = n$ thì $f(z) = 2^{2^n - 1}$, một số có $2^n$ chữ số. Với $z = 99999$, chỉ 17 bước đã dẫn đến một số có 131072 chữ số. Mỗi phép bình phương làm độ dài tăng gấp đôi.
:::

Vậy ta cần một điều kiện thứ hai: giá trị phải ở dưới một cận đã biết.

::: definition def:barm-bounded-recursion (Đệ quy bị chặn theo ký hiệu) {lean="none: Mathlib có đệ quy theo các chữ số nhị phân, nhưng không có dạng có cận này"}
Cho $g(\vec{x})$, $h(\vec{x}, z, v)$ và $k(\vec{x}, z)$ là các hàm. Hàm $f$ được tạo ra từ chúng bằng **đệ quy bị chặn theo ký hiệu** nếu
$$ f(\vec{x}, 0) = g(\vec{x}) , \qquad f(\vec{x}, z) = \min \bigl( h(\vec{x}, z, f(\vec{x}, z')), \; k(\vec{x}, z) \bigr) \quad \text{với } z > 0 , \quad z' = \lfloor z / 2 \rfloor . $$
Tập $\mathcal{C}$ là tập hàm nhỏ nhất chứa các hàm cơ sở và đóng đối với phép hợp và phép đệ quy bị chặn theo ký hiệu. Các hàm cơ sở là các phép chiếu, $0$, $S(x)$, $2x$, $\lfloor x / 2 \rfloor$, $x \bmod 2$, $x \mathbin{\#} y$, và hàm chọn $c(x, y, z)$, bằng $y$ nếu $x = 0$, và bằng $z$ nếu $x \ne 0$.
:::

“Ký hiệu” ở đây là một từ cũ chỉ các chữ số của một số. Trong dạng của A. Cobham, cận là một điều kiện: phép đệ quy chỉ được phép nếu các giá trị của nó không vượt quá $k(\vec{x}, z)$. Khi đó ta phải biết một điều trước khi được viết hàm ra. Với phép cắt giá trị của ta, mọi $g$, $h$, $k$ đều cho một hàm. Dạng của Cobham là trường hợp mà phép cắt giá trị không bao giờ tác động.

::: example ex:barm-base-three (Có và không có phép cắt giá trị)
Hãy đọc các chữ số nhị phân của $z$ như các chữ số trong cơ số 3. Đây là phép đệ quy $f(0) = 0$ và $f(z) = 3 \cdot f(z') + (z \bmod 2)$. Với $z = 6$, viết theo hệ nhị phân là 110, ta được $9 + 3 + 0 = 12$. Với cận $z \mathbin{\#} z$, phép cắt giá trị không bao giờ tác động, vì $3^n \le 2^{n \cdot n}$ với $n \ge 2$, và với $z = 1$ thì giá trị là 1.

Bây giờ hãy lấy cận $2z$ thay vào đó. @fig:barm-bounded cho thấy điều gì xảy ra. Với $z = 4$, bước đệ quy cho 9, và cận đổi số này thành 8. Khi đó $f(8)$ và $f(9)$ được tính từ 8 chứ không phải từ 9. Kết quả vẫn là một hàm, nhưng không phải là hàm mà ta muốn. Vì vậy ta phải chứng minh rằng một cận là đủ lớn.
:::

::: figure fig:barm-bounded {fig=f13-barm-bounded width=0.95}
Các giá trị của phép đệ quy trong @ex:barm-base-three với cận $2z$, cho $z$ từ 1 đến 15. Mỗi số $z$ đứng bên dưới một nửa của nó. Ở những chỗ cận tác động, giá trị của bước đệ quy bị gạch đi.
:::

## Hai chương trình

::: example ex:barm-addition (Phép dịch và phép cộng)
*Phép dịch.* Đặt $\mathrm{sh}(x, 0) = x$ và $\mathrm{sh}(x, z) = \lfloor \mathrm{sh}(x, z') / 2 \rfloor$, với cận $x$. Đây là $x$ bỏ đi $|z|$ chữ số cuối, tức là $\lfloor x / 2^{|z|} \rfloor$.

*Phép cộng.* Ở trường, ta cộng từ bên phải và ghi lại số nhớ. Ở đây ta đi từ bên trái. Gọi $X$ và $Y$ là phần mà ta đã đọc của $x$ và của $y$ cho đến lúc này. Khi ta đọc thêm một chữ số của cả hai số, $X + Y$ trở thành $2 (X + Y)$ cộng với hai chữ số mới. Với $5 + 3$, viết theo hệ nhị phân là $101 + 011$, các tổng là 0, rồi $0 + 1 + 0 = 1$, rồi $2 + 0 + 1 = 3$, và $6 + 1 + 1 = 8$.

Để viết điều này thành một phép đệ quy, đặt $w = (2x + 1) \mathbin{\#} (2y + 1)$. Số này có nhiều chữ số hơn $x$ và nhiều chữ số hơn $y$, nên ta viết $x$ và $y$ với $|w|$ chữ số, có các chữ số 0 ở đầu. Gọi $z$ là số do $j$ chữ số đầu của $w$ tạo thành. Khi đó $u = \mathrm{sh}(w, z)$ có $|w| - j$ chữ số, và $X = \mathrm{sh}(x, u)$ là phần mà ta đã đọc của $x$ sau $j$ bước. Chữ số cuối của $X$ là chữ số mới. Vậy phép đệ quy là
$$ a(0) = 0, \qquad a(z) = 2 \cdot a(z') + \bigl( \mathrm{sh}(x, u) \bmod 2 \bigr) + \bigl( \mathrm{sh}(y, u) \bmod 2 \bigr) , \qquad u = \mathrm{sh}(w, z) . $$
Các số $x$, $y$ và $w$ là các đối số khác của $a$. Để cộng một chữ số $i$ vào $v$, lấy $c(i, v, S(v))$. Cận là $w$, vì $x + y < 2^{(|x| + 1) \cdot (|y| + 1)} = w$. Khi đó $x + y = a(w)$.
:::

Phép nhân là @exr:barm-multiplication. @sec:barm-computing chạy các định nghĩa như vậy với một bộ đếm.

## Định lý Cobham

::: theorem thm:barm-cobham (Cobham) {lean="none: chứng minh đi qua các máy của F5"}
Các hàm trong $\mathcal{C}$ chính là các hàm tính được trong thời gian đa thức: $\mathcal{C} = \mathsf{FP}$.
:::

Chứng minh có hai nửa. Một máy có thể thực hiện mỗi định nghĩa, nếu ta theo dõi các độ dài. Và $\mathcal{C}$ có thể mô phỏng mỗi máy: một cấu hình trở thành một số, và một phép đệ quy lặp lại bước của máy.

::: proof
*Từ định nghĩa đến máy.* Ta chứng minh bằng quy nạp theo định nghĩa của $f$ trong $\mathcal{C}$. Mỗi hàm cơ sở đều thuộc $\mathsf{FP}$. Với $x \mathbin{\#} y$, máy viết một chữ số 1, rồi ứng với mỗi chữ số của $x$, máy viết thêm các chữ số 0, nhiều bằng số chữ số của $y$.

Cho $f(\vec{x}) = h(g_1(\vec{x}), \dots, g_m(\vec{x}))$. Máy tính các giá trị $g_i(\vec{x})$ trên các băng riêng, rồi chạy máy của $h$ trên các giá trị ấy. Một máy viết nhiều nhất một ký hiệu trong mỗi bước, nên độ dài của các giá trị này không vượt quá một đa thức theo độ dài của $\vec{x}$. Một đa thức của một đa thức là một đa thức, nên $f$ thuộc $\mathsf{FP}$.

Cho $f$ được tạo ra từ $g$, $h$, $k$ bằng đệ quy bị chặn theo ký hiệu. Máy tính $v = g(\vec{x})$. Với $j = 1, \dots, |z|$, gọi $z_j$ là số do $j$ chữ số đầu của $z$ tạo thành. Trong vòng $j$, máy tính $h(\vec{x}, z_j, v)$ và $k(\vec{x}, z_j)$, và số nhỏ hơn là giá trị mới của $v$. Sau $|z|$ vòng, $v$ là $f(\vec{x}, z)$. Một vòng dài bao lâu? Số $v$ luôn không vượt quá một giá trị của $g$ hoặc của $k$ tại các đối số không dài hơn $\vec{x}, z$. Vậy có một đa thức chung theo độ dài của $\vec{x}, z$ chặn $|v|$ trong mọi vòng. Do đó thời gian của mỗi vòng cũng bị chặn bởi một đa thức, và $f$ thuộc $\mathsf{FP}$.

*Từ máy đến định nghĩa.* Cho một máy một băng tính $f$ trong thời gian đa thức. Chọn $d = 2^e$ sao cho máy có nhiều nhất $d$ trạng thái và nhiều nhất $d$ ký hiệu băng. Các ký hiệu là các số nhỏ hơn $d$, trong đó ký hiệu trống là 0. Như trong Mục 2.5 của F5, băng là một cặp số. Các chữ số của $R$ trong cơ số $d$ là các ký hiệu từ đầu đọc trở sang phải, và ký hiệu dưới đầu đọc là chữ số cuối. Số $L$ chứa các ký hiệu ở bên trái đầu đọc, và ký hiệu gần đầu đọc nhất là chữ số cuối.

*(1) Bước của máy.* Giả sử máy đọc $a$ và viết $b$. Theo @eq:turm-move-numbers, cặp mới là
$$ \bigl( d L + b, \; \lfloor R / d \rfloor \bigr) \;\; \text{(sang phải)}, \qquad \bigl( \lfloor L / d \rfloor, \; d \cdot (d \lfloor R / d \rfloor + b) + (L \bmod d) \bigr) \;\; \text{(sang trái)}. $$
Để nhân hoặc chia cho $d$, ta áp dụng $2x$ hoặc $\lfloor x / 2 \rfloor$ đúng $e$ lần. Bằng $\lfloor x / 2 \rfloor$ và $x \bmod 2$, ta tìm được $e$ chữ số nhị phân cuối của một số, và nhờ đó tìm được $a$, trạng thái và $L \bmod d$. Với mỗi trường hợp trong hữu hạn trường hợp, bảng của máy cho một phép hợp, và $c$ chọn đúng trường hợp. Nếu máy đã dừng thì bước này không thay đổi gì.

*(2) Một số cho một cấu hình.* Một phép đệ quy có một giá trị, còn ta có ba số: $L$, $R$ và trạng thái $q$. Cho $w$ là một số với $L, R < 2^{|w|}$. Ta dùng $C = (L \cdot 2^{|w|} + R) \cdot d + q$. Để viết và đọc số này, ta cần thêm hai hàm trong $\mathcal{C}$. Hàm thứ nhất là $\mathrm{up}(x, w) = x \cdot 2^{|w|}$: bắt đầu với $x$ và nhân đôi trong mỗi bước, với cận $(2x + 1) \mathbin{\#} (2w + 1)$. Hàm thứ hai là $\mathrm{low}(x, w) = x \bmod 2^{|w|}$, với $\mathrm{low}(x, 0) = 0$. Trong bước từ $w'$ đến $w$, có thêm một chữ số của $x$ vào phía trước, là chữ số cuối của $\mathrm{sh}(x, w')$. Nếu chữ số ấy là 1, ta cộng thêm $2^{|w'|} = w' \mathbin{\#} 1$. Cận là $x$. Từ $\lfloor C / d \rfloor$, ta lấy được $R$ bằng $\mathrm{low}$ và lấy được $L$ bằng $\mathrm{sh}$. Vậy có một hàm trong $\mathcal{C}$ dẫn từ $C$ đến số của cấu hình tiếp theo.

*(3) Lần chạy.* Cho đầu vào có độ dài $n$ và cho $T$ là một cận của số bước. Đầu đọc đi đến nhiều nhất $T$ ô mới, nên $L$ và $R$ có nhiều nhất $n + T$ chữ số trong cơ số $d$, và nhiều nhất $e (n + T)$ chữ số nhị phân. Đây là một đa thức theo các độ dài của $\vec{x}$. Theo chứng minh của @prop:barm-growth, có một hạng thức $w(\vec{x})$ với $|w(\vec{x})| \ge e (n + T)$, và hạng thức này được dựng từ các $x_i$ chỉ bằng $0$, $S$, phép nhân đôi và $\#$. Ta lấy số $w$ này cho mã, và cũng dùng nó làm đồng hồ: $\mathrm{run}(0)$ là cấu hình đầu $C_0$, và $\mathrm{run}(z)$ là cấu hình ngay sau $\mathrm{run}(z')$. Với $z = w$, đó là $|w| \ge T$ bước, và sau khi máy dừng thì không có gì thay đổi. Vậy $\mathrm{run}(w)$ là cấu hình cuối. Mọi $C$ đều nhỏ hơn $d \cdot 2^{2 |w|} = d \cdot (w \mathbin{\#} \bar{3})$, và đây là cận.

*(4) Đầu vào.* Lúc đầu, $L = 0$ và $R$ chứa đầu vào. Chữ số đầu của $x_1$ nằm dưới đầu đọc, nên nó phải là chữ số cuối của $R$. Gọi $\sigma_0$ và $\sigma_1$ là các số của ký hiệu 0 và ký hiệu 1. Hàm
$$ \mathrm{in}(x, r, 0) = r , \qquad \mathrm{in}(x, r, z) = d \cdot \mathrm{in}(x, r, z') + \sigma_i , \quad i = \mathrm{sh}(x, z') \bmod 2 $$
đặt các chữ số của $x$ vào trước từ $r$, từng chữ số một, bắt đầu từ chữ số cuối của $x$. Khi $z = x$ thì mọi chữ số đã được đặt xong. Ta bắt đầu với $r = 0$, dùng hàm này cho $x_k$, đặt một dấu phẩy vào trước kết quả, tiếp tục với $x_{k - 1}$, và cứ thế tiếp tục. Một hạng thức như trong (3) là một cận.

*(5) Đầu ra.* Ở cuối, các chữ số của $R$ trong cơ số $d$ là các ký hiệu của kết quả $y$, trong đó chữ số đầu của $y$ nằm cuối cùng. Gọi $\mathrm{rest}(z)$ là $R$ bỏ đi $|z|$ chữ số cuối trong cơ số $d$, được định nghĩa bằng một phép đệ quy giống như $\mathrm{sh}$. Khi đó ta đọc $y$ kể từ chữ số đầu của nó:
$$ \mathrm{out}(0) = 0 , \qquad \mathrm{out}(z) = \begin{cases} 2v & \text{nếu ký hiệu cuối của } \mathrm{rest}(z') \text{ là } \sigma_0 , \\ 2v + 1 & \text{nếu ký hiệu ấy là } \sigma_1 , \\ v & \text{trong mọi trường hợp khác,} \end{cases} \qquad v = \mathrm{out}(z') . $$
Nếu $y$ có $m \ge 1$ chữ số thì mọi giá trị đều nhỏ hơn $2^m$, và $R \ge d^{m - 1} \ge 2^{m - 1}$. Vậy $2R$ là một cận. Vì $|w| \ge m$ nên giá trị $\mathrm{out}(w)$ là $y = f(\vec{x})$. Vậy $f$ thuộc $\mathcal{C}$.
:::

Một định nghĩa trong $\mathcal{C}$ không nhắc đến đa thức nào và cũng không nhắc đến số bước nào. Đa thức được giấu trong ký hiệu $\#$, hàm cơ sở duy nhất làm cho một số dài thêm hơn một chữ số.

## Ba công cụ

Ta sẽ thường dùng các tính chất sau của $\mathsf{FP}$.

::: corollary cor:barm-tools (Cận, phép thử và phép tìm kiếm ngắn) {lean="none: suy ra từ định lý Cobham, mà ở đây chưa có chứng minh bằng Lean"}
Cho $f$, $g$ và $s$ thuộc $\mathsf{FP}$.

1. Có một hạng thức $b(\vec{x})$ với các ký hiệu $0, S, +, \cdot, \#$ sao cho $f(\vec{x}) \le b(\vec{x})$ với mọi $\vec{x}$.
2. Cho $B(\vec{x})$ là một tổ hợp của các đẳng thức và bất đẳng thức $f(\vec{x}) = g(\vec{x})$ và $f(\vec{x}) \le g(\vec{x})$ bằng $\neg$, $\wedge$ và $\vee$. Khi đó hàm bằng 1 nếu $B(\vec{x})$ đúng và bằng 0 nếu $B(\vec{x})$ sai là một hàm thuộc $\mathsf{FP}$.
3. Nếu $B(\vec{x}, u)$ có dạng như trong phần 2 thì hàm cho số $u \le |s(\vec{x})|$ nhỏ nhất với $B(\vec{x}, u)$, và cho 0 nếu không có số $u$ nào như vậy, thuộc $\mathsf{FP}$.
:::

::: proof
Độ dài của $f(\vec{x})$ không vượt quá một đa thức theo các độ dài của $\vec{x}$, và phần 1 suy ra từ @prop:barm-growth. Với phần 2, một máy tính các giá trị và so sánh chúng. Với phần 3, máy lần lượt thử $u = 0, 1, 2, \dots$. Có nhiều nhất $|s(\vec{x})| + 1$ phép thử, và mỗi phép thử mất thời gian đa thức.
:::

Trong phần 3, điều quan trọng là phép tìm kiếm kết thúc tại một *độ dài*. Một phép tìm kiếm đến chính $s(\vec{x})$ có thể mất $2^n$ phép thử.

::: check chk:barm-cobham

1. Tính $6 + 7$ bằng phép đệ quy của @ex:barm-addition, không viết các chữ số 0 ở đầu.
2. Đặt $f(0) = 1$ và $f(z) = f(z') + f(z')$. Số $f(z)$ dài bao nhiêu? Nêu một cận có dùng $\#$.
3. Trong chứng minh, nếu không có cận $k$ thì nửa đầu sẽ hỏng ở chỗ nào?
:::
