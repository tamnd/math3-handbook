---
title: "Trước và sau"
source: content/S5-fractions/11-fraction-stories/04-before-and-after.md
source_hash: "b2f9aa57"
translator: agent
reviewed_by: ""
---

Trong một số bài toán, một lượng thay đổi. Một người tiêu, cho hoặc dùng một phần, rồi một phần của số còn lại. Ta vẽ lượng trước khi thay đổi, rồi ta chia thanh một lần nữa.

## Một phần của phần còn lại

Kim có 48 con tem. Kim cho Ben $\frac{1}{3}$ số tem đó. Sau đó Kim cho Lan $\frac{1}{4}$ phần còn lại. Bây giờ Kim có bao nhiêu con tem?

Trước hết, vẽ một thanh gồm 3 đơn vị cho 48 con tem, và tô màu 1 đơn vị cho Ben. Phần còn lại là 2 đơn vị. Bây giờ ta phải chia phần còn lại thành 4 phần bằng nhau. Hai đơn vị không chia đẹp thành 4 phần, nên ta chia mỗi đơn vị của thanh thành 2. Bây giờ thanh có 6 đơn vị nhỏ, và phần còn lại là 4 đơn vị nhỏ. Hãy nhìn @fig:fst-before-after.

::: figure fig:fst-before-after {fig=s5-story-before-after width=0.9}
Ở trên: 48 con tem của Kim là 3 đơn vị, với 1 đơn vị cho Ben. Ở dưới: cùng thanh đó với 6 đơn vị. Lan nhận 1 trong 4 đơn vị của phần còn lại, và còn lại 3 đơn vị.
:::

6 đơn vị nhỏ là 48 con tem, nên 1 đơn vị nhỏ là 8 con tem. Ben nhận 2 đơn vị nhỏ, Lan nhận 1 đơn vị nhỏ, và còn lại 3 đơn vị nhỏ. Bây giờ Kim có $3 \times 8 = 24$ con tem.

Kiểm tra: $\frac{1}{3}$ của 48 là 16 cho Ben, và phần còn lại là 32. $\frac{1}{4}$ của 32 là 8 cho Lan, và $32 - 8 = 24$. Bây giờ Kim có 24 con tem.

Lan nhận $\frac{1}{4}$ phần còn lại, nhưng chỉ nhận $\frac{1}{6}$ số tem. Một phần của phần còn lại là một phần của một phần, như ở Chương 9.

::: proposition prop:fst-part-of-rest (Một phần của phần còn lại)
Lấy $\frac{a}{b}$ của một cái nguyên. Phần còn lại là $1 - \frac{a}{b}$ của cái nguyên. Khi đó $\frac{c}{d}$ của phần còn lại là $\frac{c}{d} \times \left(1 - \frac{a}{b}\right)$ của cái nguyên.
:::

::: proof (Vì sao lại như vậy)
Phần còn lại là $1 - \frac{a}{b}$ của cái nguyên. Phần thứ hai là $\frac{c}{d}$ của phần còn lại, nên nó là $\frac{c}{d}$ của $1 - \frac{a}{b}$ của cái nguyên. Phân số của một phân số là một tích (Chương 9). Với các con tem của Kim, $\frac{1}{4} \times \left(1 - \frac{1}{3}\right) = \frac{1}{4} \times \frac{2}{3} = \frac{2}{12} = \frac{1}{6}$, như thanh trong @fig:fst-before-after cho thấy.
:::

::: pitfall pit:fst-rest-not-whole (Phần còn lại không phải là cái nguyên)
"$\frac{1}{4}$ phần còn lại“ không phải là ”$\frac{1}{4}$ số tem". Nếu bạn tìm $\frac{1}{4}$ của 48, bạn được 12, và kết quả đó sai. Phần của Lan là một phần của 32 con tem còn lại, không phải một phần của 48 con tem.
:::

## Tính ngược từ cuối

Ben đọc $\frac{2}{5}$ một cuốn sách vào thứ Hai. Vào thứ Ba, Ben đọc $\frac{1}{3}$ phần còn lại. Khi đó còn lại 40 trang. Cuốn sách có bao nhiêu trang?

Vẽ một thanh gồm 5 đơn vị cho cuốn sách, và tô màu 2 đơn vị cho thứ Hai. Phần còn lại là 3 đơn vị, nên $\frac{1}{3}$ phần còn lại là 1 đơn vị. Gạch chéo đơn vị đó cho thứ Ba. Còn lại hai đơn vị, và đó là 40 trang. Hãy nhìn @fig:fst-reverse.

::: figure fig:fst-reverse {fig=s5-story-reverse width=0.9}
Cuốn sách của Ben là 5 đơn vị: 2 đơn vị vào thứ Hai (tô màu), 1 đơn vị vào thứ Ba (gạch chéo) và 2 đơn vị còn lại, là 40 trang.
:::

Hai đơn vị là 40 trang, nên 1 đơn vị là 20 trang. Cuốn sách có $5 \times 20 = 100$ trang. Kiểm tra: vào thứ Hai Ben đọc 40 trang, và còn lại 60 trang. Vào thứ Ba Ben đọc $\frac{1}{3}$ của 60, tức là 20 trang. Khi đó còn lại $60 - 20 = 40$ trang. Cuốn sách có 100 trang.

::: example ex:fst-water (Một bể nước)
Một bể đầy nước. Ngày thứ nhất, người ta dùng $\frac{1}{2}$ lượng nước. Ngày thứ hai, người ta dùng $\frac{1}{2}$ phần còn lại. Khi đó còn lại 15 l. Bể đầy chứa được bao nhiêu nước?

Vẽ một thanh gồm 2 đơn vị, và dùng 1 đơn vị vào ngày thứ nhất. Chia mỗi đơn vị thành 2, nên thanh có 4 đơn vị nhỏ. Ngày thứ hai, người ta dùng 1 trong 2 đơn vị nhỏ của phần còn lại. Còn lại một đơn vị nhỏ, và đó là 15 l. Bể đầy chứa được $4 \times 15 = 60$ l. Kiểm tra: 60, rồi 30, rồi 15.
:::

::: check chk:fst-before-after
1. Lan có 30 nhãn dán. Lan cho Kim $\frac{1}{5}$ số nhãn dán đó, rồi cho Ben $\frac{1}{2}$ phần còn lại. Bây giờ Lan có bao nhiêu nhãn dán?
2. Kim tiêu $\frac{1}{4}$ số đồng xu của mình để mua một cuốn sách và $\frac{1}{3}$ phần còn lại để mua một cái bút. Kim còn lại 18 đồng xu. Lúc đầu Kim có bao nhiêu đồng xu?
3. Ở câu 2, Kim đã tiêu bao nhiêu phần số đồng xu của mình để mua cái bút?
:::
