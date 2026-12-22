---
title: "Ghi chú"
source: content/N9-partial-differential-equations/11-fourier-fundamental/notes.md
source_hash: "cb3594ea"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các công thức của Poisson và Kirchhoff có trước mọi lý thuyết về nghiệm cơ bản. Lý thuyết phân bố của Schwartz cho khái niệm này dạng chính xác của nó [@schwartz1950]. Ehrenpreis [@ehrenpreis1954] và Malgrange [@malgrange1956] chứng minh rằng mỗi toán tử với hệ số hằng có một nghiệm cơ bản (@exr:pfs-malgrange1956). Wagner công bố công thức ngắn của @thm:pfs-malgrange năm 2009 [@wagner2009].

Không lâu sau định lý này, Lewy làm các chuyên gia ngạc nhiên. Phương trình cấp $1$ của ông có các hệ số bậc $1$ và một vế phải trơn, và không có nghiệm trên bất kỳ tập mở nào [@lewy1957] (@exr:pfs-lewy1957).

Sommerfeld nghiên cứu các hàm Green của phương trình Helmholtz năm 1912 và tìm ra điều kiện ở vô cực [@sommerfeld1912]. Klein [@klein1926] và Gordon [@gordon1926] viết phương trình của @prop:pfs-klein-gordon năm 1926, như một phương trình sóng cho electron tuân theo thuyết tương đối.

## Đi tiếp từ đây

Với hệ số biến thiên, người ta cố định các hệ số tại một điểm, lấy nghiệm cơ bản tại đó, rồi sửa sai số. Parametrix của @eq:pfs-parametrix là bước đầu tiên của phương pháp này. Sự tán sắc là khởi đầu của lý thuyết sóng phi tuyến, trong đó sự trải rộng của một bó sóng có thể cân bằng với sự dốc lên của nó.

## Sách khác

[@evans2010, Section 4.3] có các phương pháp biến đổi, với các phương trình của chương này. [@folland1995, Chapters 4 and 5] suy ra các nhân nhiệt và nhân sóng bằng phân bố. [@hormander1983, Chapter VII] có lý thuyết tổng quát.

Mathlib có biến đổi của các phân bố ôn hòa, với `TemperedDistribution.fourier_delta_zero` cho $\hat\delta = 1$ và `TemperedDistribution.laplacian_eq_fourierMultiplierCLM` cho ký hiệu của toán tử Laplace [@mathlib2026]. Định lý Malgrange-Ehrenpreis chưa có trong Mathlib.
