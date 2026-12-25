---
title: "Ghi chú"
source: content/T3-analytic-number-theory/09-exponential-sums/notes.md
source_hash: "bdded543"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1916, H. Weyl chứng minh tiêu chuẩn của ông và bất đẳng thức của ông cho các đa thức [@weyl1916], và năm 1921 ông dùng phương pháp này cho $\zeta(s)$ [@weyl1921]. J. E. Littlewood công bố miền không chứa không điểm của ông vào năm 1922 [@littlewood1922]. Cũng trong những năm đó, J. G. van der Corput tìm ra hai quá trình của ông [@vandercorput1921; @vandercorput1922]. R. Kusmin chứng minh bất đẳng thức cho một pha chậm [@kusmin1927], và E. Landau đưa nó về dạng tốt nhất [@landau1928]. Số mũ $\frac13$ có từ trước đó: G. Voronoi chứng minh nó cho các ước số vào năm 1903 [@voronoi1903], và W. Sierpiński cho đường tròn vào năm 1906 [@sierpinski1906].

I. M. Vinogradov tìm ra cận cho tổng theo các số nguyên tố vào năm 1937 [@vinogradov1937]. Bốn mươi năm sau, R. C. Vaughan tìm ra chứng minh ngắn [@vaughan1977]. H. D. Kloosterman đưa ra các tổng mang tên ông để giải một bài toán về các dạng toàn phương bốn biến [@kloosterman1927], và A. Weil chứng minh cận tốt nhất bằng hình học đại số [@weil1948].

## Đi tiếp từ đây

Chương 10 lấy trung bình theo nhiều giá trị $\alpha$. Chương 11 kết hợp đồng nhất thức Vaughan với sàng lớn. Chương 12 bàn về những gì đã biết ở gần đường tới hạn. T19 bắt đầu bằng các Mục 9.3, 9.6 và 9.7.

## Sách khác

Cuốn [@titchmarsh1986, Các chương 4 đến 6] có các tiêu chuẩn đạo hàm và cách dùng chúng cho $\zeta(s)$. Cuốn [@davenport2000, Các chương 24 và 25] và bài [@vaughan1980] là khuôn mẫu cho các tổng theo số nguyên tố. Cuốn [@iwanieckowalski2004, Các chương 8, 11 và 13] đi xa hơn nhiều.

Chúng tôi không tìm thấy đồng nhất thức Vaughan trong Mathlib [@mathlib2026], cũng không tìm thấy bất đẳng thức van der Corput ở đó. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch09ExponentialSums.lean`. Nó có thể bắt đầu bằng @lem:anex-geometric, @lem:anex-van-der-corput và @thm:anex-vaughan.
