---
title: "Cách dùng cuốn sách này"
source: content/A10-homological-algebra/00-front/01-a10-how-to-use.md
source_hash: "c56b7966"
translator: agent
reviewed_by: ""
---

Cho nhóm có hai phần tử tác động lên các số nguyên bởi $x \mapsto -x$, và nhìn dãy khớp

$$0 \to \mathbb{Z} \xrightarrow{\;2\;} \mathbb{Z} \to \mathbb{Z}/2 \to 0.$$

Tác động này đi sang từng số hạng. Bây giờ chỉ giữ lại các phần tử không di chuyển. Trong $\mathbb{Z}$ đó là phần tử 0, còn trong $\mathbb{Z}/2$ cả hai phần tử đều đứng yên. Vậy dãy các phần tử bất động là $0 \to 0 \to 0 \to \mathbb{Z}/2 \to 0$, và nó không khớp. Lớp của 1 là bất động, và nó không đến từ một số nguyên bất động nào. Một phần tử bị mất.

Đại số đồng điều tìm ra nơi mà một phần tử như vậy đi đến. Trong ví dụ này, nơi đó là một nhóm $H^1$ có hai phần tử, được tạo từ $\mathbb{Z}$ với tác động này. Sau nó là các nhóm $H^2, H^3, H^4, \dots$, lần lượt là $0, \mathbb{Z}/2, 0, \dots$ với chu kỳ 2. Số hạng $\mathbb{Z}/2$ cũng có các nhóm như vậy. Cùng nhau, chúng sửa lại dãy: nó trở thành một dãy dài, khớp tại mọi số hạng.

Những nhóm như vậy được dựng từ các nhóm khác cùng loại. Cho nhóm đối xứng $S_3$ tác động lên $\mathbb{Z}$ sao cho không gì di chuyển. Các nhóm $H^0, H^1, H^2, \dots$ của nó là

$$\mathbb{Z},\ 0,\ \mathbb{Z}/2,\ 0,\ \mathbb{Z}/6,\ 0,\ \mathbb{Z}/2,\ 0,\ \mathbb{Z}/6,\ \dots$$

