---
title: Ghi chú
source: content/C3-numerical-linear-algebra/11-gmres/notes.md
source_hash: "254a016e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Y. Saad và M. H. Schultz công bố GMRES năm 1986 [@saad1986], với cơ sở Arnoldi và các phép quay của @sec:gmr-algorithm. Các phương pháp phần dư cực tiểu trước đó cho ma trận không đối xứng, như những phương pháp mà H. C. Elman nghiên cứu trong luận án của ông [@elman1982], dùng các hệ thức truy hồi bị cắt cụt hoặc khởi động lại; chặn của @thm:gmr-elman đến từ công trình đó. Với các ma trận đối xứng không xác định, C. C. Paige và M. A. Saunders đã đưa ra MINRES năm 1975 [@paige1975].

Các phương pháp hai phía cũ hơn. C. Lanczos mô tả phép song trực giao hóa năm 1950 [@lanczos1950], và R. Fletcher [@fletcher1976] viết nó thành BiCG năm 1976. P. Sonneveld [@sonneveld1989] đưa ra CGS năm 1989, H. A. van der Vorst [@vandervorst1992] đưa ra BiCGSTAB năm 1992, và R. W. Freund và N. M. Nachtigal [@freund1991] đưa ra QMR có nhìn trước năm 1991. V. Faber và T. Manteuffel [@faber1984] chỉ ra năm 1984 rằng không phương pháp nào có thể vừa có tính tối ưu của GMRES vừa có hệ thức truy hồi ngắn cho mọi ma trận.

Cách nhìn GMRES như một bài toán xấp xỉ bằng đa thức, và các giới hạn của nó, đến muộn hơn. N. M. Nachtigal, S. C. Reddy và L. N. Trefethen [@nachtigal1992] chỉ ra bằng các ví dụ rằng không phương pháp nào thắng trên mọi bài toán. A. Greenbaum, V. Pták và Z. Strakoš [@greenbaum1996] chứng minh @thm:gmr-any-curve năm 1996, và M. Arioli, Pták và Strakoš [@arioli1998] mô tả mọi ma trận như vậy. Các giả phổ đi vào qua công trình của Trefethen và M. Embree [@trefethen2005]. Paige, M. Rozložník và Strakoš [@paige2006] chứng minh tính ổn định ngược của MGS-GMRES năm 2006, hai mươi năm sau khi phương pháp ra đời.

## Đi tiếp từ đây

Chương 12 bàn về phương pháp gradient liên hợp và LSQR, các phương pháp họ hàng đối xứng của chương này. Chương 13 nghiên cứu các bộ tiền điều kiện, vốn quyết định trong thực hành GMRES và BiCGSTAB hội tụ nhanh đến đâu. Phép tinh chỉnh lặp với độ chính xác hỗn hợp dùng GMRES làm bộ giải bên trong (@sec:luc-refinement) dựa vào tính ổn định ngược của @thm:gmr-mgs-stable. Chương 6 phát triển miền giá trị số và các giả phổ được dùng trong @sec:gmr-polynomial.

## Sách khác

Saad [@saad2003] trình bày mọi phương pháp của chương này cùng các thuật toán và nhiều biến thể của chúng. Greenbaum [@greenbaum1997] ngắn gọn và chứng minh các kết quả hội tụ một cách cẩn thận. Liesen và Strakoš [@liesen2013] phát triển lý thuyết của các phương pháp Krylov, gồm cả định lý Faber-Manteuffel đầy đủ. Trefethen và Embree [@trefethen2005] bàn về các giả phổ và GMRES cho ma trận không chuẩn tắc. Carson, Liesen và Strakoš [@carson2022] giải thích hành vi của CG và GMRES qua các ví dụ tính toán, nhiều ví dụ giống các ví dụ của chương này. Golub và Van Loan [@golubvanloan2013] và Trefethen và Bau [@trefethenbau1997] cho các trình bày ngắn hơn.
