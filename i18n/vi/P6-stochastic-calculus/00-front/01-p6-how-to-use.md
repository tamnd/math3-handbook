---
title: Cách dùng cuốn sách này
source: content/P6-stochastic-calculus/00-front/01-p6-how-to-use.md
source_hash: "94487000"
translator: agent
reviewed_by: ""
---

Chia đoạn $[0, 1]$ thành $n$ đoạn con bằng nhau và đi theo một quỹ đạo Brown $B$ trên các đoạn con đó. Cộng các tích $B(s)\,(B(t_{k+1}) - B(t_k))$, trong đó $s$ là một điểm của đoạn con $[t_k, t_{k+1}]$. Nếu thay $B$ bằng một hàm trơn, cách chọn $s$ sẽ không quan trọng, và các tổng sẽ dần tới $\frac12 B(1)^2$. Với quỹ đạo Brown thì cách chọn lại quan trọng. Với $s$ ở đầu bên trái, các tổng dần tới $\frac12 (B(1)^2 - 1)$, với $s$ ở chính giữa, tới $\frac12 B(1)^2$, và với $s$ ở đầu bên phải, tới $\frac12 (B(1)^2 + 1)$. Ba quy tắc cho ba đáp án. Đáp án nào là tích phân?

Lý do nằm trong P3 và P4. Tổng bình phương các số gia của một quỹ đạo Brown trên $[0, t]$ dần tới $t$, chứ không tới 0 như với một hàm trơn. Vì thế một số hạng bậc hai trong công thức Taylor vẫn còn lại ở giới hạn. Itô chọn đầu bên trái, vì khi đó các tổng là martingale, và ông dựng một tích phân cùng một phép tính vi tích phân từ cách chọn ấy. Quy tắc dây chuyền của N1 thay đổi: với $f$ có hai đạo hàm liên tục,
$$ f(B_t) = f(B_0) + \int_0^t f'(B_s)\, dB_s + \frac12 \int_0^t f''(B_s)\, ds . $$
Số hạng cuối là mới. Với công thức này, bạn sẽ giải các phương trình có nhiễu, đổi xác suất để một độ trôi biến mất, định giá một quyền chọn, và điều khiển một quá trình.

Cột mốc của cuốn sách là công thức Feynman-Kac. Cho $X$ là nghiệm của một phương trình vi phân ngẫu nhiên với các hệ số Lipschitz, có toán tử sinh $\mathcal{L}$, cho $V$ là một hàm liên tục bị chặn dưới, và cho $f$ liên tục với độ tăng đa thức. Khi đó mọi nghiệm $u$ thuộc $C^{1,2}$, có độ tăng đa thức, của phương trình $\partial_t u = \mathcal{L}u - Vu$ với $u(0, x) = f(x)$ đều cho bởi
$$ u(t, x) = \mathbb{E}_x\left[ \exp\left( -\int_0^t V(X_s)\, ds \right) f(X_t) \right] . $$
Một phương trình đạo hàm riêng được giải bằng một trung bình trên các quỹ đạo, và một trung bình trên các quỹ đạo được tính bằng một phương trình đạo hàm riêng. Kac đã dùng công thức này để tìm phân phối của thời gian mà một quỹ đạo Brown ở phía trên 0: tỉ lệ thời gian trong $[0, 1]$ mà quỹ đạo ở phía trên 0 không vượt quá $0.1$ với xác suất $0.2048$. Đường đi tới cột mốc được vẽ trong @fig:p6-chapter-graph.