với chu kỳ 4 kể từ $H^1$. Chương 10 tìm danh sách này từ hai nhóm nhỏ hơn $C_3$ và $S_3/C_3$, bằng một dãy phổ. @fig:a10-chapter-graph cho thấy mười ba chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:a10-chapter-graph {fig=a10-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 1 đến 6 và 8 đến 10, được tô nền, chứa chứng minh và các ứng dụng của định lý chính, dãy phổ Grothendieck. Một mũi tên từ một chương đến một chương khác cho biết chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường các mũi tên đi đến nó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây tính đến điều này. Một mũi tên được bỏ đi khi một đường gồm các mũi tên khác đã cho nó.
:::

## Vì sao nên đọc

Trong A6, bạn đã thấy rằng tích tensor có thể làm mất một đơn ánh và Hom có thể làm mất một toàn ánh. Mỗi lần như vậy, một dãy khớp đi vào, và một dãy có chỗ hở đi ra. Cuốn sách này đo các chỗ hở đó. Ý tưởng luôn giống nhau. Hãy thay một vật bằng một giải thức, tức một phức gồm những vật tốt. Áp dụng hàm tử vào phức. Sau đó lấy đối đồng điều. Kết quả không phụ thuộc vào giải thức, và đây là định lý đầu tiên mà cuốn sách cần đến.

Từ cùng mấy dòng đó có nhiều lý thuyết. Hàm tử $\operatorname{Hom}$ cho các nhóm $\operatorname{Ext}$, đếm các mở rộng của môđun. Tích tensor cho $\operatorname{Tor}$, đo xem một môđun còn cách tính phẳng bao xa. Các phần tử bất động của một nhóm cho đối đồng điều của nhóm, đếm các mở rộng của nhóm và mô tả các đại số chia trên một trường. Các lát cắt của một bó cho đối đồng điều của bó, đo xem các nghiệm địa phương còn cách một nghiệm toàn cục bao xa.

Cột mốc của cuốn sách là dãy phổ Grothendieck. Nó tính các hàm tử dẫn xuất của một hợp thành $G \circ F$ từ các hàm tử dẫn xuất của $F$ và của $G$:

$$E_2^{p,q} = (R^pG)(R^qF)(A) \Rightarrow R^{p+q}(GF)(A).$$

Với một nhóm có một nhóm con chuẩn tắc, nó dựng đối đồng điều của nhóm từ nhóm con và nhóm thương. Với một ánh xạ liên tục, nó là dãy phổ Leray. Phần cuối của cuốn sách làm việc với chính các phức thay cho đối đồng điều của chúng. Ở đó, định lý về hợp thành trở thành một công thức ngắn.

Khi học xong cuốn sách, bạn có thể:

- tính đối đồng điều của một phức, của một nón và của một phức toàn phần, với dấu đúng;
- lấy giải thức của một môđun hay một bó, và tính các hàm tử dẫn xuất bằng một giải thức bất kỳ gồm các vật mà tại đó các hàm tử dẫn xuất triệt tiêu;
- tính $\operatorname{Ext}$ và $\operatorname{Tor}$ trên $\mathbb{Z}$, trên các vành đa thức và trên các vành nhóm, và đọc $\operatorname{Ext}^1$ như các mở rộng;
- chứng minh định lý syzygy của Hilbert, và tìm chiều toàn cục của một vành đa thức;
- phân loại các mở rộng của một nhóm với hạt nhân abel, và tính đối đồng điều của các nhóm nhỏ;
- dùng đối đồng điều của đại số Lie và đối đồng điều Hochschild cho các mở rộng và các biến dạng;
- lập một dãy phổ từ một bộ lọc hay từ một phức kép, và đọc các bậc thấp của nó;
- chứng minh dãy phổ Grothendieck, và dùng nó cho một nhóm con chuẩn tắc và cho một ánh xạ liên tục;
- làm việc trong một phạm trù tam giác, nhất là với tiên đề bát diện;
- định nghĩa một phạm trù dẫn xuất, tính các cấu xạ của nó, và hợp thành các hàm tử dẫn xuất ở đó.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học, và cho sinh viên năm cuối đại học, đã học xong A6 Môđun và F6 Lý thuyết phạm trù. Sách cũng dành cho người lớn tự học, cùng bạn bè hay trong một nhóm học. Nhiều cuốn sách sau bắt đầu từ cuốn này, trong đó có A16 Vành Cohen-Macaulay, A19 Biểu diễn quiver, G10 Lý thuyết đồng luân, G14 Đối đồng điều của lược đồ và T6 Lý thuyết trường các lớp.

Bạn không cần tôpô đại số, lý thuyết Galois, hình học đại số hay đại số Lie. Bạn cần các phần sau của những cuốn trước.

- Từ A6: các Chương 1 đến 3 và 5 đến 8. Chúng cho môđun trên một vành bất kỳ, dãy khớp, bổ đề con rắn, môđun xạ ảnh, tích tensor, Hom, môđun nội xạ và môđun phẳng, và lũy thừa ngoài. Chương 13 cho các đại số đơn tâm, dùng cho mục cuối của Chương 6, và Chương 14 cho tương đương Morita.
- Từ F6: các Chương 1 đến 6 cho phạm trù, giới hạn, đối giới hạn lọc và phép liên hợp, Chương 9 cho phạm trù abel, Chương 11 cho mở rộng Kan, và Chương 12 cho các bó nhóm abel trên một không gian.
- Từ A3: tích nửa trực tiếp và mở rộng trong Chương 7, nhóm con Sylow trong Chương 5, và nhóm tự do với cách trình bày bằng phần tử sinh và quan hệ trong Chương 11, tất cả dùng cho các Chương 6 và 10.
- Từ G1: không gian tôpô, tính compact và tôpô tích, dùng cho các bó trong Chương 4 và các nhóm profinite trong Chương 6.

Bao đóng các kiến thức cần có của cuốn sách này, tức mọi cuốn sách mà nó cần trực tiếp hay qua những cuốn khác, còn gồm A1, A2, A4, F1, F3, N1 và N3, và các tập phổ thông trừ S22. Hãy làm bài kiểm tra @sec:a10-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi về một phức, một nhóm hay một đại số nhỏ, mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Một ý tưởng mới được thấy lần đầu trên một ví dụ viết vừa trong một dòng. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc, và nhiều lỗi trong số đó là lỗi về dấu.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Ví dụ là đối đồng điều của một phức các ma trận nguyên, một giải thức tối tiểu, mọi trang của một dãy phổ, và nhóm ứng với một đối chu trình. Các chương trình nằm trong thư mục `examples/A10` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có các hàm tử dẫn xuất, đối đồng điều của nhóm, phạm trù tam giác và phạm trù dẫn xuất. Nó không có chiều toàn cục và không có đối đồng điều Hochschild, nên một số định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6, và F6, Chương 13 cho thấy các phạm trù trong Mathlib.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, phần lớn lấy từ các bài báo. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu không kèm chứng minh, phần lớn vì chứng minh của chúng cần những công cụ mà cuốn sách này không xây dựng. Định lý Poincaré-Birkhoff-Witt và định lý biểu diễn được của Brown là hai định lý như vậy. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Các Chương 6, 7 và 10 kết thúc bằng những mục có tên bắt đầu bằng “Liên kết”. Các mục đó cho thấy chỗ chương gặp một cuốn sách ngoài bao đóng. Các cuốn sách đó là A5 Lý thuyết Galois và A9 Đại số Lie. Không mục nào về sau của phần chính dùng một mục Liên kết.

## Cách đọc

Hãy tự vẽ mọi biểu đồ. Một trang của cuốn sách này thường có nhiều mũi tên hơn chữ, và một mũi tên bạn đã vẽ dễ theo dõi hơn một mũi tên bạn chỉ nhìn thấy. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy làm các phép tính đầu tiên bằng tay với những số nhỏ. Một vài ví dụ trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới và mỗi định lý trên chúng.

- Môđun $\mathbb{Z}/2$ trên các vành $\mathbb{Z}$ và $\mathbb{Z}/4$, và trên vành nhóm của nhóm $C_2$.
- Trường $k$ như một môđun trên $k[x]$, trên $k[x, y]$ và trên $k[x]/(x^2)$.
- Phức $\dots \to \mathbb{Z}/4 \to \mathbb{Z}/4 \to \dots$, trong đó mỗi ánh xạ là phép nhân với 2.
- Các nhóm $C_n$, $S_3$, $C_2 \times C_2$, $D_4$ và $Q_8$.
- Bó hằng trên đoạn thẳng và trên đường tròn.

Hãy giữ bảng các dấu của Chương 1 bên cạnh. Các cuốn sách khác nhau chọn các dấu khác nhau, và không cách chọn nào là cách đúng duy nhất. Một phép tính sai đi khi hai cách chọn gặp nhau trong đó. Cuốn sách này có một cách chọn cho mỗi đối tượng, và bảng cho biết cách chuyển từ các sách khác và từ Mathlib.

Nhiều nhóm trong cuốn sách này được tính hai lần, bằng tay trong văn bản và bằng một chương trình của chương. Hãy làm như vậy: đoán đáp số, tính nó bằng tay, rồi chạy chương trình.

## Ký hiệu

$\mathcal{A}$ và $\mathcal{B}$ là các phạm trù abel. $A$, $B$, $C$, $M$ và $N$ là các vật của một phạm trù abel, các môđun, hay các phức gồm chúng, và mỗi lần văn bản đều nói rõ là loại nào. Mọi phức đều là phức đối xích: vi phân $d^i\colon C^i \to C^{i+1}$ tăng bậc lên 1. Một phức xích, có vi phân $d_i\colon C_i \to C_{i-1}$ giảm bậc, được đọc theo cách này bằng quy ước $C^i = C_{-i}$. A6 và G5 viết các phức xích. $H^i(C)$ là đối đồng điều của một phức và $H_i(C)$ là đồng điều của nó, nên $H_i(C) = H^{-i}(C)$.

$C[n]$ là phức $C$ dịch chuyển $n$ bước sang trái, nên $C[1]^i = C^{i+1}$, và vi phân của nó nhận dấu $(-1)^n$. $\operatorname{cone}(f)$ là nón của một cấu xạ giữa các phức, và $\operatorname{Tot}(C)$ là phức toàn phần của một phức kép. $\operatorname{Hom}^\bullet(A, B)$ là phức các đồng cấu mọi bậc. $\mathsf{Ch}(\mathcal{A})$, $\mathsf{K}(\mathcal{A})$ và $\mathsf{D}(\mathcal{A})$ là phạm trù các phức, phạm trù đồng luân và phạm trù dẫn xuất. Các dấu $+$, $-$ và $b$ ở phía trên chúng chỉ các phức bị chặn dưới, bị chặn trên, và bị chặn cả hai phía.

$F$ và $G$ là các hàm tử cộng tính. $R^iF$ và $L_iF$ là các hàm tử dẫn xuất của $F$, còn $\mathbf{R}F$ và $\mathbf{L}F$ là các hàm tử giữa các phạm trù dẫn xuất. $\delta$ là một cấu xạ nối. $\operatorname{Ext}^i_R(M, N)$ và $\operatorname{Tor}_i^R(M, N)$ là các hàm tử dẫn xuất của Hom và của tích tensor trên vành $R$. Trong các Chương 6 và 10, $G$ cũng là một nhóm. Khi đó $A^G$ và $A_G$ là nhóm bất biến và nhóm đối bất biến của một $G$-môđun $A$, còn $H^n(G, A)$ và $H_n(G, A)$ là đối đồng điều và đồng điều của $G$ với hệ số trong $A$.

$\mathcal{F}$ và $\mathcal{G}$ là các bó nhóm abel, mà F6 viết là $F$ và $G$. $H^i(X, \mathcal{F})$ là đối đồng điều của không gian $X$ với giá trị trong bó, viết với một dấu phẩy. Trong G5, đối đồng điều kỳ dị $H^n(X; G)$ có dấu chấm phẩy. $\mathfrak{g}$ là một đại số Lie và $U(\mathfrak{g})$ là đại số bao của nó. $HH^n(A, M)$ là đối đồng điều Hochschild. $E_r^{p,q}$ là một số hạng trên trang $r$ của một dãy phổ, với $p$ trên trục ngang và $q$ trên trục dọc, và $d_r$ là vi phân của nó. Một tham chiếu như “A6, Mục 5.3” chỉ đến một mục của A6.

## Bốn phần

Phần I, các Chương 1 đến 4, là về các phức và các hàm tử dẫn xuất. Chương 1 định nghĩa phức, đồng luân và tựa đẳng cấu, và chốt các dấu. Chương 2 tìm ra dãy khớp dài của một dãy khớp ngắn các phức, và cho thấy nó là dãy của một nón. Chương 3 lấy giải thức của môđun, bó và phức bằng các vật xạ ảnh hay nội xạ. Chương 4 định nghĩa các hàm tử dẫn xuất, đặc trưng chúng bằng một tính chất phổ dụng, và dùng chúng cho các bó trên đoạn thẳng và trên đường tròn.

Phần II, các Chương 5 đến 7, là về đối đồng điều của vành, nhóm và đại số. Chương 5 nghiên cứu $\operatorname{Ext}$ và $\operatorname{Tor}$, và chứng minh định lý syzygy của Hilbert. Chương 6 nghiên cứu đối đồng điều của nhóm, và dùng nó cho các mở rộng của nhóm, cho các trường và cho các đại số chia. Chương 7 làm điều tương tự cho đại số Lie và cho đại số kết hợp, nơi nhóm đối đồng điều thứ hai mô tả các biến dạng.

Phần III, các Chương 8 đến 10, là về các dãy phổ. Chương 8 giải thích một dãy phổ là gì và cách đọc nó. Chương 9 dựng các dãy phổ của một phức có lọc và của một phức kép. Chương 10 chứng minh cột mốc, và tính toán với nó cho nhóm, cho ánh xạ liên tục và cho phủ mở.

Phần IV, các Chương 11 đến 13, là về các phạm trù dẫn xuất. Chương 11 đưa ra các tiên đề của một phạm trù tam giác, và nghịch đảo các cấu xạ bằng các phân thức. Chương 12 dựng phạm trù dẫn xuất, trong đó một môđun và các giải thức của nó đẳng cấu với nhau. Chương 13 định nghĩa các hàm tử dẫn xuất giữa các phạm trù dẫn xuất. Nó kết thúc với hai đại số có phạm trù môđun không tương đương nhưng có phạm trù dẫn xuất tương đương.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng. Chương trình của @fig:a10-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: các Chương 1 đến 4, các Mục 5.1 đến 5.4 và 6.1 đến 6.7, Chương 8, các Mục 9.1 đến 9.4, và các Mục 10.1 đến 10.6.
- Lộ trình đến hình học đại số và G14: các Chương 1 đến 5, 8 và 9, các Mục 10.2, 10.3 và 10.7, và các Chương 11 đến 13.
- Lộ trình đến T6 Lý thuyết trường các lớp: các Chương 1 đến 6 và 8 đến 10.
- Lộ trình đến A19 Biểu diễn quiver: các Chương 1 đến 5 và 11 đến 13, bỏ các Mục 13.3 và 13.6.
- Lộ trình đến A16 Vành Cohen-Macaulay: các Chương 1 đến 5, 8 và 9.
- Lộ trình đến G10 Lý thuyết đồng luân: các Chương 1 đến 6 và 8 đến 12.
- Một khóa học một học kỳ: các Chương 1 đến 4, các Mục 5.1 đến 5.6 và các Mục 6.1 đến 6.6.
