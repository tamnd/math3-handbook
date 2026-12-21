---
title: Cách dùng cuốn sách này
source: content/N1-calculus/00-front/01-n1-how-to-use.md
source_hash: "4a431216"
translator: agent
reviewed_by: ""
---

Hãy cộng $\tfrac12 + \tfrac14 + \tfrac18 + \cdots$: sau mười số hạng, tổng là $0.9990234375$. Không có số số hạng nào đưa tổng vượt quá $1$. Hãy cộng $1 + \tfrac12 + \tfrac13 + \cdots$: tổng vượt quá $2$ sau bốn số hạng, vượt quá $3$ sau mười một số hạng và vượt quá $10$ sau $12367$ số hạng, và cuối cùng nó vượt quá mọi số. Mười một số hạng $1 + 1 + \tfrac12 + \tfrac16 + \cdots + \tfrac1{10!}$ cho $e = 2.7182818\ldots$ với bảy chữ số thập phân đúng, và định lý Taylor chứng minh rằng cả bảy chữ số đều đúng. Phương trình $x^3 = x + 1$ có một nghiệm thực, $1.324717957244746$. Phương pháp chia đôi thu thêm khoảng $0.3$ chữ số của nghiệm đó sau mỗi bước, còn phương pháp Newton bắt đầu từ $1.5$ đạt đủ $16$ chữ số của một số `float64` sau $5$ bước. Công thức Machin và chuỗi của hàm arctang cho $1000$ chữ số thập phân đầu tiên của $\pi$ từ $934$ số hạng, với một chứng minh rằng mỗi chữ số đều đúng. Chuỗi $1 - \tfrac13 + \tfrac15 - \cdots$ cho $\pi/4$ sẽ cần hơn $10^{1000}$ số hạng để có cùng các chữ số đó. Hàm Takagi là một tổng các sóng răng cưa: nó liên tục tại mọi điểm, và nó không có đạo hàm tại điểm nào. Cuốn sách này giải thích từng sự kiện trên. Sách bắt đầu từ các tiên đề của tập số thực và chứng minh các định lý mà giải tích ở trường dùng mà không chứng minh: giới hạn, tính liên tục, đạo hàm, tích phân và chuỗi. Sách cũng xây dựng hàm mũ, hàm lôgarit, hàm sin và hàm côsin, và tính toán với tất cả các hàm đó trên máy tính với một chặn sai số đã được chứng minh. Cột mốc của sách là định lý cơ bản của giải tích, được chứng minh từ tiên đề đầy đủ (@thm:ftc-first, @thm:ftc-second), cùng với $\exp$, $\ln$, $\sin$ và $\cos$ được xây dựng từ chuỗi lũy thừa của chúng trong Chương 16. @fig:n1-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:n1-chapter-graph {fig=n1-front-chapter-graph width=0.95}
Mười bảy chương của cuốn sách này trong năm phần, với tên rút gọn. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một mũi tên suy ra được từ một chuỗi mũi tên thì không được vẽ. Vì vậy Phần III cũng dùng Phần I, Phần IV cũng dùng Phần I và II, và Phần V cũng dùng Phần II và III. Mũi tên nét đứt là lần dùng duy nhất đi ngược lại: Chương 12 dùng hàm sin, hàm côsin và số $\pi$ của Chương 16.
:::

## Vì sao nên đọc

Ở trường, giải tích là một tập các quy tắc. Đạo hàm của $x^3$ là $3x^2$, đạo hàm của $\sin x$ là $\cos x$, và tích phân của $x^2$ từ $0$ đến $1$ là $\tfrac13$. Một hàm liên tục trên một đoạn có một giá trị lớn nhất, và một nghiệm của phương trình nằm ở chỗ dấu thay đổi. Các quy tắc cho kết quả đúng với các hàm ở trường, và không ai nói vì sao. Một số quy tắc sai với các hàm khác. Hàm $x^2 \sin(1/x)$, với giá trị $0$ tại $0$, có đạo hàm tại mọi điểm, nhưng đạo hàm của nó không liên tục tại $0$. Các số hạng của $1 - \tfrac12 + \tfrac13 - \cdots$ có thể được xếp lại theo một thứ tự mới để tổng là bất kỳ số nào bạn chọn. Một dãy các hàm liên tục có thể hội tụ tại mọi điểm tới một hàm không liên tục. Để biết khi nào một quy tắc đúng, bạn cần chứng minh của nó, và các chứng minh cần một mô tả chính xác về các số thực.

