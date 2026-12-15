---
title: Ghi chú
source: content/A2-advanced-linear-algebra/06-jordan-form/notes.md
source_hash: "a28a2bdd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Karl Weierstrass tìm ra các bất biến trước tiên. Năm 1868 ông nghiên cứu một chùm $xB - A$ các dạng song tuyến tính với $\det B \neq 0$ trên tập số phức [@weierstrass1868]. Ông lấy ước chung lớn nhất $D_j$ của các định thức con cấp $j \times j$ của $xB - A$ và tách các thương $D_j / D_{j-1}$ thành lũy thừa của các nhân tử bậc nhất, gọi là các ước sơ cấp. Ông chứng minh rằng hai chùm như vậy tương đương đúng khi chúng có cùng các ước sơ cấp. Với $B = I$ các ước sơ cấp là các đa thức $(x - \lambda)^k$, mỗi đa thức ứng với một khối $J_k(\lambda)$, nhưng Weierstrass không viết ra một dạng chuẩn nào.

Camille Jordan viết ra dạng chuẩn vào năm 1870, trong chuyên luận của ông về các nhóm phép thế [@jordan1870]. Ông làm việc với các phép thế tuyến tính của các biến theo môđun một số nguyên tố $p$, tức là trên $\mathbb{F}_p$, và ông thêm các nghiệm của đa thức vào $\mathbb{F}_p$ khi cần. Ông chia các biến thành các nhóm, và trên mỗi nhóm phép thế có hình dạng của một khối $J_k(\lambda)$. Công trình của ông độc lập với công trình của Weierstrass.

Năm 1874 hai hướng này gặp nhau trong một cuộc tranh luận công khai giữa Jordan và Leopold Kronecker [@brechenmacher2007]. Kronecker nói rằng một dạng chính tắc chỉ hữu ích khi các bất biến của nó tính được bằng các phép toán hữu tỉ từ các hệ số, như các ước chung lớn nhất của các định thức con. Dạng của Jordan cần các nghiệm của đa thức đặc trưng. Jordan nói rằng dạng của ông đơn giản hơn, và nó cho thấy cấu trúc ngay lập tức. Cả hai quan điểm vẫn còn được dùng. Các nhân tử bất biến và dạng chính tắc hữu tỉ của Chương 7 tính được trên mọi trường. Dạng Jordan cho thấy cấu trúc khi đa thức đặc trưng tách thành các nhân tử bậc nhất.

Biểu đồ điểm của @sec:jor-nilpotent là biểu đồ Young của một phân hoạch, và phép đếm của @cor:jor-nilpotent-classes nối dạng Jordan với lý thuyết phân hoạch. Gene Golub và James Wilkinson đã giải thích vào năm 1976 vì sao dạng Jordan không thể tính bằng dấu phẩy động, và một chương trình số có thể tính gì thay vào đó [@golubwilkinson1976].

## Đi tiếp từ đây

Chương 7 bỏ giả thiết $\chi_T$ tách thành các nhân tử bậc nhất. Nó xem $V$ như một môđun trên $F[x]$ và tìm dạng chính tắc hữu tỉ trên mọi trường, với các nhân tử bất biến của Weierstrass. Dạng Smith tính chúng bằng các ước chung lớn nhất của các định thức con, như trong @exr:jor-dispute, và các ước sơ cấp cho lại dạng Jordan khi $\chi_T$ tách được. Chương 9 đưa ra dạng Schur, dạng tam giác mà một chương trình có thể tính một cách ổn định, và nó thay thế dạng Jordan trong tính toán số. Trong D1, Chương 6, một hệ thức truy hồi tuyến tính với nghiệm lặp $\lambda$ bội $k$ có các nghiệm $n^j \lambda^n$ với $j < k$. Chúng sinh ra cùng không gian với các phần tử $\binom{n}{j} \lambda^{n-j}$ của $J_k(\lambda)^n$ trong @prop:jor-power. Các hàm $t^j e^{\lambda t}$ của @thm:jor-exp-block giải các phương trình vi phân tuyến tính hệ số hằng có nghiệm lặp.

## Sách khác

[@axler2024, Chapter 8] chứng minh dạng Jordan từ các vectơ riêng suy rộng và các toán tử lũy linh, như chương này, không dùng định thức. [@hoffmankunze1971, Chapter 7] có được dạng Jordan từ dạng hữu tỉ và phân tích xyclic. [@hornjohnson2013, Chapter 3] chứng minh dạng Jordan cho các ma trận phức, đếm các khối bằng hạng của các lũy thừa, và đưa ra dạng Jordan thực ở Mục 3.4. [@roman2008, Chapter 8] trình bày dạng Jordan bằng ngôn ngữ môđun. [@golubwilkinson1976] trình bày đầy đủ bài toán số.
