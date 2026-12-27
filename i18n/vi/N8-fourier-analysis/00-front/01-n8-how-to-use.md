---
title: "Cách dùng cuốn sách này"
source: content/N8-fourier-analysis/00-front/01-n8-how-to-use.md
source_hash: "bb9ceffc"
translator: agent
reviewed_by: ""
---

Một vòng kim loại mảnh có độ dài $2\pi$, và $u(\theta, t)$ là nhiệt độ tại góc $\theta$ ở thời điểm $t$. Tại thời điểm 0, một nửa vòng có nhiệt độ 1 và nửa kia có nhiệt độ $-1$. Vậy $u(\theta, 0)$ là sóng vuông $\operatorname{sign}\theta$ trên $(-\pi, \pi)$. Nhiệt truyền theo phương trình $u_t = u_{\theta\theta}$. Fourier viết sóng vuông thành một tổng các sóng:
$$ \operatorname{sign}\theta = \frac{4}{\pi}\Bigl(\sin\theta + \frac{\sin 3\theta}{3} + \frac{\sin 5\theta}{5} + \cdots\Bigr) . $$
Sóng $\sin k\theta$ là nghiệm của phương trình nhiệt khi nó được nhân với $e^{-k^2 t}$. Vậy nhiệt độ là
$$ u(\theta, t) = \frac{4}{\pi}\sum_{k \text{ odd}} e^{-k^2 t}\,\frac{\sin k\theta}{k} . $$
Tại $t = 1$, sóng $\sin 3\theta$ mang thừa số $e^{-9} \approx 0.0001$. Vậy sau một đơn vị thời gian, nhiệt độ gần như là một sóng duy nhất, và $u(\pi/2, 1) \approx 4/(\pi e) \approx 0.468$. Cũng chuỗi đó đặt ra ba câu hỏi tại $t = 0$. Tại $\theta = \pi/2$, nó cho chuỗi Leibniz $1 - 1/3 + 1/5 - \cdots = \pi/4$. Gần bước nhảy tại 0, các tổng riêng của nó vượt quá, và đỉnh của chúng dần tới $1.17898$ chứ không tới 1. Đẳng thức Parseval biến các hệ số của nó thành tổng $(8/\pi^2)\sum_{k \text{ odd}} 1/k^2 = 1$, và $\sum 1/n^2 = \pi^2/6$ suy ra trong hai dòng. Cuốn sách này cho biết khi nào một chuỗi như vậy hội tụ, và hội tụ theo nghĩa nào. Sau đó nó thay chuỗi bằng một tích phân cho một hàm trên toàn đường thẳng, và bằng một tổng hữu hạn cho một hàm trên một nhóm hữu hạn. @fig:n8-chapter-graph cho thấy mười hai chương của sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:n8-chapter-graph {fig=n8-front-chapter-graph width=0.95}
Mười hai chương của sách này, với tên ngắn, trong các khung ứng với bốn phần. Các Chương 1, 2, 3, 5 và 6 được tô đậm là phần cốt lõi. Một mũi tên từ một chương tới một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên tới nó, nên Chương 12 dùng các Chương 1 đến 8. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này. Chỉ những mũi tên không được cho bởi một đường đi khác theo các mũi tên mới được vẽ. Mũi tên từ Chương 3 tới Chương 10 cắt mũi tên từ Chương 5 tới Chương 6, và không cách vẽ nào của các mũi tên này tránh được mọi chỗ cắt.
:::

## Vì sao nên đọc

Giải tích Fourier viết một hàm thành một tổng các sóng. Một sóng $e^{in\theta}$ trên đường tròn, hay $e^{2\pi i x\xi}$ trên đường thẳng, là hàm đơn giản nhất để lấy đạo hàm, tịnh tiến và lấy tích chập. Mỗi phép toán đó nhân sóng với một số. Vậy một phương trình tuyến tính hệ số hằng trở thành, với mỗi sóng, một phương trình cho các số. Phương trình nhiệt ở trên đã được giải theo cách này. Cùng ý tưởng đó tính được $\zeta(2) = \pi^2/6$, và nó chứng minh định lý Weyl rằng các phần lẻ của $n\sqrt{2}$ lấp đầy $[0, 1]$ một cách đều đặn. Trong 1000 bội đầu tiên $n\sqrt{2}$, có 501 bội có phần lẻ nhỏ hơn $1/2$. Nó giải thích vì sao một tín hiệu được lấy mẫu đủ dày có thể khôi phục từ các mẫu của nó. Nó cũng cho biến đổi Fourier nhanh, thuật toán tính biến đổi rời rạc trên 1024 điểm bằng 5120 phép nhân thay vì $1\,048\,576$.

