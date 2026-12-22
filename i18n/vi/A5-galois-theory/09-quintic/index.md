---
title: Phương trình bậc năm và định lý Abel-Ruffini
source: content/A5-galois-theory/09-quintic/index.md
source_hash: "73c413fd"
translator: agent
reviewed_by: ""
---

Chương 8 đã chứng minh tiêu chuẩn Galois: một đa thức giải được bằng căn thức đúng khi nhóm Galois của nó giải được. Chương này áp dụng tiêu chuẩn đó cho phương trình bậc 5. Ba đa thức bậc năm cho thấy những gì có thể xảy ra (@fig:quin-opening). Đa thức $x^5 - 4x + 2$ có nhóm $S_5$, một nhóm không giải được, nên không có công thức bằng căn thức nào cho các nghiệm của nó. Đa thức $x^5 - 2$ được giải bằng $\sqrt[5]{2}$ và các căn bậc năm của đơn vị. Đa thức tối tiểu của $2\cos(2\pi/11)$ có năm nghiệm thực và một nhóm cyclic cấp 5.

::: figure fig:quin-opening {fig=a5-quin-opening width=0.95}
Các nghiệm của ba đa thức bậc năm trong mặt phẳng phức. Trái: $x^5 - 4x + 2$, ba nghiệm thực và một cặp liên hợp, với nhóm $S_5$. Giữa: $x^5 - 2$, các đỉnh của một ngũ giác đều, với nhóm $F_{20}$ cấp 20. Phải: $x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1$, năm nghiệm thực $2\cos(2\pi k/11)$, với nhóm cyclic cấp 5. Chỉ hai đa thức sau giải được bằng căn thức.
:::

Các hình vẽ không cho thấy đa thức bậc năm nào giải được. Các nhóm cho thấy điều đó. Nửa đầu của chương chứng minh hai mệnh đề thuộc hai loại khác nhau. Định lý Abel-Ruffini nói rằng đa thức bậc năm tổng quát, có các hệ số là những biến độc lập, không có công thức bằng căn thức. Định lý này loại bỏ một công thức kiểu Cardano cho bậc 5 trở lên. Mệnh đề thứ hai nói về một đa thức có hệ số hữu tỉ: $x^5 - 4x + 2$ không giải được bằng căn thức trên $\mathbb{Q}$. Điều này giữ lời hứa của A3 (@sec:solv-galois), nơi đã lấy hai sự kiện từ tập này.

Nửa sau hỏi đa thức bậc năm nào giải được. Mọi nhóm con bắc cầu của $S_5$ liên hợp với một trong năm nhóm, và các nhóm giải được là những nhóm nằm trong $F_{20}$. Galois biến điều này thành một phép thử trên các nghiệm: một đa thức bậc năm bất khả quy giải được bằng căn thức đúng khi hai nghiệm bất kỳ của nó sinh ra trường phân rã của nó. Chương kết thúc bằng những gì nằm ngoài căn thức: dạng Bring $x^5 + x + a$, lời giải của Hermite và Kronecker bằng các hàm modular, và khối hai mươi mặt của Klein.

Trong suốt chương, các trường có đặc số 0. Các nghiệm của một đa thức trên $\mathbb{Q}$ được lấy trong $\mathbb{C}$.

## Mục tiêu

Sau chương này, bạn có thể:

- tính nhóm Galois của đa thức tổng quát bậc $n$, và giải thích vì sao nó là $S_n$;
- phát biểu định lý Abel-Ruffini, và nói nó khẳng định gì và không khẳng định gì về một đa thức cụ thể;
- chứng minh rằng $x^5 - 4x + 2$ và các đa thức bậc năm tương tự có nhóm $S_5$, đếm các nghiệm thực bằng định lý giá trị trung gian, định lý Rolle hoặc dãy Sturm;
- dựng một đa thức bất khả quy với mọi bậc nguyên tố $p$ có nhóm $S_p$;
- liệt kê các nhóm con bắc cầu của $S_5$ và quyết định nhóm nào giải được;
- kiểm tra một đa thức bậc năm có giải được hay không bằng tiêu chuẩn Galois trên hai nghiệm;
- giải thích dạng Bring và khối hai mươi mặt tham gia vào lời giải của phương trình bậc năm bằng các cách khác như thế nào.

## Kiến thức cần có

Từ Chương 8, bạn cần [[solvable-by-radicals|tính giải được bằng căn thức]] (@def:kumm-solvable-radicals), [[galois-criterion|tiêu chuẩn Galois]] (@thm:kumm-criterion) và nhóm $F_{20}$ của $x^5 - 2$ (@prop:kumm-x5-minus-2). Từ Chương 6, bạn cần [[galois-group-of-polynomial|nhóm Galois của một đa thức]], định lý Artin (@thm:ftgt-artin), định lý cơ bản (@thm:ftgt-fundamental) và sự kiện một đa thức bất khả quy có nhóm bắc cầu (@prop:ftgt-transitive). Từ Chương 2, bạn cần [[elementary-symmetric-polynomial|các đa thức đối xứng sơ cấp]] và định lý cơ bản về [[symmetric-polynomial|các đa thức đối xứng]] (@thm:splf-symmetric-fundamental). Từ A3, bạn cần [[transitive-action|các tác động bắc cầu]] (@def:act-fixed-points), [[transposition|các chuyển vị]] và sự kiện chúng sinh ra $S_n$ (@prop:alt-transpositions-generate), định lý Cauchy (@thm:act-cauchy), định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer) và chuẩn hóa tử của các nhóm con. Từ A3, bạn cũng cần các định lý Sylow (@thm:syl-second, @thm:syl-third), [[simple-group|tính đơn]] của $A_5$ (@thm:alt-a5-simple) và các nhóm đối xứng giải được (@thm:solv-sn). Từ A4, bạn cần [[eisenstein-criterion|tiêu chuẩn Eisenstein]] (@thm:irrt-eisenstein). Từ N1, bạn cần định lý giá trị trung gian (@thm:intermediate-value) và định lý Rolle (@thm:rolle).
