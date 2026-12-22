---
title: "Ví dụ và phân loại"
source: content/N9-partial-differential-equations/01-examples-classification/index.md
source_hash: "098a7372"
translator: agent
reviewed_by: ""
---

Một thanh kim loại mảnh nằm dọc theo đoạn $[0, \pi]$, và hai đầu của nó được giữ ở nhiệt độ $0$. Bây giờ bạn phải biết gì để biết nhiệt độ tại một thời điểm về sau? @fig:pcl-opening vẽ ba thanh với nhiệt độ ban đầu khác nhau. Phương trình truyền nhiệt là một cho cả ba thanh, và nó không xác định nhiệt độ cho đến khi trạng thái ban đầu được cho.

::: figure fig:pcl-opening {fig=n9-pcl-opening width=0.95}
Ba phân bố nhiệt độ của một thanh có hai đầu được giữ ở $0$. (a) Tại thời điểm $t = 0$: $\sin x$, $\sin x + \frac12 \sin 3x$ và $\sin x - \frac12 \sin 2x$. (b) Cũng các thanh đó tại $t = 0.4$, khi phương trình là $u_t = u_{xx}$. Phần $\sin 3x$ gần như đã mất, và phần $\sin 2x$ còn nhỏ.
:::

Một phương trình đạo hàm riêng là một phương trình liên hệ một hàm nhiều biến với các đạo hàm riêng của nó. Với một phương trình vi phân thường cấp $m$, giá trị và $m - 1$ đạo hàm tại một điểm chọn ra một nghiệm. Với một phương trình đạo hàm riêng, dữ kiện đúng phụ thuộc vào phương trình: chúng có thể được cho trên toàn bộ biên, hoặc tại một thời điểm, hoặc trên cả hai. Với dữ kiện sai, một sai số nhỏ có thể tăng không bị chặn.

Chương này sắp xếp các phương trình của cuốn sách theo đại số của các đạo hàm cấp cao nhất của chúng. Với mỗi loại, chương hỏi dữ kiện nào cho đúng một nghiệm, và nghiệm đó thay đổi ít khi dữ kiện thay đổi ít.

## Mục tiêu

Sau chương này bạn có thể:

- tìm cấp của một phương trình và lớp của nó;
- rút ra các phương trình vận chuyển, truyền nhiệt, sóng và Laplace từ một định luật cân bằng;
- tìm loại của một phương trình cấp hai, và đưa nó về dạng chính tắc khi có hai biến;
- tính một ký hiệu chính và các mặt đặc trưng của nó;
- chứng tỏ rằng bài toán Cauchy cho phương trình Laplace đặt không chỉnh;
- chứng minh định lý Cauchy-Kovalevskaya cho các hệ tuyến tính, cùng với khoảng thời gian mà chứng minh cho;
- giải thích vì sao phương trình truyền nhiệt với dữ kiện giải tích có thể có một chuỗi lũy thừa phân kỳ.

## Kiến thức cần có

Từ N2 bạn cần định lý Schwarz (@thm:schwarz), quy tắc dây chuyền (@thm:chain-rule-rn), định lý hàm ngược (@thm:inverse-function) và định lý divergence (@thm:gauss-general). Từ N4 bạn cần định lý tồn tại cho phương trình vi phân thường và sự phụ thuộc trơn vào giá trị ban đầu (@thm:exu-picard-lindelof, @cor:dep-ck). Từ N5 bạn cần các ước lượng Cauchy và chuỗi của các hàm chỉnh hình (@thm:cif-estimates, @cor:cif-series). Mục 1.4 dùng định lý phổ và luật quán tính Sylvester (@thm:spectral-real, @thm:form-sylvester). Mục 1.5 dùng phương trình truyền nhiệt trên đường tròn của N8 (@thm:fwrk-heat), và một bài tập dùng nguyên lý phản xạ của N5 (@thm:harm-schwarz-reflection).

Chỉ số dưới là đạo hàm riêng: $u_t = \partial u/\partial t$ và $u_{xy} = \partial^2 u / \partial y \, \partial x$. Với $x \in \mathbb{R}^n$, gradient $\nabla u$ và [[laplacian|toán tử Laplace]] $\Delta u = \sum_j u_{x_j x_j}$ chỉ dùng các biến không gian. Ký hiệu $U$ chỉ một tập mở trong $\mathbb{R}^n$.