Những câu hỏi khó là về sự hội tụ. Chuỗi Fourier của một hàm liên tục có thể phân kỳ tại một điểm, trong khi các trung bình của các tổng riêng của nó luôn hội tụ về hàm. Trên đường thẳng, chuỗi trở thành một tích phân, tức biến đổi Fourier. Cột mốc của sách nói rằng biến đổi Fourier là một đẳng cấu của không gian các phân bố ôn hòa, và thu hẹp của nó là một ánh xạ unita của $L^2(\mathbb{R}^n)$. Với chỉ một ánh xạ này, hàm delta và một đa thức cũng có biến đổi.

Khi đọc xong sách, bạn có thể:

- tính các hệ số Fourier của một hàm tuần hoàn, đọc độ trơn của hàm từ tốc độ giảm của chúng, và dùng chúng để tính tổng các chuỗi như $\sum 1/n^2$, $\sum 1/n^4$ và $\sum 1/(1 + n^2)$;
- quyết định một chuỗi Fourier có hội tụ tại một điểm hay không bằng các tiêu chuẩn của Dini và của Dirichlet và Jordan, và lấy tổng nó bằng các trung bình Cesàro và Abel khi nó không hội tụ;
- dùng các nhân của Dirichlet, Fejér và Poisson, và giải thích hiện tượng Gibbs;
- chứng minh đẳng thức Parseval, tính toán trong các không gian Sobolev trên đường tròn, và chứng minh bất đẳng thức đẳng chu và định lý phân bố đều của Weyl bằng chuỗi Fourier;
- tính biến đổi Fourier trên $\mathbb{R}^n$, nghịch đảo chúng trên không gian Schwartz, và mở rộng biến đổi thành một ánh xạ unita của $L^2$ bằng định lý Plancherel;
- chứng minh công thức tổng Poisson, luật biến đổi của hàm theta và định lý lấy mẫu;
- tính biến đổi Fourier của một phân bố ôn hòa, chẳng hạn hàm delta, một đa thức hay lược Dirac, và phát biểu và chứng minh cột mốc;
- tính các đặc trưng và biến đổi Fourier của một nhóm abel hữu hạn, và đếm số phép toán của biến đổi Fourier nhanh;
- gọi tên các nhóm đối ngẫu của $\mathbb{R}^n$, của đường tròn, của $\mathbb{Z}$ và của các nhóm abel hữu hạn, và phát biểu định lý đối ngẫu Pontryagin;
- chứng minh các nguyên lý bất định của Heisenberg và của Hardy và định lý Paley-Wiener;
- giải các phương trình nhiệt, sóng, Laplace và Schrödinger trên $\mathbb{R}^n$ bằng biến đổi Fourier.

## Cuốn sách này dành cho ai

Sách dành cho sinh viên năm thứ tư đại học đã học xong N5 Giải tích phức và N7 Giải tích hàm. Sách cũng dành cho người lớn tự học. Đây là cuốn giải tích đầu tiên của năm thứ tư. N9 Phương trình đạo hàm riêng, N12 Lý thuyết phổ, N13 Giải tích điều hòa, N23 Hàm đặc biệt, tiệm cận và xấp xỉ và N24 Phương trình tích phân bắt đầu từ nó. D8 Tổ hợp cộng tính và C6 Xử lý tín hiệu cũng bắt đầu từ nó.

Từ N7, bạn cần phần cốt lõi, các Chương 1 đến 5, và các Chương 6 đến 10 và 12, như N7 nói trong lộ trình của nó tới sách này. Chúng cho các cơ sở trực chuẩn với đẳng thức Parseval, định lý Banach-Steinhaus, tôpô yếu sao và các phân bố. Sách này cũng dùng các đại số Banach của N7, Chương 11, mà lộ trình của N7 tới sách này không nêu tên. Mục 3.5 gặp đại số Wiener, còn các Mục 10.3 và 10.4 dùng biến đổi Gelfand từ chương đó.

Từ N5, bạn cần phần cốt lõi, các Chương 1 đến 6, và các Chương 8, 11 và 12; N5 không có lộ trình tới sách này. Các chương đó cho tích phân Fourier tính bằng thặng dư, nhân Poisson của hình tròn và cấp của một hàm nguyên. Chúng cũng cho hàm theta, mà luật biến đổi của nó được chứng minh ở Chương 7 của sách này.

