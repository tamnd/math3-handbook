---
title: Cách dùng cuốn sách này
source: content/A6-modules/00-front/01-a6-how-to-use.md
source_hash: "14ee2c53"
translator: agent
reviewed_by: ""
---

Một môđun là một không gian vectơ mà các vô hướng lấy từ một vành. Với vành $\mathbb{Z}$, một môđun là một nhóm abel, và với vành $k[x]$, nó là một không gian vectơ cùng với một ánh xạ tuyến tính. Cuốn A4 đã dùng hai trường hợp này để phân loại các nhóm abel hữu hạn và để đưa một ma trận về dạng hữu tỉ và dạng Jordan của nó. Cuốn sách này cho vành là một vành bất kỳ, và đặc biệt là một vành không giao hoán, chẳng hạn các ma trận $M_n(k)$, các quaternion $\mathbb{H}$ hay đại số nhóm $k[G]$ của một nhóm hữu hạn. Định lý chính của cuốn sách, định lý Artin-Wedderburn, nói rằng một vành mà mọi môđun của nó đều tách thành các mảnh đơn là một tích các vành ma trận trên các vành chia. Chẳng hạn $\mathbb{Q}[S_3] \cong \mathbb{Q} \times \mathbb{Q} \times M_2(\mathbb{Q})$, và $\mathbb{C}[G]$ là một tích các vành $M_{n_i}(\mathbb{C})$ với mọi nhóm hữu hạn $G$. Trên đường đi, cuốn sách xây dựng các công cụ mà phần còn lại của đại số dùng hằng ngày: dãy khớp, môđun xạ ảnh, nội xạ và phẳng, tích tensor và Hom, và độ dài. Cuốn sách kết thúc với các đại số đơn tâm, nhóm Brauer và tương đương Morita. @fig:a6-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:a6-chapter-graph {fig=a6-front-chapter-graph width=0.95}
Mười bốn chương của cuốn sách này trong năm phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một phần cũng dùng mọi phần mà từ đó có một đường đi gồm các mũi tên tới nó, nên Phần V dùng Phần III thông qua Phần IV.
:::

## Vì sao nên đọc

Môđun là ngôn ngữ chung của đại số. Một biểu diễn của một nhóm là một môđun trên đại số nhóm của nó, và một iđêan của một vành là một môđun trên vành đó. Một hệ phương trình tuyến tính với hệ số nguyên là một ánh xạ giữa các $\mathbb{Z}$-môđun tự do. Dãy khớp và bổ đề con rắn là những bước đầu tiên của đại số đồng điều và của tôpô đại số. Tích tensor biến một không gian vectơ thực thành một không gian vectơ phức, nhân hai trường với nhau, và xây dựng đại số ngoài của A2 trên một vành bất kỳ. Định lý Artin-Wedderburn là nền móng của lý thuyết đặc trưng của các nhóm hữu hạn, còn các đại số quaternion và nhóm Brauer dẫn tới lý thuyết số. Mỗi ý tưởng này cũng là một phép tính mà bạn có thể làm bằng tay trên một trường hợp nhỏ, và cuốn sách chỉ cho bạn cách làm.

Khi đọc xong cuốn sách, bạn có thể:

- làm việc với môđun trái, môđun phải và song môđun trên các vành không giao hoán, chẳng hạn $M_n(k)$, $k[G]$ và $\mathbb{H}$, và tính các vành tự đồng cấu;
- đọc các biểu đồ giao hoán và săn biểu đồ, và chứng minh và dùng bổ đề năm và bổ đề con rắn;
- quyết định xem một môđun có là tự do, xạ ảnh, nội xạ hay phẳng hay không trong các trường hợp chuẩn, và xây dựng các giải thức tự do;
- tính dạng chuẩn Smith và dạng chuẩn Hermite bằng tay, và dùng chúng để giải các hệ tuyến tính trên $\mathbb{Z}$, để tìm nhóm tới hạn của một đồ thị và để tìm các dạng chính tắc của một ma trận;
- tính các tích tensor và các nhóm đồng cấu, dùng tính khớp phải và tính khớp trái, và chứng minh phép liên hợp tensor-Hom;
- tính tích tensor của các trường và của các đại số ma trận, địa phương hóa một môđun, và dùng các tính chất địa phương;
- làm việc với đại số tensor, đại số đối xứng, đại số ngoài và đại số Clifford, và chứng minh định lý Cayley-Hamilton trên mọi vành giao hoán;
- tính độ dài của một môđun, và chứng minh các định lý Jordan-Hölder và Krull-Schmidt cho các môđun có độ dài hữu hạn;
- chứng minh bổ đề Schur, quyết định xem một môđun có nửa đơn hay không, và phân tích các môđun và vành nửa đơn;
- chứng minh định lý Artin-Wedderburn và phân tích các đại số nhóm của các nhóm nhỏ;
- tính căn Jacobson, và chứng minh và dùng bổ đề Nakayama;
- làm việc với các đại số quaternion và các đại số đơn tâm, chứng minh định lý Skolem-Noether, định lý tâm hóa tử kép, định lý Frobenius và định lý nhỏ của Wedderburn, và tính $\operatorname{Br}(\mathbb{R})$;
- chứng minh rằng $R$ và $M_n(R)$ có cùng các môđun, và phát biểu và dùng định lý Morita.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong A2 Đại số tuyến tính nâng cao và A4 Vành. Nó cũng dành cho người lớn tự học nó, với bút chì và máy tính, và thường cùng một nhóm học. Đây là một trong các cuốn sách đại số của năm thứ ba, bên cạnh A5 Lý thuyết Galois và A8 Biểu diễn nhóm hữu hạn. A8 bắt đầu từ cuốn sách này, và A7 Đại số giao hoán, A9 Đại số Lie, A10 Đại số đồng điều và A18 Vành không giao hoán cũng vậy.

