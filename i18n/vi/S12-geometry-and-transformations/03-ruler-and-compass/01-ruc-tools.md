---
title: Các dụng cụ
source: content/S12-geometry-and-transformations/03-ruler-and-compass/01-ruc-tools.md
source_hash: "e348dff5"
translator: agent
reviewed_by: ""
---

Ở S7, bạn đã vẽ bằng thước, ê ke và thước đo góc, và đọc độ dài và góc từ các vạch chia của chúng. Mỗi lần đọc có một sai số nhỏ. Trong chương này, ta dùng hai dụng cụ theo một cách chặt chẽ hơn.

## Hai dụng cụ và hai thao tác

Dụng cụ thứ nhất là thước thẳng: một cây thước mà ta không dùng các vạch chia của nó. Dụng cụ thứ hai là compa. Compa có hai chân, một chân có mũi nhọn và một chân gắn bút chì. Trong cuốn sách này, ta gọi nó là “compa”, như phần đầu sách đã gọi.

Mỗi dụng cụ thực hiện một thao tác, như trong @fig:ruc-tools.

::: figure fig:ruc-tools {fig=s12-ruc-tools width=0.8}
(a) Thước thẳng vẽ đường thẳng đi qua hai điểm mà bạn đã có. (b) Compa vẽ đường tròn tâm O đi qua điểm A. Mọi điểm của đường tròn này, chẳng hạn B và C, cách O một khoảng bằng khoảng cách từ A đến O.
:::

- Với thước thẳng, bạn vẽ đường thẳng đi qua hai điểm mà bạn đã có. Bạn cũng có thể chỉ vẽ một phần của nó, chẳng hạn đoạn thẳng nối hai điểm đó.
- Với compa, bạn đặt mũi nhọn tại một điểm mà bạn đã có, mở hai chân theo một độ dài mà bạn đã có, và vẽ một đường tròn hoặc một phần của đường tròn.

Một phần của đường tròn là một cung. Trên giấy, bạn thường chỉ vẽ một cung ngắn gần chỗ mà bạn chờ đợi một giao điểm.

Bạn chỉ có một cách để có điểm mới: tại chỗ hai trong số các đường thẳng hoặc đường tròn của bạn cắt nhau. Bạn không được đánh dấu một điểm “bằng mắt”, và bạn không được đọc một độ dài hay một góc từ một thang chia.

::: definition def:ruc-construction (Dựng hình bằng thước và compa)
**Dựng hình bằng thước và compa** là một danh sách các bước. Mỗi bước vẽ một đường thẳng đi qua hai điểm mà ta có, hoặc một đường tròn với tâm mà ta có và bán kính mà ta có. Các điểm mới là giao điểm của các đường thẳng và đường tròn này.
:::

Một hình vẽ thật có sai số, vì nét bút chì có độ dày và tay hơi run. Một phép dựng hình chính xác theo một nghĩa khác. Nếu mỗi bước được vẽ hoàn hảo, kết quả sẽ chính xác. Vì vậy khi ta hỏi vì sao một phép dựng hình đúng, ta lập luận về hình vẽ hoàn hảo, không phải về tờ giấy của bạn.

## Đường tròn và các điểm của nó

Mọi phép dựng hình trong chương này đều dựa trên một sự kiện từ S7. Một đường tròn là tập hợp tất cả các điểm cách [[centre-of-circle|tâm]] của nó một khoảng bằng [[radius|bán kính]]. Vì vậy compa mang theo một độ dài. Dù bút chì vẽ điểm nào, khoảng cách từ điểm đó đến tâm cũng bằng độ mở của compa.

::: proposition prop:ruc-circle-test (Trên, trong hay ngoài)
Cho một đường tròn tâm $O$ bán kính $r$, và cho $P$ là một điểm. Khi đó $P$ nằm trên đường tròn nếu $OP = r$, nằm trong đường tròn nếu $OP < r$, và nằm ngoài đường tròn nếu $OP > r$.
:::

