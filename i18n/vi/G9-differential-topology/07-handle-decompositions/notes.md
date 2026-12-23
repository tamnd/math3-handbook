---
title: "Ghi chú"
source: content/G9-differential-topology/07-handle-decompositions/notes.md
source_hash: "dce376da"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các quai xuất hiện lần đầu trong số chiều $3$. Trong luận án năm 1898, được in bằng tiếng Pháp năm 1916, Heegaard cắt một 3-đa tạp thành hai khối có quai [@heegaard1916]. Năm 1904, Poincaré dùng một phép tách như thế với giống $2$ để mô tả một đa tạp có đồng điều của $S^3$ nhưng không phải là $S^3$ [@poincare1904]. Dehn lấy một xuyến đặc quanh một nút ra khỏi mặt cầu rồi dán lại theo một cách khác, và nhờ đó tìm được nhiều đa tạp thuộc loại này [@dehn1910]. Đó là một phẫu thuật trên một nút. Năm 1933, Reidemeister và Singer chứng minh rằng hai phép tách của cùng một đa tạp trở nên tương đương sau khi ta thêm các cặp chuẩn vào cả hai [@reidemeister1933; @singer1933].

Trong các năm 1960 và 1961, phẫu thuật trở thành một phương pháp cho mọi số chiều, trong các công trình của Wallace [@wallace1960], người gọi nó là các phép biến đổi cầu (spherical modification), và của Milnor [@milnor1961]. Cũng trong những năm đó, Smale xếp các điểm tới hạn của một hàm theo thứ tự của chỉ số và bỏ đi từng cặp điểm tới hạn. Nhờ đó ông chứng minh được giả thuyết Poincaré cho số chiều $5$ và cao hơn [@smale1961]. Bài báo năm 1962 của ông xây các đa tạp từ các quai, và các phép trượt làm thay đổi các ma trận [@smale1962]. Bài giảng của Milnor chứng minh cùng các kết quả đó bằng các hàm và các trường kiểu gradient [@milnor1965b].

Lickorish và Wallace chứng tỏ rằng phẫu thuật trên các vòng móc trong mặt cầu cho mọi 3-đa tạp đóng có định hướng, bằng hai chứng minh khác nhau [@lickorish1962; @wallace1960]. Kirby tìm ra các phép biến đổi giữa các vòng móc vào năm 1978 [@kirby1978].

## Đi tiếp từ đây

Chương 8 dùng phẫu thuật và vết của nó. Hai đa tạp cobordant với nhau khi và chỉ khi có các phẫu thuật nối chúng, và nếu xét cả định hướng thì ký số là một chướng ngại. Chương 9 hỏi khi nào các ma trận của @sec:hndl-complex là đủ để bỏ đi các quai. Cho $W$ là một cobordism đơn liên có số chiều $n \geq 6$ với hai đầu đơn liên, và cho $2 \leq \lambda \leq n - 4$. Khi đó ta có thể bỏ đi một $\lambda$-quai và một $(\lambda+1)$-quai có phần tử ma trận bằng $\pm 1$, chứ không chỉ cặp chuẩn của @prop:hndl-standard-pair. Trong số chiều $8$, Chương 10 xây một đa tạp giống như đa tạp của @ex:hndl-e8. Biên của nó là một mặt cầu với một cấu trúc trơn khác.

Mathlib [@mathlib2026] có định thức và dạng chuẩn Smith trên một vành chính. Mathlib có ma trận Cartan của $E_8$ cùng với định thức của nó. Mathlib không có phép dán các đa tạp dọc theo biên, nên trong Mathlib không thể viết một phát biểu nào về các quai. Lời giải của @exr:hndl-lean-matrices chứng minh hai điều về ma trận trong chương này.

## Sách khác

Kosinski [@kosinski1993, Chương 6 và 7] trình bày các quai, thứ tự và phép khử của chúng trong mọi số chiều, và cẩn thận với các góc. Milnor [@milnor1965b, Mục 4 đến 6] làm việc với các hàm: Mục 4 xếp thứ tự các điểm tới hạn, còn Mục 5 và 6 bỏ đi từng cặp điểm tới hạn. Chứng minh của chúng tôi cho @thm:hndl-rearrangement gần với chứng minh của ông. Matsumoto [@matsumoto2002] vẽ nhiều quai và phép trượt, cả trong số chiều $4$. Gompf và Stipsicz [@gompfstipsicz1999, Chương 4 và 5] là cuốn sách về các hình vẽ của 4-đa tạp.
