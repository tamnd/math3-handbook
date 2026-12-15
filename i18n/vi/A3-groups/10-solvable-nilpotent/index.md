---
title: Nhóm giải được và nhóm lũy linh
source: content/A3-groups/10-solvable-nilpotent/index.md
source_hash: "4f285e45"
translator: agent
reviewed_by: ""
---

Hãy bóc nhóm $S_4$ như bóc một củ hành. Nhóm con hoán tử của nó là $A_4$, nhóm con hoán tử của $A_4$ là nhóm Klein $V$, và $V$ là abel. Ở mỗi bước, lớp bị bóc ra là một nhóm abel: $\mathbb{Z}/2$, rồi $\mathbb{Z}/3$, rồi $V$. @fig:solv-opening vẽ các lớp đó, với 24 phần tử của $S_4$ là các chấm.

::: figure fig:solv-opening {fig=a3-solv-opening width=0.85}
Nhóm $S_4$ theo từng lớp. Tâm hình là phần tử đơn vị, đĩa trong là $V$, đĩa giữa là $A_4$ và đĩa ngoài là $S_4$. Các chấm đếm số phần tử của mỗi vành: 1, 3, 8 và 12. Mỗi vành là hiệu giữa hai số hạng của dãy dẫn xuất, và các nhóm thương ở bên phải là abel.
:::

Một nhóm có thể bóc tới phần tử đơn vị theo cách này là giải được, và với $S_5$ việc bóc dừng lại sớm. Chương này nghiên cứu các nhóm giải được, các nhóm lũy linh có quan hệ gần gũi với chúng, và lý do của cái tên: Galois đã chỉ ra rằng một phương trình giải được bằng căn thức khi và chỉ khi nhóm của nó giải được. Ta tính các lớp của các nhóm hoán vị bằng chương trình, từ $S_4$ đến khối Rubik, và ta thấy rằng các nhóm lũy linh hữu hạn chính là các tích trực tiếp của các nhóm có cấp là lũy thừa của số nguyên tố.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một nhóm có giải được không, từ một dãy có các nhân tử abel hoặc từ dãy dẫn xuất của nó;
- tính dãy dẫn xuất của một nhóm hoán vị bằng tay và bằng chương trình;
- chứng minh rằng nhóm con, nhóm thương và mở rộng của các nhóm giải được là giải được, và rằng các nhóm cấp $pq$ và $p^2 q$ là giải được;
- giải thích vì sao $S_5$ không giải được và điều này có nghĩa gì cho phương trình bậc năm;
- tìm dãy tâm dưới và dãy tâm trên của một nhóm và lớp lũy linh của nó;
- chứng minh rằng các $p$-nhóm hữu hạn là lũy linh, và rằng một nhóm hữu hạn là lũy linh khi và chỉ khi nó là tích của các nhóm con Sylow của nó;
- phát biểu định lý Burnside và định lý Feit-Thompson và dùng chúng để chứng tỏ rằng một nhóm là giải được.

## Kiến thức cần có

Từ Chương 3, bạn cần [[commutator|các hoán tử]] và [[commutator-subgroup|nhóm con hoán tử]] (@def:hom-commutator-subgroup, @prop:hom-abelianization), các định lý đẳng cấu (@thm:hom-first-isomorphism, @thm:hom-third-isomorphism) và [[center-of-group|tâm]]. Từ Chương 4 và 5, bạn cần tâm của một $p$-nhóm (@prop:act-p-group-center), [[normalizer|các chuẩn hóa tử]] và các định lý Sylow (@thm:syl-third, @prop:syl-normalizer-self). Từ Chương 6, bạn cần tính đơn của $A_n$ (@thm:alt-an-simple) và thuật toán Schreier-Sims (@alg:alt-schreier-sims). Từ Chương 9, bạn cần các dãy á chuẩn tắc và các nhân tử hợp thành (@def:jh-composition-series, @thm:jh-jordan-holder).
