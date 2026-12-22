---
title: "Cách dùng cuốn sách này"
source: content/N12-spectral-theory/00-front/01-n12-how-to-use.md
source_hash: "9ba63707"
translator: agent
reviewed_by: ""
---

Ba toán tử trông đơn giản, và mỗi toán tử phá vỡ một quy tắc của đại số tuyến tính hữu hạn chiều.

Toán tử thứ nhất là toán tử vị trí: nhân một hàm $f$ trong $L^2(\mathbb{R})$ với $x$. Nó đối xứng, $\langle g, xf \rangle = \langle xg, f \rangle$, nên đáng lẽ nó có một cơ sở gồm các vectơ riêng. Nó không có vectơ riêng nào cả, vì $xf = \lambda f$ buộc $f = 0$ ở ngoài điểm $\lambda$. Nó cũng không xác định trên mọi hàm: $xf$ không thuộc $L^2$ với $f = 1/(1 + |x|)$.

Toán tử thứ hai là động lượng trên một khoảng, $-i\,du/dx$ trên $L^2(0, 1)$. Trên các hàm trơn triệt tiêu ở gần cả hai đầu, nó đối xứng. Thêm điều kiện $u(1) = e^{i\theta}u(0)$ với một số $\theta$, và bạn được một toán tử với các trị riêng $\theta + 2\pi k$, $k \in \mathbb{Z}$. Mỗi $\theta$ cho một phổ khác, và không có gì trong công thức $-i\,d/dx$ nói phổ nào là của động lượng.

Toán tử thứ ba là năng lượng của nguyên tử hiđrô, $-\Delta - 1/|x|$ trên $L^2(\mathbb{R}^3)$ theo các đơn vị thích hợp. Nó có các trị riêng $-1/(4n^2)$ với $n = 1, 2, 3, \ldots$, và chúng cho các vạch của quang phổ hiđrô. Nó cũng có cả nửa đường thẳng $[0, \infty)$ trong phổ của nó, mà không có trị riêng nào ở đó. Electron hoặc bị giữ lại, hoặc bay đi.

Cột mốc của cuốn sách này giải thích cả ba. Mọi toán tử tự liên hợp, bị chặn hay không, là một toán tử nhân trong một không gian $L^2$ thích hợp: đây là định lý phổ cho các toán tử tự liên hợp không bị chặn. Với nó, các hàm của một toán tử như $e^{-itH}$ có nghĩa, và định lý Stone nói rằng mọi nhóm liên tục mạnh gồm các toán tử unita đều có dạng này. @fig:n12-chapter-graph cho thấy mười hai chương của cuốn sách trong năm phần và chúng phụ thuộc vào nhau như thế nào.

