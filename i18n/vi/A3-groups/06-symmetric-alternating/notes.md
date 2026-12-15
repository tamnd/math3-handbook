---
title: Ghi chú
source: content/A3-groups/06-symmetric-alternating/notes.md
source_hash: "9a403259"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tính đơn của nhóm thay phiên có từ thuở ban đầu của lý thuyết nhóm. [Évariste Galois]{.idx} viết lá thư cuối cùng cho Auguste Chevalier vào tháng 5 năm 1832. Trong thư, ông nhận xét rằng một nhóm không thể phân tích theo nghĩa của ông có ít nhất $5 \cdot 4 \cdot 3 = 60$ hoán vị, khi số hoán vị không phải là số nguyên tố. [Camille Jordan]{.idx} chứng minh trong cuốn *Traité des substitutions* năm 1870 rằng nhóm thay phiên trên $n \geq 5$ chữ cái là đơn [@jordan1870].

Noyes Chapman, một trưởng bưu cục ở bang New York, làm ra trò chơi mười lăm ô vào khoảng năm 1874. Năm 1880 nó trở thành một cơn sốt ở Hoa Kỳ và ở châu Âu. Một năm trước đó, William Woolsey Johnson và William Edward Story đã công bố hai ghi chú trên American Journal of Mathematics [@johnson1879]. Johnson chứng minh bằng lập luận của @prop:alt-fifteen-puzzle rằng một nửa số cách sắp xếp không thể đạt được. Story chứng minh rằng nửa còn lại thì đạt được. Từ năm 1891, Sam Loyd tuyên bố rằng ông đã phát minh ra trò chơi này và đã treo giải thưởng cho vị trí có 14 và 15 bị đổi chỗ. Các tư liệu không ủng hộ tuyên bố của ông về việc phát minh.

Ernő Rubik làm ra khối Rubik của mình năm 1974. Cấp ở @sec:alt-puzzles suy ra từ các bất biến và một chứng minh rằng không có gì khác bị cố định. Hệ thống GAP tính cấp từ sáu phần tử sinh bằng một chuỗi ổn định hóa [@gap-rubik], giống như gói của chúng ta. Tháng 7 năm 2010, Tomas Rokicki, Herbert Kociemba, Morley Davidson và John Dethridge chứng minh bằng một phép tính lớn rằng mọi vị trí đều giải được trong 20 phép xoay mặt, và có vị trí cần đúng 20 phép [@rokicki2013].

Otto Schreier chứng minh bổ đề của @lem:alt-schreier năm 1927, trong một bài báo về các nhóm con của nhóm tự do [@schreier1927]. Charles Sims dùng nó cùng với các chuỗi nhóm con ổn định để tính toán với các nhóm hoán vị bằng máy [@sims1970]. Ngày nay phương pháp này mang tên thuật toán Schreier-Sims, và các dạng nhanh hơn của nó, với các phần tử ngẫu nhiên và các cận cho khối lượng công việc, có trong cuốn sách của Seress [@seress2003].

## Đi tiếp từ đây

Chương 7 xây dựng nhóm khối Rubik từ các phần của nó, như một tích của một nhóm các độ xoắn và một nhóm các hoán vị, bằng tích vòng hoa, một loại tích nửa trực tiếp. Chương 9 chỉ ra rằng mọi nhóm hữu hạn được xây từ các nhóm đơn, và các nhóm đơn $A_n$ của chương này xuất hiện trong dãy hợp thành của $S_n$. Chương 10 chỉ ra rằng $S_n$ không giải được với $n \geq 5$, vì $A_n$ là đơn và không abel. Tập sách về lý thuyết Galois biến điều này thành định lý rằng phương trình tổng quát bậc 5 không giải được bằng căn thức.

## Sách khác

[@dummitfoote2004, Sections 3.5, 4.3 and 4.6] trình bày dấu, các lớp của $S_n$ và tính đơn của $A_n$. [@rotman1995, Chapter 3] trình bày các nhóm đối xứng cùng với các tác động. [@seress2003] là một trình bày hiện đại về các thuật toán cho nhóm hoán vị.
