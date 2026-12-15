---
title: Bình phương tối thiểu
source: content/A1-linear-algebra/11-least-squares/index.md
source_hash: "4bc63b0b"
translator: agent
reviewed_by: ""
---

Ở Chương 4, hệ có các cột $\mathbf{a}_1 = (1, 1, 0)$, $\mathbf{a}_2 = (0, 1, 1)$ và vế phải $\mathbf{b} = (1, 0, 0)$ không có nghiệm, vì $\mathbf{b}$ nằm ngoài mặt phẳng của các cột. Chương này tìm vectơ $\hat{\mathbf{x}}$ đưa ta tới gần nhất. Đó là $\hat{\mathbf{x}} = (\tfrac23, -\tfrac13)$, và $A\hat{\mathbf{x}} = (\tfrac23, \tfrac13, -\tfrac13)$ là chân đường vuông góc hạ từ $\mathbf{b}$ xuống mặt phẳng, như @fig:least-squares-opening cho thấy. Phần còn lại $\mathbf{b} - A\hat{\mathbf{x}} = (\tfrac13, -\tfrac13, \tfrac13)$ có độ dài $1/\sqrt3$, và không có $\mathbf{x}$ nào khác cho một phần còn lại ngắn hơn.

::: figure fig:least-squares-opening {fig=a1-least-squares-opening width=0.7}
Hệ $A\mathbf{x} = \mathbf{b}$ với các cột $\mathbf{a}_1 = (1, 1, 0)$, $\mathbf{a}_2 = (0, 1, 1)$ và $\mathbf{b} = (1, 0, 0)$ không có nghiệm. Nghiệm bình phương tối thiểu $\hat{\mathbf{x}} = (\tfrac23, -\tfrac13)$ đưa $A\hat{\mathbf{x}}$ tới hình chiếu $\mathbf{p}$ của $\mathbf{b}$ lên $C(A)$, và phần dư $\mathbf{r} = (\tfrac13, -\tfrac13, \tfrac13)$ trực giao với mặt phẳng.
:::

Dữ liệu luôn sinh ra những hệ như vậy. Mỗi phép đo cho một phương trình, và số phép đo nhiều hơn số ẩn để các sai số đo có thể bù trừ cho nhau. Khi đó các phương trình hơi mâu thuẫn với nhau, và không có $\mathbf{x}$ nào thỏa mãn tất cả. Phương pháp bình phương tối thiểu chọn $\mathbf{x}$ làm cho tổng bình phương các sai số nhỏ nhất. Theo ngôn ngữ của Chương 10, nó chiếu $\mathbf{b}$ lên không gian cột. Chương này rút ra hệ phương trình chuẩn từ hình ảnh đó, khớp đường thẳng, đa thức, đường tròn và quỹ đạo với dữ liệu, và giải bài toán một cách ổn định bằng $A = QR$. Với cùng các phép chiếu, chương này xấp xỉ hàm số bằng tổng các hàm sin và cosin, và kết thúc bằng cái nhìn đầu tiên về việc sai số trong dữ liệu làm nghiệm thay đổi ra sao.

## Mục tiêu

Học xong chương này, bạn có thể:

- giải thích nghiệm bình phương tối thiểu là gì, và vì sao nó chính là phép chiếu của Chương 10 nói theo cách khác;
- viết và giải hệ phương trình chuẩn $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$, và xác định khi nào nghiệm là duy nhất;
- khớp một đường hồi quy, một đa thức, một đường tròn hay một đường cônic với các điểm dữ liệu;
- giải bài toán bình phương tối thiểu bằng phân tích $A = QR$, và giải thích vì sao máy tính dùng nó thay cho hệ phương trình chuẩn;
- tìm xấp xỉ tốt nhất của một hàm số đã lấy mẫu bằng một tổng các hàm sin và cosin với các hệ số Fourier;
- ước lượng một sai số trong dữ liệu có thể làm nghiệm bình phương tối thiểu thay đổi bao nhiêu.

## Kiến thức cần có

Bạn cần [[inner-product|tích trong]], [[orthogonal-complement|phần bù trực giao]], [[orthogonal-projection|phép chiếu trực giao]] và [[projection-matrix|ma trận chiếu]] của Chương 10, cùng định lý xấp xỉ tốt nhất và [[qr-factorization|phân tích QR]]. Từ Chương 3 đến Chương 5, bạn cần ma trận [[transpose]], [[column-space|không gian cột]], [[null-space|không gian null]], tính [[linear-independence|độc lập tuyến tính]] và [[rank-of-matrix|hạng]]. @sec:normal-equations dùng [[determinant]] của Chương 7 một lần, để đo diện tích.
