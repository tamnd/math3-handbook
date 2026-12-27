---
title: Đi tiếp từ đây
source: content/P6-stochastic-calculus/99-back/02-p6-where-next.md
source_hash: "39b4b6d1"
translator: agent
reviewed_by: ""
---

Giờ đây bạn có thể lấy tích phân theo một chuyển động Brown và theo một semimartingale liên tục bất kỳ, và tính toán với công thức Itô. Bạn có thể giải một phương trình vi phân ngẫu nhiên, đổi độ đo để loại bỏ một độ trôi, định giá một quyền chọn bằng một martingale, và viết nghiệm của một phương trình parabolic thành một trung bình trên các quỹ đạo. Các kỹ năng này mở ra nhiều con đường.

## Quyển dự kiến P11 Phương trình đạo hàm riêng ngẫu nhiên

Trong cuốn sách này, phương trình được dẫn động bởi một chuyển động Brown theo thời gian. Quyển dự kiến P11 Phương trình đạo hàm riêng ngẫu nhiên dẫn động một phương trình bằng một nhiễu theo không gian và thời gian, như trong phương trình truyền nhiệt ngẫu nhiên $\partial_t u = \frac12 \Delta u + \xi$ với một nhiễu trắng $\xi$. Khi không gian có một chiều, nghiệm là một hàm liên tục, và các công cụ là tích phân của Chương 2 và các cận của Chương 4. Phương trình Kardar-Parisi-Zhang (1986) cho một bề mặt đang lớn lên có bình phương của đạo hàm, và bình phương này không có nghĩa với một nghiệm gồ ghề như vậy. Trong lý thuyết quỹ đạo thô, Lyons (1998) đã tìm ra một ý nghĩa cho các phương trình được dẫn động bởi một quỹ đạo không phải là semimartingale. Hairer giải phương trình Kardar-Parisi-Zhang bằng quỹ đạo thô (2013), rồi xây dựng lý thuyết các cấu trúc chính quy (2014), áp dụng được cho nhiều phương trình cùng loại. Tích phân Stratonovich của Mục 2.7 và các luồng của Mục 5.4 là những bước đầu tiên. Quyển dự kiến này cũng cần N11 Phương trình eliptic.

## Quyển dự kiến C22 Toán tài chính

Chương 11 định giá các quyền chọn trên một cổ phiếu trong một thị trường đầy đủ. Quyển dự kiến C22 Toán tài chính bàn về các thị trường có nhiều tài sản, các thị trường trong thời gian rời rạc, lãi suất và các quyền chọn kiểu Mỹ. Định lý đầu tiên của nó là định lý Delbaen-Schachermayer (1994), được phát biểu trong Mục 11.7. Định lý này nói rằng một thị trường với giá liên tục không có bữa trưa miễn phí với rủi ro triệt tiêu khi và chỉ khi nó có một độ đo tương đương mà dưới độ đo đó các giá đã chiết khấu là các martingale địa phương. Định lý Girsanov của Chương 7, phép biểu diễn của Chương 8 và bài toán dừng tối ưu của Mục 10.7 là các công cụ của nó. Nó cũng cần C4 Tối ưu hóa.

## Quyển dự kiến N35 Trò chơi trường trung bình

Chương 10 điều khiển một quá trình khuếch tán. Quyển dự kiến N35 Trò chơi trường trung bình điều khiển một số lớn người chơi, mỗi người phản ứng với phân phối của tất cả những người khác. Lasry và Lions (2007), cùng Huang, Malhamé và Caines (2006), nhận ra rằng ở giới hạn bài toán trở thành một cặp phương trình. Một phương trình là phương trình Hamilton-Jacobi-Bellman lùi theo thời gian cho một người chơi, và phương trình kia là phương trình Fokker-Planck tiến theo thời gian cho phân phối của tất cả. Định lý kiểm chứng của Mục 10.4 và phương trình tiến của Mục 12.7 là hai nửa đó. Quyển này cũng cần quyển dự kiến N21 Vận tải tối ưu.

## Quyển dự kiến P12 Tiến hóa Schramm-Loewner và hấp dẫn lượng tử Liouville

Schramm (2000) nhận ra rằng một đường cong ngẫu nhiên trong mặt phẳng có phân phối bất biến bảo giác và có tính Markov miền thì phải thuộc cùng một họ đường cong. Các đường cong này được dẫn động bởi phương trình Loewner với đầu vào $\sqrt{\kappa}\,B_t$. Quyển dự kiến P12 Tiến hóa Schramm-Loewner và hấp dẫn lượng tử Liouville chứng minh các tính chất của những đường cong này và chỉ ra rằng một số đường cong của vật lý thống kê hội tụ về chúng. Các chứng minh của nó dùng công thức Itô cho các quá trình phức, như trong Mục 4.4, các quá trình Bessel của Mục 3.6, các phép đổi thời gian của Mục 4.3 và thời gian địa phương của Chương 9. Quyển này cũng cần quyển dự kiến P10 Thấm và các mô hình lưới.

## Quyển dự kiến C36 Toán học của tiến hóa

