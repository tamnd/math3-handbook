---
title: "Một lời đe dọa không ai tin"
source: content/C21-game-theory/05-extensive-games/01-exgm-opening.md
source_hash: "7a37883f"
translator: agent
reviewed_by: ""
---

Trong các trò chơi của các Chương 1 đến 3, các người chơi chọn cùng một lúc, một lần. Nhiều trò chơi không như vậy. Trong cờ vua, trong một cuộc mua bán có một đề nghị và một đề nghị đáp lại, hay khi một hãng quyết định có vào một thị trường hay không, các người chơi đi lần lượt. Mỗi nước đi có thể phụ thuộc vào những gì những người khác đã làm trước đó. Chương này nghiên cứu các trò chơi như vậy. Bài học đầu tiên của nó là các cân bằng Nash của Chương 1 quá nhiều đối với chúng: một số cân bằng dựa trên các lời đe dọa mà người chơi đưa ra chúng sẽ không thực hiện.

## Trò chơi gia nhập

Một hãng, gọi là *người gia nhập*, có thể đứng ngoài một thị trường hoặc vào thị trường đó. Nếu nó đứng ngoài, nó nhận $0$, và hãng đã có mặt trong thị trường, gọi là *người đương nhiệm*, giữ lợi nhuận $2$ của mình. Nếu người gia nhập vào, người đương nhiệm chọn tiếp. Nó có thể chống trả bằng giá thấp, và khi đó cả hai hãng mất $1$, hoặc nó có thể nhượng bộ và chia thị trường, và khi đó cả hai hãng nhận $1$. @fig:exgm-opening cho thấy trò chơi dưới dạng một cây. Mỗi nút nơi một người chơi đi mang tên của người chơi đó, mỗi cạnh mang tên của một nước đi, và mỗi lá mang các lợi ích, lợi ích của người gia nhập đứng trước.

Người gia nhập có hai chiến lược, $\mathrm{Out}$ và $\mathrm{In}$. Người đương nhiệm cũng có hai chiến lược: $F$ (chống trả nếu người gia nhập vào) và $A$ (nhượng bộ nếu nó vào). Một chiến lược là một kế hoạch đầy đủ. Người đương nhiệm phải nói nó sẽ làm gì tại nút của nó, kể cả khi nó không chắc rằng nút đó sẽ được đi đến. Cặp chiến lược xác định lá, nên trò chơi có một dạng chiến lược theo nghĩa của @def:sgam-strategic-game:
$$ \begin{array}{c|cc} & F & A \\ \hline \mathrm{Out} & (0, 2) & (0, 2) \\ \mathrm{In} & (-1, -1) & (1, 1) \end{array} $$ {#eq:exgm-entry-form}

Bảng có hai cân bằng Nash thuần. Tại $(\mathrm{In}, A)$, người gia nhập nhận $1 > 0$ và người đương nhiệm nhận $1 > -1$, nên không người chơi nào được lợi khi chỉ đổi chiến lược của chính mình. Tại $(\mathrm{Out}, F)$, người gia nhập nhận $0 > -1$, và người đương nhiệm nhận $2$ với mỗi chiến lược, nên nó cũng không thể được lợi. Cũng có các cân bằng hỗn hợp. Nếu người gia nhập đứng ngoài và người đương nhiệm chơi $F$ với xác suất $q$, thì $\mathrm{In}$ cho người gia nhập $-q + (1 - q) = 1 - 2 q$, nên bộ chiến lược là một cân bằng với mọi $q \ge \frac12$.

## Lời đe dọa

Cân bằng $(\mathrm{Out}, F)$ đòi ta tin một lời đe dọa. Người đương nhiệm nói: "Nếu anh vào, tôi sẽ chống trả." Lời đe dọa giữ người gia nhập ở ngoài, và vì người gia nhập đứng ngoài, người đương nhiệm không bao giờ phải thực hiện nó. Đó là lý do dạng chiến lược không thấy được vấn đề: ngoài đường đi của ván, lựa chọn của người đương nhiệm không làm đổi lợi ích của nó.

Nhưng giả sử người gia nhập vẫn vào. Bây giờ người đương nhiệm đứng tại nút của nó, và quá khứ đã cố định. Chống trả cho nó $-1$, nhượng bộ cho $1$. Một người đương nhiệm hợp lý sẽ nhượng bộ. Người gia nhập có thể thấy điều này trước khi nó đi, nên lời đe dọa không đáng tin, và người gia nhập vào. Chỉ có $(\mathrm{In}, A)$ qua được phép thử này.

Phép thử có một dạng đơn giản. Bắt đầu tại các nút ngay trên các lá, để người chơi ở đó chọn nước đi tốt nhất của nó, thay nút bằng lá mà nó chọn, và đi lên. Phương pháp này là quy nạp lùi. Nó cho các cạnh đậm của @fig:exgm-opening. Một bộ chiến lược qua được phép thử tại mọi nút, kể cả tại các nút không được đi đến, là một cân bằng hoàn hảo trò chơi con.

## Kế hoạch của chương

@sec:exgm-trees làm cho các cây chính xác, kể cả với các nước đi may rủi và với các trò chơi có thể kéo dài mãi mãi. @sec:exgm-backward chứng minh định lý Zermelo: mọi trò chơi thông tin hoàn hảo hữu hạn đều có một cân bằng hoàn hảo trò chơi con trong các chiến lược thuần, tìm được bằng quy nạp lùi. Mục này cũng chứng minh nguyên lý lệch một bước, nguyên lý đưa phép thử một chiến lược về các nước đi đơn lẻ. Mục này cho thấy hai trò chơi, trò chơi con rết và trò chơi tối hậu thư, trong đó quy nạp lùi cho một câu trả lời sắc nét mà con người thường không theo.

@sec:exgm-information cho phép các người chơi quên hay không thấy: một tập thông tin gom các nút mà một người chơi không phân biệt được. Định lý Kuhn nói rằng, nếu các người chơi không quên các nước đi của chính mình, thì một chiến lược hỗn hợp có thể được thay bằng các lựa chọn ngẫu nhiên thực hiện từng lần một tại mỗi tập thông tin. @sec:exgm-sequence-form dùng điều này để giải các trò chơi tổng bằng không trên một cây bằng một quy hoạch tuyến tính có cỡ bằng cỡ của cây, và mục này tính giá trị của poker của Kuhn.

@sec:exgm-bargaining chứng minh định lý Rubinstein: hai người chơi lần lượt đưa ra các đề nghị để chia một đô la, và thiếu kiên nhẫn, thì có đúng một cân bằng hoàn hảo trò chơi con, và họ đồng ý ngay. @sec:exgm-perfect đưa ra hai cách làm mịn cho các trò chơi có các tập thông tin, các cân bằng hoàn hảo và các cân bằng tuần tự. @sec:exgm-paradoxes xét các trò chơi trong đó các dự đoán gọn gàng của quy nạp lùi gặp dữ liệu, và @sec:exgm-next nói các ý tưởng đi tiếp về đâu.

::: check chk:exgm-opening
1. Trong trò chơi gia nhập, với những xác suất $q$ nào của $F$ thì $(\mathrm{Out}, q)$ là một cân bằng Nash? Vì sao người đương nhiệm không quan tâm đến $q$?
2. Đổi lợi ích của người đương nhiệm sau $(\mathrm{In}, F)$ từ $-1$ thành $3$. Bây giờ quy nạp lùi cho những cân bằng nào?
:::
