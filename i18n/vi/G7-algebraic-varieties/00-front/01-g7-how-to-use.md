---
title: "Cách dùng cuốn sách này"
source: content/G7-algebraic-varieties/00-front/01-g7-how-to-use.md
source_hash: "69775817"
translator: agent
reviewed_by: ""
---

Phương trình $x^3 + y^3 + z^3 + 1 = 0$ xác định một mặt trong không gian. Mặt này cong, nhưng nó chứa những đường thẳng. Đặt $y = -x$ và $z = -1$. Khi đó vế trái là $x^3 - x^3 - 1 + 1 = 0$ với mọi $x$, nên mọi điểm $(t, -t, -1)$ nằm trên mặt, và chúng tạo thành một đường thẳng. Có thể ghép cặp bốn hạng tử theo hai cách khác, và điều này cho thêm hai đường thẳng. Trên các số thực không còn đường thẳng nào khác.

Trên các số phức có nhiều hơn. Cho $\omega$ và $\omega'$ là các căn bậc ba của 1. Khi đó $y = -\omega x$, $z = -\omega'$ cũng là một đường thẳng trên mặt. Có chín cách chọn $\omega$ và $\omega'$ và ba cách ghép cặp các hạng tử, nên mặt có 27 đường thẳng. Bây giờ hãy thay đổi một chút các hệ số của phương trình. Mặt bị uốn và các đường thẳng dịch chuyển, nhưng trong không gian xạ ảnh số của chúng vẫn đúng là 27. Năm 1849, Cayley và Salmon chứng minh rằng mọi mặt bậc ba trơn có đúng 27 đường thẳng, bất kể phương trình của nó là gì.

