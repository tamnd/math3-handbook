---
title: Đẩy một chồng giấy
source: content/S12-geometry-and-transformations/11-prisms-and-cylinders/03-cyl-cavalieri.md
source_hash: "5b835aeb"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:cyl-prism-volume cắt một hình lăng trụ đứng thành các mảnh của hình hộp. Một hình lăng trụ xiên không dễ tách thành các hình hộp như thế. Trong mục này, ta tìm thể tích của nó bằng một chồng giấy.

## Một chồng giấy

Lấy một xấp 16 tờ giấy giống nhau và xếp chúng thành một chồng ngay ngắn: một hình hộp, như trong @fig:cyl-paper (a). Bây giờ đẩy chồng giấy từ một bên, để mỗi tờ trượt một chút trên tờ bên dưới. Nếu mỗi tờ dịch đi cùng một bước, chồng giấy trở thành một hình lăng trụ xiên, như trong (b). Nếu các tờ dịch đi những bước khác nhau, các mặt bên của chồng giấy trở nên cong, như trong (c).

::: figure fig:cyl-paper {fig=s12-cyl-paper width=0.9}
Ba chồng giấy gồm cùng 16 tờ, có cùng chiều cao. (a) Một chồng thẳng là một hình hộp. (b) Mỗi tờ bị đẩy sang phải cùng một bước, và chồng giấy trở thành một hình lăng trụ xiên. (c) Các tờ bị đẩy những bước khác nhau, và các mặt bên trở nên cong.
:::

Ba chồng giấy có cùng thể tích. Chúng được làm từ cùng các tờ giấy, và một cú đẩy không làm thay đổi thể tích của một tờ. Chúng cũng có cùng chiều cao, và mỗi tờ là một mặt cắt mỏng có cùng diện tích tại độ cao của nó.

Bây giờ hãy tưởng tượng các tờ giấy ngày càng mỏng hơn. Chồng giấy trở thành một vật thể, và mỗi tờ trở thành một mặt cắt. Điều này dẫn đến một quy tắc so sánh hai vật thể qua các mặt cắt của chúng. Quy tắc mang tên nhà toán học người Ý Bonaventura Cavalieri, người đã công bố nó năm 1635.

## Nguyên lý Cavalieri

::: proposition prop:cyl-cavalieri (Nguyên lý Cavalieri, một sự thật cơ bản)
Hai vật thể nằm giữa hai mặt phẳng song song. Giả sử mọi mặt phẳng song song với hai mặt phẳng này cắt hai vật thể theo các mặt cắt có diện tích bằng nhau. Khi đó hai vật thể có thể tích bằng nhau.
:::

**Nguyên lý Cavalieri** là một sự thật cơ bản trong cuốn sách này, không có chứng minh. Chồng giấy làm cho nó dễ tin. Một chứng minh cần một nghĩa chặt chẽ của thể tích cho các vật thể có mặt cong, và nó sẽ đến trong những cuốn sách sau, cùng với tích phân.

@fig:cyl-cavalieri cho thấy cách ta dùng nguyên lý này. Đặt hai vật thể đứng trên cùng một sàn, để sàn là mặt phẳng dưới, và so sánh các vết cắt của mỗi mặt phẳng song song với sàn. Hai vật thể có thể có hình dạng khác nhau. Chỉ có diện tích các vết cắt ở mỗi độ cao là phải bằng nhau.

::: figure fig:cyl-cavalieri {fig=s12-cyl-cavalieri width=0.75}
Một hình hộp có đáy là hình vuông cạnh 2 và một hình trụ xiên đứng trên cùng một sàn và có cùng chiều cao. Một mặt phẳng song song với sàn cắt hình hộp theo một hình vuông và cắt hình trụ theo một hình tròn. Cả hai vết cắt (tô đậm) đều có diện tích 4. Điều đó cũng đúng ở mọi độ cao, nên hai vật thể có thể tích bằng nhau.
:::

## Thể tích của hình lăng trụ xiên

::: theorem thm:cyl-slanted-prism (Thể tích của hình lăng trụ xiên)
Một hình lăng trụ xiên có diện tích đáy $B$ và chiều cao $h$ có thể tích
$$V = Bh.$$
Ở đây $h$ là khoảng cách giữa hai mặt phẳng chứa hai đầu, đo vuông góc với chúng.
:::

