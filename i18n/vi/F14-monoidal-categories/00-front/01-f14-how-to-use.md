---
title: Cách dùng cuốn sách này
source: content/F14-monoidal-categories/00-front/01-f14-how-to-use.md
source_hash: "0e883290"
translator: agent
reviewed_by: ""
---

Có hai nhóm cấp 8 dễ bị nhầm với nhau. Một là nhóm $D_4$ các phép đối xứng của hình vuông. Nhóm kia là nhóm $Q_8$ các quaternion $\pm 1$, $\pm i$, $\pm j$, $\pm k$. Trên các số phức, mỗi nhóm có bốn biểu diễn có số chiều 1 và một biểu diễn bất khả quy $V$ có số chiều 2. Hai bảng đặc trưng bằng nhau. Trong cả hai trường hợp, $V \otimes V$ là tổng của bốn đường thẳng. Vậy một người chỉ có bảng đặc trưng không thể phân biệt hai nhóm.

Bây giờ hãy nhìn thêm một điều. Một trong bốn đường thẳng trong $V \otimes V$ gồm các vectơ mà không phần tử nào của nhóm làm thay đổi. Đổi chỗ hai nhân tử của $V \otimes V$. Đường thẳng này biến thành chính nó, và mỗi vectơ của nó được nhân với một dấu. Với $D_4$, dấu là $+1$, còn với $Q_8$, dấu là $-1$. Phép đổi chỗ là một ánh xạ $V \otimes V \to V \otimes V$ giữa các biểu diễn. Bảng đặc trưng không ghi lại nó, còn phạm trù các biểu diễn thì có.

Bằng cách này ta có thể tìm lại được bao nhiêu phần của một nhóm? Câu trả lời là toàn bộ. Lấy các biểu diễn hữu hạn chiều của một nhóm hữu hạn $G$, các ánh xạ giữa chúng và các tích tensor của chúng. Lấy thêm hàm tử quên đi tác động và giữ lại không gian. Khi đó $G$ là nhóm gồm mọi tự đẳng cấu tự nhiên của hàm tử này mà tôn trọng tích tensor. Điều đó đúng trên mọi trường. Điều đó cũng đúng cho các nhóm được cho bởi các phương trình đa thức, chẳng hạn $\mathrm{SL}_2$. Các định lý này có tên là phép dựng lại Tannaka, và định lý cuối ở dạng của Deligne và Milne (1982). Chúng là cột mốc của cuốn sách.

Một phạm trù có một tích tensor là một phạm trù monoidal. Các không gian vectơ có một tích như thế, và các tập hợp, các không gian phân bậc, các bện, các hàm tử từ một phạm trù tới chính nó, và các biểu diễn của một nhóm cũng vậy. Tích này chỉ kết hợp sai khác một đẳng cấu, và các chương đầu chỉ ra cách tính toán mặc dù vậy. Công cụ tốt nhất là một hình vẽ: một ánh xạ là một hộp, một vật là một sợi, và một tích tensor đặt hai hình vẽ cạnh nhau. Cuốn sách này chứng minh rằng một hình vẽ như thế là một chứng minh. @fig:f14-chapter-graph cho thấy đường đi.

