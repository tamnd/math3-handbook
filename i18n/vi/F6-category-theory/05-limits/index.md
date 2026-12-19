---
title: Giới hạn và đối giới hạn
source: content/F6-category-theory/05-limits/index.md
source_hash: "ac18b062"
translator: agent
reviewed_by: ""
---

Các tập trước đã dựng nhiều vật theo cùng một công thức. Tích của hai nhóm, tích của hai không gian và giao của hai tập con, mỗi cái đều là vật tốt nhất có các ánh xạ đến các mảnh. Hợp rời của các tập, thương của một nhóm theo một nhóm con chuẩn tắc và tổng nêm của hai đường tròn, mỗi cái đều là vật tốt nhất có các ánh xạ đi từ các mảnh. @fig:lim-pushout vẽ ví dụ cuối cùng: hai đường tròn và một điểm, được dán lại thành hình số tám.

::: figure fig:lim-pushout {fig=f6-lim-pushout width=0.7}
Tổng nêm của hai đường tròn như một đối tích thớ của các không gian. Một điểm đi đến điểm gốc của mỗi đường tròn, và đối tích thớ dán hai đường tròn tại điểm đó, cho ra hình số tám $S^1 \vee S^1$. Chương trình mô hình hóa mỗi đường tròn bằng một đồ thị chu trình có $n$ đỉnh và $n$ cạnh. Nó dán các tập đỉnh bằng union-find. Với $n = 3, \dots, 12$, nó kiểm tra rằng có $2n - 1$ đỉnh, rằng đỉnh được dán có bậc $4$, và rằng số đỉnh trừ số cạnh bằng $-1$.
:::

Chương này đặt một tên chung cho công thức đó. Một biểu đồ trong một phạm trù là một hàm tử từ một phạm trù nhỏ, gọi là hình dạng của nó. Một giới hạn của biểu đồ là vật phổ dụng có một họ tương thích các cấu xạ đi từ nó đến biểu đồ, và một đối giới hạn là vật phổ dụng có một họ tương thích các cấu xạ đi từ biểu đồ đến nó. Với hình dạng gồm hai vật và không có mũi tên nào, giới hạn là tích và đối giới hạn là đối tích. Với hai mũi tên song song, chúng là bộ cân bằng và bộ đối cân bằng. Với hai mũi tên đi vào một vật, giới hạn là tích thớ, và với hai mũi tên đi ra từ một vật, đối giới hạn là đối tích thớ.

Theo Chương 4, một giới hạn là một biểu diễn của hàm tử các nón, nên nó là duy nhất sai khác đúng một đẳng cấu tương thích với các phép chiếu. Mọi giới hạn đều là một bộ cân bằng của hai ánh xạ giữa các tích, nên một phạm trù có tích và bộ cân bằng thì có mọi giới hạn. Tập, nhóm, vành, môđun và không gian có mọi giới hạn và mọi đối giới hạn. Trường và nhiều phạm trù khác thì không.

Các mục cuối hỏi những hàm tử nào bảo toàn giới hạn. Hàm tử $\operatorname{Hom}(X, -)$ bảo toàn mọi giới hạn, và hàm tử quên từ nhóm đến tập bảo toàn giới hạn nhưng không bảo toàn đối tích. Các đối giới hạn trên các hình dạng lọc, chẳng hạn hợp của một xích, hành xử tốt trong tập: chúng giao hoán với các giới hạn hữu hạn. Một gói Go `finlim` tính giới hạn và đối giới hạn của các biểu đồ hữu hạn gồm các tập hữu hạn, và kiểm tra các tính chất phổ dụng bằng cách thử mọi nón.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các vật cuối và vật đầu, các tích và các đối tích trong tập, nhóm, nhóm abel, vành, không gian vectơ, không gian tôpô và tập sắp thứ tự bộ phận;
- tính bộ cân bằng, bộ đối cân bằng, tích thớ và đối tích thớ, và dùng bổ đề dán cho tích thớ;
- định nghĩa giới hạn và đối giới hạn của một biểu đồ, chứng minh rằng một giới hạn là duy nhất sai khác một đẳng cấu duy nhất, và tính giới hạn của các tập dưới dạng các họ tương thích;
- dựng mọi giới hạn từ tích và bộ cân bằng, và quyết định xem một phạm trù có đầy đủ hay không;
- quyết định xem một hàm tử có bảo toàn, phản ánh hay tạo một giới hạn hay không, và tính giới hạn trong một phạm trù hàm tử tại từng vật;
- tính các đối giới hạn lọc của tập, và chứng minh rằng trong tập chúng giao hoán với các giới hạn hữu hạn;
- tính giới hạn và đối giới hạn của các biểu đồ hữu hạn gồm các tập hữu hạn bằng một chương trình, và thử xem một nón có tính chất phổ dụng hay không.

## Kiến thức cần có

Từ Chương 1, bạn cần [[category|phạm trù]], [[monomorphism|đơn cấu]], phạm trù của một [[preorder|tiền thứ tự]], [[opposite-category|phạm trù đối]], nguyên lý đối ngẫu và [[discrete-category|phạm trù rời rạc]]. Từ Chương 2, bạn cần [[functor|hàm tử]], [[forgetful-functor|hàm tử quên]], [[hom-functor|hàm tử Hom]], [[natural-transformation|phép biến đổi tự nhiên]] và [[functor-category|phạm trù hàm tử]]. Từ Chương 4, bạn cần [[representable-functor|hàm tử biểu diễn được]], [[universal-element|phần tử phổ dụng]] và tính duy nhất của một biểu diễn. Từ A3, bạn cần [[direct-product|tích trực tiếp]] (A3, Chương 7), [[quotient-group|nhóm thương]] (A3, Chương 3) và [[group-presentation|phép trình bày nhóm]] (A3, Chương 11). Từ A4, bạn cần [[product-ring|tích của các vành]] (A4, Chương 7). Từ G1, bạn cần [[subspace-topology|tôpô con]], [[product-topology|tôpô tích]] và [[quotient-topology|tôpô thương]], [[wedge-sum|tổng nêm]] và [[adjunction-space|không gian dán]] (G1, Chương 3), cùng [[initial-topology|tôpô đầu]] và [[final-topology|tôpô cuối]] (G1, Chương 2). Từ F1, bạn cần [[quotient-set|tập thương]] và [[least-upper-bound|cận trên nhỏ nhất]] (F1, Chương 6).
