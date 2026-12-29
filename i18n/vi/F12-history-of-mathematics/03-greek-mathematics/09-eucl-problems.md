---
title: Ba bài toán
source: content/F12-history-of-mathematics/03-greek-mathematics/09-eucl-problems.md
source_hash: "9cd13af5"
translator: agent
reviewed_by: ""
---

Ba bài toán của hình học Hy Lạp đến nay vẫn được biết đến bằng tên: gấp đôi một hình lập phương, chia ba một góc, và cầu phương một hình tròn. Bộ Elements chỉ dựng hình bằng các đường thẳng và các đường tròn của các Định đề 1 tới 3, và với những công cụ này ba bài toán không chịu khuất phục. Mục này trình bày một lời giải của bài toán thứ nhất bằng những đường cong khác, và một hình cong có thể cầu phương được.

## Gấp đôi hình lập phương

Nguồn chính của chúng ta về bài toán này là một bức thư nằm trong bài bình luận của Eutocius về Archimedes. Bức thư tự nhận là của Eratosthenes. Heath đánh giá rằng bức thư là giả mạo, nhưng nó dẫn một chứng minh và một bài thơ ngắn đúng là của Eratosthenes [@heath1921v1, pp. 244-245]. Bức thư kể hai câu chuyện. Trong câu chuyện thứ nhất, một nhà thơ đã cho vua Minos gấp đôi một ngôi mộ bằng cách gấp đôi mỗi cạnh của nó, điều này cho thể tích gấp tám lần. Trong câu chuyện thứ hai, một lời sấm truyền bảo người Delos gấp đôi một bàn thờ. Trong một dị bản mà Theon ở Smyrna dẫn từ Eratosthenes, Plato trả lời rằng thần muốn làm người Hy Lạp xấu hổ vì họ xao nhãng toán học (p. 246). Đây là những truyền thuyết. Heath nghĩ rằng dị bản của Eratosthenes có thể đúng, và ông không nghi ngờ gì rằng bài toán đã được nghiên cứu ở Học viện của Plato.

Bước toán học cổ hơn các truyền thuyết. Bức thư nói rằng Hippocrates ở Chios đã tìm ra một phép quy dẫn. Nếu có thể tìm được hai trung bình tỉ lệ giữa hai đường thẳng, đường lớn gấp đôi đường nhỏ, thì “hình lập phương sẽ được gấp đôi” (p. 245). Theo cách nói hiện đại, cho $a : x = x : y = y : 2a$. Khi đó $x^2 = ay$ và $y^2 = 2ax$, nên $x^4 = a^2 y^2 = 2a^3 x$ và $x^3 = 2a^3$. Hình lập phương trên $x$ có thể tích gấp đôi hình lập phương trên $a$.

Menaechmus, một học trò của Eudoxus, đã tìm ra hai trung bình tỉ lệ như giao điểm của hai đường cong (pp. 251-253). Eutocius thuật lại hai lời giải, một lời giải với hai parabol và một lời giải với một parabol và một đường hypebol. Các tên gọi “parabol” và “hypebol” có muộn hơn, từ Apollonius (p. 255). @fig:eucl-menaechmus cho thấy lời giải với hai parabol.

::: proposition prop:eucl-menaechmus (Hai parabol của Menaechmus) {lean="none: a short computation with the real cube root, and the chapter has no Lean file"}
Cho $a, b > 0$. Các đường cong $x^2 = ay$ và $y^2 = bx$ cắt nhau tại đúng một điểm với $x > 0$. Tại điểm này $x^3 = a^2 b$ và $a : x = x : y = y : b$. Nếu $b = 2a$ thì $x^3 = 2a^3$.
:::

::: proof
Cho $(x, y)$ nằm trên cả hai đường cong với $x > 0$. Khi đó $y = x^2/a$, nên $x^4/a^2 = bx$, và chia cho $x$ ta được $x^3 = a^2 b$. Theo @thm:reals-nth-root, có đúng một $x > 0$ với $x^3 = a^2 b$, và khi đó $y = x^2/a$ được xác định. Điểm này nằm trên cả hai đường cong, vì $y^2 = x \cdot x^3/a^2 = bx$. Từ $x^2 = ay$ ta được $a/x = x/y$, và từ $y^2 = bx$ ta được $x/y = y/b$. Với $b = 2a$, phương trình thứ nhất cho $x^3 = 2a^3$.
:::

::: figure fig:eucl-menaechmus {fig=f12-eucl-menaechmus width=0.6}
Các parabol $x^2 = y$ và $y^2 = 2x$, trường hợp $a = 1$, $b = 2$. Chúng cắt nhau tại gốc tọa độ và tại $P = (\sqrt[3]{2}, \sqrt[3]{4})$, ở đó $1 : \sqrt[3]{2} = \sqrt[3]{2} : \sqrt[3]{4} = \sqrt[3]{4} : 2$.
:::

Phát biểu lại coi các đường cong như được cho bởi các phương trình. Heath nhấn mạnh rằng Menaechmus phải phát hiện ra rằng có những đường cong với các tính chất này, và ông đã tìm ra chúng như các thiết diện của một hình nón (pp. 252-253). Giao điểm đến từ hình vẽ trong chứng minh của ông, còn chứng minh của chúng ta dùng căn bậc ba. Các Mục 6.5 và 6.6 của Chương 6 chuyển sang Khayyam, người đã giải các phương trình bậc ba bằng cách cho các đường cônic cắt nhau theo cùng cách này.

