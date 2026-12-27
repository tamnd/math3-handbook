---
title: "Cách dùng cuốn sách này"
source: content/N12-spectral-theory/00-front/01-n12-how-to-use.md
source_hash: "34ed43bb"
translator: agent
reviewed_by: ""
---

Ba toán tử trông đơn giản, và mỗi toán tử phá vỡ một quy tắc của đại số tuyến tính hữu hạn chiều.

Toán tử thứ nhất là toán tử vị trí: nhân một hàm $f$ trong $L^2(\mathbb{R})$ với $x$. Nó đối xứng, $\langle g, xf \rangle = \langle xg, f \rangle$, nên đáng lẽ nó phải có một cơ sở gồm các vectơ riêng. Nó không có vectơ riêng nào cả, vì $xf = \lambda f$ buộc $f = 0$ ở ngoài điểm $\lambda$. Nó cũng không xác định trên mọi hàm: $xf$ không thuộc $L^2$ với $f = 1/(1 + |x|)$.

Toán tử thứ hai là động lượng trên một khoảng, $-i\,du/dx$ trên $L^2(0, 1)$. Trên các hàm trơn triệt tiêu ở gần cả hai đầu, nó đối xứng. Thêm điều kiện $u(1) = e^{i\theta}u(0)$ với một số $\theta$, và bạn được một toán tử với các trị riêng $\theta + 2\pi k$, $k \in \mathbb{Z}$. Mỗi $\theta$ trong $[0, 2\pi)$ cho một phổ khác, và không có gì trong công thức $-i\,d/dx$ nói phổ nào là của động lượng.

Toán tử thứ ba là năng lượng của nguyên tử hiđrô, $-\Delta - 1/|x|$ trên $L^2(\mathbb{R}^3)$ theo các đơn vị thích hợp. Nó có các trị riêng $-1/(4n^2)$ với $n = 1, 2, 3, \ldots$, và chúng cho các vạch của quang phổ hiđrô. Nó cũng có cả nửa đường thẳng $[0, \infty)$ trong phổ của nó, mà không có trị riêng nào ở đó. Electron hoặc bị giữ lại, hoặc bay đi.

Cột mốc của cuốn sách này giải thích cả ba. Mọi toán tử tự liên hợp, bị chặn hay không, là một toán tử nhân trong một không gian $L^2$ thích hợp: đây là định lý phổ cho các toán tử tự liên hợp không bị chặn. Nhờ định lý này, các hàm của một toán tử như $e^{-itH}$ có nghĩa, và định lý Stone nói rằng mọi nhóm liên tục mạnh gồm các toán tử unita đều có dạng này. @fig:n12-chapter-graph cho thấy mười hai chương của cuốn sách trong năm phần và chúng phụ thuộc vào nhau như thế nào.

