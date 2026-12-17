---
title: "Ghi chú"
source: content/C1-numerical-analysis/12-stiffness/notes.md
source_hash: "4900f0f1"
translator: agent
reviewed_by: ""
---

## Lịch sử

C. F. Curtiss và J. O. Hirschfelder gặp tính cứng năm 1952 trong các phương trình động học hóa học [@curtiss1952]. Họ thấy rằng các phương pháp hiện lấy những bước rất nhỏ trên các nghiệm trơn, và họ đề xuất các công thức vi phân lùi như một cách chữa. Hệ phản ứng của H. H. Robertson năm 1966 [@robertson1966] trở thành bài toán thử chuẩn.

G. Dahlquist cho lý thuyết này dạng của nó năm 1963 [@dahlquist1963]. Ông định nghĩa tính A-ổn định, chứng tỏ rằng phương pháp hình thang có tính chất này, và chứng minh rào cản thứ hai cùng với chặn của hằng số sai số. Năm 1964, J. C. Butcher nghiên cứu các phương pháp Runge-Kutta ẩn và các phương pháp Gauss bậc $2 s$ [@butcher1964a], và các phương pháp A-ổn định bậc cao trở nên khả thi. O. Widlund đưa ra tính A($\alpha$)-ổn định năm 1967 cho các phương pháp đa bước mà rào cản loại trừ [@widlund1967]. Chương trình năm 1971 của C. W. Gear thay đổi bậc và bước của các phương pháp BDF, và biến chúng thành công cụ chuẩn cho các bài toán cứng [@gear1971].

Năm 1978, G. Wanner, E. Hairer và S. P. Nørsett đưa ra các sao bậc [@wanner1978]. Với chúng, họ xác định những xấp xỉ Padé nào của $e^{z}$ là A-ổn định, và họ tìm ra các chứng minh mới cho các rào cản. Hairer và Wanner tập hợp lý thuyết và các chương trình, trong đó có chương trình Radau IIA bậc 5, trong cuốn sách của họ [@hairer1996].

## Đi tiếp từ đây

Tập N4, Phương trình vi phân thường, nghiên cứu các nghiệm của những phương trình mà chương này tính. Phần lớn các hệ cứng lớn đến từ các phương trình đạo hàm riêng qua phương pháp đường, như với @eq:stf-heat. Tập C10, Phương trình đạo hàm riêng số, đi theo con đường này. Ở đó các trị riêng của toán tử rời rạc tăng theo độ mịn của lưới, và các miền của chương này quyết định những bước thời gian nào được phép. Mỗi bước của một phương pháp ẩn giải một hệ tuyến tính lớn, và tập C3, Đại số tuyến tính số, trình bày các phương pháp lặp cho những hệ này mà Chương 8 đã bắt đầu.

## Sách khác

Hairer và Wanner [@hairer1996, Chapters IV and V] là tài liệu tham khảo chuẩn, với các chứng minh của các rào cản, các sao bậc, lý thuyết các phương pháp Runge-Kutta ẩn và chi tiết của các chương trình dùng trong sản xuất. Iserles [@iserles2009] trình bày rõ ràng ở trình độ của chương này, kể cả các sao bậc. Süli và Mayers [@suli2003] trình bày các miền ổn định trong chương về bài toán giá trị đầu của họ, và Butcher [@butcher2016] trình bày sâu tính ổn định của các phương pháp Runge-Kutta và các phương pháp tuyến tính tổng quát.
