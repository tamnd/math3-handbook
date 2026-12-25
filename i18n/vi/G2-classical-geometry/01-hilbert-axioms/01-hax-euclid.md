---
title: Các định đề của Euclid
source: content/G2-classical-geometry/01-hilbert-axioms/01-hax-euclid.md
source_hash: "76bf2c36"
translator: agent
reviewed_by: ""
---

Quyển I của [bộ Cơ sở của Euclid]{.idx} bắt đầu với 23 định nghĩa, 5 định đề và 5 khái niệm chung [@heath1908]. Các định nghĩa mô tả các đối tượng: một điểm là “cái không có phần nào”, và một đường là “chiều dài không có bề rộng”. Các câu này không được dùng trong chứng minh nào. Các định đề và các khái niệm chung là những phát biểu mà các chứng minh dùng đến. Trong bản dịch của Heath, các định đề yêu cầu rằng ta có thể:

1. vẽ một đường thẳng từ một điểm bất kỳ đến một điểm bất kỳ;
2. kéo dài liên tục một đoạn thẳng hữu hạn thành một đường thẳng;
3. vẽ một đường tròn với tâm và khoảng cách bất kỳ;
4. mọi góc vuông đều bằng nhau;

5. nếu một đường thẳng cắt hai đường thẳng và tạo thành các góc trong cùng phía có tổng nhỏ hơn hai góc vuông, thì hai đường thẳng đó, nếu được kéo dài vô hạn, sẽ gặp nhau ở phía có các góc nhỏ hơn hai góc vuông.

Các khái niệm chung là các quy tắc tổng quát về các đại lượng. Khái niệm thứ nhất nói rằng những thứ cùng bằng một thứ thì bằng nhau. Khái niệm cuối nói rằng toàn thể lớn hơn bộ phận.

Sau đó Euclid chứng minh 48 mệnh đề trong Quyển I, và mỗi chứng minh viện dẫn các định đề, các khái niệm chung và các mệnh đề trước đó. Dạng này, một danh sách ngắn các phát biểu đầu tiên và một chuỗi chứng minh đi từ chúng, là phương pháp tiên đề. Lời hứa của nó là mỗi định lý suy ra từ các phát biểu đầu tiên bằng logic, nên ta không bao giờ cần đến hình vẽ.

## Lỗ hổng trong chứng minh đầu tiên

Mệnh đề I.1 dựng một tam giác đều trên một đoạn thẳng $AB$ cho trước (@fig:hax-opening). Định đề 3 cho đường tròn tâm $A$ đi qua $B$ và đường tròn tâm $B$ đi qua $A$. Gọi $C$ là một điểm mà chúng cắt nhau. Khi đó $AC = AB$, vì cả hai đều là bán kính của đường tròn thứ nhất, và $BC = AB$ với đường tròn thứ hai. Theo khái niệm chung thứ nhất, $AC = BC$, nên tam giác $ABC$ có ba cạnh bằng nhau.

Không có gì trong danh sách nói rằng hai đường tròn gặp nhau. Để thấy đây là một lỗ hổng thật, chứ không phải chuyện sở thích, ta cần một thế giới trong đó cả năm định đề đều đúng mà hai đường tròn không gặp nhau.

::: example ex:hax-rational-plane (Mặt phẳng hữu tỉ)
Cho các điểm là các cặp $(x, y)$ gồm các số hữu tỉ. Cho một đường thẳng là tập các nghiệm hữu tỉ của một phương trình $ax + by = c$, với $a$, $b$, $c$ hữu tỉ và $(a, b) \ne (0, 0)$. Cho một đường tròn là tập các điểm hữu tỉ có một khoảng cách cho trước đến một tâm hữu tỉ. Độ dài và góc được đo như trong $\mathbb{R}^2$.

