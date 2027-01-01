---
title: Các số của Bombelli
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/06-rena-bombelli.md
source_hash: "57d0a36d"
translator: agent
reviewed_by: ""
---

Rafael Bombelli in cuốn Algebra của ông ở Bologna năm 1572. Một đoạn của cuốn sách nói về một loại căn mới. Ông viết: “Ho trouato un'altra sorte di R.c. legate molto differenti dall'altre” [@bombelli1572, p. 169]. Tôi đã tìm ra một loại căn bậc ba ghép khác, rất khác với các loại kia. Cùng câu đó nói chúng đến từ đâu. Chúng xuất hiện trong chương về lập phương bằng các vật và một số, khi lập phương của một phần ba số các vật lớn hơn bình phương của một nửa số. Đây là chương XII của Cardano với $(p/3)^3 > (q/2)^2$, trường hợp của @sec:rena-imaginary.

## Cộng của trừ và trừ của trừ

Bombelli cần một tên gọi cho căn bậc hai của một số âm đứng trong một căn như vậy. Ông đặt tên cho nó theo dấu của nó: “però lo chiamarò più di meno, quando egli si douerà aggiongere” [@bombelli1572, p. 169]. Và “quando si douerà cauare, lo chiamerò men di meno”. Vậy tôi sẽ gọi nó là cộng của trừ khi nó phải được cộng vào, và trừ của trừ khi nó phải được lấy đi. Theo cách nói hiện đại, “più di meno” là $+i$ và “men di meno” là $-i$, như các thừa số của một căn bậc hai, chẳng hạn $\sqrt{121}$.

Ông thừa nhận một mối nghi ngờ. Ý tưởng này “parerà à molti più tosto sofistica, che reale, e tale opinione hò tenuto anch'io, fin che hò trouato la sua dimostratione in linee” [@bombelli1572, p. 169]. Với nhiều người, nó sẽ có vẻ ngụy biện hơn là có thật, và chính tôi cũng đã giữ quan điểm này, cho tới khi tôi tìm ra chứng minh của nó bằng các đường.

Sau đó là các quy tắc nhân, mỗi quy tắc một dòng. Chúng chạy từ “Più uia più di meno, fà più di meno.” tới “Meno di meno uia men di meno fà meno.” [@bombelli1572, p. 169]. Quy tắc đầu nói rằng cộng nhân với cộng của trừ thành cộng của trừ, vậy $(+1)(+i) = +i$. Quy tắc cuối nói rằng trừ của trừ nhân với trừ của trừ thành trừ, vậy $(-i)(-i) = -1$. Hai quy tắc mà chúng tôi trích xác định quy luật: $i$ tuân theo các quy tắc về dấu, với $i \cdot i = -1$.

## Phương trình bậc ba của Bombelli

