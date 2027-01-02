---
title: "Trò chơi Bayes"
source: content/C21-game-theory/06-bayesian-games/index.md
source_hash: "96488d4d"
translator: agent
reviewed_by: ""
---

Trong các trò chơi của các Chương 1 đến 4, mỗi người chơi biết các hàm lợi ích của mọi người chơi. Trong nhiều trò chơi, điều này sai. Một người đấu giá biết bức tranh đáng giá bao nhiêu đối với cô, nhưng không biết nó đáng giá bao nhiêu đối với những người đấu giá khác. Một hãng biết chi phí của chính nó, nhưng không biết chi phí của đối thủ. Một người lao động biết năng lực của chính cô, còn người sử dụng lao động thì không biết. Ý tưởng của Harsanyi xử lý mọi trường hợp này bằng một công cụ. Mỗi người chơi có một kiểu, chứa những gì cô biết riêng. Các kiểu được rút ra theo một phân phối xác suất mà mọi người chơi đều biết, gọi là tiên nghiệm chung. Một chiến lược là một kế hoạch cho một hành động với mỗi kiểu. Một cân bằng là một bộ các kế hoạch như vậy, trong đó mỗi kiểu của mỗi người chơi phản ứng tốt nhất với các kế hoạch của những người khác, với các niềm tin mà kiểu của cô cho bằng xác suất có điều kiện. @fig:bayg-opening cho thấy ví dụ đầu tiên của chương: hai cuộc đấu giá với hai người đấu giá.

::: figure fig:bayg-opening {fig=c21-bayg-opening width=0.9}
Hai người đấu giá có các giá trị rút đều từ $[0, 1]$. Trái: các giá đặt cân bằng theo giá trị, giá đặt $v$ trong đấu giá giá thứ hai và giá đặt $v/2$ trong đấu giá giá thứ nhất. Phải: lợi ích kỳ vọng $(v - b)\min(2b, 1)$ của một người đấu giá có giá trị $v$ trong đấu giá giá thứ nhất, khi người đấu giá kia đặt một nửa giá trị của cô, với $v = 0.5$ và $v = 0.8$. Với $b \le \frac12$, nó là @eq:bayg-opening-payoff. Các chấm đánh dấu các cực đại tại $b = v/2$.
:::

Chương có ba phần. Các Mục 6.1 đến 6.3 cho mô hình: các trò chơi Bayes, các cân bằng của chúng và định lý nói rằng chúng tồn tại, và ngôn ngữ của tri thức, trong đó một sự kiện là tri thức chung. Định lý Aumann nói rằng hai người chơi có một tiên nghiệm chung không thể đồng ý là bất đồng. Các Mục 6.4 và 6.5 xét các cuộc đấu giá có giá trị riêng. Trong đấu giá giá thứ hai, đặt giá bằng giá trị là một chiến lược trội; trong đấu giá giá thứ nhất, cân bằng đối xứng có một công thức chính xác, và hai cuộc đấu giá cho người bán cùng một doanh thu kỳ vọng. Các Mục 6.6 đến 6.8 cho ba ứng dụng của thông tin riêng. Trong ứng dụng thứ nhất, các cân bằng hỗn hợp là giới hạn của các cân bằng thuần của các trò chơi có các cú sốc riêng nhỏ. Trong ứng dụng thứ hai, nhiễu nhỏ chọn ra một cân bằng duy nhất của một trò chơi phối hợp. Trong ứng dụng thứ ba, các trò chơi phát tín hiệu, một người chơi có thông tin đi trước và người chơi kia học được từ hành động đó.

## Mục tiêu

Sau chương này bạn có thể:

- viết một trò chơi có thông tin riêng thành một trò chơi Bayes, và tìm các cân bằng của nó qua các phản ứng tốt nhất của mỗi kiểu;
- chứng minh rằng một trò chơi Bayes hữu hạn có một cân bằng;
- tính các toán tử tri thức và phân hoạch thô chung của hai phân hoạch, quyết định xem một biến cố có là tri thức chung không, và chứng minh định lý đồng thuận;
- chứng minh rằng đặt giá bằng giá trị là trội yếu trong đấu giá giá thứ hai, và suy ra cân bằng đối xứng của đấu giá giá thứ nhất cùng doanh thu của nó;
- tìm cân bằng thuần của một trò chơi có các cú sốc lợi ích riêng nhỏ, và thấy cân bằng hỗn hợp của trò chơi không có cú sốc là giới hạn của nó;
- thực hiện phép loại bỏ lặp trong một trò chơi toàn cục và chứng minh rằng nó chỉ để lại một chiến lược ngưỡng;
- liệt kê các cân bằng tách và các cân bằng gộp của một trò chơi phát tín hiệu, cùng các niềm tin ngoài đường đi của ván.

## Kiến thức cần có

Từ Chương 1 bạn cần các trò chơi dạng chiến lược, các chiến lược hỗn hợp và lợi ích của chúng, các phản ứng tốt nhất và các cân bằng Nash, và phép loại bỏ lặp các chiến lược bị trội (@def:sgam-strategic-game, @def:sgam-mixed-extension, @prop:sgam-multilinear, @def:sgam-best-response, @def:sgam-nash-equilibrium, @def:sgam-dominated). Từ Chương 3 bạn cần định lý Nash (@thm:nfix-nash). Từ P1 bạn cần xác suất có điều kiện, công thức xác suất toàn phần và quy tắc Bayes (@def:conditional-probability, @thm:total-probability, @thm:bayes), kỳ vọng và phân phối chuẩn. Từ F1 bạn cần các phân hoạch của một tập. Các Mục 6.4 và 6.5 dùng tích phân từng phần và định lý Fubini cho các hàm liên tục trên một hình vuông.

Các người chơi cực đại hóa lợi ích của mình, và "cân bằng" có nghĩa là cân bằng Nash, trừ khi một loại khác được nêu tên. Chương 5 xét các trò chơi dạng mở rộng, tính hoàn hảo trò chơi con và cân bằng tuần tự. Chương này không dùng chúng: @sec:bayg-signaling định nghĩa đầy đủ những gì nó cần cho các trò chơi phát tín hiệu.
