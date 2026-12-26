---
title: Định lý nhất quán của Mac Lane
source: content/F14-monoidal-categories/02-coherence/index.md
source_hash: "e09e0da7"
translator: agent
reviewed_by: ""
---

Có 14 cách đặt dấu ngoặc cho năm nhân tử, và các phép kết hợp dẫn từ cách này sang cách khác. @fig:mlch-associahedron cho thấy tất cả. Có chín đường đi, bắt đầu ở từ $(((ab)c)d)e$ bên trái và kết thúc ở từ $a(b(c(de)))$ bên phải. Chúng có cho cùng một đẳng cấu không?

::: figure fig:mlch-associahedron {fig=f14-mlch-associahedron width=0.95}
14 cách đặt dấu ngoặc cho năm nhân tử và 21 bước giữa chúng, vẽ trên mặt phẳng. Tám mặt nằm bên trong, và mặt thứ chín là hình vuông bên ngoài. Hai đường đi từ $(((ab)c)d)e$ tới $a(b(c(de)))$ được đánh dấu: đường nét liền có ba bước, đường nét đứt có sáu bước. Mặt ghi chữ p là một ngũ giác, và mặt ghi chữ s là một hình vuông.
:::

Với bốn nhân tử có hai đường đi, và tiên đề ngũ giác nói rằng chúng cho cùng một đẳng cấu. Không tiên đề nào nói về năm nhân tử. Định lý của Mac Lane nói rằng hai tiên đề đã có là đủ cho mọi trường hợp này. Hai đẳng cấu lập từ $\alpha$, $\lambda$ và $\rho$ bằng nhau nếu chúng bắt đầu ở cùng một từ và kết thúc ở cùng một từ. Đó là lý do ta được phép viết $A \otimes B \otimes C$ không có dấu ngoặc, và cả tập sách này dùng cách viết đó.

F6 phát biểu định lý và chỉ chứng minh một phần của nó (@thm:mcc-coherence). Ở đây ta chứng minh trọn vẹn. Chứng minh không đi theo các đường đi trong hình. Với mỗi phạm trù monoidal, @sec:mlch-cayley và @sec:mlch-strictification dựng một phạm trù tương đương trong đó $\alpha$, $\lambda$ và $\rho$ là các ánh xạ đồng nhất. Ý tưởng là định lý Cayley cho các nhóm: một vật $A$ được thay bằng phép toán "nhân với $A$ từ bên trái", và các phép toán hợp thành mà không cần dấu ngoặc. @sec:mlch-coherence đưa kết quả trở lại.

@sec:mlch-limits có các biểu đồ trông như những trường hợp của định lý mà lại không giao hoán. Hai mục cuối nói về các hàm tử monoidal, về chứng minh đi theo hình vẽ, và về chứng minh mà Lean dùng. Một chương trình Go liệt kê các cách đặt dấu ngoặc và các đường đi.

## Mục tiêu

Sau chương này, bạn có thể:

- viết dãy chữ và dạng chuẩn của một từ có dấu ngoặc, và quyết định xem một biểu đồ có là hình thức không;
- dựng một phạm trù monoidal ngặt tương đương với một phạm trù cho trước;
- chứng minh định lý nhất quán, và dùng nó để chứng minh một đẳng thức giữa các cấu xạ hình thức trong một dòng;
- nêu các biểu đồ gồm các phép kết hợp mà không giao hoán, và nói vì sao định lý không áp dụng được;
- chứng minh rằng một phạm trù monoidal không nhất thiết tương đương với một phạm trù vừa ngặt vừa là phạm trù khung;
- so sánh các ánh xạ từ $F(A) \otimes F(B) \otimes F(C)$ tới $F(A \otimes B \otimes C)$ cho một hàm tử monoidal $F$;
- tìm đường đi ngắn nhất và đường đi dài nhất giữa hai cách đặt dấu ngoặc.

## Kiến thức cần có

Bạn cần các tiên đề của một [[monoidal-category|phạm trù monoidal]] (@def:mcc-monoidal) và các [[monoidal-functor|hàm tử monoidal]] (@def:mcc-monoidal-functor) trong F6, cùng với các [[natural-transformation|phép biến đổi tự nhiên]] và các [[equivalence-of-categories|tương đương]] (@thm:eqv-criterion). Từ Chương 1, bạn cần ba đẳng thức của @thm:mnct-kelly, các phép biến đổi tự nhiên monoidal (@def:mnct-monoidal-transformation), và các không gian phân bậc với một đối chu trình trong @prop:mnct-z2.
