---
title: Chuỗi số
source: content/N1-calculus/04-series/index.md
source_hash: "ec98195d"
translator: agent
reviewed_by: ""
---

Cộng $\tfrac12$, rồi $\tfrac14$, rồi $\tfrac18$, và cứ thế tiếp tục. Sau mười số hạng, tổng là $0.9990234375$, và dù cộng bao nhiêu số hạng thì tổng cũng không vượt quá 1. Bây giờ cộng $1$, rồi $\tfrac12$, rồi $\tfrac13$, rồi $\tfrac14$. Các số hạng này cũng nhỏ dần, nhưng tổng vượt 2 sau bốn số hạng, vượt 3 sau mười một số hạng, và vượt 10 sau 12367 số hạng. @fig:ser-partial-sums vẽ hai tổng cộng dồn này thành hai cầu thang. Cầu thang thứ nhất chững lại dưới đường thẳng ở độ cao 1. Cầu thang thứ hai cứ leo mãi, với các bậc ngày càng thấp, và vượt qua mọi độ cao.

::: figure fig:ser-partial-sums {fig=n1-partial-sums width=1}
Các tổng riêng $s_n$ của hai chuỗi, vẽ thành cầu thang: bậc thứ $n$ có độ cao $s_n$, và độ nâng lên bậc kế tiếp là số hạng kế tiếp. (a) Với $\tfrac12 + \tfrac14 + \tfrac18 + \dots$, mỗi lần nâng bằng một nửa khoảng cách còn lại tới 1, và cầu thang chững lại ở 1. (b) Với $1 + \tfrac12 + \tfrac13 + \dots$, các lần nâng nhỏ dần về 0, nhưng cầu thang vượt qua mọi độ cao.
:::

Một tổng vô hạn chưa có nghĩa gì cho đến khi ta gán nghĩa cho nó. Chương này gán cho nó cái nghĩa mà các hình vẽ gợi ý: tổng của một chuỗi là giới hạn của cầu thang các tổng riêng của nó, khi giới hạn đó tồn tại. Như vậy, một chuỗi thực chất là một dãy dưới dạng khác, và các công cụ của Chương 2 và Chương 3 áp dụng được cho nó. Với các công cụ đó, ta chứng minh những tiêu chuẩn cho biết một chuỗi có hội tụ hay không mà không cần tính tổng của nó: so sánh với một chuỗi đã biết, tỉ số giữa một số hạng và số hạng trước nó, và dấu của các số hạng. Ta cũng tìm xem một máy tính phải cộng bao nhiêu số hạng để được tổng với một độ chính xác cho trước. Hai mục cuối cho thấy thứ tự là quan trọng. Có những chuỗi cho tổng khác khi ta cộng cùng các số hạng ấy theo một thứ tự khác, và ta tìm ra những chuỗi nào có thể đổi thứ tự và nhân với nhau mà không gặp rủi ro.

## Mục tiêu

Sau chương này, bạn có thể:

- tính tổng của một chuỗi hình học và của một chuỗi rút gọn, và chứng minh từ định nghĩa rằng một chuỗi hội tụ hay phân kỳ;
- chứng minh rằng chuỗi điều hòa phân kỳ, và xác định với những $p$ nào thì chuỗi $\sum 1/n^p$ hội tụ;
- chọn và áp dụng tiêu chuẩn so sánh, tiêu chuẩn so sánh dạng giới hạn, tiêu chuẩn cô đặc, tiêu chuẩn tỉ số và tiêu chuẩn căn;
- chứng minh tiêu chuẩn Leibniz và dùng cận sai số của nó để tính tổng của một chuỗi với độ chính xác cho trước;
- giải thích sự khác nhau giữa hội tụ tuyệt đối và bán hội tụ, và sắp xếp lại một chuỗi bán hội tụ để được một tổng khác;
- nhân hai chuỗi hội tụ tuyệt đối bằng tích Cauchy.

## Kiến thức cần có

Bạn cần giới hạn của dãy theo $\varepsilon$ và $N$ (@def:sequence-limit) và các quy tắc tính giới hạn của tổng và tích (@thm:limit-algebra) ở Chương 2, cùng với các giới hạn $r^n \to 0$ khi $|r| < 1$ (@prop:geometric-sequence-limit). Từ Chương 3, bạn cần hai sự kiện về tính đầy đủ: một dãy đơn điệu bị chặn thì hội tụ (@thm:monotone-convergence), và một dãy hội tụ khi và chỉ khi nó là dãy Cauchy (@thm:cauchy-criterion). Bất đẳng thức tam giác $|x + y| \le |x| + |y|$ ở Chương 1 (@thm:reals-triangle) xuất hiện trong nhiều chứng minh. Các hàm $\ln$, $\exp$ và $\sin$ chỉ xuất hiện trong các ví dụ, và mỗi lần đều được ghi rõ; Chương 16 định nghĩa chúng.
