---
title: Trò chơi, đánh cắp chiến lược và định lý Sprague-Grundy
source: content/D11-olympiad-combinatorics/12-games/index.md
source_hash: "47e62c3e"
translator: agent
reviewed_by: ""
---

Một đống có 4 viên sỏi. Hai người chơi lần lượt đi, và mỗi lượt lấy một hoặc hai viên sỏi. Người lấy viên sỏi cuối cùng thắng. Ai thắng, và thắng như thế nào? @fig:cgt-opening trả lời câu hỏi này theo hai cách. Bên trái, cây của mọi ván chơi từ 4 được gán nhãn từ các lá lên. Một đống 0 là thua với người phải đi, và một đống là thắng khi có một nước đi dẫn tới một đống thua. Bên phải, cùng các nhãn đó nằm trên một hàng các đống, và các đống thua là 0, 3 và 6. Người đi trước thắng từ 4 bằng cách lấy một viên sỏi và để lại 3.

::: figure fig:cgt-opening {fig=d11-cgt-opening}
Trái: cây của mọi ván chơi từ một đống 4 khi mỗi nước đi lấy một hoặc hai viên sỏi. Mỗi nút là một đống, và các con của nó là các đống sau một nước đi. Một lá 0 được đánh dấu P, một nút có một con được đánh dấu P thì được đánh dấu N, và một nút mà mọi con đều được đánh dấu N thì được đánh dấu P. Phải: các đống từ 0 đến 7 với một mũi tên cho mỗi nước đi. Các đống được đánh dấu P là các bội của 3.
:::

Các kỳ thi Olympic thường hỏi về các trò chơi loại này. Hai người chơi đi lần lượt, cả hai đều thấy mọi thứ, và không có yếu tố ngẫu nhiên. Một trò chơi như vậy không có may rủi, nên một trong hai người chơi có thể ép được kết quả. Câu hỏi là người chơi nào, và với chiến lược nào. Đôi khi ta tìm ra chiến lược, và đôi khi ta chỉ chứng minh được rằng nó tồn tại.

Mục 1 thiết lập các thế của một trò chơi và gán nhãn chúng là thắng hay thua với người đến lượt đi. Mục 2 thắng các trò chơi bằng đối xứng: người đi sau bắt chước các nước đi của người đi trước, hoặc đáp lại mỗi nước đi bằng nước đi cặp với nó. Mục 3 chứng minh rằng người đi trước thắng một số trò chơi, trong đó có Chomp và Hex, mà không cần biết một nước đi thắng. Mục 4 giải trò chơi Nim, trò chơi với nhiều đống, bằng cách viết các đống ở hệ nhị phân. Mục 5 chứng minh định lý Sprague-Grundy, định lý biến mọi trò chơi thuộc một lớp rộng thành một đống Nim và giải các tổng của những trò chơi như vậy. Mục 6 tính các đống này cho một số trò chơi nổi tiếng, và tìm thấy tỉ số vàng trong trò chơi Wythoff.

## Mục tiêu

Học xong chương này, bạn có thể:

- gán nhãn các thế của một trò chơi hữu hạn là thế P và thế N, và tìm một nước đi thắng từ một thế N;
- thắng một trò chơi bằng đối xứng hoặc bằng cách ghép cặp các nước đi, và kiểm tra rằng nước đáp trả luôn hợp lệ;
- chứng minh bằng đánh cắp chiến lược rằng người đi trước thắng Chomp và Hex, hoặc không thua một trò chơi như tic-tac-toe;
- giải trò chơi Nim bằng tổng Nim, và tìm một nước đi thắng từ các chữ số nhị phân của các đống;
- tính các giá trị Grundy bằng quy tắc mex, và giải một tổng các trò chơi bằng định lý Sprague-Grundy;
- tìm chu kỳ của một trò chơi trừ, và dùng các giá trị của Kayles và các thế P của trò chơi Wythoff.

## Kiến thức cần có

Bạn cần [[proof-by-induction|quy nạp]] và [[strong-induction|quy nạp mạnh]], [[proof-by-contradiction|chứng minh bằng phản chứng]], [[well-ordering-principle|nguyên lý sắp thứ tự tốt]] và [[base-representation|dạng nhị phân]] của một số tự nhiên. Từ Chương 2, bạn cần [[state-graph|đồ thị trạng thái]] của @def:ivt-state-graph. Mục 2 dùng công thức Euler cho đồ thị phẳng (@thm:euler-formula), và Mục 6 dùng [[golden-ratio|tỉ số vàng]] $\phi$ của @def:golden-ratio.
