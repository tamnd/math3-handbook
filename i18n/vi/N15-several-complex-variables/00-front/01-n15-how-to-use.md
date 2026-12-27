---
title: "Cách dùng cuốn sách này"
source: content/N15-several-complex-variables/00-front/01-n15-how-to-use.md
source_hash: "9b6d0d27"
translator: agent
reviewed_by: ""
---

Hàm $\frac1z$ có một điểm xấu trên mặt phẳng. Bạn muốn có một hàm của hai biến phức với đúng một điểm xấu, tại gốc tọa độ của $\mathbb{C}^2$. Hãy thử $\frac{1}{zw}$. Hàm này xấu trên hai đường thẳng $z = 0$ và $w = 0$. Hãy thử $\frac{1}{z^2 + w^2}$. Hàm này xấu trên hai đường thẳng $w = iz$ và $w = -iz$. Hàm $\frac{1}{\lvert z \rvert^2 + \lvert w \rvert^2}$ chỉ có một điểm xấu, nhưng không chỉnh hình. Công thức nào cũng thất bại, và đây không phải là do thiếu ý tưởng. Năm 1906, Friedrich Hartogs chứng minh rằng không có hàm nào như vậy. Nếu $f$ chỉnh hình ở gần gốc tọa độ của $\mathbb{C}^2$, trừ tại chính gốc tọa độ, thì $f$ thác triển được tới gốc tọa độ.

Vậy miền có thể buộc một hàm phải xác định trên một tập lớn hơn tập mà ban đầu hàm được cho. Một hàm chỉnh hình trên vỏ cầu $1 < \lvert z \rvert^2 + \lvert w \rvert^2 < 4$ luôn thác triển được ra cả hình cầu bán kính 2. Một hàm trên hình cầu này thì không nhất thiết thác triển được xa hơn. Chẳng hạn, $\frac{1}{2 - z}$ không có thác triển nào qua điểm biên $(2, 0)$. Điều này dẫn tới câu hỏi chính của cuốn sách. Những miền nào của $\mathbb{C}^n$ có một hàm chỉnh hình không thể thác triển qua bất kỳ phần nào của biên?

Năm 1910, Eugenio Levi tìm ra một phép thử tại biên. Nếu biên trơn, hãy lấy một hàm $\rho$ âm ở bên trong và bằng 0 trên biên. Phép thử hỏi về dấu của một ma trận các đạo hàm cấp hai của $\rho$. Mỗi miền có một hàm như trong câu hỏi trên đều qua được phép thử. Phép thử này có đủ không? Để trả lời, bạn phải dựng một hàm chỉnh hình trên cả miền từ những điều chỉ biết về từng điểm biên. Đây là bài toán Levi. Oka giải bài toán này cho hai biến vào năm 1942, và trường hợp tổng quát được giải khoảng mười năm sau đó.

Cuốn sách này giải bài toán bằng một phương trình. Trước hết, hãy viết ra một hàm trơn $v$ có tính chất mong muốn. Hàm này không chỉnh hình, và dạng $f = \bar\partial v$ đo sai số của nó. Bây giờ hãy giải $\bar\partial u = f$ với $u$ nhỏ, rồi lấy $v - u$. Năm 1965, Lars Hörmander chứng minh một cận cho phương trình này theo các tích phân có trọng. Với một biến, cận này nói rằng có một nghiệm thỏa mãn
$$ \int \lvert u \rvert^2 e^{-\varphi} \le \int \frac{\lvert f \rvert^2}{\varphi_{z \bar z}} \, e^{-\varphi} , \qquad \varphi_{z \bar z} = \frac{\partial^2 \varphi}{\partial z \, \partial \bar z} > 0 . $$
Hãy thử cận này trên mặt phẳng với $f = 1$ và $\varphi = \lvert z \rvert^2$. Nghiệm $u = \bar z$ có $\int \lvert z \rvert^2 e^{-\lvert z \rvert^2} = \pi$, và vế phải cũng là $\int e^{-\lvert z \rvert^2} = \pi$. Vậy ở đây cận này là chặt. Bạn chọn trọng, và một trọng tốt buộc $u$ bằng 0 ở nơi bạn muốn.

