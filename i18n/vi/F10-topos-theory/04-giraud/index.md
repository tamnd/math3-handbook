---
title: "Định lý Giraud"
source: content/F10-topos-theory/04-giraud/index.md
source_hash: "276e38fe"
translator: agent
reviewed_by: ""
---

Các tập hợp, các đồ thị và các bó trên đường thẳng đạt hai phép thử. Một ánh xạ vào một tổng chia nguồn của nó thành các phần, và một thương là thương theo các cặp mà nó đồng nhất. Các nhóm abel không đạt phép thử thứ nhất, còn các không gian không đạt phép thử thứ hai. @fig:gira-opening ghi lại các kết quả này. Định lý Giraud nói rằng hai phép thử ấy, cùng với các giới hạn hữu hạn và một tập các vật sinh, đặc trưng cho các topos Grothendieck.

::: figure fig:gira-opening {fig=f10-gira-opening width=0.95}
Năm phạm trù và hai phép thử. Mỗi hàng là một phạm trù và mỗi cột là một phép thử: các tổng có rời và ổn định không, và mỗi toàn cấu có là thương theo cặp hạt nhân của nó không. Một dấu tô đặc là đạt, một dấu chéo là không đạt. Các tập hợp, các đồ thị và các bó trên đường thẳng đạt cả hai, các nhóm abel không đạt phép thử về tổng, và các không gian không đạt phép thử về thương. Chương trình kiểm tra phép thử về tổng cho các tập hợp và các đồ thị trên các ví dụ nhỏ, và tính chỗ không đạt của các nhóm abel bằng đường chéo của $\mathbb{Z}/3 \oplus \mathbb{Z}/3$.
:::

Mục 4.2 và 4.3 phát biểu hai phép thử thành các điều kiện về tổng và về thương, và chứng minh chúng cho các bó. Mục 4.4 thêm điều kiện về kích thước, đó là một tập sinh. Mục 4.5 và 4.6 chứng minh định lý. Site là phạm trù con đầy trên các vật sinh, với các sàng toàn cấu đồng thời làm các phủ, và mỗi bó được dán lại từ các vật sinh. Mục 4.7 rút ra những ứng dụng đầu tiên: các hàm tử biểu diễn được, các liên hợp phải và các phạm trù lát cắt. Mục 4.8 tìm các topos đến từ các khung, và Mục 4.9 chỉ ra rằng sáu phạm trù quen thuộc không phải là topos.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định xem các tổng của một phạm trù có rời và ổn định không;
- tính các cặp hạt nhân và các thương, và kiểm tra xem một quan hệ tương đương có hữu hiệu không;
- trình bày một vật của một topos dưới dạng một thương của một tổng các vật sinh;
- phát biểu định lý Giraud cùng các điều kiện về kích thước của nó, và dựng site từ một tập sinh;
- chứng minh rằng một hàm tử đi ra từ một topos và bảo toàn các đối giới hạn thì có một liên hợp phải, và rằng các phạm trù lát cắt là các topos;
- chỉ ra một điều kiện không thỏa mãn cho các nhóm abel, các không gian, các không gian Hausdorff compact, các tập hữu hạn, các tập sắp thứ tự bộ phận và các phạm trù nhỏ.

## Kiến thức cần có

Bạn cần Chương 3: các giới hạn và các đối giới hạn của các bó và tính ổn định của chúng (@prop:shfs-limits-colimits), phép bó hóa (@thm:shfs-sheafification), các toàn cấu bó (@thm:shfs-epi), các bó con (@prop:shfs-subsheaves), bổ đề so sánh (@thm:shfs-comparison) và các topos Grothendieck (@def:shfs-grothendieck-topos). Từ Chương 2 bạn cần các tôpô và các bó (@def:gtop-topology, @def:gtop-sheaf), các khung và tôpô hợp (@def:gtop-frame, @prop:gtop-join-topology) và tôpô chính tắc (@thm:gtop-canonical). Từ Chương 1 bạn cần các phạm trù lát cắt của các phạm trù tiền bó (@thm:pshf-slice) và các sàng (@def:pshf-sieve). Từ F6 bạn cần các tích thớ (@def:lim-pullback, @prop:lim-pasting), các vật con (@def:aft-subobject, @def:aft-well-powered), định lý hàm tử liên hợp đặc biệt (@thm:aft-special), các phép liên hợp từ các mũi tên phổ dụng (@thm:adj-universal-arrows) và tiêu chuẩn cho một tương đương (@thm:eqv-criterion).