Cuốn sách này đưa ra mô tả đó và các chứng minh. Chương 1 phát biểu các tiên đề của một trường sắp thứ tự đầy đủ, và mọi định lý về sau đều suy ra từ chúng. Các chứng minh dùng ngôn ngữ của F1 Chứng minh: lượng từ, tập hợp, hàm số và quy nạp. Vì vậy cuốn sách cũng là nơi bạn học dùng ngôn ngữ đó cho các câu hỏi thật, với $\varepsilon$ và $\delta$. Cùng các lập luận đó quay lại trong mọi cuốn sách về sau về giải tích, về xác suất và về tính toán. Bộ sách dựa vào cuốn sách này cho các số thực và cho các định lý một biến, nên N2, N3, A2 và P1 trích dẫn các mục của nó theo số.

Cuốn sách cũng tính toán. Phương pháp chia đôi, phương pháp Newton, công thức hình thang, công thức Simpson, phương pháp Euler và chuỗi của các hàm sơ cấp đều đi kèm một chặn sai số. Mỗi phương pháp cũng là một chương trình ngắn viết bằng Go, với các phép thử kiểm tra chặn đó. Khi cuốn sách nói rằng một chương trình cho $\ln 2 = 0.6931471805599453$, sách cũng chứng minh bao nhiêu chữ số trong đó là đúng.

Học xong cuốn sách, bạn có thể:

- phát biểu các tiên đề của tập số thực, tìm cận trên đúng và cận dưới đúng của một tập, và chứng minh rằng $\sqrt{2}$ tồn tại và tập số thực không đếm được;
- chứng minh từ định nghĩa rằng một dãy có một giới hạn cho trước, tính giới hạn bằng các quy tắc đại số của giới hạn và định lý kẹp, và chứng minh rằng một dãy đơn điệu bị chặn thì hội tụ;
- chứng minh định lý Bolzano-Weierstrass, dùng dãy Cauchy, và tính giới hạn trên và giới hạn dưới;
- quyết định một chuỗi có hội tụ không bằng các tiêu chuẩn so sánh, tỉ số, căn và chuỗi đan dấu, và giải thích vì sao một chuỗi bán hội tụ có thể được xếp lại để có bất kỳ tổng nào;
- chứng minh một hàm liên tục bằng $\varepsilon$ và $\delta$, và dùng định lý giá trị trung gian, định lý giá trị lớn nhất nhỏ nhất và tính liên tục đều;
- chứng minh các quy tắc tính đạo hàm, định lý giá trị trung bình và quy tắc L'Hôpital, và phác họa một đồ thị từ dấu của $f'$ và $f''$;
- chặn sai số của một đa thức Taylor, và quyết định bằng các đạo hàm cấp cao một điểm tới hạn là cực đại hay cực tiểu;
- định nghĩa tích phân Riemann bằng tổng dưới và tổng trên, chứng minh rằng các hàm liên tục và các hàm đơn điệu đều khả tích, và chứng minh định lý cơ bản của giải tích;
- tính tích phân từng phần, bằng phép đổi biến và bằng phân thức đơn giản, quyết định một tích phân suy rộng có hội tụ không, và chứng minh rằng $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$ và công thức Stirling;
- giải thích cách một máy tính lưu một số, và tìm nghiệm và tích phân bằng phương pháp chia đôi, phép lặp điểm bất động, phương pháp Newton, công thức hình thang, công thức Simpson và bảng Romberg, với một chặn sai số cho mỗi phương pháp;
- quyết định một dãy hàm có hội tụ đều không, đổi chỗ một giới hạn với một tích phân hay một đạo hàm dưới các điều kiện của các định lý, và chứng minh định lý xấp xỉ Weierstrass;
- tìm bán kính hội tụ của một chuỗi lũy thừa, lấy đạo hàm từng số hạng của nó, và tính $\pi$ tới nhiều chữ số với một chặn sai số đã được chứng minh;
- định nghĩa $\exp$, $\ln$, $a^x$, $\sin$, $\cos$ và $\pi$ từ chuỗi lũy thừa, chứng minh các đồng nhất thức chính của chúng, và chứng minh rằng $e$ và $\pi$ là số vô tỉ;
- giải các phương trình vi phân cấp một tách biến và tuyến tính, chứng minh định lý Picard và Lindelöf, và chặn sai số của phương pháp Euler.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học đã đọc F1 Chứng minh hoặc đọc nó cùng lúc. Sách cũng dành cho các kỹ sư, nhà khoa học, nhà kinh tế và lập trình viên dùng giải tích hằng ngày và muốn biết vì sao các quy tắc của nó đúng và khi nào chúng sai. Giáo viên toán ở trường có thể tìm thấy ở đây chứng minh đứng sau mỗi quy tắc mà họ dạy. Phần lớn người đọc đã gặp đạo hàm và tích phân ở trường, và các chương thường bắt đầu từ quy tắc ở trường. Cuốn sách không giả định các kiến thức đó. Sách định nghĩa lại mỗi giới hạn, đạo hàm và tích phân, và chứng minh mỗi quy tắc.

