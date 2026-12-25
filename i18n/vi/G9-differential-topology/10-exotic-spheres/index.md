---
title: "Mặt cầu lạ"
source: content/G9-differential-topology/10-exotic-spheres/index.md
source_hash: "df95b53d"
translator: agent
reviewed_by: ""
---

Bạn có hai đa tạp trơn, và ai đó đưa cho bạn một đồng phôi giữa chúng. Có nhất thiết phải có cả một vi phôi không? Với các đường cong và các mặt, câu trả lời là có. Với mặt cầu có số chiều $7$, câu trả lời là không. Làm thế nào để chứng minh rằng một thứ mềm dẻo như một vi phôi không tồn tại, khi mọi công cụ của tôpô đều nói rằng hai đa tạp này như nhau? @fig:exot-opening cho thấy khó khăn đầu tiên.

::: figure fig:exot-opening {fig=g9-exot-opening width=1.0}
Một mặt cầu tôpô với hai lưới tọa độ. (a) Các tọa độ thông thường. (b) Các tọa độ đổi hướng khi đi qua xích đạo, và chỗ đổi hướng có một điểm gãy. Trên mặt cầu 2 chiều, một đồng phôi sửa được điều này. Trên $S^7$ có những tập bản đồ mà không đồng phôi nào sửa được.
:::

Chứng minh dùng gần như mọi thứ trong cuốn sách này: các phân thớ, một hàm Morse có hai điểm tới hạn, các đa tạp được dán theo biên, ký số và định lý h-cobordism. Có một sự kiện đến từ bên ngoài, đó là định lý ký số trong số chiều $8$. Định lý này nói rằng một tổ hợp nào đó của các số nguyên chia hết cho $7$. Với các đa tạp của Milnor, điều đó sẽ không đúng.

Sau chứng minh, ta hỏi có bao nhiêu mặt cầu lạ. Các mặt cầu đồng luân có cùng một số chiều tạo thành một nhóm, và với số chiều $7$ nhóm này có $28$ phần tử.

Nếu bạn tự học không theo lớp, hãy đọc từ @sec:exot-opening đến @sec:exot-invariant trước. Các mục này chứa một chứng minh đầy đủ rằng có các mặt cầu lạ, chỉ trừ khung các sự kiện về lớp Pontryagin. Lúc đầu bạn có thể bỏ qua chứng minh của @prop:exot-p1-bundle. @sec:exot-plumbing là một chứng minh thứ hai với một đa tạp khác. @sec:exot-group cần Chương 9 và có thể để lại sau, và chứng minh của @lem:exot-sum-cobordism trong mục đó cũng vậy. @sec:exot-table là một bản tường thuật không có chứng minh, và bạn có thể đọc mục này lúc nào cũng được.

## Mục tiêu

Sau chương này bạn có thể:

- dán các phân thớ của Milnor trên $S^4$ bằng các quaternion và tính đồng điều của chúng;
- chứng tỏ bằng một hàm tường minh rằng một đa tạp như thế đồng phôi với $S^7$;
- giải thích định lý ký số loại trừ một vi phôi đến $S^7$ như thế nào, và tính con số modulo $7$;
- dán ống các phân thớ đĩa theo một cây, và đọc đồng điều của biên từ một ma trận;
- cộng các mặt cầu đồng luân, và chứng minh rằng chúng tạo thành một nhóm;
- mô tả một mặt cầu đồng luân bằng một vi phôi của một mặt cầu có số chiều nhỏ hơn một đơn vị;
- đọc bảng cấp của các nhóm này, và tính phần đến từ các số Bernoulli;
- nói được điều gì đã biết và điều gì còn mở về các cấu trúc trơn trên các mặt cầu.

## Kiến thức cần có

Từ Chương 9 bạn cần các mặt cầu đồng luân và các h-cobordism (@def:hcob-homotopy-sphere, @prop:hcob-homology-form, @thm:hcob-poincare, @cor:hcob-diffeomorphic). Từ Chương 8 bạn cần định lý ký số như được phát biểu ở đó (@eq:cobd-l-genus). Từ Chương 7 bạn cần các quai (@lem:hndl-side), phân tích đối ngẫu (@prop:hndl-dual), dạng giao của một đa tạp có biên (@def:hndl-form-boundary, @prop:hndl-radical) và ma trận $E_8$ (@ex:hndl-e8). Từ Chương 6 bạn cần định lý mặt cầu Reeb (@thm:mrse-reeb). Từ Chương 5 bạn cần phép dán và định lý đĩa (@prop:tubn-gluing, @thm:tubn-disc) và tổng liên thông (@thm:tubn-connected-sum). Từ Chương 4 bạn cần số Euler (@def:oint-euler-number). Từ G5 bạn cần đối đồng điều cùng với tích và tính đối ngẫu (@thm:cup-kunneth, @thm:pdual-duality), và dãy Mayer-Vietoris (@thm:exc-mayer-vietoris). Từ G4 bạn cần cách dựng phân thớ vectơ từ các ánh xạ dán (@thm:vbd-cocycle).
