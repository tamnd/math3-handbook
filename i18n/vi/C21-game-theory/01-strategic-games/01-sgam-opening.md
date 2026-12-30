---
title: "Ba trò chơi nhỏ"
source: content/C21-game-theory/01-strategic-games/01-sgam-opening.md
source_hash: "3658885c"
translator: agent
reviewed_by: ""
---

Mỗi trò chơi của mục này có hai người chơi, và mỗi người chơi có hai chiến lược. Người chơi hàng chọn một hàng và người chơi cột chọn một cột, cùng một lúc. Trong mỗi ô, số thứ nhất là lợi ích của người chơi hàng và số thứ hai là lợi ích của người chơi cột. Một lợi ích đo mức độ một người chơi ưa thích kết cục, và mỗi người chơi muốn một lợi ích lớn.

## Thế lưỡng nan của người tù

Hai nghi phạm ngồi ở hai phòng riêng. Mỗi người có thể im lặng, mà ta gọi là $C$ (hợp tác với nghi phạm kia), hoặc thú tội, mà ta gọi là $D$ (phản bội).

|  | $C$ | $D$ |
| --- | --- | --- |
| $C$ | $(3, 3)$ | $(0, 5)$ |
| $D$ | $(5, 0)$ | $(1, 1)$ |

Hãy xét người chơi hàng. Nếu người chơi cột chơi $C$, thì $D$ cho $5$ và $C$ cho $3$. Nếu người chơi cột chơi $D$, thì $D$ cho $1$ và $C$ cho $0$. Vậy với người chơi hàng, $D$ tốt hơn trước mỗi chiến lược của người chơi kia. Trò chơi đối xứng, nên $D$ cũng tốt hơn với người chơi cột. Hai người chơi suy nghĩ theo cách này sẽ chơi $(D, D)$ và mỗi người được $1$, nhưng $(C, C)$ cho mỗi người $3$.

Đây là **thế lưỡng nan của người tù**: mỗi người chơi có một chiến lược tốt hơn chiến lược kia trước mọi lựa chọn của đối thủ, và khi cả hai cùng chơi nó, cả hai đều tồi hơn so với tại $(C, C)$. Trò chơi này là mô hình của nhiều tình huống: hai hãng có thể giữ giá cao hoặc giảm giá, hai nước có thể giải trừ quân bị hoặc vũ trang, hai người cùng chia một khoản chi phí.

## Trận chiến giới tính

Hai người bạn muốn gặp nhau vào buổi tối, ở nhà hát opera $O$ hoặc ở một trận bóng đá $F$. Người chơi hàng thích opera hơn, người chơi cột thích trận bóng hơn, và cả hai đều thích gặp nhau hơn là một buổi tối không có người kia.

|  | $O$ | $F$ |
| --- | --- | --- |
| $O$ | $(2, 1)$ | $(0, 0)$ |
| $F$ | $(0, 0)$ | $(1, 2)$ |

Ở đây không chiến lược nào tốt hơn trước mọi lựa chọn: $O$ là câu trả lời tốt hơn cho $O$, và $F$ là câu trả lời tốt hơn cho $F$. Các bộ chiến lược $(O, O)$ và $(F, F)$ ổn định: tại mỗi bộ đó, một người chơi đổi chiến lược của mình trong khi người kia giữ nguyên thì bị thiệt. Nhưng trò chơi không cho các người chơi biết phải chọn bộ nào trong hai bộ đó.

## Trò khớp đồng xu

Mỗi người chơi đưa ra một đồng xu, với mặt ngửa $H$ hoặc mặt sấp $T$ ở trên. Người chơi hàng thắng một đơn vị khi hai đồng xu trùng mặt, và người chơi cột thắng một đơn vị khi chúng khác mặt.

|  | $H$ | $T$ |
| --- | --- | --- |
| $H$ | $(1, -1)$ | $(-1, 1)$ |
| $T$ | $(-1, 1)$ | $(1, -1)$ |

Không bộ chiến lược nào ổn định. Tại $(H, H)$ người chơi cột được lợi khi đổi sang $T$, tại $(H, T)$ người chơi hàng được lợi khi đổi sang $T$, và cứ thế vòng quanh bốn ô. @fig:sgam-opening cho thấy ba trò chơi với các phản ứng tốt nhất được đánh dấu.

Giả sử người chơi hàng tin rằng người chơi cột đưa ra mặt ngửa với xác suất $q$. Khi đó $H$ cho người đó lợi ích kỳ vọng $q - (1 - q) = 2q - 1$, và $T$ cho $1 - 2q$. Nếu $q > \frac12$ người đó thích $H$ hơn, và nếu $q < \frac12$ người đó thích $T$ hơn. Chỉ có $q = \frac12$ làm cho người đó không ưu tiên ngặt bên nào. Cùng phép tính đó đúng với người chơi cột. Vậy nếu mỗi người chơi tung đồng xu một cách công bằng, thì không người chơi nào có lý do để đổi. Cặp chiến lược ngẫu nhiên này là cân bằng đầu tiên trong các chiến lược hỗn hợp của cuốn sách.

## Câu hỏi

Một người chơi duy lý nên làm gì trong một trò chơi, và những bộ chiến lược nào có thể bền vững? Chương này cho hai câu trả lời. Câu trả lời thứ nhất loại bỏ các chiến lược tồi hơn một chiến lược khác trước mọi lựa chọn của đối thủ; trong thế lưỡng nan của người tù, nó chỉ để lại $(D, D)$. Câu trả lời thứ hai là cân bằng Nash, một bộ chiến lược mà tại đó không người chơi nào được lợi khi chỉ đổi chiến lược của riêng mình. Nó cho $(D, D)$ trong thế lưỡng nan của người tù, ba cân bằng trong trận chiến giới tính, và các đồng xu công bằng trong trò khớp đồng xu. @sec:sgam-dominance và @sec:sgam-nash cho thấy hai câu trả lời ăn khớp với nhau như thế nào.

::: check chk:sgam-opening
1. Trong thế lưỡng nan của người tù, đổi các lợi ích tại $(C, D)$ thành $(2, 5)$ và tại $(D, C)$ thành $(5, 2)$. Với người chơi hàng, $D$ có còn tốt hơn trước mỗi chiến lược của người chơi cột không?
2. Trong trò khớp đồng xu, người chơi hàng đưa ra mặt ngửa với xác suất $p$ và người chơi cột với xác suất $q$, một cách độc lập. Tìm lợi ích kỳ vọng của người chơi hàng.
3. Trong trận chiến giới tính, người chơi cột đến trận bóng với xác suất $\frac34$. Nơi nào cho người chơi hàng lợi ích kỳ vọng lớn hơn?
:::