::: figure fig:n12-chapter-graph {fig=n12-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Các Chương 1 đến 5, được tô nền, chứa chứng minh của cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng phụ thuộc vào mọi chương có một đường mũi tên dẫn tới nó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây tính đến điều này. Hình chỉ vẽ những mũi tên không suy ra được từ một đường mũi tên khác.
:::

## Vì sao nên đọc

Trong cơ học lượng tử, một trạng thái là một vectơ đơn vị của một không gian Hilbert, và một đại lượng quan sát được như năng lượng, vị trí hay động lượng là một toán tử tự liên hợp. Các giá trị có thể có của một phép đo tạo thành phổ của toán tử, và sự tiến hóa theo thời gian là $e^{-itH}$ với năng lượng $H$. Trong lý thuyết phương trình đạo hàm riêng, chính các toán tử đó xuất hiện dưới dạng $-\Delta$ với một điều kiện biên, dưới dạng $-\Delta + V$, và là các toán tử sinh của phương trình nhiệt và phương trình sóng. Không toán tử nào trong số này bị chặn, và định lý phổ cho các toán tử compact của N7 không áp dụng được cho chúng.

Cuốn sách này đưa ra lý thuyết áp dụng được. Nó chỉ ra cách xác định xem một toán tử cho bằng một công thức có tự liên hợp hay không, và cần làm gì khi nó không tự liên hợp. Nó chứng minh định lý phổ và dùng định lý đó để định nghĩa các hàm của một toán tử. Nó dựng các toán tử từ các năng lượng, theo dõi các trị riêng dưới các nhiễu loạn, và định vị phổ bằng các dãy Weyl và nguyên lý min-max. Ba chương cuối dùng tất cả những điều này cho dao động tử điều hòa và nguyên tử hiđrô, cho các trị riêng của một cái trống, và cho một hạt bị tán xạ bởi một thế.

Khi đọc xong cuốn sách, bạn có thể:

- xác định xem một toán tử cho bằng một công thức và một miền xác định có đóng, đối xứng hay tự liên hợp không, bao đóng của nó có tự liên hợp không, và tìm các mở rộng tự liên hợp của nó;
- phát biểu và dùng định lý phổ cho các toán tử tự liên hợp bị chặn và không bị chặn, cả với một độ đo giá trị phép chiếu lẫn với một toán tử nhân;
- tính $f(A)$ với một hàm Borel $f$, và độ đo phổ của một vectơ, cho các ví dụ chuẩn;
- đi từ các nhóm unita liên tục mạnh đến các toán tử sinh của chúng và ngược lại, bằng định lý Stone;
- dựng một toán tử tự liên hợp từ một dạng toàn phương, và nói riêng là toán tử Laplace Dirichlet của một tập mở bất kỳ;
- chứng minh rằng một toán tử Schrödinger là tự liên hợp bằng định lý Kato-Rellich và định lý KLMN, và theo dõi một trị riêng cô lập dưới một nhiễu loạn;
- tìm phổ cốt yếu bằng các dãy Weyl và định lý Weyl, và chặn các trị riêng từ trên và từ dưới bằng nguyên lý min-max;
- tìm phổ của dao động tử điều hòa và của nguyên tử hiđrô;
- làm việc với các lớp Schatten, đếm các trạng thái liên kết, và chứng minh định luật Weyl từ vết nhiệt;
- chứng minh rằng các toán tử sóng tồn tại, và tính sự phản xạ và truyền qua của một thế trên đường thẳng.

## Cuốn sách này dành cho ai

Sách dành cho sinh viên năm thứ nhất của một chương trình sau đại học đã học xong N8 Giải tích Fourier. Sách cũng dành cho người lớn tự học mà không theo một khóa học nào. Các quyển dự kiến C14 Cơ học lượng tử, N14 Đại số toán tử, N47 Toán tử Schrödinger ngẫu nhiên và tựa tuần hoàn và T11 Dạng tự đẳng cấu bắt đầu từ cuốn sách này.

Bạn không cần vật lý. Mọi thuật ngữ vật lý đều được giải thích khi nó xuất hiện lần đầu, và vật lý chỉ tạo động cơ cho các câu hỏi. Bạn cần các phần sau đây của các cuốn sách trước.

- Từ N8: biến đổi trên $L^1$ và không gian Schwartz của Chương 5, định lý Plancherel và các hàm Hermite của Chương 6, và hàm theta của Mục 7.4. Cũng cần các không gian Sobolev $H^s(\mathbb{R}^n)$ của Mục 8.7, và nguyên lý bất định cùng dao động tử của Chương 11. Sau đó là phương trình nhiệt, các nhân tử, phương trình Schrödinger và cận phân tán của nó, trong các Mục 12.2, 12.5 và 12.6. Lộ trình của N8 tới N12 bỏ qua Mục 7.4 và Chương 12. Hãy đọc thêm Mục 7.4 và các Mục 12.1 đến 12.3, 12.5 và 12.6, vì các Mục 12.2, 12.5 và 12.6 dựa trên các Mục 12.1 và 12.3.
- Từ N7: các không gian Hilbert và định lý Lax-Milgram (Chương 2), và các toán tử nhân và các toán tử Volterra (Chương 3). Cũng cần các toán tử đóng, định lý đồ thị đóng và nguyên lý bị chặn đều (Chương 5), và phổ của một toán tử bị chặn (Chương 8). Sau đó là các toán tử Fredholm (Chương 9), các toán tử compact tự liên hợp, nguyên lý min-max, các toán tử Hilbert-Schmidt, định lý Mercer và lớp vết (Chương 10), và phép tính hàm liên tục (Chương 11).
- Từ N6: tích phân, các định lý hội tụ, định lý Fubini, tọa độ cực và các hàm liên tục tuyệt đối. Cũng cần các không gian $L^p$ cùng các tập compact trong chúng, phân tích Lebesgue, định lý Radon-Nikodym và định lý biểu diễn Riesz cho các độ đo.
- Từ N5: định lý Cauchy và công thức tích phân Cauchy. Từ N3: định lý Weierstrass, định lý Stone-Weierstrass và định lý Picard-Lindelöf.
- Từ A2: định lý phổ cho các ma trận chuẩn tắc, phân tích cực và các giá trị kỳ dị, và định lý của Courant và Fischer cùng các bất đẳng thức Weyl.

Bao đóng của cuốn sách này còn chứa A1, F1, F3, G1, N1 và N2, cùng các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:n12-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải. Thông thường, bài toán là một toán tử mà khẳng định tưởng như hiển nhiên lại không đúng với nó.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng.
4. Các mục. Mỗi khẳng định trừu tượng trước hết được thấy trên một toán tử mà bạn có thể viết ra: một toán tử nhân, đạo hàm trên một khoảng, hoặc $-\Delta$ qua biến đổi Fourier. Sau đó đến các định nghĩa, các định lý với chứng minh đầy đủ, và thêm các ví dụ. Một chứng minh dài bắt đầu bằng phần tóm tắt các bước bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình bằng ngôn ngữ Go. Ví dụ là quá trình Lanczos cho một độ đo phổ, phương pháp tách bước cho phương trình Schrödinger, các phần tử hữu hạn cho các trị riêng của một cái trống, và các ma trận truyền cho sự tán xạ trên đường thẳng. Các chương trình nằm trong thư mục `examples/N12` của mã nguồn cuốn sách, mỗi chương một gói, với các phép kiểm thử đối chiếu các con số của chúng với các giá trị chính xác. Các gói là `unbounded`, `extensions`, `spectralmeasure`, `functionalcalculus`, `stone`, `forms`, `perturbation`, `essential`, `minmax`, `schrodinger`, `heattrace` và `scattering`, theo thứ tự này cho các Chương 1 đến 12.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có các ánh xạ tuyến tính bộ phận cùng toán tử liên hợp của chúng, phổ trong một C*-đại số, phép tính hàm liên tục và định lý phổ trong không gian hữu hạn chiều. Nó không có định lý phổ nào cho các toán tử không bị chặn, nên phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần những công cụ khác hoặc cần cả một cuốn sách riêng. Định lý của Stone và von Neumann về các hệ thức giao hoán và tính đầy đủ tiệm cận của các toán tử sóng là hai định lý như vậy. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Năm chương kết thúc bằng một mục Liên kết, cho thấy chỗ chương gặp một cuốn sách ngoài bao đóng. Mục 2.9 gặp N4 Phương trình vi phân thường, các Mục 6.9 và 9.8 gặp N11 Phương trình eliptic, và các Mục 10.10 và 11.10 gặp N9 Phương trình đạo hàm riêng. Không mục nào khác của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Miền xác định của một toán tử là một phần của toán tử. Cùng công thức $-d^2/dx^2$ trên các miền xác định khác nhau cho các toán tử với các phổ khác nhau, và phần lớn lỗi trong môn này đến từ một miền xác định bị quên. Khi bạn đọc một khẳng định về một toán tử, hãy đặt ba câu hỏi.

Thứ nhất, miền xác định là gì? Văn bản không bao giờ viết “toán tử $-d^2/dx^2$” mà thiếu nó, và mỗi ví dụ nói nó lấy miền xác định nào.

Thứ hai, khẳng định nói gì về một toán tử nhân? Theo định lý phổ, mọi toán tử tự liên hợp là một toán tử như vậy, và với $M_g$ trên $L^2(X, \mu)$ phần lớn các khẳng định trở thành khẳng định về hàm $g$. Nếu bạn chứng minh được khẳng định cho $M_g$, thường là bạn hiểu nó.

Thứ ba, nó nói gì về một ma trận? Nhiều định lý của cuốn sách là các định lý của đại số tuyến tính vẫn còn đúng trong không gian vô hạn chiều, và một số thì không. Sự khác biệt thường chính là điều quan trọng nhất.

Một vài toán tử trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Phép nhân với $x$ trên $L^2(0, 1)$ và trên $L^2(\mathbb{R})$.
- Đạo hàm $-i\,d/dx$ trên một khoảng, trên một nửa đường thẳng và trên đường thẳng, với các điều kiện biên khác nhau.
- Toán tử Laplace $-\Delta$ trên $\mathbb{R}^n$, mà biến đổi Fourier biến thành phép nhân với $4\pi^2|\xi|^2$.
- Dao động tử điều hòa $-d^2/dx^2 + x^2$, với các trị riêng $1, 3, 5, \ldots$ và các hàm Hermite.
- Giếng thế $-d^2/dx^2 - 2\operatorname{sech}^2 x$, với một trị riêng $-1$ và không có phản xạ ở bất kỳ năng lượng nào.
- Nguyên tử hiđrô $-\Delta - 1/|x|$ trên $L^2(\mathbb{R}^3)$.

## Ký hiệu

Ký hiệu $\mathcal{H}$ chỉ một không gian Hilbert phức khả li, và tích trong $\langle x, y \rangle$ của nó tuyến tính theo $y$ và tuyến tính liên hợp theo $x$, như trong N7. Một toán tử $A$ đi cùng miền xác định $D(A)$ của nó, một không gian con của $\mathcal{H}$; $\operatorname{ran} A$ là ảnh của nó và $\ker A$ là hạt nhân của nó. Ký hiệu $A \subset B$ nghĩa là $B$ mở rộng $A$. Bao đóng là $\bar{A}$ và toán tử liên hợp là $A^*$. Chữ $T$ chỉ một toán tử bị chặn, như trong N7.

Phổ là $\sigma(A)$ và tập giải là $\rho(A)$. Giải thức là $R(z) = (z - A)^{-1}$, với dấu của N7. Phổ điểm, phổ rời rạc và phổ cốt yếu là $\sigma_p(A)$, $\sigma_d(A)$ và $\sigma_{ess}(A)$. Độ đo giá trị phép chiếu của một toán tử tự liên hợp $A$ là $E$, sao cho $A = \int \lambda \, dE(\lambda)$, và độ đo phổ của một vectơ $x$ là $\mu_x(\Omega) = \langle x, E(\Omega)x \rangle$. Nhóm unita với toán tử sinh $A$ là $U(t) = e^{itA}$. Nhóm Schrödinger của một năng lượng $H$ là $e^{-itH}$.

Ký hiệu $-\Delta$ chỉ toán tử Laplace trên $H^2(\mathbb{R}^n)$, với dấu làm cho nó dương, và $-\Delta_U$ là toán tử Laplace Dirichlet của một tập mở $U$. Năng lượng tự do là $H_0 = -\Delta$, và năng lượng toàn phần là $H = -\Delta + V$. Chữ $H$ không bao giờ chỉ một không gian Hilbert, vì không gian đó luôn là $\mathcal{H}$. Một dạng là $q$ và miền xác định của nó là $Q(q)$. Số $N(\lambda, A)$ là số chiều của $\operatorname{ran} E((-\infty, \lambda))$. Khi $\lambda$ không lớn hơn đáy của phổ cốt yếu, số này là số trị riêng của $A$ nhỏ hơn $\lambda$, kể cả bội. Các giá trị kỳ dị của một toán tử compact là $s_n(A)$, và $\mathcal{S}_p$ là lớp Schatten.

Biến đổi Fourier là biến đổi của N8, với $e^{-2\pi i x \cdot \xi}$ trong tích phân, nên $-\Delta$ là phép nhân với $4\pi^2|\xi|^2$. Dao động tử của N8 là $-d^2/dx^2 + 4\pi^2x^2$; cuốn sách này dùng $-d^2/dx^2 + x^2$, và Mục 10.2 nêu phép đổi tỉ lệ. Một tham chiếu như “N7, Mục 10.3” chỉ đến một mục của N7.

## Năm phần

Phần I, các Chương 1 và 2, nói về các toán tử không bị chặn. Chương 1 định nghĩa các toán tử có miền xác định, các toán tử đóng và đóng hóa được, và phổ của chúng, có thể rỗng hoặc là toàn bộ $\mathbb{C}$. Chương 2 định nghĩa toán tử liên hợp và tính tự liên hợp, đưa ra các tiêu chuẩn quyết định tính chất này, và tìm mọi mở rộng tự liên hợp của một toán tử đối xứng bằng các chỉ số khuyết của von Neumann. Chương này kết thúc bằng định lý luân phiên Weyl cho các toán tử trên một nửa đường thẳng.

Phần II, các Chương 3 đến 5, chứng minh cột mốc. Chương 3 chứng minh định lý phổ cho các toán tử tự liên hợp bị chặn, với các độ đo giá trị phép chiếu và dạng nhân, và chia phổ thành ba loại. Chương 4 mở rộng định lý tới các toán tử không bị chặn qua phép biến đổi Cayley. Chương 5 xây dựng phép tính hàm và chứng minh định lý Stone. Sau đó chương này nghiên cứu dáng điệu của $e^{-itH}$ sau thời gian dài bằng các định lý Wiener và RAGE, và chứng minh công thức tích Trotter.

Phần III, các Chương 6 và 7, dựng các toán tử và gây nhiễu loạn cho chúng. Chương 6 dựng các toán tử tự liên hợp từ các dạng toàn phương, với mở rộng Friedrichs và toán tử Laplace Dirichlet của một tập mở bất kỳ. Chương 7 chứng minh định lý của Kato và Rellich cùng định lý Kato cho nguyên tử hiđrô, và định lý KLMN cùng bất đẳng thức Hardy. Chương này theo dõi các trị riêng cô lập bằng các phép chiếu Riesz và qua các nhiễu loạn giải tích, và kết thúc bằng sự hội tụ theo nghĩa giải thức.

Phần IV, các Chương 8 và 9, định vị phổ. Chương 8 tách phổ rời rạc khỏi phổ cốt yếu, chứng minh định lý Weyl rằng các nhiễu loạn compact không làm thay đổi phổ cốt yếu, gặp các toán tử Fredholm, và tìm các dải của các toán tử tuần hoàn. Chương 9 chứng minh nguyên lý min-max và dùng nó cho phép kẹp Dirichlet và Neumann, cho các cận từ trên và từ dưới, và để đếm các trạng thái liên kết.

Phần V, các Chương 10 đến 12, áp dụng lý thuyết. Chương 10 giải dao động tử điều hòa và nguyên tử hiđrô. Chương 11 phát triển các lớp Schatten và vết, chứng minh nguyên lý Birman-Schwinger, và chứng minh định luật Weyl cho các trị riêng của toán tử Laplace Dirichlet từ vết nhiệt. Chương 12 định nghĩa các toán tử sóng, chứng minh rằng chúng tồn tại với các thế tầm ngắn, tính sự tán xạ trên đường thẳng, và gặp các cộng hưởng.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:n12-chapter-graph kiểm tra điều này theo từng mục. Một số ví dụ dẫn trước một kết quả ở phần sau và nói rõ điều đó. Chẳng hạn, ví dụ về một giếng thế có một trạng thái liên kết ở Mục 5.6 dẫn hai sự kiện của Chương 12. Việc dẫn trước như vậy không tính là dùng. Khi một lộ trình có cả một chương, nó không gồm mục Liên kết của chương đó, và bạn có thể thêm mục này hoặc bỏ qua.

- Cột mốc: Chương 1, các Mục 2.1 đến 2.5 và 3.1 đến 3.7, Chương 4, và các Mục 5.1 đến 5.4.
- Lộ trình tới quyển dự kiến C14 Cơ học lượng tử: các Chương 1 đến 5, 7, 8, 10 và 12. Trong các chương khác, các Mục 6.1 đến 6.5, 9.1 đến 9.3 và 9.6.
- Lộ trình tới quyển dự kiến N14 Đại số toán tử: các Chương 1 đến 3, và các Mục 4.1 đến 4.7 và 5.1 đến 5.4.
- Lộ trình tới quyển dự kiến N47 Toán tử Schrödinger ngẫu nhiên và tựa tuần hoàn: các Chương 1 đến 5, 7 và 8. Trong các chương khác, các Mục 6.1 đến 6.5, 9.1 đến 9.3 và 11.1 đến 11.5.
- Lộ trình tới quyển dự kiến T11 Dạng tự đẳng cấu: các Chương 1 đến 4. Trong các chương khác, các Mục 5.1 đến 5.3, 5.6, 6.1 đến 6.7, 7.1 đến 7.7, 7.9, 8.1 đến 8.6, 9.1 đến 9.4, 11.1 đến 11.3, 11.6 và 11.7.
- Lộ trình tới các quyển dự kiến C10 Phương trình đạo hàm riêng số và N32 Tính chính quy của phương trình eliptic và parabolic phi tuyến: các Chương 1, 4 và 6. Trong các chương khác, các Mục 2.1 đến 2.6, 3.1 đến 3.7, 5.1 đến 5.3, 5.6, 7.1 đến 7.7, 7.9, 8.1 đến 8.6, 9.1 đến 9.5 và 9.7.
- Một khóa học một học kỳ: các Chương 1 đến 6, và các Mục 7.1 đến 7.4 và 8.1 đến 8.5. Nguyên lý min-max của Chương 9 cần thêm các mục khác của các Chương 7 và 8, vì Mục 9.1 bắt đầu từ các trị riêng được tính ở Mục 7.9 và các thế giam giữ của Mục 8.6.