::: proof
Đặt hình lăng trụ xiên đứng trên một đầu, trên một sàn. Bên cạnh nó, đặt một hình lăng trụ đứng có cùng đáy và cùng chiều cao $h$. Theo @prop:cyl-same-section, mọi mặt phẳng song song với sàn cắt mỗi hình lăng trụ theo một bản sao của đáy, nên cả hai vết cắt đều có diện tích $B$. Phía trên độ cao $h$ và phía dưới sàn, mặt phẳng không cắt hình lăng trụ nào. Theo nguyên lý Cavalieri, hai hình lăng trụ có thể tích bằng nhau. Hình lăng trụ đứng có thể tích $Bh$ theo @thm:cyl-prism-volume.
:::

Vậy quy tắc “đáy nhân chiều cao” đúng cho mọi hình lăng trụ, đứng hay xiên. Bây giờ ta có thể trả lời câu hỏi ở đầu chương. Hai chồng xu trong @fig:cyl-opening có cùng chiều cao, và ở mỗi độ cao, chúng có một đồng xu cùng kích thước. Vậy chúng có cùng thể tích kim loại, như ta đã đoán.

::: example ex:cyl-leaning-block (Một khối gỗ nghiêng)
Một khối gỗ là một hình lăng trụ xiên. Mỗi đầu là một hình chữ nhật 4 cm nhân 3 cm, và các cạnh bên xiên dài 10 cm. Khối gỗ nghiêng, nên đầu trên chỉ cao hơn đầu dưới 8 cm. Đáy có diện tích $B = 4 \times 3 = 12\ \text{cm}^2$ và chiều cao là $h = 8$ cm, nên $V = 12 \times 8 = 96\ \text{cm}^3$.
:::

::: pitfall pit:cyl-slant-length (Cạnh bên xiên không phải là chiều cao)
Trong @ex:cyl-leaning-block, Ben tính $12 \times 10 = 120\ \text{cm}^3$. Bạn ấy dùng độ dài của một cạnh bên xiên làm chiều cao. Nhưng khối gỗ là một chồng các hình chữ nhật mỏng $12\ \text{cm}^2$ đã bị đẩy, và chồng đó chỉ cao 8 cm. Thể tích là $96\ \text{cm}^3$.
:::

Nguyên lý cần diện tích bằng nhau ở mọi độ cao. Đáy bằng nhau và chiều cao bằng nhau là chưa đủ.

::: pitfall pit:cyl-only-base (Đáy bằng nhau là chưa đủ)
Một hình chóp đáy vuông và một hình hộp có cùng đáy hình vuông và cùng chiều cao. Các vết cắt của chúng tại sàn có diện tích bằng nhau. Nhưng các vết cắt của hình chóp nhỏ dần khi đi lên, còn các vết cắt của hình hộp thì không. Vậy nguyên lý Cavalieri không nói gì ở đây, và hai thể tích khác nhau. Chương 12 (@thm:cone-pyramid-volume) cho thấy hình chóp có thể tích bằng một phần ba thể tích hình hộp.
:::

::: example ex:cyl-two-prisms (Hình dạng khác nhau, thể tích bằng nhau)
Một hình lăng trụ đứng trên một tam giác vuông có hai cạnh góc vuông 6 cm và 4 cm, và một hình hộp đứng trên một hình chữ nhật 4 cm nhân 3 cm. Cả hai đều cao 5 cm. Tam giác có diện tích $\frac{6 \times 4}{2} = 12\ \text{cm}^2$, và hình chữ nhật cũng có diện tích $12\ \text{cm}^2$. Vậy ở mọi độ cao, hai vết cắt có diện tích $12\ \text{cm}^2$, và hai vật thể có cùng thể tích, $12 \times 5 = 60\ \text{cm}^3$.
:::

::: check chk:cyl-cavalieri
1. Một hình lăng trụ xiên có đáy diện tích $20\ \text{cm}^2$. Đầu trên của nó cao hơn đầu dưới 6 cm, và các cạnh bên xiên dài 7 cm. Tìm thể tích của nó.
2. Hai vật thể đứng trên một sàn và có cùng chiều cao. Ở mọi độ cao, vết cắt của vật thể thứ nhất là một hình vuông diện tích $9\ \text{cm}^2$, và vết cắt của vật thể thứ hai là một tam giác diện tích $9\ \text{cm}^2$. Bạn biết gì về thể tích của chúng?
3. Ba chồng giấy trong @fig:cyl-paper có cùng diện tích toàn phần không? Hãy giải thích.
:::
