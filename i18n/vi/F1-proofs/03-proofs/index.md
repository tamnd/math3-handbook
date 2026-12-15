---
title: Chứng minh
source: content/F1-proofs/03-proofs/index.md
source_hash: "311aca25"
translator: agent
reviewed_by: ""
---

Hãy cộng hai số lẻ: $1 + 3 = 4$, $3 + 5 = 8$, $7 + 5 = 12$, $9 + 11 = 20$. Lần nào tổng cũng là số chẵn. Một máy tính kiểm tra được một triệu cặp trong một giây, và nó cũng thấy đúng như vậy. Điều đó có chứng tỏ rằng tổng của hai số lẻ luôn là số chẵn không? Không. Có vô số cặp, và một triệu lần kiểm tra vẫn để ngỏ mọi cặp còn lại. @sec:counterexamples đưa ra một công thức cho một số nguyên tố với mỗi số trong bốn mươi số đầu tiên, rồi sau đó thất bại.

Bây giờ hãy vẽ mỗi số thành các chấm xếp theo cặp, như ở @fig:pf-even-odd. Một số chẵn là một hàng các cặp. Một số lẻ là một hàng các cặp và thừa ra một chấm. Đặt hai số lẻ cạnh nhau, hai chấm thừa ghép thành thêm một cặp. Vậy tổng là một hàng các cặp, không thừa chấm nào: nó là số chẵn.

::: figure fig:pf-even-odd {fig=f1-even-odd-dots width=0.9}
Số chẵn và số lẻ dưới dạng các chấm xếp theo cặp. (a) Một số chẵn gồm các cặp chấm, còn một số lẻ thừa ra một chấm. (b) Tổng của hai số lẻ: hai chấm thừa ghép thành một cặp, nên tổng là số chẵn.
:::

Hình vẽ không dùng đến các số 7 và 5. Nó đúng theo cùng một cách với hai số lẻ bất kỳ, nên nó bao quát cùng lúc vô số trường hợp. Đó là việc mà một chứng minh làm. Một chứng minh là một chuỗi lý lẽ chỉ ra rằng một mệnh đề đúng trong mọi trường hợp mà mệnh đề nói tới, chứ không chỉ trong những trường hợp bạn đã kiểm tra.

Chương này dạy bạn viết những chuỗi như vậy. Chương bắt đầu với câu hỏi chứng minh là gì và được dùng những gì. Sau đó chương trình bày bốn dạng chứng minh: chứng minh trực tiếp, chứng minh bằng phản đảo, chứng minh bằng phản chứng và chứng minh chia trường hợp. Với chúng, bạn chứng minh rằng không có phân số nào có bình phương bằng 2, một sự thật từng làm người Hy Lạp sửng sốt. Tiếp theo, bạn học cách chỉ ra một mệnh đề là sai, bằng một phản ví dụ. Cuối chương, bạn xem lại các chứng minh đó trong Lean, nơi mỗi bước của chứng minh là một lệnh.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói một chứng minh được dùng những gì: các định nghĩa, các tiên đề và các định lý đã được chứng minh trước đó;
- viết một chứng minh trực tiếp với các số nguyên chẵn và lẻ, xuất phát từ các định nghĩa;
- chứng minh một mệnh đề qua mệnh đề phản đảo của nó, và nói khi nào dạng chứng minh này có ích;
- chứng minh bằng phản chứng rằng $\sqrt2$ là số vô tỉ;
- chia một chứng minh thành các trường hợp, và kiểm tra rằng các trường hợp phủ hết mọi khả năng;
- bác bỏ một mệnh đề bằng một phản ví dụ;
- đọc các chứng minh Lean ngắn có `intro`, `exact`, `apply`, `rcases` và `by_contra`, và sửa một dòng trong đó.

## Kiến thức cần có

Bạn cần Chương 1 và Chương 2: các phép nối, mệnh đề phản đảo, các lượng từ và phủ định của chúng. Từ trường phổ thông, bạn cần tập số nguyên $\mathbb{Z}$, các phân số, các quy tắc của đại số và định lý Pythagoras. Bạn cũng cần phép chia có dư: với mỗi số nguyên $n$ có các số nguyên $q$ và $r$ sao cho $n = 2q + r$, với $r$ bằng 0 hoặc 1. Chương 8 chứng minh điều này.
