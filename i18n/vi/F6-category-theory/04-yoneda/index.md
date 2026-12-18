---
title: Bổ đề Yoneda
source: content/F6-category-theory/04-yoneda/index.md
source_hash: "4cdbb39b"
translator: agent
reviewed_by: ""
---

Một vật của một phạm trù không có bên trong. Một tập có các phần tử và một nhóm có một bảng nhân, nhưng một vật $X$ của một phạm trù trừu tượng chỉ là một điểm mà các mũi tên đi vào và đi ra. Chương này chỉ ra rằng các mũi tên là đủ. Một vật được xác định, sai khác một đẳng cấu, bởi các cấu xạ đi vào nó từ mọi vật, kể cả chính nó. @fig:yon-cayley vẽ ý tưởng này cho một nhóm, và khi đó nó là định lý Cayley.

::: figure fig:yon-cayley {fig=f6-yon-cayley width=0.85}
Nhóm $S_3$, với $s = (1\,2)$ và $t = (1\,2\,3)$, tác động lên sáu phần tử của chính nó bằng phép nhân trái. Bên trái: hoán vị $h \mapsto s h$. Bên phải: hoán vị $h \mapsto t h$. Mỗi phần tử là một hoán vị của sáu phần tử, như trong định lý Cayley. Chương trình tính cả sáu hoán vị, và kiểm tra rằng $g \mapsto (h \mapsto g h)$ là một đồng cấu đơn ánh $S_3 \to S_6$ và rằng mỗi phép nhân trái giao hoán với mỗi phép nhân phải.
:::

Các cấu xạ đi vào $X$ tạo thành một hàm tử $\operatorname{Hom}(-, X)$ từ phạm trù đối đến $\mathsf{Set}$, tức một tiền bó. Bổ đề Yoneda nói rằng một phép biến đổi tự nhiên từ $\operatorname{Hom}(-, X)$ đến một tiền bó $F$ bất kỳ được xác định bởi một phần tử của $F(X)$, và rằng mỗi phần tử cho một phép biến đổi như vậy. Hệ quả đầu tiên là $X \mapsto \operatorname{Hom}(-, X)$ là một hàm tử đầy đủ và trung thành từ một phạm trù nhỏ đến một phạm trù các tiền bó, gọi là phép nhúng Yoneda. Với một nhóm, đó là định lý Cayley. Với một tập sắp thứ tự bộ phận, nó nhúng tập đó vào các tập dưới của nó.

Hệ quả thứ hai là một ngôn ngữ cho các tính chất phổ dụng. Các tập trước đã chứng minh một số tính chất như vậy: nhóm tự do, vành đa thức, trường các thương, vành thương, tích tensor, tích và thương của các không gian. Mỗi tính chất nói rằng một hàm tử nào đó đến $\mathsf{Set}$ đẳng cấu với một hàm tử Hom. Khi đó bổ đề Yoneda chứng minh một lần cho tất cả chúng rằng vật có tính chất đó là duy nhất sai khác đúng một đẳng cấu.

Các mục cuối biến bổ đề thành một phép kiểm tra và một phép tính. Một tiền bó là biểu diễn được đúng khi phạm trù các phần tử của nó có một vật cuối. Trên một phạm trù hữu hạn, một tiền bó là một bảng hữu hạn, và một gói Go tên `yoneda` liệt kê các phép biến đổi tự nhiên bằng tìm kiếm và so sánh số lượng của chúng với bổ đề.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa tiền bó và hàm tử biểu diễn được, và chỉ ra rằng tập lũy thừa, các tập mở, các phần tử khả nghịch của một vành và tập nền của một nhóm là biểu diễn được;
- phát biểu và chứng minh bổ đề Yoneda, và nói song ánh trong bổ đề tự nhiên theo nghĩa nào;
- chứng minh rằng phép nhúng Yoneda là đầy đủ và trung thành, và đọc định lý Cayley và phép nhúng tập dưới của một tập sắp thứ tự bộ phận như hai trường hợp riêng của nó;
- viết một tính chất phổ dụng dưới dạng một phép biểu diễn, và chứng minh rằng một vật biểu diễn là duy nhất sai khác một đẳng cấu duy nhất;
- dựng phạm trù các phần tử của một tiền bó, và dùng nó để xác định tiền bó đó có biểu diễn được hay không;
- tính các phép biến đổi tự nhiên giữa các tiền bó trên một phạm trù hữu hạn, và kiểm tra số lượng mà bổ đề cho.

## Kiến thức cần có

Từ Chương 1, bạn cần [[category|phạm trù]], [[hom-set|tập hom]], phạm trù của một [[preorder|tiền thứ tự]], [[opposite-category|phạm trù đối]] và [[small-category|phạm trù nhỏ]]. Từ Chương 2, bạn cần [[contravariant-functor|hàm tử phản biến]], [[hom-functor|hàm tử Hom]], [[fully-faithful-functor|hàm tử đầy đủ và trung thành]], [[natural-transformation|phép biến đổi tự nhiên]], [[natural-isomorphism|đẳng cấu tự nhiên]] và [[functor-category|phạm trù hàm tử]]. Từ Chương 3, bạn cần [[equivalence-of-categories|tương đương phạm trù]]. Từ A3, bạn cần [[group-action|tác động nhóm]] và định lý Cayley (A3, Chương 4), và [[free-group|nhóm tự do]] (A3, Chương 11). Từ A4, bạn cần [[ring-unit|phần tử khả nghịch của vành]] (A4, Chương 1), [[quotient-ring|vành thương]] (A4, Chương 2), [[field-of-fractions|trường các thương]] (A4, Chương 3) và [[polynomial-ring|vành đa thức]] (A4, Chương 5). Từ A2, bạn cần [[dual-space|không gian đối ngẫu]] (A2, Chương 3) và [[tensor-product|tích tensor]] (A2, Chương 11). Từ G1, bạn cần [[topology|tôpô]], [[sierpinski-space|không gian Sierpiński]] (G1, Chương 1), cùng [[product-topology|tôpô tích]] và [[quotient-topology|tôpô thương]] (G1, Chương 3).
