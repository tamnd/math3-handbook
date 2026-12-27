---
title: "Cách dùng cuốn sách này"
source: content/C8-classical-mechanics/00-front/01-c8-how-to-use.md
source_hash: "0a586d98"
translator: agent
reviewed_by: ""
---

Hãy ném một hòn đá với tốc độ 1.2, vuông góc với đường nối đến một ngôi sao có khối lượng $M$, từ khoảng cách 1, theo đơn vị mà $GM = 1$. Hòn đá không thoát đi. Năng lượng của nó là $1.2^2/2 - 1 = -0.28$, nên nó chuyển động trên một đường elip có ngôi sao ở một tiêu điểm. Đường elip có bán trục lớn 1.785714 và tâm sai 0.44, và hòn đá trở về sau thời gian 14.9933. Vì sao là một đường elip, và vì sao quỹ đạo khép kín? N4 có thể tích phân các phương trình chuyển động, và các con số khớp với đường elip đến nhiều chữ số. N4 không nói được vì sao. Cuốn sách này trả lời bằng hình học của các phương trình. Các định luật chuyển động là các phương trình trên đa tạp, một phép đối xứng cho một đại lượng bảo toàn, và khi có đủ đại lượng bảo toàn thì chuyển động buộc phải nằm trên một xuyến, nơi nó đều đặn. @fig:c8-chapter-graph cho thấy mười một chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:c8-chapter-graph {fig=c8-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này trong bốn phần, với tên rút gọn. Các hộp của mỗi phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên liền nét đến nó. Phía sau một mũi tên đứt nét, bạn chỉ cần những gì mà các mục được nêu dùng đến. Một mũi tên đứt nét nói rằng chỉ một số mục được dùng. Chương 9 dùng các Mục 8.1 đến 8.3, và Chương 10 dùng các Mục 9.1 đến 9.4. Chương 9 cũng dùng các Chương 1 và 3.
:::

## Vì sao nên đọc

Cơ học cổ điển là phần lâu đời nhất của vật lý toán, và nó vẫn là một nguồn của toán học mới. Các định luật Newton cho chuyển động của các điểm dưới dạng phương trình vi phân. Lagrange viết các phương trình này trong mọi tọa độ hợp với các ràng buộc, và Hamilton viết chúng với động lượng thay cho vận tốc. Theo ngôn ngữ của G4, các phương trình Lagrange sống trên phân thớ tiếp xúc $TQ$ của đa tạp các vị trí. Các phương trình Hamilton là dòng của một trường vectơ Hamilton trên phân thớ đối tiếp xúc $T^*Q$. Mỗi bước làm lộ ra thêm một phần của cấu trúc. Một phép đối xứng của hệ cho một đại lượng bảo toàn, theo định lý Noether. Các đại lượng bảo toàn có móc Poisson triệt tiêu cắt không gian pha thành các xuyến, theo định lý Liouville-Arnold, cột mốc của cuốn sách này. Trên mỗi xuyến, chuyển động là tựa tuần hoàn. Một thay đổi nhỏ của hệ phá hủy một số xuyến và giữ lại phần lớn các xuyến, như định lý KAM nói. Vì vậy cùng một dạng chính tắc giải thích vì sao một số chuyển động đều đặn và những chuyển động khác thì không.

Khi học xong cuốn sách, bạn có thể:

- viết các phương trình Newton cho một hệ điểm, chứng minh các định luật bảo toàn động lượng, mômen động lượng và năng lượng, và giải bài toán Kepler bằng vectơ Runge-Lenz;
- dựng không gian cấu hình của một hệ có ràng buộc thành một đa tạp $Q$, viết Lagrangian của nó trên $TQ$, và rút ra các phương trình Lagrange từ nguyên lý d’Alembert;
- rút ra phương trình Euler-Lagrange, dùng nguyên lý Hamilton và nguyên lý Maupertuis, và đọc chuyển động tự do như chuyển động theo các đường ngắn nhất của một mêtric;
- tìm các dao động chuẩn và các tần số chuẩn của một hệ gần một điểm cân bằng ổn định, và kiểm tra cộng hưởng tham số bằng vết Floquet;
- tìm tích phân mà một phép đối xứng một tham số cho theo định lý Noether, và tính ánh xạ động lượng của một tác động của nhóm Lie;
- viết các phương trình Euler của một vật rắn, vẽ các đường polhode của nó, và chứng minh những phép quay dừng nào là ổn định;
- chuyển từ một Lagrangian sang một hàm Hamilton bằng ánh xạ Legendre, viết các phương trình Hamilton dưới dạng một trường vectơ Hamilton, và chứng minh định lý Liouville và định lý hồi quy Poincaré;
- tính các móc Poisson, kiểm tra một phép đổi biến có chính tắc hay không, và giải thích vì sao các phương pháp tích phân symplectic giữ cho sai số năng lượng bị chặn;
- giải phương trình Hamilton-Jacobi bằng cách tách biến, và giải bài toán Kepler lần thứ hai;
- chứng minh định lý Liouville-Arnold và tính các biến tác dụng-góc của dao động tử, của con lắc và của bài toán Kepler;
- dùng nguyên lý trung bình hóa, giải thích các mẫu số nhỏ, phát biểu định lý KAM, và đọc các chân dung pha của rôto bị kích.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong N4 Phương trình vi phân thường và G4 Đa tạp. Bạn không cần đã học vật lý. Chương 1 bắt đầu từ các phương trình Newton, viết dưới dạng một hệ của N4. Cuốn sách cũng dành cho người lớn tự học. Bạn có thể học cùng bạn bè hay một lớp, cùng chạy các chương trình và so sánh các con số. C14 Cơ học lượng tử và C18 Cơ học môi trường liên tục và trường bắt đầu từ cuốn sách này, và người đọc G16 Hình học symplectic thường đọc nó trước.

Từ N4 bạn cần các Chương 1 đến 5 và 9 đến 12. Các chương này cho dòng của một hệ ôtônôm, các quỹ đạo và tích phân đầu của nó, sự phụ thuộc trơn vào giá trị ban đầu, và công thức Liouville. Chúng cũng cho các hệ tuyến tính trong mặt phẳng, lý thuyết Floquet và phương trình Hill. Các chương sau cho phép tuyến tính hóa tại một điểm cân bằng, sự ổn định Lyapunov, các hệ Hamilton trong $\mathbb{R}^{2m}$, các hệ bảo toàn trong mặt phẳng, các quỹ đạo tuần hoàn và ánh xạ Poincaré.

Từ G4 bạn cần các Chương 1 đến 3, 5 và 7 đến 12. Các chương này cho đa tạp và các tập mức chính quy, với $SO(3)$ là một ví dụ, và các phân thớ tiếp xúc và đối tiếp xúc. Chúng cũng cho trường vectơ, dòng và móc Lie, mêtric Riemann và đạo hàm Lie. Cuối cùng là các dạng vi phân với công thức Cartan, dạng symplectic chính tắc của một phân thớ đối tiếp xúc, định lý Stokes, đối đồng điều de Rham, định lý Frobenius và các nhóm Lie.

Bao đóng của cuốn sách này cũng chứa A1, A2, F1, F3, G1, N1, N2, N3 và các cuốn sách phổ thông. Từ N2 bạn cần nhân tử Lagrange, các trường bảo toàn, phép thử đạo hàm cấp hai, khối tâm và mômen quán tính. Từ A1 bạn cần tích có hướng, định lý phổ và thương Rayleigh. Từ A2 bạn cần các cơ sở symplectic của một dạng thay phiên. N10 Hệ động lực, G3 Đường cong và mặt và C1 Giải tích số không nằm trong bao đóng. Nhiều người đọc đã gặp chúng, và các Chương 3, 7, 8 và 11 kết thúc bằng một mục liên kết đến chúng. Bạn có thể bỏ qua các mục liên kết này. Hãy làm bài kiểm tra @sec:c8-are-you-ready trước. Bài kiểm tra mất khoảng 45 phút. Mỗi đáp án nêu tên mục của N4, G4, N2, A1 hay A2 dạy kỹ năng đó. @sec:c8-recall liệt kê những gì cuốn sách nhắc lại từ các cuốn trước.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu về một trong các hệ xuyên suốt, chẳng hạn vì sao một cuốn sách ném lên và quay quanh trục giữa của nó lại lật. Chương tính ra một câu trả lời trên hệ đó trước khi phát biểu một định lý.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó.
5. Chương trình. Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/C8` của mã nguồn cuốn sách, với các phép kiểm thử kiểm tra nó. Mỗi chương cũng có 9 hoặc 10 hình, mỗi hình được một chương trình vẽ ra.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
8. Một bản tóm tắt.
9. Mười tám bài tập trên một thang bốn bậc, và hai mươi bài trong Chương 10. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần một lựa chọn phương pháp hoặc hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo kinh điển. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải hoặc gợi ý.

Một vài định lý được phát biểu mà không có chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Định lý Darboux trong Chương 8 và định lý KAM trong Chương 11 nằm trong số đó. Chương 8 chứng minh trường hợp tuyến tính và trường hợp phẳng của định lý Darboux. Cuốn sách đánh dấu mỗi định lý như vậy, nói chứng minh của nó ở đâu, và kiểm tra nó trên một hệ xuyên suốt.

Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Thư viện Mathlib của Lean có nhóm symplectic của các ma trận, dòng của phương trình vi phân, đường cong tích phân và móc Lie trên đa tạp, nhóm Lie và tính hồi quy Poincaré cho các ánh xạ giữ nguyên một độ đo. Nó không có cơ học Lagrange hay cơ học Hamilton, không có móc Poisson của các hàm trên một đa tạp symplectic, không có định lý Noether và không có định lý Liouville-Arnold. Vì vậy các bài tập Lean của cuốn sách này làm việc với ma trận, đạo hàm và tích phân.

## Cách đọc

Các chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc chứng minh của một định lý, hãy tính xem định lý nói gì trên một trong các hệ xuyên suốt, bằng tay hoặc bằng chương trình của chương. Sau khi đọc chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của bạn.

Cuốn sách giữ bốn quy tắc.

- Cùng một nhóm hệ đi suốt cuốn sách, và mỗi chương gặp chúng trước khi gặp một định lý. Đó là con lắc $H = p^2/2 - \cos q$, dao động tử điều hòa, quỹ đạo Kepler ở trên, con lắc kép, vật rắn tự do và con lắc cầu. @sec:c8-recall mô tả từng hệ. Chương 4 thêm một chuỗi khối lượng và một mô hình tuyến tính của cacbon đioxit, và Chương 11 thêm rôto bị kích.
- Một chuyển động được tính ra hoặc một bức tranh đến trước mỗi bước trừu tượng. Mỗi định nghĩa được thấy lần đầu trên một trong các hệ xuyên suốt, và mỗi định lý được theo sau bởi một phép kiểm tra trên một trong các hệ đó.
- Mọi con số in trong sách đều được một chương trình Go tính lại, nên bạn có thể tính lại nó.
- Mỗi chương có 9 hoặc 10 hình, mỗi hình được một chương trình trong thư mục `figs/C8` vẽ ra. Mỗi chương trình vẽ hình kiểm tra một sự kiện mà hình cho thấy, chẳng hạn một đại lượng bảo toàn, một chu kỳ, một diện tích hay một tần số.

Bạn có thể kiểm tra một số con số của cuốn sách ngay bây giờ. Quỹ đạo Kepler ở trên đến gần ngôi sao nhất ở khoảng cách 1 và ra xa nhất ở khoảng cách 2.571429. Con lắc với biên độ $\pi/2$ có chu kỳ 7.416299, so với $2\pi = 6.283185$ của dao động tử tuyến tính. Con lắc kép với các khối lượng bằng nhau, các độ dài bằng nhau và $g/l = 1$ có các tần số chuẩn 0.765367 và 1.847759, các nghiệm của $\nu^2 = 2 \mp \sqrt{2}$. Con lắc trên đường phân lưu của nó có tác dụng $8/\pi = 2.546479$.

Hãy chạy chương trình của một chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Sau đó so sánh các con số của bạn với các con số của chương trình. Nếu một năng lượng đáng lẽ phải không đổi lại trôi đi, thì bước quá lớn hoặc các phương trình sai.

## Ký hiệu

$Q$ là đa tạp cấu hình, có số chiều $n$, với các tọa độ địa phương $q = (q^1, \dots, q^n)$. $TQ$ là phân thớ tiếp xúc của nó, với các vận tốc $v = q'$, và $T^*Q$ là phân thớ đối tiếp xúc của nó, với các động lượng $p = (p_1, \dots, p_n)$. $L(q, v, t)$ là một Lagrangian và $H(q, p, t)$ là một hàm Hamilton. $E$ là năng lượng, $T$ là động năng và $U$ là thế năng, mà N4 viết là $V$. $M$ là vectơ mômen động lượng, $A$ là vectơ Runge-Lenz và $m$ là một khối lượng. Ánh xạ Legendre là $FL \colon TQ \to T^*Q$.

1-dạng chính tắc là $\lambda = \sum p_i \, dq^i$, và dạng symplectic là $\omega = -d\lambda = \sum dq^i \wedge dp_i$, như trong G4, Mục 8.8. Trường vectơ Hamilton $X_H$ được xác định bởi $i_{X_H} \omega = dH$. Điều này cho $q' = \partial H/\partial p$ và $p' = -\partial H/\partial q$, đúng dấu của N4. Ma trận $J$ có các khối $0, I$ ở hàng thứ nhất và $-I, 0$ ở hàng thứ hai, như $J_m$ trong A2. Móc Poisson là
$$\{f, g\} = \sum_{i=1}^n \left( \frac{\partial f}{\partial q^i} \frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i} \frac{\partial g}{\partial q^i} \right).$$
Vì vậy $df/dt = \{f, H\}$ dọc theo một chuyển động, và $[X_f, X_g] = -X_{\{f, g\}}$ cho các trường.

Dòng của một trường là $\varphi_t$, như trong N4; G4 viết $\theta_t$. $R(t)$ là một phép quay, $\mathbb{I}$ là tensor quán tính với các mômen chính $I_1$, $I_2$, $I_3$, và $\Omega$ là vận tốc góc trong vật. Trong các Chương 10 và 11, $I = (I_1, \dots, I_n)$ là các biến tác dụng, $\varphi$ là các biến góc và $\nu(I)$ là vectơ tần số. Ký hiệu $\omega$ đứng một mình luôn chỉ dạng symplectic, nên các tần số được viết là $\nu$. $S$ là một hàm sinh hoặc hàm Hamilton-Jacobi. Một tham chiếu như “G4, Định lý 8.8” chỉ đến một kết quả của G4.

## Bốn phần

Phần I, các Chương 1 đến 3, là cơ học Newton và cơ học Lagrange. Chương 1 viết các phương trình Newton dưới dạng một hệ của N4, chứng minh các định luật bảo toàn, và giải bài toán hai vật và bài toán Kepler, với vectơ Runge-Lenz và phương trình Kepler. Chương 2 biến các vị trí của một hệ có ràng buộc thành một đa tạp $Q$, rút ra các phương trình Lagrange trên $TQ$ từ nguyên lý d’Alembert, và xét các hệ quy chiếu quay và lực từ. Chương 3 rút ra phương trình Euler-Lagrange từ biến phân thứ nhất, chứng minh nguyên lý Hamilton, và chỉ ra rằng chuyển động tự do làm cho độ dài dừng, như nguyên lý Maupertuis nói.

Phần II, các Chương 4 đến 6, nói về dao động, đối xứng và vật rắn. Chương 4 tìm các dao động chuẩn gần một điểm cân bằng ổn định và xét các dao động cưỡng bức và cộng hưởng tham số. Chương 5 chứng minh định lý Noether cho các tác động của nhóm Lie trên $Q$, dựng các ánh xạ động lượng, và rút gọn một hệ bằng một tọa độ cyclic. Chương 6 đặt một vật rắn lên $SO(3)$, chứng minh các phương trình Euler, giải chuyển động Euler-Poinsot, và xét con quay đối xứng nặng.

Phần III, các Chương 7 đến 9, là cơ học Hamilton. Chương 7 chuyển sang $T^*Q$ bằng ánh xạ Legendre, viết các phương trình Hamilton với dạng chính tắc, và chứng minh định lý Liouville và định lý hồi quy Poincaré. Chương 8 nghiên cứu các phép biến đổi chính tắc và móc Poisson, phát biểu định lý Darboux, và dựng các phương pháp tích phân symplectic. Chương 9 dựng các hàm sinh, giải phương trình Hamilton-Jacobi bằng cách tách biến, và xét bài toán Kepler và bài toán hai tâm cố định.

Phần IV, các Chương 10 và 11, nói về các hệ khả tích và nhiễu. Chương 10 chứng minh định lý Liouville-Arnold, cột mốc của cuốn sách, và dựng các biến tác dụng-góc cho dao động tử, con lắc và bài toán Kepler. Chương 11 xét phép trung bình hóa và các bất biến đoạn nhiệt, giải thích các mẫu số nhỏ, phát biểu định lý KAM, và nghiên cứu rôto bị kích.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn đến một nhóm sách sau này. Chương trình của @fig:c8-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi chương mà các chương của nó dùng.

- Phần cốt lõi, cho mọi người đọc: các Chương 1 đến 3.
- Lộ trình Lagrange: phần cốt lõi, rồi các Chương 4, 5 và 6.
- Lộ trình Hamilton: các Chương 1 và 2, các Mục 3.1 đến 3.3, Chương 7, các Mục 8.1 đến 8.3 và 9.1 đến 9.4, và Chương 10. Trước Mục 9.3, hãy đọc định nghĩa của tác dụng trong Mục 3.4 và định nghĩa của tác dụng rút gọn trong Mục 3.7.
- Lộ trình đến cột mốc: các Chương 1, 2, 3, 5, 7 và 8, các Mục 9.1 đến 9.4, và Chương 10. Mục 8.4 dùng ánh xạ động lượng của Chương 5.
- Lộ trình đến C14 Cơ học lượng tử: giống lộ trình đến cột mốc. C14 dùng hàm Hamilton, các móc Poisson, ánh xạ động lượng của $SO(3)$ và các biến tác dụng.
- Lộ trình đến C18 Cơ học môi trường liên tục và trường: các Chương 1 đến 5 và 7.
- Lộ trình đến G16 Hình học symplectic: lộ trình đến cột mốc, rồi Chương 6. Vật rắn tự do của Chương 6 là một ví dụ đầu tiên về phép rút gọn bằng một phép đối xứng, một chủ đề của G16.
- Một khóa học một học kỳ: các Chương 1 đến 5 và 7, cùng các Mục 8.1 đến 8.3.
