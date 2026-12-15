---
title: Dãy hợp thành và định lý Jordan-Hölder
source: content/A3-groups/09-composition-series/index.md
source_hash: "dea3bc38"
translator: agent
reviewed_by: ""
---

Các nhóm con của $\mathbb{Z}/60$ tạo thành một dàn, mỗi ước của 60 ứng với một nhóm con, và @fig:jh-opening vẽ dàn đó. Đi xuống từ đỉnh tới $\{0\}$, và ở mỗi bước đi tới một nhóm con có chỉ số nguyên tố. Một đường đi chia cấp lần lượt cho $2, 2, 3, 5$, và một đường khác chia cho $5, 3, 2, 2$. Mỗi bước có một nhóm thương cấp nguyên tố, và mọi đường đi đều gặp cùng bốn nhóm thương $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/5$, theo một thứ tự nào đó.

::: figure fig:jh-opening {fig=a3-jh-opening width=0.9}
Dàn các nhóm con của $\mathbb{Z}/60$, được ghi bằng cấp của chúng, với một đoạn thẳng cho mỗi bước có chỉ số nguyên tố. Hai dãy hợp thành được vẽ đậm, với các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/5$ ở bên phải và $\mathbb{Z}/5, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$ ở bên trái.
:::

Chương này làm điều tương tự cho mọi nhóm hữu hạn. Một dãy hợp thành cắt một nhóm thành các mảnh đơn, tức là các nhân tử hợp thành của nó, như một số được cắt thành các số nguyên tố. Định lý Jordan-Hölder nói rằng các mảnh không phụ thuộc vào cách cắt. Ta chứng minh nó hai lần, lần đầu bằng quy nạp theo cấp, lần sau bằng bổ đề Zassenhaus và định lý làm mịn của Schreier, hai kết quả đúng trong mọi nhóm. Sau đó ta tìm các mảnh của các nhóm ở các chương trước, và ta thấy rằng các nhóm đơn hữu hạn là các mảnh của mọi nhóm hữu hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một chuỗi các nhóm con có phải là một dãy á chuẩn tắc hay một dãy hợp thành không, và tìm các nhân tử của nó;
- tìm một dãy hợp thành của một nhóm hữu hạn từ các nhóm con chuẩn tắc tối đại của nó, bằng tay hoặc bằng chương trình;
- phát biểu và chứng minh định lý Jordan-Hölder, và dùng nó để chứng minh rằng hai nhóm không đẳng cấu;
- chứng minh bổ đề Zassenhaus và định lý làm mịn Schreier, và thực hiện cách dựng của Schreier cho hai dãy;
- tìm các nhân tử hợp thành của các nhóm cyclic, nhị diện, đối xứng và thay phiên, của các $p$-nhóm và của các tích trực tiếp;
- giải thích vì sao các nhóm đơn hữu hạn là các viên gạch xây nên mọi nhóm hữu hạn.

## Kiến thức cần có

Từ F1, bạn cần sự phân tích duy nhất thành các số nguyên tố (@thm:fundamental-theorem-arithmetic). Từ Chương 2 đến Chương 6, bạn cần định lý Lagrange (@thm:cos-lagrange), định lý đẳng cấu thứ hai và thứ ba (@thm:hom-second-isomorphism, @thm:hom-third-isomorphism) và định lý tương ứng (@thm:hom-correspondence). Bạn cũng cần [[simple-group|các nhóm đơn]] (@def:alt-simple-group), tính đơn của $A_n$ với $n \geq 5$ (@thm:alt-an-simple) và tâm của một $p$-nhóm (@prop:act-p-group-center).
