---
title: "Cách dùng cuốn sách này"
source: content/C6-signal-processing/00-front/01-c6-how-to-use.md
source_hash: "6ee7e194"
translator: agent
reviewed_by: ""
---

Một chiếc máy ghi âm của một âm thuần 8000 lần mỗi giây và lưu các con số. Âm đó có tần số 7000 Hz. Phát lại các con số, bạn nghe thấy một âm 1000 Hz. Không có gì hỏng cả: các giá trị của $\cos(2\pi \cdot 7000\, t)$ và $\cos(2\pi \cdot 1000\, t)$ trùng nhau tại mọi thời điểm $t = n/8000$. Vậy hai âm cho cùng một danh sách số, và sau đó không chương trình nào phân biệt được chúng. Một chiếc máy phải làm gì trước khi lấy mẫu để danh sách vẫn giữ được âm thanh? Và khi đã có danh sách, làm sao ta làm sạch nó, rút ngắn nó, hoặc tìm một âm ẩn trong nhiễu? N8 đã chứng minh các định lý về biến đổi Fourier trả lời câu hỏi thứ nhất. Cuốn sách này biến các định lý như vậy thành những bộ lọc, chương trình và cận sai số cho âm thanh và hình ảnh. @fig:c6-chapter-graph cho thấy mười chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:c6-chapter-graph {fig=c6-front-chapter-graph width=0.95}
Mười chương của cuốn sách này trong bốn phần, với tên rút gọn. Các hộp của mỗi phần có cùng một màu. Một mũi tên liền nét từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên liền nét đến nó. Một mũi tên đứt nét nói rằng chỉ một số mục cần dùng đến chương kia, hoặc chỉ một số mục được dùng, và dòng chữ bên cạnh nêu tên các mục đó. Chẳng hạn, “5.6 trong 7.7” nói rằng Mục 7.7 dùng Mục 5.6. Hai chỗ dùng không được vẽ: các Chương 9 và 10 dùng Mục 1.1, và Mục 9.3 dùng Mục 1.7.
:::

## Vì sao nên đọc

Một cuộc gọi, một bức ảnh và một ảnh chụp y khoa đều đến với ta dưới dạng những danh sách số. Giữa micrô và tai người nghe, các chương trình loại bỏ nhiễu, đổi tốc độ lấy mẫu và làm cho các danh sách ngắn hơn. Các phương pháp trông khác nhau, nhưng một vài ý tưởng nâng đỡ tất cả. Ý tưởng thứ nhất là một hệ tuyến tính đối xử như nhau với mọi thời điểm thì, trừ vài ngoại lệ, là một tích chập, và biến đổi Fourier biến một tích chập thành một tích. Ý tưởng thứ hai là việc lấy mẫu gập phổ lại, nên một tín hiệu có mọi tần số nằm dưới một nửa tốc độ lấy mẫu có thể được khôi phục từ các mẫu của nó. Ý tưởng thứ ba là hầu hết âm thanh và hình ảnh chỉ cần ít số lớn khi ta mô tả chúng bằng những vectơ thích hợp.

Cuốn sách đi theo các ý tưởng này lần lượt. Phần I nghiên cứu các hệ, các mẫu và biến đổi Fourier nhanh. Phần II thiết kế các bộ lọc. Phần III hỏi làm sao mô tả một tín hiệu theo thời gian và theo tần số cùng lúc, dựng các sóng con, và làm việc với hình ảnh. Phần IV nghiên cứu các tín hiệu có ít số khác không. Cột mốc của cuốn sách là một định lý về lấy mẫu nén, một chủ đề bắt đầu từ các bài báo của Candès, Romberg và Tao và của Donoho năm 2006. Nó nói rằng một vectơ có ít thành phần khác không có thể được khôi phục chính xác từ ít phép đo thích hợp, bằng cách cực tiểu hóa tổng các giá trị tuyệt đối. Chương 10 chứng minh một định lý ra đời sau đó thuộc loại này bằng một chứng minh ngắn, và chỉ ra rằng các ma trận ngẫu nhiên có đủ nhiều hàng thỏa điều kiện của nó với xác suất cao.

Khi học xong cuốn sách, bạn có thể:

