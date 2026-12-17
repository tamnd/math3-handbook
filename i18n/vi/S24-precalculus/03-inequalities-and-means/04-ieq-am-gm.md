---
title: "Bất đẳng thức giữa các trung bình"
source: content/S24-precalculus/03-inequalities-and-means/04-ieq-am-gm.md
source_hash: "ddea8c2b"
translator: agent
reviewed_by: ""
---

Hai số có hai giá trị trung bình tự nhiên. Trung bình $\frac{a + b}{2}$, còn gọi là trung bình cộng, là số cho cùng một tổng khi nó thay thế cả hai số: $\frac{a + b}{2} + \frac{a + b}{2} = a + b$. [[geometric-mean|Trung bình nhân]] $\sqrt{ab}$ cho cùng một tích: $\sqrt{ab} \cdot \sqrt{ab} = ab$. Với 4 và 9, trung bình cộng là 6.5 và trung bình nhân là 6. S15 đã chứng minh trong @prop:mm-mean rằng trung bình cộng không bao giờ là số nhỏ hơn. Mục này đặt tên cho sự kiện đó, đưa ra hai hình vẽ, và một phiên bản cho nhiều số hơn.

## Hai số

::: theorem thm:ieq-mean (Bất đẳng thức giữa các trung bình cho hai số)
Cho $a \ge 0$ và $b \ge 0$. Khi đó
$$ \sqrt{ab} \le \frac{a + b}{2}, $$
và dấu bằng xảy ra đúng khi $a = b$.
:::

::: proof
Hiệu của hai vế là một bình phương:
$$ \frac{a + b}{2} - \sqrt{ab} = \frac{a - 2\sqrt{a}\sqrt{b} + b}{2} = \frac{\left(\sqrt{a} - \sqrt{b}\right)^2}{2} \ge 0. $$
Nó bằng 0 đúng khi $\sqrt{a} = \sqrt{b}$, tức là khi $a = b$.
:::

Ta gọi đây là **bất đẳng thức giữa trung bình cộng và trung bình nhân**, hay gọn hơn là bất đẳng thức giữa các trung bình. Nhiều sách gọi nó là bất đẳng thức AM-GM, theo tên tiếng Anh của trung bình cộng (arithmetic mean) và trung bình nhân (geometric mean). Hai dạng khác thường tiện dụng hơn. Nhân với 2: $a + b \ge 2\sqrt{ab}$. Hoặc bình phương hai vế và nhân với 4: $(a + b)^2 \ge 4ab$, đúng với mọi số thực $a$ và $b$, vì $(a + b)^2 - 4ab = (a - b)^2$.

## Hai hình vẽ

Người Hy Lạp đã nhìn thấy bất đẳng thức giữa các trung bình trong một đường tròn. Vẽ một đoạn thẳng $AB$ có độ dài $a + b$, và đánh dấu điểm $P$ trên đó với $AP = a$ và $PB = b$. Vẽ nửa đường tròn đường kính $AB$, và đường vuông góc với $AB$ tại $P$, cắt nửa đường tròn tại $C$. @fig:ieq-semicircle minh họa hình vẽ này.

::: figure fig:ieq-semicircle {fig=s24-ieq-semicircle width=0.8}
Một nửa đường tròn trên đường kính $AB$ có độ dài $a + b$, ở đây với $a = 4$ và $b = 1$. Đường vuông góc tại $P$ có độ cao $PC = \sqrt{ab} = 2$, và bán kính có độ dài $\frac{a + b}{2} = 2.5$. Một nửa dây cung không bao giờ dài hơn bán kính.
:::

::: proposition prop:ieq-semicircle (Độ cao trong nửa đường tròn)
Trong nửa đường tròn ở @fig:ieq-semicircle, độ cao $PC$ bằng $\sqrt{ab}$.
:::

::: proof
Góc $ACB$ là góc vuông, vì nó là góc nội tiếp chắn nửa đường tròn. Trong tam giác vuông $ACB$, đoạn $CP$ là đường cao ứng với cạnh huyền, nên các tam giác $APC$ và $CPB$ đồng dạng. Cả hai đều có góc vuông tại $P$, và góc $PAC$ bằng góc $PCB$, vì mỗi góc bằng $90^\circ$ trừ góc $PCA$. Vậy $\frac{AP}{PC} = \frac{PC}{PB}$, tức là $PC^2 = ab$.
:::

