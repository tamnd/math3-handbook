---
title: "Đối đồng điều của bó theo hàm tử dẫn xuất"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/index.md
source_hash: "57f78c90"
translator: agent
reviewed_by: ""
---

Lấy hai điểm trên đường thẳng xạ ảnh trên một trường $k$, và chọn một giá trị trong $k$ tại mỗi điểm. Có hay không một hàm trên toàn bộ đường thẳng nhận hai giá trị này? Các hàm duy nhất trên toàn bộ đường thẳng là các hằng số. Vậy câu trả lời là “có” chỉ khi hai giá trị bằng nhau. Các cặp giá trị tạo thành mặt phẳng $k^2$, và các hàm chỉ đạt đến đường chéo của mặt phẳng đó (@fig:shfc-missing). Còn thiếu một chiều.

::: figure fig:shfc-missing {fig=g14-shfc-missing width=0.95}
Trái: đường thẳng xạ ảnh với hai điểm $0$ và $\infty$, và một giá trị tại mỗi điểm. Phải: mặt phẳng gồm mọi cặp giá trị $(a, b)$. Các hàm trên toàn bộ đường thẳng cho ta các cặp có $a = b$. Một cặp không nằm trên đường chéo, chẳng hạn $(1, 0)$, không đến từ hàm nào.
:::

Ở gần mỗi điểm thì không có gì trở ngại: mỗi cặp giá trị đều đến từ các hàm trên những tập mở nhỏ. Cản trở nằm ở bước chuyển từ các tập mở nhỏ sang toàn bộ không gian. Đối đồng điều của bó là công cụ đo cản trở này. Công cụ này đặt chiều còn thiếu vào một nhóm $H^1$, và nhóm đó chỉ phụ thuộc vào bó các hàm triệt tiêu tại hai điểm.

A10 đã xây dựng các nhóm $H^i(X, \mathcal{F})$ cho mọi bó nhóm abel trên mọi không gian. Chương này chuẩn bị các nhóm đó cho lược đồ. Các nhóm này hoạt động thế nào đối với các bó môđun? Từ một dãy khớp, bạn tính được những gì? Các nhóm có thể khác không ở những bậc nào? Và một phần tử của $H^1$ trông như thế nào?

## Mục tiêu

Sau chương này bạn có thể:

- viết dãy khớp ứng với một câu hỏi về lát cắt, và nêu tên nhóm quyết định câu hỏi đó;
- dùng các giải thức nội xạ, giải thức nhão và giải thức Godement cho các bó môđun trên một không gian vành;
- đưa một bó có bộ lọc về các tầng của nó, và đưa một lược đồ có các hàm lũy linh về phần rút gọn của nó;
- chuyển đối đồng điều qua một đối giới hạn lọc trên một không gian Noether;
- chứng minh rằng một không gian Noether có số chiều $n$ không có đối đồng điều ở các bậc lớn hơn $n$;
- đọc một lớp trong $H^1$ như một torsor, một mở rộng hoặc một phân thớ đường;
- so sánh đối đồng điều của nguồn và của đích của một cấu xạ bằng các ảnh trực tiếp bậc cao.

## Kiến thức cần có

Từ A10 bạn cần các hàm tử dẫn xuất, đối đồng điều của bó và các dãy Mayer-Vietoris (Chương 4), và các giải thức nội xạ (Chương 3). Bạn cũng cần đối giới hạn lọc của các phức (@prop:lexh-filtered), các hàm tử Ext (Chương 5) và dãy phổ Leray với góc thấp của nó (@thm:grss-leray, @prop:grss-edges). Từ F6 bạn cần bó, thớ của bó và ảnh trực tiếp (Chương 12).

Từ G13 bạn cần các bó môđun (@def:qcoh-module, @prop:qcoh-abelian), các bó tựa mạch lạc (@thm:qcoh-affine), các lược đồ con đóng và iđêan của chúng (@thm:qcoh-closed), các bó $\mathcal{O}(d)$ trên không gian xạ ảnh (@thm:qcoh-sections) và nhóm Picard (@def:lbd-picard, @prop:lbd-transition). Từ A7 bạn cần các không gian bất khả quy, các không gian Noether và số chiều của chúng (Chương 1). Một ví dụ dùng kết quả rằng một đường cong bậc ba trơn không có hàm nào mà cực điểm duy nhất là một cực điểm đơn (@cor:cdiv-one-pole). Các bài tập dùng các môđun xạ ảnh, các môđun nội xạ và phép nâng các lũy đẳng (A6, Chương 3, 7 và 12), và kết quả rằng các môđun phẳng trình bày hữu hạn là xạ ảnh (@prop:flt-projective).
