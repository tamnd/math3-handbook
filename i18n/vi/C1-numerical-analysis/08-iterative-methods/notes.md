---
title: "Ghi chú"
source: content/C1-numerical-analysis/08-iterative-methods/notes.md
source_hash: "8cbc621a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các phương pháp lặp cho hệ tuyến tính cũng lâu đời như phép khử. C. G. J. Jacobi [@jacobi1845] giải hệ phương trình chuẩn của một bài toán bình phương tối thiểu vào năm 1845 bằng một phương pháp trước hết làm cho đường chéo của ma trận trội hẳn lên rồi mới lặp, và P. L. von Seidel [@seidel1874] công bố phương pháp dùng ngay các giá trị mới vào năm 1874, cũng cho bình phương tối thiểu. L. F. Richardson [@richardson1911] dùng phép lặp với một bước cố định, và với một dãy các bước, cho các ứng suất trong một con đập xây bằng đá vào năm 1910.

Máy tính điện tử cần một thứ tự cố định của các ẩn, và lý thuyết ra đời cùng với nó. S. P. Frankel [@frankel1950] và D. M. Young, trong luận án năm 1950 của ông được công bố năm 1954 [@young1954], đưa ra phép giảm dư với một hệ số cố định và tìm ra hệ số tối ưu cho các ma trận được sắp thứ tự nhất quán. E. Reich [@reich1949] chứng minh vào năm 1949 rằng phép lặp Gauss-Seidel hội tụ với các ma trận đối xứng xác định dương, A. M. Ostrowski [@ostrowski1954] mở rộng kết quả này cho SOR vào năm 1954, và W. Kahan [@kahan1958] chứng minh chặn $\rho(G_\omega) \ge \lvert \omega - 1 \rvert$ trong luận án năm 1958 của ông. Cuốn sách năm 1962 của R. S. Varga [@varga2000] tập hợp lý thuyết này, với lý thuyết Perron-Frobenius về các ma trận không âm làm công cụ chính.

L. V. Kantorovich [@kantorovich1948] chứng minh bất đẳng thức của ông vào năm 1948, trong một bài báo dài về giải tích hàm và các phương pháp số, và dùng nó cho tốc độ của phương pháp đường dốc nhất. M. R. Hestenes và E. Stiefel [@hestenes1952] công bố phương pháp gradient liên hợp vào năm 1952 như một phương pháp kết thúc sau $n$ bước. Các sai số làm tròn làm hỏng sự kết thúc sau hữu hạn bước, và phương pháp ít được dùng trong hai mươi năm. Nó trở lại như một phương pháp lặp vào những năm 1970, khi J. A. Meijerink và H. A. van der Vorst [@meijerink1977] kết hợp nó với bộ tiền điều kiện Cholesky không đầy đủ. Y. Saad và M. H. Schultz [@saad1986] đưa ra GMRES cho các hệ không đối xứng vào năm 1986. Hành vi của phương pháp gradient liên hợp trong dấu phẩy động được A. Greenbaum, Z. Strakoš và những người khác giải thích từ những năm 1980 trở đi [@greenbaum1997; @meurantstrakos2006].

## Đi tiếp từ đây

Bài toán mẫu trở lại trong tập về phương trình đạo hàm riêng, với các phương pháp đa lưới, giải nó với khối lượng $O(n)$, và với phép phân rã miền, chia lưới cho nhiều bộ xử lý. Tập C3, Đại số tuyến tính số, trình bày đầy đủ các phương pháp Krylov: GMRES và sự hội tụ của nó với các ma trận không chuẩn tắc, họ phương pháp gradient song liên hợp, MINRES, quá trình Lanczos, và phép phân tích các bộ tiền điều kiện. Chương 9 dùng cùng các không gian Krylov để tìm giá trị riêng, và Chương 12 giải các hệ tuyến tính của các phương pháp ẩn, với chúng các phương pháp Krylov có tiền điều kiện là lựa chọn tiêu chuẩn khi các hệ lớn.

## Sách khác

Sách của Saad [@saad2003] là giáo trình tiêu chuẩn về các phương pháp Krylov và các bộ tiền điều kiện. Sách của Varga [@varga2000] vẫn là tài liệu tham khảo cho lý thuyết cổ điển của Jacobi, Gauss-Seidel và SOR. Sách của Greenbaum [@greenbaum1997] trình bày lý thuyết hội tụ, kể cả phương pháp gradient liên hợp trong dấu phẩy động, và bài tổng quan của Meurant và Strakoš [@meurantstrakos2006] đi xa hơn theo hướng này. Trefethen và Bau [@trefethenbau1997] trình bày ngắn gọn và rõ ràng về Arnoldi, GMRES, Lanczos và phương pháp gradient liên hợp, còn Golub và Van Loan [@golubvanloan2013] đưa ra các thuật toán.
