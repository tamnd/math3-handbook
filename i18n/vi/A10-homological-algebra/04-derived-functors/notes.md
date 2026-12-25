---
title: "Ghi chú"
source: content/A10-homological-algebra/04-derived-functors/notes.md
source_hash: "31495fc3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cartan và Eilenberg định nghĩa các hàm tử dẫn xuất bằng các giải thức, cho các hàm tử cộng tính của các môđun, trong cuốn sách đã đặt tên cho ngành này [@cartaneilenberg1956]. Với một định nghĩa này, họ thống nhất các lý thuyết đồng điều của nhóm, của đại số kết hợp và của đại số Lie. Các Chương 5 đến 7 theo họ.

Công trình về tôpô mà Leray làm khi là tù binh trong Chiến tranh thế giới thứ hai đã dẫn ông đến các bó và đối đồng điều của chúng, và ông công bố chúng vào năm 1946 [@leray1946]. Định nghĩa của ông không dùng các giải thức nội xạ. Grothendieck thấy rằng các bó nhóm abel trên một không gian lập thành một phạm trù abel có đủ vật nội xạ. Vậy ông có thể định nghĩa đối đồng điều của bó như một hàm tử dẫn xuất [@grothendieck1957]. Các $\delta$-hàm tử và các $\delta$-hàm tử phổ dụng cũng bắt nguồn từ bài báo này. Cuốn sách của Godement làm cho các bó nhão trở thành một công cụ chuẩn [@godement1958]. Một lịch sử dài hơn của ngành là [@weibel1999].

Milnor định nghĩa hàm tử dẫn xuất của giới hạn của một tháp là đối hạt nhân của $\Delta$, một cách dựng mà ông có được từ Steenrod [@milnor1962]. Ông dùng nó cho đối đồng điều của một hợp tăng các phức CW, nơi dãy khớp giống như trong @thm:drvf-milnor xuất hiện. Ông nêu hai nghiên cứu trước đó về hàm tử này, luận án của Yeh năm 1959 và công trình của Roos [@roos1961]. Điều kiện của @def:drvf-mittag-leffler mang tên Mittag-Leffler vì định lý của ông về các hàm có các cực cho trước [@mittagleffler1884]. Chứng minh của nó hiệu chỉnh lựa chọn trên mỗi đĩa bằng một hàm gần $0$ trên đĩa ngay trước, và các phần hiệu chỉnh hội tụ.

## Đi tiếp từ đây

Chương 5 lấy $F = \operatorname{Hom}(M, -)$ và $F = M \otimes -$, và các nhóm của nó là Ext và Tor. Chương 6 lấy các phần tử bất biến của một nhóm bất kỳ. Nhóm $T^1$ của @eq:drvf-t1 là nhóm đối đồng điều thứ nhất cho $C_2$. Chương 10 tìm các hàm tử dẫn xuất của một hợp thành, và nó có đối đồng điều của một phủ có nhiều tập. Trong Chương 13, chính phức $F(I)$ là giá trị của hàm tử dẫn xuất, trước khi ta lấy đối đồng điều. Tập dự kiến về đối đồng điều của lược đồ sẽ dùng đối đồng điều của bó trong @sec:drvf-sheaf.

Mathlib [@mathlib2026] có `CategoryTheory.Functor.rightDerived` cho @def:drvf-right. Nó định nghĩa đối đồng điều của bó bằng các nhóm Ext, dưới tên `CategoryTheory.Sheaf.H`. Lớp các bó nhão là `TopCat.Sheaf.IsFlasque`, và phần 1 của @lem:drvf-flasque-sequence là `TopCat.Sheaf.IsFlasque.epi_of_shortExact`.

## Sách khác

[@weibel1994, Chapter 2] trình bày các hàm tử dẫn xuất và các $\delta$-hàm tử, và Section 3.5 ở đó trình bày giới hạn dẫn xuất. [@gelfandmanin2003, Chapter III] đi đến các hàm tử dẫn xuất qua phạm trù dẫn xuất. [@godement1958] vẫn là một nơi tốt để đọc về các bó nhão và các bó mềm.