- tìm đáp ứng xung của một hệ tuyến tính bất biến theo thời gian, chứng minh khi nào nó xác định hệ, và từ nó quyết định hệ có ổn định không;
- giải thích việc lấy mẫu làm gì với một phổ, chọn một tốc độ, và chặn các sai số của một phép giữ mẫu, một bộ lượng tử hóa và một bộ chuyển đổi một bit;
- đọc một phổ tính bằng máy, chọn một cửa sổ, và dùng biến đổi Fourier nhanh cho mọi độ dài, cho các tích chập dài và cho các hệ Toeplitz;
- thiết kế một bộ lọc bằng một cửa sổ, bằng bình phương tối thiểu hoặc với sai số lớn nhất nhỏ nhất, và tính bộ lọc tuyến tính tốt nhất chống nhiễu;
- chuyển qua lại giữa một phương trình sai phân, các cực điểm và không điểm của nó và đáp ứng tần số của nó, kiểm tra tính ổn định mà không tìm nghiệm, và phân tích một phổ công suất thành thừa số;
- tính và nghịch đảo một biến đổi Fourier thời gian ngắn, làm việc với các khung, và chứng minh rằng không cơ sở trực chuẩn kiểu Gabor nào định vị tốt cả theo thời gian lẫn theo tần số;
- dựng một cơ sở sóng con trực chuẩn từ một bộ lọc, và tính toán với nó trong thời gian tuyến tính;
- chứng minh rằng $p$ mômen triệt tiêu cần một bộ lọc có $2p$ hệ số và một bộ lọc như vậy tồn tại với mỗi $p$ (Daubechies);
- làm mờ, làm nét, phục hồi và nén một bức ảnh, và dựng lại một bức ảnh từ các hình chiếu của nó;
- đo độ thưa của một tín hiệu, loại bỏ nhiễu bằng một ngưỡng, và chứng minh khi nào các phương pháp tham lam và phép cực tiểu hóa $\ell^1$ tìm ra cách biểu diễn thưa nhất;
- chứng minh rằng phép cực tiểu hóa $\ell^1$ khôi phục mọi vectơ thưa khi ma trận có tính đẳng cự hạn chế với một hằng số đủ nhỏ;
- chứng minh rằng các ma trận ngẫu nhiên có đủ nhiều hàng có tính chất này với xác suất cao.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong N8 Giải tích Fourier, C3 Đại số tuyến tính số, P1 Xác suất và C4 Tối ưu hóa. Bạn không cần đã học kỹ thuật điện hay xử lý ảnh. Nó cũng dành cho các kỹ sư muốn có các chứng minh đằng sau công cụ của mình, và cho người lớn tự học. Bạn có thể học cùng bạn bè hay một lớp, cùng nghe các bộ lọc và so sánh các bức ảnh.

Từ N8 bạn cần phần cốt lõi, tức các Chương 1, 2, 3, 5 và 6. Bạn cũng cần các Mục 4.1, 4.2, 4.5, 4.6, 7.1 đến 7.3 và 7.6, Chương 9, và các Mục 11.1, 11.2, 11.6 và 11.7. Các phần này có chuỗi Fourier và biến đổi Fourier, định lý Plancherel, định lý lấy mẫu và phép biến đổi trên các nhóm hữu hạn. Chương 6 bắt đầu từ các Mục 11.1, 11.2 và 11.7, và Mục 9.5 dùng Mục 11.6. Lộ trình đến C6 trong N8 không nêu các Mục 4.2 và 11.6, nên hãy đọc cả hai mục này.

Từ C3 bạn cần các Chương 1, 2, 4, 5, 12 và 13. Các chương này có số điều kiện, sai số làm tròn, bình phương tối thiểu, phân tích giá trị kỳ dị, gradient liên hợp và tiền điều kiện.

Từ P1 bạn cần các Chương 1 đến 7, 9 và 10. Các chương này có kỳ vọng, phương sai, phân phối chuẩn, tính độc lập, hàm sinh mômen và các cận đuôi dạng mũ. Các Chương 1 đến 4 và 8 dùng chúng cho nhiễu và các tín hiệu ngẫu nhiên, Chương 9 cho số lớn nhất trong nhiều số có nhiễu, và Chương 10 cho các ma trận ngẫu nhiên.