::: figure fig:n12-chapter-graph {fig=n12-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Các Chương 1 đến 5, được tô nền, chứa chứng minh của cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương có một đường mũi tên dẫn tới nó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây tính đến điều này. Chỉ những mũi tên mà không đường mũi tên nào khác cho ra mới được vẽ.
:::

## Vì sao nên đọc

Trong cơ học lượng tử, một trạng thái là một vectơ đơn vị của một không gian Hilbert, và một đại lượng quan sát được như năng lượng, vị trí hay động lượng là một toán tử tự liên hợp. Các giá trị có thể có của một phép đo tạo thành phổ của toán tử, và sự tiến hóa theo thời gian là $e^{-itH}$ với năng lượng $H$. Trong lý thuyết phương trình đạo hàm riêng, cũng các toán tử đó xuất hiện dưới dạng $-\Delta$ với một điều kiện biên, dưới dạng $-\Delta + V$, và là các toán tử sinh của phương trình nhiệt và phương trình sóng. Không toán tử nào trong số này bị chặn, và định lý phổ cho các toán tử compact của N7 không áp dụng được cho chúng.

Cuốn sách này đưa ra lý thuyết áp dụng được. Nó cho thấy cách quyết định một toán tử cho bằng một công thức có tự liên hợp không, và cần làm gì khi nó không tự liên hợp. Nó chứng minh định lý phổ và dùng định lý đó để định nghĩa các hàm của một toán tử. Nó dựng các toán tử từ các năng lượng, theo dõi các trị riêng dưới các nhiễu loạn, và định vị phổ bằng các dãy Weyl và nguyên lý min-max. Ba chương cuối dùng tất cả những điều này cho dao động tử điều hòa và nguyên tử hiđrô, cho các trị riêng của một cái trống, và cho một hạt bị một thế tán xạ.

Khi đọc xong cuốn sách, bạn có thể:

- quyết định một toán tử cho bằng một công thức và một miền xác định có đóng, đối xứng hay tự liên hợp không, bao đóng của nó có tự liên hợp không, và tìm các mở rộng tự liên hợp của nó;
- phát biểu và dùng định lý phổ cho các toán tử tự liên hợp bị chặn và không bị chặn, cả với một độ đo giá trị phép chiếu lẫn với một toán tử nhân;
- tính $f(A)$ với một hàm Borel $f$, và độ đo phổ của một vectơ, cho các ví dụ chuẩn;
- đi từ các nhóm unita liên tục mạnh đến các toán tử sinh của chúng và ngược lại, bằng định lý Stone;
- dựng một toán tử tự liên hợp từ một dạng toàn phương, và nói riêng là toán tử Laplace Dirichlet của một tập mở bất kỳ;
- chứng minh rằng một toán tử Schrödinger là tự liên hợp bằng các định lý của Kato và Rellich và định lý KLMN, và theo dõi một trị riêng cô lập dưới một nhiễu loạn;
- tìm phổ cốt yếu bằng các dãy Weyl và định lý Weyl, và chặn các trị riêng từ trên và từ dưới bằng nguyên lý min-max;
- tìm phổ của dao động tử điều hòa và của nguyên tử hiđrô;
- làm việc với các lớp Schatten, đếm các trạng thái liên kết, và chứng minh luật Weyl từ vết nhiệt;
- chứng minh rằng các toán tử sóng tồn tại, và tính sự phản xạ và truyền qua của một thế trên đường thẳng.

## Cuốn sách này dành cho ai

Sách dành cho sinh viên năm thứ nhất của một chương trình sau đại học đã học xong N8 Giải tích Fourier. Sách cũng dành cho người lớn tự học. C14 Cơ học lượng tử, N14 Đại số toán tử, N47 Toán tử Schrödinger ngẫu nhiên và tựa tuần hoàn và T11 Dạng tự đẳng cấu bắt đầu từ nó.

Bạn không cần vật lý. Mỗi từ của vật lý được giải thích khi nó xuất hiện lần đầu, và vật lý chỉ tạo động cơ cho các câu hỏi. Bạn cần các phần sau đây của các cuốn sách trước.

- Từ N8: định lý Plancherel và các hàm Hermite của Chương 6, các không gian Sobolev $H^s(\mathbb{R}^n)$ của Mục 8.7, dao động tử của Mục 11.3. Cũng cần các nhân tử, các phương trình nhiệt và Schrödinger và chặn phân tán của Chương 12. Lộ trình của N8 tới N12 chứa tất cả.
- Từ N7: các không gian Hilbert và định lý Lax-Milgram (Chương 2), các toán tử đóng và định lý đồ thị đóng (Chương 5), và phổ của một toán tử bị chặn (Chương 8). Sau đó là các toán tử Fredholm (Chương 9), các toán tử compact tự liên hợp, các toán tử Hilbert-Schmidt và lớp vết (Chương 10), và phép tính hàm liên tục (Chương 11).
- Từ N6: tích phân, các định lý hội tụ, định lý Fubini, các không gian $L^p$ cùng các tập compact trong chúng, định lý Radon-Nikodym và định lý biểu diễn Riesz cho các độ đo.
- Từ N5: công thức tích phân Cauchy và định lý thặng dư. Từ N3: các định lý của Weierstrass và của Stone và Weierstrass, và định lý của Picard và Lindelöf.
- Từ A2: định lý phổ cho các ma trận chuẩn tắc và định lý của Courant và Fischer.

Bao đóng của cuốn sách này còn chứa A1, F1, F3, G1, N1 và N2, cùng các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:n12-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải. Thông thường bài toán là một toán tử mà với nó khẳng định hiển nhiên là sai.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng.
4. Các mục. Mỗi khẳng định trừu tượng trước hết được thấy trên một toán tử mà bạn có thể viết ra: một toán tử nhân, đạo hàm trên một khoảng, hoặc $-\Delta$ qua biến đổi Fourier. Sau đó đến các định nghĩa, các định lý với chứng minh đầy đủ, và thêm các ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình bằng ngôn ngữ Go. Ví dụ là quá trình Lanczos cho một độ đo phổ, phương pháp tách bước cho phương trình Schrödinger, các phần tử hữu hạn cho các trị riêng của một cái trống, và các ma trận truyền cho sự tán xạ trên đường thẳng. Các chương trình nằm trong thư mục `examples/N12` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng với các giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có các ánh xạ tuyến tính bộ phận cùng toán tử liên hợp của chúng, phổ trong một C*-đại số, phép tính hàm liên tục và định lý phổ trong số chiều hữu hạn. Nó không có định lý phổ nào cho các toán tử không bị chặn, nên phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. F1, Chương 12 dạy cách đọc Lean.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần những công cụ khác hoặc cần cả một cuốn sách riêng. Định lý của Stone và von Neumann về các hệ thức giao hoán và tính đầy đủ tiệm cận của các toán tử sóng là hai định lý như vậy. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Năm chương kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chỗ chương gặp một cuốn sách ngoài bao đóng. Các cuốn sách đó là N4 Phương trình vi phân thường, N9 Phương trình đạo hàm riêng và N11 Phương trình eliptic. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Miền xác định của một toán tử là một phần của toán tử. Cùng công thức $-d^2/dx^2$ trên các miền xác định khác nhau cho các toán tử với các phổ khác nhau, và phần lớn lỗi trong môn này đến từ một miền xác định bị quên. Khi bạn đọc một khẳng định về một toán tử, hãy đặt ba câu hỏi.

Thứ nhất, miền xác định là gì? Văn bản không bao giờ viết “toán tử $-d^2/dx^2$” mà thiếu nó, và mỗi ví dụ nói nó lấy miền xác định nào.

Thứ hai, khẳng định nói gì cho một toán tử nhân? Theo định lý phổ, mọi toán tử tự liên hợp là một toán tử như vậy, và với $M_g$ trên $L^2(X, \mu)$ phần lớn các khẳng định trở thành khẳng định về hàm $g$. Nếu bạn chứng minh được khẳng định cho $M_g$, thường là bạn hiểu nó.

Thứ ba, nó nói gì cho một ma trận? Nhiều định lý của cuốn sách là các định lý của đại số tuyến tính vẫn còn đúng trong số chiều vô hạn, và một số thì không. Sự khác biệt thường chính là điều quan trọng nhất.

Một vài toán tử trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Phép nhân với $x$ trên $L^2(0, 1)$ và trên $L^2(\mathbb{R})$.
- Đạo hàm $-i\,d/dx$ trên một khoảng, trên một nửa đường thẳng và trên đường thẳng, với các điều kiện biên khác nhau.
- Toán tử Laplace $-\Delta$ trên $\mathbb{R}^n$, mà biến đổi Fourier biến thành phép nhân với $4\pi^2|\xi|^2$.
- Dao động tử điều hòa $-d^2/dx^2 + x^2$, với các trị riêng $1, 3, 5, \ldots$ và các hàm Hermite.
- Giếng thế $-d^2/dx^2 - 2\operatorname{sech}^2 x$, với một trị riêng $-1$ và không có phản xạ ở năng lượng nào.
- Nguyên tử hiđrô $-\Delta - 1/|x|$ trên $L^2(\mathbb{R}^3)$.

## Ký hiệu

$\mathcal{H}$ là một không gian Hilbert phức khả ly, và tích trong $\langle x, y \rangle$ của nó tuyến tính theo $y$ và tuyến tính liên hợp theo $x$, như trong N7. Một toán tử $A$ đi cùng miền xác định $D(A)$ của nó, một không gian con của $\mathcal{H}$; $\operatorname{ran} A$ là ảnh của nó và $\ker A$ là hạt nhân của nó. $A \subset B$ nói rằng $B$ mở rộng $A$. $\bar{A}$ là bao đóng và $A^*$ là toán tử liên hợp. $T$ là một toán tử bị chặn, như trong N7.

Phổ là $\sigma(A)$ và tập giải là $\rho(A)$. Giải thức là $R(z) = (z - A)^{-1}$, với dấu của N7. Phổ điểm, phổ rời rạc và phổ cốt yếu là $\sigma_p(A)$, $\sigma_d(A)$ và $\sigma_{ess}(A)$. Độ đo giá trị phép chiếu của một toán tử tự liên hợp $A$ là $E$, nên $A = \int \lambda \, dE(\lambda)$, và độ đo phổ của một vectơ $x$ là $\mu_x(\Omega) = \langle x, E(\Omega)x \rangle$. Nhóm unita với toán tử sinh $A$ là $U(t) = e^{itA}$. Nhóm Schrödinger của một năng lượng $H$ là $e^{-itH}$.

$-\Delta$ là toán tử Laplace trên $H^2(\mathbb{R}^n)$, với dấu làm cho nó dương, và $-\Delta_U$ là toán tử Laplace Dirichlet của một tập mở $U$. $H_0 = -\Delta$ và $H = -\Delta + V$ là năng lượng tự do và năng lượng toàn phần. $H$ không bao giờ là một không gian Hilbert, vì không gian đó luôn là $\mathcal{H}$. Một dạng là $q$, miền xác định của nó là $Q(q)$, và $N(\lambda, A)$ là số trị riêng của $A$ nhỏ hơn $\lambda$. Các giá trị kỳ dị của một toán tử compact là $s_n(A)$, và $S_p$ là lớp Schatten.

Biến đổi Fourier là biến đổi của N8, với $e^{-2\pi i x \cdot \xi}$ trong tích phân, nên $-\Delta$ là phép nhân với $4\pi^2|\xi|^2$. Dao động tử của N8 là $-d^2/dx^2 + 4\pi^2x^2$; cuốn sách này dùng $-d^2/dx^2 + x^2$, và Mục 10.2 cho phép đổi tỉ lệ. Một tham chiếu như “N7, Mục 10.3” chỉ đến một mục của N7.

## Năm phần

Phần I, các Chương 1 và 2, nói về các toán tử không bị chặn. Chương 1 định nghĩa các toán tử có miền xác định, các toán tử đóng và đóng hóa được, và phổ của chúng, có thể rỗng hoặc là toàn bộ $\mathbb{C}$. Chương 2 định nghĩa toán tử liên hợp và tính tự liên hợp, đưa ra các tiêu chuẩn quyết định tính chất này, và tìm mọi mở rộng tự liên hợp của một toán tử đối xứng bằng các chỉ số khuyết của von Neumann.

Phần II, các Chương 3 đến 5, chứng minh cột mốc. Chương 3 chứng minh định lý phổ cho các toán tử tự liên hợp bị chặn, với các độ đo giá trị phép chiếu và dạng toán tử nhân, và chia phổ thành ba loại. Chương 4 mở rộng định lý tới các toán tử không bị chặn qua phép biến đổi Cayley. Chương 5 xây dựng phép tính hàm, chứng minh định lý Stone, và nghiên cứu dáng điệu của $e^{-itH}$ sau thời gian dài.

Phần III, các Chương 6 và 7, dựng các toán tử và gây nhiễu loạn cho chúng. Chương 6 dựng các toán tử tự liên hợp từ các dạng toàn phương, với mở rộng Friedrichs và toán tử Laplace Dirichlet của một tập mở bất kỳ. Chương 7 chứng minh định lý của Kato và Rellich và định lý Kato cho nguyên tử hiđrô, và theo dõi các trị riêng qua các nhiễu loạn giải tích.

Phần IV, các Chương 8 và 9, định vị phổ. Chương 8 tách phổ rời rạc khỏi phổ cốt yếu, chứng minh định lý Weyl rằng các nhiễu loạn compact không thay đổi phổ cốt yếu, và tìm các dải của các toán tử tuần hoàn. Chương 9 chứng minh nguyên lý min-max và dùng nó cho các chặn từ trên và từ dưới.

Phần V, các Chương 10 đến 12, áp dụng lý thuyết. Chương 10 giải dao động tử điều hòa và nguyên tử hiđrô. Chương 11 phát triển các lớp Schatten và chứng minh luật Weyl cho các trị riêng của toán tử Laplace Dirichlet từ vết nhiệt. Chương 12 định nghĩa các toán tử sóng, chứng minh rằng chúng tồn tại với các thế tầm ngắn, và tính sự tán xạ trên đường thẳng.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:n12-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: Chương 1, các Mục 2.1 đến 2.5, 3.1 đến 3.5 và 3.7, Chương 4, và các Mục 5.1 đến 5.4.
- Lộ trình tới C14 Cơ học lượng tử: các Chương 1 đến 5, 10 và 12. Trong các chương khác, các Mục 6.1 đến 6.4, 7.1 đến 7.4, 8.1 đến 8.5, 9.1 và 9.2.
- Lộ trình tới N14 Đại số toán tử: các Chương 1 đến 3, và các Mục 4.1 đến 4.5 và 5.1 đến 5.3.
- Lộ trình tới N47 Toán tử Schrödinger ngẫu nhiên và tựa tuần hoàn: các Chương 1 đến 5 và 8. Trong các chương khác, các Mục 6.1 đến 6.5, 7.1 đến 7.4, 7.8, 9.1 đến 9.3 và 11.1 đến 11.5.
- Lộ trình tới T11 Dạng tự đẳng cấu: các Chương 1 đến 4. Trong các chương khác, các Mục 5.1, 5.2, 6.1 đến 6.7, 8.1 đến 8.4, 9.1 đến 9.4, 11.6 và 11.7.
- Lộ trình tới C10 Phương trình đạo hàm riêng số và N32 Tính chính quy của phương trình eliptic và parabolic phi tuyến: các Chương 1 và 6. Trong các chương khác, các Mục 2.1 đến 2.5, 3.1 đến 3.5, 3.7, 4.1 đến 4.4, 4.7, 5.1 và 5.2. Sau đó là các Mục 8.2, 9.1 đến 9.5 và 9.7.
- Một khóa học một học kỳ: các Chương 1 đến 6, và các Mục 8.1 đến 8.4 và 9.1 đến 9.4.