::: figure fig:p6-chapter-graph {fig=p6-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 1, 2, 3, 5 và 12, được tô nền, dẫn tới cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường mũi tên đến nó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng. Chẳng hạn, chứng minh của cột mốc cần hai mục của Chương 5 và không cần gì từ các Chương 4 và 6. Hình chỉ vẽ những mũi tên không suy ra được từ một đường mũi tên khác.
:::

## Vì sao nên đọc

Nhiễu có mặt trong phần lớn các mô hình của những thứ thay đổi theo thời gian. Chẳng hạn, đó là giá của một cổ phiếu, vị trí của một hạt trong chất lỏng, quy mô của một quần thể, sai số của một bộ lọc và trạng thái của một cỗ máy đang được điều khiển. Một mô hình loại này là một phương trình vi phân có một chuyển động Brown trong đó. Nghiệm của nó không có đạo hàm, nên phép tính vi tích phân của N1 không áp dụng được cho nó. Cuốn sách này đưa ra một phép tính vi tích phân áp dụng được, và chứng minh khi nào một phương trình như vậy có nghiệm và nghiệm ấy diễn biến ra sao.

Cũng phép tính vi tích phân ấy nối xác suất với phương trình đạo hàm riêng. Một trung bình trên các quỹ đạo của một quá trình khuếch tán là nghiệm của một phương trình parabolic. Giá của một quyền chọn là nghiệm của phương trình Black-Scholes, và giá trị của một bài toán điều khiển là nghiệm của phương trình Hamilton-Jacobi-Bellman. Một chương trình có thể tính một trung bình như vậy bằng mô phỏng khi không biết công thức nào, và phương trình có thể cho chương trình biết cần tính gì.

Khi đọc xong cuốn sách, bạn có thể:

- tính biến phân bậc hai và biến phân bậc hai chéo (covariation) của các semimartingale liên tục, và nói khi nào một martingale địa phương là một martingale;
- dựng tích phân Itô của một quá trình đo được lũy tiến (progressive) theo một semimartingale liên tục, và khi lấy tích phân theo một chuyển động Brown thì tính trung bình và phương sai của nó bằng phép đẳng cự;
- áp dụng công thức Itô nhiều biến, và giải các phương trình của chuyển động Brown hình học, quá trình Ornstein-Uhlenbeck và các quá trình Bessel;
- nhận ra một chuyển động Brown bằng đặc trưng Lévy, viết một martingale địa phương liên tục thành một chuyển động Brown chạy theo một đồng hồ mới, và chặn giá trị lớn nhất của nó bằng các bất đẳng thức Burkholder-Davis-Gundy;
- chứng minh rằng một phương trình vi phân ngẫu nhiên với các hệ số Lipschitz có đúng một nghiệm mạnh, và mô phỏng nó bằng lược đồ Euler-Maruyama với sai số cấp $\frac12$;
- phân biệt nghiệm mạnh với nghiệm yếu, giải một bài toán martingale, và dùng định lý Yamada-Watanabe;
- đổi độ đo xác suất bằng định lý Girsanov, với các tiêu chuẩn Novikov và Kazamaki;
- viết một phiếm hàm bình phương khả tích của một quỹ đạo Brown thành một tích phân ngẫu nhiên, với hàm dưới dấu tích phân cho bởi công thức Clark-Ocone;
- tính thời gian địa phương của chuyển động Brown, và dùng công thức Tanaka và công thức thời gian lưu trú (occupation times formula);
- suy ra phương trình Hamilton-Jacobi-Bellman cho một bài toán điều khiển, giải bài toán Merton và bài toán của bộ điều chỉnh tuyến tính bậc hai, và chứng minh một định lý kiểm chứng (verification theorem);
- định giá và phòng hộ một quyền chọn kiểu châu Âu trong mô hình Black-Scholes, và tính các hệ số Hy Lạp (Greeks) và độ biến động ngụ ý của nó;
- chứng minh công thức Feynman-Kac, và giải một phương trình parabolic và một bài toán Dirichlet bằng một trung bình trên các quỹ đạo;
- nói những định lý nào trong số này đã được Mathlib, thư viện của chương trình kiểm tra chứng minh Lean, kiểm tra, và tính đến ngày nào.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất của một chương trình sau đại học đã học xong P4 Quá trình ngẫu nhiên và N7 Giải tích hàm. Nó cũng dành cho người lớn tự học. Năm cuốn về sau dùng nó. Ba cuốn trong số đó là quyển dự kiến P11 Phương trình đạo hàm riêng ngẫu nhiên, quyển dự kiến P12 Tiến hóa Schramm-Loewner và hấp dẫn lượng tử Liouville và quyển dự kiến C22 Toán tài chính. Hai cuốn còn lại là quyển dự kiến C36 Toán học của tiến hóa và quyển dự kiến N35 Trò chơi trường trung bình.

Bạn không cần N4 Phương trình vi phân thường, N9 Phương trình đạo hàm riêng hay kiến thức nào về tài chính: các kết quả về phương trình mà các chứng minh dùng đều được chứng minh trong cuốn sách này. Bạn cần các phần sau đây của các cuốn sách trước.

- Từ P4: các Chương 1, 5 và 9 đến 13, như lộ trình đọc hướng tới P6 của nó ghi. Được dùng nhiều nhất là các quá trình Gauss, cách dựng chuyển động Brown và các quỹ đạo của nó, martingale trong thời gian liên tục với phép dừng tùy chọn và các bất đẳng thức Doob, tính Markov mạnh và nguyên lý phản xạ. Công thức Dynkin trong Mục 12.7 của P4 là ví dụ đầu tiên về một toán tử sinh.
- Từ P3: các Chương 2, 5, 6 và 9 đến 13. Được dùng nhiều nhất là phép đổi độ đo bằng một mật độ, kỳ vọng có điều kiện, martingale trong thời gian rời rạc và sự hội tụ của chúng, hàm đặc trưng, sự hội tụ yếu và chuyển động Brown.
- Từ N7: các Chương 1, 2, 5, 6 và 7, chủ yếu là Chương 2 về không gian Hilbert, với định lý hình chiếu và định lý Riesz-Fréchet. Các chương khác cho phép làm đầy một không gian định chuẩn, nguyên lý bị chặn đều, đối ngẫu của $L^p$ và định lý Banach-Alaoglu.
- Từ N6: định lý π-λ, tích phân, các định lý hội tụ, các không gian $L^p$, định lý Fubini và định lý Radon-Nikodym.
- Từ N3: Chương 12 về các hàm có biến phân bị chặn và tích phân Riemann-Stieltjes, và Chương 14 về định lý Weierstrass cùng các nhân của nó.

Bao đóng các kiến thức cần có của cuốn sách này còn chứa P1, N1, N2, A1, A2, D1, G1, F1 và F3, cùng các cuốn sách phổ thông. Hãy làm bài kiểm tra @sec:p6-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án ghi tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi về các con số mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ giải sẵn với số cụ thể. Một chứng minh dài bắt đầu bằng kế hoạch của nó, viết bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương có các chương trình bằng ngôn ngữ Go, và mọi chương trừ các Chương 2 và 10 viết các thuật toán của mình ra từng bước. Ví dụ là lược đồ Euler-Maruyama, phép lấy mẫu với các trọng số Girsanov, giá và các hệ số Hy Lạp của một quyền chọn, và công thức Feynman-Kac bằng mô phỏng. Các chương trình nằm trong thư mục `examples/P6` của mã nguồn cuốn sách, với các phép thử kiểm tra các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó, tại commit fc4f59e ngày 2026-11-16, có chuyển động Brown trên đường thẳng, các quá trình Gauss, các thời điểm dừng, martingale trong thời gian rời rạc và sự hội tụ của chúng, và các dãy địa phương hóa (localizing sequence). Trong commit đó chúng tôi không tìm thấy tích phân ngẫu nhiên, biến phân bậc hai của một quá trình hay công thức Itô, nên phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh trong Mathlib. Bên ngoài Mathlib, có các dự án Lean kiểm tra chuyển động Brown [@degenneledvinkamarionpfaffelhuber2025] và một số phần của giải tích Itô, trong đó có tích phân Itô theo chuyển động Brown và công thức Itô cho các hàm có đạo hàm bị chặn [@coelho2026]; vào ngày 2026-12-24 cả hai đều là bản thảo chưa được bình duyệt. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Ba định lý trong số đó là định lý Stroock-Varadhan về bài toán martingale, nguyên lý quy hoạch động và nguyên lý so sánh cho nghiệm nhớt. Hai định lý nữa là định lý Hille-Yosida và định lý Delbaen-Schachermayer. Với từng định lý đó, văn bản nói rằng nó được phát biểu không kèm chứng minh, và ghi tên nguồn của nó. Không kết quả nào có chứng minh đầy đủ lại dựa trên một định lý như vậy. Có vài kết quả dựa trên một định lý như thế, chẳng hạn cách suy ra phương trình Hamilton-Jacobi-Bellman trong Mục 10.3. Mỗi kết quả này nêu tên định lý được phát biểu ngay ở những từ đầu tiên.

Các Chương 5, 7, 10, 11 và 12 kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chỗ chương gặp C1 Giải tích số, P2 Thống kê, N9 Phương trình đạo hàm riêng, C4 Tối ưu hóa và N12 Lý thuyết phổ. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Các chứng minh là nội dung chính của cuốn sách này, và nhiều chứng minh có cùng một khuôn mẫu. Một quá trình được viết thành một martingale cộng với một quá trình có biến phân hữu hạn. Phần martingale có trung bình 0, hoặc được kiểm soát bởi biến phân bậc hai của nó, và phần còn lại được tính ra. Công thức Itô là công cụ tìm hai phần đó. Trước khi đọc một chứng minh dài, hãy hỏi quá trình nào là martingale, và vì sao nó là một martingale chứ không chỉ là một martingale địa phương.

Câu hỏi cuối này trở lại trong mọi chương. Một martingale địa phương xuất phát từ 0 có trung bình 0 dọc theo một dãy địa phương hóa gồm các thời điểm dừng. Để qua giới hạn, chứng minh cần một cận: một quá trình bị chặn, một cận cho biến phân bậc hai, hoặc tính khả tích đều. Một bước nói “lấy trung bình” mà không có một cận như vậy thường là sai, và Mục 7.4 đưa ra một martingale địa phương dương có trung bình giảm.

Hãy kiểm tra mỗi công thức trên một trường hợp đơn giản. Lấy $f(x) = x^2$ trong công thức Itô, hoặc một độ trôi hằng trong định lý Girsanov, hoặc một thế hằng trong công thức Feynman-Kac. Rồi so sánh với những gì P3 và P4 cho. Hãy chạy các chương trình trong `examples/P6`: một công thức lệch với một mô phỏng quá ba lần sai số chuẩn thì có lẽ có lỗi trong đó.

Năm quá trình trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Chính chuyển động Brown $B$.
- Chuyển động Brown hình học $S_t = S_0 \exp(\sigma B_t + (\mu - \frac12 \sigma^2)t)$, giá của một cổ phiếu.
- Quá trình Ornstein-Uhlenbeck, $dX_t = -X_t\, dt + dB_t$, luôn bị kéo về 0.
- Các quá trình Bessel $\lvert B \rvert$ với một chuyển động Brown $B$ trong $\mathbb{R}^d$.
- Nghiệm của phương trình Tanaka $dX_t = \operatorname{sgn}(X_t)\, dB_t$, tồn tại theo một nghĩa và không tồn tại theo một nghĩa khác.

## Ký hiệu

Một bộ lọc $(\mathcal{F}_t)$ được cố định trong mỗi chương, và nó thỏa mãn các điều kiện thông thường của P4, Mục 12.2. Mọi quá trình đều thích nghi với nó, và một quá trình liên tục có các quỹ đạo liên tục. Các khẳng định về quá trình đúng hầu chắc chắn, hoặc đúng nếu ta đồng nhất các quá trình không phân biệt được với nhau, và mỗi mục nói rõ theo nghĩa nào.

Chữ $B$ chỉ một chuyển động Brown, và $W$ chỉ chuyển động Brown thứ hai khi cần đến hai. Một martingale địa phương liên tục được ký hiệu là $M$ hoặc $N$, một quá trình thích nghi liên tục có biến phân hữu hạn là $A$, và một semimartingale liên tục là $X = X_0 + M + A$. Biến phân bậc hai là $\langle M \rangle_t$ và biến phân bậc hai chéo là $\langle M, N \rangle_t$. P3 viết $[B]_t$ cho giới hạn của các tổng bình phương, và với một martingale địa phương liên tục thì hai đại lượng trùng nhau. Tích phân Itô là $(H \cdot X)_t = \int_0^t H_s \, dX_s$, và $X \circ dY$ là tích phân Stratonovich. Không gian các martingale liên tục bị chặn trong $L^2$ là $\mathbb{H}^2$, và hàm mũ ngẫu nhiên của $X$ là $\mathcal{E}(X)$.

Một phương trình $dX_t = b(X_t)\, dt + \sigma(X_t)\, dB_t$ có độ trôi $b$, hệ số khuếch tán $\sigma$ và ma trận khuếch tán $a = \sigma\sigma^\top$. Trong các Chương 5, 6, 10 và 12, chữ $\sigma$ là hệ số này, và các thời điểm dừng là $\tau$ và $\rho$. Toán tử sinh là $\mathcal{L}$, nửa nhóm chuyển tiếp là $P_t$, còn $\mathbb{P}_x$ và $\mathbb{E}_x$ là phân phối và trung bình khi xuất phát tại $x$. Một độ đo xác suất thứ hai là $\mathbb{Q}$. Thời gian địa phương tại $a$ là $L^a_t$, và $\operatorname{sgn}(x)$ bằng $-1$ với $x \le 0$ và bằng $1$ với $x > 0$. Một hàm thuộc $C^{1,2}$ có một đạo hàm liên tục theo $t$ và hai đạo hàm liên tục theo $x$. Hàm phân phối chuẩn tắc là $\Phi$ và mật độ của nó là $\varphi$, như trong P3.

Trong Chương 11, $S_t$ là giá của một cổ phiếu, $r$ là lãi suất, $\mu$ là tỉ suất sinh lợi và $\sigma$ là độ biến động. Ở đó $\Delta$, $\Gamma$, $\nu$ và $\Theta$ là các hệ số Hy Lạp, và $\Delta$ không bao giờ là toán tử Laplace. Một tham chiếu như “P4, Mục 12.6” chỉ đến một mục của P4.

## Bốn phần

Phần I, các Chương 1 đến 4, nói về phép lấy tích phân ngẫu nhiên. Chương 1 tìm biến phân bậc hai của một martingale địa phương liên tục và định nghĩa các semimartingale liên tục. Chương 2 dựng tích phân Itô, trước hết trên $\mathbb{H}^2$ bằng một phép đẳng cự, rồi cho các semimartingale bằng phép địa phương hóa. Chương 3 chứng minh công thức Itô và những ứng dụng đầu tiên của nó: quy tắc tích, phương trình truyền nhiệt, hàm mũ ngẫu nhiên và các quá trình Bessel. Chương 4 chứng minh đặc trưng Lévy của chuyển động Brown, viết một martingale địa phương liên tục thành một chuyển động Brown với một đồng hồ mới, và chứng minh các bất đẳng thức Burkholder-Davis-Gundy.

Phần II, các Chương 5 và 6, nói về phương trình vi phân ngẫu nhiên. Chương 5 chứng minh rằng một phương trình với các hệ số Lipschitz có đúng một nghiệm mạnh, nghiệm này là một quá trình Markov và phụ thuộc liên tục vào điểm xuất phát, và chỉ ra cách mô phỏng nó. Chương 6 bàn về nghiệm yếu, bài toán martingale và định lý Yamada-Watanabe, với phương trình Tanaka làm ví dụ mà ở đó hai loại nghiệm khác nhau.

Phần III, các Chương 7 đến 9, nói về phép đổi độ đo và cấu trúc. Chương 7 chứng minh định lý Girsanov, định lý loại bỏ một độ trôi bằng cách đổi xác suất. Chương 8 chứng minh rằng mọi phiếm hàm bình phương khả tích của một quỹ đạo Brown là một tích phân ngẫu nhiên, và viết nó thành một tổng các tích phân bội. Chương 9 đo thời gian mà một quỹ đạo ở gần một điểm, bằng thời gian địa phương và công thức Tanaka.

Phần IV, các Chương 10 đến 12, nói về điều khiển, tài chính và cột mốc. Chương 10 điều khiển một quá trình khuếch tán và tìm điều khiển tốt nhất bằng phương trình Hamilton-Jacobi-Bellman. Chương 11 định giá và phòng hộ các quyền chọn trong mô hình Black-Scholes. Chương 12 có các toán tử sinh của các quá trình khuếch tán, phương trình lùi và phương trình tiến Kolmogorov, và công thức Feynman-Kac.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng, và chương trình của @fig:p6-chapter-graph kiểm tra điều này theo từng mục. Một số mục cũng phát biểu một kết quả từ ngoài lộ trình, hoặc nêu tên một kết quả để so sánh. Ở đó chỉ cần phát biểu là đủ. Trang “Đi tiếp từ đây” còn nêu các mục nằm ngoài những lộ trình này, và các quyển dự kiến không có lộ trình ở đây, chẳng hạn C36; hãy đọc các mục đó sau khi đi hết lộ trình.

- Cột mốc: các Mục 1.2 đến 1.7, 2.2 đến 2.5, 3.2 đến 3.4, 5.2, 5.3 và 12.2 đến 12.4.
- Một khóa học một học kỳ: các Chương 1, 2 và 3, và các Mục 4.1 đến 4.5 và 5.1 đến 5.6. Sau đó là các Mục 7.1 đến 7.4, 8.1 đến 8.3 và 12.1 đến 12.4.
- Lộ trình tới quyển dự kiến C22 Toán tài chính: các Mục 1.1 đến 1.7, các Chương 2 và 3, và các Mục 4.1, 4.2, 4.5 và 5.1 đến 5.6. Sau đó là các Mục 7.1 đến 7.4, 7.7, 8.1 đến 8.3 và 10.1 đến 10.7, và Chương 11.
- Quá trình khuếch tán và phương trình, cho quyển dự kiến P11 Phương trình đạo hàm riêng ngẫu nhiên và cho bạn đọc của N9: các Mục 1.2 đến 1.7 và 2.2 đến 2.6, và Chương 3. Sau đó là các Mục 4.2, 4.5 và 5.1 đến 5.9, và các Chương 6 và 12.
- Lộ trình tới quyển dự kiến P12 Tiến hóa Schramm-Loewner và hấp dẫn lượng tử Liouville: các Mục 1.2 đến 1.7, 2.2 đến 2.5 và 3.2 đến 3.6. Sau đó là các Mục 4.1 đến 4.5, 5.2, 6.1 đến 6.3 và 6.8, và Chương 9.
- Lộ trình tới quyển dự kiến N35 Trò chơi trường trung bình: các Mục 1.2 đến 1.7, 2.2 đến 2.6 và 3.2 đến 3.5. Sau đó là các Mục 4.5, 5.1 đến 5.4 và 5.6, Chương 10, và các Mục 12.2 đến 12.4.
