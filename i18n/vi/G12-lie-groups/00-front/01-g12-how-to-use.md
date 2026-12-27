---
title: "Cách dùng cuốn sách này"
source: content/G12-lie-groups/00-front/01-g12-how-to-use.md
source_hash: "c00f58e6"
translator: agent
reviewed_by: ""
---

Hãy xoay một quả bóng quanh tâm của nó. Các vị trí của nó tạo thành nhóm $SO(3)$, vì hai phép xoay nối tiếp nhau lại là một phép xoay. Các vị trí cũng tạo thành một không gian. Ở gần mỗi vị trí, ba con số mô tả các vị trí khác, không thiếu vị trí nào, và luôn có một đường đi từ vị trí này đến vị trí kia. Tích của hai phép xoay phụ thuộc trơn vào cả hai. Những không gian nào khác cũng là nhóm theo cách này?

Trong số chiều 1 chỉ có đường tròn, và trong số chiều 2 chỉ có mặt xuyến. Trong số chiều 3 có ba không gian. Đó là xuyến $T^3$, nhóm $SO(3)$, và nhóm $SU(2)$, có không gian là mặt cầu $S^3$. Các số chiều 4 và 5 đều có bốn nhóm như vậy, và số chiều 6 có tám nhóm. Danh sách của bạn có thể thiếu một nhóm mà chưa ai nghĩ đến. Làm sao bạn biết chắc là nó không thiếu?

Câu trả lời là một hình mà bạn có thể vẽ bằng bút chì. Mỗi nhóm Lie compact liên thông chứa một xuyến lớn nhất, và xuyến đó cho một dàn, tức là một mẫu điểm đều đặn. Trong dàn có một tập hữu hạn các vectơ, gọi là các nghiệm. Dàn, các nghiệm và các vectơ đối ngẫu của chúng xác định nhóm. Mỗi hình như vậy thỏa mãn vài quy tắc ngắn thì đến từ một nhóm. Vậy một câu hỏi về các không gian cong trở thành một câu hỏi về các tập hữu hạn vectơ.