Bạn cần F1 Chứng minh và đại số ở trường. Từ F1, cuốn sách dùng lượng từ và phủ định của chúng (Chương 2), chứng minh bằng phản chứng (Chương 3), tập hợp và hàm số cùng hàm ngược (Chương 4 và 5), và cận trên (Chương 6). Sách cũng dùng quy nạp, bất đẳng thức Bernoulli, định lý nhị thức và ký hiệu $\sum$ (Chương 7), tập đếm được (Chương 10) và lỗ hổng trong tập số hữu tỉ (Chương 11). Từ trường, bạn cần phân số, lũy thừa, giá trị tuyệt đối, và thói quen vẽ các số trên một đường thẳng. A1 Đại số tuyến tính và D1 Toán rời rạc là các cuốn sách cùng năm. Cuốn sách này không cần đến chúng, và bạn có thể đọc chúng bên cạnh nó theo thứ tự bất kỳ. Hãy làm bài kiểm tra @sec:n1-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục của F1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

Nhiều người đọc học môn này cùng người khác. Mười bốn chương kết thúc phần bài tập bằng một phần có tên “Cùng trao đổi”. Phần đó có các câu hỏi để thảo luận với một bạn học hay một nhóm, chẳng hạn $0.999\ldots = 1$ là một sự kiện hay một định nghĩa, và các dự án nhỏ để chia sẻ. Một chứng minh mà bạn giải thích cho một người bạn, từng bước một, là một chứng minh mà bạn hiểu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của F1 mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ bằng số. Một chứng minh dài bắt đầu bằng kế hoạch của nó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc, chẳng hạn giản ước một giới hạn không tồn tại hay đổi chỗ hai giới hạn mà không có định lý nào cho phép.
5. Thuật toán. Mười sáu thuật toán được viết bằng mã giả và thành chương trình bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/N1` của mã nguồn cuốn sách, trong mô-đun `github.com/tamnd/math3-handbook/examples`. Phần I có các gói `bisection` (Chương 1 và 6), `limits` (Chương 2), `heron` (Chương 3) và `series` (Chương 4). Phần III có `riemann` (Chương 10), `logarithm` (Chương 11), `harmonic` (Chương 12), và `fixedpoint`, `newton` và `quadrature` (Chương 13). Phần IV và V có `bernstein` (Chương 14), `machin` (Chương 15), `elementary` (Chương 16) và `euler` (Chương 17). Mỗi gói có các phép thử kiểm tra các chương trình theo các chặn của các định lý. Các chương trình chỉ dùng thư viện chuẩn của Go, nên bạn không cần gì khác để chạy chúng.
6. Các khung có tên “Trong Lean”. Phần lớn các định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, và 111 trong 115 mục có một khung như vậy. Khung này cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này. F1, Chương 12 dạy cách đọc chúng.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt, với một bảng các ký hiệu của chương và mục nơi mỗi ký hiệu được định nghĩa.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các cuốn sách kinh điển. Các bài tập có đánh dấu (Tính toán) yêu cầu bạn chạy một chương trình, sửa nó, và giải thích những gì bạn thấy. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này, và phần lớn chúng ngắn. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn. Rồi hãy giải thích nó cho một người khác. Định nghĩa của giới hạn có ba lượng từ, “với mọi $\varepsilon > 0$ có một $N$ sao cho với mọi $n \ge N$”, và phần lớn các lỗi trong cuốn sách này đến từ thứ tự của chúng. Khi một chứng minh chọn $N$ hay $\delta$, hãy hỏi chúng được phép phụ thuộc vào những số nào.

Hãy tính trước khi chứng minh. Trước khi thử chứng minh rằng $\sqrt[n]{n} \to 1$, hãy tính $\sqrt[n]{n}$ với $n = 10$, $100$ và $1000$. Trước khi thử chứng minh rằng một chuỗi hội tụ, hãy cộng các số hạng đầu của nó bằng máy tính bỏ túi hay bằng chương trình của chương. Một bảng số cho thấy điều gì đúng và thường gợi ý vì sao. Bảng số không chứng minh điều gì: chuỗi điều hòa trông như bị chặn khi tính bằng số dấu phẩy động, vì máy tính ngừng cộng các số hạng nhỏ hơn chữ số cuối cùng của tổng.

Hãy vẽ một hình cho mỗi định nghĩa. Một dãy hội tụ tới $L$ đi vào dải giữa $L - \varepsilon$ và $L + \varepsilon$ và ở lại đó. Một hàm liên tục tại $a$ biến một khoảng nhỏ quanh $a$ vào một dải quanh $f(a)$. Một tổng dưới là một bậc thang nằm dưới một đồ thị. Phần lớn các chứng minh trong cuốn sách bắt đầu từ một hình như vậy, và các hình của mỗi chương vẽ nó cho bạn.

Hãy thử mỗi định lý với một ví dụ mà nó sai. Định lý giá trị lớn nhất nhỏ nhất cần một đoạn đóng bị chặn và một hàm liên tục. Hãy tìm một hàm trên $(0, 1)$, và một hàm có một bước nhảy trên $[0, 1]$, không có giá trị lớn nhất. Mỗi giả thiết của một định lý có mặt vì có một hàm phá vỡ định lý khi thiếu giả thiết đó, và chương thường chỉ ra hàm đó.

## Ký hiệu

$\mathbb{N} = \{0, 1, 2, \dots\}$ là tập các số tự nhiên, như trong F1, còn $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{R}$ là tập các số nguyên, các số hữu tỉ và các số thực. Một dãy $(a_n)$ là một hàm trên các số nguyên dương, trừ khi chỉ số của nó được nói là bắt đầu từ $0$, như trong $(r^n)_{n \ge 0}$. $[a, b]$ là một đoạn và $(a, b)$ là một khoảng mở, và ngữ cảnh phân biệt một khoảng mở với một cặp số. $|x|$ là giá trị tuyệt đối, $\sup S$ và $\inf S$ là cận trên đúng và cận dưới đúng của một tập $S$, $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$, và $\sqrt[n]{x}$ là căn bậc $n$. $\lim_{n \to \infty} a_n$ là giới hạn của một dãy, $a_n \to L$ nói rằng $a_n$ tiến tới $L$, và $\infty$ không phải là một số thực. $\limsup$ và $\liminf$ là giới hạn trên và giới hạn dưới. $\lim_{x \to a} f(x)$ là giới hạn của một hàm, còn $x \to a^+$ và $x \to a^-$ cho giới hạn bên phải và giới hạn bên trái.

$f'$ và $\dfrac{df}{dx}$ là đạo hàm, $f'_+$ và $f'_-$ là các đạo hàm một phía, còn $f''$ và $f^{(n)}$ là các đạo hàm cấp cao. $C^k$ là lớp các hàm có $k$ đạo hàm liên tục, và $C^\infty$ là lớp các hàm có đạo hàm mọi cấp. $T_n$ là đa thức Taylor bậc $n$ và $R_n$ là phần dư của nó. $o(g)$ và $O(g)$ là các ký hiệu Landau gần một điểm hay tại vô cùng. $L(f, P)$ và $U(f, P)$ là tổng dưới và tổng trên của $f$ ứng với một phân hoạch $P$, $S(f, P, t)$ là một tổng Riemann với các điểm đánh dấu $t$, và $\operatorname{mesh}(P)$ là độ dài của đoạn con dài nhất của $P$. $\int_a^b f$ là tích phân, $[G]_a^b = G(b) - G(a)$, và $\int_a^\infty f$ là một tích phân suy rộng. $\gamma$ là hằng số Euler và $\Gamma$ là hàm gamma. $\operatorname{fl}(x)$ là số mà máy tính lưu cho $x$, còn $T_n(f)$ và $S_n(f)$ là các xấp xỉ theo công thức hình thang và công thức Simpson với $n$ đoạn con. $\lVert g \rVert_D$ là chuẩn đều trên một tập $D$, tức là cận trên đúng của $|g|$ trên $D$, và $B_n f$ là đa thức Bernstein bậc $n$ của $f$. $\binom{\alpha}{n}$ là một hệ số nhị thức với $\alpha$ thực bất kỳ.

$\exp$, $\ln$, $\sin$, $\cos$, $\tan$, $\arctan$, $\sinh$ và $\cosh$ là các hàm sơ cấp của Chương 16, và $a^x = \exp(x \ln a)$ với $a > 0$. $\ln$ là lôgarit tự nhiên. Chương 11 viết $\ell(x) = \int_1^x dt/t$ cho nó, trước khi Chương 16 chứng minh rằng $\ell = \ln$. Góc được đo bằng radian. Số $\pi$ mang nghĩa ở trường trong các ví dụ của Chương 1 đến 15, và Chương 16 định nghĩa nó là hai lần không điểm dương đầu tiên của hàm côsin (@def:pi). Trong Chương 17, $y'$ là đạo hàm của một hàm chưa biết $y$, và $L$ là một hằng số Lipschitz. $\varphi_n$ là các xấp xỉ Picard, còn $h$ và $y_k$ là bước và các giá trị của phương pháp Euler. Mã giả đánh chỉ số mảng từ 1, còn các chương trình Go đánh chỉ số từ 0. Một tham chiếu như “F1, Mục 7.2” chỉ đến một mục của F1.

## Năm phần

Phần I, Chương 1 đến 6, đưa ra các số thực và giới hạn. Chương 1 phát biểu các tiên đề của một trường sắp thứ tự đầy đủ và chứng minh tính chất Archimedes, sự tồn tại của căn, và rằng tập số thực không đếm được. Chương 2 định nghĩa giới hạn của một dãy và các quy tắc đại số của giới hạn. Chương 3 dùng tính đầy đủ để chứng minh rằng các dãy đơn điệu bị chặn thì hội tụ, để định nghĩa $e$, và để chứng minh định lý Bolzano-Weierstrass và tiêu chuẩn Cauchy. Chương 4 bàn về chuỗi số và các tiêu chuẩn hội tụ của chúng. Chương 5 định nghĩa giới hạn của một hàm và tính liên tục, với một bộ sưu tập các hàm kỳ lạ. Chương 6 chứng minh định lý giá trị trung gian và định lý giá trị lớn nhất nhỏ nhất, và bàn về tính liên tục đều và hàm ngược.

Phần II, Chương 7 đến 9, đưa ra đạo hàm. Chương 7 định nghĩa đạo hàm là giới hạn của các tỉ sai phân, viết nó thành xấp xỉ tuyến tính tốt nhất, và chứng minh các quy tắc của nó. Chương 8 chứng minh định lý giá trị trung bình và rút ra từ đó tính đơn điệu, quy tắc L'Hôpital, tính lồi và cách phác họa đồ thị. Chương 9 chứng minh định lý Taylor với các phần dư Lagrange, Cauchy và Peano, và chỉ ra một hàm trơn không bằng tổng chuỗi Taylor của nó.

Phần III, Chương 10 đến 13, đưa ra tích phân. Chương 10 định nghĩa tích phân Riemann bằng tổng dưới và tổng trên. Chương 11 chứng minh định lý cơ bản của giải tích, cột mốc của sách, và định nghĩa lôgarit là một tích phân. Chương 12 đưa ra các kỹ thuật tính tích phân và tích phân suy rộng, cho tới tích phân Gauss và công thức Stirling. Chương 13 chuyển sang tính toán: số dấu phẩy động, phương pháp chia đôi, điểm bất động, phương pháp Newton, cầu phương và ngoại suy Richardson.

Phần IV, Chương 14 đến 16, đưa ra chuỗi hàm và các hàm sơ cấp. Chương 14 bàn về hội tụ đều, hàm Takagi và định lý xấp xỉ Weierstrass. Chương 15 bàn về chuỗi lũy thừa, định lý Abel và các chữ số của $\pi$. Chương 16 xây dựng $\exp$, $\ln$, $\sin$, $\cos$ và các hàm họ hàng của chúng từ chuỗi lũy thừa, định nghĩa $\pi$, và chứng minh rằng $e$ và $\pi$ là số vô tỉ.

Phần V, Chương 17, là cái nhìn đầu tiên về phương trình vi phân. Chương này giải các phương trình tăng trưởng, làm nguội và dao động tử, chứng minh định lý Picard và Lindelöf, và tính nghiệm bằng phương pháp Euler và phương pháp Heun.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách về sau.

- Phần lõi, cho mọi người đọc: Chương 1 đến 11. Các chương này đưa ra các số thực, giới hạn, đạo hàm, tích phân và định lý cơ bản.
- Một khóa học một học kỳ: phần lõi, bỏ đi Mục 1.8, 3.5 và 4.7. Trong các chương về sau, chỉ Chương 15 và 16 dùng ba mục này.
- Một khóa học thứ hai: Mục 3.5 và 4.7, rồi Chương 14, 15, 16, 12, 13 và 17, theo thứ tự này.
- Lộ trình tới A2 Đại số tuyến tính nâng cao: Chương 1 đến 4, rồi Mục 13.1. A2 dùng các dãy và chuỗi của Phần I cho chuẩn của ma trận, và các số dấu phẩy động của Mục 13.1 cho chương cuối của nó.
- Lộ trình tới N2 Giải tích nhiều biến, N3 Giải tích thực và P1 Xác suất: toàn bộ cuốn sách. N2 và N3 trích dẫn các mục của cả năm phần, còn P1 trích dẫn các mục của bốn phần đầu. P1 dùng Chương 4, 12, 15 và 16 nhiều nhất: chuỗi, tích phân suy rộng, công thức Stirling, chuỗi lũy thừa và giới hạn $(1 + x/n)^n \to e^x$.
- Lộ trình tới tính toán, cho C1 Giải tích số sau N2 và A2: phần lõi, rồi Chương 13, Phần IV và Chương 17.

Chương 12 dùng hàm sin, hàm côsin và số $\pi$ của Chương 16, cho tích phân của các lũy thừa của hàm sin, tích phân Gauss và công thức Stirling. Chương 16 không dùng Chương 12 và 13, nên bạn có thể đọc Chương 16 sau Chương 15 rồi quay lại Chương 12 và 13, như khóa học thứ hai ở trên. Nếu bạn đọc theo thứ tự, hãy dùng nghĩa ở trường của các hàm này trong Chương 12, và sau đó kiểm tra rằng Chương 16 chứng minh mỗi sự kiện mà bạn đã dùng.
