---
title: Ghi chú
source: content/P4-stochastic-processes/09-gaussian-processes/notes.md
source_hash: "d7341f41"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định lý của James Mercer về khai triển một nhân có từ năm 1909 [@mercer1909]. Norbert Wiener đặt phân phối của chuyển động Brown lên một không gian hàm năm 1923 [@wiener1923]. George Uhlenbeck và Leonard Ornstein nghiên cứu vận tốc và độ dời của một hạt chịu ma sát năm 1930 [@uhlenbeckornstein1930]. Cuốn sách năm 1953 của Joseph Doob trình bày kỹ các quá trình dừng và các quá trình Gauss [@doob1953]. Benoit Mandelbrot và John Van Ness nghiên cứu các chuyển động Brown phân thứ dưới tên gọi này năm 1968 [@mandelbrotvanness1968]. Kari Karhunen và Michel Loève đặt tên cho khai triển của Mục 9.6.

Hiệp phương sai cho Mauna Loa là của Carl Rasmussen và Christopher Williams (2006). Dữ liệu của họ kết thúc ở năm 2003 [@rasmussenwilliams2006, Section 5.4.3].

## Đi tiếp từ đây

Chương 10 đưa ra một điều kiện trên hiệp phương sai để tồn tại một phiên bản có quỹ đạo liên tục.

## Sách khác

Doob (1953) cho các quá trình dừng [@doob1953]. Rasmussen và Williams (2006) cho hồi quy và việc chọn hiệp phương sai [@rasmussenwilliams2006].

## Lean

Mathlib có `ProbabilityTheory.IsGaussianProcess`, tính độc lập của các quá trình có phân phối Gauss đồng thời khi các hiệp phương sai bằng không, và các phân phối hữu hạn chiều của chuyển động Brown. @exr:gpr-lean-min dùng đến phần cuối này. Chúng tôi không biết có quá trình Ornstein-Uhlenbeck, độ đo phổ của một quá trình hay định lý Mercer nào trong Mathlib [@mathlib2026].