Cũng hình đó liệt kê mọi cách mà nhóm tác động bằng các ma trận lên một không gian vectơ phức. Với $SU(2)$, có một tác động bất khả quy trong mỗi số chiều $d = 1, 2, 3, \dots$. Một phần tử có các trị riêng $e^{it}$ và $e^{-it}$ tác động ở đó với vết $\sin(dt)/\sin t$. Hermann Weyl đã tìm ra công thức thay thế các phân số này cho mỗi nhóm compact liên thông. Phép phân loại và công thức Weyl là cột mốc của cuốn sách này. @fig:g12-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:g12-chapter-graph {fig=g12-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 1 đến 10 được tô nền, và chúng chứa chứng minh của cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương mà từ đó có một đường mũi tên đến nó. Hình chỉ vẽ các mũi tên mà không đường mũi tên nào khác cho được. Trong các Chương 6 đến 10, Chương 11 chỉ dùng các Mục 8.1 đến 8.5 và 10.4, và các mục này không dùng gì của các Chương 6, 7 và 9. Vậy bạn có thể đi từ Chương 5 qua sáu mục này đến Chương 11. Chương 12 chỉ dùng các Chương 1, 2, 3 và 5.
:::

## Vì sao nên đọc

Một phép đối xứng của một hình, của một phương trình hay của một định luật vật lý là một phần tử của một nhóm. Khi các phép đối xứng có thể thay đổi từng chút một, nhóm đó là một nhóm Lie. Các phép quay của không gian, các phép biến đổi của thuyết tương đối hẹp và các ma trận unita của cơ học lượng tử là các ví dụ. Sophus Lie thấy rằng một nhóm như vậy gần như được xác định bởi không gian tiếp xúc của nó tại phần tử đơn vị, cùng với một móc. Điều này biến các câu hỏi về một không gian cong thành đại số tuyến tính.

Câu hỏi thứ nhất của cuốn sách là đại số Lie biết được bao nhiêu về nhóm. Nó biết tích ở gần phần tử đơn vị, qua một chuỗi tường minh gồm các móc. Nó không biết một đường đóng trong nhóm có thể co lại thành một điểm hay không. Hai điều này cùng nhau cho một câu trả lời đầy đủ.

Câu hỏi thứ hai là một nhóm tác động lên các vectơ thế nào. Với một nhóm compact, bạn có thể lấy trung bình trên toàn nhóm. Khi đó mỗi biểu diễn tách thành các biểu diễn bất khả quy, và mỗi hàm liên tục trên nhóm là một giới hạn của các tổng gồm các hệ số ma trận của chúng. Đây lại là chuỗi Fourier, với các ma trận thay cho các số $e^{int}$.

Khi học xong cuốn sách, bạn có thể:

- tìm đại số Lie, số chiều, các thành phần và tâm của một nhóm ma trận;
- nhân hai hàm mũ bằng công thức Baker, Campbell và Hausdorff, và nói sai số lớn bao nhiêu;
- quyết định khi nào một nhóm con là một nhóm Lie và khi nào một thương là một đa tạp;
- tính các nhóm cơ bản của các nhóm cổ điển;
- đi từ một ánh xạ giữa các đại số Lie đến một ánh xạ giữa các nhóm, và nói khi nào điều này không thể làm được;
- lấy tích phân trên một nhóm, tìm hàm modula của nó, và chọn một phép quay ngẫu nhiên theo phân phối đều;
- tách một biểu diễn của $SU(2)$ hay $SO(3)$ thành các biểu diễn bất khả quy bằng đặc trưng;
- khai triển một hàm trên một nhóm compact theo các hệ số ma trận, và dùng khai triển đó để nghiên cứu một bước ngẫu nhiên;
- tìm một xuyến tối đại, các nghiệm và nhóm Weyl của một nhóm compact;
- tính các đặc trưng và các số chiều bằng các công thức Weyl;
- đọc ra một nhóm compact từ dữ liệu nghiệm của nó, và liệt kê mọi nhóm compact liên thông có một đại số Lie đã cho;
- phân tích một ma trận bằng các phân tích Cartan, Iwasawa và Bruhat;
- quyết định khi nào một tập các dàn trong $\mathbb{R}^n$ có bao đóng compact, và chứng minh rằng $SL(n, \mathbb{Z})$ có đối thể tích hữu hạn trong $SL(n, \mathbb{R})$.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã biết đa tạp, phủ, đại số Lie nửa đơn và toán tử compact. Sách cũng dành cho người lớn tự học. Từ cuốn này bắt đầu N26 Giải tích điều hòa trừu tượng, N42 Lý thuyết ergodic trơn và tính cứng, T11 Dạng tự đẳng cấu, C16 Lý thuyết trường lượng tử và X8 Động lực học thuần nhất.

Bạn không cần hình học Riemann, hình học đại số hay các biểu diễn của nhóm hữu hạn. Bạn cần các phần sau của những cuốn trước.

- Từ G4 Đa tạp: các Chương 1 đến 5, 8, 9, 11 và 12, và các Mục 10.5 và 10.6 về bậc của ánh xạ. Được dùng nhiều nhất là Chương 12, về các nhóm Lie.
- Từ G5 Tôpô đại số: các Chương 1, 2 và 4. Chúng cho nhóm cơ bản, các phủ và phủ phổ dụng.
- Từ A9 Đại số Lie: cả mười hai chương. Các Chương 1 đến 6 được dùng ngay từ đầu, và các Chương 7 đến 12 được dùng từ Chương 8 của cuốn sách này trở đi. Cuốn sách này không chứng minh lại những gì A9 chứng minh về các nghiệm.
- Từ N6 Độ đo: các Chương 1 đến 8, 11 và 12, với định lý Fubini, phép đổi biến và các độ đo Radon.
- Từ N7 Giải tích hàm: các Chương 2, 3, 9 và 10, với định lý phổ cho các toán tử compact tự liên hợp.
- Từ N3 Giải tích thực: định lý Ascoli và định lý Stone-Weierstrass.
- Từ A2, A4 và A6: định lý phổ và phân tích cực của một ma trận, các nhóm con của $\mathbb{Z}^n$ cùng cơ sở của chúng, và bổ đề Schur.

Bao đóng của cuốn sách này cũng chứa A1, A3, F1, F3, G1, N1 và N2, và các tập phổ thông. Hãy làm bài kiểm tra @sec:g12-are-you-ready trước. Bài mất khoảng 70 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết. Phần lớn các bài toán này là về các phép quay, về các ma trận nhỏ hoặc về các con số mà bạn có thể tính.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Một ý tưởng được thấy lần đầu trên đường tròn, trên $SU(2)$ và $SO(3)$, hoặc trên nhóm các ánh xạ $x \mapsto ax + b$. Sau đó là $U(n)$ và các nhóm cổ điển khác, và nhóm tổng quát đến sau cùng. Các định lý có chứng minh đầy đủ, và một chứng minh dài bắt đầu bằng kế hoạch của nó, viết bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Ví dụ là chuỗi các móc cho một tích, một phép quay ngẫu nhiên, các đặc trưng của một nhóm compact, và vectơ ngắn nhất của một dàn. Các chương trình nằm trong thư mục `examples/G12` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng với các giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có đại số Lie của một nhóm Lie, độ đo Haar cùng hàm modula, và các hệ nghiệm. Nó chưa có ánh xạ mũ của một nhóm Lie và chưa có định lý Peter-Weyl, nên phần lớn các định lý của cuốn sách này còn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần những công cụ khác. Định lý Gleason và Yamabe về các nhóm không có nhóm con nhỏ là một định lý như vậy. Định lý Borel-Weil, ở dạng thường gặp với các lát cắt chỉnh hình, là một định lý khác. Mục 9.8 chứng minh một dạng của nó chỉ nói về các hàm trên nhóm. Định lý giá trị trung bình của Siegel trong Mục 12.6 được phát biểu cho mọi $n$ và được chứng minh cho $n = 2$. Phép phân loại trong Mục 10.6 dùng định lý Serre cho bốn kiểu ngoại lệ, và A9 phát biểu định lý đó không kèm chứng minh. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Các mục cuối của các Chương 6 và 11 cho thấy chỗ chương đó gặp một cuốn sách ngoài bao đóng. Các cuốn đó là A8 Biểu diễn của nhóm hữu hạn và G8 Hình học Riemann. Mục 12.10 cũng nhìn trước như vậy đến G30 Dàn và tính cứng. Không mục nào khác của cuốn sách này dùng một trong ba cuốn đó.

## Cách đọc

Hãy đọc với một cây bút chì, và thử mỗi mệnh đề trên một nhóm nhỏ. Một định lý về các nhóm Lie có ít nhất ba phần có thể hỏng, nên hãy hỏi ba câu.

Thứ nhất, nhóm có liên thông không? Đại số Lie chỉ thấy thành phần của phần tử đơn vị. Hai nhóm $O(3)$ và $SO(3)$ có cùng đại số Lie.

Thứ hai, nhóm có đơn liên không? Nếu có, mỗi ánh xạ giữa các đại số Lie đến từ một ánh xạ giữa các nhóm. Nhóm $SU(2)$ đơn liên còn $SO(3)$ thì không, và phần lớn các lỗi về dấu đến từ khác biệt này.

Thứ ba, nhóm có compact không? Với một nhóm compact, bạn có thể lấy trung bình, và ánh xạ mũ của một nhóm compact liên thông là toàn ánh. Cả hai điều có thể sai với $SL(2, \mathbb{R})$.

Một vài nhóm trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Đường tròn $U(1)$ và xuyến $T^n$, nơi cuốn sách trở thành lý thuyết về chuỗi Fourier và về dàn.
- $SU(2)$ và $SO(3)$, các nhóm compact liên thông không abel nhỏ nhất.
- $SU(3)$ với sáu nghiệm, nhóm đơn nhỏ nhất có hình vẽ hai chiều.
- Nhóm các ánh xạ $x \mapsto ax + b$ với $a > 0$, có các độ đo Haar trái và phải khác nhau.
- Nhóm Heisenberg gồm các ma trận tam giác $3 \times 3$ có các số một trên đường chéo, nơi chuỗi các móc dừng lại sau một móc.
- $SL(2, \mathbb{R})$, nhóm di chuyển mặt phẳng hyperbolic, và nhóm con $SL(2, \mathbb{Z})$ của nó.

## Ký hiệu

Chữ $G$ là một nhóm Lie với phần tử đơn vị $e$ và đại số Lie $\mathfrak{g}$, và mỗi mệnh đề nói rõ $G$ có liên thông hay compact hay không. Ký hiệu $G_0$ là thành phần của $e$. Chữ $H$ là một nhóm con đóng, $K$ là một nhóm compact và $T$ là một xuyến, với các đại số $\mathfrak{h}$, $\mathfrak{k}$ và $\mathfrak{t}$. Như trong G4, móc của $\mathfrak{g}$ đến từ các trường vectơ bất biến trái. Với các ma trận, móc là $XY - YX$. Ký hiệu $\mathrm{Ad}$ và $\mathrm{ad}$ là các biểu diễn phụ hợp của $G$ và của $\mathfrak{g}$.

Các sách khác nhau ở tên của các nhóm symplectic. Ở đây $Sp(n)$ là nhóm compact gồm các ma trận quaternion unita $n \times n$, nên $Sp(1)$ là $SU(2)$. Các nhóm $Sp(2n, \mathbb{R})$ và $Sp(2n, \mathbb{C})$ bảo toàn một dạng thay phiên, và con số trong tên là cỡ của ma trận.

Ký hiệu $\mu_G$ là một độ đo Haar trái trên $G$, và nó có khối lượng toàn phần bằng 1 nếu $G$ compact. Hàm modula $\Delta_G$ được định nghĩa bởi
$$ \mu_G(Ag) = \Delta_G(g)\,\mu_G(A) . $$
Một số sách viết $\Delta_G$ cho nghịch đảo của hàm này. Ký hiệu $V_m$ là biểu diễn bất khả quy của $SU(2)$ có số chiều $m + 1$, và $\chi_V$ là đặc trưng của $V$.

Các nghiệm của một nhóm compact $G$ với một xuyến tối đại $T$ nhận giá trị thực trên $i\mathfrak{t}$, như trong A9. Vậy $e^\lambda$ là đặc trưng của $T$ với $e^\lambda(\exp H) = e^{\lambda(H)}$ khi $H \in \mathfrak{t}$. Ký hiệu $X^*(T)$ là dàn các trọng $\lambda$ này, và $X_*(T)$ là dàn đối ngẫu trong $i\mathfrak{t}$. Ký hiệu $\Phi$ là tập các nghiệm, $\alpha^\vee$ là đối nghiệm của $\alpha$, $W$ là nhóm Weyl và $\rho$ là nửa tổng của các nghiệm dương. Ký hiệu $V(\lambda)$ là biểu diễn bất khả quy có trọng cao nhất $\lambda$, mà A9 viết là $L(\lambda)$.

Một tham chiếu như “A9, Mục 12.6” chỉ đến một mục của A9.

## Bốn phần

Phần I, các Chương 1 đến 4, là về một nhóm Lie và đại số Lie của nó. Chương 1 đưa ra các nhóm cổ điển, các thành phần của chúng và biểu diễn phụ hợp. Chương 2 tìm tích của hai hàm mũ từ các móc. Chương 3 chứng minh rằng mỗi nhóm con đóng là một nhóm Lie và các lớp kề của nó tạo thành một đa tạp. Chương 4 nói những ánh xạ nào và những nhóm con nào đến từ đại số.

Phần II, các Chương 5 đến 7, là về tích phân và biểu diễn. Chương 5 dựng độ đo mà một nhóm bảo toàn, và lấy trung bình trên một nhóm compact. Chương 6 tìm mọi biểu diễn của $SU(2)$ và $SO(3)$. Chương 7 chứng minh định lý Peter-Weyl, chuỗi Fourier của một nhóm compact.

Phần III, các Chương 8 đến 10, chứng minh cột mốc. Chương 8 cho thấy mọi xuyến tối đại của một nhóm compact liên thông đều liên hợp với nhau, và nó tìm các nghiệm và nhóm Weyl. Chương 9 tính tích phân trên nhóm bằng một tích phân trên xuyến, và từ đó suy ra công thức đặc trưng Weyl. Chương 10 phân loại các nhóm theo dữ liệu nghiệm của chúng, và dựng nhóm $G_2$ từ các octonion.

Phần IV, các Chương 11 và 12, rời khỏi các nhóm compact. Chương 11 phân tích một nhóm nửa đơn thành một nhóm compact, một nhóm ma trận đường chéo và một nhóm ma trận tam giác. Chương 12 nghiên cứu các nhóm con rời rạc có thương với thể tích hữu hạn. Ví dụ chính của nó là $SL(n, \mathbb{Z})$, và tiêu chuẩn Mahler nói những tập dàn nào có bao đóng compact.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:g12-chapter-graph kiểm tra điều này theo từng mục. Hai chứng minh còn dùng kết quả của một bài tập. Chứng minh trong Mục 3.7 dùng @exr:gliea-un-quotient, và chứng minh trong Mục 12.7 dùng @exr:mahl-cocompact.

- Cột mốc. Cho các Phần I và II, hãy đọc các Mục 1.1 đến 1.7, 2.1 đến 2.6, 3.1 đến 3.8, 4.1 đến 4.6 và 4.8. Tiếp tục với các Mục 5.1 đến 5.3, 5.5, 5.6, 6.1 đến 6.3, 7.1 đến 7.4 và 7.6. Cho Phần III, hãy đọc các Mục 8.1 đến 8.8, 9.1 đến 9.6 và 10.1 đến 10.7.
- Giải tích điều hòa trên các nhóm compact, không có nghiệm. Hãy đọc các Mục 1.1 đến 1.7, 2.1 đến 2.7, 3.1 đến 3.8, 4.1 đến 4.4 và 4.8. Sau đó đọc các Mục 5.1 đến 5.4, 5.6, 6.1 đến 6.4, 7.1 đến 7.6 và 7.9.
- Lộ trình đến N26 Giải tích điều hòa trừu tượng. Hãy đọc các Mục 1.1 đến 1.7, 2.1 đến 2.6, 3.1 đến 3.8, 4.1 đến 4.4, 4.8 và 5.1 đến 5.6. Sau đó đọc các Mục 6.1 đến 6.4, 6.6, 6.7, 7.1 đến 7.4, 7.6 đến 7.8, 8.1 đến 8.5, 10.4 và 11.1 đến 11.6.
- Lộ trình đến X8 Động lực học thuần nhất và G30 Dàn và tính cứng. Hãy đọc các Mục 1.1 đến 1.7, 2.1 đến 2.6, 3.1 đến 3.8 và 4.1 đến 4.4. Sau đó đọc các Mục 5.1 đến 5.6, 8.1 đến 8.5, 10.4, 11.1 đến 11.7 và 12.1 đến 12.8.
- Lộ trình đến T11 Dạng tự đẳng cấu: các Chương 1 đến 7, các Mục 8.1 đến 8.5 và 10.4, và các Chương 11 và 12.
- Lộ trình đến C16 Lý thuyết trường lượng tử: các Chương 1 đến 10, và các Mục 11.1 đến 11.4 và 11.8.
- Lộ trình đến N42 Lý thuyết ergodic trơn và tính cứng. Hãy đọc các Mục 1.1 đến 1.6, 2.1 đến 2.5, 3.1, 3.2 và 3.4 đến 3.6. Sau đó đọc các Mục 5.1 đến 5.3 và 5.5.
- Một khóa học một học kỳ. Hãy bắt đầu với các Mục 1.1 đến 1.8, 2.1 đến 2.6, 3.1 đến 3.8, 4.1 đến 4.4 và 4.8. Tiếp theo là các Mục 5.1 đến 5.6, 6.1 đến 6.4, 7.1 đến 7.4, 7.6, 8.1 đến 8.8 và 9.1 đến 9.6.