Bán kính của nửa đường tròn là $\frac{a + b}{2}$. Độ cao $PC$ là một nửa dây cung, nên nó không vượt quá bán kính, và nó bằng bán kính chỉ khi $P$ là tâm, tức là khi $a = b$. Đây chính là bất đẳng thức giữa các trung bình, đọc ra từ một đường tròn.

Hình vẽ thứ hai dùng diện tích. Xếp bốn hình chữ nhật có các cạnh $a$ và $b$ quanh một hình vuông, như trong @fig:ieq-four-rectangles. Chúng vừa khít trong một hình vuông cạnh $a + b$ và chừa lại một lỗ trống cạnh $a - b$ (khi $a \ge b$). Vậy
$$ (a + b)^2 = 4ab + (a - b)^2 \ge 4ab, $$
với dấu bằng đúng khi lỗ trống biến mất, tức là khi $a = b$.

::: figure fig:ieq-four-rectangles {fig=s24-ieq-four-rectangles width=0.45}
Bốn hình chữ nhật $a$ nhân $b$ quanh một lỗ vuông cạnh $a - b$, bên trong một hình vuông cạnh $a + b$. Các diện tích cho $(a + b)^2 = 4ab + (a - b)^2$.
:::

## Ba và bốn số

Trung bình cộng và trung bình nhân của $n$ số là
$$ \frac{a_1 + a_2 + \cdots + a_n}{n} \qquad \text{và} \qquad \sqrt[n]{a_1 a_2 \cdots a_n}. $$
Bất đẳng thức giữa các trung bình đúng với số số hạng bất kỳ. Ta chứng minh nó cho bốn số rồi cho ba số. Mẹo cho ba số, do Cauchy đưa ra, dùng được cho mọi $n$.

::: proposition prop:ieq-mean-four (Bốn số)
Cho $a$, $b$, $c$ và $d$ là các số không âm. Khi đó
$$ \sqrt[4]{abcd} \le \frac{a + b + c + d}{4}, $$
với dấu bằng đúng khi $a = b = c = d$.
:::

::: proof
Dùng @thm:ieq-mean ba lần: cho $a$ và $b$, cho $c$ và $d$, rồi cho hai trung bình cộng.
$$ \frac{a + b + c + d}{4} = \frac{1}{2}\left(\frac{a + b}{2} + \frac{c + d}{2}\right) \ge \frac{1}{2}\left(\sqrt{ab} + \sqrt{cd}\right) \ge \sqrt{\sqrt{ab}\sqrt{cd}} = \sqrt[4]{abcd}. $$
Dấu bằng ở bước cuối cần $\sqrt{ab} = \sqrt{cd}$, và dấu bằng ở bước đầu cần $a = b$ và $c = d$. Gộp lại, các điều kiện này cho $a = b = c = d$.
:::

::: theorem thm:ieq-mean-three (Bất đẳng thức giữa các trung bình cho ba số)
Cho $a$, $b$ và $c$ là các số không âm. Khi đó
$$ \sqrt[3]{abc} \le \frac{a + b + c}{3}, $$
với dấu bằng đúng khi $a = b = c$.
:::

::: proof
Đặt $m = \frac{a + b + c}{3}$. Nếu $m = 0$ thì $a = b = c = 0$, và cả hai vế đều bằng 0. Cho $m > 0$. Áp dụng @prop:ieq-mean-four cho bốn số $a$, $b$, $c$ và $m$. Trung bình cộng của chúng là
$$ \frac{a + b + c + m}{4} = \frac{3m + m}{4} = m, $$
nên $\sqrt[4]{abcm} \le m$. Nâng hai vế lên lũy thừa bậc bốn: $abcm \le m^4$. Chia cho $m > 0$: $abc \le m^3$, rồi lấy căn bậc ba. Dấu bằng xảy ra đúng khi $a = b = c = m$, tức là khi $a = b = c$.
:::

Cũng hai bước đó chứng minh bất đẳng thức giữa các trung bình cho mọi số $n$ số hạng. Bước thứ nhất chứng minh nó cho $n = 2, 4, 8, 16, \ldots$ bằng cách chia đôi. Bước thứ hai chứng minh nó cho các số ở giữa bằng cách thêm các bản sao của trung bình cộng, như trong chứng minh của @thm:ieq-mean-three. @exr:ieq-cauchy-five yêu cầu xét trường hợp $n = 5$.