Trong mỗi phép dựng hình, ta dùng phần thứ nhất theo cả hai chiều. Nếu một điểm nằm trên đường tròn, khoảng cách từ nó đến tâm bằng $r$. Nếu khoảng cách từ nó đến tâm bằng $r$, nó nằm trên đường tròn.

## Sao chép một đoạn thẳng

Nhiệm vụ đầu tiên là sao chép một độ dài. Bạn có một đoạn thẳng $AB$, và bạn muốn có một đoạn thẳng cùng độ dài trên một đường thẳng khác, bắt đầu tại một điểm $P$. @fig:ruc-copy-segment cho thấy hai bước.

::: figure fig:ruc-copy-segment {fig=s12-ruc-copy-segment width=0.8}
(a) Đặt mũi nhọn của compa tại A và mở compa cho đến khi bút chì chạm B. (b) Giữ nguyên độ mở, đặt mũi nhọn tại P và vẽ một cung cắt đường thẳng tại Q.
:::

::: example ex:ruc-copy-segment (Sao chép một đoạn thẳng)
Sao chép đoạn thẳng $AB$ lên một đường thẳng, bắt đầu tại điểm $P$ của đường thẳng đó.

Bước 1. Đặt mũi nhọn của compa tại $A$, và mở compa cho đến khi bút chì chạm $B$.

Bước 2. Giữ nguyên độ mở. Đặt mũi nhọn tại $P$, và vẽ một cung cắt đường thẳng. Gọi giao điểm là $Q$.

Vì sao cách này đúng: cung là một phần của đường tròn tâm $P$ bán kính $AB$. Điểm $Q$ nằm trên đường tròn này, nên $PQ = AB$.
:::

Bằng cách sao chép, bạn có thể cộng và trừ các độ dài. Để cộng, hãy sao chép $AB$ từ $P$ đến $Q$, rồi sao chép $CD$ tiếp từ $Q$ trên cùng đường thẳng, theo hướng ra xa $P$. Đầu mút mới $R$ cho $PR = AB + CD$. Để trừ, hãy sao chép $CD$ từ $Q$ ngược về phía $P$. Khi đó khoảng cách từ $P$ đến đầu mút mới bằng $AB - CD$, khi $CD$ là độ dài ngắn hơn.

Tương tự, bạn có thể nhân đôi một độ dài. Nhưng bạn chưa thể chia đôi một độ dài. Việc đó cần phép dựng trung điểm trong @sec:ruc-bisectors.

::: pitfall pit:ruc-opening (Đừng thay đổi độ mở)
Compa chỉ sao chép đúng một độ dài nếu độ mở của nó giữ nguyên từ điểm thứ nhất đến điểm thứ hai. Hãy cầm compa ở đầu trên, và đừng bóp hai chân. Một cái compa lỏng có thể khép lại một chút khi bạn nhấc nó lên, và khi đó mỗi bước sau đều mang theo sai số.
:::

Nhiều bài toán trong chương này cho các độ dài như “5 cm”. Khi đó bạn có thể lấy độ dài từ thước một lần, lúc bắt đầu. Sau đó, mỗi bước chỉ dùng hai thao tác.

::: check chk:ruc-tools
1. Một đường tròn có tâm $O$ và bán kính 4 cm. Các điểm $P$, $Q$ và $R$ có $OP = 4$ cm, $OQ = 3.5$ cm và $OR = 5$ cm. Điểm nào nằm trên đường tròn, điểm nào nằm trong và điểm nào nằm ngoài?
2. Bạn có một đoạn thẳng 3 cm và một đoạn thẳng 5 cm. Làm thế nào để dựng một đoạn thẳng 8 cm, và một đoạn thẳng 2 cm?
3. Vì sao bạn không được đặt một điểm mới ở chỗ mà bạn nghĩ một đường thẳng “nên” kết thúc?
:::
