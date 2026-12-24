---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/11-applications/notes.md
source_hash: "c5096bf2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1999, Mark Rudelson chứng minh rằng một mẫu có cỡ $n \log n$ là đủ với một vectơ đẳng hướng bị chặn [@rudelson1999]. Nikhil Srivastava và Roman Vershynin bỏ được lôgarit dưới các điều kiện yếu về các mômen [@srivastavavershynin2013]. Vladimir Koltchinskii và Karim Lounici chứng minh cận với hạng hữu hiệu cho các vectơ Gauss, từ cả hai phía [@koltchinskiilounici2017].

Lấy mẫu nén bắt đầu vào khoảng năm 2005. Emmanuel Candès, Justin Romberg và Terence Tao khôi phục các tín hiệu thưa từ một số ít hệ số Fourier ngẫu nhiên [@candesrombergtao2006], và David Donoho đặt tên cho lĩnh vực này [@donoho2006]. Tính đẳng cự hạn chế có trong một bài báo của Candès và Tao [@candestao2005]. Chứng minh của @thm:aps-isometry bằng cận hợp trên các giá là theo Richard Baraniuk và các đồng tác giả [@baraniuk2008].

Gordon phát biểu định lý thoát của ông vào năm 1988 [@gordon1988]. Rudelson và Vershynin dùng định lý này cho các vectơ thưa [@rudelsonvershynin2008], và Mihailo Stojnic tìm ra cận @eq:aps-width-tau [@stojnic2009]. Venkat Chandrasekaran, Benjamin Recht, Pablo Parrilo và Alan Willsky xét mọi chuẩn bằng nón giảm [@chandrasekaran2012]. Sự chuyển đột ngột là một định lý của năm 2014 [@amelunxen2014].

## Đi tiếp từ đây

Chương 12 chứng minh @thm:aps-effective-rank và mở rộng tính đẳng cự cho các ma trận ngẫu nhiên trên một tập bất kỳ. Cuốn C6 dùng các định lý khôi phục cho ảnh và tín hiệu. Cuốn P15 ước lượng các ma trận hiệp phương sai và các vectơ thưa từ dữ liệu có nhiễu, và cuốn C26 tính toán với các bản phác thảo ngẫu nhiên của những ma trận lớn. Cuốn P9 tìm phân phối giới hạn của tất cả các giá trị riêng của $\Sigma_N$ khi $n/N$ dần đến một số.

## Sách khác

Các Chương 4, 5, 9 và 10 trong cuốn sách của Vershynin chứa phần lớn nội dung của chương này [@vershynin2018]. Các Chương 6 đến 8 trong cuốn sách của Martin Wainwright trình bày ma trận hiệp phương sai, các mô hình tuyến tính thưa và các thành phần chính từ phía thống kê [@wainwright2019].

## Lean

Mathlib không có chuẩn dưới Gauss của một vectơ, không có bất đẳng thức Bernstein cho ma trận và không có tính đẳng cự hạn chế [@mathlib2026]. Chứng minh của @prop:aps-kernel chỉ cần một hàm liên tục trên một tập compact và các quy tắc của một chuẩn. Chứng minh này được dự kiến là một liên kết mới, và @exr:aps-lean-unique là một nửa của liên kết đó.
