---
title: "Ghi chú"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/notes.md
source_hash: "fa629ceb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1966, Serre chỉ ra rằng một đại số Lie nửa đơn phức được cho bởi các phần tử sinh $e_i, f_i, h_i$ và các hệ thức của ma trận Cartan của nó [@serre1966]. Năm 1968, Kac định nghĩa một đại số Lie bằng các phần tử sinh và các hệ thức cho mỗi ma trận Cartan suy rộng không phân tích được, trong một công trình nghiên cứu các đại số phân bậc có tăng trưởng hữu hạn [@kac1968]. Cũng trong năm ấy, Moody dựng các đại số như vậy từ ma trận, một cách độc lập [@moody1968]. Định nghĩa qua iđêan lớn nhất có giao với $\mathfrak{h}$ bằng $0$, dùng trong chương này, là định nghĩa của [@kac1990, Chapter 1]. Năm 1983, Peterson và Kac chứng minh các định lý liên hợp cho các đại số con Cartan và các đại số con Borel, và từ đó $A$ là một bất biến của $\mathfrak{g}(A)$ [@petersonkac1983]. Chúng tôi chỉ mở được phần tóm tắt của bài báo ấy.

## Đi tiếp từ đây

Chương 3 dựng một dạng bất biến khi $A$ đối xứng hóa được. Chương 4 dùng tính lũy linh địa phương để chỉ ra rằng nhóm Weyl hoán vị các nghiệm, chia các nghiệm thành nghiệm thực và nghiệm ảo, và chứng minh rằng kiểu hữu hạn cho chiều hữu hạn. Chương 5 đồng nhất các đại số afin với các đại số vòng. Chương 7 chứng minh rằng các hệ thức Serre sinh ra $\mathfrak{r}$ khi $A$ đối xứng hóa được, và tính các bội.

Trong Mathlib [@mathlib2026], `Matrix.ToLieAlgebra` là thương của một `FreeLieAlgebra` trên các phần tử sinh `E i`, `F i`, `H i` theo các hệ thức $[H_i, E_j] = a_{ij} E_j$, $[H_i, F_j] = -a_{ij}F_j$, $[E_i, F_j] = \delta_{ij} H_i$, $[H_i, H_j] = 0$ và các hệ thức Serre. Vậy quy ước của nó khớp với @eq:gcmx-entry. Nó chỉ có $n$ phần tử $H_i$ và không có $d$, và nó chia cho các hệ thức Serre, không chia cho $\mathfrak{r}$. Khi $A$ đối xứng hóa được, nó là $\mathfrak{g}'(A)$, nhưng điều này chỉ suy ra từ định lý của Chương 7. `CartanMatrix.Realisation` chỉ dành cho kiểu hữu hạn.

## Sách khác

[@kac1990, Chapter 1] có thể hiện, đại số lớn và iđêan $\mathfrak{r}$, theo cùng thứ tự như ở đây, và [@kac1990, Chapter 3] chứng minh tính lũy linh địa phương. [@carter2005] trình bày các đại số kiểu hữu hạn và các đại số Kac-Moody afin, đúng như tên sách nói.

## Cùng trao đổi

1. Vì sao định nghĩa chia cho iđêan lớn nhất có giao với $\mathfrak{h}$ bằng $0$, mà không chia cho iđêan của các hệ thức Serre? Mỗi cách chọn phải trả giá gì?
2. Không gian $\mathfrak{h}$ lớn hơn bao tuyến tính của các đối nghiệm khi $\det A = 0$. Những chứng minh nào của chương này gãy nếu bạn bỏ các phần tử thêm vào?
3. Chương trình quyết định từng bậc bằng một phép tính hữu hạn. Theo nghĩa nào bảng của nó là một chứng minh, và theo nghĩa nào thì không?
4. Hãy giải thích cho một người bạn, bằng lời của bạn, vì sao một phần tử của $\mathfrak{n}_+$ giao hoán với mọi $f_i$ phải bằng không, và điều này biến định nghĩa thành một phép tính như thế nào.
5. Dự án nhỏ: chạy chương trình của @sec:kmal-examples cho các ma trận $\begin{pmatrix} 2 & -a \\ -a & 2 \end{pmatrix}$ với $a = 2, 3, 4$, vẽ các bậc cùng bội của chúng như trong @fig:kmal-grid-hyperbolic, và đặt ba hình bên cạnh nhau.
