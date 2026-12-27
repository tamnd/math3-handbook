---
title: "Hàm dưới môđun"
source: content/C7-combinatorial-optimization/09-submodular-functions/index.md
source_hash: "598337a7"
translator: agent
reviewed_by: ""
---

Một xưởng có thể nhận ba dự án. Chúng mang về 8, 5 và 4 nghìn curon. Nhưng trước hết xưởng phải mua máy. Dự án 1 cần các máy A và B, dự án 2 cần A, và dự án 3 cần B và C. Các máy có giá 6, 4 và 5. Hãy xét riêng từng dự án: dự án thứ nhất lỗ 2, dự án thứ hai lỗ 1, và dự án thứ ba lỗ 5. Vì thế người chủ từ chối cả ba. Như vậy có đúng không? @fig:subm-opening cho thấy các dự án và các máy.

::: figure fig:subm-opening {fig=c7-subm-opening width=0.95}
Ba dự án với khoản thu của chúng trên các cung đi từ $s$, và ba máy với chi phí của chúng trên các cung đi tới $t$. Một cung từ một dự án đến một máy có nghĩa là “cần”. Các đỉnh tô màu là lựa chọn tốt nhất: các dự án 1 và 2 cùng với các máy A và B. Các cung đậm tạo thành lát cắt ứng với lựa chọn này.
:::

Như vậy là không đúng. Các dự án 1 và 2 dùng chung máy A. Cả hai cùng nhau thu về 13 và tốn 10. Dự án thứ hai dùng một máy thì được dùng máy ấy mà không mất gì. Đây là tính chất mà cả chương này bàn đến: *những gì đã có càng nhiều, thì chi phí tăng thêm khi thêm một thứ càng ít*. Một hàm trên các tập hợp có tính chất này được gọi là dưới môđun (submodular).

Trong tập sách này, đâu đâu cũng có những hàm như vậy. Khả năng thông qua của một lát cắt là một hàm như thế, và hạng của một matroid là một hàm khác. Với các hàm trên đường thẳng thực, một độ dốc chỉ tăng làm cho hàm số lồi, và các hàm lồi có một lý thuyết về giá trị nhỏ nhất của chúng. Ta sẽ thấy rằng trong các hàm trên tập hợp, các hàm dưới môđun chính là các hàm lồi. Có một thuật toán cực tiểu hóa chúng, kèm theo một chứng minh ngắn rằng không có giá trị nào nhỏ hơn. Cực đại hóa chúng thì khó, nhưng một cách chọn tham lam cho kết quả gần với giá trị tối ưu.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định một hàm trên các tập con của một tập hữu hạn có dưới môđun hay không;
- tìm các góc của đa diện cơ sở của nó bằng thuật toán tham lam;
- mở rộng một hàm từ các góc của một hình lập phương ra cả hình lập phương, và nói được khi nào hàm mở rộng là lồi;
- dùng một vectơ để chứng minh rằng không có tập nào có giá trị nhỏ hơn;
- tính một tập có giá trị nhỏ nhất từ vectơ ngắn nhất của một đa diện;
- tìm một hàm môđun nguyên nằm giữa hai hàm trên tập hợp;
- chứng minh cách chọn tham lam $k$ phần tử tốt đến mức nào.

## Kiến thức cần có

Từ Chương 2, bạn cần các [[linear-program|bài toán quy hoạch tuyến tính]] và tính đối ngẫu của chúng (@prop:pldy-duality), các mặt và các góc (@thm:pldy-faces), các hệ nguyên đối ngẫu hoàn toàn (@def:pldy-tdi), và định lý về [[separation-problem|bài toán tách]] và bài toán tối ưu hóa (@thm:pldy-gls). Chương 7 cho [[totally-unimodular-matrix|ma trận unimodular hoàn toàn]] của hai xích (@ex:tuni-star-path). Chương 8 cho [[matroid-rank-function|hàm hạng của một matroid]] (@def:mati-rank) và định lý về hai matroid (@thm:mati-intersection). Từ C4, bạn cần các [[convex-function-rn|hàm lồi]], điểm gần nhất của một tập lồi (@thm:cvxs-projection) và phương pháp Frank-Wolfe (@prop:gdes-frank-wolfe). Từ D12, ta lấy cách chọn dự án bằng một lát cắt (@prop:flw-project-selection). Mục 9.8 dùng các bài toán [[np-hard|NP-khó]].
