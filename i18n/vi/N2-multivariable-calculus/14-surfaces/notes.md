---
title: Ghi chú
source: content/N2-multivariable-calculus/14-surfaces/notes.md
source_hash: "ada923e0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Archimedes tìm ra diện tích mặt cầu trong *Về mặt cầu và hình trụ*, vào thế kỷ thứ ba trước Công nguyên [@heath1897]. Nó bằng bốn lần diện tích của một đường tròn lớn, và nó bằng diện tích mặt xung quanh của hình trụ ngoại tiếp mặt cầu. @exr:surf-hat-box cho một chứng minh bằng các tích phân của chương này.

Định nghĩa diện tích bằng các khối đa diện nội tiếp xuất hiện trong giáo trình giải tích của Serret năm 1868 [@serret1868]. Khoảng năm 1880, Hermann Amandus Schwarz phát hiện rằng định nghĩa này sai, với các đèn lồng của @sec:surf-area, và ông mô tả chúng trong một lá thư gửi Angelo Genocchi. Giuseppe Peano, khi đó là học trò của Genocchi, tự mình tìm ra cùng ví dụ đó vào năm 1882 [@kennedy1980]. Charles Hermite, người đã giảng định nghĩa của Serret, đưa ví dụ này vào lần xuất bản thứ hai của bài giảng của ông năm 1883. Schwarz in bản trình bày của chính mình trong tuyển tập công trình của ông năm 1890 [@schwarz1890]. Ví dụ này dẫn đến việc tìm một định nghĩa diện tích cho các mặt chỉ liên tục, một việc chỉ hoàn tất vào thế kỷ hai mươi.

Dải một phía mang tên August Ferdinand Möbius, người mô tả nó trong một công trình về thể tích của các khối đa diện, in năm 1865 [@mobius1865]. Johann Benedict Listing tìm ra nó vào khoảng cùng thời gian, năm 1858, và ông công bố nó trước, năm 1862 [@listing1862].

## Đi tiếp từ đây

Chương 15 dùng tích phân thông lượng trong hai định lý lớn của giải tích vectơ. Định lý Stokes nói rằng thông lượng của rot của một trường qua một mặt bằng tích phân đường của trường đó quanh biên của mặt. Định lý Gauss nói rằng thông lượng ra khỏi một mặt kín bằng tích phân bội ba của độ phân kỳ trên khối bên trong nó. Định lý này giải thích các số 3 và $4\pi$ của @ex:surf-cube-flux và @ex:surf-inverse-square. Chương 16 viết hàm dưới dấu tích phân $\mathbf{F}(\mathbf{r}) \cdot (\mathbf{r}_u \times \mathbf{r}_v) \, du \, dv$ dưới dạng kéo lùi của một dạng vi phân bậc 2, và quy tắc dấu của @thm:flux-reparametrization trở thành một tính chất của các dạng. Các mặt định hướng được và dải Möbius xuất hiện lại trong tô pô, và diện tích của một mặt xuất hiện lại trong lý thuyết độ đo dưới dạng độ đo Hausdorff hai chiều.

## Sách khác

[@spivak1965, Chapter 5] định nghĩa các đa tạp trong $\mathbb{R}^n$, các định hướng của chúng, và phần tử thể tích, chứa diện tích mặt của chương này. [@hubbard2015, Chapter 5] định nghĩa thể tích của một đa tạp bằng các phép tham số hóa, và chứng minh rằng nó không phụ thuộc vào phép tham số hóa. Trong Mathlib, tích có hướng là `crossProduct` với ký hiệu `⨯₃`, và các sự kiện của @prop:cross-orthogonal là `dot_self_cross` và `cross_dot_cross` [@mathlib2026]. Mathlib có độ đo Hausdorff, nhưng chưa có tích phân mặt trên một mặt tham số hóa.