Định lý Hörmander, cùng với lời giải của bài toán Levi, là cột mốc của cuốn sách. @fig:n15-chapter-graph cho thấy con đường tới đó và những gì theo sau.

::: figure fig:n15-chapter-graph {fig=n15-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 1 đến 6, được tô nền, dẫn đến cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ những mũi tên không thể thay bằng một đường đi khác theo các mũi tên. Thường thì chỉ cần vài mục của chương trước. Chẳng hạn, trong Chương 12, chỉ Mục 12.7 và 12.8 cần đến Chương 6 đến 9.
:::

## Vì sao nên đọc

Ở gần mỗi điểm, một đa tạp phức trông giống một mảnh của $\mathbb{C}^n$. Vì vậy các hàm của cuốn sách này là các hàm địa phương của hình học phức. Các bó của Phần III lúc đầu được nghiên cứu cho các hàm này, và hình học đại số đã tiếp nhận ngôn ngữ này.

Phương pháp này cũng có ích cho những câu hỏi khác. Cũng ước lượng ấy cho ta hằng số tốt nhất trong một định lý thác triển, và hằng số này chứng minh một giả thuyết năm 1972 về các miền phẳng. Ước lượng còn chỉ ra rằng những điểm xấu nhất của một trọng kỳ dị là các không điểm chung của những hàm chỉnh hình. Một bài tập suy ra từ định lý thác triển một kết quả về tích phân của các hàm lõm loga.

Cuốn sách cũng có một lời cảnh báo cho lý thuyết phương trình vi phân. Trên mặt cầu trong $\mathbb{C}^2$ có một phương trình tuyến tính cấp một với các hệ số trơn. Với một số vế phải trơn, phương trình này không có nghiệm ở gần một điểm cho trước. Chương 11 chứng minh điều này cho mặt cầu bỏ đi một điểm, trong các tọa độ đưa điểm này ra vô cực.

Khi học xong cuốn sách, bạn có thể:

- viết một hàm chỉnh hình trên một đa đĩa dưới dạng một tích phân trên một hình xuyến, và đọc chuỗi lũy thừa của hàm từ tích phân này;
- thác triển một hàm qua một lỗ compact, và nói vì sao hàm không có điểm kỳ dị cô lập;
- chứng minh rằng hình cầu và tích của hai đĩa không phải là cùng một miền, dù ta được phép đổi biến chỉnh hình;
- quyết định một miền có hay không một hàm dừng lại ở biên của miền, bằng các bao, bằng một hình vẽ lôgarit hoặc bằng các đạo hàm cấp hai;
- giải $\bar\partial u = f$ với một trọng, và chọn trọng cho hợp mục đích;
- giải bài toán Levi trong một trang từ định lý này;
- tính đa thức Weierstrass của một hàm ở gần một không điểm, và phân tích đa thức này thành nhân tử;
- mô tả các không điểm chung của một số hàm ở gần một điểm như một phủ rẽ nhánh của một đa đĩa, và chứng minh định lý Chow;
- chứng minh rằng ở gần mỗi điểm, có hữu hạn quan hệ sinh ra mọi quan hệ giữa các hàm chỉnh hình;
- dùng các định lý A và B của Cartan để thác triển, để chia và để dán trên một đa tạp Stein;
- tính một nhân Bergman, và nói nhân này tăng thế nào ở biên;
- thác triển một hàm từ một siêu phẳng với hằng số tốt nhất, rồi suy ra giả thuyết Suita và định lý Siu.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học, và cho người lớn tự học. Bạn đã biết giải tích phức một biến, không gian Hilbert và dạng vi phân. Bạn chưa từng thấy một hàm của hai biến phức có dáng điệu mới lạ.

Bạn cần những phần sau của các cuốn sách trước.

- Từ N5 Giải tích phức: Mục 1.6 về các đạo hàm $\frac{\partial}{\partial z}$ và $\frac{\partial}{\partial \bar z}$, Mục 3.5 về công thức Green, và Chương 4 về công thức Cauchy cùng các hệ quả. Bạn cũng cần Mục 5.1 và 5.3 về chuỗi Laurent và điểm kỳ dị, và Chương 7 về nguyên lý acgumen. Từ các chương sau, bạn cần Mục 8.1 đến 8.6 về hàm điều hòa, Mục 9.5 về bổ đề Schwarz và Mục 10.2 về định lý Montel. Một số chứng minh hoặc ví dụ riêng lẻ dùng Mục 10.4 về định lý ánh xạ Riemann, Mục 11.1 về tích vô hạn, Mục 12.2 về thác triển dọc theo đường và Mục 12.5 về tích phân beta.
- Từ N7 Giải tích hàm: Mục 2.3 đến 2.5 về phép chiếu, định lý Riesz và cơ sở trực chuẩn, và Mục 4.6 về tách các tập lồi. Bạn cũng cần Mục 5.5 về toán tử đóng, Mục 7.2, 7.3 và 7.5 về giới hạn yếu, và Mục 12.3 đến 12.7 về không gian Fréchet và phân bố.
- Từ G4 Đa tạp: Mục 2.3 về đạo hàm tại một điểm, Mục 3.4 về đa tạp con, và Mục 4.1 đến 4.4 về hàm cắt, phân hoạch đơn vị và định lý Sard. Bạn cũng cần Mục 8.4, 8.6 và 9.5 về dạng vi phân và định lý Stokes, và Mục 10.2 về công thức đồng luân. Về các dạng trên $\mathbb{R}^n$, hãy xem N2, Mục 16.3 đến 16.5.
- Từ A7 Đại số giao hoán: Mục 1.7 và 7.4 về số chiều, Mục 2.8 và 8.7 về vành địa phương, Mục 4.3 về iđêan nguyên tố tối tiểu và Mục 5.2 đến 5.4 về mở rộng nguyên. Bạn cũng cần Mục 9.6 về định lý số chiều, và Mục 11.2, 11.3 và 11.6 về vành địa phương chính quy.
- Từ A10 Đại số đồng điều: Mục 1.3 về bổ đề năm, Mục 2.7 về đối giới hạn lọc, và Mục 5.2 và 5.6 về Tor và phức Koszul. Bạn cũng cần Mục 4.4 đến 4.8 về giới hạn dẫn xuất và đối đồng điều của bó, và Mục 10.7 về các phủ mở. Các định nghĩa của bó và của thớ của bó nằm trong F6, Mục 12.3 đến 12.7.

Chỉ có Chương 7 đến 10 và Mục 12.7, 12.8 cần A7 và A10. Nếu bạn muốn học tới cột mốc, nhân Bergman hoặc định lý thác triển của Chương 12, bạn có thể bắt đầu mà không cần hai cuốn này.

Những cuốn sách mà cuốn này dựa vào, trực tiếp hay gián tiếp, còn có N2, N3 và N6, cùng một số cuốn về đại số và tôpô mà A7, A10 và G4 cần đến. Các tích phân là tích phân Lebesgue, và N6 có các định lý về giới hạn và về thứ tự lấy tích phân. Hãy làm bài kiểm tra @sec:n15-are-you-ready trước. Bài này mất khoảng 75 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ và một câu hỏi mà chương trả lời, cho hai biến nếu có thể.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Trong đó có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ tính với con số. Một hiện tượng mới xuất hiện trước tiên với $n = 2$ trong các tọa độ $(z, w)$, thường kèm một hình trong mặt phẳng của $(\lvert z \rvert, \lvert w \rvert)$. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Chương trình. Các chương trình tính những con số của các ví dụ, chẳng hạn các hệ số của một đa thức Weierstrass hay các giá trị của một nhân. Chúng được viết bằng ngôn ngữ Go và nằm trong thư mục `examples/N15` của mã nguồn cuốn sách, cùng các phép thử kiểm tra những con số trong văn bản.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có công thức Cauchy một biến, tích phân trên một hình xuyến, toán tử liên hợp của toán tử đóng, và định lý chuẩn bị cho chuỗi lũy thừa hình thức. Chúng tôi không tìm thấy trong đó miền giả lồi, định lý Hartogs hay nhân Bergman. Vì vậy phần lớn các định lý của cuốn sách này vẫn đang chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập trong Lean. Một khung có tên “Trong Lean” cho thấy một phát biểu như Lean đọc nó, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, từ Mục 1.6 trở đi.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Cuốn sách phát biểu một số định lý mà không chứng minh, vì chứng minh của chúng cần những công cụ mà cuốn sách không có. Có bốn mục chủ yếu nói về các định lý như vậy, ở cuối các Chương 6, 8, 9 và 10. Hai ví dụ là định lý Grauert về ánh xạ riêng và định lý Remmert về ảnh của các tập giải tích. Văn bản đánh dấu mỗi định lý như vậy bằng cụm từ “được phát biểu” và nêu tên nguồn. Không kết quả nào có chứng minh đầy đủ lại dựa vào một định lý như vậy.

Khi văn bản nói rằng một câu hỏi còn mở, văn bản ghi rõ ngày. Một bản thảo chưa được người phản biện nào đọc thì được nêu tên cùng với ngày, và không chứng minh nào của cuốn sách dùng bản thảo ấy.

## Cách đọc

Một công thức với $n$ biến và các dạng kiểu $(p, q)$ có thể che khuất một điều đơn giản. Hãy đặt ba câu hỏi.

1. Phát biểu nói gì với $n = 1$, và có gì mới với $n = 2$? Với một biến, phương trình $\bar\partial u = f$ có nghiệm với mỗi $f$ trơn. Với hai biến, $f$ có hai phần, và hai phần này phải khớp với nhau.
2. Phát biểu nói về miền nào? Hãy thử mỗi định lý trên một miền mà câu trả lời là có và trên một miền mà câu trả lời là không.
3. Trọng là gì, và trọng lớn ở đâu? Tích phân của $\lvert u \rvert^2 e^{-\varphi}$ hữu hạn, nên $u$ phải nhỏ ở nơi $\varphi$ tiến tới $-\infty$. Gần như mọi phép dựng của cuốn sách đều là một cách chọn $\varphi$.

Một số miền trở lại trong nhiều chương. Hãy ghi nhớ chúng.

- Hình cầu đơn vị $\lvert z \rvert^2 + \lvert w \rvert^2 < 1$, có biên cong ở mọi nơi.
- Song đĩa $\lvert z \rvert < 1$, $\lvert w \rvert < 1$. Biên của song đĩa chứa các đĩa, và không có phép đổi biến chỉnh hình nào biến song đĩa thành hình cầu.
- Hình Hartogs, tức là phần của song đĩa có $\lvert z \rvert < \frac12$ hoặc $\lvert w \rvert > \frac12$. Mỗi hàm chỉnh hình trên hình này thác triển được ra song đĩa.
- Tam giác Hartogs $\lvert z \rvert < \lvert w \rvert < 1$. Có một hàm dừng lại ở biên của miền này, nhưng mỗi hàm chỉnh hình ở gần bao đóng của miền đều thác triển được ra song đĩa.
- Một vỏ cầu nằm giữa hai hình cầu, và không gian $\mathbb{C}^2$ bỏ đi gốc tọa độ. Các lỗ của chúng tự lấp kín.
- Ellipsoid $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$, có biên qua được phép thử Levi nhưng phẳng theo một hướng tại một số điểm.
- Một miền ống, tức là tập mọi $z \in \mathbb{C}^n$ có phần thực nằm trong một miền cho trước của $\mathbb{R}^n$.

## Ký hiệu

Số các biến phức là $n$. Một điểm là $z = (z_1, \ldots, z_n)$, và $z'$ là điểm $(z_1, \ldots, z_{n-1})$. Với $n = 2$, các tọa độ là $z$ và $w$. Chuẩn $\lvert z \rvert$ là chuẩn Euclid, và $\langle z, w \rangle = \sum z_j \bar w_j$. Chữ $\Omega$ chỉ một tập mở của $\mathbb{C}^n$, còn chữ $D$ chỉ một tập mở của $\mathbb{C}$. Một miền là một tập mở, liên thông và khác rỗng.

Đĩa đơn vị là $\Delta$, đa đĩa đơn vị là $\Delta^n$, và hình cầu đơn vị là $B_n$. Đa đĩa $P(a, r)$ có tâm $a$ và các bán kính $r = (r_1, \ldots, r_n)$. Hình xuyến $\mathbb{T}(a, r)$ của đa đĩa này là tập mọi $z$ có $\lvert z_j - a_j \rvert = r_j$ với mỗi $j$. Hình xuyến này có số chiều thực $n$, còn biên của đa đĩa có số chiều $2n - 1$.

Ta viết $\partial_j$ và $\bar\partial_j$ cho các đạo hàm theo $z_j$ và theo $\bar z_j$. Với một hàm thực $\varphi$, số $\varphi_{j \bar k}$ là $\partial_j \bar\partial_k \varphi$. Một trọng là một hàm thực $\varphi$ hoặc $\psi$, và mật độ luôn là $e^{-\varphi}$. Các sách khác viết $e^{-2\varphi}$, và khi đó một số hằng số thay đổi một thừa số 2. Một hàm xác định $\rho$ của một biên thì âm ở phía trong.

Vành các hàm chỉnh hình trên $\Omega$ là $\mathcal{O}(\Omega)$. Vành các mầm tại gốc tọa độ là $\mathcal{O}_n$, và bó trên một không gian $X$ là $\mathcal{O}_X$. Nhân Bergman của $\Omega$ là $K_\Omega(z, w)$, luôn viết kèm các biến. Chữ $K$ không có gì theo sau là một tập compact. Hàm $\log$ là lôgarit tự nhiên, và “trơn” có nghĩa là mọi đạo hàm đều tồn tại. Một tham chiếu như “N5, Mục 4.3” chỉ tới một mục của N5.

## Bốn phần

Phần I, Chương 1 đến 3, nói về sự thác triển. Chương 1 đưa công thức Cauchy sang $n$ biến và cho thấy điều gì vẫn giữ nguyên. Mục cuối của chương chứng minh rằng hình cầu và song đĩa là khác nhau. Trong Chương 2, các lỗ tự lấp kín, và lý do là một phương trình với giá compact. Chương 3 mô tả các miền có một hàm dừng lại ở biên, bằng bao của các tập compact.

Phần II, Chương 4 đến 6, nói về phương trình $\bar\partial$. Chương 4 thay các bao bằng những hàm thực có một tính chất giống tính lồi, và tìm ra phép thử Levi tại biên. Chương 5 chứng minh cận của Hörmander cho mọi miền này. Chương 6 dùng cận ấy. Chương này giải bài toán Levi, xấp xỉ các hàm trên các tập compact, và dựng các hàm có cực điểm cho trước hoặc có không điểm cho trước.

Phần III, Chương 7 đến 10, trước hết xem xét một điểm, rồi cả không gian. Chương 7 thay một hàm ở gần một không điểm bằng một đa thức một biến. Chương 8 dùng điều này để mô tả các không điểm chung của một số hàm. Chương 9 chứng minh định lý Oka về các quan hệ. Trong Chương 10, những kết quả địa phương này cùng với phương trình $\bar\partial$ cho ta các định lý A và B của Cartan trên các đa tạp Stein.

Phần IV, Chương 11 và 12, trở lại với tích phân. Trong Chương 11, không gian gồm mọi hàm chỉnh hình có tích phân của $\lvert f \rvert^2$ hữu hạn có một nhân, và nhân này chứa thông tin về biên. Chương này cũng nghiên cứu các hàm chỉ sống trên biên. Chương 12 thác triển một hàm từ một siêu phẳng với hằng số tốt nhất. Từ một định lý này, chương suy ra những kết quả về các miền phẳng, về trọng kỳ dị và về các nhân phụ thuộc vào một tham số.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng đến, và chương trình của @fig:n15-chapter-graph kiểm tra điều này theo từng mục. Một số mục còn nêu tên một kết quả nằm ngoài lộ trình để so sánh. Không chứng minh nào cần đến kết quả ấy. Mục đầu tiên của mỗi chương là câu hỏi mở đầu của chương, và mục này ngắn, nên bạn hãy đọc cả nó.

- Cột mốc: Mục 1.2 đến 1.7, 2.4, 2.8, 3.2 đến 3.5, 4.2 và 4.4 đến 4.7. Sau đó hãy đọc Mục 5.2, 5.4 đến 5.7, 5.9, 6.2 và 6.3.
- Thác triển không dùng ước lượng: Mục 1.2 đến 1.8, 2.2 đến 2.7, 2.9, 4.2 và 4.3.
- Bài toán Levi và các bài toán Cousin: Mục 1.2 đến 1.7, 2.2, 2.4, 2.8, 2.9, 3.2 đến 3.6, 3.8, 4.2 và 4.4 đến 4.8. Sau đó hãy đọc Mục 5.2, 5.4 đến 5.7, 5.9 và 6.2 đến 6.7.
- Tập giải tích và định lý Chow: Mục 1.2 đến 1.6, 2.2, 2.7, 7.2 đến 7.8 và 8.2 đến 8.8.
- Các định lý A và B: Mục 1.2 đến 1.7, 2.2 đến 2.4, 2.7, 2.8 và 3.2 đến 3.5. Tiếp theo là Mục 4.2, 4.4 đến 4.6, 5.2 và 5.4 đến 5.9. Sau đó hãy đọc Mục 7.2 đến 7.8, 8.2, 8.4 đến 8.6, 9.2 đến 9.6 và 10.2 đến 10.8.
- Nhân Bergman: Mục 1.2 đến 1.7, 2.2 đến 2.4, 2.8, 3.2 đến 3.5, 4.2 và 4.4 đến 4.7. Sau đó hãy đọc Mục 5.2, 5.4 đến 5.7, 5.9 và 11.2 đến 11.5.
- Các hàm trên biên: Mục 1.2 đến 1.7, 2.4, 2.5, 3.2 đến 3.5, 4.2, 4.4, 4.5, 4.7 và 11.6 đến 11.9.
- Định lý thác triển, giả thuyết Suita và các nhân thay đổi theo tham số: Mục 1.2 đến 1.7, 2.2 đến 2.4, 2.8 và 3.2 đến 3.5. Tiếp theo là Mục 4.2 và 4.4 đến 4.7. Sau đó hãy đọc Mục 5.2, 5.4 đến 5.7, 5.9, 11.2, 11.3, 12.2 đến 12.6 và 12.9.
- Trọng kỳ dị, với định lý Siu và các iđêan nhân tử: Mục 1.2 đến 1.7, 2.2, 2.4, 2.8, 2.9 và 3.2 đến 3.5. Tiếp theo là Mục 4.2 và 4.4 đến 4.6. Sau đó hãy đọc Mục 5.2, 5.4 đến 5.7, 5.9, 6.6, 7.2 đến 7.6, 8.2 và 9.2 đến 9.4. Phần cuối là Mục 11.2, 12.2 đến 12.5, 12.7 và 12.8.
- Một khóa học một học kỳ: Mục 1.2 đến 1.8, 2.2 đến 2.6, 2.8, 2.9, 3.2 đến 3.6, 3.8 và 4.2 đến 4.7. Sau đó hãy đọc Mục 5.2, 5.4 đến 5.7, 5.9, 6.2, 6.3, 6.5, 6.6, 7.2 đến 7.5 và 11.2 đến 11.4.
