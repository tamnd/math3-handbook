---
title: Ghi chú
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/notes.md
source_hash: "d1e252c7"
translator: agent
reviewed_by: ""
---

## Lịch sử

H. Weyl chứng minh các bất đẳng thức của ông cho trị riêng của một tổng các ma trận Hermite vào năm 1912 [@weyl1912]. O. Toeplitz chứng minh năm 1918 rằng biên của miền giá trị số là lồi [@toeplitz1918], và F. Hausdorff chứng minh năm 1919 rằng cả tập là lồi [@hausdorff1919]. S. Gershgorin công bố định lý hình tròn của ông năm 1931 [@gershgorin1931].

A. Hoffman và H. Wielandt chứng minh định lý của họ cho các ma trận chuẩn tắc năm 1953 [@hoffman1953], dùng định lý của G. Birkhoff về các ma trận ngẫu nhiên kép [@birkhoff1946]. F. Bauer và C. Fike đưa ra chặn của họ năm 1960 [@bauerfike1960]. P. Henrici đưa ra độ lệch khỏi tính chuẩn tắc năm 1962 và dùng nó để chặn độ biến thiên phổ của một ma trận không chuẩn tắc [@henrici1962a]. G. Temple và T. Kato chặn một trị riêng bằng thương Rayleigh và phần dư [@temple1928; @kato1949]. C. Davis và W. Kahan chứng minh định lý sin theta năm 1970 [@davis1970]. J. Wilkinson chặn khoảng cách tới một ma trận có trị riêng bội bằng các số điều kiện năm 1972 [@wilkinson1972].

H.-O. Kreiss chứng minh định lý ma trận của ông năm 1962 để nghiên cứu tính ổn định của các lược đồ sai phân [@kreiss1962]. R. LeVeque và L. N. Trefethen giảm hằng số xuống $2 e n$ [@leveque1984], và M. Spijker chứng minh chặn $e n$ [@spijker1991]. Các giả phổ được nhiều tác giả tìm ra một cách độc lập từ thập niên 1960 trở đi. Trefethen và Embree kể lại câu chuyện này [@trefethen2005].

## Đi tiếp từ đây

Chương 7 xây dựng thuật toán QR, có tính ổn định ngược kết hợp với các chặn này. Chương 10 dùng chặn theo phần dư cho các giá trị Ritz của nó (@prop:arn-residual). Chương 11 chặn GMRES bằng miền giá trị số và các giả phổ. C10 Giải số phương trình đạo hàm riêng gặp tăng trưởng tạm thời trong tính ổn định của các lược đồ sai phân.

## Sách khác

L. N. Trefethen và M. Embree [@trefethen2005] là tài liệu chuẩn về giả phổ. G. Golub và C. Van Loan [@golubvanloan2013, Chapter 7] trình bày lý thuyết nhiễu loạn cho bài toán trị riêng không đối xứng, và B. Parlett [@parlett1998] cho bài toán đối xứng. R. Horn và C. Johnson [@hornjohnson2013; @hornjohnson1991] trình bày định lý Gershgorin, định lý Hoffman-Wielandt và miền giá trị số. J. Wilkinson [@wilkinson1965, Chapter 2] có rất nhiều ví dụ.