Các định đề đúng trong thế giới này. Hai điểm hữu tỉ nằm trên một đường thẳng có hệ số hữu tỉ, nên Định đề 1 đúng, và một đường thẳng có các điểm hữu tỉ ở xa bao nhiêu tùy ý, nên Định đề 2 đúng. Định đề 3 đúng, vì ta có thể lấy tâm hữu tỉ bất kỳ và điểm hữu tỉ bất kỳ trên đường tròn. Định đề 4 đúng vì góc được đo như trong $\mathbb{R}^2$. Với Định đề 5, hai đường thẳng có hệ số hữu tỉ mà không song song thì gặp nhau tại nghiệm của hai phương trình tuyến tính có hệ số hữu tỉ, và theo quy tắc Cramer, nghiệm này hữu tỉ.

Bây giờ cho $A = (0, 0)$ và $B = (1, 0)$. Một điểm $(x, y)$ nằm trên cả hai đường tròn thỏa mãn $x^2 + y^2 = 1$ và $(x - 1)^2 + y^2 = 1$. Trừ hai phương trình cho nhau để được $2x - 1 = 0$, nên $x = 1/2$ và $y^2 = 3/4$. Không có $y$ hữu tỉ nào có $y^2 = 3/4$, vì $\sqrt{3}$ là số vô tỉ. Vậy hai đường tròn không có điểm chung, và Mệnh đề I.1 không đúng.
:::

Các hình vẽ của Euclid còn che giấu những lỗ hổng khác. Nhiều chứng minh nói rằng một điểm nằm “bên trong” một tam giác hay “cùng phía” với một đường thẳng, và không định đề nào cho các từ này một nghĩa. Chứng minh của Mệnh đề I.4, trường hợp bằng nhau c.g.c, dời một tam giác lên một tam giác khác, và không định đề nào nói rằng một hình có thể được dời đi mà không đổi hình dạng. Câu trả lời của Hilbert, trong các mục tiếp theo, thêm các tiên đề thứ tự cho các từ “nằm giữa”, “bên trong” và “phía”, và lấy chính c.g.c làm một tiên đề.

## Tiên đề Playfair

Hai đường thẳng song song khi chúng không có điểm chung. Định đề thứ năm nói về các góc, nhưng phần lớn các sách hiện đại dùng một dạng chỉ nói về các đường thẳng. John Playfair đưa nó vào ấn bản Euclid của ông năm 1795 [@playfair1795].

::: definition def:hax-playfair (Tiên đề Playfair)
**Tiên đề Playfair** phát biểu: với mỗi đường thẳng $\ell$ và mỗi điểm $P$ không nằm trên $\ell$, có nhiều nhất một đường thẳng đi qua $P$ song song với $\ell$.
:::

::: lean def:hax-playfair
:::

Tiên đề đòi hỏi nhiều nhất một đường song song. Trong Mệnh đề I.31, Euclid chứng minh, không cần định đề thứ năm, rằng có ít nhất một đường song song. Ta chứng minh điều này từ các tiên đề của Hilbert trong @prop:hax-alternate-angles. Vậy trong mặt phẳng của Euclid có đúng một đường song song đi qua $P$. Trong @sec:hax-neutral, ta chứng minh rằng, khi các tiên đề khác đúng, tiên đề Playfair tương đương với phát biểu rằng tổng các góc của mỗi tam giác là $180^\circ$. Định đề thứ năm tương đương với tiên đề Playfair trong cùng bối cảnh đó [@hartshorne2000, Chapter 2].

::: check chk:hax-euclid
1. Trong mặt phẳng hữu tỉ của @ex:hax-rational-plane, đường thẳng $y = x$ có gặp đường tròn tâm $(0, 0)$ đi qua $(1, 0)$ không?
2. Viết phủ định của tiên đề Playfair thành một phát biểu bắt đầu bằng “Có một đường thẳng $\ell$”.
3. Chứng minh của Mệnh đề I.1 dùng khái niệm chung nào, và ở đâu?
:::