::: example ex:ieq-cube (Một chiếc hộp và một hình lập phương)
Một chiếc hộp có các cạnh $a$, $b$ và $c$, và tổng ba cạnh là 30 cm. Theo @thm:ieq-mean-three, thể tích $abc$ không vượt quá $\left(\frac{30}{3}\right)^3 = 1000$ cm$^3$, và chỉ hình lập phương cạnh 10 đạt được giá trị đó.
:::

## Một chuỗi bốn trung bình

Ngoài trung bình cộng và trung bình nhân, còn hai trung bình nữa của các số dương $a$ và $b$ xuất hiện trong thực tế. Trung bình điều hòa $\frac{2ab}{a + b}$ là trung bình đúng cho các tốc độ, như ví dụ tiếp theo cho thấy. Trung bình bậc hai $\sqrt{\frac{a^2 + b^2}{2}}$ là trung bình dành cho các bình phương.

::: proposition prop:ieq-four-means (Bốn trung bình)
Với các số dương $a$ và $b$,
$$ \frac{2ab}{a + b} \le \sqrt{ab} \le \frac{a + b}{2} \le \sqrt{\frac{a^2 + b^2}{2}}, $$
với dấu bằng ở mỗi chỗ đúng khi $a = b$.
:::

::: proof
Bất đẳng thức ở giữa là @thm:ieq-mean. Với bất đẳng thức bên trái, nhân bất đẳng thức ở giữa với $\frac{2\sqrt{ab}}{a + b} > 0$: $\frac{2ab}{a + b} \le \sqrt{ab}$. Với bất đẳng thức bên phải, cả hai vế đều dương, nên theo @prop:ieq-squares ta so sánh bình phương:
$$ \frac{a^2 + b^2}{2} - \frac{(a + b)^2}{4} = \frac{2a^2 + 2b^2 - a^2 - 2ab - b^2}{4} = \frac{(a - b)^2}{4} \ge 0. $$
Mỗi hiệu bằng 0 đúng khi $a = b$.
:::

::: example ex:ieq-round-trip (Tốc độ trung bình của một chuyến đi khứ hồi)
Một ô tô chạy 120 km đến một thị trấn với tốc độ 60 km/h và quay về với tốc độ 40 km/h. Chiều đi mất 2 giờ, và chiều về mất 3 giờ. Vậy 240 km mất 5 giờ, và tốc độ trung bình là 48 km/h, không phải 50. Tổng quát, với các tốc độ $u$ và $v$ trên quãng đường $s$ mỗi chiều, tốc độ trung bình là
$$ \frac{2s}{\frac{s}{u} + \frac{s}{v}} = \frac{2uv}{u + v}, $$
tức là trung bình điều hòa. Theo @prop:ieq-four-means nó nhỏ hơn $\frac{u + v}{2}$ trừ khi $u = v$. Phần chậm của chuyến đi kéo dài hơn, nên nó được tính nhiều hơn.
:::

::: pitfall pit:ieq-mean-negative (Chỉ dùng cho các số không âm)
Bất đẳng thức giữa các trung bình cần các số không âm. Với $a = b = -1$, trung bình nhân $\sqrt{1} = 1$ lớn hơn trung bình cộng $-1$. Tương tự, $x + \frac{1}{x} \ge 2$ đúng với $x > 0$, nhưng sai tại $x = -1$, nơi tổng bằng $-2$. Hãy kiểm tra dấu trước khi dùng bất đẳng thức.
:::

::: check chk:ieq-am-gm
1. Tìm trung bình cộng và trung bình nhân của 2 và 18, và của 3, 9 và 27.
2. Chứng minh rằng $a^2 + b^2 \ge 2ab$ với mọi số thực $a$ và $b$.
3. Một người đi xe đạp lên dốc với tốc độ 10 km/h và xuống cùng con đường đó với tốc độ 30 km/h. Tốc độ trung bình của cô ấy là bao nhiêu?
4. Ba số không âm có tổng bằng 12. Giá trị lớn nhất có thể của tích của chúng là bao nhiêu?
:::
