---
title: Phạm trù monoidal bện, phạm trù monoidal đối xứng và nhóm bện
source: content/F14-monoidal-categories/05-braided-categories/index.md
source_hash: "c1178dc3"
translator: agent
reviewed_by: ""
---

Hãy đổi chỗ hai nhân tử của một tích tensor, $v \otimes w \mapsto w \otimes v$, rồi đổi chỗ chúng lần nữa. Bạn trở về đúng chỗ xuất phát. Bây giờ hãy lấy hai sợi dây treo cạnh nhau trên một thanh ngang. Đặt sợi bên trái vắt lên trên sợi bên phải, rồi làm như vậy một lần nữa với sợi dây lúc này đang ở bên trái. Mỗi đầu dưới lại ở đúng chỗ cũ của nó. Hai sợi dây có trở lại thành hai sợi song song không?

::: figure fig:brcr-double-swap {fig=f14-brcr-double-swap width=0.95}
Ba hình có hai sợi, đọc từ trên xuống dưới. Bên trái: một chỗ giao cắt, trong đó sợi đi từ góc trên bên trái nằm trên sợi kia. Ở giữa: chỗ giao cắt nghịch đảo, trong đó sợi đi từ góc trên bên trái nằm dưới. Bên phải: chỗ giao cắt của hình thứ nhất, làm hai lần. Mỗi sợi kết thúc ở vị trí nơi nó bắt đầu, nhưng hai sợi quấn quanh nhau.
:::

Câu trả lời là không, như phần bên phải của @fig:brcr-double-swap cho thấy. Một phép bện là một quy tắc dời một vật vượt qua một vật khác. Nếu hai lần dời luôn triệt tiêu nhau thì phép bện là một phép đối xứng, và một hình chỉ cần nói sợi nào kết thúc ở đâu. Nếu chúng không triệt tiêu nhau thì hình còn phải nói sợi nào nằm phía trước. Khi đó hình là một *bện*, và các bện có $n$ sợi lập thành một nhóm.

Kết quả chính của chương này là một định lý nhất quán. Nó nói khi nào hai công thức dời cùng những nhân tử ấy cho cùng một cấu xạ. Với một phép bện, ta so sánh hai bện; với một phép đối xứng, ta so sánh hai hoán vị.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm mọi phép bện trên các không gian vectơ phân bậc, và xác định phép nào trong số đó là phép đối xứng;
- tính toán với các bện dưới dạng từ, và phân biệt hai bện bằng hoán vị, bằng các ma trận $2 \times 2$ và bằng tác động lên một nhóm tự do;
- chứng minh rằng nhóm đối xứng được cho bởi các phép đổi chỗ hai vị trí kề nhau và ba loại quan hệ;
- xác định xem hai hợp thành của các phép bện có bằng nhau trong mỗi phạm trù monoidal bện, hoặc trong mỗi phạm trù monoidal đối xứng, hay không;
- làm việc với các vị nhóm giao hoán trong một phạm trù đối xứng, có dấu và không có dấu;
- xác định xem một tích tensor có phải là một tích trong phạm trù hay không, bằng cách hỏi xem có một ánh xạ sao chép tự nhiên hay không;
- dựng tâm Drinfeld của một phạm trù monoidal và mô tả nó cho các không gian phân bậc.

## Kiến thức cần có

Bạn cần định nghĩa của phạm trù monoidal [[braided-monoidal-category|bện]] và của phạm trù monoidal [[symmetric-monoidal-category|đối xứng]] (@def:mcc-braided) và quy tắc dấu (@prop:mcc-graded-symmetric) từ F6. Từ tập sách này bạn cần các không gian phân bậc (@def:mnct-graded, @prop:mnct-z2), định lý nhất quán (@thm:mlch-coherence) và các đối vị nhóm (@def:hpfm-comonoid). Từ A3 ta dùng [[group-presentation|trình bày nhóm]] (@def:pres-presentation) và [[free-group|nhóm tự do]]. Hai mục cuối dùng các ma trận ngẫu nhiên (@def:stochastic-matrix) và các biểu diễn của nhóm hữu hạn (@thm:rgal-modules).
