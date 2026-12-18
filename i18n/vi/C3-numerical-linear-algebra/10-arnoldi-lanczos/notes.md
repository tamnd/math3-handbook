---
title: Ghi chú
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/notes.md
source_hash: "c6408964"
translator: agent
reviewed_by: ""
---

## Lịch sử

C. Lanczos đã công bố phương pháp của ông năm 1950 [@lanczos1950], cho các ma trận đối xứng và không đối xứng, như một cách tìm đa thức đặc trưng và các trị riêng của các toán tử. W. E. Arnoldi [@arnoldi1951] đã đưa ra dạng trực giao cho các ma trận không đối xứng vào năm sau, và ông nhận ra rằng một vài bước có thể cho các xấp xỉ tốt của một số trị riêng. Trong hai thập kỷ, cả hai phương pháp được dùng như các phép rút gọn về một ma trận ba đường chéo hoặc Hessenberg có cấp đầy đủ $n$, và sự mất tính trực giao làm Lanczos trông như không ổn định. Các phép phản xạ Householder đã thay thế chúng cho các ma trận đầy.

C. C. Paige đã thay đổi điều này trong luận án năm 1971 của ông [@paige1971]. Ông chứng minh các hệ thức của @thm:arn-paige và chỉ ra rằng phương pháp hữu ích như một phương pháp lặp dừng sớm trước bước $n$ rất nhiều. Ông trở lại với nó năm 1980 [@paige1980] với chứng minh rằng một giá trị Ritz đã hội tụ nằm gần một trị riêng ngay cả sau khi mất tính trực giao. S. Kaniel [@kaniel1966] đã đưa ra các cận hội tụ đầu tiên năm 1966, và Paige đã sửa chúng. Y. Saad [@saad1980] đã mở rộng chúng cho các giá trị Ritz khác và cho các phương pháp khối. B. N. Parlett và D. S. Scott [@parlettscott1979] đã đưa ra phép trực giao hóa lại chọn lọc, và H. D. Simon [@simon1984] phép trực giao hóa lại một phần.

G. H. Golub và W. Kahan [@golub1965] đã đưa ra phép song chéo hóa cho phân tích giá trị kỳ dị, mà Chương 12 dùng cho LSQR. D. C. Sorensen [@sorensen1992] đã đưa ra phép khởi động lại ẩn năm 1992, và cùng với R. B. Lehoucq và C. Yang ông đã viết ARPACK [@lehoucq1998]. G. W. Stewart [@stewart2002] đã đề xuất phương pháp Krylov-Schur mười năm sau.

## Đi tiếp từ đây

Hệ thức Arnoldi là nền tảng của GMRES ở Chương 11, phương pháp chọn vectơ của $\mathcal{K}_k$ có phần dư nhỏ nhất cho $A x = b$. Quá trình Lanczos cho $A$ đối xứng xác định dương chính là phương pháp gradient liên hợp của Chương 12, và phép song chéo hóa của Golub và Kahan cho LSQR ở đó. Công thức Gauss của @thm:arn-gauss-quadrature cho các ước lượng sai số của CG, và phân tích dấu phẩy động của @sec:arn-finite giải thích sự hội tụ bị trì hoãn của nó. Chương 13 dùng các ước lượng Lanczos của các trị riêng ở biên để chọn và đánh giá các bộ tiền điều kiện.

## Sách khác

Parlett [@parlett1998] là cuốn sách kinh điển về bài toán đối xứng, với toàn bộ lý thuyết của quá trình Lanczos trong dấu phẩy động. Meurant và Strakoš [@meurantstrakos2006] khảo sát hành vi của Lanczos và CG ở độ chính xác hữu hạn. Golub và Meurant [@golubmeurant2010] phát triển mối liên hệ với các mômen và cầu phương Gauss. Golub và Van Loan [@golubvanloan2013] và Trefethen và Bau [@trefethenbau1997] trình bày ngắn gọn hơn cùng với các thuật toán. Hướng dẫn ARPACK [@lehoucq1998] mô tả phương pháp Arnoldi khởi động lại ẩn như nó được dùng trong thực tế, và Saad [@saad2003] đặt quá trình Arnoldi giữa các phương pháp Krylov cho hệ tuyến tính.
