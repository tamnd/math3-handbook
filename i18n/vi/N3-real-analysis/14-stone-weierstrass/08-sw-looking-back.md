---
title: Nhìn lại
source: content/N3-real-analysis/14-stone-weierstrass/08-sw-looking-back.md
source_hash: "b78fcbb4"
translator: agent
reviewed_by: ""
---

Cuốn sách này bắt đầu với khoảng cách giữa hai điểm và kết thúc với một định lý về không gian $C(K)$ các hàm liên tục trên một không gian mêtric compact. Hai trong số các định lý của nó mô tả các tập con của $C(K)$ từ hai phía ngược nhau.

## Các tập compact và các tập trù mật của C(K)

Định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli) cho biết những tập con nào của $C(K)$ là nhỏ: một tập đóng là compact đúng khi nó bị chặn và đồng liên tục. Một tập compact của $C(K)$ không có điểm trong nào, vì $C(K)$ vô hạn chiều. Định lý Stone-Weierstrass cho biết những đại số con nào là lớn: một đại số con trù mật đúng khi nó tách điểm và không triệt tiêu tại điểm nào. Cả hai định lý đưa một câu hỏi về vô hạn hàm về một điều kiện mà ta kiểm tra bằng hữu hạn điểm hoặc bằng một $\delta$ chung cho mọi hàm.

Hai định lý cũng làm việc cùng nhau. Định lý Peano (@sec:asc-peano) cần một họ compact các nghiệm xấp xỉ. Nhiều chứng minh trong các cuốn sách sau xấp xỉ một hàm liên tục bằng một đa thức hoặc một đa thức lượng giác, chứng minh một khẳng định cho xấp xỉ đó bằng một phép tính tường minh, rồi chuyển qua giới hạn nhờ một cận đều. @prop:sw-moments là ví dụ đầu tiên của khuôn mẫu này.

## Những gì cuốn sách đã dùng

Các chứng minh của chương này dùng phần lớn cuốn sách. Tính compact cho các phủ hữu hạn trong @thm:sw-lattice và sự tồn tại của một xấp xỉ tốt nhất. Tính đầy đủ và định lý Dini cho giới hạn của phép lặp cho $\sqrt t$. Tính khả li của $C(K)$ mở rộng ví dụ $C[a, b]$ trong @ex:mtop-separable-spaces sang mọi không gian mêtric compact. Mỗi điều trên là một tính chất của không gian mêtric, chứ không phải của đường thẳng thực.

## Đi tiếp từ đây

N4 Phương trình vi phân thường giải $y' = f(t, y)$ bằng nguyên lý ánh xạ co của Chương 8 và bằng định lý Peano, và nghiên cứu cách nghiệm phụ thuộc vào dữ kiện bằng các đạo hàm của Chương 11. N5 Giải tích phức làm việc trong các không gian hàm chỉnh hình với khoảng cách đều trên các tập compact. Ở đó định lý Montel là một dạng của định lý Arzelà-Ascoli, và định lý Runge thay thế định lý Weierstrass. Các đa thức theo $z$ xấp xỉ các hàm chỉnh hình trên các tập compact có phần bù liên thông, nhưng @sec:sw-complex cho thấy chúng không thể xấp xỉ mọi hàm liên tục.

N6 Độ đo và tích phân xây dựng độ đo và tích phân Lebesgue mà Chương 13 đã bắt đầu. N7 Giải tích hàm nghiên cứu các không gian Banach một cách tổng quát. Tập đó dùng định lý Baire của Chương 9 cho định lý ánh xạ mở và định lý đồ thị đóng, và chỉ ra rằng các phiếm hàm tuyến tính bị chặn trên $C(K)$ là các tích phân theo các độ đo. G1 Tôpô định nghĩa các không gian compact mà không cần khoảng cách. Các chứng minh của @thm:sw-lattice và @thm:sw-stone-weierstrass dùng được nguyên văn trên một không gian Hausdorff compact, với một bổ đề của Urysohn thay cho hàm $d(\cdot, x)$. N8 Giải tích Fourier chứng minh rằng các trung bình Fejér của một chuỗi Fourier hội tụ đều, điều này cho một dạng kiến thiết của @cor:sw-trigonometric.
