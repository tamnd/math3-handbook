---
title: Ma trận thưa và các phương pháp trực tiếp
source: content/C3-numerical-linear-algebra/08-sparse-direct/index.md
source_hash: "82106a68"
translator: agent
reviewed_by: ""
---

Toán tử Laplace rời rạc 5 điểm trên một lưới $100 \times 100$ điểm có $n = 10{,}000$ hàng, nhưng chỉ 49,600 trong số $10^{8}$ phần tử của nó khác không. Lưu dưới dạng một mảng dày đặc, nó chiếm 800 megabyte, còn lưu theo các phần tử khác không thì chưa tới một megabyte. Nhân tử Cholesky của nó theo thứ tự tự nhiên có 1,000,099 phần tử khác không; theo một thứ tự khác của cùng các ẩn đó, nó có 221,032. @fig:spm-opening cho thấy hiệu ứng này trên một lưới $10 \times 10$.

::: figure fig:spm-opening {fig=c3-spm-opening width=0.9}
Ma trận 5 điểm của lưới $10 \times 10$ theo thứ tự tự nhiên, $n = 100$. (a) Ma trận có 460 phần tử khác không, mỗi phần tử một dấu chấm. (b) Tam giác dưới của nhân tử Cholesky $L$ của nó có 1,009 phần tử khác không. Đó là 280 phần tử của tam giác dưới của $A$ (màu đen) và 729 phần tử mới (màu nhấn), lấp đầy dải băng.
:::

C1 đã định nghĩa phần tử lấp đầy và chỉ ra rằng việc khử một ẩn nối các đỉnh kề của nó trong đồ thị của ma trận. Ở đây ta biến điều này thành một lý thuyết và thành các chương trình. Định lý đường đi lấp đầy cho các phần tử khác không của nhân tử trước khi tính bất kỳ số nào. Cây khử cho mẫu của mỗi hàng, số phần tử của mỗi cột và thứ tự của công việc song song. Sau đó ta so sánh bốn thứ tự: thứ tự băng, Cuthill-McKee ngược, bậc nhỏ nhất và chia cắt lồng nhau. Trên lưới, chia cắt lồng nhau cho khối lượng công việc ít nhất mà một thứ tự bất kỳ có thể cho, sai khác một hằng số nhân.

Lý thuyết dành cho các ma trận đối xứng xác định dương, ở đó Cholesky không cần chọn trụ và thứ tự có thể được chọn trước. Các chương trình nằm trong `examples/C3/sparse/`.

## Mục tiêu

Sau chương này bạn có thể:

- lưu một ma trận thưa ở dạng tọa độ, dạng hàng thưa nén và dạng cột thưa nén, và nhân nó với một vectơ;
- tìm các phần tử khác không của một nhân tử Cholesky từ đồ thị của ma trận;
- dựng cây khử và dùng nó cho phân tích ký hiệu và công việc song song;
- sắp thứ tự một ma trận bằng Cuthill-McKee ngược, bậc nhỏ nhất và chia cắt lồng nhau, và so sánh phần lấp đầy và khối lượng công việc;
- chứng minh rằng chia cắt lồng nhau phân tích lưới $k \times k$ với $O(k^{2} \log k)$ phần tử khác không và $O(k^{3})$ flop;
- nói được siêu nút, phương pháp đa mặt trước và chọn trụ ngưỡng thêm gì vào một bộ giải thưa.

## Kiến thức cần có

Từ C1: [[sparse-matrix|ma trận thưa]] (@sec:dls-sparse), [[fill-in|phần tử lấp đầy]] (@def:dls-fill-in), phép khử trên đồ thị (@prop:dls-graph-elimination), [[band-matrix|ma trận băng]] (@def:dls-band, @prop:dls-band-lu), [[cholesky-factorization|phân tích Cholesky]] và [[discrete-laplacian|toán tử Laplace rời rạc]] (@def:itm-discrete-laplacian). Từ A1: [[adjacency-matrix|ma trận kề]] (@def:adjacency-matrix) và [[graph-laplacian|ma trận Laplace]] của đồ thị (@def:graph-laplacian). Ta giải thích các từ đỉnh, cạnh, đường đi và cây ở chỗ ta dùng chúng, và mục cuối nối chúng với D1.
