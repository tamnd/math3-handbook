---
title: "Số chiều VC và các luật đều"
source: content/P8-high-dimensional-probability/09-vc-dimension/index.md
source_hash: "ac16d63a"
translator: agent
reviewed_by: ""
---

Tỉ lệ các điểm của một mẫu nằm trong một tập cố định gần bằng xác suất của tập đó. Một chương trình học từ dữ liệu cần điều này cho mọi tập của một lớp cùng một lúc, vì chương trình chọn một tập sau khi đã thấy mẫu. Với một số lớp, sai số lớn nhất tiến tới $0$, với cùng một tốc độ cho mọi phân phối. Với các lớp khác, không có tốc độ nào như vậy, và sai số có thể luôn bằng $1$. @fig:vcu-opening cho thấy mỗi loại một lớp.

::: figure fig:vcu-opening {fig=p8-vcu-opening width=1.0 panels=2}
Các điểm có phân phối đều trên $[0, 1]$. (a) Tỉ lệ $F_N(t)$ của $N = 20$ điểm (các vạch trên trục) nằm trong nửa đường thẳng $(-\infty, t]$, và xác suất $t$ của nửa đường thẳng này (đường mảnh). Sai số lớn nhất tại đoạn thẳng đứng nét đậm. (b) Sai số lớn nhất trên mọi nửa đường thẳng với $N$ điểm đầu tiên của một mẫu dài (các chấm), đường $1/\sqrt N$ (nét đứt), và sai số lớn nhất trên mọi tập hữu hạn (nét liền ở mức $1$). Cả hai trục có thang lôgarit.
:::

Một số nguyên phân biệt hai trường hợp này. Số chiều VC của một lớp là số phần tử của tập hữu hạn lớn nhất có mọi tập con đều được lớp cắt ra. Với các nửa mặt phẳng, số chiều này là $3$, còn với tất cả các đa giác, số chiều này là vô cực. Chứng minh có hai bước: các dấu ngẫu nhiên loại bỏ phân phối chưa biết, và sau đó chỉ còn số các dạng khác nhau trên mẫu là quan trọng.

## Mục tiêu

Sau chương này bạn có thể:

- thay sai số của một mẫu bằng một tổng có các dấu ngẫu nhiên;
- tìm số chiều VC của một lớp tập hợp, kèm theo chứng minh;
- chặn số tập con mà một lớp cắt ra từ $N$ điểm;
- xác định xem một lớp tập hợp có thỏa mãn một luật số lớn đều hay không, và chặn sai số;
- phủ một lớp có số chiều hữu hạn bằng ít tập;
- chặn sai số cho các hàm tuyến tính trong một không gian có số chiều có thể lớn hơn cỡ mẫu;
- đánh giá một quy tắc được chọn vì là quy tắc tốt nhất trên một mẫu;
- tính hàm tăng trưởng của một lớp hữu hạn và một trung bình Rademacher.

## Kiến thức cần có

Chương 1: @prop:sgv-maximum. Chương 6: @def:rmn-covering, @prop:rmn-packing. P1: @thm:hoeffding, @thm:union-bound, @thm:chebyshev-inequality, @thm:borel-cantelli-first. P3: @prop:slaw-glivenko-cantelli, @prop:mart-azuma, @thm:mart-doob-lp. N6: @thm:lsp-holder. D1: @thm:choose-counts-subsets. Mục 5.6 chỉ được dùng để so sánh các hằng số.

Trong chương này, $N$ là cỡ mẫu, và $N(T, d, \varepsilon)$ với ba đối số là một số phủ. Hàm chỉ của $A$ là $\mathbf{1}_A$, và $A \mathbin{\triangle} A'$ là tập các điểm thuộc đúng một trong hai tập $A$ và $A'$. Một dấu ngẫu nhiên có chỉ số, như trong $\varepsilon_1$, còn $\varepsilon$ không có chỉ số là một số nhỏ. Mọi lôgarit đều là lôgarit tự nhiên.

Các chương trình nằm trong `examples/P8/vc/`.