Về sau cuốn sách áp dụng các căn mới cho $x^3 = 15x + 4$. Bombelli bắt đầu: “Agguaglisi 1 $\overset{3}{\smile}$ à 15 $\overset{1}{\smile}$ p.4” [@bombelli1572, p. 293]. Ký hiệu $\overset{3}{\smile}$ của ông là lập phương của ẩn và $\overset{1}{\smile}$ là ẩn, nên câu này nói: cho một lập phương bằng 15 vật cộng 4. Ông lấy một phần ba số các vật, là 5, và nâng nó lên lập phương thành 125. Bình phương của một nửa số là 4, và $4 - 125 = -121$. Quy tắc cho
$$ x = \sqrt[3]{2 + \sqrt{-121}} + \sqrt[3]{2 - \sqrt{-121}} . $$ {#eq:rena-bombelli}
Đây là @eq:cx-cardano của S23 với $p = 15$ và $q = 4$. Bombelli tìm ra hai căn bậc ba “2.p. di m.1. & 2.m.di m.1, che gionti insieme fanno 4, e 4. è la ualuta del Tanto” [@bombelli1572, p. 293]. Chúng là 2 cộng của trừ 1 và 2 trừ của trừ 1, cộng lại với nhau thành 4, và 4 là giá trị của vật. Ông viết “Et benche à molti parerà questa cosa strauagante”, và dù điều này sẽ có vẻ kỳ quặc với nhiều người, chính ông cũng đã từng giữ quan điểm đó. Ở trang sau ông nói “tanto cercai, che trouai la dimostratione” [@bombelli1572, p. 294]: tôi đã tìm lâu đến mức tôi tìm ra chứng minh.

Bằng các ký hiệu hiện đại, khẳng định của ông là $(2 + i)^3 = 2 + 11i$, với $\sqrt{-121} = 11i$. Lập phương của $a + bi$ có hai phần, và chương trình tính chúng bằng các số nguyên.

```go file=examples/F12/cubic/cubic.go region=bombelli
re = a*a*a - 3*a*b*b // the real part: a^3 - 3ab^2
im = 3*a*a*b - b*b*b // the part with i: 3a^2 b - b^3
return re, im
```

Với $a = 2$ và $b = 1$, chương trình trả về $8 - 6 = 2$ và $12 - 1 = 11$. Với $b = -1$, nó trả về 2 và $-11$. Vậy hai căn bậc ba trong @eq:rena-bombelli có thể là $2 + i$ và $2 - i$, và tổng của chúng là 4. Các phần chứa $i$ triệt tiêu nhau, như các tích chéo đã triệt tiêu nhau trong chương XXXVII.

## Hai nghiệm còn lại

Đáp số của Bombelli cho một nghiệm. Mỗi căn bậc ba trong @eq:rena-bombelli có ba giá trị, nên có thể có chín tổng. Quy tắc cần hai căn bậc ba $u$ và $v$ thỏa mãn $uv = p/3 = 5$, như trong @thm:rena-cardano. Vì $(2 + i)(2 - i) = 5$, cặp $2 \pm i$ là đúng. Các cặp khác đến từ căn bậc ba của đơn vị $\omega = (-1 + i\sqrt 3)/2$, với $\omega^3 = 1$ và $\omega^2 = \bar\omega$. Đó là $u = \omega(2 + i)$ với $v = \omega^2(2 - i)$, và $u = \omega^2(2 + i)$ với $v = \omega(2 - i)$. Trong cả hai cặp, $v = \bar u$, nên $u + v = 2\operatorname{Re} u$. Bây giờ $\omega(2 + i) = -1 - \frac{\sqrt 3}{2} + \bigl(\sqrt 3 - \frac12\bigr) i$, nên nghiệm thứ hai là $-2 - \sqrt 3 = -3.7320508076$. Theo cùng cách đó, nghiệm thứ ba là $-2 + \sqrt 3 = -0.2679491924$. A5 giải ví dụ này trong @ex:kumm-bombelli, và @pit:kumm-pair-roots cho thấy một cặp sai. S23 gặp nó trong @ex:cx-bombelli.

Cả ba nghiệm đều thực, và hai trong số đó là vô tỉ. Thế nhưng mỗi nghiệm chỉ đi ra từ quy tắc qua các số không thực $2 \pm 11i$. Các quy tắc của Bombelli biến con đường đó thành một phép tính. Chúng không cho một phương pháp để tìm căn bậc ba $2 + i$. Ở đây căn đó có các phần là số nguyên, và một cuộc tìm kiếm ngắn sẽ tìm ra nó.

*Phát biểu lại mất đi những gì.* Với Bombelli, “più di meno” là một dấu gắn vào một căn. Một chứng minh của một quy tắc về nó là một chứng minh “in linee”, bằng các đường. Số $i$ hiện đại là một phần tử của một trường, $\mathbb{C}$, và các quy tắc của nó đến từ cách dựng trường đó. Ông thử các căn mới trên một phương trình bậc ba mà ông có thể kiểm tra đáp số, và ông không hỏi liệu chúng có tạo thành một hệ thống số hay không.

::: check chk:rena-bombelli

1. Tính $(2 - i)^3$ bằng quy tắc của đoạn mã.
2. Viết quy tắc “Meno di meno uia men di meno fà meno” của Bombelli thành một tích với $i$.
3. Vì sao tổng $(2 + i) + \omega(2 - i)$ không phải là một nghiệm của $x^3 = 15x + 4$?
:::
