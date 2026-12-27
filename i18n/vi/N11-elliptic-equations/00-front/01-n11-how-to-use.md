---
title: "Cách dùng cuốn sách này"
source: content/N11-elliptic-equations/00-front/01-n11-how-to-use.md
source_hash: "2a2c2e55"
translator: agent
reviewed_by: ""
---

Ba tấm kim loại được giữ nhiệt ở mép cho đến khi không còn gì thay đổi. Nhiệt độ bên trong thay đổi thế nào?

Tấm thứ nhất là một bức tường gồm hai lớp, mỗi lớp dày $1/2$. Lớp thứ hai dẫn nhiệt tốt gấp bốn lần lớp thứ nhất. Mặt bên trái có nhiệt độ 1 và mặt bên phải có nhiệt độ 0. Nhiệt độ tại chỗ hai lớp tiếp giáp là 0.2. Độ dốc của nó là $-1.6$ trong lớp thứ nhất và $-0.4$ trong lớp thứ hai. Vậy nhiệt độ không có đạo hàm tại chỗ tiếp giáp, và không hàm nào có đạo hàm cấp hai giải được bài toán.

Tấm thứ hai là một đĩa bán kính 1, và mép của nó có nhiệt độ $\cos\theta$ tại góc $\theta$. Nếu kim loại như nhau ở mọi nơi và theo mọi hướng thì nhiệt độ tại khoảng cách $r$ từ tâm là $r\cos\theta$. Bây giờ cho kim loại dẫn nhiệt dọc theo các bán kính tốt gấp bốn lần dọc theo các đường tròn quanh tâm. Khi đó nhiệt độ là $\sqrt{r}\,\cos\theta$. Nó liên tục, nhưng độ dốc của nó dọc theo trục là $1/(2\sqrt{r})$, bằng 5 tại $r = 1/100$ và không bị chặn gần tâm.

Tấm thứ ba được ghép từ một triệu mảnh nhỏ của nhiều kim loại khác nhau, theo một thứ tự mà không ai ghi lại. Ta chỉ biết rằng độ dẫn nhiệt nằm giữa 1 và 4 tại mỗi điểm. Nhiệt độ có thể có bước nhảy bên trong tấm không? Có một cận nào cho sự thay đổi của nó trên một khoảng cách ngắn mà đúng cho mọi tấm như vậy không?

Câu trả lời là định lý De Giorgi, Nash và Moser, cột mốc của cuốn sách này. Nhiệt độ luôn liên tục bên trong tấm. Ở xa mép, sự thay đổi của nó trên một khoảng cách ngắn $d$ không vượt quá một hằng số nhân với $d^{\gamma}$. Số mũ $\gamma > 0$ chỉ phụ thuộc vào số chiều và vào các số 1 và 4. Tấm thứ hai cho thấy rằng ở đây $\gamma$ không thể lớn hơn $1/2$. @fig:n11-chapter-graph cho thấy mười hai chương của cuốn sách trong năm phần và cách chúng phụ thuộc vào nhau.