Từ N6, bạn cần phần cốt lõi, các Chương 1 đến 6, và các Chương 7, 8, 10 và 11, như N6 nói trong lộ trình của nó tới giải tích điều hòa và phương trình đạo hàm riêng. Chúng cho định lý Fubini và tích chập, các không gian $L^p$ với bất đẳng thức Young, hàm cực đại, các điểm Lebesgue và các tích phân Gauss trong $\mathbb{R}^n$. Mục 3.6 và Chương 10 cũng dùng định lý biểu diễn Riesz và độ đo Haar của N6, Chương 12, mà N7 cũng dùng.

Từ N3, bạn cần phần cốt lõi, các Chương 1 đến 7, và các Chương 8, 9, 12 và 13, như N3 nói trong lộ trình của nó tới N6 và N7. Chúng cho tiêu chuẩn M, một hàm liên tục có chuỗi Fourier phân kỳ, và các hàm có biến phân bị chặn. Các Chương 2 đến 4 cũng dùng tính trù mật của các đa thức lượng giác, mà N3, Chương 14 chứng minh bằng định lý Stone-Weierstrass. Từ A2, bạn cần lộ trình giải tích của nó, các Chương 1 đến 6, 8, 9 và 13. Chương 8 của nó xây dựng biến đổi Fourier rời rạc và tính các hệ số của sóng răng cưa. Cho Chương 10, bạn cần từ G1 các nhóm tôpô của Chương 3, các không gian compact của Chương 5, định lý Tychonoff của Chương 9 và tôpô compact-mở của Chương 12. Các Chương 4 và 12 dùng định lý Green và phương trình nhiệt của N2, Chương 13 và 15. Chương 5 dùng các tích phân suy rộng của N1, Chương 12, và Chương 9 dùng các lớp đồng dư của F1, Chương 9 và các căn của đơn vị của S23, Chương 10.

Bao đóng của sách này còn chứa A1 và F3, cùng các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:n8-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án chỉ ra mục của N5, N6, N7, N3 hoặc A2 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một hàm mà bạn tính được các hệ số hay biến đổi của nó bằng tay. Sau đó nó đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước được đánh số, và chứng minh đi theo kế hoạch đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với các chương trình bằng ngôn ngữ Go. Ví dụ là các tổng riêng của sóng vuông, tổng của hàm theta, biến đổi Fourier nhanh và phương trình nhiệt trên một khoảng dài. Các chương trình nằm trong thư mục `examples/N8` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số của chúng với các giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có chuỗi Fourier trên đường tròn, biến đổi Fourier trên $\mathbb{R}^n$ cùng phép nghịch đảo, và công thức tổng Poisson. Nó cũng có không gian Schwartz, các phân bố ôn hòa và đối ngẫu Pontryagin. Nhiều định nghĩa và định lý của cuốn sách này được gắn với tên của chúng trong Mathlib, và mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng dài hoặc cần các công cụ của các cuốn sách về sau. Định lý Carleson, nói rằng chuỗi Fourier của một hàm thuộc $L^2$ hội tụ hầu khắp nơi, là một trong số đó. Văn bản đánh dấu từng định lý như vậy, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các ví dụ. Bảy chương kết thúc bằng một mục Liên kết, đó là các Mục 2.9, 4.8, 5.8, 7.7, 9.8, 10.8 và 12.7. Mục đó cho thấy chương gặp một cuốn sách ngoài bao đóng ở đâu. Các cuốn đó là N4 Phương trình vi phân thường, N10 Hệ động lực, P3 Lý thuyết xác suất, C1 Giải tích số và A8 Biểu diễn của nhóm hữu hạn. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gập sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy tính toán trước khi đọc một định lý. Năm hàm quay lại trong suốt cuốn sách.

- Sóng vuông $\operatorname{sign}\theta$ trên $(-\pi, \pi)$. Các hệ số của nó là $2/(\pi i n)$ với $n$ lẻ và 0 với $n$ chẵn. Chúng giảm như $1/n$, giống các hệ số của một hàm có bước nhảy. Các tổng riêng của nó vượt quá gần bước nhảy khoảng 9 phần trăm độ lớn bước nhảy.
- Sóng tam giác $|\theta|$ trên $[-\pi, \pi]$. Các hệ số của nó là $\pi/2$ với $n = 0$, $-2/(\pi n^2)$ với $n$ lẻ và 0 với các $n$ chẵn còn lại. Chuỗi của nó hội tụ đều. Tại $\theta = 0$ nó cho $\sum_{k \text{ odd}} 1/k^2 = \pi^2/8$, và đẳng thức Parseval cho $\sum 1/n^4 = \pi^4/90 \approx 1.0823$.
- Sóng răng cưa $\theta$ trên $(-\pi, \pi)$, từ A2 và N7, Mục 2.6. Các hệ số của nó là $(-1)^n i/n$ với $n \neq 0$ và 0 với $n = 0$.
- Hàm Gauss $e^{-\pi x^2}$ trên $\mathbb{R}$. Nó là biến đổi Fourier của chính nó, và tích phân của nó bằng 1.
- Nhân Poisson $P_r(\theta) = (1 - r^2)/(1 - 2r\cos\theta + r^2)$ của N5, với $0 \le r < 1$. Các hệ số của nó là $r^{|n|}$. Trên đường thẳng, dạng $y/(\pi(x^2 + y^2))$ của nó, với $y > 0$, có biến đổi $e^{-2\pi y|\xi|}$.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các hàm đó.