Trong một quần thể gồm N gen thuộc hai loại, mô hình Wright-Fisher rút ngẫu nhiên mỗi thế hệ từ thế hệ trước. Khi tăng tốc thời gian lên N lần, tỉ lệ của một loại dần tới quá trình khuếch tán $dX_t = \sqrt{X_t(1 - X_t)}\, dB_t$, một phép xấp xỉ mà Fisher và Wright đã dùng và Feller đã làm cho chính xác vào năm 1951. Các giới hạn loại này được chứng minh bằng bài toán martingale của Chương 6, tuy cuốn sách này không chứng minh giới hạn vừa nêu. Hệ số $\sqrt{x(1 - x)}$ liên tục Hölder với số mũ $\frac12$, nên Mục 5.8 cho tính duy nhất theo quỹ đạo. Nếu một loại có một lợi thế nhỏ $s/N$ trong mỗi thế hệ, phương trình có thêm độ trôi $sX_t(1 - X_t)$, và xác suất để nó chiếm cả quần thể khi bắt đầu từ tỉ lệ $x$ là $u(x) = (1 - e^{-2sx})/(1 - e^{-2s})$, công thức của Kimura (1962). Hàm này là nghiệm của phương trình $\frac12 x(1 - x) u'' + s x(1 - x) u' = 0$ với $u(0) = 0$ và $u(1) = 1$, một bài toán thoát thuộc loại của Mục 12.6. Quyển dự kiến C36 Toán học của tiến hóa bắt đầu từ các quá trình khuếch tán này rồi đi tiếp tới phả hệ của các gen, quá trình hợp nhất Kingman, và sự tiến hóa trong không gian. Nó cũng cần quyển dự kiến C23 Toán sinh học.

## Quyển dự kiến C24 Lý thuyết điều khiển

Mục 10.5 giải bài toán của bộ điều chỉnh tuyến tính bậc hai có nhiễu, và bài toán tất định là trường hợp không có nhiễu. Quyển dự kiến C24 Lý thuyết điều khiển bàn về tính điều khiển được và tính quan sát được, sự ổn định hóa, bộ lọc Kalman và nguyên lý cực đại Pontryagin, cột mốc của nó. Chương về quy hoạch động của nó gặp lại các nghiệm nhớt của Mục 10.8. Nó cần N10 Hệ động lực, C4 Tối ưu hóa và P4 Quá trình ngẫu nhiên, và không cần cuốn sách này.

## Quyển dự kiến N22 Phương trình tiến hóa

Mục 12.7 phát biểu định lý Hille-Yosida (1948) và dùng nó cho nửa nhóm của một quá trình khuếch tán. Quyển dự kiến N22 Phương trình tiến hóa chứng minh định lý này trong chương đầu tiên, rồi đi tiếp tới các phương trình parabolic, hyperbolic và phân tán, và tới các nghiệm yếu Leray của phương trình Navier-Stokes. Nó cần N11 Phương trình eliptic và N13 Giải tích điều hòa, và không cần cuốn sách này.

## P8 Xác suất nhiều chiều

Mục 8.4 viết mỗi phiếm hàm bình phương khả tích của một quỹ đạo Brown thành một tổng các tích phân bội. P8 Xác suất nhiều chiều chứng minh sự tập trung độ đo Gauss, bất đẳng thức Sobolev lôgarit của Gross, và các cận cho đuôi của các dạng toàn phương, vốn là các phần tử của hỗn loạn Wiener bậc hai. Các quá trình Gauss của nó, với chỉ số chạy trên một tập bất kỳ, trả lời câu hỏi giá trị lớn nhất của một quá trình có thể lớn đến đâu. P8 không cần cuốn sách này.

## N9 Phương trình đạo hàm riêng

Công thức Feynman-Kac trong Chương 12 giải phương trình truyền nhiệt với một thế, và Mục 12.6 giải bài toán Dirichlet bằng các vị trí thoát. N9 Phương trình đạo hàm riêng xử lý các phương trình này bằng giải tích. Các Chương 3 và 4 của nó bàn về phương trình Laplace và các hàm Green, và Chương 5 của nó bàn về phương trình truyền nhiệt. Chương 9 của nó bàn về phương trình Hamilton-Jacobi với công thức Hopf-Lax. Hãy đọc hai cuốn sách song song, và so sánh mỗi công thức được chứng minh bằng quỹ đạo với chứng minh của nó bằng tích phân.

## Các sách khác

Sáu cuốn sách trình bày phần lớn nội dung của cuốn này, mỗi cuốn có thứ tự và phong cách riêng.

- I. Karatzas và S. E. Shreve, *Brownian Motion and Stochastic Calculus*, bao gồm các Chương 1 đến 7 và 9 của cuốn sách này, định lý biểu diễn của Chương 8, công thức Feynman-Kac và giá của các quyền chọn. Sách có chứng minh đầy đủ và nhiều bài tập, và có một chương dài về thời gian địa phương.
- D. Revuz và M. Yor, *Continuous Martingales and Brownian Motion*, đi xa hơn về thời gian địa phương, các định lý Ray-Knight và các chuyến đi, và bàn chi tiết về các quá trình Bessel.
- J.-F. Le Gall, *Brownian Motion, Martingales, and Stochastic Calculus*, là một giáo trình ngắn và cẩn thận. Sách bao gồm các Chương 1 đến 5, 7 và 9 của cuốn sách này, định lý biểu diễn của Chương 8 và các toán tử sinh của Chương 12.
- B. Øksendal, *Stochastic Differential Equations*, bắt đầu từ các ứng dụng và đi nhanh tới bài toán lọc, dừng tối ưu và điều khiển.
- W. H. Fleming và H. M. Soner, *Controlled Markov Processes and Viscosity Solutions*, đi tiếp Chương 10, với chứng minh của nguyên lý quy hoạch động và của nguyên lý so sánh mà cuốn sách này chỉ phát biểu.
- D. Nualart, *The Malliavin Calculus and Related Topics*, đi tiếp Chương 8 với đạo hàm trên không gian Wiener và cách dùng nó cho mật độ của các quá trình khuếch tán.

Hãy đọc lại các ghi chép của chính bạn với một câu hỏi trong đầu. Với mỗi chứng minh, quá trình nào là martingale, và cận nào làm cho nó là một martingale thật sự chứ không chỉ là một martingale địa phương? Một bạn đọc trả lời được câu này cho một chứng minh thì có thể tìm lại chứng minh đó.
