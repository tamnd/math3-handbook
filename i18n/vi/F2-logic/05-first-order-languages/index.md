---
title: Ngôn ngữ bậc nhất và cấu trúc
source: content/F2-logic/05-first-order-languages/index.md
source_hash: "e75587db"
translator: agent
reviewed_by: ""
---

Logic mệnh đề coi một mệnh đề là một khối. Công thức $p \to q$ thấy hai mệnh đề và một phép nối, và không thấy gì bên trong chúng. Toán học cần nhiều hơn thế. Mệnh đề “mỗi số đều có một số lớn hơn” nói về mọi số và về một thứ tự giữa chúng, và chân trị của nó phụ thuộc vào các số mà ta nói tới. Nó đúng với các số tự nhiên cùng thứ tự thông thường của chúng, và sai với bốn số $0, 1, 2, 3$ cùng thứ tự đó. F1 viết nó là $\forall x \, \exists y \, (x < y)$, với các lượng từ của F1, Chương 2. Chương này biến các công thức như vậy thành đối tượng, như Chương 1 đã làm với các công thức mệnh đề, và nó nói chính xác khi nào một công thức đúng trong một tập đối tượng cho trước.

::: figure fig:fol-opening {fig=f2-fol-opening width=0.95}
Một câu, $\forall x \, \exists y \, (x < y)$, được đọc trong ba cấu trúc. Trong các số tự nhiên và trong các số hữu tỉ, mỗi phần tử có một phần tử lớn hơn, nên câu đúng. Trong thứ tự $0 < 1 < 2 < 3$, phần tử $3$ không có phần tử nào lớn hơn, nên câu sai. Xâu giữ nguyên, còn chân trị của nó đổi theo cấu trúc.
:::

@fig:fol-opening cho thấy ý chính của chương. Một công thức là một xâu ký hiệu không tự mang nghĩa, và một cấu trúc cho các ký hiệu một nghĩa. Một câu đúng trong mọi cấu trúc là hằng đúng logic, và một câu suy ra từ một tập tiên đề thì đúng trong mỗi cấu trúc mà ở đó các tiên đề đúng.

Chương có ba phần. @sec:fol-terms và @sec:fol-formulas cố định cú pháp: ngôn ngữ, hạng thức và công thức, tính đọc duy nhất của chúng, và các xuất hiện tự do và ràng buộc của biến. @sec:fol-structures tới @sec:fol-models cho ngữ nghĩa: cấu trúc, định nghĩa của Tarski về sự thỏa mãn, mô hình và hệ quả. @sec:fol-substitution và @sec:fol-isomorphism chứng minh ba công cụ mà các chương sau dùng liên tục: bổ đề thế, tính bất biến của chân lý qua đẳng cấu, và dạng chuẩn tiền tố.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết các hạng thức và công thức của một ngôn ngữ bậc nhất, đọc chúng theo đúng một cách, và tìm các xuất hiện tự do và ràng buộc của mỗi biến;
- mô tả một cấu trúc cho một ngôn ngữ, với miền của nó và nghĩa của mỗi ký hiệu, và cho các cấu trúc hữu hạn bằng bảng và hình vẽ;
- quyết định theo định nghĩa của sự thỏa mãn xem một công thức có đúng trong một cấu trúc dưới một phép gán hay không, và làm việc đó bằng chương trình cho các cấu trúc hữu hạn;
- viết các tính chất như “có đúng ba phần tử” hay “một thứ tự toàn phần” thành câu, và quyết định xem một câu có là hệ quả của các câu khác hay không;
- thế một hạng thức cho một biến mà không bắt biến, và đổi tên các biến ràng buộc;
- dùng đẳng cấu để chỉ ra rằng hai cấu trúc thỏa mãn cùng các câu, và dùng một câu để chỉ ra rằng hai cấu trúc không đẳng cấu;
- đưa mỗi công thức về dạng chuẩn tiền tố.

## Kiến thức cần có

Bạn cần Chương 1 của cuốn sách này: công thức như các xâu, dãy cấu tạo và tính đọc duy nhất (@def:plf-formula, @thm:plf-unique-readability), quy nạp và đệ quy theo công thức (@thm:plf-induction-formulas, @thm:plf-recursion-formulas), phép gán chân trị (@def:plf-truth-assignment) và phép thế (@def:plf-substitution).

Từ F1 bạn cần [[predicate|vị từ]] và hai lượng từ (@def:predicate, @def:universal-quantifier, @def:existential-quantifier), các luật phủ định cho lượng từ (@prop:negate-forall, @prop:negate-exists), [[relation|quan hệ]] và [[function|hàm]] (@def:relation, @def:function). Bạn cũng cần tích Descartes (@def:cartesian-product), các hàm song ánh (@def:bijective), và các thứ tự bộ phận, thứ tự toàn phần và quan hệ tương đương (@def:partial-order, @def:total-order, @def:equivalence-relation). Chương 2 tới Chương 4 không được dùng.
