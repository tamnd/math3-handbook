---
title: "Ghi chú"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/notes.md
source_hash: "ec1f5e63"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1753, Daniel Bernoulli khẳng định rằng mọi chuyển động của một dây đàn là tổng của các sóng sin, mỗi sóng ứng với một âm [@bernoulli1753]. (Tập kỷ yếu mang năm 1753, nhưng được in năm 1755.) Bằng chứng của ông đến từ âm nhạc, vì người ta nghe thấy nhiều âm của một dây đàn cùng lúc. Fourier biến phương pháp này thành một công cụ cho phương trình truyền nhiệt, với các tích phân cho các hệ số [@fourier1822]. Ernst Chladni rắc cát lên các tấm, kéo cây vĩ của đàn vĩ cầm dọc theo mép tấm, và công bố hình vẽ các đường nút năm 1787 [@chladni1787].

Các đa thức điều hòa trên mặt cầu bắt nguồn từ thiên văn học. Legendre và Laplace cần chúng trong những năm 1780 để tính lực hút của các vật gần như hình cầu. Bài báo của Laplace khai triển thế vị thành chuỗi của @sec:psv-sphere [@laplace1785].

Weyl chứng minh luật của @sec:psv-weyl năm 1912, bằng các bất đẳng thức giữa các trị riêng của các toán tử tích phân [@weyl1912]. Tên bài báo của ông nêu một lý do cho câu hỏi này, đó là lý thuyết bức xạ trong một hốc. Ở đó người ta phải đếm các sóng có tần số dưới một ngưỡng cho trước. Năm 1920, Courant chứng minh lại định lý bằng công thức min-max, kèm một chặn cho sai số [@courant1920]. Chứng minh bằng các hình lập phương trong chương này đi theo ý tưởng của ông. Bài giảng năm 1966 của Kac hỏi liệu người ta có thể nghe ra hình dạng của một cái trống hay không [@kac1966]. Gordon, Webb và Wolpert đã tìm ra hai cái trống có cùng các âm [@gordonwebbwolpert1992].

## Đi tiếp từ đây

Chương 8 dùng không gian năng lượng cho cực tiểu giải $-\Delta u = f$, và dùng tốc độ $\lambda_1$ cho sự suy giảm của một năng lượng. Chương 11 xét các phương trình trên toàn không gian, ở đó một tích phân Fourier thay cho chuỗi. N11 phát triển không gian năng lượng thành lý thuyết các không gian Sobolev và trả lời khi nào các $\varphi_k$ liên tục đến tận biên. Trong N10, toán tử $-\Delta$ trên $V(U)$ trở thành một ví dụ về toán tử tự liên hợp không bị chặn.

## Sách khác

[@strauss2008, Chapters 4 to 6, 10 and 11] có phương pháp tách biến, hình tròn và hình cầu với nhiều bài toán, và công thức min-max cùng luật Weyl cho các miền phẳng. [@evans2010, Section 6.5] chứng minh sự tồn tại của các hàm riêng trong các không gian Sobolev và tính chất của hàm riêng thứ nhất.

Mathlib có định lý phổ cho các toán tử tự liên hợp compact và `IsSelfAdjoint.hasEigenvector_of_isMinOn`, định lý tìm một vectơ riêng tại một điểm cực tiểu của thương Rayleigh [@mathlib2026]. Các hàm riêng của toán tử Laplace trên một tập mở, công thức của Courant cho chúng và luật Weyl chưa có trong Mathlib.