::: figure fig:f14-chapter-graph {fig=f14-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung cho bốn phần. Các Chương 10 và 11, được tô nền, chứng minh cột mốc. Một mũi tên từ một chương tới một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó một đường đi theo các mũi tên dẫn tới nó. Hình chỉ vẽ những mũi tên không thay được bằng một đường đi khác theo các mũi tên. Thường chỉ cần vài mục của chương trước. Ví dụ, chứng minh của cột mốc trong Chương 11 chỉ cần một mục của Chương 8 và một mục của Chương 9.
:::

## Vì sao nên đọc

Nhiều chứng minh trong đại số có cùng một dạng. Bạn viết một chuỗi ánh xạ giữa các tích tensor, bạn dời một dấu ngoặc, bạn dùng một vật đơn vị, và bạn hy vọng rằng không bước nào phụ thuộc vào một cách chọn. Các phạm trù monoidal làm thay bạn phần việc này. Một định lý của Mac Lane nói rằng mọi cách chọn đó cho cùng một ánh xạ, và các biểu đồ dây cho thấy phần của chứng minh chứa ý tưởng. Một chứng minh có mười dòng công thức thường là một hình vẽ trong đó một sợi được kéo thẳng.

Lý do thứ hai là một định nghĩa bao gồm nhiều đối tượng. Một vật vị nhóm trong phạm trù các tập hợp là một vị nhóm, trong các nhóm abel nó là một vành, và trong các hàm tử từ một phạm trù tới chính nó, nó là một đơn tử. Một vật đối ngẫu là một không gian đối ngẫu, và nó cũng là một hàm tử liên hợp. Một phạm trù có các tập cấu xạ được thay bằng các khoảng cách là một không gian mêtric. Bạn chứng minh một định lý một lần và đọc nó ở mỗi nơi trong số đó.

Khi đọc xong cuốn sách, bạn có thể:

- chứng minh rằng một biểu đồ gồm các phép kết hợp và các phép đơn vị là giao hoán, và nói định lý nhất quán không bao gồm những biểu đồ nào;
- thay một phép tính dài với các tích tensor bằng một hình vẽ, và nói vì sao hình vẽ là một chứng minh;
- kiểm tra rằng một đại số là một song đại số, tìm ánh xạ đối cực của nó, và tính các phần tử kiểu nhóm của nó;
- dùng các bện để quyết định hai hợp thành của các phép bện có bằng nhau trong mọi phạm trù monoidal bện hay không;
- tìm vật đối ngẫu của một vật, kéo thẳng một dây, và tính các vết và các số chiều;
- đọc một không gian mêtric như một phạm trù làm giàu, và dùng bổ đề Yoneda ở đó;
- tính toán với các mút và các đối mút, hợp thành các profunctor, và mở rộng một tích tensor từ một phạm trù nhỏ tới các tiền bó của nó;
- biến một phép đối nhân của một đại số thành một tích tensor của các môđun của nó, và ngược lại;
- dựng lại một nhóm hữu hạn từ các biểu diễn của nó và các tích tensor của chúng, trên mỗi trường;
- chứng minh định lý của Deligne và Milne về các phạm trù Tannaka trung hòa;
- nói định lý năm 2002 của Deligne khẳng định điều gì, chứng minh của nó có những bước nào, và vì sao cần giả thiết của nó về sự tăng trưởng.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất của một chương trình sau đại học, đã học xong F6 Lý thuyết phạm trù và A8 Biểu diễn của nhóm hữu hạn. Nó cũng dành cho người lớn tự học. Một cuốn sách về sau dùng nó trực tiếp. Đó là F25 Phạm trù tensor, cuốn dẫn tiếp tới X7 Lý thuyết trường tôpô và X12 Tôpô lượng tử.

Bạn không cần nhóm Lie, lược đồ, nút hay vật lý. Bạn cần những phần sau của các cuốn sách trước.

- Từ F6: các Chương 1 đến 6 về phạm trù, hàm tử, tương đương, bổ đề Yoneda, giới hạn và phép liên hợp, và Chương 10, chương giới thiệu các phạm trù monoidal. Thêm các Mục 8.2 đến 8.4 về đơn tử, các Mục 9.2 đến 9.5 về phạm trù abel, và các Mục 11.5 và 11.6 về tính trù mật, mút và đối mút.
- Từ A8: các Chương 1 và 2 về biểu diễn và định lý Maschke, các Mục 3.2 đến 3.4 về đặc trưng, và Mục 4.4 về bảng của các nhóm nhỏ. Chương 9 về các bảng Young được dùng trong Chương 12. Mục 10.3 về chỉ số Frobenius-Schur và Mục 11.1 về môđun trong đặc số $p$, mỗi mục được dùng một lần.
- Từ A6: các Chương 5 và 6 về tích tensor và Hom, các Mục 8.1 đến 8.3 về đại số tensor, đại số đối xứng và đại số ngoài, và Chương 9 về độ dài. Thêm Mục 7.4 về môđun phẳng, các Mục 10.2 và 10.3 về môđun nửa đơn, các Mục 11.4 và 11.7 về vành nửa đơn, và các Mục 14.3 và 14.4 về định lý Morita.
- Từ A2: Chương 3 về không gian đối ngẫu và Chương 11 về tích tensor. Mục 5.7 về phân tích Jordan-Chevalley và các Mục 12.2 và 12.7 về lũy thừa ngoài và lũy thừa đối xứng được dùng một hoặc hai lần.
- Từ A3: Mục 6.3 về các chuyển vị và dấu, và các Mục 11.1 đến 11.3 về nhóm tự do và cách trình bày nhóm.
- Từ N3: các Mục 3.1, 3.2 và 3.5 về không gian mêtric đầy đủ, cho mục cuối của Chương 7.

F6, Chương 10 phát biểu định lý nhất quán và cho ý tưởng của chứng minh. Cuốn sách này có toàn bộ chứng minh, kể cả với các vật đơn vị. Nó nhắc lại các định nghĩa của chương đó trong vài dòng rồi dùng chúng, nên hãy đọc lại F6, Chương 10 trước khi bạn bắt đầu.

Bao đóng của cuốn sách này còn có A1, A4, F1, F3, G1 và N1, và các cuốn sách phổ thông. Hãy làm bài kiểm tra @sec:f14-are-you-ready trước. Nó mất khoảng 60 phút. Mỗi đáp án ghi tên mục dạy kỹ năng đó, nên một câu sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà chương trả lời, trên một ví dụ mà bạn có thể giữ trong đầu.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ giải sẵn với số cụ thể. Một chứng minh dài bắt đầu bằng kế hoạch của nó, viết bằng lời. Một khung có tên "Lỗi hay gặp" chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình bằng ngôn ngữ Go. Ví dụ là phép kiểm tra ngũ giác cho một nhóm hữu hạn, nhóm bện tác động lên một nhóm tự do, và phép tìm mọi họ ánh xạ tôn trọng tích tensor. Các chương trình nằm trong thư mục `examples/F14` của mã nguồn cuốn sách, với các phép thử kiểm tra các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có các phạm trù monoidal, bện, cứng và làm giàu, định lý nhất quán, đại số Hopf, tích chập Day, và phép dựng lại Tannaka cho nhóm hữu hạn. Chúng tôi không tìm thấy trong đó nhóm bện, đối môđun, vết phạm trù hay phạm trù Tannaka. Vậy các định lý của Chương 11 và 12 vẫn còn chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. "Tự kiểm tra" ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Hai trong số đó là định lý của Joyal và Street về các hình vẽ chuyển động trong mặt phẳng, và định lý của Deligne trong Chương 12. Bài viết đánh dấu từng định lý đó bằng cụm từ "được phát biểu" và ghi tên nguồn của nó. Không kết quả nào có chứng minh đầy đủ dựa vào một định lý như thế. Một vài kết quả có dựa vào một định lý như thế, và mỗi kết quả đó nêu tên định lý được phát biểu ngay trong những từ đầu tiên. Khi bài viết nói rằng một câu hỏi còn mở, nó ghi ngày.

Các Chương 9 và 10 kết thúc bằng một mục cho thấy chỗ chương gặp một tập sách khác. Tiêu đề hoặc các dòng đầu của mục đó ghi tên tập sách. Không mục nào về sau của cuốn sách này dùng một mục như thế.

## Cách đọc

Hãy vẽ trong khi đọc. Với mỗi đẳng thức trong các Chương 3 đến 6, hãy tự vẽ hình, từ trên xuống dưới, trước khi bạn nhìn hình trong sách. Sau đó đặt ba câu hỏi.

1. Đẳng thức nằm trong phạm trù nào, và tích tensor ở đó là gì? Trong các tập hợp, mỗi phần tử có thể được sao chép, còn trong các không gian vectơ thì không. Nhiều chứng minh sai mang một thói quen từ phạm trù này sang phạm trù khác.
2. Một câu nói về một tính chất hay về một cấu trúc? Tự nó, một hàm tử chưa phải là monoidal. Nó trở thành monoidal khi bạn chọn hai họ ánh xạ, và cùng một hàm tử có thể có nhiều cách chọn.
3. Phía nào? Một vật đối ngẫu có thể đứng bên trái hoặc bên phải, và một bện có thể đi trên hoặc đi dưới. Các quy ước dưới đây quyết định điều này một lần cho cả cuốn sách.

Một số đối tượng trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới trên chúng.

- Các không gian được phân bậc bởi một nhóm. Chúng cho các phép kết hợp không thể bỏ đi trong Chương 1, các phép bện trong Chương 5, và các nhóm đơn giản nhất của Chương 11.
- Đại số nhóm của một nhóm hữu hạn và đối ngẫu của nó, tức là các hàm trên nhóm. Đó là hai đại số Hopf đầu tiên.
- Đại số bốn chiều của Sweedler. Nó là đại số Hopf nhỏ nhất trong đó cả phép nhân lẫn phép đối nhân đều không giao hoán.
- Các quan hệ giữa các tập hợp, trong đó mỗi tập hợp là đối ngẫu của chính nó.
- Đường thẳng lẻ. Nó có số chiều $-1$, và nó là lý do các siêu không gian vectơ xuất hiện trong định lý của Deligne.
- Các nhóm $D_4$ và $Q_8$ ở trang đầu.

## Ký hiệu

Các phạm trù là $\mathcal{C}$, $\mathcal{D}$ và $\mathcal{V}$, như trong F6. Tích tensor là $\otimes$ và vật đơn vị là $I$. Phép kết hợp là $\alpha \colon (A \otimes B) \otimes C \to A \otimes (B \otimes C)$, và các phép đơn vị là $\lambda \colon I \otimes A \to A$ và $\rho \colon A \otimes I \to A$. Phép bện là $\sigma_{A,B} \colon A \otimes B \to B \otimes A$. Trường được viết là $K$. "Hàm tử monoidal" có nghĩa là các ánh xạ $F(A) \otimes F(B) \to F(A \otimes B)$ là đẳng cấu. Nếu chúng chỉ là các ánh xạ, thì hàm tử là lỏng.

Một hợp thành $g \circ f$ có nghĩa là $f$ trước rồi $g$ sau. Trong một hình vẽ, hộp của $f$ đứng trên hộp của $g$, nên bạn đọc từ trên xuống dưới. Tích tensor đi từ trái sang phải. Trong hình vẽ của $\sigma_{A,B}$, sợi của $A$ đi từ góc trên bên trái tới góc dưới bên phải, và nó nằm đè lên trên sợi của $B$.

Đối ngẫu trái của $X$ là $X^*$, với phép lấy giá trị $X^* \otimes X \to I$ và phép đối lấy giá trị $I \to X \otimes X^*$. Đây là quy ước của cuốn sách của Etingof, Gelaki, Nikshych và Ostrik. Các sách khác đổi hai phía, và Mathlib gọi cùng vật này là một đối ngẫu phải. Các đối môđun là các đối môđun phải. Với các cách chọn này, một biểu diễn của một nhóm ở bên trái là một đối môđun ở bên phải, và bài viết nói rõ điều đó ở những chỗ cần.

Chữ $S$ là ánh xạ đối cực của một đại số Hopf, và $S_n$ là nhóm đối xứng. Nhóm bện với $n$ sợi là $B_n$. Mút và đối mút là $\int_c$ và $\int^c$, như trong F6. Một chỉ dẫn như "F6, Mục 10.4" chỉ tới một mục của F6.

## Bốn phần

Phần I, các Chương 1 đến 3, nói về các quy tắc tính toán. Chương 1 có các ví dụ, vật đơn vị, và các phép kết hợp mà không cách đổi ký hiệu nào bỏ đi được. Chương 2 chứng minh định lý nhất quán của Mac Lane: mỗi biểu đồ hình thức gồm các phép kết hợp và các phép đơn vị đều giao hoán. Chứng minh cho phạm trù tác động lên chính nó, như trong định lý Cayley cho các nhóm. Chương 3 chứng minh rằng các biểu đồ dây là đúng. Hai hình vẽ chỉ khác nhau bởi một phép dời các hộp độc lập có cùng giá trị trong mọi phạm trù monoidal, và không có đẳng thức nào khác đúng trong tất cả các phạm trù đó.

Phần II, các Chương 4 đến 6, thêm cấu trúc vào bên trong một phạm trù monoidal. Chương 4 có các vật vị nhóm cùng các môđun của chúng, các vật đối vị nhóm, và các đại số Hopf, kết hợp cả hai loại này. Chương 5 nói về việc đổi chỗ hai nhân tử. Nhân vật chính của nó là nhóm bện, và định lý chính của nó nói rằng các bện quyết định mỗi đẳng thức giữa các phép bện. Chương 6 nói về các vật đối ngẫu. Nó chứng minh rằng mọi phép biến đổi tự nhiên monoidal giữa các hàm tử monoidal là đẳng cấu nếu mọi vật có đối ngẫu, và nó định nghĩa các vết và các số chiều.

Phần III, các Chương 7 và 8, nói về hai công cụ. Trong Chương 7, các cấu xạ của một phạm trù lập thành một vật của một phạm trù khác, và một trong các ví dụ là một không gian mêtric. Chương 8 có phép tính với các mút và các đối mút. Nó cho một tích tensor của các hàm tử và tích chập của Day. Cả hai chương chỉ cần một ít của Chương 1, nên bạn có thể đọc chúng sớm.

Phần IV, các Chương 9 đến 12, nói về phép dựng lại Tannaka. Chương 9 đọc tích tensor của các biểu diễn từ một phép đối nhân. Chương 10 dựng lại một nhóm hữu hạn, và Chương 11 làm như thế cho các lược đồ nhóm afin trên một trường. Chương 12 hỏi còn lại gì nếu không cho sẵn hàm tử nào tới các không gian vectơ. Nó giải thích định lý của Deligne, và nó có các phạm trù trong đó một vật có số chiều $\frac12$.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và các chứng minh trong các mục của nó dùng, và chương trình của @fig:f14-chapter-graph kiểm tra điều này theo từng mục. Một số mục còn phát biểu một kết quả từ ngoài lộ trình, hoặc nhắc tên một kết quả để so sánh. Ở đó chỉ cần phát biểu.

- Cột mốc: các Mục 1.2, 1.3, 1.5, 1.6, 2.2 đến 2.5, 3.2 đến 3.4, 4.2 đến 4.5 và 4.8. Sau đó đọc các Mục 6.2 đến 6.4, 8.2, 9.3 và 11.2 đến 11.5.
- Nhóm hữu hạn: các Mục 1.2, 1.3, 1.5, 1.6, 2.2 đến 2.5, 3.2 đến 3.4, 4.2 đến 4.5 và 4.8. Sau đó đọc các Mục 6.2 đến 6.4, 9.2 và 10.2 đến 10.6.
- Hình vẽ: các Mục 1.2 đến 1.7, 2.2 đến 2.5, 3.2 đến 3.8, 5.2 đến 5.5 và 6.2 đến 6.7.
- Đại số Hopf: các Mục 1.2, 1.3, 1.5, 1.6, 2.2 đến 2.5 và 3.2 đến 3.4. Sau đó đọc Chương 4 và các Mục 6.2, 9.2, 9.3 và 9.6.
- Làm giàu và đối mút, một lộ trình bạn có thể đọc trước tiên: các Mục 1.2 và 1.5, và các Chương 7 và 8.
- Lộ trình tới F25 Phạm trù tensor: các Chương 1 đến 6, và các Mục 8.2 đến 8.6, 9.2 đến 9.7, 11.4, 12.2 và 12.7.
- Một khóa học một học kỳ: các Mục 1.2 đến 1.7, 2.2 đến 2.5, 3.2 đến 3.4, 4.2 đến 4.5 và 4.8. Sau đó đọc các Mục 5.2 đến 5.6, 6.2 đến 6.6, 9.2, 9.3 và 10.2 đến 10.6.
