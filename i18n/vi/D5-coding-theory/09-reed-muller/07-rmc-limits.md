---
title: "Các mã Reed-Muller làm được gì"
source: content/D5-coding-theory/09-reed-muller/07-rmc-limits.md
source_hash: "0623b481"
translator: agent
reviewed_by: ""
---

## Khoảng cách nhỏ

Khoảng cách tương đối của $\operatorname{RM}(r, m)$ là $2^{-r}$. Nếu nó luôn lớn hơn một số dương thì $r$ bị chặn. Khi đó số chiều là một đa thức theo $m$, và tốc độ dần tới 0. Vậy không dãy mã Reed-Muller nào với $m \to \infty$ là tốt tiệm cận (@def:cbd-asymptotically-good). Các mã có tốc độ $1/2$ là $\operatorname{RM}(r, 2r + 1)$. Độ dài của chúng là $n = 2^{2r+1}$ và khoảng cách của chúng là $2^{r+1} = \sqrt{2n}$.

Khoảng cách tối thiểu nói về mẫu lỗi xấu nhất. Trên một kênh có lỗi ngẫu nhiên, một mã có khoảng cách nhỏ vẫn có thể tốt.

## Lỗi xóa ngẫu nhiên

Xét kênh xóa nhị phân của @def:chan-bsc, kênh này xóa mỗi chữ cái với xác suất $p$. Mã là tuyến tính, nên bên nhận giải các phương trình tuyến tính để tìm các chữ cái bị xóa (@exr:chan-bec-linear). Thất bại duy nhất là khi hệ phương trình có nhiều hơn một nghiệm. Theo @exr:chan-shannon-bec, với mọi tốc độ dưới $1 - p$ có các mã có xác suất thất bại dần tới 0. Các mã Reed-Muller cũng làm được điều đó.

::: proposition prop:rmc-capacity (Mã Reed-Muller trên kênh xóa) {lean="none: the theorem of Kudekar and others uses sharp thresholds of monotone sets, which Mathlib does not have"}
Cho $0 \le p < 1$. Với mỗi $m \ge 1$, chọn một bậc $r_m$ với $0 \le r_m \le m$, sao cho tốc độ của các mã $\operatorname{RM}(r_m, m)$ dần tới một số $R < 1 - p$. Gửi một từ của $\operatorname{RM}(r_m, m)$ qua kênh xóa nhị phân với xác suất xóa $p$. Khi đó xác suất để các chữ cái đến nơi không xác định được từ đó dần tới 0 khi $m \to \infty$.
:::

S. Kudekar và năm tác giả khác đã chứng minh điều này [@kudekar2017, Theorem 27]. Vậy các mã này đạt dung lượng của kênh. Ta không chứng minh nó. Chứng minh dùng sự kiện rằng mọi ánh xạ afin khả nghịch $x \mapsto Mx + b$ của các điểm đều biến mã thành chính nó. Do đó hai vị trí bất kỳ trông giống như hai vị trí bất kỳ khác (@exr:rmc-cyclic). Với nhiều đối xứng như vậy, xác suất để một chữ cái cho trước bị mất nhảy từ gần 0 lên gần 1 trong một khoảng ngắn của $p$. Khoảng này nằm tại $1 - R$.

Các từ của tất cả $2^m$ đơn thức là các hàng của một ma trận vuông, và $\operatorname{RM}(r, m)$ dùng các hàng có bậc nhiều nhất là $r$. Các mã cực của E. Arıkan dùng những hàng khác của cùng ma trận này, được chọn theo kênh. Chúng đạt dung lượng của mọi kênh đối xứng nhị phân, và việc mã hóa và giải mã tốn $O(n \log n)$ bước với độ dài $n$ [@arikan2009]. Cuốn sách này không trình bày chúng.

## Vượt quá nửa khoảng cách

Trong mã Hadamard, nửa khoảng cách bằng một phần tư độ dài. Nếu một tỉ lệ lớn hơn các chữ cái bị sai thì có thể có nhiều từ gần, nhưng không nhiều lắm. Theo @eq:rmc-parseval, có nhiều nhất $1/\varepsilon^2$ số trong các số $\widehat{F}(a)$ có độ lớn từ $\varepsilon 2^m$ trở lên. Một thuật toán của Goldreich và Levin tìm mọi $a$ như vậy và chỉ đọc một phần nhỏ của $y$. D16 (Giả ngẫu nhiên) dùng các danh sách như vậy. Chương 13 nghiên cứu giải mã danh sách cho các mã Reed-Solomon.

D25 (Chứng minh kiểm tra được theo xác suất) viết một chứng minh thành một từ của một mã. Nhờ vậy, một người kiểm tra chỉ đọc vài ký hiệu cũng bắt được lỗi với xác suất tốt. Nó dùng các mã Hadamard và Reed-Muller cho mục đích này. Khả năng đọc cục bộ như trong @prop:rmc-local là lý do.

## Những gì ta chưa đề cập

Ta chỉ đếm các trọng số với bậc 1. Còn thiếu các bộ giải mã dùng công thức đệ quy $(u, u + v)$, và cả các lỗi trên kênh nhị phân đối xứng vượt quá nửa khoảng cách.

## Các hàm của logic {#sec:rmc-link-f2 link=F2}

F2 viết các [[boolean-function|hàm Boole]] bằng các phép nối logic. @prop:rmc-polynomials nói rằng hằng 1, tổng modulo 2 và phép hội là đủ để viết mọi hàm như vậy. Các hệ số $a_S$ cho một dạng chuẩn tắc, và @alg:rmc-encode tìm ra nó từ một bảng chân trị.

::: check chk:rmc-limits
1. Tìm tốc độ và khoảng cách tương đối của $\operatorname{RM}(4, 9)$.
2. Xác suất xóa là $p = 0.4$. Với những giới hạn $R$ nào của tốc độ thì @prop:rmc-capacity nói rằng xác suất thất bại dần tới 0?
3. Có nhiều nhất bao nhiêu $a$ thỏa $|\widehat{F}(a)| \ge 2^m/4$, nếu $F$ chỉ nhận các giá trị 1 và $-1$?
:::