Bạn cần các Chương 1, 2, 3, 4, 7, 8, 9, 10 và 11 của A4. Các chương này gồm vành, iđêan và vành thương, vành các thương, miền iđêan chính, định lý phần dư Trung Hoa, và môđun trên một vành giao hoán. Chúng cũng gồm dạng chuẩn Smith và định lý cấu trúc, dạng hữu tỉ và dạng Jordan, và các điều kiện dây chuyền. Cuốn sách này nhắc lại các kết quả đó bằng tên và nhãn của chúng, và không chứng minh lại. Bạn cần các Chương 2, 7, 11 và 12 của A2, về không gian thương, dạng Jordan, tích tensor của các không gian vectơ và lũy thừa ngoài. Bạn cần phương trình lớp và định lý Jordan-Hölder cho nhóm từ A3, các Chương 4 và 9. Hãy làm bài kiểm tra @sec:a6-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án ghi tên mục của A2, A3 hoặc A4 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục mở đầu bằng một môđun mà bạn có thể tính toán trong đó bằng tay, chẳng hạn một nhóm abel hữu hạn, một không gian vectơ cùng một ma trận, hoặc một môđun trên một vành các ma trận $2 \times 2$. Sau đó mục đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong các bước đánh số và một sơ đồ của chứng minh. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, với một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/A6` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng tính dạng chuẩn Smith và dạng chuẩn Hermite, đồng điều của các phức gồm các $\mathbb{Z}$-môđun tự do, nhóm tới hạn của các đồ thị, cùng tích tensor và nhóm đồng cấu của các nhóm abel hữu hạn. Chúng cũng tính tích trong các đại số Clifford, sự phân tích các đại số nhóm, căn Jacobson và các đại số quaternion. Mỗi chương trình in ra các số mà bạn có thể kiểm tra bằng tay trên một trường hợp nhỏ.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách, và mỗi chương có một bài tập bằng Lean. Cuốn F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6. Thư viện Lean Mathlib có nhiều phần của lý thuyết môđun, gồm dãy khớp, môđun xạ ảnh và môđun nội xạ, tích tensor, môđun nửa đơn, định lý Artin-Wedderburn, căn Jacobson và tương đương Morita. Nó không có định lý Krull-Schmidt, định lý Skolem-Noether, định lý tâm hóa tử kép hay định lý Frobenius, nên các định lý về những điều này chưa có chứng minh trong Lean.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Bốn loại môđun trở lại trong mọi chương. Hai loại đầu là các $\mathbb{Z}$-môđun, tức là các nhóm abel, và các $k[x]$-môđun, tức là các không gian vectơ cùng một ma trận. Hai loại kia là các môđun trên vành ma trận $M_2(k)$ và các môđun trên đại số nhóm $k[C_n]$ của một nhóm cyclic. Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong bốn loại đó. Trước khi đọc một chứng minh có biểu đồ, hãy chép lại biểu đồ và lần theo một phần tử qua nó. Phần lớn các biểu đồ của cuốn sách là các hình vuông và các hàng ánh xạ, và một phần tử mà bạn lần theo bằng ngón tay cho thấy vì sao chứng minh đúng.

Máy tính có ích cho các ma trận lớn hơn $3 \times 3$ và cho các đại số nhóm có số chiều lớn hơn 6, và các chương trình Go của cuốn sách làm những việc này. Hãy làm các trường hợp nhỏ bằng tay trước. Dạng chuẩn Smith của một ma trận nguyên $3 \times 3$ và sự phân tích của $\mathbb{Q}[C_6]$ chỉ mất vài phút với bút chì, và chúng dạy bạn nhiều hơn chương trình.

## Ký hiệu

Vành được viết là $R$ và $S$. Chúng có phần tử $1$ và không nhất thiết giao hoán. Một trường là $k$ hoặc $K$, và một vành chia là $D$. Một môđun là môđun trái, trừ khi ta nói khác. ${}_R M$ là một $R$-môđun trái và $M_R$ là một $R$-môđun phải, còn ${}_R M_S$ là một $(R, S)$-song môđun. $R^{\mathrm{op}}$ là vành đối của $R$. $\operatorname{Hom}_R(M, N)$ là nhóm các đồng cấu $R$-môđun từ $M$ vào $N$, và $\operatorname{End}_R(M)$ là vành tự đồng cấu của $M$. $M \otimes_R N$ là tích tensor của một môđun phải $M$ và một môđun trái $N$. $S^{-1}M$ là địa phương hóa của một môđun theo một tập nhân $S$, và $M_{\mathfrak{p}}$ là địa phương hóa của nó tại một iđêan nguyên tố $\mathfrak{p}$. $\ell(M)$ là độ dài của $M$, $\operatorname{soc}(M)$ là đế của nó, và $J(R)$ là căn Jacobson của $R$. Trong A2, chữ $J$ là một ma trận Jordan; trong cuốn sách này, $J(R)$ luôn là căn.

$M_n(R)$ là vành các ma trận $n \times n$ trên $R$, và $T_n(k)$ là vành các ma trận tam giác trên với hệ số trong $k$. $k[G]$ là đại số nhóm của một nhóm hữu hạn $G$ trên $k$, và $C_n$ là nhóm cyclic cấp $n$. $\mathbb{H}$ là vành các quaternion của Hamilton, $(a, b)_k$ là đại số quaternion trên $k$ với $i^2 = a$, $j^2 = b$ và $ij = -ji$, và $\operatorname{Br}(k)$ là nhóm Brauer của $k$. $\mathbb{Z}/n$, $\mathbb{Z}_{(p)}$ và $\mathbb{Z}(p^\infty)$ lần lượt là các số nguyên modulo $n$, các số hữu tỉ có mẫu nguyên tố cùng nhau với $p$, và nhóm Prüfer. Một tham chiếu như “A4, Mục 9.3” chỉ đến một mục của A4.

## Năm phần

Phần I, các Chương 1 đến 4, đưa ra ngôn ngữ: môđun trên một vành bất kỳ, song môđun và vành tự đồng cấu, dãy khớp với bổ đề năm và bổ đề con rắn, và môđun tự do và môđun xạ ảnh. Chương cuối của phần này áp dụng định lý cấu trúc của A4 vào các hệ tuyến tính nguyên, nhóm tới hạn của đồ thị và dạng chuẩn của ma trận. Phần II, các Chương 5 đến 8, xây dựng hai hàm tử của chủ đề này, tích tensor và Hom, và chứng minh phép liên hợp giữa chúng. Phần này dùng phép liên hợp cho môđun nội xạ và môđun phẳng, cho phép địa phương hóa, và cho đại số tensor, đại số đối xứng, đại số ngoài và đại số Clifford. Phần III, Chương 9, đo các môđun bằng độ dài của chúng và chứng minh các định lý Jordan-Hölder và Krull-Schmidt. Phần IV, các Chương 10 đến 12, nghiên cứu môđun và vành nửa đơn, chứng minh định lý Artin-Wedderburn, và dùng căn Jacobson để nghiên cứu các vành không nửa đơn. Phần V, các Chương 13 và 14, nghiên cứu các đại số đơn tâm, các đại số quaternion và nhóm Brauer, và kết thúc với tương đương Morita, khái niệm cho biết khi nào hai vành có cùng các môđun.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn đến một nhóm sách về sau.

- Phần cốt lõi, cho mọi bạn đọc: các Chương 1 đến 3, 5 và 6.
- Lộ trình hướng tới biểu diễn của nhóm hữu hạn (A8): các Chương 1 đến 3, 5, 6 và 9 đến 13.
- Lộ trình hướng tới đại số giao hoán (A7): các Chương 1 đến 7 và 9, và các Mục 8.1 đến 8.5 và 12.1 đến 12.5. Bạn cần Chương 8 cho tới các iđêan Fitting, và Chương 12 cho căn, bổ đề Nakayama và các vành Artin. Các Mục 12.4 và 12.5 trích dẫn bốn kết quả về vành nửa đơn của các Chương 10 và 11. Trên lộ trình này, bạn hãy đọc phát biểu của chúng và tạm thừa nhận chúng.
- Lộ trình hướng tới đại số đồng điều (A10): các Chương 1 đến 3 và 5 đến 8, cùng với các Chương 13 và 14 cho hai mục của nó.
- Lộ trình hướng tới đại số Lie và vành không giao hoán (A9 và A18): các Chương 1, 2, 5, 8, 9 và 10.
- Lộ trình cho tính toán và ứng dụng: các Chương 1 đến 5.
- Một khóa học một học kỳ: các Chương 1 đến 3, 5, 6 và 9 đến 11.
