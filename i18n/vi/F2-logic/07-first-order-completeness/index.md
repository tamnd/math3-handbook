---
title: Định lý đầy đủ của Gödel theo phương pháp Henkin
source: content/F2-logic/07-first-order-completeness/index.md
source_hash: "d0572909"
translator: agent
reviewed_by: ""
---

Chương 6 đã chứng minh tính đúng đắn: mỗi công thức mà một lý thuyết suy dẫn ra đều đúng trong mỗi mô hình của lý thuyết đó. Chương này chứng minh chiều ngược lại. Nếu một câu đúng trong mỗi mô hình của một lý thuyết, thì lý thuyết đó suy dẫn ra nó. Ở dạng mà chứng minh dùng, mỗi lý thuyết phi mâu thuẫn đều có một mô hình. Vậy các quy tắc của Chương 6 là đủ: không quy tắc chứng minh nào thêm vào có thể suy dẫn ra một hệ quả mà chúng bỏ sót.

Để chứng minh rằng một lý thuyết có một mô hình, ta phải dựng một mô hình, và vật liệu duy nhất là chính lý thuyết đó. Chứng minh dựng miền từ các hạng thức đóng của ngôn ngữ, tức là các hạng thức không có biến, và nó đồng nhất hai hạng thức khi lý thuyết chứng minh được chúng bằng nhau. @fig:henk-opening cho thấy điều này với một lý thuyết nhỏ.

::: figure fig:henk-opening {fig=f2-henk-opening width=0.95}
Mô hình hạng thức của lý thuyết $\{f(f(f(c))) = c\}$ trong ngôn ngữ có một hằng $c$ và một ký hiệu hàm một ngôi $f$. Các hạng thức đóng $c$, $f(c)$, $f(f(c))$, v.v. nằm trong các hộp. Lý thuyết chứng minh được $f^{n + 3}(c) = f^{n}(c)$ với mỗi $n$, và các hạng thức mà nó chứng minh được là bằng nhau nằm trong cùng một hộp. Có ba hộp, và $f$ đưa mỗi hộp tới hộp kế tiếp. Ba hộp này, cùng với ánh xạ đó, tạo thành một mô hình của lý thuyết.
:::

Có hai vấn đề. Thứ nhất, một lý thuyết chứng minh được $\exists x \, \varphi$ có thể không có hạng thức đóng $t$ nào với $\varphi[t/x]$ nằm trong các định lý của nó, và khi đó mô hình hạng thức không có phần tử nào làm $\varphi$ đúng. Ta thêm các hằng mới, các nhân chứng Henkin, vào ngôn ngữ, mỗi hằng cho một câu như vậy. Thứ hai, một lý thuyết có thể không chứng minh được cả $\sigma$ lẫn $\neg \sigma$, và khi đó các hạng thức không cho ta biết $\sigma$ phải đúng hay sai. Ta mở rộng lý thuyết thành một lý thuyết tối đại, như bổ đề Lindenbaum đã làm trong Chương 4. Sau hai bước này, mô hình hạng thức là một mô hình của lý thuyết, và bổ đề chân trị nói rằng nó làm đúng chính xác các câu của lý thuyết.

Phương pháp này là của L. Henkin, năm 1949 [@henkin1949]. K. Gödel chứng minh định lý trước tiên, năm 1930, theo một con đường khác [@godel1930]. Kế hoạch đi theo Chương 4 từng bước, với các nhân chứng và các hạng thức là phần mới, và @fig:henk-plan cho thấy bốn bước. @sec:henk-statement phát biểu định lý và kế hoạch. @sec:henk-witnesses tới @sec:henk-term-model dựng mô hình, và @sec:henk-completeness ráp các phần thành chứng minh. @sec:henk-uncountable bỏ điều kiện ngôn ngữ đếm được, và @sec:henk-consequences nói định lý cho ta điều gì và không cho ta điều gì.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu định lý đầy đủ của Gödel và định lý tồn tại mô hình, và giải thích vì sao hai định lý tương đương;
- thêm các nhân chứng Henkin vào một lý thuyết và chứng minh rằng việc này giữ lý thuyết phi mâu thuẫn;
- mở rộng một lý thuyết phi mâu thuẫn thành một lý thuyết Henkin phi mâu thuẫn tối đại;
- dựng mô hình hạng thức của một lý thuyết, chứng minh rằng nó xác định tốt, và tính nó cho một tập hữu hạn các đẳng thức giữa các hạng thức đóng;
- chứng minh bổ đề chân trị và định lý đầy đủ, và suy ra từ chúng mô hình đếm được và dạng mạnh của tính đầy đủ;
- giải thích vì sao các câu hằng đúng logic có thể được một chương trình liệt kê, và vì sao điều đó không làm cho tính hằng đúng logic trở nên quyết định được.

## Kiến thức cần có

Bạn cần Chương 4 cho kế hoạch chứng minh: các tập phi mâu thuẫn tối đại, bổ đề Lindenbaum và bổ đề chân trị (@def:psc-maximal-consistent, @prop:psc-maximal-properties, @thm:psc-lindenbaum, @lem:psc-truth-lemma). Từ Chương 5 bạn cần hạng thức, câu, cấu trúc, sự thỏa mãn và bổ đề thế (@def:fol-term, @def:fol-sentence, @def:fol-structure, @def:fol-satisfaction, @def:fol-model, @thm:fol-substitution). Từ Chương 6 bạn cần các quy tắc cho các lượng từ và cho đẳng thức, tính đúng đắn và các lý thuyết (@def:fnd-derivable, @def:fnd-eigenvariable, @prop:fnd-equality-derived, @prop:fnd-quantifier-negation, @thm:fnd-soundness, @def:fnd-consistent-theory, @prop:fnd-closure). Từ F1 bạn cần [[quotient-set|tập thương]] (@def:quotient-set) và tập đếm được các danh sách hữu hạn số tự nhiên (@prop:card-finite-sequences).