Hãy xem mỗi định lý trên đường tròn hoặc trên một nhóm hữu hạn trước. Phần lớn các định lý trên $\mathbb{R}^n$ có một phiên bản trên đường tròn, nơi biến đổi là một dãy, và trên một nhóm hữu hạn, nơi nó là một tổng hữu hạn. Hãy viết phiên bản đó ra và kiểm tra nó. Văn bản cũng làm như vậy, rồi chỉ ra điều gì thay đổi trên $\mathbb{R}^n$.

Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Đỉnh của các tổng riêng của sóng vuông là 1.1823 với 5 số hạng khác không, 1.1798 với 10 và 1.1790 với 50, và nó dần tới 1.17898. Hàm theta $\vartheta(t) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 t}$ có $\vartheta(1) \approx 1.0864$, và chương trình kiểm tra giá trị này với một dạng đóng. Biến đổi Fourier nhanh trên 1024 điểm cần 5120 phép nhân, còn tổng trực tiếp cần $1024^2 = 1\,048\,576$.

## Ký hiệu

$\mathbb{T}$ là đường tròn $\mathbb{R}/2\pi\mathbb{Z}$, và một hàm trên $\mathbb{T}$ là một hàm có chu kỳ $2\pi$ trên $\mathbb{R}$. Tích phân trên $\mathbb{T}$ được lấy với độ đo $d\theta/2\pi$, để $\mathbb{T}$ có độ đo 1. N6 viết $\mathbb{T}$ cho đường tròn đơn vị trong $\mathbb{C}$, và ánh xạ $\theta \mapsto e^{i\theta}$ đồng nhất hai đường tròn đó. Với $f$ trên $\mathbb{T}$, $\hat{f}(n)$ là hệ số Fourier thứ $n$ của nó, và $S_N f$ là tổng riêng của chuỗi của nó từ $-N$ đến $N$. $D_N$, $F_N$ và $P_r$ là các nhân của Dirichlet, Fejér và Poisson. Vậy $S_N f = f * D_N$, và $F_N$ là một trung bình của các nhân $D_n$. $f * g$ là tích chập của $f$ và $g$, trên $\mathbb{T}$, trên $\mathbb{R}^n$ hoặc trên một nhóm. Với $f$ trên $\mathbb{R}^n$, $\hat{f}$ và $\mathcal{F}f$ là biến đổi Fourier của nó, và $\check{f}$ là biến đổi ngược của nó. $e(x)$ là $e^{2\pi i x}$. $\mathcal{S}(\mathbb{R}^n)$ là không gian Schwartz và $\mathcal{S}'(\mathbb{R}^n)$ là không gian các phân bố ôn hòa. $H^s$ là không gian Sobolev cấp $s$, trên $\mathbb{T}$ hoặc trên $\mathbb{R}^n$. Với một nhóm abel $G$, $\widehat{G}$ là nhóm đối ngẫu của nó.

Hai quy ước có hiệu lực trong toàn bộ sách. Trên đường tròn, các hệ số là
$$ \hat{f}(n) = \frac{1}{2\pi}\int_{-\pi}^{\pi} f(\theta)\,e^{-in\theta}\,d\theta , $$
và trên $\mathbb{R}^n$, biến đổi và biến đổi ngược của nó là
$$ \hat{f}(\xi) = \int_{\mathbb{R}^n} f(x)\,e^{-2\pi i x \cdot \xi}\,dx , \qquad f(x) = \int_{\mathbb{R}^n} \hat{f}(\xi)\,e^{2\pi i x \cdot \xi}\,d\xi . $$
Với quy ước thứ hai, $e^{-\pi x^2}$ là biến đổi của chính nó, và công thức nghịch đảo không có hằng số. Mathlib dùng cùng quy ước này. N5, Mục 6.5 thì dùng nhân $e^{-i\xi x}$ trên $\mathbb{R}$. Tích phân $\int f(x)\,e^{-i\xi x}\,dx$ của nó là $\hat{f}(\xi/2\pi)$ trong sách này.