Để chứng minh điều này, bạn phải biết “trơn” nghĩa là gì khi không có giới hạn, chỉ có đại số. Bạn phải thêm các điểm ở vô cực, và xem mọi đường thẳng của không gian như các điểm của một đa tạp mới. Bạn cũng phải biết số chiều của một tập nghiệm trước khi biết các nghiệm. Cuốn sách này xây dựng các công cụ đó và chứng minh định lý trong Chương 11. @fig:g7-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:g7-chapter-graph {fig=g7-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên gọi ngắn, trong các khung cho bốn phần. Các Chương 1 đến 5, 10 và 11 được tô màu chứa chứng minh của cột mốc. Một mũi tên từ một chương đến chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó, nên Chương 12 dùng các Chương 1 đến 8. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này. Chỉ những mũi tên không được cho bởi một đường đi khác theo các mũi tên mới được vẽ.
:::

## Vì sao nên đọc

Một hệ phương trình đa thức có một tập nghiệm, và tập này là một đối tượng hình học: một số điểm, một đường cong, một mặt hay một hình có số chiều cao hơn. Một tập như vậy được gọi là một đa tạp đại số. Đại số tuyến tính trả lời mọi câu hỏi về các phương trình tuyến tính, nhưng một phương trình bậc 3 với hai ẩn đã có thể khó. Hình học đại số hỏi về hình dạng của toàn bộ tập nghiệm. Nó có bao nhiêu mảnh? Số chiều của nó là bao nhiêu? Nó trơn ở đâu? Có công thức nào liệt kê các điểm của nó không? Nó có chứa một đường thẳng không?

Phương pháp là nghiên cứu một đa tạp qua các hàm trên nó. Trên một đa tạp afin, các hàm này tạo thành một vành, và A7 Đại số giao hoán đã chứng minh những định lý mạnh về các vành như vậy. Cuốn sách này biến các định lý đó thành hình học. Một iđêan nguyên tố trở thành một đường cong hay một mặt, một phép địa phương hóa trở thành một mảnh nhỏ của một đa tạp, và chiều Krull trở thành số chiều mà bạn nhìn thấy. Không bước nào cần giới hạn, nên phần lớn các kết quả đúng trên mọi trường đóng đại số, kể cả trên bao đóng đại số của một trường hữu hạn. Một vài kết quả cần một điều kiện về đặc số, và văn bản nêu rõ điều kiện đó.

Cột mốc của cuốn sách là định lý của Cayley và Salmon: mọi mặt bậc ba trơn trong không gian xạ ảnh phức 3 chiều chứa đúng 27 đường thẳng. Chứng minh dùng không gian của mọi đường thẳng, định lý về số chiều của các thớ và tính trơn của mặt, và nó đúng trên mọi trường đóng đại số.

Khi học xong cuốn sách, bạn có thể:

- đi lại giữa một hệ phương trình, iđêan của nó, tập điểm của nó và vành hàm của nó;
- lấy bao đóng của một đa tạp afin trong không gian xạ ảnh, và tìm các điểm ở vô cực của nó;
- quyết định một ánh xạ hữu tỉ xác định ở đâu, và chứng minh hai đa tạp song hữu tỉ với nhau hay không đẳng cấu;
- tìm số chiều của một đa tạp từ trường hàm, từ các thớ và từ các phương trình của nó;
- tìm các điểm kỳ dị của một đa tạp, và các tiếp tuyến của một đường cong phẳng tại mỗi điểm đó;
- tính số giao của hai đường cong phẳng tại một điểm, và dùng định lý Bézout;
- tính giống của một đường cong phẳng, và tìm các hàm có cực điểm cho trước bằng định lý Riemann-Roch;
- giải kỳ dị của một đường cong phẳng bằng cách nổ các điểm;
- dùng đa tạp Grassmann để đếm các đường thẳng cắt những đường thẳng cho trước, và để tìm các đường thẳng trên một mặt;
- tìm 27 đường thẳng của một mặt bậc ba trơn, và mô tả những đường nào trong số đó cắt nhau;
- dựng một đa tạp bằng phép dán, và nói ngôn ngữ của các lược đồ thêm vào điều gì.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong A7 Đại số giao hoán và G1 Tôpô. Sách cũng dành cho người lớn tự học, cùng bạn bè hay trong một nhóm học. Bảy cuốn sách sau bắt đầu từ cuốn này: G13 Lược đồ, A11 Nhóm đại số, G29 Kỳ dị, A28 Hạng tensor, A30 Đại số cụm, C32 Quy hoạch nửa xác định và tổng bình phương, và F18 Tính O-tối tiểu và hình học Diophantus.

Bạn không cần đa tạp trơn, bó, phạm trù, giải tích phức hay hình học xạ ảnh. Bạn cần các phần sau của những cuốn trước.

- Từ A7: lộ trình của nó đến cuốn sách này. Đó là các Chương 1 đến 9, các Mục 10.1 đến 10.3, và Chương 11. Hãy đọc cả các Mục 10.4 và 10.5 về các miền Dedekind, cho Chương 8. Các chương này cho phổ nguyên tố, địa phương hóa, mở rộng nguyên, Nullstellensatz, chuẩn hóa Noether, định lý iđêan chính của Krull, hàm Hilbert, vành định giá rời rạc và vành địa phương chính quy.
- Từ G1: các Chương 1 đến 4 và các Mục 5.1 và 5.2. Chúng cho tôpô, ánh xạ liên tục, không gian con và tích, không gian liên thông, không gian compact và không gian Hausdorff.
- Từ A5: Chương 1 cho bậc của một mở rộng, Chương 2 cho kết thức, Chương 4 cho các mở rộng tách được và định lý phần tử nguyên thủy, Mục 5.1 cho các trường hữu hạn, Mục 10.1 cho biệt thức, và Chương 11 cho bậc siêu việt và định lý Lüroth.
- Từ A4: các Chương 1 đến 7 và 9 đến 11. Chúng cho iđêan và vành thương, phân tích duy nhất trong các vành đa thức, định lý phần dư Trung Hoa, dạng chuẩn Smith và dạng chuẩn Jordan, và định lý cơ sở Hilbert cùng các đa tạp đầu tiên.
- Từ A6: Chương 5 cho tích tensor của các đại số, các Mục 9.3 và 9.4 cho độ dài của một môđun, và Mục 12.3 cho bổ đề Nakayama.
- Từ A2: Mục 2.2 cho không gian thương, các Mục 3.1 đến 3.4 cho không gian đối ngẫu, và Chương 10 cho các dạng toàn phương. Hãy đọc cả Chương 11 cho tích tensor, và các Mục 12.1 đến 12.5 cho lũy thừa ngoài và tọa độ Plücker.
- Từ A3: tác động của nhóm trong Chương 4, dùng cho các Chương 11 và 12.

Bao đóng của cuốn sách này cũng chứa A1, F1, F3, N1 và N3, và các tập phổ thông trừ S22. Hãy làm bài kiểm tra @sec:g7-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu. @sec:g7-recall liệt kê những gì cuốn sách nhắc lại từ các cuốn sách trước.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi về một đường cong hay một mặt, mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Một ý tưởng mới được thấy lần đầu trên một đường cong hay một mặt mà bạn vẽ được. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Ví dụ là đường conic qua năm điểm, số giao của hai đường cong, cây các phép nổ của một điểm kỳ dị và các đường thẳng của một mặt bậc ba trên một trường hữu hạn. Các chương trình nằm trong thư mục `examples/G7` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có Nullstellensatz, chiều Krull, các vành địa phương chính quy và các lược đồ. Nó không có định lý Bézout cho đường cong phẳng, không có định lý Riemann-Roch và không có mặt bậc ba, nên nhiều định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và sách kinh điển. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần công cụ của các cuốn sách sau. Định lý Hironaka về giải kỳ dị và định lý của Lang và Weil về số điểm trên một trường hữu hạn là hai định lý như vậy. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Ba chương kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chỗ chương gặp một cuốn sách ngoài bao đóng. Các cuốn sách đó là G4 Đa tạp, G6 Mặt Riemann và G13 Lược đồ. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy vẽ các điểm thực của mọi đường cong và mọi mặt, rồi hỏi hình vẽ che giấu điều gì. Đường tròn $x^2 + y^2 = 1$ và đường cong $x^2 + y^2 = -1$ trông khác nhau trên $\mathbb{R}$, nơi đường thứ hai không có điểm nào. Trên $\mathbb{C}$, một phép đổi tọa độ biến đường này thành đường kia. Một hình vẽ cũng che giấu các điểm ở vô cực, và trong đặc số 2 hoặc 3 nó có thể gợi ra một điều sai. Mỗi lần như vậy, văn bản nói điều gì bị thiếu.

Một vài đa tạp trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới và mỗi định lý trên chúng.

- Đường bậc ba có điểm nút $y^2 = x^3 + x^2$, tự cắt tại gốc tọa độ, và đường bậc ba có điểm lùi $y^2 = x^3$, có một điểm nhọn ở đó. Cả hai được cho bởi các đa thức của một tham số.
- Đường bậc ba $y^2 = x^3 - x$. Trong đặc số khác 2 nó trơn, và Chương 3 chứng minh rằng không có những hàm hữu tỉ theo một tham số liệt kê được các điểm của nó.
- Đường bậc ba xoắn, đường cong của các điểm $(t, t^2, t^3)$ trong không gian với một điểm ở vô cực.
- Mặt nón $xz = y^2$, một mặt có một điểm kỳ dị.
- Mặt bậc hai $xw = yz$ trong không gian xạ ảnh 3 chiều, mang hai họ đường thẳng.
- Mặt bậc ba Fermat $x^3 + y^3 + z^3 + w^3 = 0$, tức mặt của trang đầu tiên cùng các điểm ở vô cực của nó. Nó trơn khi đặc số khác 3.

Hãy tính theo hai cách. Nhiều mệnh đề của cuốn sách này là những phép đếm, và một chương trình có thể kiểm tra chúng trên một trường hữu hạn. Mặt phẳng xạ ảnh trên trường có $q$ phần tử có $q^2 + q + 1$ điểm, và một đường conic hạng 3 có $q + 1$ điểm. Mặt bậc ba Fermat trên trường có 7 phần tử có đủ 27 đường thẳng của nó và 99 điểm. Hãy làm một trường hợp nhỏ bằng tay trước khi chạy chương trình của chương.

## Ký hiệu

$k$ là trường cơ sở. Nó đóng đại số, với đặc số bất kỳ, và một mệnh đề cần một điều kiện về đặc số sẽ nói rõ điều đó. $\mathbb{F}_q$ là một trường hữu hạn có $q$ phần tử. $\mathbb{A}^n$ và $\mathbb{P}^n$ là không gian afin và không gian xạ ảnh $n$ chiều trên $k$, và $[x_0 : \dots : x_n]$ là một điểm của $\mathbb{P}^n$. P1 Xác suất dùng $\mathbb{P}$ cho một xác suất, điều không xuất hiện ở đây. $S$ là vành đa thức $k[x_0, \dots, x_n]$, và $S_d$ là không gian các dạng bậc $d$ của nó, tức các đa thức mà mỗi hạng tử có bậc $d$. A7 dùng $S$ cho một tập nhân.

$V(J)$ là tập không điểm của một iđêan $J$, và $I(X)$ là iđêan của một tập điểm $X$. Như trong A4, một đa tạp là một tập không điểm, và nó có thể có nhiều thành phần. Vì vậy từ “bất khả quy” được viết ra mỗi khi cần đến. $k[X]$ là vành các hàm đa thức trên một đa tạp afin $X$, và $k(X)$ là trường các hàm hữu tỉ trên một đa tạp bất khả quy. $\mathcal{O}_X(U)$ là vành các hàm chính quy trên một tập mở $U$, $\mathcal{O}_{X, p}$ là vành địa phương tại điểm $p$, và $\mathfrak{m}_p$ là iđêan tối đại của nó. $\varphi^*$ là phép kéo lùi các hàm theo một cấu xạ $\varphi$. $T_pX$ là không gian tiếp xúc tại $p$, với cùng ký hiệu như trong G4.

Với các đường cong phẳng, $F$ và $G$ là các dạng, còn $f$ và $g$ là các đa thức mà chúng cho trên một mảnh afin của mặt phẳng. $m_p(F)$ là bội của một đường cong tại $p$, và $i_p(F, G)$ là số giao của hai đường cong tại $p$. Trong các Chương 8 và 9, $g$ là giống của một đường cong. $D$ là một ước trên một đường cong, $\deg D$ là bậc của nó, $L(D)$ là không gian hàm của nó và $l(D)$ là số chiều của không gian này. Trong hai chương này $K$ là một ước chính tắc, như trong G6. Trong một vài chương trước đó $K$ là một trường. $E$ là một đường cong ngoại lệ của một phép nổ. $\mathrm{Gr}(r, n)$ là đa tạp Grassmann của các không gian con $r$ chiều của $k^n$, nên các đường thẳng của $\mathbb{P}^3$ tạo thành $\mathrm{Gr}(2, 4)$. Trong Chương 11, $a_i$, $b_i$ và $c_{ij}$ là 27 đường thẳng. Một tham chiếu như “A7, Mục 1.5” chỉ đến một mục của A7.

## Bốn phần

Phần I, các Chương 1 đến 3, là về các đa tạp và các ánh xạ. Chương 1 đọc Nullstellensatz như một cuốn từ điển giữa các iđêan và các tập điểm, và cho thấy các ánh xạ đa thức cũng chính là các đồng cấu của các vành hàm. Chương 2 thêm các điểm ở vô cực và dựng các đa tạp xạ ảnh. Chương 3 định nghĩa các cấu xạ và ánh xạ hữu tỉ, và chứng minh rằng ảnh của một đa tạp xạ ảnh là đóng.

Phần II, các Chương 4 và 5, là về số chiều và tính trơn. Chương 4 tính số chiều theo nhiều cách, và chứng minh định lý về số chiều của các thớ. Chương 5 định nghĩa không gian tiếp xúc bằng đại số, và chứng minh rằng phần lớn các điểm của một đa tạp là trơn và một siêu phẳng tổng quát cắt một đa tạp xạ ảnh trơn theo một đa tạp trơn.

Phần III, các Chương 6 đến 9, là về các đường cong. Chương 6 phân loại các điểm của một đường cong phẳng, và tìm các điểm uốn (điểm mà tiếp tuyến gặp đường cong với bội lớn hơn 2). Chương 7 đếm các điểm chung của hai đường cong phẳng và chứng minh định lý Bézout. Chương 8 hỏi một hàm trên một đường cong có thể có những không điểm và cực điểm nào, và chứng minh định lý Riemann-Roch. Chương 9 thay một điểm bằng tập các phương đi qua nó, và dùng điều này để loại bỏ các điểm kỳ dị của một đường cong.

Phần IV, các Chương 10 đến 12, là về các đường thẳng, các mặt và phép dán. Chương 10 làm cho tập mọi đường thẳng của không gian thành một đa tạp, và chứng minh rằng bốn đường thẳng tổng quát có đúng hai đường thẳng cắt cả bốn. Chương 11 chứng minh cột mốc. Sau đó chương cho thấy một mặt bậc ba trơn là mặt phẳng được nổ tại sáu điểm, và tìm nhóm các đối xứng của 27 đường thẳng, nhóm này có cấp 51840. Chương 12 định nghĩa các đa tạp không có không gian bao quanh, bằng phép dán, và kết thúc ở nơi lý thuyết lược đồ bắt đầu.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:g7-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: các Chương 1 và 2, các Mục 3.1 đến 3.7, 4.1 đến 4.7 và 5.1 đến 5.6. Sau đó đọc các Mục 10.1 đến 10.5 và 11.1 đến 11.4.
- Lộ trình đến G13 Lược đồ: các Chương 1 đến 8, các Mục 9.1 đến 9.4, và Chương 12.
- Lộ trình đến A11 Nhóm đại số: các Chương 1 đến 5 và các Mục 8.1, 8.2, 10.1 đến 10.4, 10.6 và 12.1 đến 12.7. Trong Mục 8.2, hãy bỏ qua các ví dụ về đường cong phẳng trơn. Chúng dùng các Mục 6.4 và 7.5, và không có gì trên lộ trình này cần đến chúng.
- Lộ trình đến G29 Kỳ dị: các Chương 1 đến 9.
- Lộ trình đến A28, A30 và C32: các Chương 1 đến 5 và 10, với các Mục 6.1 đến 6.4, 7.1 đến 7.4 và 7.7.
- Một khóa học một học kỳ: các Chương 1 đến 7, rồi các Mục 10.1 đến 10.5 và 11.1 đến 11.4.
