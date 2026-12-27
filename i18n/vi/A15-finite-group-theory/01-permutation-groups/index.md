---
title: "Nhóm hoán vị, tính nguyên thủy và tính bắc cầu bội"
source: content/A15-finite-group-theory/01-permutation-groups/index.md
source_hash: "a928b308"
translator: agent
reviewed_by: ""
---

Hãy lấy mười hai lá bài và hai cách tráo. Cách tráo thứ nhất đảo ngược cả cỗ bài, nên lá trên cùng trở thành lá cuối cùng. Với cách tráo thứ hai, hãy cắt cỗ bài thành hai nửa, mỗi nửa sáu lá, đảo ngược nửa dưới, rồi xen kẽ hai nửa sao cho lá trên cùng cũ vẫn ở trên cùng. @fig:prim-opening vẽ cả hai cách. Hãy dùng hai cách tráo ấy nhiều lần, theo thứ tự nào cũng được. Bạn có thể đạt được mọi thứ tự của cỗ bài không?

::: figure fig:prim-opening {fig=a15-prim-opening width=0.95}
Hai cách tráo mười hai lá bài. Các vị trí được đánh số từ 0, vị trí trên cùng của cỗ bài, đến 11. Mỗi mũi tên đi từ vị trí của một lá bài trước khi tráo đến vị trí của nó sau khi tráo. Trái: cách tráo thứ nhất đảo ngược cỗ bài. Phải: cách tráo thứ hai giữ nguyên lá bài ở vị trí 0. Nửa trên đi vào các vị trí chẵn, theo các mũi tên nét liền. Nửa dưới đi vào các vị trí lẻ theo thứ tự ngược lại, theo các mũi tên nét đứt.
:::

Câu trả lời là không. Mười hai lá bài có $12! = 479001600$ thứ tự, và hai cách tráo đạt được 95040 thứ tự trong số đó, tức là một phần 5040. Nhưng hãy chọn năm lá bài bất kỳ và năm vị trí bất kỳ cho chúng. Khi đó có một dãy các lần tráo, mỗi lần dùng một trong hai cách này, đưa năm lá bài đến năm vị trí ấy, và bảy lá còn lại không còn lựa chọn nào.

Vì sao một nhóm dừng lại ở 95040 mà không phải ở $12!$? Những số nào có thể xuất hiện? Chương này trả lời bằng một ý tưởng: tìm các cách chia tập điểm thành những phần mà nhóm giữ nguyên. Một nhóm không giữ nguyên cách chia nào được gọi là nguyên thủy, và các nhóm nguyên thủy rất hiếm. Mục 1.1 và 1.2 chuẩn bị ngôn ngữ và mô tả các tác động bắc cầu và các tác động chính quy. Mục 1.3 định nghĩa khối và nhóm nguyên thủy, và Mục 1.4 tìm các khối bằng một thuật toán nhanh. Mục 1.5 nhìn cùng điều đó qua các đồ thị. Mục 1.6 nghiên cứu các nhóm con chuẩn tắc nhỏ nhất của một nhóm nguyên thủy. Mục 1.7 bàn về các nhóm chuyển được vài điểm bất kỳ đến vài điểm bất kỳ khác. Mục 1.8 chứng minh các định lý Jordan: chỉ một chu trình ngắn cũng đủ buộc một nhóm nguyên thủy chứa mọi hoán vị chẵn. Mục 1.9 biến điều này thành một phép kiểm tra cho máy tính.

## Mục tiêu

Học xong chương này, bạn có thể:

- chuyển qua lại giữa một tác động bắc cầu và một nhóm con, và tìm mọi hoán vị giao hoán với một nhóm bắc cầu;
- liệt kê các khối của một nhóm bắc cầu từ các nhóm con chứa nhóm con ổn định của một điểm, và tìm chúng bằng tay từ các phần tử sinh;
- dùng khối, nhóm con hoặc đồ thị quỹ đạo để quyết định một nhóm có nguyên thủy không;
- mô tả các nhóm con chuẩn tắc tối tiểu của một nhóm nguyên thủy, và chứng minh rằng một nhóm nguyên thủy giải được có bậc là lũy thừa của một số nguyên tố;
- chứng minh rằng một nhóm nguyên thủy có một chuyển vị thì bằng $S_n$, và một nhóm nguyên thủy có một 3-chu trình thì chứa $A_n$;
- nhận ra $A_n$ và $S_n$ từ một ít phần tử ngẫu nhiên, và nói câu trả lời chắc chắn đến mức nào.

## Kiến thức cần có

Từ A3, bạn cần tác động nhóm: quỹ đạo, [[stabilizer|nhóm con ổn định]] của một điểm và @thm:act-orbit-stabilizer, tác động lên các lớp kề (@prop:act-coset-action), cùng tâm hóa tử và chuẩn hóa tử. Bạn cũng cần các định lý Sylow, các sự kiện về 3-chu trình và chuyển vị trong Chương 6 của A3, chuỗi ổn định hóa (@def:alt-stabilizer-chain), cùng tích nửa trực tiếp và tích vòng hoa (@def:sdp-semidirect, @def:sdp-wreath). Từ A8, bạn cần hạng của một tác động hoán vị (@def:indr-rank) và các tác động bắc cầu kép (@def:indr-doubly-transitive). Trường có $q$ phần tử được dựng trong A4, Chương 6.