## Hình trăng khuyết của Hippocrates

Một *hình trăng khuyết* là một hình phẳng được giới hạn bởi hai cung tròn. Simplicius thuật lại cách Hippocrates cầu phương một số hình trăng khuyết, từ hai nguồn: Alexander ở Aphrodisias, khoảng năm 220 sau Công nguyên, và Eudemus. Heath dịch lời ông chọn giữa hai nguồn đó [@heath1908, vol. I, p. 29]:

> “Về Hippocrates ở Chios, ta phải chú ý nhiều hơn tới Eudemus, vì ông gần thời đó hơn, vì là một học trò của Aristotle.”

Hình trăng khuyết đơn giản nhất có trong cả hai lời kể. Alexander mô tả nó bằng một hình vuông trong một hình tròn, như trong @fig:eucl-lune [@heath1921v1, p. 185].

::: proposition prop:eucl-lune (Hình trăng khuyết trên cạnh của hình vuông) {lean="none: areas of curved figures in Euclid's sense, and the proof rests on Elements XII.2"}
Cho một đường tròn có tâm $O$ và bán kính $r$, và cho $A$, $B$ là các điểm trên nó với góc $AOB$ vuông. Vẽ nửa đường tròn trên $AB$ ở phía không chứa $O$. Hình trăng khuyết giữa nửa đường tròn này và cung $AB$ có diện tích $r^2/2$, bằng diện tích tam giác $AOB$.
:::

::: proof
Đặt $O = (0, 0)$, $A = (r, 0)$ và $B = (0, r)$. Nửa đường tròn có tâm $M = (r/2, r/2)$ và bán kính $r/\sqrt 2$. Một điểm $P = (r\cos t, r\sin t)$ của cung $AB$, với $0 \le t \le \pi/2$, có $|PM|^2 = r^2 (3/2 - \cos t - \sin t)$. Giá trị này không lớn hơn $r^2/2$ vì ở đó $\cos t + \sin t \ge 1$. Vậy cung nằm bên trong nửa hình tròn trên $AB$, và hình trăng khuyết là nửa hình tròn trừ đi hình viên phân nằm giữa dây cung $AB$ và cung.

Theo định lý Pythagore, $AB^2 = 2r^2$, và đường kính của hình tròn lớn là $2r$. Theo @thm:eucl-xii2, hình tròn trên $AB$ so với hình tròn lớn như $2r^2$ so với $4r^2$, nên nó bằng một nửa hình tròn lớn. Do đó nửa hình tròn trên $AB$ bằng một phần tư hình tròn lớn, tức là hình quạt $AOB$. Hình quạt là tam giác $AOB$ cộng với hình viên phân. Bớt hình viên phân khỏi nửa hình tròn và khỏi hình quạt. Từ nửa hình tròn còn lại hình trăng khuyết, và từ hình quạt còn lại tam giác, nên chúng có diện tích bằng nhau.
:::

::: figure fig:eucl-lune {fig=f12-eucl-lune width=0.5}
Hình trăng khuyết trên cạnh $AB$ của hình vuông nội tiếp trong một đường tròn có tâm $O$. Hình trăng khuyết tô màu và tam giác $AOB$ tô màu có diện tích bằng nhau.
:::

Lời kể của Alexander tiếp tục: các hình trăng khuyết trên các cạnh của một hình lục giác được dùng để cầu phương hình tròn. Như chính Alexander nói, lập luận này áp dụng cho hình lục giác điều mới chỉ được chứng minh cho hình vuông. Ông đánh giá rằng Hippocrates không thể mắc một lỗi như thế (pp. 185-186). Lời kể của Eudemus đi tới cùng hình trăng khuyết đó theo một cách khác. Hình viên phân trên cạnh dài của một tam giác vuông cân bằng hai hình viên phân đồng dạng trên các cạnh ngắn. Thêm một phần của tam giác vào cả hai, và hình trăng khuyết bằng tam giác (pp. 191-192). Eudemus cũng nói rằng Hippocrates đã chứng minh các hình tròn tỉ lệ với nhau như các hình vuông trên các đường kính của chúng (p. 187). Đó là XII.2, từ rất lâu trước chứng minh của Euclid trong @sec:eucl-exhaustion. Eudemus không thuật lại Hippocrates đã chứng minh nó như thế nào.

## Các bài toán đã đi tới đâu

Bằng thước kẻ và compa, một hình trăng khuyết có thể cầu phương được, nhưng hình tròn thì không. Cuốn A5 chứng minh ba điều không thể này. Hình lập phương là @thm:rcc-cube, góc 60 độ là @thm:rcc-trisection, và hình tròn là @prop:rcc-squaring. Tất cả dựa trên @thm:rcc-wantzel, và hình tròn còn cần định lý Lindemann rằng $\pi$ là số siêu việt, @prop:aclo-hermite-lindemann. Các lời giải Hy Lạp đã dùng những công cụ khác, chẳng hạn các đường cônic. Với các đường thẳng và các đường tròn, như trong bộ Elements, không có lời giải.

::: check chk:eucl-problems

1. Lấy $a = 1$ và $b = 8$ trong @prop:eucl-menaechmus. Tìm giao điểm và hai trung bình tỉ lệ giữa 1 và 8.
2. Diện tích của hình trăng khuyết của @prop:eucl-lune bằng bao nhiêu khi $r = 2$?
3. Hai đường cong của @prop:eucl-menaechmus cũng cắt nhau tại gốc tọa độ. Vì sao điểm này không cho lời giải?
:::
