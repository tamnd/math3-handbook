---
title: "Tên và định lý forcing"
source: content/F9-forcing/05-forcing-theorem/index.md
source_hash: "706f2499"
translator: agent
reviewed_by: ""
---

Một mô hình $M$ của lý thuyết tập hợp là đếm được, và bên ngoài mô hình này có một bộ lọc generic $G$ mà $M$ không chứa. Ta muốn thêm $G$ vào $M$ và nhận được một mô hình lớn hơn $M[G]$. Nhưng ai quyết định những tập nào khác phải đi cùng $G$? Và làm sao tìm ra điều gì đúng trong $M[G]$, nếu không ai trong $M$ nhìn thấy được $G$? Câu trả lời cho cả hai câu hỏi là cùng một ý tưởng. Ta mô tả mỗi tập mới bằng một danh sách các cặp, mỗi cặp gồm một phần tử và một điều kiện. Danh sách này thuộc $M$. Bộ lọc quyết định những mục nào của danh sách được tính.

::: figure fig:fnam-opening {fig=f9-fnam-opening width=0.95}
Một tên có hai mục, cho poset gồm ba điều kiện $\mathbb{1}$, $a$ và $b$. Nếu bộ lọc chứa $a$, thì mục thứ nhất được tính và giá trị là $\{0\}$. Nếu bộ lọc chứa $b$, thì mục thứ hai được tính và giá trị là $\{1\}$.
:::

@fig:fnam-opening cho thấy một danh sách như vậy, và ta gọi danh sách đó là một tên. Một người trong $M$ đọc được danh sách nhưng không thể biết giá trị của nó. Tuy vậy, người này có thể nói mỗi điều kiện bảo đảm điều gì. Định lý forcing của chương này nói rằng như thế là đủ: mọi điều đúng trong $M[G]$ đều được một điều kiện của $G$ bảo đảm, và $M$ có thể cho biết điều kiện nào bảo đảm điều gì.

Mục 5.1 tìm mọi tên chỉ có tên rỗng trong các mục của mình. Mục 5.2 định nghĩa các tên cùng giá trị của chúng, và dựng $M[G]$. Mô hình này có cùng các số thứ tự với $M$, và là mô hình bắc cầu nhỏ nhất của ZF chứa $G$ và nhận $M$ làm tập con. Mục 5.3 định nghĩa quan hệ cưỡng bức. Mục 5.4 định nghĩa một quan hệ thứ hai chỉ nói về các điều kiện, nên $M$ đọc được quan hệ này. Mục 5.5 chứng minh rằng hai quan hệ là một. Mục 5.6 tìm một tên cho mỗi tiên đề của ZFC, và vì vậy $M[G]$ là một mô hình của ZFC. Mục 5.7 cho các công cụ để làm việc với các tên. Mục 5.8 nói một lập luận forcing chứng minh điều gì, và trong lý thuyết nào. Mục 5.9 giao trường hợp hữu hạn cho một chương trình.

## Mục tiêu

Sau chương này bạn có thể:

- tìm giá trị của một tên đối với một bộ lọc cho trước, và viết tên cho các tập mà bạn mô tả;
- nói mở rộng generic $M[G]$ là gì, và vì sao mở rộng này có cùng các số thứ tự với $M$;
- xác định một điều kiện cưỡng bức điều gì về một tên, và dùng các quy tắc cho các ký hiệu logic;
- giải thích vì sao quan hệ cưỡng bức định nghĩa được trong $M$, và chứng minh định lý forcing;
- chứng minh mỗi tiên đề của ZFC trong $M[G]$ bằng một tên;
- dán các tên trên một phản xích, và thay một tên của một tập các số bằng một tên đẹp;
- biến một chứng minh về $M[G]$ thành một chứng minh rằng một phát biểu phi mâu thuẫn với ZFC;
- tính quan hệ cưỡng bức cho một poset hữu hạn.

## Kiến thức cần có

Từ Chương 4, bạn cần các poset forcing, tập trù mật và bộ lọc generic (@def:fpos-poset, @def:fpos-dense, @def:fpos-generic). Bạn cũng cần sự tồn tại của bộ lọc generic (@cor:fpos-generic-exists), và việc một bộ lọc generic gặp các tập trù mật dưới một phần tử của nó (@prop:fpos-dense-below). Mục 5.8 dùng bổ sung đầy đủ Boole (@thm:fpos-completion). Từ Chương 1, bạn cần các công thức tuyệt đối (@thm:absm-delta-zero), phép đệ quy trên các lớp và tính tuyệt đối của phép đệ quy này (@thm:absm-recursion), các tiêu chuẩn cho các tiên đề (@prop:absm-axiom-tests) và mô hình bắc cầu đếm được của các danh sách hữu hạn (@thm:absm-ctm). Từ F3, bạn cần bổ đề Zorn (@thm:cho-zorn). Không cần đến Chương 2 và Chương 3.
