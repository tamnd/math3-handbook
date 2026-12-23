---
title: "Luận đề Church-Turing"
source: content/F5-computability/04-partial-recursive/06-murec-church-turing.md
source_hash: "d54ee57e"
translator: agent
reviewed_by: ""
---

Chương 1 bắt đầu với các thuật toán theo nghĩa không hình thức: các danh sách hữu hạn các chỉ dẫn mà một người có thể thực hiện bằng bút chì và giấy, từng bước một, không cần sáng kiến và không cần may mắn. Rồi nó định nghĩa các hàm tính được bằng một cái máy. Câu hỏi còn bỏ ngỏ là định nghĩa đó có nắm bắt được mọi thuật toán hay không.

::: definition def:murec-church-turing (Luận đề Church-Turing) {lean="none: đây là một luận đề, không phải một phát biểu toán học"}
**Luận đề Church-Turing** nói rằng một hàm bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ có thể được tính bởi một thuật toán khi và chỉ khi nó tính được, nghĩa là đệ quy bộ phận, hoặc tính được bằng máy Turing, hoặc tính được bằng một chương trình thanh ghi.
:::

Một chiều là một định lý, chỉ thiếu tên gọi: một chương trình thanh ghi là một thuật toán, nên mọi hàm tính được đều được tính bởi một thuật toán. Chiều kia là điều khẳng định. Nó so sánh một khái niệm chính xác với một khái niệm không hình thức, và một khái niệm không hình thức không có định nghĩa để chứng minh điều gì từ đó. Vậy luận đề không phải là một định lý. Nó là một phân tích của một khái niệm, theo cách mà định nghĩa của hàm liên tục bằng $\varepsilon$ và $\delta$ là một phân tích. Ta chấp nhận nó vì nó khớp với mọi trường hợp ta từng gặp, và vì các lập luận ủng hộ nó là tốt.

## Bằng chứng

Bằng chứng có ba loại.

1. *Sự trùng khớp của các mô hình.* Từ năm 1934 tới năm 1937, bốn định nghĩa được đưa ra bởi những người làm việc riêng rẽ. Hai trong số đó là các hàm đệ quy tổng quát của Herbrand và Gödel [@godel1934], được định nghĩa bằng các hệ phương trình, và các hàm λ-định nghĩa được của Church và Kleene [@church1936a]. Hai định nghĩa còn lại là các máy của Turing [@turing1937] và các quá trình tổ hợp của Post [@post1936]. Kleene và Turing chứng minh rằng ba định nghĩa đầu cho cùng các hàm, và mô hình của Post gần với mô hình của Turing. Các mô hình về sau, trong đó có các máy thanh ghi của Minsky và của Shepherdson và Sturgis [@minsky1961; @shepherdson1963], lại cho cùng lớp đó, như @thm:murec-equivalence chứng tỏ cho ba trong số chúng. @fig:murec-thesis vẽ bản đồ này.
2. *Phân tích của Turing.* Turing không bắt đầu từ một hệ hình thức. Ông bắt đầu từ một người tính toán bằng giấy và bút chì. Ông lập luận rằng người như vậy chỉ có thể quan sát một số bị chặn các ký hiệu cùng một lúc, chỉ có thể ở trong hữu hạn trạng thái tâm trí, và chỉ thay đổi những gì được quan sát [@turing1937]. Mỗi giới hạn này là một tính chất của con người, không phải của cái máy. Một cái máy tuân theo chúng chính là máy của ông. Đây là một lập luận rằng luận đề là đúng, chứ không chỉ rằng nó chưa sai lần nào.
3. *Không có phản ví dụ.* Mọi thuật toán gặp trong toán học và trong lập trình từ đó tới nay đều đã được viết thành một chương trình của một trong các mô hình này. Mọi nỗ lực thêm một bước mạnh hơn, chẳng hạn tính không tất định, nhiều băng, hay truy cập ngẫu nhiên vào bộ nhớ, đều đã được dịch ngược về các mô hình cũ, như Chương 2 đã làm với nhiều băng.

::: figure fig:murec-thesis {fig=f5-murec-thesis width=1.0}
Các mô hình tính toán của những năm 1930 và về sau, với các năm của chúng, tất cả cho cùng một lớp các hàm bộ phận. Các đường liền là các phép tương đương được chứng minh bằng các trình biên dịch. Kleene chứng minh phép tương đương cho các hàm đệ quy tổng quát và các hàm λ-định nghĩa được năm 1936, và Turing chứng minh phép tương đương cho các hàm λ-định nghĩa được và các máy của ông năm 1937. Chương 2 cùng @sec:murec-equivalence làm điều đó cho các mô hình của tập sách này. Mỗi đường là một định lý; luận đề là bước đi từ ô ở giữa tới khái niệm không hình thức của một thuật toán.
:::

## Luận đề không phải là gì

Luận đề thường được phát biểu mạnh hơn thế này, và các dạng mạnh hơn là những khẳng định khác.

