---
title: "Ghi chú"
source: content/G5-algebraic-topology/03-van-kampen/notes.md
source_hash: "1b30de92"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré định nghĩa nhóm cơ bản năm 1895 [@poincare1895] và tính nó cho một số không gian dán từ các khối đa diện, với các phần tử sinh từ các cạnh và các quan hệ từ các mặt, như trong @sec:svk-cells. Dehn dùng các nhóm cho bởi phần tử sinh và quan hệ để nghiên cứu các mặt và các nút, và năm 1911 ông phát biểu bài toán từ cho chúng [@dehn1911]. Nielsen chứng minh năm 1921 rằng các nhóm con hữu hạn sinh của một nhóm tự do là tự do [@nielsen1921]. Schreier mở rộng kết quả này cho mọi nhóm con năm 1927, và ông dựng các tích tự do với một nhóm con hỗn hợp [@schreier1927]. Chứng minh tôpô của định lý Nielsen-Schreier, bằng các đồ thị phủ, nằm ở Chương 4.

Seifert chứng minh định lý của @sec:svk-theorem cho các phức đơn hình năm 1931 [@seifert1931]. Ông dùng nó để tính nhóm của các không gian chiều $3$ mà ông dựng bằng cách dán, loại không gian trong @exr:svk-seifert. Van Kampen chứng minh nó một cách độc lập năm 1933 [@vankampen1933], cho một hợp của hai phức mà giao không nhất thiết liên thông. Dạng cho các tập mở, với chứng minh bằng một lưới trên hình vuông, là dạng có trong hầu hết các sách ngày nay. Brown chứng minh phiên bản cho grupoit của mục cuối năm 1967 [@brown1967]. Sách của Stillwell [@stillwell1993] kể lại lịch sử này và đưa ra nhiều ví dụ gốc, trong đó có các nhóm nút của Dehn.

## Đi tiếp từ đây

Chương 4 dựng các không gian phủ của hình số tám và của các mặt, và đọc ra các nhóm con của nhóm của chúng từ các không gian phủ ấy. Cây Cayley của @fig:svk-cayley-tree là phủ phổ dụng của $S^1 \vee S^1$. Mục 4.6 đưa ra một chứng minh tôpô cho định lý Nielsen-Schreier của A3 (@thm:pres-nielsen-schreier), bằng các đồ thị phủ của một bó đường tròn và @thm:svk-graph-free. Chương 5 dựng các phức CW từ các ô, như trong @sec:svk-cells, và Mục 5.6 chứng minh rằng mỗi mặt đóng là một trong $S^2$, $M_g$ hoặc $N_h$, với các từ của @prop:svk-surfaces. Mục 6.6 chứng minh rằng nhóm đồng điều thứ nhất là abel hóa của nhóm cơ bản, nên @cor:svk-abelianization-distinguishes cũng là một phép tính đồng điều. Chương 8 tính đồng điều của các mặt từ các từ của @sec:svk-surfaces. Trong A3, các Chương 3, 8 và 11 đưa ra abel hóa, dạng Smith và các nhóm tự do mà chương này dùng. Sách của Serre về cây [@serre1980] nghiên cứu các tích hỗn hợp và nhóm của các đồ thị các nhóm qua tác động của chúng trên cây, và chứng minh các khẳng định về $\mathrm{SL}(2, \mathbb{Z})$ và $\mathrm{PSL}(2, \mathbb{Z})$ trong @ex:svk-modular.

Trong Mathlib [@mathlib2026], nhóm tự do là `FreeGroup α`, với `FreeGroup.of` cho một chữ cái và `FreeGroup.lift` cho @thm:pres-universal. `FreeGroup.reduce` là phép rút gọn tự do của một danh sách chữ cái, và `FreeGroup.toWord` cho từ rút gọn của một phần tử, với `FreeGroup.toWord_injective`. Chúng cho đẳng thức quyết định được mà @exr:svk-lean-commutator dùng. Tích tự do của hai vị nhóm hoặc hai nhóm là `Monoid.Coprod`, với tính chất phổ dụng `Monoid.Coprod.lift`, còn tích tự do của một họ là `Monoid.CoprodI`, với `Monoid.CoprodI.lift`. Tích hỗn hợp của một họ trên một nhóm là `Monoid.PushoutI`. Một nhóm cho bởi phép trình bày là `PresentedGroup`, cho ta @thm:svk-every-group ở phía đại số, và abel hóa là `Abelianization`. Mathlib không có @thm:svk-van-kampen, @thm:svk-graph-free hay @thm:svk-attach-cell. Tệp `CategoryTheory/Limits/VanKampen.lean` nói về các đối giới hạn van Kampen trong một phạm trù, một khái niệm khác mang cùng tên.

## Sách khác

Hatcher [@hatcher2002, Section 1.2] chứng minh định lý cho các tập mở bằng cùng lập luận lưới và tính nhóm của các đồ thị, các phức ô, các mặt và các nút xuyến. Mục 1.A của ông xét các đồ thị, và chứng minh rằng mọi cây đều co rút được, như trong @exr:svk-tree-contractible. Stillwell [@stillwell1993] đặt các nhóm lên trước, và xét các tích tự do, các tích hỗn hợp và bài toán từ cùng với lịch sử của chúng. Serre [@serre1980] là nơi để đọc về tích hỗn hợp và cây.
