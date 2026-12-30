---
title: "Toán học đơn trị: nguyên lý đồng nhất cấu trúc"
source: content/F11-homotopy-type-theory/11-structure-identity-principle/index.md
source_hash: "f0ddf4dd"
translator: agent
reviewed_by: ""
---

Trong công việc hằng ngày, một nhà toán học nói “cùng một nhóm” về hai nhóm đẳng cấu, rồi dùng nhóm này thay cho nhóm kia. Lý thuyết tập hợp không đỡ cho thói quen này: hai nhóm đẳng cấu có thể có các phần tử khác nhau, và một phát biểu về nhóm này không nhất thiết đúng với nhóm kia. Với tính đơn trị, thói quen này trở thành một định lý. Chương này định nghĩa các tiền phạm trù, trong đó các vật tạo thành một kiểu và các cấu xạ tạo thành các tập hợp. Chương gọi một tiền phạm trù là đơn trị khi các đường giữa các vật của nó chính là các đẳng cấu của nó. Sau đó chương chứng minh nguyên lý đồng nhất cấu trúc: các cấu trúc thuộc một loại chuẩn trên các vật của một phạm trù đơn trị lại tạo thành một phạm trù đơn trị. Nhóm, vị nhóm, thứ tự bộ phận và không gian tôpô là các ví dụ. @fig:sipr-tables cho thấy bốn bảng của các nhóm có bốn phần tử, ví dụ đầu tiên của chương.

::: figure fig:sipr-tables {fig=f11-sipr-tables width=0.95}
Bốn bảng của các nhóm có bốn phần tử. Bảng $T_1$ là phép cộng modulo $4$, $T_2$ là phép nhân của $1, i, -1, -i$, $T_3$ là phép nhân của $1, 3, 5, 7$ modulo $8$, và $T_4$ là nhóm bốn Klein. Mỗi màu đánh dấu một tên phần tử trong bảng của chính nó. Các bảng $T_1$ và $T_2$ đẳng cấu với nhau, và $T_3$ và $T_4$ cũng vậy.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa một tiền phạm trù, các đẳng cấu của nó và ánh xạ từ các đường giữa các vật tới các đẳng cấu, và chứng minh rằng việc là một đẳng cấu là một mệnh đề;
- quyết định một tiền phạm trù có đơn trị hay không, và chứng minh rằng các tập hợp của một vũ trụ tạo thành một phạm trù đơn trị;
- phát biểu nguyên lý đồng nhất cấu trúc và áp dụng nó cho nhóm, thứ tự bộ phận và các cấu trúc khác, cùng với các tiên đề đơn trị mà mỗi trường hợp dùng;
- chứng minh rằng các hàm tử vào một phạm trù đơn trị tạo thành một phạm trù đơn trị;
- chứng minh rằng một hàm tử đầy đủ và trung thành, toàn ánh trên các vật sai khác một đẳng cấu theo nghĩa tồn tại thuần túy, là một tương đương mà không cần tiên đề chọn nào;
- dựng bổ sung đầy đủ Rezk của một tiền phạm trù từ các tiền bó, và nói nó nằm trong vũ trụ nào.

## Kiến thức cần có

Từ Chương 5, bạn cần các mệnh đề và các tập hợp (@prop:ntyp-prop-characterization, @lem:ntyp-logical-equivalence), [[propositional-extensionality|tính ngoại diên của mệnh đề]] (@prop:ntyp-prop-extensionality), các kiểu con (@prop:ntyp-subtype-paths) và các quy tắc đóng (@thm:ntyp-closure). Bạn cũng cần định lý Hedberg ở dạng @thm:ntyp-relation-set, và kiểu các tập hợp cùng kiểu các nhóm (@thm:ntyp-type-of-types, @ex:ntyp-groups). Từ Chương 4, bạn cần [[univalence-axiom|tính đơn trị]] với các luật của nó (@prop:uafe-ua-laws, @lem:uafe-transport-ua) và [[function-extensionality|tính ngoại diên của hàm]] (@thm:uafe-funext). Từ Chương 3, bạn cần các ánh xạ trên không gian toàn phần (@thm:eqvt-total), phép đổi chỉ số của một kiểu $\Sigma$ (@prop:eqvt-type-formers) và các ánh xạ đồng luân với nhau (@lem:eqvt-homotopic-equivalence). Từ Chương 2, bạn cần các đường trong một kiểu $\Sigma$ (@thm:pths-sigma-paths) và các luật của phép vận chuyển (@prop:pths-transport-laws). Từ Chương 7, bạn cần [[propositional-truncation|phép chặt cụt mệnh đề]] với phép đệ quy của nó (@cor:trnc-recursion) và phép $0$-chặt cụt (@def:trnc-n). Từ A3, bạn cần các [[group|nhóm]], các [[group-isomorphism|đẳng cấu]] của chúng (@def:grp-isomorphism) và các tự đẳng cấu (@ex:hom-automorphisms). Từ F1, bạn cần các thứ tự bộ phận (@def:partial-order). F6 trình bày các phạm trù trong lý thuyết tập hợp; chương này không dùng F6.