- Nó nói về các hàm mà một *thuật toán* tính, một thủ tục mà về nguyên tắc một người có thể thực hiện. Nó không nói về những gì một thiết bị vật lý làm được. Việc mọi quá trình vật lý có thể được mô phỏng bởi một máy Turing hay không là một câu hỏi về vật lý, thường được gọi là luận đề Church-Turing vật lý, và nó còn mở.
- Nó không nói về tốc độ. Các mô hình của @thm:murec-equivalence mô phỏng lẫn nhau với một mất mát lớn về thời gian, như bảng của @sec:murec-to-machines cho thấy. Khẳng định rằng chúng đều trùng nhau sai khác một đa thức theo thời gian là một luận đề khác, và Chương 14 trở lại với nó.
- Nó không nói rằng mọi hàm đều tính được. Chương 1 đã đếm các chương trình và tìm ra các hàm mà không chương trình nào tính, và Chương 6 tìm ra các hàm tự nhiên như vậy.
- Nó không nói gì về trí óc. Phân tích của Turing nói về một người tuân theo các quy tắc, không nói về một người suy nghĩ.

## Các nguyên lý của Gandy

Phân tích của Turing nói về một người làm việc từng bước một. Một cái máy có thể làm việc song song, với nhiều bộ phận thay đổi cùng lúc, và Gandy đã hỏi khi đó điều gì giới hạn nó. Ông phát biểu bốn nguyên lý cho các cơ chế rời rạc tất định [@gandy1980]. Đại thể, một trạng thái có một mô tả hữu hạn bởi hữu hạn bộ phận, và các bộ phận được ghép lại trong một số bị chặn các tầng. Một trạng thái được xác định bởi các bộ phận có kích thước bị chặn của nó. Trạng thái tiếp theo của mỗi bộ phận chỉ phụ thuộc vào một lân cận bị chặn của nó, đó là tính nhân quả địa phương. Ông chứng minh rằng một cơ chế thỏa mãn các nguyên lý này chỉ tính các hàm tính được bằng máy Turing. Vậy luận đề cũng bao trùm các máy song song, miễn là các bộ phận của chúng hữu hạn và tác động một cách địa phương.

Một ôtômat tế bào là ví dụ đơn giản nhất. Một hàng ô, mỗi ô là $0$ hoặc $1$, thay đổi tất cả cùng lúc, và giá trị mới của mỗi ô phụ thuộc vào giá trị của chính nó và của hai ô láng giềng. @fig:murec-gandy cho thấy một bước của quy tắc được gọi là quy tắc 110, quy tắc thay đổi mọi ô một cách song song. Cook chứng minh rằng quy tắc này có thể mô phỏng mọi máy Turing [@cook2004]. Phép mô phỏng của ông cần một hàng vô hạn lặp lại một mẫu cố định ở xa về cả hai phía, một hàng vẫn có một mô tả hữu hạn. Vậy quy tắc 110 tính mọi hàm tính được, và, vì một bước trên một hàng như vậy bản thân nó tính được, không tính thêm hàm nào, như định lý của Gandy nói về mọi cơ chế loại này.

::: figure fig:murec-gandy {fig=f5-murec-gandy width=1.0}
Một bước của quy tắc 110 trên một hàng $16$ ô. Ở trên, quy tắc dưới dạng một bảng: mỗi lân cận trong tám lân cận ba ô cho giá trị mới của ô ở giữa. Các bit $0, 1, 1, 0, 1, 1, 1, 0$ đọc từ lân cận $111$ xuống $000$ viết thành $110$ trong hệ nhị phân. Ở dưới, một hàng và hàng sau một bước; mọi ô được cập nhật cùng lúc từ ba ô phía trên nó, với $0$ ở ngoài hai đầu. Quy tắc là địa phương và hàng là hữu hạn, như các nguyên lý của Gandy đòi hỏi.
:::

## Tập sách dùng luận đề như thế nào

Một chứng minh rằng một hàm tính được, nói chặt chẽ, phải đưa ra một chương trình. Các chương trình thì dài, và @sec:murec-to-machines đã cho thấy chúng dài tới đâu. Vậy phần còn lại của tập sách thường mô tả một thuật toán bằng lời, như một danh sách các bước trên dữ liệu hữu hạn, và nói rằng hàm tính được *theo luận đề*. Một cụm từ như vậy có nghĩa là: có thể viết một chương trình từ mô tả này, và bạn đọc có thể viết nó bằng các công cụ của Chương 1 tới Chương 4, các macro, các phép mã hóa và phép cực tiểu hóa. Đó là một lời hứa có thể giữ được, không phải một lời kêu gọi đức tin. Khi chương trình quan trọng, văn bản viết nó ra, như Chương 6 làm cho chương trình phổ dụng.

::: check chk:murec-church-turing
1. Chiều nào của luận đề là một định lý, và vì sao?
2. Quy tắc 110 biến $110$ thành $1$ và $100$ thành $0$. Dùng bảng của @fig:murec-gandy, tính một bước của hàng $0\,0\,0\,1\,0\,0\,0$, với $0$ ở ngoài hai đầu.
3. Một văn bản nói rằng một hàm tính được “theo luận đề”. Ta phải làm gì để bỏ được lời viện dẫn đó?
:::
