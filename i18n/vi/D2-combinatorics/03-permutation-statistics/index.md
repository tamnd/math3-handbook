---
title: "Thống kê hoán vị: nghịch thế, điểm giảm và số Euler"
source: content/D2-combinatorics/03-permutation-statistics/index.md
source_hash: "54166c72"
translator: agent
reviewed_by: ""
---

@fig:pst-opening xếp 24 hoán vị của $[4]$ theo số nghịch thế của chúng, tức các cặp phần tử đứng sai thứ tự. Các hàng có kích thước $1, 3, 5, 6, 5, 3, 1$, là các hệ số của $(1 + q)(1 + q + q^2)(1 + q + q^2 + q^3)$. Vì sao lại xuất hiện một tích? Và vì sao tổng các vị trí của các điểm giảm cho cùng các hàng đó? Chương này trả lời cả hai câu hỏi, trước hết bằng đa thức rồi bằng song ánh.

::: figure fig:pst-opening {fig=d2-pst-opening width=1.0}
24 hoán vị của $[4]$ xếp thành hàng theo số nghịch thế của chúng, từ 0 ở trên cùng đến 6 ở dưới cùng. Một đoạn nối hai hoán vị khi một phép đổi chỗ hai phần tử kề nhau đang theo thứ tự tăng biến hoán vị này thành hoán vị kia. Màu và kiểu nét của đoạn cho biết vị trí của phép đổi chỗ, và mỗi phép đổi chỗ thêm một nghịch thế.
:::

Một thống kê hoán vị là một số gắn với mỗi hoán vị, chẳng hạn số chu trình, số nghịch thế hay số điểm giảm. Phân phối của nó là một hàng các số đếm, và đa thức sinh của nó chứa hàng đó. Chương này chứng minh rằng nghịch thế và chỉ số chính có cùng một đa thức, và rằng điểm giảm và điểm vượt có cùng một đa thức, là đa thức Euler. Các số Euler của hoán vị dẫn tới đẳng thức Worpitzky và chuỗi của Euler cho các lũy thừa. Mục cuối chuyển sang các mẫu: các hoán vị tránh một mẫu độ dài 3 được đếm bởi các số Catalan, và các hoán vị tránh $231$ chính là các hoán vị mà một ngăn xếp sắp xếp được.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính các nghịch thế, điểm giảm, chỉ số chính, điểm vượt và kỷ lục của một hoán vị, cùng các đa thức sinh của chúng trên $S_n$;
- chuyển qua lại giữa một hoán vị và mã Lehmer của nó, và chứng minh công thức tích cho đa thức nghịch thế;
- chứng minh định lý MacMahon bằng phép chèn, và chạy song ánh Foata cùng song ánh ngược của nó;
- tính các số Euler của hoán vị bằng công thức truy hồi của chúng, và chứng minh đẳng thức Worpitzky và chuỗi của Euler;
- chạy song ánh cơ bản, và dùng nó để chứng minh rằng chu trình và kỷ lục, cũng như điểm vượt và điểm giảm, có cùng phân phối;
- đếm các hoán vị tránh các mẫu độ dài 3, và quyết định bằng một ngăn xếp hoặc bằng mẫu $231$ xem một hoán vị có sắp được bằng ngăn xếp hay không.

## Kiến thức cần có

Từ D1 bạn cần [[permutation|hoán vị]] (Chương 2), [[catalan-number|số Catalan]] (Chương 7), và [[cycle-decomposition|các chu trình]] của một hoán vị cùng [[stirling-first-kind|số Stirling loại một]] (Chương 8). Từ A1 bạn cần [[permutation-sign|dấu của một hoán vị]] (Chương 7). Từ Chương 1 bạn cần [[dyck-path|đường Dyck]].
