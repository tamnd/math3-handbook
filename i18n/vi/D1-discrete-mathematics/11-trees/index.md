---
title: Cây
source: content/D1-discrete-mathematics/11-trees/index.md
source_hash: "24211877"
translator: agent
reviewed_by: ""
---

Một công ty muốn nối mười thị trấn bằng cáp sao cho tín hiệu đi được từ mỗi thị trấn tới mọi thị trấn khác. Mỗi sợi cáp có một giá. Một sợi cáp khép kín một vòng thì không bao giờ cần: tín hiệu có thể đi theo chiều kia của vòng. Vậy mạng rẻ nhất không có chu trình, và nó liên thông. Một đồ thị như thế là một cây. Cây là các đồ thị liên thông có ít cạnh nhất. Chúng xuất hiện dưới dạng cây gia phả, dạng các thư mục trên máy tính, dạng các cây tìm kiếm của Chương 10, và dạng các cấu trúc lưu dữ liệu trong một chương trình.

Chương này chứng minh rằng nhiều định nghĩa của cây là như nhau, và chỉ ra cách lập luận quy nạp trên cây, với công cụ là các lá. Mọi đồ thị liên thông đều chứa một cây đi tới mọi đỉnh. Khi các cạnh có giá, hai thuật toán tham lam tìm ra cây rẻ nhất như thế: thuật toán Kruskal với cấu trúc union-find, và thuật toán Prim. Sau đó chương này đếm các cây. Cây có gốc dẫn tới cây nhị phân và các số Catalan, và mã Prüfer chứng minh công thức Cayley: có $n^{n-2}$ cây trên $n$ đỉnh được gán nhãn. @fig:trees-six cho thấy các cây có sáu đỉnh, sai khác một đẳng cấu.

::: figure fig:trees-six {fig=d1-trees-six width=0.85}
Sáu cây có sáu đỉnh, sai khác một đẳng cấu, cùng số lá của mỗi cây. Cây đầu tiên là đường đi $P_6$ và cây cuối cùng là hình sao $K_{1,5}$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng các định nghĩa thường gặp của cây là như nhau, và dùng định nghĩa hợp với bài toán;
- chứng minh các mệnh đề về cây bằng quy nạp, với bước quy nạp là một lá;
- tìm một cây khung của một đồ thị liên thông, và một cây khung nhỏ nhất của một đồ thị có trọng số bằng thuật toán Kruskal và thuật toán Prim;
- chứng minh tính chất lát cắt và tính đúng của thuật toán Kruskal;
- giải thích cấu trúc union-find với phép hợp theo kích thước và phép nén đường đi;
- đếm các cây nhị phân, tính mã Prüfer của một cây có nhãn và tìm cây của một mã;
- chứng minh công thức Cayley.

## Kiến thức cần có

Bạn cần Chương 10: hành trình, đường đi, chu trình, thành phần liên thông, cầu (@prop:conn-bridge-cycle) và các cây tìm kiếm của tìm kiếm theo chiều rộng. Từ Chương 3, bạn cần các đường đi trên lưới của @cor:bin-paths-below, và từ Chương 7 các số Catalan (@def:catalan-number). Từ F1, bạn cần [[strong-induction|quy nạp mạnh]] và các [[bijective|song ánh]]. Mục cuối dùng định thức và ma trận Laplace từ A1, và không phần nào khác của chương phụ thuộc vào mục đó.
