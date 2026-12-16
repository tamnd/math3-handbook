---
title: "Luồng trên mạng và định lý luồng cực đại lát cắt cực tiểu"
source: content/D12-algorithms/09-network-flows/index.md
source_hash: "857f494f"
translator: agent
reviewed_by: ""
---

Dầu chảy qua các đường ống, xe chạy trên các con đường, và tàu chở hàng dọc theo các tuyến đường sắt. Mỗi đường ống, con đường hay tuyến đường sắt chuyển được nhiều nhất một lượng cố định mỗi giờ. Mỗi giờ có thể chuyển được bao nhiêu từ một nơi tới một nơi khác? @fig:flw-opening cho thấy một mạng nhỏ thuộc loại này. Đỉnh phát $s$ gửi 13 đơn vị mỗi giờ tới đỉnh thu $t$, và mỗi cung chuyển nhiều nhất bằng khả năng thông qua của nó. $s$ có thể gửi nhiều hơn không?

::: figure fig:flw-opening {fig=d12-flw-opening width=0.95}
Một mạng có đỉnh phát $s$, đỉnh thu $t$ và sáu đỉnh khác. Mỗi cung có nhãn luồng/khả năng thông qua, và luồng có giá trị 13. Các đỉnh tô bóng $s, a, b, d$ tạo thành một phía của một lát cắt. Ba cung $ac$, $dc$ và $df$ rời phía này, có màu nhấn, đều đầy, và tổng khả năng thông qua của chúng là $4 + 3 + 6 = 13$.
:::

Mỗi đơn vị đi từ $s$ tới $t$ phải rời tập tô bóng $\{s, a, b, d\}$ dọc theo một trong ba cung có màu nhấn. Tổng khả năng thông qua của chúng là 13, nên không luồng nào có giá trị lớn hơn 13. Luồng trong hình đạt 13, nên nó là tốt nhất. Giá trị lớn nhất của một luồng bằng khả năng thông qua nhỏ nhất của một lát cắt, một tập cung tách đỉnh phát khỏi đỉnh thu. Một luồng chứng nhận một cận dưới, một lát cắt chứng nhận một cận trên, và khi hai cận gặp nhau, cả hai đều tối ưu.

Phương pháp của Ford và Fulkerson cải thiện một luồng dọc theo các đường đi của mạng thặng dư, và chứng minh của nó cho định lý luồng cực đại lát cắt cực tiểu. Thuật toán của Edmonds và Karp chọn các đường đi ngắn nhất và chạy trong thời gian đa thức. Sau đó, cặp ghép, đường đi rời nhau, nhu cầu và việc chọn dự án được quy về luồng.

Gói Go `examples/D12/flow` chứa mọi thuật toán của chương. Các phép thử của nó so sánh giá trị của mỗi luồng với lát cắt nhỏ nhất mà một phép tìm kiếm qua mọi lát cắt tìm được, trên các mạng ngẫu nhiên nhỏ.

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa luồng, giá trị của chúng và lát cắt $s$-$t$, và chứng minh rằng mỗi luồng nhiều nhất bằng mỗi lát cắt;
- dựng mạng thặng dư của một luồng, tăng luồng dọc theo một đường đi, và chạy phương pháp Ford-Fulkerson bằng tay;
- chứng minh định lý luồng cực đại lát cắt cực tiểu và định lý tính nguyên, và đọc ra một lát cắt cực tiểu từ mạng thặng dư cuối cùng;
- chứng minh rằng thuật toán Edmonds-Karp thực hiện nhiều nhất $nm$ lần tăng luồng, và mô tả thuật toán của Dinitz;
- tìm một cặp ghép lớn nhất trong một đồ thị hai phía bằng một luồng, và chứng minh các định lý của Kőnig và Hall từ định lý luồng cực đại lát cắt cực tiểu;
- quy các bài toán đường đi rời cung, lưu thông có nhu cầu, chọn dự án và loại một đội về luồng và lát cắt.

## Kiến thức cần có

Từ D1, bạn cần [[matching|cặp ghép]] (@def:matching), [[vertex-cover|phủ đỉnh]] (@def:vertex-cover), [[bipartite-graph|đồ thị hai phía]], các định lý của Hall và Kőnig (@thm:hall, @thm:konig) và [[breadth-first-search|tìm kiếm theo chiều rộng]] cùng các khoảng cách của nó (@alg:bfs, @thm:bfs-distance). Từ Chương 6, bạn cần đồ thị có hướng và danh sách cung của chúng (@def:gra-digraph).