::: figure fig:n11-chapter-graph {fig=n11-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Các ô tô màu của Chương 1, 2, 3, 4 và 9 chứa chứng minh của cột mốc, trừ một bổ đề của Chương 5. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó, và Chương 8 dùng tất cả các Chương 1 đến 7. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này. Hình chỉ vẽ những mũi tên không được cho bởi một đường đi khác theo các mũi tên.
:::

## Vì sao nên đọc

Các phương trình eliptic mô tả các trạng thái nghỉ: nhiệt độ của một vật sau một thời gian dài, hình dạng của một tấm chịu tải, thế của một điện tích, một màng xà phòng. Trong hình học, chúng cho mêtric tốt nhất trên một mặt, và trong xác suất, chúng cho xác suất để một đường đi ngẫu nhiên rời một miền qua một cánh cửa cho trước.

Các hệ số của một phương trình như vậy mô tả vật liệu. Với các vật liệu thật, chúng có bước nhảy từ điểm này sang điểm khác. Với một phương trình phi tuyến, chúng phụ thuộc vào chính nghiệm, nên ta không biết gì về chúng trước khi giải phương trình. Cuốn sách này dạy phương pháp xử lý được cả hai trường hợp. Trước hết, bạn mở rộng không gian các hàm cho đến khi phải có một nghiệm. Đó là một nghiệm yếu, và nó nằm trong một không gian Sobolev. Sau đó bạn chứng minh rằng nghiệm yếu tốt hơn mức nó buộc phải có. Bước thứ hai này được gọi là lý thuyết chính quy, và phần lớn nhất của cuốn sách nói về nó.

Khi học xong cuốn sách, bạn có thể:

- làm việc với các đạo hàm yếu, và xấp xỉ, thác triển và thu hẹp các hàm của một không gian Sobolev;
- dùng các phép nhúng Sobolev, Morrey, và Rellich-Kondrachov, và nói điều gì không còn đúng tại các số mũ giới hạn;
- chuyển một bài toán biên thành một bài toán yếu, và giải nó bằng định lý Lax-Milgram hoặc bằng định lý luân phiên Fredholm;
- chứng minh rằng nghiệm yếu trơn khi dữ kiện trơn, bên trong một miền và tới tận biên của nó;
- dùng nguyên lý cực đại cho các toán tử tổng quát, để so sánh, để chứng minh tính đối xứng và sự tồn tại;
- rút ra các ước lượng Schauder và các ước lượng Calderón-Zygmund, và dùng chúng;
- tìm trị riêng chính của một toán tử không đối xứng;
- chứng minh định lý De Giorgi, Nash và Moser, và định lý Krylov-Safonov;
- giải bài toán Dirichlet cho phương trình mặt cực tiểu, và nói nó không giải được trên những miền nào;
- giải thích vì sao lý thuyết cho một phương trình không còn đúng cho các hệ, và điều gì của nó còn lại.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất của chương trình sau đại học đã học xong N9 Phương trình đạo hàm riêng. Sách cũng dành cho người lớn tự học. N17 Phép tính biến phân, N19 Giải tích vi địa phương, N20 Lý thuyết độ đo hình học, N22 Phương trình tiến hóa, C10 Phương trình đạo hàm riêng số, C18 Cơ học môi trường liên tục và trường và G15 Hình học phức bắt đầu từ cuốn sách này.

Bạn không cần đa tạp, phép tính biến phân hay tích phân kỳ dị. Bạn cần những phần sau của các cuốn sách trước.

- Từ N9: lộ trình của nó dẫn tới cuốn sách này. Đó là Chương 1, 3 và 4, Mục 5.1, 5.2 và 5.5, Chương 7, và Mục 8.1 đến 8.3. Chúng cho các giá trị trung bình, nguyên lý cực đại, các hàm Green, phương pháp Perron, không gian năng lượng và các trị riêng của một tập mở bị chặn. Mục 9.7 của N9 có thêm một sự kiện mà Chương 1 dùng: một hàm Lipschitz khả vi hầu khắp nơi.
- Từ N8: định lý Plancherel ở Mục 6.3, các không gian Sobolev trên $\mathbb{R}^n$ ở Mục 8.7, và các nhân tử ở Mục 12.5. Lộ trình của N8 dẫn tới N9 chứa tất cả những điều này.
- Từ N7: lộ trình của nó dẫn tới N8, và qua đó tới cuốn sách này. Được dùng nhiều nhất là định lý Lax-Milgram, hội tụ yếu, định lý luân phiên Fredholm, định lý điểm bất động Schauder và đạo hàm của một phân bố.
- Từ N6: phần lõi, Chương 1 đến 6, và Chương 7, 8, 10 và 11. Chúng cho các không gian $L^p$, các hàm làm trơn, các tập compact trong $L^p$, hàm cực đại, bổ đề phủ Vitali và tọa độ cực. Chương 12 còn cần độ đo Hausdorff của N6, Mục 13.3.
- Từ N3: định lý Arzelà-Ascoli ở Mục 10.3.
- Từ N2: toán tử Laplace, ma trận các đạo hàm cấp hai và định lý divergence.

Các cuốn sách mà cuốn sách này dựa vào, trực tiếp hay gián tiếp, còn gồm A1, A2, F1, F3, G1, N1, N4 và N5, cùng các cuốn sách phổ thông. Hãy làm bài kiểm tra @sec:n11-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải. Bài toán thường là một hàm cho thấy vì sao ước lượng dễ nghĩ tới nhất lại sai.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một ước lượng được gặp lần đầu trên một hàm mà bạn có thể viết ra. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Ví dụ là phần tử hữu hạn tuyến tính, một chương trình giải phương trình có hệ số nhảy, các hình lập phương dừng của Calderón và Zygmund, và phương pháp Newton cho một màng xà phòng. Các chương trình nằm trong thư mục `examples/N11` của mã nguồn cuốn sách, cùng các phép thử so các số của chúng với giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có bất đẳng thức Sobolev trên $\mathbb{R}^n$, định lý Lax-Milgram và các không gian Sobolev $H^s(\mathbb{R}^n)$. Nó không có không gian Sobolev trên một miền và không có định lý nào về phương trình eliptic, nên phần lớn các định lý của cuốn sách này vẫn đang chờ một chứng minh hình thức. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các công cụ khác hoặc cần cả một cuốn sách riêng. Hằng số tốt nhất trong bất đẳng thức Sobolev và định lý Evans-Krylov về các phương trình lồi là hai trong số đó. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó. Các Chương 7, 8 và 10 kết thúc bằng một phần cho thấy nơi chương gặp một cuốn sách mà cuốn sách này không dựa vào. Đó là N13 Giải tích điều hòa, N12 Lý thuyết phổ và P4 Quá trình ngẫu nhiên. Không mục nào về sau của cuốn sách này dùng các phần đó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này, và phần lớn chúng chứng minh một bất đẳng thức. Hãy đọc mỗi chứng minh với một cây bút chì, và đặt ba câu hỏi cho mỗi bất đẳng thức.

Thứ nhất, nó xử sự thế nào khi đổi tỉ lệ? Hãy thay $u(x)$ bằng $u(rx)$ và xem hai vế thay đổi thế nào. Một bất đẳng thức trên toàn không gian chỉ có thể đúng với mọi $u$ nếu hai vế thay đổi theo cùng một thừa số. Phép thử này mất một phút, nó tìm ra các số mũ cho bạn, và nó tìm ra phần lớn các lỗi.

Thứ hai, hằng số phụ thuộc vào những gì? Văn bản viết “$C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$”, và danh sách này thường là toàn bộ ý nghĩa của định lý. Hằng số của Chương 6 phụ thuộc vào cách các hệ số thay đổi, còn hằng số của Chương 9 thì không. Vì thế Chương 9 dùng được cho các phương trình phi tuyến, còn Chương 6 không thể dùng trước tiên.

Thứ ba, ta đã giả thiết gì về $u$? Một ước lượng cho một hàm đã trơn sẵn được gọi là một ước lượng tiên nghiệm. Nó không nói rằng có một nghiệm trơn. Văn bản luôn nói sự tồn tại được suy ra từ nó như thế nào.

Một vài hàm trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Lũy thừa $|x|^{-a}$ trong hình cầu đơn vị. Trong $\mathbb{R}^3$, năng lượng của nó hữu hạn khi và chỉ khi $a < 1/2$.
- Hàm $\log\log(e/|x|)$ trong đĩa đơn vị. Năng lượng của nó hữu hạn, và nó không bị chặn.
- Hàm $xy\log|x|$, với $|x| = r$ là khoảng cách tới 0 trong mặt phẳng. Laplacian của nó là $4xy/r^2$, bị chặn, còn đạo hàm cấp hai $u_{xy}$ của nó thì không.
- Nghiệm $\sqrt{r}\,\cos\theta$ của tấm thứ hai, và các hàm cùng họ với những số mũ khác.
- Trường $x/|x|$ trên $\mathbb{R}^n$ bỏ đi điểm 0. Trong Chương 12, nó là nghiệm của một hệ eliptic, và nó không liên tục tại 0.

## Ký hiệu

$U$ là một tập mở của $\mathbb{R}^n$, $\partial U$ là biên của nó, và $\nu$ là pháp tuyến đơn vị hướng ra ngoài. Mỗi phát biểu nói rõ $U$ có bị chặn hay không. $U' \Subset U$ nói rằng bao đóng của $U'$ compact và nằm trong $U$. $B_r(x)$ là hình cầu mở bán kính $r$ tâm $x$, và $B_r$ là hình cầu tâm 0. $\omega_n$ là thể tích của hình cầu đơn vị, và $dS$ là độ đo diện tích trên một mặt. Trung bình của $u$ trên $B_r(x)$ là $u_{x,r}$.

$\nabla u$, $\partial_i u$ và $\partial^\alpha u$ là các đạo hàm yếu, và $D^2 u$ là ma trận các đạo hàm cấp hai. $W^{k,p}(U)$ là không gian Sobolev gồm các hàm trong $L^p(U)$ có các đạo hàm yếu tới cấp $k$ thuộc $L^p(U)$, và $H^k(U) = W^{k,2}(U)$. $W_0^{k,p}(U)$ là bao đóng của các hàm thử trong đó. $H_0^1(U)$ là không gian năng lượng $V(U)$ của N9, Mục 7.5, và $H^{-1}(U)$ là không gian đối ngẫu của nó. $C^{k,\gamma}(\bar{U})$ là không gian các hàm có $k$ đạo hàm liên tục Hölder với số mũ $\gamma$. Với $p < n$, số mũ Sobolev là $p^* = np/(n - p)$, và $p'$ là số mũ liên hợp của $p$.

Các dấu là các dấu của N9. $\Delta$ là tổng các đạo hàm cấp hai, và $\Phi$ là nghiệm cơ bản với $-\Delta\Phi = \delta$. Toán tử của cuốn sách này được viết theo một trong hai dạng,
$$ Lu = -\operatorname{div}(A\nabla u) + b \cdot \nabla u + cu \qquad\text{hoặc}\qquad Lu = -\sum_{i,j} a_{ij}\,\partial_{ij}u + b \cdot \nabla u + cu , $$
nên $L = -\Delta$ là mẫu, và các trị riêng của nó dương. Dạng thứ nhất được gọi là dạng divergence, và dạng thứ hai là dạng không divergence. Các hằng số eliptic là $a_0$ và $a_1$ với $0 < a_0 \le a_1$: tại mỗi điểm, $A\xi \cdot \xi \ge a_0|\xi|^2$ và $|A\xi| \le a_1|\xi|$ với mọi $\xi \in \mathbb{R}^n$. Nhiều sách viết $\lambda$ và $\Lambda$ cho chúng. Ở đây $\lambda$ là một trị riêng. Chữ $C$ là một hằng số có thể thay đổi từ dòng này sang dòng khác.

Biến đổi Fourier là biến đổi của N8, với $e^{-2\pi i x \cdot \xi}$ trong tích phân. Một tham chiếu như “N9, Mục 7.5” chỉ tới một mục của N9.

## Năm phần

Phần I, Chương 1 và 2, xây dựng các không gian. Chương 1 định nghĩa các đạo hàm yếu và các không gian Sobolev trên một tập mở, và cho các hàm của chúng giá trị biên. Chương 2 chứng minh các bất đẳng thức Sobolev, Morrey, Poincaré và Trudinger, và định lý Rellich-Kondrachov về tính compact. Phần II, Chương 3 và 4, là lý thuyết trong $L^2$. Chương 3 tìm các nghiệm yếu, và tính chúng bằng phần tử hữu hạn. Chương 4 chứng minh rằng chúng có nhiều hơn dữ kiện hai cấp đạo hàm, bên trong miền và tới tận một biên trơn, và cho thấy một góc gây ra điều gì.

Phần III, Chương 5 đến 8, nói về các phương trình có hệ số tốt. Chương 5 có các nguyên lý cực đại và phương pháp mặt phẳng di động. Chương 6 chứng minh các ước lượng Schauder trong các không gian Hölder, và Chương 7 chứng minh các ước lượng Calderón-Zygmund trong $L^p$. Chương 8 dùng tất cả những điều này cho các bài toán trị riêng, kể cả các bài toán phi tuyến.

Phần IV, Chương 9 và 10, bỏ mọi điều kiện về các hệ số, chỉ giữ lại các cận của chúng. Chương 9 chứng minh cột mốc cho các phương trình dạng divergence, và trả lời một câu hỏi mà Hilbert nêu ra năm 1900. Chương 10 chứng minh định lý Krylov-Safonov, làm điều tương tự cho dạng không divergence. Phần V, Chương 11 và 12, đi tiếp tới các phương trình phi tuyến và các hệ. Chương 11 giải phương trình mặt cực tiểu trên một miền lồi bằng phương pháp Leray-Schauder. Chương 12 dùng ví dụ của De Giorgi để cho thấy cột mốc sai với các hệ, và chứng minh rằng một nghiệm vẫn chính quy ngoài một tập nhỏ.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các chứng minh của nó dùng đến, và chương trình của @fig:n11-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: Mục 1.1 đến 1.6, 2.1 đến 2.6, 3.1, 3.2 và 4.3. Lấy hai phát biểu cùng với chứng minh của chúng từ các mục về sau: @prop:ewk-dual trong Mục 3.3 và @lem:emx-volume trong Mục 5.4. Sau đó đọc Mục 9.1 đến 9.3.
- Lộ trình tới N17 Phép tính biến phân: Chương 1 đến 6, Mục 7.1 đến 7.3, 7.7 và 7.8, và Chương 9, 11 và 12.
- Lộ trình tới N22 Phương trình tiến hóa: Chương 1 đến 5, và Mục 6.1 đến 6.7, 7.1 đến 7.6 và 8.1 đến 8.4.
- Lộ trình tới C10 Phương trình đạo hàm riêng số: Chương 1 đến 4, và Mục 5.1 đến 5.5, 5.8 và 5.9.
- Lộ trình tới C18 Cơ học môi trường liên tục và trường cũng là lộ trình tới G15 Hình học phức. Đọc Chương 1 đến 6, và Mục 7.1 đến 7.3, 7.7, 8.1 đến 8.6 và 9.1 đến 9.6. Sau đó đọc Chương 11 và Mục 12.1 đến 12.3.
- Một khóa học một học kỳ: Chương 1 đến 3, và Mục 4.1 đến 4.6, 5.1 đến 5.5, 6.1 đến 6.7 và 9.1 đến 9.3. Phần còn lại của Chương 9 có thể dùng làm một đề tài.
