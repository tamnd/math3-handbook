---
title: "Bậc, độ nhạy và định lý Huang"
source: content/D9-boolean-functions/03-degree-and-sensitivity/index.md
source_hash: "614415fd"
translator: agent
reviewed_by: ""
---

Một hàm Boole có thể phức tạp theo nhiều cách. Một chương trình có thể phải đọc nhiều bit đầu vào. Tại một điểm, có thể có nhiều bit mà chỉ cần đổi riêng một bit trong số đó là giá trị của hàm đổi. Đa thức của hàm có thể có bậc cao. Chương này định nghĩa năm số đo như vậy và so sánh chúng với nhau. Trong gần ba mươi năm, một phép so sánh vẫn còn mở: phép so sánh độ nhạy với các số đo kia. Năm 2019, H. Huang giải quyết nó bằng một lập luận ngắn về hình lập phương và một ma trận có dấu.

::: figure fig:dsen-five {fig=d9-dsen-five width=0.5}
Năm trong tám đỉnh của hình lập phương $Q_3$, vẽ bằng các chấm tô kín. Mỗi cạnh đậm nối hai chấm tô kín. Chấm ở giữa đường đi có hai đỉnh kề được tô kín, và không có tập năm đỉnh nào tốt hơn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính độ sâu $D(f)$, các độ phức tạp chứng chỉ $C^0(f)$, $C^1(f)$ và $C(f)$, độ nhạy $s(f)$, độ nhạy theo khối $\mathrm{bs}(f)$ và bậc $\deg f$ của một hàm Boole nhỏ, và chứng minh dãy bất đẳng thức $s \le \mathrm{bs} \le C \le D$;
- chứng minh $D \le C^0 C^1$, $C \le s \cdot \mathrm{bs}$ và $\deg f \le D(f)$, và đưa ra các hàm cho thấy độ chênh giữa các số đo;
- dùng tính nguyên của các hệ số để chứng minh rằng một hàm Boole bậc $d$ phụ thuộc vào không quá $d 2^{d-1}$ bit;
- chứng minh bất đẳng thức của anh em Markov, và dùng nó cùng một phép lấy trung bình theo các lớp của hình lập phương để chứng minh $\mathrm{bs}(f) \le 2 (\deg f)^2$;
- chứng minh định lý Huang bằng một ma trận có dấu và một lập luận đan xen, và suy ra $s(f) \ge \sqrt{\deg f}$ và $\mathrm{bs}(f) \le 2 s(f)^4$.

## Kiến thức cần có

Bạn cần khai triển Fourier của Chương 1: [[fourier-expansion-cube|khai triển]] và tính duy nhất của nó (@thm:wcub-expansion), đẳng thức Parseval (@thm:wcub-parseval) và các hệ số của một [[random-restriction|hạn chế]] (@prop:wcub-restriction). Từ Chương 2, bạn cần [[influence-of-coordinate|độ ảnh hưởng]] của một tọa độ và [[total-influence|tổng độ ảnh hưởng]] $\mathbf{I}[f]$ (@def:infl-influence) cùng các công thức của chúng theo các hệ số (@prop:infl-fourier). @sec:dsen-signs và @sec:dsen-huang dùng [[hypercube-graph|đồ thị siêu lập phương]] $Q_n$ (@def:graph-hypercube), các [[induced-subgraph|đồ thị con cảm sinh]], [[spectral-decomposition|định lý phổ]] cho một [[symmetric-matrix|ma trận đối xứng]] thực (@thm:spectral-real), [[rayleigh-quotient|thương Rayleigh]] (@thm:rayleigh) và đẳng thức giữa [[trace|vết]] và tổng các trị riêng (@thm:trace-det-eigenvalues). @sec:dsen-markov dùng định lý giá trị trung bình và sự kiện rằng một đa thức khác không bậc $m$ có không quá $m$ nghiệm.
