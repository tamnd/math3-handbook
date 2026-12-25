---
title: "Tính ổn định và việc xóa cạnh"
source: content/D7-extremal-combinatorics/01-turan-stability/index.md
source_hash: "801532a2"
translator: agent
reviewed_by: ""
---

Một đồ thị trên 10 đỉnh không có tam giác có nhiều nhất 25 cạnh, và chỉ $K_{5,5}$ có 25 cạnh (@thm:tur-mantel). Một đồ thị không có tam giác trông như thế nào nếu nó thiếu vài cạnh so với số đó? @fig:tstb-opening cho thấy đồ thị $K_{5,5}$ và một đồ thị thứ hai có 20 cạnh và không có tam giác.

::: figure fig:tstb-opening {fig=d7-tstb-opening width=1}
(a) Đồ thị $K_{5,5}$, với 25 cạnh. (b) Đồ thị thổi phồng của chu trình 5 đỉnh với các phần kích thước 2: mỗi đỉnh của một chu trình 5 đỉnh được thay bằng hai đỉnh không kề nhau. Nó có 20 cạnh và không có tam giác. Bốn cạnh vẽ đậm nối hai cặp liên tiếp. Khi xóa chúng, các đỉnh tô đặc và các đỉnh rỗng là hai phía của một đồ thị hai phía.
:::

Đồ thị thứ hai không phải là đồ thị hai phía, và ta sẽ thấy rằng xóa ba cạnh bất kỳ cũng không làm nó trở thành đồ thị hai phía. Vậy một đồ thị không có tam giác có thể có 80 phần trăm số cạnh lớn nhất có thể mà vẫn khác mọi đồ thị hai phía ở nhiều chỗ. Điều này không thể kéo dài đến tận 25 cạnh: khi có từ 22 cạnh trở lên, mọi đồ thị trên 10 đỉnh không có tam giác đều là đồ thị hai phía.

Định lý Turán cho số cạnh lớn nhất của một đồ thị không chứa $K_{r+1}$, và nêu tên đồ thị duy nhất đạt được số đó. Chương này nghiên cứu các đồ thị gần giá trị lớn nhất này từ cả hai phía. Khi vượt giá trị lớn nhất thì phải có một $K_{r+1}$, và thật ra có nhiều. Khi ở dưới nhưng gần giá trị lớn nhất, một đồ thị không chứa $K_{r+1}$ trở thành đồ thị $r$-phần sau khi chỉ xóa ít cạnh. Điều này được gọi là tính ổn định. Nó là một công cụ trong các chương sau. Trước hết các chương đó chỉ ra rằng một đồ thị gần với đồ thị tốt nhất, rồi dùng cấu trúc này để hoàn thành chứng minh.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng một đồ thị có $\lfloor n^2/4 \rfloor + 1$ cạnh có ít nhất $\lfloor n/2 \rfloor$ tam giác;
- tìm một cận dưới của số đồ thị con đầy đủ trên $s$ đỉnh theo số cạnh, bằng bất đẳng thức Moon và Moser;
- với một đồ thị không chứa $K_{r+1}$, tìm một đồ thị $r$-phần trong đó không bậc nào nhỏ hơn, và đọc ra định lý Turán từ đó;
- biến một đồ thị không chứa $K_{r+1}$ và có $t_r(n) - t$ cạnh thành đồ thị $r$-phần bằng cách xóa không quá $t$ cạnh;
- phát biểu và chứng minh định lý ổn định với một $\delta$ tường minh cho mỗi $\varepsilon$;
- chứng minh rằng một đồ thị không chứa $K_{r+1}$ và có bậc nhỏ nhất lớn là đồ thị $r$-phần, và đưa ra các đồ thị cho thấy cận là tốt nhất;
- tìm một cận trên của số cạnh phải xóa để một đồ thị không có tam giác trở thành đồ thị hai phía, với mỗi số cạnh;
- chạy các cách dựng này dưới dạng một chương trình, và so sánh các cận với các con số chính xác cho các đồ thị nhỏ.

## Kiến thức cần có

Từ D3, Chương 8, bạn cần [[extremal-number|số cực trị]] (@def:tur-extremal-number), [[turan-graph|đồ thị Turán]] $T_r(n)$ cùng số cạnh $t_r(n)$ của nó (@def:tur-turan-graph, @prop:tur-edge-count) và [[complete-multipartite-graph|đồ thị đa phần đầy đủ]] (@def:tur-complete-multipartite). Các định lý Mantel và Turán (@thm:tur-mantel, @thm:tur-turan) là điểm xuất phát. Từ D1, bạn cần bổ đề bắt tay (@thm:handshake), [[bipartite-graph|đồ thị hai phía]] và chu trình lẻ (@thm:bipartite-odd-cycle), và [[chromatic-number|cách tô màu]]. Bạn cũng cần kết quả rằng mỗi đồ thị có một đồ thị con hai phía chứa ít nhất một nửa số cạnh của nó (@prop:large-cut). Bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz) xuất hiện trong nhiều chứng minh.

Trong cuốn sách này, mọi đồ thị đều hữu hạn, không có khuyên và không có cạnh bội. Một đồ thị *không chứa $H$* nếu nó không có đồ thị con nào đẳng cấu với $H$; đồ thị con này không nhất thiết là đồ thị con cảm sinh. Một đồ thị là *đồ thị $r$-phần* nếu tập đỉnh của nó là hợp của $r$ tập độc lập rời nhau, và một số tập trong đó có thể rỗng.