Từ C4 bạn cần các Chương 1 đến 7, 10 và 11. Các chương này có hàm lồi, quy hoạch tuyến tính, đối ngẫu và các phương pháp gần kề. Chương 4 dùng phương pháp gradient ngẫu nhiên, và các Chương 8 đến 10 dùng phần còn lại.

Bao đóng của cuốn sách này cũng chứa N1, N2, N3, N5, N6, N7, C1, A1, A2, D1, F1, F3, G1 và các cuốn sách phổ thông trừ S22. Từ N5 bạn cần định lý đồng nhất cho Chương 4, và chuỗi Laurent, thặng dư và định lý Rouché cho Chương 5. Từ N3 bạn cần điều kiện Hölder cho Chương 7. Từ N6 bạn cần các không gian $L^p$, định lý Fubini, bổ đề Fatou và định lý hội tụ bị trội, và từ N7 cần các không gian Hilbert, giới hạn Banach và đại số Wiener. Từ C1 bạn cần sai số làm tròn, phép nội suy, phép xấp xỉ tốt nhất bằng đa thức, biến đổi Fourier nhanh, bộ tiền điều kiện và phương trình sai phân tuyến tính. N4 Phương trình vi phân thường, C5 Phân tích dữ liệu và D12 Thuật toán không nằm trong bao đóng. Năm mục liên kết chỉ đến chúng: các Mục 1.9 và 5.9 đến N4, các Mục 8.9 và 9.10 đến D12, và Mục 10.9 đến C5. Bạn có thể bỏ qua các mục liên kết này. Hãy làm bài kiểm tra @sec:c6-are-you-ready trước. Hãy dành khoảng 45 phút cho bài kiểm tra. Mỗi đáp án nêu tên mục dạy kỹ năng đó. @sec:c6-recall liệt kê những gì cuốn sách nhắc lại từ các cuốn trước.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu, chẳng hạn vì sao một âm được ghi lại có thể nghe quá trầm. Chương xem một âm thanh, một bức ảnh hoặc một phép tính trước khi phát biểu một định lý.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh, và các ví dụ có lời giải. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó.
5. Chương trình. Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/C6` của mã nguồn cuốn sách, với các phép kiểm thử kiểm tra nó.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
8. Một bản tóm tắt.
9. Mười tám bài tập trên một thang bốn bậc, và hai mươi mốt bài trong Chương 10. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần một lựa chọn phương pháp hoặc hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải hoặc gợi ý.

Một vài định lý được phát biểu mà không có chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Định lý Landau về mật độ của các mẫu trong Chương 2, định lý Hudson về phân bố Wigner trong Chương 6 và kết quả về các hàng ngẫu nhiên của ma trận Fourier trong Chương 10 nằm trong số đó. Cuốn sách đánh dấu mỗi định lý như vậy và nói có thể tìm chứng minh của nó ở đâu.

Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Thư viện Mathlib của Lean có biến đổi Fourier rời rạc, chuỗi Fourier trong $L^2$, định lý Plancherel trên đường thẳng, công thức tổng Poisson và các độ đo Gauss. Chúng tôi đã tìm trong thư viện vào cuối năm 2026 và không thấy định lý lấy mẫu, sóng con hay tính đẳng cự hạn chế. Vì vậy các bài tập Lean của cuốn sách này làm việc với các tổng, các bất đẳng thức và phần đại số tuyến tính bên trong các chứng minh.

## Cách đọc

Hãy đọc với một cây bút chì, và với một chương trình vẽ được đồ thị. Khi một mục mô tả một bộ lọc, hãy tìm các hệ số của nó, tức các số của đáp ứng xung. Hãy tìm độ lợi của nó, tức thừa số nhân vào biên độ của một âm thuần, tại các tần số 0 và $\pi$, và việc nó làm với một bước nhảy. Khi mục phát biểu một cận, hãy so sánh cận đó với ví dụ đi sau. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại nó bằng lời của bạn.

Cuốn sách giữ bốn quy tắc.

- Cùng một nhóm ví dụ nhỏ đi suốt cuốn sách, và một chương có dùng ví dụ nào thì gặp ví dụ đó trước khi gặp một định lý. Có bốn tín hiệu: một âm thuần 440 Hz, một tín hiệu khối gồm tám số, một bản ghi có nhiễu và một vectơ có 8 thành phần khác không. Ví dụ thứ năm là một bộ lọc đệ quy. @sec:c6-recall mô tả từng ví dụ.
- Một âm thanh, một bức ảnh hoặc một phép tính đến trước mỗi định nghĩa. Sau mỗi phương pháp thiết kế là một bộ lọc cùng các sai số đo được của nó, và sau mỗi cận là một trường hợp mà bạn so sánh được cận với giá trị thật.
- Mọi con số in trong sách đều được một chương trình Go tính lại, nên bạn cũng có thể tính lại nó.
- Mỗi chương có 9 hoặc 10 hình, mỗi hình được một chương trình trong thư mục `figs/C6` vẽ ra. Một chương trình vẽ hình cho thấy một sự kiện tính được thì kiểm tra sự kiện đó, chẳng hạn một độ suy giảm, một năng lượng hay một số vectơ khôi phục được.

Bạn có thể kiểm tra một số con số của cuốn sách ngay bây giờ. Bộ lọc đệ quy $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$ giữ nguyên một hằng số, và nó nhân tín hiệu nhanh nhất $(-1)^n$ với $1/19 = 0.0526316$. Nếu ta giữ mỗi mẫu cho đến khi mẫu tiếp theo đến thì phổ được nhân với một thừa số. Tại một nửa tốc độ lấy mẫu, độ lớn của thừa số đó là $2/\pi$, tức mất 3.92 đêxiben. Tín hiệu khối $(3, 5, 4, 8, 13, 11, 7, 5)$ có các trung bình $(4, 6, 12, 6)$, rồi $(5, 9)$ và rồi $7$. Một vectơ có độ dài 256 có thể có 8 thành phần khác không ở $\binom{256}{8} = 409663695276000$ tập vị trí khác nhau, và trong một thí nghiệm, Chương 10 tìm ra tập đúng từ 64 con số.

Các bức ảnh của cuốn sách được tạo bằng công thức trong các chương trình của chính nó: hình tròn, thanh, cách tử và một hình mẫu gồm các hình elip, tức một bức ảnh thử đại diện cho một lát cắt của cơ thể. Vì vậy bạn có thể tạo lại từng bức ảnh. Mỗi chương trình cần sự ngẫu nhiên đều nhận một hạt giống, nên lần nào nó cũng in ra cùng các con số.

## Ký hiệu

Một tín hiệu theo thời gian rời rạc là $x[n]$ với $n \in \mathbb{Z}$ và dấu ngoặc vuông, và một tín hiệu theo thời gian liên tục là $f(t)$ hoặc $x(t)$. Xung đơn vị là $\delta$, với $\delta[0] = 1$ và $\delta[n] = 0$ với các $n$ khác. Phép dời là $(Sx)[n] = x[n-1]$. Không gian $\ell^p$ là $\ell^p(\mathbb{Z})$ trừ khi một chương nói khác, và chuẩn của nó là $\|x\|_p$. Số thành phần khác không của $x$ được viết là $\|x\|_0$, mặc dù nó không phải là một chuẩn. Tích chập của các dãy là $x * h$, và tích chập vòng là $\circledast$, như trong C1.

Biến đổi Fourier trên đường thẳng là biến đổi của N8, $\hat f(\xi) = \int f(t)\, e^{-2\pi i t \xi}\, dt$ với $f$ khả tích. Vậy $\xi$ tính bằng héc khi $t$ tính bằng giây. Biến đổi của một dãy là $\hat x(\omega) = \sum_n x[n]\, e^{-in\omega}$. Nó có chu kỳ $2\pi$, và $\omega$ tính bằng radian trên mẫu. Một tần số $\xi$ ở tốc độ lấy mẫu $F$ ứng với $\omega = 2\pi\xi/F$. Hàm $\operatorname{sinc}(u) = \sin(\pi u)/(\pi u)$, với giá trị 1 tại 0, là hàm của N8.

Biến đổi Fourier rời rạc của $N$ số là $X[k] = \sum_{n=0}^{N-1} x[n]\, e^{-2\pi i k n/N}$, không có thừa số, như trong Mathlib và trong hầu hết phần mềm. Dạng unita của A2 có thừa số $1/\sqrt N$, và cuốn sách nêu tên dạng đó mỗi lần dùng nó. Biến đổi z là $X(z) = \sum_n x[n]\, z^{-n}$, nên $\hat x(\omega) = X(e^{i\omega})$ ở nơi cả hai tổng hội tụ. Một bộ lọc bậc $M$ có $M + 1$ hệ số $h[0], \dots, h[M]$. Một độ lợi $g$ tính bằng đêxiben là $20 \log_{10} g$.

Trong Chương 7, bộ lọc thông thấp $h$ có tổng $\sqrt 2$, hàm tỉ lệ là $\varphi$ và sóng con là $\psi$, với $\psi_{j,k}(x) = 2^{j/2}\, \psi(2^j x - k)$. Vậy $j$ lớn là thang mịn. Trong các Chương 9 và 10, ma trận $A$ có $m$ hàng và $N$ cột, $k$ là số thành phần khác không, và $A_S$ gồm các cột của $A$ có chỉ số trong $S$. Lôgarit $\log_2$ được viết kèm cơ số, và $\log$ không kèm cơ số là lôgarit tự nhiên. Một tham chiếu như “N8, Định lý 7.21” chỉ đến một kết quả của N8.

## Bốn phần

Phần I, các Chương 1 đến 3, nói về các hệ và việc lấy mẫu. Chương 1 tìm các hệ giao hoán với phép dời, định nghĩa đáp ứng xung và đáp ứng tần số của chúng, và tìm một hình dạng đã biết trong nhiễu. Chương 2 lấy mẫu một tín hiệu, làm tròn các mẫu và dựng lại tín hiệu, với một cận cho mỗi sai số. Chương 3 nghiên cứu biến đổi Fourier rời rạc trong thực hành: các cửa sổ, các phương pháp nhanh cho mọi độ dài, các hệ Toeplitz, sai số làm tròn và các phổ có nhiễu.

Phần II, các Chương 4 và 5, nói về các bộ lọc. Chương 4 thiết kế các bộ lọc có hữu hạn hệ số bằng ba phương pháp, tìm bộ lọc tuyến tính tốt nhất chống nhiễu, và để một bộ lọc tự học. Chương 5 nghiên cứu các bộ lọc đệ quy qua các cực điểm và không điểm của biến đổi z, với một phép thử tính ổn định và phép phân tích thành thừa số của Fejér và Riesz.

Phần III, các Chương 6 đến 8, nói về thời gian, tần số và thang. Chương 6 cắt một âm thanh thành những đoạn ngắn, định nghĩa các khung, và chứng minh định lý Balian-Low. Chương 7 dựng các sóng con từ các bộ lọc và chứng minh định lý Daubechies. Chương 8 làm việc với hình ảnh: các cạnh, độ mờ, biến phân toàn phần, việc nén và việc dựng lại một bức ảnh từ các bóng của nó.

Phần IV, các Chương 9 và 10, nói về tính thưa. Chương 9 đo độ thưa, loại bỏ nhiễu bằng một ngưỡng, và chứng minh khi nào cách biểu diễn thưa nhất là duy nhất và khi nào hai phương pháp nhanh tìm ra nó. Chương 10 đi đến cột mốc, sự khôi phục chính xác các vectơ thưa từ ít phép đo.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Chương trình của @fig:c6-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi chương và mọi mục mà nó dùng.

- Phần cốt lõi, cho mọi người đọc: các Chương 1 đến 3.
- Lộ trình đến các bộ lọc: phần cốt lõi, rồi các Chương 4 và 5.
- Lộ trình đến hình ảnh: phần cốt lõi, rồi các Chương 4 và 8.
- Lộ trình đến sóng con: lộ trình đến các bộ lọc, rồi các Chương 6 và 7.
- Lộ trình đến cột mốc: Mục 1.1, các Mục 9.1, 9.4, 9.7 và 9.8, và Chương 10. Hãy bỏ qua phương pháp Prony trong Mục 10.7, vốn dùng các Mục 5.2 và 5.3, và hình mẫu trong Mục 10.8, vốn dùng các Mục 8.6 và 8.8.
- Một khóa học một học kỳ: các Chương 1 đến 4, các Mục 5.1 đến 5.6, Chương 6 không kể Mục 6.6, và các Mục 7.1 đến 7.7.
