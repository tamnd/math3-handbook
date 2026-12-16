---
title: "Đọc bài toán"
source: content/D11-olympiad-combinatorics/01-attack/01-atk-read.md
source_hash: "f166777f"
translator: agent
reviewed_by: ""
---

Nhiều lần thử giải một bài toán thất bại ngay trong năm phút đầu. Người giải đọc bài toán một lần, bắt đầu tính toán, và một giờ sau mới thấy rằng công sức đó trả lời một câu hỏi khác. Cách chữa là đọc chậm. G. Pólya chia việc giải một bài toán thành bốn giai đoạn: hiểu bài toán, lập kế hoạch, thực hiện kế hoạch, và nhìn lại [@polya2014]. @fig:atk-polya-loop vẽ chúng thành một vòng lặp, vì một kế hoạch thất bại sẽ đưa bạn trở lại bài toán.

::: figure fig:atk-polya-loop {fig=d11-atk-polya-loop}
Bốn giai đoạn của việc giải một bài toán, theo Pólya. Công việc đi vòng quanh vòng lặp, và mũi tên nét đứt là kế hoạch thất bại và phải được lập lại. Phần lớn chương này nói về hai ô đầu tiên.
:::

Để hiểu một bài toán, hãy đặt ba câu hỏi và viết ra các câu trả lời.

1. Cái gì đã cho? Liệt kê các đối tượng, các số và các điều kiện. Đặt tên cho mỗi đối tượng bằng một chữ cái.
2. Cái gì được hỏi? Một số, một chứng minh rằng điều gì đó đúng, mọi đối tượng có một tính chất, một chiến lược trong một trò chơi?
3. Đáp số có dạng gì? Một số, một công thức theo $n$, một tập các giá trị của $n$, một câu có hay không kèm lý do?

Viết ra các câu trả lời mất một phút, và phút đó hoàn toàn xứng đáng. Trong mục này, ta đọc chậm một bài toán và giải nó, giữ nguyên cả những bước đi sai.

## Một bữa tiệc của năm cặp vợ chồng

::: example ex:atk-handshake (Câu đố bắt tay)
Ông và bà Smith mời bốn cặp vợ chồng tới một bữa tiệc, nên có mười người có mặt. Một số người bắt tay nhau. Không ai bắt tay chính mình hay bắt tay người bạn đời của mình, và không hai người nào bắt tay nhau hai lần. Cuối buổi, ông Smith hỏi từng người trong chín người còn lại xem họ đã bắt tay bao nhiêu người, và ông nhận được chín câu trả lời khác nhau. Bà Smith đã bắt tay bao nhiêu người?
:::

Đây là một câu đố cũ, được kể trong nhiều cuốn sách. Phản ứng đầu tiên là bài toán cho quá ít: ta không biết ai đã bắt tay ai. Phản ứng này là dấu hiệu để đọc lại.

**Cái gì đã cho.** Có mười người: năm cặp vợ chồng, trong đó có vợ chồng Smith. Một cái bắt tay nối hai người không phải là vợ chồng. Chín người, tất cả trừ ông Smith, đưa ra chín số khác nhau. Bản thân ông Smith không trả lời, nên số của chính ông là chưa biết.

**Cái gì được hỏi.** Một số: bà Smith đã bắt tay bao nhiêu người. Câu hỏi mặc nhiên coi rằng số này như nhau trong mọi bữa tiệc thỏa mãn các điều kiện. Vậy đáp số là một số duy nhất, và chứng minh phải chỉ ra rằng mọi bữa tiệc có thể có đều cho số đó.

**Đáp số có dạng gì.** Số cái bắt tay của một người. Mỗi người có thể bắt tay nhiều nhất 8 người khác: 10 người, trừ chính người đó và người bạn đời. Vậy đáp số nằm trong $\{0, 1, \dots, 8\}$.

Nhận xét cuối cùng là bước thật sự đầu tiên. Chín câu trả lời khác nhau, mỗi câu nằm trong một tập chín số, phải là các số $0, 1, 2, \dots, 8$, mỗi số được nói một lần. Đây là nguyên lý chuồng bồ câu của D1 Chương 4 dùng theo chiều ngược: chín vật trong chín chuồng mà không chuồng nào dùng hai lần thì lấp đầy mọi chuồng.

## Những bước đi sai

