---
title: "Đồng luân, tương đương và kiểu co rút được"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/index.md
source_hash: "2db47d5d"
translator: agent
reviewed_by: ""
---

Lý thuyết đồng luân coi hai hình là như nhau khi có ánh xạ theo cả hai chiều và mỗi hợp thành đều biến dạng được về ánh xạ đồng nhất. Trong lý thuyết kiểu, một phép biến dạng là một đồng luân, tức một họ đường. Chương này hỏi dữ liệu nào làm cho một ánh xạ giữa các kiểu trở thành một tương đương. Chương đưa ra ba câu trả lời và biến mỗi câu trả lời thành hai câu trả lời kia. Trên đường đi, chương nghiên cứu các kiểu co rút được, các thớ đồng luân của ánh xạ, các họ ánh xạ và các tích thớ. @fig:eqvt-letters cho thấy câu hỏi này trong mặt phẳng: các chữ cái in hoa chia thành ba nhóm theo hình dạng.

::: figure fig:eqvt-letters {fig=f11-eqvt-letters width=0.85}
26 chữ cái in hoa vẽ bằng các nét, chia thành ba nhóm. Các chữ của nhóm thứ nhất không có lỗ và co lại thành một điểm. Các chữ của nhóm thứ hai có một lỗ và biến dạng được thành một đường tròn. Chữ B có hai lỗ. Chương trình đếm số lỗ của mỗi chữ bằng số chu trình độc lập trong đồ thị các nét của nó.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- hợp thành các đồng luân với các ánh xạ, và dùng tính tự nhiên của một đồng luân để đổi một đồng luân của một nghịch đảo sao cho một luật tam giác đúng;
- dùng một tâm và một phép co rút để chứng minh rằng một kiểu là co rút được, và dùng các cái co rút cùng các kiểu Σ để có thêm những kiểu co rút được;
- tính các thớ đồng luân, và đi lại giữa các ánh xạ khả nghịch hai phía, các tương đương nửa liên hợp và các ánh xạ có thớ co rút được, cùng với dữ liệu mà mỗi bước tạo ra;
- chứng minh rằng các tương đương thỏa mãn quy tắc hai trong ba, tác động lên $\Sigma$, $+$ và các đường, và nhận biết được trên các thớ của một họ ánh xạ;
- dùng định lý cơ bản về kiểu đồng nhất để tìm một kiểu đường, và kiểm tra xem một hình vuông gồm các kiểu có phải là một tích thớ đồng luân hay không.

## Kiến thức cần có

Bạn cần Chương 2: [[path-concatenation]] cùng các luật của nó (@def:pths-concatenation, @prop:pths-cancel), các luật của $\mathrm{ap}$ (@prop:pths-ap-laws), các [[homotopy-of-functions|đồng luân]] và tính tự nhiên của chúng (@def:pths-homotopy, @prop:pths-naturality, @cor:pths-homotopy-id), phép vận chuyển (@prop:pths-transport-laws, @thm:pths-transport-paths) và các đường trong các kiểu Σ (@thm:pths-sigma-paths). Từ Chương 1, bạn cần quy nạp đường có gốc (@thm:mltt-based-induction) và đường $h$ của @eq:mltt-h. Từ F7, bạn cần [[contractible-type]] và [[bi-invertible-map]] (@def:idty-contractible, @def:idty-equivalence). Chương này không dùng tiên đề nào. Tính ngoại diên của hàm chỉ xuất hiện như một giả thiết được nêu tên (@sec:mltt-axioms).
