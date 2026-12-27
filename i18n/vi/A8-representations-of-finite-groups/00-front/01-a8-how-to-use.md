---
title: "Cách dùng cuốn sách này"
source: content/A8-representations-of-finite-groups/00-front/01-a8-how-to-use.md
source_hash: "4762f106"
translator: agent
reviewed_by: ""
---

Mọi nhóm cấp 1 000 000 có giải được không? Các định lý Sylow của A3 không trả lời ngay được câu hỏi này. Burnside trả lời nó năm 1904, và chứng minh của ông dùng các đặc trưng của nhóm: vết của các ma trận mà qua đó nhóm tác động lên các không gian vectơ. Ông chứng minh rằng mọi nhóm cấp $p^a q^b$, với $p$ và $q$ nguyên tố, đều giải được, và $1\,000\,000 = 2^6 \cdot 5^6$. Những chứng minh đầu tiên không dùng đặc trưng ra đời vào những năm 1970, và chúng cần nhiều lý thuyết nhóm hơn hẳn. Cuốn sách này bắt đầu với một trường hợp nhỏ của cùng ý tưởng đó. Sáu phép đối xứng của một tam giác đều tác động lên mặt phẳng bằng các ma trận $2 \times 2$, và vết của các ma trận này là $2$, $-1$, $-1$, $0$, $0$ và $0$. Sáu con số này đã cho biết những phép đối xứng nào liên hợp với nhau, và Chương 3 cho thấy chúng xác định tác động sai khác một phép đổi cơ sở. @fig:a8-chapter-graph vẽ mười một chương của cuốn sách và sự phụ thuộc giữa chúng.