**Một dự đoán.** Các câu trả lời là $0$ tới $8$ và $4$ nằm ở giữa, nên có lẽ bà Smith đã bắt tay 4 người. Điều này có thể đúng, nhưng nó không phải là một lý do. Một giá trị ở giữa là đáp số của nhiều câu hỏi và là đáp số sai của còn nhiều câu hỏi hơn.

**Câu hỏi mà ta trả lời được.** Người nói 8 đã bắt tay mọi người trừ chính mình và người bạn đời. Đó là một thông tin mạnh. Người nói 0 không bắt tay ai cả. Hai sự kiện này có thể gặp nhau: nếu người nói 8 và người nói 0 không phải vợ chồng, người nói 8 đã bắt tay người nói 0, điều này không thể xảy ra. Vậy **người nói 8 và người nói 0 là vợ chồng.**

Đây là bước ngoặt. Các câu trả lời cực đoan, 8 và 0, cho ta biết nhiều nhất, và ta đã tìm ra cách chúng khớp với nhau. Chương 4 biến điều này thành một phương pháp, nguyên lý cực hạn: hãy nhìn trước hết vào đối tượng lớn nhất hay nhỏ nhất.

## Giải một bữa tiệc nhỏ hơn trước

Trước khi tiếp tục với mười người, ta giải cùng bài toán cho một bữa tiệc nhỏ hơn. Ông và bà Smith mời một cặp vợ chồng, Ann và Bob, và ba người khác ông Smith đưa ra ba câu trả lời khác nhau. Mỗi người có thể bắt tay nhiều nhất $4 - 2 = 2$ người, nên các câu trả lời là $0$, $1$ và $2$.

Theo lập luận ở trên, người nói 2 và người nói 0 là vợ chồng. Người bạn đời của bà Smith là ông Smith, người không trả lời, nên bà Smith không phải người nói 2 cũng không phải người nói 0. Vậy Ann và Bob nói 2 và 0, và bà Smith nói 1. Kiểm tra rằng một bữa tiệc như vậy tồn tại: cho Ann bắt tay ông và bà Smith. Khi đó Ann có 2, Bob có 0, bà Smith có 1 và ông Smith có 1.

Với hai cặp vợ chồng được mời, các câu trả lời là $0, 1, 2, 3, 4$. Người nói 4 và người nói 0 là vợ chồng, và họ không phải bà Smith. Bây giờ đến ý tưởng thứ hai. Người nói 4 đã bắt tay mọi người trừ người bạn đời, tức người nói 0. Vậy nếu ta cho cặp này về nhà, mọi người ở lại mất đúng một cái bắt tay: cái bắt tay với người nói 4. Không ai ở lại đã bắt tay người nói 0. Các câu trả lời của ba người ở lại và được hỏi là $1, 2, 3$, và chúng trở thành $0, 1, 2$. Đây là bữa tiệc với một cặp được mời, mà ta đã giải: bà Smith bắt tay 1 người trong bữa tiệc nhỏ hơn, nên bắt tay 2 người trong bữa tiệc có hai cặp.

## Lời giải

Hai trường hợp nhỏ chứa toàn bộ chứng minh. Ta phát biểu nó cho số cặp được mời bất kỳ.

::: proposition prop:atk-handshake (Các cặp vợ chồng trong một bữa tiệc)
Ông và bà Smith mời $n \ge 0$ cặp vợ chồng. Không ai bắt tay người bạn đời của mình hay bắt tay chính mình, và không hai người nào bắt tay nhau hai lần. Nếu $2n + 1$ người khác ông Smith đưa ra $2n + 1$ số khác nhau khi được hỏi họ đã bắt tay bao nhiêu người, thì bà Smith đã bắt tay đúng $n$ người.
:::

::: proof
Ta dùng [[proof-by-induction|quy nạp]] theo $n$. Với $n = 0$ chỉ có vợ chồng Smith có mặt, và bà Smith không được bắt tay chồng mình, nên bà đã bắt tay $0 = n$ người.

Cho $n \ge 1$, và giả sử mệnh đề đúng với $n - 1$ cặp được mời. Có $2n + 2$ người, và mỗi người có thể bắt tay nhiều nhất $2n$ người, vì một người không bắt tay chính mình cũng không bắt tay người bạn đời. Vậy $2n + 1$ câu trả lời khác nhau là $0, 1, \dots, 2n$, mỗi số được nói một lần. Cho $P$ là người nói $2n$ và $Q$ là người nói $0$.

