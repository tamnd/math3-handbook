---
title: Ghi chú
source: content/D2-combinatorics/03-permutation-statistics/notes.md
source_hash: "85cbe2d3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler gặp các số Euler của hoán vị năm 1755, như các tử số của chuỗi $\sum_m m^n x^m$ [@euler1755]. J. Worpitzky chứng minh đẳng thức của ông năm 1883 [@worpitzky1883], và mối liên hệ với điểm giảm đến muộn hơn nhiều. P. A. MacMahon định nghĩa chỉ số chính, mà ông gọi là chỉ số, và năm 1913 tìm ra đa thức sinh của nó trên các hoán vị lặp của một từ bất kỳ [@macmahon1913]. Năm 1917 ông chứng minh rằng số nghịch thế có cùng đa thức [@macmahon1917]. Các chứng minh của ông tính cả hai đa thức. D. Foata tìm ra chứng minh song ánh đầu tiên năm 1968 [@foata1968], tức ánh xạ của @alg:pst-foata. Năm 1970 Foata và M.-P. Schützenberger viết cuốn sách về đa thức Euler trình bày song ánh cơ bản và sự cùng phân phối của điểm giảm và điểm vượt [@foata1970]. Knuth hỏi những hoán vị nào một ngăn xếp sắp xếp được trong tập đầu của bộ sách của ông năm 1968 [@knuth1968], và câu trả lời của ông là định lý đầu tiên về tránh mẫu. R. Simion và F. W. Schmidt đếm các hoán vị tránh mọi tập mẫu độ dài 3 năm 1985 [@simion1985]. M. Bóna đếm các hoán vị tránh $1342$ năm 1997 [@bona1997]. A. Marcus và G. Tardos chứng minh giả thuyết của Stanley và Wilf năm 2004, thông qua giả thuyết của Füredi và Hajnal về ma trận 0-1 [@marcus2004].

## Đi tiếp từ đây

Chương 4 viết đa thức nghịch thế thành $q$-giai thừa $[n]_q!$ và đếm các nghịch thế của các từ gồm số 0 và số 1 bằng các hệ số nhị thức Gauss, hoàn tất @exr:pst-maj-q-binomial. Chương 5 của D6 phân loại các hoán vị theo tập điểm giảm và dựng các hàm tựa đối xứng từ chúng. D12 Thuật toán dùng các nghịch thế để chặn khối lượng công việc của sắp xếp bằng đổi chỗ các phần tử kề nhau, và dùng mã Lehmer để xếp hạng và giải hạng các hoán vị.

## Sách khác

[@stanley2012, Chapter 1] chứng minh định lý MacMahon, song ánh cơ bản và nhiều kết quả khác về điểm giảm và điểm vượt, ở mức cao hơn chương này. [@bona2012] là một giáo trình về tổ hợp của hoán vị, với các chương trọn vẹn về nghịch thế, điểm giảm và tránh mẫu. [@petersen2015] là một cuốn sách về các số Euler của hoán vị, với các mối liên hệ của chúng với hình học và đại số. [@knuth1998, Section 5.1] trình bày nghịch thế, số Euler của hoán vị và chỉ số chính dưới con mắt của người lập trình, với nhiều bài tập.