Một số chữ cái có nghĩa khác trong các cuốn sách trước. N5 viết $\theta$ cho hàm theta, còn sách này viết $\vartheta$, vì $\theta$ là góc trên đường tròn. Ở đây $H^s$ là một không gian Sobolev, trong khi N6 viết $\mathcal{H}^s$ cho độ đo Hausdorff. $H$ là biến đổi Hilbert. Nhân nhiệt là $H_t$ trên đường tròn trong Chương 4 và là $K_t$ trên $\mathbb{R}^n$ trong Chương 12. Một tham chiếu như “N6, Mục 8.6” chỉ tới một mục của N6. Một phát biểu được đánh số của một cuốn sách trước được trích dẫn theo cùng cách, với tên cuốn sách đứng trước, như “N5, Mệnh đề” và số của nó.

## Bốn phần

Phần I, các Chương 1 đến 4, nói về chuỗi Fourier. Chương 1 tính các hệ số, đọc độ trơn từ tốc độ giảm của chúng và chứng minh bổ đề Riemann-Lebesgue. Chương 2 hỏi khi nào chuỗi hội tụ tại một điểm. Nó gặp các nhân của Dirichlet, Fejér và Poisson, hiện tượng Gibbs, và một hàm liên tục có chuỗi phân kỳ. Chương 3 cho đẳng thức Parseval, các không gian Sobolev trên đường tròn và các độ đo trên đường tròn. Chương 4 đưa chuỗi vào ứng dụng cho bất đẳng thức đẳng chu, định lý phân bố đều của Weyl và phương trình nhiệt trên đường tròn. Phần II, các Chương 5 đến 8, nói về biến đổi Fourier trên $\mathbb{R}^n$. Chương 5 xây dựng nó và chứng minh công thức nghịch đảo trên không gian Schwartz. Chương 6 chứng minh định lý Plancherel và gặp các hàm Hermite và biến đổi Hilbert. Chương 7 chứng minh công thức tổng Poisson, cùng hàm theta và định lý lấy mẫu. Chương 8 mở rộng biến đổi lên các phân bố ôn hòa và chứng minh cột mốc. Phần III, các Chương 9 và 10, nói về các nhóm. Chương 9 cho biến đổi trên một nhóm abel hữu hạn và biến đổi Fourier nhanh. Chương 10 biến chuỗi, biến đổi trên $\mathbb{R}^n$ và biến đổi hữu hạn thành các trường hợp của một biến đổi duy nhất, và chứng minh đối ngẫu Pontryagin. Phần IV, các Chương 11 và 12, nói về tính bất định và các phương trình. Chương 11 chứng minh rằng một hàm và biến đổi của nó không thể cùng nhỏ. Chương 12 giải các phương trình nhiệt, sóng, Laplace và Schrödinger trên $\mathbb{R}^n$.

## Các lộ trình đọc

Bạn có thể đọc sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình sau phần cốt lõi dẫn tới một nhóm các cuốn sách về sau. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:n8-chapter-graph kiểm tra điều này theo từng mục.

- Phần cốt lõi, cho mọi người đọc: các Chương 1, 2, 3, 5 và 6.
- Lộ trình tới N9 Phương trình đạo hàm riêng và N11 Phương trình eliptic: phần cốt lõi, rồi các Mục 4.1, 4.5 và 4.6, các Mục 7.1 đến 7.3, và các Chương 8 và 12.
- Lộ trình tới N12 Lý thuyết phổ và N13 Giải tích điều hòa: phần cốt lõi, rồi các Mục 4.1, 4.5 và 4.6, các Mục 7.1 đến 7.3 và 7.6, và Chương 8. Sau đó là các Mục 9.1 đến 9.3 và các Chương 10 và 11.
- Lộ trình tới C6 Xử lý tín hiệu: phần cốt lõi, rồi các Mục 4.1, 4.5 và 4.6, và các Mục 7.1 đến 7.3 và 7.6. Sau đó là Chương 9 và các Mục 11.1, 11.2 và 11.7.
- Lộ trình tới D8 Tổ hợp cộng tính: Chương 1, các Mục 2.1 đến 2.6, Chương 3, Mục 4.4, Chương 9 và Mục 11.6.
- Một khóa học một học kỳ: các Chương 1 đến 3, các Mục 4.1 đến 4.6, các Chương 5 và 6, và các Mục 7.1 đến 7.4 và 8.1 đến 8.5. Chương 9 có thể dùng làm một đồ án.