Người $P$ đã bắt tay mọi người trừ $P$ và người bạn đời của $P$. Nếu $Q$ không phải người bạn đời của $P$, thì $P$ đã bắt tay $Q$, và $Q$ đã không nói 0. Vậy $P$ và $Q$ là vợ chồng. Không ai trong họ là bà Smith, vì người bạn đời của bà là ông Smith, người không được hỏi. Vậy $P$ và $Q$ là một trong các cặp được mời.

Cho $P$ và $Q$ về nhà và nhìn vào $2n$ người ở lại. Mỗi người trong số họ đã bắt tay $P$, vì chỉ $Q$ là không, và không ai trong số họ đã bắt tay $Q$. Vậy mỗi số đếm giảm đúng 1. $2n - 1$ người ở lại, khác ông Smith, trước đó đã nói $1, 2, \dots, 2n - 1$, nên bây giờ họ nói $0, 1, \dots, 2n - 2$, là các số khác nhau. Bữa tiệc nhỏ hơn có $n - 1$ cặp được mời và thỏa mãn các điều kiện, nên theo giả thiết quy nạp bà Smith đã bắt tay $n - 1$ người trong đó. Trong bữa tiệc đầy đủ, bà bắt tay thêm một người, là $P$. Vậy bà đã bắt tay $n$ người.
:::

Với bữa tiệc của câu đố, $n = 4$, và bà Smith đã bắt tay 4 người. Dự đoán là đúng, nhưng chỉ có chứng minh cho ta biết vì sao, và chứng minh còn cho biết nhiều hơn: phép quy nạp cho về nhà các cặp $8$ và $0$, rồi $7$ và $1$, rồi $6$ và $2$, rồi $5$ và $3$. Nó cũng xác định ai đã bắt tay ai, như @fig:atk-handshake cho thấy.

::: figure fig:atk-handshake {fig=d11-atk-handshake}
Bữa tiệc duy nhất phù hợp với câu đố. Mỗi người được đánh dấu bằng số người mà người đó đã bắt tay, và ông Smith được đánh dấu bằng S. Các cặp vợ chồng ngồi cạnh nhau, nối bằng một đường nét đứt. Các cặp là $8$ và $0$, $7$ và $1$, $6$ và $2$, $5$ và $3$, và bà Smith, đánh dấu 4, với ông Smith. Hai người đã bắt tay nhau khi và chỉ khi họ không phải vợ chồng và tổng các số của họ ít nhất là 9, với S được tính là 4.
:::

Hãy nhìn lại các bước. Mỗi bước đến từ một câu hỏi về đề bài. Dạng của đáp số cho danh sách $0, 1, \dots, 8$, và các câu trả lời cực đoan cho cặp $8$ và $0$. Câu trả lời còn thiếu của ông Smith giữ bà Smith ở ngoài cặp đó, và trường hợp nhỏ hơn cho phép quy nạp.

::: pitfall pit:atk-wrong-question
Một sơ suất thường gặp trong câu đố này là tính cả ông Smith vào số người được hỏi. Khi đó sẽ có mười câu trả lời khác nhau trong $\{0, \dots, 8\}$, điều không thể, và người giải kết luận rằng bài toán sai. Bài toán đúng; cách đọc mới sai. Trước khi quyết định rằng một bài toán không có lời giải, hãy đọc nó thêm một lần nữa, từng chữ một.
:::

::: remark rem:atk-answer-exists
Câu đố hứa rằng con số không phụ thuộc vào bữa tiệc. Một lời giải đầy đủ cũng phải chỉ ra rằng có một bữa tiệc thỏa mãn các điều kiện; nếu không, mệnh đề “bà Smith đã bắt tay 4 người” không đúng với bữa tiệc nào cả. @fig:atk-handshake là một bữa tiệc như vậy. Một bài toán hỏi “tìm” hay “có bao nhiêu” chờ đợi cả hai phần, và Mục 6 sẽ quay lại điều này.
:::

::: check chk:atk-read
1. Trong câu đố, vì sao không ai có thể bắt tay 9 người?
2. Giả sử vợ chồng Smith mời ba cặp vợ chồng và bảy người được hỏi đưa ra bảy câu trả lời khác nhau. Bà Smith đã bắt tay bao nhiêu người, và ai là bạn đời của những người nói 6 và 5?
3. Giả sử câu đố nói rằng ông Smith hỏi cả chín người còn lại và nhận được các câu trả lời $0, 1, \dots, 8$, nhưng không nói rằng không ai bắt tay người bạn đời của mình. Đáp số có còn được xác định không? Hãy thử trường hợp một cặp được mời.
:::
