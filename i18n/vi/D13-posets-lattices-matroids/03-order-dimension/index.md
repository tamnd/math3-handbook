---
title: "Số chiều của tập sắp thứ tự"
source: content/D13-posets-lattices-matroids/03-order-dimension/index.md
source_hash: "c2dfb88e"
translator: agent
reviewed_by: ""
---

Chương 2 đã chỉ ra rằng một tập sắp thứ tự hữu hạn là giao của mọi mở rộng tuyến tính của nó. Thường thì chỉ vài mở rộng trong số đó là đủ. Số nhỏ nhất các mở rộng đủ cho điều này là số chiều của tập sắp thứ tự. Hai cách xếp hạng mười căn hộ, theo giá thuê và theo diện tích sàn, cho một tập sắp thứ tự có số chiều $2$, và @fig:odm-flats biểu diễn tập sắp thứ tự đó bằng các điểm trong mặt phẳng. Chương này tính số chiều của các tập sắp thứ tự nhỏ, chặn số chiều bằng độ rộng và bằng một nửa số phần tử, và mô tả các tập sắp thứ tự có số chiều $2$.

::: figure fig:odm-flats {fig=d13-odm-flats width=0.8}
Mười căn hộ từ A đến J dưới dạng các điểm: giá thuê hằng tháng tăng sang phải và diện tích sàn tăng lên trên. Một căn hộ tốt hơn một căn hộ khác khi nó rẻ hơn và rộng hơn, nên căn hộ tốt hơn nằm ở phía trên và bên trái. Một đoạn thẳng nối hai căn hộ khi một căn tốt hơn căn kia và không có căn hộ thứ ba nào nằm giữa chúng theo thứ tự này.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm một bộ hiện thực (realizer) của một tập sắp thứ tự nhỏ, tính số chiều của nó, và nhúng tập sắp thứ tự đó vào một tích các xích;
- chứng minh rằng ví dụ chuẩn $S_n$ và tập sắp thứ tự các tập con của một tập có $n$ phần tử đều có số chiều $n$;
- tìm các cặp tới hạn (critical pair) của một tập sắp thứ tự, và dùng các chu trình xen kẽ (alternating cycle) để quyết định những cặp nào trong số đó có thể cùng được đảo bởi một mở rộng tuyến tính;
- chặn số chiều bằng độ rộng, và bằng $\lfloor n/2 \rfloor$ khi tập sắp thứ tự có $n \ge 4$ phần tử;
- nhận ra các tập sắp thứ tự có số chiều nhiều nhất là $2$ nhờ một thứ tự thứ hai trên cùng tập đó, và nhận ra các thứ tự khoảng nhờ việc không chứa $2 + 2$.

## Kiến thức cần có

Bạn cần tập sắp thứ tự, [[poset-chain|xích]] và [[antichain|phản xích]] từ D2 (@def:mob-chain, @def:mob-antichain), độ rộng và định lý Dilworth từ Chương 1 (@def:dlw-width, @thm:dlw-dilworth), và các [[linear-extension|mở rộng tuyến tính]] của Chương 2 (@def:lnx-extension, @cor:lnx-intersection). @sec:odm-critical dùng [[topological-order|thứ tự tôpô]] của đồ thị có hướng từ D3 (@thm:dig-topological-order). @sec:odm-two dùng đồ thị so sánh của Chương 1 (@def:dlw-comparability-graph), và @sec:odm-interval nhắc đến các [[interval-graph|đồ thị khoảng]] của D3.
