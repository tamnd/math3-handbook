---
title: "Ghi chú"
source: content/N11-elliptic-equations/06-schauder-estimates/notes.md
source_hash: "fedc3164"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hölder tìm ra điều kiện của mình vào năm 1882, trong một luận án về thế vị của một khối lượng [@holder1882]. Nếu mật độ thỏa mãn $|f(x) - f(y)| \le C |x - y|^\gamma$, thì thế vị có các đạo hàm cấp hai liên tục. Petrini chứng tỏ vào năm 1908 rằng một mật độ liên tục là chưa đủ [@petrini1908]. Vậy ví dụ của @sec:esc-opening đã hơn một trăm năm tuổi.

Kellogg nghiên cứu các đạo hàm của hàm điều hòa tới tận biên vào năm 1931 [@kellogg1931]. Ba năm sau, Schauder xét các toán tử có hệ số biến thiên và chứng minh ước lượng toàn cục [@schauder1934]. Ông đóng băng các hệ số, và ông ước lượng trực tiếp các thế vị. @exr:esc-potential làm theo cách của ông.

Cuộc đi từ phương trình này sang phương trình khác thì lâu đời hơn. Bernstein giải các phương trình có một tham số bằng cách này vào năm 1906 [@bernstein1906]. Schauder kết hợp cuộc đi đó với ước lượng của mình, và từ đó hai điều này luôn đi cùng nhau.

Campanato tìm ra dạng tích phân của tính liên tục Hölder vào năm 1963 [@campanato1963]. Hai năm sau, ông suy ra các ước lượng Schauder từ đó mà không dùng thế vị [@campanato1965]. Đây là con đường của chương này. Ưu điểm của nó là không cần công thức nào cho nghiệm, nên nó cũng dùng được cho các hệ. Agmon, Douglis và Nirenberg chứng minh các ước lượng cho phương trình có cấp chẵn bất kỳ với các điều kiện biên tổng quát vào năm 1959 [@agmon1959].

## Đi tiếp từ đây

Chương 7 chứng minh kết quả song hành của chương này cho $f \in L^p$. Chương 8 dùng @prop:esc-semilinear cho các nghiệm của $-\Delta u = f(u)$. Trong Chương 9, các hệ số chỉ đo được, và @thm:esc-divergence là bước cuối cùng từ một gradient liên tục Hölder tới một điểm cực tiểu trơn. Chương 11 cần @thm:esc-solvability cho các bài toán tuyến tính bên trong một bài toán phi tuyến. Ở đó phương pháp liên tục được thay bằng một định lý điểm bất động không cần tính tuyến tính. @lem:esc-iteration trở lại trong Chương 12 cho các hệ.

## Sách khác

[@gilbargtrudinger2001, Các chương 4 và 6] chứng minh các ước lượng bằng thế vị Newton và là tài liệu chuẩn cho các giả thiết chính xác. [@hanlin2011, Chương 3] ngắn gọn và dùng các tích phân trên hình cầu cho các phương trình ở dạng divergence, như chúng tôi làm. [@giaquinta1983, Chương III] có cùng phương pháp cho các hệ.

Mathlib có các hàm liên tục Hölder là `HolderWith`, và nửa chuẩn là `nnHolderNorm` [@mathlib2026]. Vào lúc viết, chúng tôi không tìm thấy ước lượng Schauder nào ở đó. Phương pháp liên tục chỉ cần không gian Banach và chuỗi Neumann, nên có thể phát biểu và chứng minh nó ngay bây giờ. Lời giải của @exr:esc-lean-scales chứng minh phép lặp trên các thang cho một dãy.
