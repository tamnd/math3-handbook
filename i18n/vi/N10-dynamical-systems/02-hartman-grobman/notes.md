---
title: Ghi chú
source: content/N10-dynamical-systems/02-hartman-grobman/notes.md
source_hash: "ce3bf289"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gabriel Koenigs chứng minh năm 1884 rằng một hàm giải tích có một điểm bất động hút với nhân tử $\lambda$, $0 < |\lambda| < 1$, liên hợp gần điểm đó với $z \mapsto \lambda z$, bằng giới hạn của $f^n(z)/\lambda^n$ [@koenigs1884]. Bài báo của ông nghiên cứu phép lặp một hàm như một chủ đề riêng và là một trong các nguồn gốc của động lực học phức. Phương trình $\varphi \circ f = \lambda \varphi$ mà giới hạn của ông giải thường được gọi theo tên Ernst Schröder, người đã viết nó ra trước đó.

Định lý tô pô đến ba phần tư thế kỷ sau, từ hai phía cùng lúc. D. M. Grobman công bố năm 1959 rằng một hệ phương trình vi phân gần một điểm cân bằng không có trị riêng trên trục ảo thì đồng phôi với phần tuyến tính của nó [@grobman1959]. Philip Hartman chứng minh năm 1960 cùng phát biểu đó cho ánh xạ và cho dòng, bằng một bổ đề về các nhiễu Lipschitz nhỏ của một ánh xạ tuyến tính hyperbolic [@hartman1960]. Sau đó Charles Pugh đưa ra chứng minh ngắn của @sec:hgr-theorem, với phép liên hợp là điểm bất động của một ánh xạ co trên các hàm bị chặn [@pugh1969].

Câu hỏi về tuyến tính hóa trơn bắt nguồn từ Poincaré, người đã khử các số hạng phi tuyến lần lượt theo từng bậc khi các trị riêng không có cộng hưởng. Shlomo Sternberg chứng minh rằng với các ánh xạ co trơn không có cộng hưởng, quá trình này hội tụ tới một phép liên hợp trơn [@sternberg1957], và mở rộng kết quả cho mọi điểm bất động hyperbolic trong một bài tiếp theo. Michel Hénon đưa ra ánh xạ của ông năm 1976 như một mô hình của ánh xạ Poincaré của các phương trình Lorenz mà máy tính có thể lặp nhanh [@henon1976].

## Đi tiếp đến đâu

Phép liên hợp của @thm:hgr-hartman-grobman đưa tập các điểm có quỹ đạo dần tới $p$ lên $E^s$, nhưng nó chỉ là một phép đồng phôi, nên nó không nói gì về độ trơn của tập đó. Chương 3 chứng minh rằng tập đó là một đa tạp trơn tiếp xúc với $E^s$, đa tạp ổn định, bằng một lập luận ánh xạ co thứ hai cùng loại. Chương 4 biến tính duy nhất và sự phụ thuộc liên tục của phép liên hợp thành tính ổn định cấu trúc: một điểm bất động hyperbolic giữ nguyên loại của nó dưới các nhiễu nhỏ của ánh xạ. Khi một trị riêng chạm tới đường tròn đơn vị, định lý không còn đúng, và Chương 5 nghiên cứu các rẽ nhánh xảy ra khi đó. Các cộng hưởng của @sec:hgr-not-smooth trở lại trong các dạng chuẩn tắc của Chương 5, và hàm Koenigs trở lại trong động lực học phức của Chương 13.

## Sách khác

[@palis1982, Chapter 2] chứng minh định lý Hartman-Grobman và định lý đa tạp ổn định cho ánh xạ và dòng, bằng một phép cắt và một ánh xạ co như ở đây. [@teschl2012, Chapter 9] chứng minh định lý cho dòng ở mức một khóa sau đại học về phương trình vi phân. [@devaney2003] trình bày tính hyperbolic cho các ánh xạ của đường thẳng trong phần đầu, và sau đó là động lực học của các ánh xạ của mặt phẳng, kể cả ánh xạ Hénon.

Mathlib không có định lý Hartman-Grobman và không có tuyến tính hóa Koenigs [@mathlib2026]. Nó có các thành phần của phần tuyến tính: `spectrum` của một phần tử trong một đại số Banach, `spectralRadius`, và công thức Gelfand `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius`, công thức cho chuẩn thích nghi của @thm:hgr-adapted-norm. Định lý ánh xạ co là `ContractingWith.fixedPoint`, và không gian các hàm liên tục bị chặn là `BoundedContinuousFunction`, không gian này đầy đủ khi đích đầy đủ. @exr:hgr-lean dùng `Matrix.det_fin_two_of` và `Matrix.trace_fin_two_of`.
