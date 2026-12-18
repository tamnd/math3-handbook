---
title: "Máy Turing"
source: content/F5-computability/02-turing-machines/index.md
source_hash: "5d42e3b9"
translator: agent
reviewed_by: ""
---

Chương 1 định nghĩa một thuật toán là một chương trình thanh ghi, và không có gì trong định nghĩa đó cho thấy nó nắm được mọi thuật toán. Vì sao một máy chỉ có $\mathrm{inc}$ và $\mathrm{dec}$ lại làm được mọi việc mà một người với giấy và bút chì làm được? Năm 1936, Turing trả lời một câu hỏi loại này từ đầu bên kia. Ông nhìn một người đang tính toán, cắt công việc thành những bước nhỏ nhất của nó, và tìm ra một máy thực hiện đúng các bước đó. @fig:turm-opening cho thấy máy của ông cộng $1$ vào số $1011$ trong hệ nhị phân, mỗi hàng một bước.

::: figure fig:turm-opening {fig=f5-turm-opening width=1.0}
Lần chạy của máy Succ của @prop:turm-binary-successor trên đầu vào $1011$, số mười một trong hệ nhị phân. Mỗi hàng là băng sau thêm một bước, với thời gian đi xuống dưới trang; ô có khung nằm dưới đầu đọc, và trạng thái ở bên phải. Máy đi sang phải tới cuối đầu vào, cộng $1$ từ bên phải với phép nhớ, rồi đi ngược lại. Sau $10$ bước, băng chứa $1100$, mười hai.
:::

Chương này định nghĩa máy Turing và các lần chạy của nó, và chỉ ra rằng máy tính đúng các hàm bộ phận mà máy thanh ghi của Chương 1 tính. Mục đầu tiên đọc lập luận của Turing rằng máy của ông làm được mọi việc mà một người làm được theo quy tắc. Hai mục tiếp theo định nghĩa máy, các cấu hình của nó và các hàm mà nó tính. Chúng chạy các máy cho hàm số liền sau, cho phép sao chép và cho các xâu đối xứng, với biểu đồ không-thời gian làm hình ảnh của một lần chạy. Mục thứ tư thêm băng, đầu đọc và ký hiệu, và chỉ ra rằng không cái nào trong số đó làm máy mạnh hơn, với cái giá nhiều nhất là một phép bình phương về thời gian. Mục thứ năm dịch các chương trình thanh ghi thành các máy Turing và các máy Turing thành các chương trình thanh ghi. Mục thứ sáu, một liên kết tới D2, chỉ ra rằng một ôtômat hữu hạn là một máy Turing có đầu đọc chỉ đi sang phải. Mục cuối cùng chạy mọi máy nhỏ trên một băng trống và gặp hải ly bận rộn, một hàm tăng quá nhanh với mọi máy. Gói Go `examples/F5/tm` chạy mọi máy của chương, in ra các cấu hình và các biểu đồ không-thời gian của chúng, và đếm các bước của chúng, để bạn có thể tự kiểm tra từng con số trong bài.

## Mục tiêu

Học xong chương này, bạn có thể:

- nêu các bước trong phân tích của Turing về một người đang tính toán, và nói mỗi bước đóng góp gì cho định nghĩa của máy;
- chạy một máy Turing bằng tay, viết các cấu hình của nó dưới dạng $u\,q\,v$, và vẽ biểu đồ không-thời gian của nó;
- viết các máy Turing cho hàm số liền sau trong hệ nhị phân, cho phép sao chép một xâu và cho các xâu đối xứng, và đếm các bước của chúng;
- mô phỏng một máy có nhiều băng bằng một máy có một băng, với cận cho số bước, và giải thích vì sao một băng một chiều và hai ký hiệu là đủ;
- dịch một chương trình thanh ghi thành một máy Turing và một máy Turing thành một chương trình thanh ghi, và chứng minh rằng cả hai mô hình tính đúng cùng các hàm bộ phận;
- xem một ôtômat hữu hạn như một máy Turing chỉ đi sang phải, và chứng minh rằng các xâu đối xứng là quyết định được nhưng không chính quy;
- định nghĩa các hàm hải ly bận rộn $\Sigma(n)$ và $S(n)$, và chặn chúng với $n \le 3$ bằng một phép tìm kiếm trên mọi máy.

## Kiến thức cần có

Từ Chương 1 bạn cần máy thanh ghi và chương trình (@def:rgm-program), cấu hình và lần chạy (@def:rgm-configuration), hàm bộ phận và hàm tính được (@def:rgm-partial-function, @def:rgm-computable), các macro của @sec:rgm-macros và các tập quyết định được (@def:rgm-decidable). Từ F1 bạn cần hàm, quy nạp và nguyên lý chuồng bồ câu. Các từ trên một bảng chữ cái và độ dài của chúng được dùng như trong F2. Máy Turing của D12 (@def:npc-turing-machine) và ôtômat hữu hạn của D2 (@def:tfm-automaton) xuất hiện bên cạnh các máy của chương này, và chương nhắc lại những gì nó dùng từ chúng.
