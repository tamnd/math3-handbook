---
title: Ghi chú
source: content/P6-stochastic-calculus/08-martingale-representation/notes.md
source_hash: "7e9ec3ef"
translator: agent
reviewed_by: ""
---

## Lịch sử

Wiener đưa ra khái niệm hỗn loạn thuần nhất, tức là các bao tuyến tính đóng của các đa thức có bậc cố định của một nhiễu Gauss, và chứng tỏ rằng chúng lấp đầy các phiếm hàm bình phương khả tích [@wiener1938]. Itô định nghĩa các tích phân bội sau khi bỏ các đường chéo, chứng minh rằng các hỗn loạn Wiener có bậc khác nhau trực giao với nhau, và viết mỗi phiếm hàm bình phương khả tích của chuyển động Brown thành một tổng các tích phân bội [@ito1951c]. Biểu diễn bằng một tích phân ngẫu nhiên, @thm:mrep-ito, suy ra từ khai triển này, như trong nhận xét sau @thm:mrep-chaos. Clark tìm ra hàm dưới dấu tích phân cho các phiếm hàm khả vi dọc theo quỹ đạo [@clark1970]. Malliavin xây dựng một phép tính biến phân trên không gian Wiener để nghiên cứu mật độ của các quá trình khuếch tán và tính hypoelliptic của các toán tử sinh của chúng [@malliavin1978]. Ocone viết hàm dưới dấu tích phân của Clark thành trung bình có điều kiện của đạo hàm Malliavin, tức là công thức của @thm:mrep-clark-ocone [@ocone1984].

## Đi tiếp từ đây

Chương 11 áp dụng @thm:mrep-martingale dưới một độ đo mới để chứng tỏ rằng mọi quyền lợi tài chính bình phương khả tích trong mô hình Black-Scholes đều có thể được phòng hộ. Quyển P8 Xác suất nhiều chiều phát triển các cận cho hỗn loạn Wiener được nêu trong Mục 8.4. Các tích của các hỗn loạn Wiener, tức là các tích Wick, thuộc về quyển P11 Phương trình đạo hàm riêng ngẫu nhiên, đang được lên kế hoạch. Mục 9.7 trở lại với phương trình Tanaka, ở đó không có nghiệm nào thích nghi với bộ lọc đầy đủ hóa của $B$. Bộ lọc của nghiệm lớn hơn bộ lọc của chuyển động Brown dẫn động nó, như trong Mục 8.6.

## Sách khác

[@karatzasshreve1991, Section 3.4] biểu diễn các martingale liên tục qua các chuyển động Brown, bằng các phép đổi thời gian và bằng định lý biểu diễn cho bộ lọc Brown. [@revuzyor1999, Chapter V] trình bày cùng các chủ đề, với các martingale Brown và các hàm dưới dấu tích phân của chúng. [@nualart2006, Chapter 1] phát triển các hỗn loạn Wiener, đạo hàm Malliavin trên toàn bộ miền xác định của nó, và công thức Clark-Ocone. [@oksendal2003, Chapter 4] cho định lý biểu diễn Itô và định lý biểu diễn martingale với các chứng minh ngắn.

Mathlib có `Polynomial.hermite`, các đa thức Hermite $\mathrm{He}_n$ của @prop:mrep-hermite, và `Polynomial.hermite_eq_deriv_gaussian`, công thức của chúng qua các đạo hàm của mật độ Gauss; @exr:mrep-hermite-lean tính $\mathrm{He}_3$. Mathlib có `MeasureTheory.Martingale.ae_eq_condExp_limitProcess`, kết quả viết một martingale khả tích đều với thời gian rời rạc thành các trung bình có điều kiện $M_n = \mathbb{E}[F \mid \mathcal{F}_n]$ của giới hạn $F$ của nó, đúng dạng của các martingale trong Mục 8.3. Mathlib không có tích phân ngẫu nhiên, không có định lý biểu diễn, không có hỗn loạn Wiener và không có công thức Clark-Ocone tại commit được dùng cho quyển này [@mathlib2026].
