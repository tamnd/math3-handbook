---
title: Ghi chú
source: content/A4-rings/06-irreducibility/notes.md
source_hash: "3c7ed822"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1801 Gauss chứng minh rằng $\Phi_p(x)$ bất khả quy với mọi số nguyên tố $p$, trong Phần VII của *Disquisitiones*, nơi ông nghiên cứu việc chia đường tròn thành các phần bằng nhau [@gauss1801]. Chứng minh của ông không dùng phép dịch và tiêu chuẩn Eisenstein, những thứ đến sau này. Gauss cũng viết một phần thứ tám về đồng dư modulo một số nguyên tố cho đa thức. Ở đó ông đếm các đa thức bất khả quy ở mỗi bậc modulo $p$, bằng công thức của @thm:irrt-count. Ông không công bố phần này, và nó chỉ xuất hiện sau khi ông mất.

Schönemann công bố tiêu chuẩn của @sec:irrt-eisenstein năm 1846, trong một nghiên cứu dài về đồng dư modulo các lũy thừa của một số nguyên tố [@schonemann1846]. Dạng của ông là dạng trong @exr:irrt-schonemann. Eisenstein công bố tiêu chuẩn này năm 1850 [@eisenstein1850]. Ông phát biểu nó cả cho các số nguyên Gauss, vì ông cần nó cho việc chia lemniscate. Trong nhiều năm tiêu chuẩn này chỉ mang tên Eisenstein. Cox kể lại câu chuyện của cả hai chứng minh, và vì sao mỗi tác giả cần đến kết quả này [@cox2011].

Tính bất khả quy của $\Phi_n$ với mọi $n$ được Kronecker và Dedekind chứng minh trong những năm 1850. A5 đưa ra một chứng minh, giống các chứng minh của chương này, rút gọn modulo các số nguyên tố.

Phân tích trên trường hữu hạn trở thành một phương pháp thực tế với Berlekamp năm 1967 [@berlekamp1967], người cần nó cho các mã sửa lỗi. Năm 1969 Zassenhaus kết hợp phân tích modulo một số nguyên tố với bổ đề Hensel [@zassenhaus1969]. Điều này cho phương pháp thực tế đầu tiên để phân tích đa thức trên $\mathbb{Z}$. Năm 1982 Lenstra, Lenstra và Lovász tìm ra một phương pháp dựa trên lưới, phân tích trong thời gian đa thức.

## Đi tiếp từ đây

Chương 7 chứng minh định lý phần dư Trung Hoa cho vành, đó là bước trong phương pháp Berlekamp biến một phân tích thành một tích trực tiếp. A5 Lý thuyết Galois xây dựng các trường hữu hạn $\mathbb{F}_{p^n}$, và @prop:irrt-frobenius-product trở thành khẳng định rằng $\mathbb{F}_{p^n}$ là trường phân rã của $x^{p^n} - x$. A5 cũng chứng minh rằng mọi $\Phi_n$ bất khả quy trên $\mathbb{Q}$, và nó đọc bậc của các nhân tử trong @prop:irrt-mod-p-degrees như các kiểu chu trình của các phần tử của một nhóm Galois. Định lý Chebotarev cho biết mỗi mẫu xuất hiện thường xuyên đến đâu. Khi đó hành vi của $x^4 + 1$ có một lý do rõ ràng: nhóm Galois của nó không có phần tử nào cấp 4.

Các hệ đại số máy tính phân tích đa thức bằng các phương pháp của @sec:irrt-factoring. Các phương pháp lưới năm 1982 và các dạng về sau của chúng thuộc về kệ tính toán.

## Sách khác

[@knuth1997, Section 4.6.2] trình bày chi tiết các thuật toán của @sec:irrt-factoring, với phương pháp Berlekamp, phân tích theo các bậc phân biệt và phân tích trên $\mathbb{Z}$, cùng với thời gian chạy của chúng. [@lidl1997, Chapters 3 and 4] nghiên cứu các đa thức bất khả quy trên trường hữu hạn, số lượng và phân tích của chúng, với nhiều bảng. [@dummitfoote2004, Sections 9.4 and 14.3] chứng minh các tiêu chuẩn của chương này và đếm các đa thức bất khả quy trên $\mathbb{F}_p$ bằng lý thuyết trường hữu hạn.
