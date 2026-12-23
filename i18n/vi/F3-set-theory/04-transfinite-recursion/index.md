---
title: Quy nạp và đệ quy siêu hạn
source: content/F3-set-theory/04-transfinite-recursion/index.md
source_hash: "b1d6f581"
translator: agent
reviewed_by: ""
---

Quy nạp trên các số tự nhiên đi từng bước một: từ $0$ đến $1$, từ $1$ đến $2$, và cứ thế. Trên các số thứ tự thì như vậy chưa đủ. Số thứ tự $\omega$ đứng sau mọi số tự nhiên, nhưng nó không là số liền sau của số nào trong chúng. Một phép quy nạp trên các số thứ tự cần trường hợp thứ ba, trường hợp giới hạn, và @fig:tfr-opening vẽ ba trường hợp đó trên đường thẳng số thứ tự.

::: figure fig:tfr-opening {fig=f3-tfr-opening width=0.95}
Các số thứ tự đến $\omega \cdot 2$. Một phép quy nạp hay đệ quy siêu hạn có ba trường hợp. Nó bắt đầu ở $0$. Nó đi từ mỗi số thứ tự đến số liền sau, như từ $\omega + 1$ đến $\omega + 2$. Tại một giới hạn như $\omega$, nó dùng cùng lúc mọi số thứ tự nhỏ hơn giới hạn đó, vì không có số thứ tự nào đứng ngay trước nó.
:::

Chương này chứng minh hai nguyên lý đi cùng ba trường hợp đó. Quy nạp siêu hạn chứng minh một mệnh đề cho mọi số thứ tự. Đệ quy siêu hạn định nghĩa một hàm trên mọi số thứ tự, mỗi giá trị được tính từ các giá trị đứng trước. Cả hai nguyên lý đều đúng cho mọi quan hệ bị chặn dưới tốt, tức là quan hệ mà mỗi tập khác rỗng có một phần tử tối tiểu. Quan hệ thuộc là một quan hệ như thế, nhờ tiên đề chính quy.

Định lý đệ quy là công cụ mà phần còn lại của cuốn sách dùng nhiều nhất. Chương 5 định nghĩa tổng, tích và lũy thừa của các số thứ tự bằng đệ quy. Chương 10 định nghĩa các tầng $V_\alpha$ của phân cấp tích lũy và hạng của một tập theo cùng cách. Chương này cũng đưa ra hai ứng dụng đầu tiên. Một hàm chuẩn tắc trên các số thứ tự có điểm bất động, và điểm bất động đầu tiên của $\alpha \mapsto \omega + \alpha$ là $\omega^2$. Một quan hệ bị chặn dưới tốt phân biệt các điểm của nó qua các phần tử đứng trước chúng thì là một bản sao của quan hệ thuộc trên một tập bắc cầu: đó là phép co Mostowski.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh các mệnh đề về mọi số thứ tự bằng quy nạp siêu hạn, với một trường hợp hoặc với ba trường hợp;
- phân biệt quan hệ bị chặn dưới tốt với quan hệ không bị chặn dưới tốt, và tính hạng của một quan hệ bị chặn dưới tốt hữu hạn;
- phát biểu và chứng minh định lý đệ quy siêu hạn, và chỉ ra chỗ nó dùng tiên đề thay thế;
- định nghĩa các hàm trên số thứ tự bằng đệ quy với ba trường hợp;
- chứng minh rằng một hàm chuẩn tắc có các điểm bất động lớn tùy ý, và tìm điểm bất động đầu tiên của $\alpha \mapsto \omega + \alpha$;
- dựng phép co Mostowski của một quan hệ ngoại diên hữu hạn, bằng tay và bằng một chương trình;
- đọc đệ quy bị chặn dưới tốt và hàm chuẩn tắc trong Mathlib.

## Kiến thức cần có

Bạn cần Chương 3: thứ tự tốt, đoạn đầu, các số thứ tự von Neumann, và ba loại số thứ tự (@def:wo-well-order, @def:wo-ordinal, @prop:wo-three-kinds). Từ Chương 1 bạn cần lớp, tiên đề thay thế và tiên đề chính quy (@def:zfc-class, @def:zfc-replacement, @def:zfc-foundation). Từ Chương 2 bạn cần định lý đệ quy trên $\omega$ (@thm:zrel-recursion), mà chương này mở rộng. Từ F1 bạn cần quy nạp mạnh (@thm:strong-induction). Mục 4.7 dùng Lean của Mục 3.8.