::: figure fig:a8-chapter-graph {fig=a8-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này trong năm phần, với tên rút gọn. Các hộp của mỗi phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó. Mũi tên nét đứt nói rằng Chương 8 chỉ dùng các Mục 6.1 đến 6.4 của Chương 6. Các Mục 7.1 đến 7.5 chỉ dùng các Chương 1 đến 4, và phần còn lại của Chương 7 dùng thêm Chương 5.
:::

## Vì sao nên đọc

Một nhóm được hiểu qua những cách nó tác động lên các không gian vectơ. Một tác động như vậy là một biểu diễn của nhóm, và vết của mỗi ma trận của tác động cho một hàm trên nhóm, gọi là đặc trưng của nó. Các đặc trưng biến những câu hỏi về một nhóm thành đại số tuyến tính và thành số học của các căn của đơn vị. Chúng cho thấy bậc của mỗi biểu diễn bất khả quy chia hết cấp của nhóm. Chúng cho thấy một nhóm cấp $p^a q^b$ là giải được. Chúng tìm ra các nhóm con chuẩn tắc của một nhóm từ một bảng số duy nhất. Các biểu diễn của các nhóm đối xứng là một phần của tổ hợp: chúng được dựng từ các bảng Young, và số chiều của chúng được đếm bằng công thức độ dài móc. Biểu diễn cũng là ngôn ngữ của các đối xứng trong vật lý, hóa học và lý thuyết mã, và của giải tích Fourier trên các nhóm hữu hạn. Cuốn sách kết thúc với những gì thay đổi khi đặc số của trường chia hết cấp của nhóm.

Khi học xong cuốn sách, bạn có thể:

- viết một biểu diễn của một nhóm nhỏ dưới dạng ma trận, phân biệt hai biểu diễn, và chuyển qua lại giữa biểu diễn và môđun trên đại số nhóm;
- chứng minh định lý Maschke bằng cách lấy trung bình, làm cho một biểu diễn thành unita, và tách một biểu diễn thành các thành phần đẳng hình;
- tính các đặc trưng, xác định tính bất khả quy bằng tích trong, và tìm bội của các phần bất khả quy;
- dựng bảng đặc trưng của các nhóm cyclic, nhóm nhị diện và nhóm quaternion và của $A_4$, $S_4$, $A_5$ và $S_5$, và đọc các nhóm con chuẩn tắc và tâm từ một bảng;
- cảm sinh một đặc trưng, dùng luật thuận nghịch Frobenius và công thức Mackey, và dựng các đặc trưng của một tích nửa trực tiếp với một nhóm con chuẩn tắc abel bằng phương pháp nhóm nhỏ;
- chứng minh rằng bậc của các đặc trưng bất khả quy chia hết $|G|$, và chứng minh định lý $p^a q^b$ của Burnside;
- dựng các biểu diễn bất khả quy của $S_n$ từ các bảng Young, dưới dạng các môđun Specht, đếm số chiều của chúng bằng công thức độ dài móc, và tính các đặc trưng của chúng bằng quy tắc Murnaghan-Nakayama;
- xác định một biểu diễn là thực, phức hay quaternion bằng chỉ số Frobenius-Schur;
- nói điều gì thay đổi khi đặc số của trường chia hết $|G|$, và tính các đặc trưng Brauer và các ma trận phân rã của $S_3$ và $S_4$.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong A6 Môđun. Nó cũng dành cho những người lớn tự học. Bạn có thể học cùng bạn bè hay một lớp, cùng nhau tính các bảng bằng tay và so chúng với các chương trình. A15 Lý thuyết nhóm hữu hạn, D6 Tổ hợp đại số, F14 Phạm trù monoidal và X15 Đại số đỉnh và Moonshine bắt đầu từ cuốn sách này.

Từ A6 bạn cần các Chương 1 đến 3, 5, 6 và 9 đến 13. A6, Chương 1 định nghĩa đại số nhóm $k[G]$ và cho thấy một $k[G]$-môđun là một không gian vectơ mà $G$ tác động lên nó bằng các ánh xạ tuyến tính. Chương 1 của cuốn sách này bắt đầu từ đó. A6, Chương 6 dựng môđun cảm sinh và môđun đối ngẫu và chứng minh luật thuận nghịch Frobenius cho môđun. Chương 1 của cuốn sách này dùng môđun đối ngẫu, và Chương 5 dùng môđun cảm sinh. Một số lộ trình đọc của A6 bỏ qua các Chương 6 và 13 của nó. Hãy đọc Chương 6 trước Chương 5 của cuốn sách này, và Chương 13 trước Chương 10, nếu bạn đã bỏ qua chúng. A6, các Chương 9 đến 12 chứng minh định lý Krull-Schmidt, bổ đề Schur, cấu trúc của các môđun nửa đơn, định lý Artin-Wedderburn với $\mathbb{C}[G]$ là một tích các vành ma trận, và dựng căn Jacobson. Các Chương 10 và 11 của cuốn sách này dùng các đại số đơn tâm của A6, Chương 13.

Từ A3 bạn cần tác động nhóm, quỹ đạo, nhóm con ổn định, lớp liên hợp và phương trình lớp của A3, Chương 4, và các định lý Sylow của A3, Chương 5. Bạn cũng cần kiểu chu trình của các hoán vị và tính đơn của $A_5$ của A3, Chương 6, các tích nửa trực tiếp của A3, Chương 7, và các nhóm giải được của A3, Chương 10. A3, Chương 10 phát biểu định lý $p^a q^b$ của Burnside, và Chương 7 của cuốn sách này chứng minh nó. Từ A2 bạn cần không gian đối ngẫu, tích trong Hermite và toán tử unita, định lý phổ cho các toán tử chuẩn tắc giao hoán với nhau, dạng song tuyến tính, tích tensor cùng tích Kronecker của các ma trận, và lũy thừa ngoài và lũy thừa đối xứng. Đó là A2, các Chương 3 và 8 đến 12. Từ A4 bạn cần các vành $k[x]/(f)$ (A4, Chương 2), ánh xạ Frobenius của một vành đặc số $p$ (A4, Chương 3), bổ đề Gauss (A4, Chương 5) và các đa thức chia đường tròn (A4, Chương 6). Bạn cũng cần các môđun hữu hạn sinh trên $\mathbb{Z}$ (A4, Chương 9) và các lớp liên hợp của $\mathrm{GL}_2$ trên một trường hữu hạn (A4, Chương 10).

Bao đóng của cuốn sách này cũng chứa A1, F1, N1 và các cuốn cấp phổ thông. A5 Lý thuyết Galois không nằm trong bao đóng. Nhiều bạn đọc đã gặp nó, và các mục cuối của các Chương 3, 6 và 7 là những liên kết tới các đặc trưng, các trường hữu hạn và các trường chia đường tròn của nó. Mục cuối của Chương 9 là một liên kết tới các phân hoạch và bảng Young của D1 và D2. Bạn có thể bỏ qua các mục liên kết này. Hãy làm bài kiểm tra @sec:a8-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu mục của A1, A2, A3, A4 hay A6 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu về một trong các nhóm của @sec:a8-groups, chẳng hạn những cách mà sáu phép đối xứng của một tam giác tác động bằng ma trận. Chương trả lời câu hỏi bằng tay trên nhóm đó trước khi phát biểu một định lý cho mọi nhóm.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó.
5. Chương trình. Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/A8` của mã nguồn cuốn sách, với các phép kiểm thử kiểm tra nó. Mỗi chương cũng có 9 đến 11 hình, mỗi hình được một chương trình vẽ ra.
6. "Tự kiểm tra" ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
8. Một bản tóm tắt.
9. Mười tám bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo kinh điển. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải hoặc gợi ý.

Một vài định lý được phát biểu không có chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Quy tắc Murnaghan-Nakayama trong Chương 9 và định lý nói rằng các đặc trưng Brauer bất khả quy là một cơ sở trong Chương 11 nằm trong số đó. Văn bản đánh dấu từng định lý như vậy, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các bảng của cuốn sách.

Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Thư viện của bộ sách có một module cho mỗi chương của cuốn sách này. Thư viện Lean Mathlib có biểu diễn và đặc trưng của chúng, các hệ thức trực giao, định lý Maschke, phép cảm sinh cùng luật thuận nghịch Frobenius, kiểu chu trình của các hoán vị, lớp kép, biểu đồ Young và tính nguyên của các giá trị đặc trưng. Nó không có định lý $p^a q^b$ của Burnside, không có công thức Mackey, không có định lý Clifford, không có môđun Specht, không có công thức độ dài móc, không có chỉ số Frobenius-Schur và không có đặc trưng Brauer, nên các kết quả này chưa có chứng minh Lean.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc chứng minh của một định lý về mọi bảng đặc trưng, hãy tính bằng tay bảng của một nhóm nhỏ, và kiểm tra định lý trên bảng đó. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Cuốn sách giữ bốn quy tắc.

- Các nhóm như nhau xuất hiện suốt cuốn sách, và @sec:a8-groups liệt kê chúng. Mỗi chương gặp chúng trước khi gặp một định lý.
- Một hình vẽ hay một bảng đã tính sẵn đi trước mỗi bước trừu tượng. Mỗi định nghĩa được thấy lần đầu trên một trong các nhóm này, và theo sau mỗi định lý là một phép kiểm tra trên một bảng.
- Mọi bảng mà văn bản in ra đều được một chương trình Go tính lại. Chương trình kiểm tra các hệ thức trực giao và in ra các con số, nên bạn có thể tự tính lại chúng.
- Mỗi chương có 9 đến 11 hình, mỗi hình được một chương trình trong thư mục `figs/A8` vẽ ra. Các hình cho thấy các nhóm tác động lên các hình dạng, các bảng dưới dạng lưới tô màu, các đặc trưng dưới dạng các điểm của mặt phẳng phức, và các biểu đồ Young cùng các móc của chúng.

Bạn có thể kiểm tra một số con số của cuốn sách ngay bây giờ. Các đặc trưng bất khả quy của $S_5$ có các bậc 1, 1, 4, 4, 5, 5 và 6, và tổng các bình phương của chúng là 120. Các đặc trưng bất khả quy của $A_5$ có các bậc 1, 3, 3, 4 và 5, và hai đặc trưng bậc 3 nhận các giá trị $(1 + \sqrt{5})/2$ và $(1 - \sqrt{5})/2$ trên các 5-chu trình. $\mathrm{GL}_2(\mathbb{F}_3)$ có 8 lớp liên hợp và các bậc 1, 1, 2, 2, 2, 3, 3 và 4, với tổng các bình phương là 48. Hình dạng $(4, 3, 2, 1)$ có 768 bảng Young chuẩn. $S_4$ có 9 phần tử cấp 2, và cùng với phần tử đơn vị chúng tạo thành 10 phần tử. Các bậc của các đặc trưng bất khả quy của $S_4$ là 1, 3, 2, 3 và 1, và tổng của chúng cũng là 10. Chương 10 giải thích vì sao.

Hãy chạy chương trình của một chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Rồi so bảng của bạn với bảng của chương trình. Nếu chúng khác nhau, các hệ thức trực giao của Chương 3 thường cho thấy ô nào sai.

## Ký hiệu

$G$ là một nhóm hữu hạn, $k$ là một trường, và $V$ là một không gian vectơ hữu hạn chiều trên $k$. Một biểu diễn là một đồng cấu $\rho : G \to \mathrm{GL}(V)$, và bậc của nó là $\dim V$. Đặc trưng của $V$ là $\chi_V$, với $\chi_V(g) = \operatorname{tr} \rho(g)$. $\operatorname{Irr}(G)$ là tập các đặc trưng bất khả quy trên $\mathbb{C}$, và $\chi_1$ là đặc trưng tầm thường. Tích trong của hai hàm lớp là
$$\langle \varphi, \psi \rangle = \frac{1}{|G|} \sum_{g \in G} \varphi(g) \overline{\psi(g)}.$$
$C_G(g)$ là tâm hóa tử của $g$, và $g^G$ là lớp liên hợp của nó. Với một nhóm con $H$ của $G$, $\operatorname{Res}^G_H$ và $\operatorname{Ind}^G_H$ là phép thu hẹp và phép cảm sinh. Trong các bảng chúng được viết là $\chi \downarrow H$ và $\psi \uparrow G$.

Một phân hoạch $\lambda$ của $n$ được viết là $\lambda \vdash n$. Nó có biểu đồ Young $[\lambda]$, phân hoạch liên hợp $\lambda'$ và các độ dài móc $h(i, j)$. $f^\lambda$ là số bảng Young chuẩn có hình dạng $\lambda$. $M^\lambda$ là môđun hoán vị Young, $S^\lambda$ là môđun Specht, và $\chi^\lambda$ là đặc trưng của nó. $z_\lambda$ là cấp của tâm hóa tử của một hoán vị có kiểu chu trình $\lambda$. $\nu(\chi)$ là chỉ số Frobenius-Schur của $\chi$. Trong Chương 11, $p$ là một số nguyên tố, $\mathbb{F}_p$ là trường có $p$ phần tử, $\varphi$ là một đặc trưng Brauer, $D$ là ma trận phân rã và $C$ là ma trận Cartan.

Trong cuốn sách này chữ $\chi$ là một đặc trưng, chứ không phải đặc trưng Euler, và $\nu$ là chỉ số, chứ không phải một độ đo. Một tham chiếu như "A6, Định lý 11.10" chỉ đến một kết quả của A6. Ở đây đó là định lý Artin-Wedderburn.

## Năm phần

Phần I, gồm Chương 1 và 2, là nền móng. Chương 1 định nghĩa biểu diễn, đưa ra các ví dụ xuyên suốt cuốn sách, và cho thấy một biểu diễn của $G$ trên $k$ cũng chính là một môđun trên đại số nhóm $k[G]$. Nó dựng tổng trực tiếp, đối ngẫu, tích tensor và không gian các vectơ bất biến, và tìm bằng tay các biểu diễn của những nhóm nhỏ nhất. Chương 2 chứng minh định lý Maschke bằng cách lấy trung bình: khi đặc số của $k$ không chia hết $|G|$, mọi biểu diễn là tổng trực tiếp của các biểu diễn bất khả quy. Nó làm cho mỗi biểu diễn phức thành unita, và cho thấy biểu diễn chính quy chứa mỗi biểu diễn bất khả quy với số lần bằng bậc của nó.

Phần II, gồm Chương 3 và 4, bàn về đặc trưng. Chương 3 chứng minh rằng các đặc trưng bất khả quy là trực chuẩn và tạo thành một cơ sở của các hàm lớp, và dùng tích trong để tách các biểu diễn thành các phần bất khả quy. Chương 4 dựng bảng đặc trưng của $S_4$, $A_5$ và các nhóm nhỏ khác, chứng minh các hệ thức trực giao theo cột, và đọc các nhóm con chuẩn tắc, tâm và các hằng số của đại số lớp từ một bảng.

Phần III, gồm các Chương 5 đến 7, là phép cảm sinh và số học. Chương 5 cảm sinh các biểu diễn từ các nhóm con, chứng minh luật thuận nghịch Frobenius và định lý cảm sinh Artin, và phát biểu định lý cảm sinh Brauer. Chương 6 chứng minh công thức Mackey và định lý Clifford, dựng các đặc trưng của tích nửa trực tiếp, và tìm bậc của các đặc trưng bất khả quy của $\mathrm{GL}_2$ trên một trường hữu hạn. Chương 7 chứng minh rằng các bậc chia hết cấp của nhóm và chứng minh định lý $p^a q^b$ của Burnside, cột mốc của cuốn sách, cùng định lý Frobenius về hạt nhân của một nhóm Frobenius.

Phần IV, gồm Chương 8 và 9, bàn về các nhóm đối xứng. Chương 8 gọi tên các đặc trưng bất khả quy của $S_n$ bằng các phân hoạch, qua các đặc trưng hoán vị của các nhóm con Young và thứ tự trội. Chương 9 dựng các môđun Specht từ các bảng Young, chứng minh cơ sở chuẩn, quy tắc rẽ nhánh và công thức độ dài móc, và phát biểu quy tắc Murnaghan-Nakayama.

Phần V, gồm Chương 10 và 11, vượt ra ngoài trường số phức. Chương 10 xác định những biểu diễn nào có thể viết trên các số thực, bằng chỉ số Frobenius-Schur, và đếm các căn bậc hai trong một nhóm. Chương 11 là cái nhìn đầu tiên về biểu diễn modula: đặc trưng Brauer, ma trận phân rã và ma trận Cartan, và các khối, được tính cụ thể cho $S_3$ và $S_4$.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn đến một số cuốn sách sau. Chương trình của @fig:a8-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi chương mà các chương của nó dùng.

- Phần lõi, cho mọi bạn đọc: các Chương 1 đến 4.
- Lộ trình đến cột mốc: phần lõi, rồi các Mục 7.1 đến 7.5. Các Mục 7.4 và 7.5 dùng bảng của $A_5$ ở Mục 4.5.
- Lộ trình đến các nhóm đối xứng: phần lõi, rồi Chương 5, các Mục 6.1 đến 6.4, và các Chương 8 và 9. Chương 8 dùng công thức Mackey ở Mục 6.2 và định lý Clifford ở Mục 6.4.
- Lộ trình đến biểu diễn thực: phần lõi, rồi Chương 10. Chỉ ví dụ cuối của Mục 10.4 dùng Mục 8.6 và Chương 9.
- Lộ trình đến biểu diễn modula: phần lõi, rồi Chương 11. Chương 11 dùng bảng của $S_4$ ở Chương 4, và chỉ bài tập tính toán của nó dùng các môđun Specht của Chương 9.
- Lộ trình đến A15 Lý thuyết nhóm hữu hạn: phần lõi, rồi các Chương 5, 6, 7 và 11.
- Lộ trình đến D6 Tổ hợp đại số: phần lõi, rồi Chương 5, các Mục 6.1 đến 6.4, và các Chương 8 và 9.
- Một khóa học một học kỳ: các Chương 1 đến 5, các Mục 6.1 đến 6.4, và Chương 7.
