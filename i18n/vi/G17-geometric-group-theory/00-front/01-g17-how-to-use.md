---
title: "Cách dùng cuốn sách này"
source: content/G17-geometric-group-theory/00-front/01-g17-how-to-use.md
source_hash: "52187d62"
translator: agent
reviewed_by: ""
---

Một cái máy có vài nút, và với mỗi nút có một nút hoàn tác nó. Máy có thể ở vô hạn trạng thái. Nhìn từ trạng thái nào, mạng các nút cũng trông giống như khi nhìn từ mọi trạng thái khác. Bạn không thể mở máy ra. Bạn bấm nút, và đếm số $b(n)$ các trạng thái có thể đến được sau không quá $n$ lần bấm.

Hai ví dụ cho thấy những gì có thể xảy ra. Một máy đếm các bước đi về phía đông và phía bắc có $b(n) = 2n^2 + 2n + 1$, vì thứ tự các bước không quan trọng. Bây giờ hãy lấy một máy có hai nút $a$ và $b$ cùng hai nút hoàn tác chúng. Giả sử hai dãy lần bấm cho cùng một trạng thái chỉ khi chúng trở thành một dãy duy nhất sau khi xóa các cặp lần bấm hoàn tác nhau. Máy này có $b(n) = 2 \cdot 3^n - 1$.

Bây giờ bạn đếm, và bạn thấy $b(n) \le 1000\,n^{20}$ với mỗi $n \ge 1$. Bạn không biết gì khác, và không biết quy tắc nào của máy. Bạn có thể nói gì về nó?

Bạn có thể nói gần như mọi điều. Các trạng thái tạo thành một nhóm $G$, và $G$ có một nhóm con lũy linh $N$ có chỉ số hữu hạn. Vậy $N$ được dựng từ hữu hạn nhóm abel, mỗi nhóm nằm trong tâm của phần còn lại. Đây là định lý Gromov về các nhóm có tăng trưởng đa thức, cột mốc của cuốn sách này. Số các trạng thái là một thông tin thô về kích thước của các hình cầu. Định lý biến nó thành một mệnh đề chính xác của đại số. @fig:g17-chapter-graph cho thấy mười một chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:g17-chapter-graph {fig=g17-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này, với tên gọi ngắn, trong các khung cho bốn phần. Các Chương 1 đến 3, được tô nền, chứa chứng minh của cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương mà từ đó có một dãy mũi tên đi đến nó. Một chương thường chỉ dùng vài mục của một chương khác, và các lộ trình đọc dưới đây có tính đến điều này. Hình chỉ vẽ các mũi tên mà không dãy mũi tên nào khác cho được.
:::

## Vì sao nên đọc

Hãy chọn hữu hạn phần tử sinh của một nhóm. Độ dài của một phần tử là số ít nhất các phần tử sinh có tích bằng nó, và nhờ vậy nhóm trở thành một không gian có khoảng cách. Một cách chọn khác của các phần tử sinh làm thay đổi khoảng cách, nhưng chỉ sai khác một nhân tử bị chặn. Điều còn lại là hình dạng của nhóm khi nhìn từ xa. Cuốn sách này hỏi hình dạng đó nói gì về đại số.

Ý tưởng này có ích theo cả hai chiều. Một nhóm tác động lên một không gian, chẳng hạn mặt phẳng hyperbolic, một cây hay một không gian Hilbert, và không gian đó cho bạn biết về nhóm. Nhóm cơ bản của một đa tạp compact là một nhóm như vậy, và nó giữ lại hình dạng của phủ phổ dụng khi nhìn từ xa. Cùng những ý tưởng này cho các thuật toán nhanh trên các từ, và cho các đồ thị thưa trong đó không có tập cạnh nhỏ nào cắt rời được một phần lớn. Chúng cũng cho cách chia một hình cầu thành các mảnh ghép lại được thành hai hình cầu.

Khi học xong cuốn sách, bạn có thể:

- vẽ một đồ thị Cayley, tính các độ dài và các hình cầu, và đọc các hệ thức như các vòng khép kín;
- quyết định trong các trường hợp đơn giản xem hai nhóm có cùng hình dạng khi nhìn từ xa hay không;
- tính sự tăng trưởng của một nhóm, và chứng minh định lý Gromov;
- chứng minh một nhóm là hyperbolic, giải bài toán từ của nó bằng thuật toán Dehn, và tìm các nhóm con tự do bằng bổ đề bóng bàn;
- đếm các đầu của một nhóm, và tách một nhóm có nhiều hơn một đầu;
- tìm cấu trúc của một nhóm từ tác động của nó lên một cây;
- quyết định một nhóm có amenable hay không, bằng các tập hợp, bằng các độ đo hoặc bằng chuẩn của một toán tử;
- chứng minh tính chất (T) từ một đồ thị hữu hạn, và dựng các đồ thị giãn nở từ tính chất đó;
- dùng các không gian có độ cong không dương để tìm các điểm bất động, các trục và các xuyến phẳng;
- tính toán với các phép xoắn Dehn trên một mặt;
- đọc một nhóm Artin vuông góc từ đồ thị của nó.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã biết nhóm, nhóm cơ bản và không gian Hilbert. Sách cũng dành cho người lớn tự học. Từ cuốn này bắt đầu A25 Nhóm hyperbolic và nhóm lập phương hóa, G18 Tôpô chiều thấp, G30 Dàn và tính cứng, và G33 Nhóm vi phôi.

Bạn không cần biết đa tạp nào ngoài các mặt, và không cần nhóm Lie hay xác suất. Bạn cần các phần sau của những cuốn trước.

- Từ A3 Nhóm: các Chương 2 đến 4, 7, 8, 10 và 11. Nhóm tự do và phép trình bày trong Chương 11 được dùng ở mọi chương, và nhóm lũy linh trong Chương 10 được dùng cho cột mốc.
- Từ G5 Tôpô đại số: các Chương 1 đến 5 cho nhóm cơ bản, các không gian phủ, tích tự do và danh sách các mặt compact. Các Chương 6 và 11 cho đồng điều và dạng giao, mà chỉ Chương 10 của cuốn sách này dùng nhiều.
- Từ G3 Đường cong và mặt: Mục 12.3 về mặt phẳng hyperbolic, và các Mục 9.4 và 10.3 về diện tích của tam giác và đa giác.
- Từ N7 Giải tích hàm: Chương 2 về không gian Hilbert và Chương 8 về phổ. Bạn cũng cần các Mục 3.2, 3.4 và 4.6 về chuẩn, không gian đối ngẫu và việc tách các tập lồi. Các Mục 11.3, 11.5 và 11.6 cho các đại số toán tử và các hàm của một toán tử. Các Chương 3, 7 và 8 của cuốn sách này dùng các mục đó, còn các chương khác chỉ cần rất ít từ N7.
- Từ N6 Độ đo: Mục 1.6 về các tập nghịch lý, và các Mục 12.4 và 12.5 về các độ đo dựng từ phiếm hàm.
- Từ F3 Lý thuyết tập hợp: siêu lọc trong Mục 9.2, cho một mục của Chương 2.

Bao đóng của cuốn sách này cũng chứa A1, A2, A4, F1, G1, N1, N2 và N3, và các tập phổ thông. Hãy làm bài kiểm tra @sec:g17-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Một ý tưởng được thấy lần đầu trên lưới $\mathbb{Z}^2$, trên nhóm tự do $F_2$ và trên nhóm Heisenberg nguyên. Sau đó là các định nghĩa, các định lý với chứng minh của chúng, và các ví dụ khác. Một chứng minh dài bắt đầu bằng kế hoạch của nó, viết bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Một trong số đó là thuật toán Dehn. Các thuật toán khác đếm các mặt cầu của một nhóm, rút gọn một từ trong một tích tự do hỗn hợp, hoặc tìm khe phổ của một đồ thị hữu hạn. Các chương trình nằm trong thư mục `examples/G17` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng với các giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có mêtric từ, nhóm tự do, tích tự do hỗn hợp, mở rộng HNN, các đầu của một đồ thị và dãy Følner. Nó chưa có tựa đẳng cự, nhóm hyperbolic và tính chất (T), nên phần lớn các định lý của cuốn sách này còn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Cột mốc có một chứng minh đầy đủ. Một vài định lý khác được phát biểu không kèm chứng minh, vì chứng minh của mỗi định lý đó cần cả một cuốn sách riêng. Ví dụ là định lý của Nielsen và Thurston về các mặt trong Chương 10 và định lý Agol trong Chương 11. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Khi một kết quả về sau dựa vào một định lý chỉ được phát biểu, văn bản cũng nói rõ điều đó.

## Cách đọc

Hãy đọc với một cây bút chì, và hãy vẽ. Phần lớn các ý tưởng của cuốn sách này là hình vẽ của một đồ thị có độ dài, và một chứng minh thường là một đường đi trong một hình như vậy.

Với mỗi tính chất của một nhóm, hãy hỏi ba câu.

Thứ nhất, nó có phụ thuộc vào các phần tử sinh không? Độ dài của một phần tử thì có. Bậc của sự tăng trưởng thì không.

Thứ hai, bạn có thấy được nó khi nhìn từ xa không? Hai nhóm tựa đẳng cự với nhau trông giống nhau khi nhìn từ xa. Mỗi chương nói rõ hai nhóm như vậy có chung những tính chất nào trong các tính chất của chương.

Thứ ba, nó nói gì về một nhóm con có chỉ số hữu hạn? Một nhóm con như vậy có cùng hình dạng với cả nhóm. Vì thế nhiều định lý của cuốn sách này tìm ra một nhóm con tốt có chỉ số hữu hạn, chứ không phải một nhóm tốt.

Một vài nhóm trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Lưới $\mathbb{Z}^2$, vốn phẳng.
- Nhóm tự do $F_2$, có đồ thị Cayley là một cây.
- Nhóm Heisenberg nguyên $H(\mathbb{Z})$, tức là nhóm các ma trận nguyên cỡ 3 có các số 1 trên đường chéo và các số 0 bên dưới. Các hình cầu của nó tăng như $n^4$, tuy nó chỉ có ba tọa độ.
- Nhóm người thắp đèn $L_2 = \mathbb{Z}/2 \wr \mathbb{Z}$. Hãy nghĩ đến một người đi dọc một con phố và bật tắt các ngọn đèn.
- Nhóm $BS(1, 2) = \langle a, t \mid tat^{-1} = a^2 \rangle$, trong đó phần tử $a^{2^n}$ có độ dài khoảng $2n$.
- Nhóm cơ bản của mặt đóng định hướng giống 2, trông giống mặt phẳng hyperbolic khi nhìn từ xa.

## Ký hiệu

Chữ $G$ chỉ một nhóm và $S$ là một tập hữu hạn các phần tử sinh. Số $|g|$ là độ dài từ của $g$, và $d(g, h) = |g^{-1}h|$ là mêtric từ. Đồ thị $\mathrm{Cay}(G, S)$ là đồ thị Cayley, có một cạnh từ $x$ đến $xs$ với mỗi $s$ trong $S$. Tập $B(n)$ là hình cầu bán kính $n$ quanh 1, và $b(n)$ là số phần tử của nó. Nhóm $F_n$ là nhóm tự do hạng $n$, và $a$ và $b$ là các phần tử sinh của $F_2$.

Ba quy ước được dùng trong cả cuốn sách. Các nhóm tác động từ bên trái. Một đường đi trong đồ thị Cayley bắt đầu tại $g$ và đọc từ $w$ thì kết thúc tại $gw$. Hoán tử là $[x, y] = xyx^{-1}y^{-1}$, như trong A3. Các sách khác nhau ở cả ba quy ước này.

Một tựa đẳng cự có hai hằng số $L \ge 1$ và $C \ge 0$. Số $\delta$ là hằng số của một không gian hyperbolic, và $\partial X$ là biên của không gian đó. Với một tập $A$ các đỉnh, $\partial A$ là tập các cạnh đi ra khỏi $A$. Nhóm $A *_C B$ là một tích tự do hỗn hợp. Toán tử lấy trung bình, cũng viết là $A$, biến một hàm $f$ trên $G$ thành một hàm khác. Giá trị của hàm này tại $x$ là trung bình của các số $f(xs)$ với $s$ trong $S$. Mặt $S_g$ là mặt đóng định hướng giống $g$, và $T_a$ là phép xoắn Dehn quanh một đường cong $a$. Một tham chiếu như “G5, Mục 4.6” chỉ đến một mục của G5.

## Bốn phần

Phần I, các Chương 1 đến 3, biến một nhóm thành một không gian. Chương 1 định nghĩa mêtric từ và nghiên cứu các hệ thức như các vòng khép kín. Chương 2 nói khi nào hai không gian có cùng hình dạng khi nhìn từ xa. Nó chứng minh rằng một nhóm có hình dạng của mỗi không gian tốt mà nhóm tác động lên. Chương 3 đếm các phần tử của các hình cầu và chứng minh cột mốc.

Phần II, các Chương 4 đến 6, là về các nhóm giống như cây. Trong Chương 4, các tam giác của một nhóm là các tam giác mỏng, như trong mặt phẳng hyperbolic. Chương 5 đếm các cách đi ra vô cực, và tìm ra một cây mà một nhóm có nhiều đầu tác động lên. Chương 6 đọc cấu trúc của một nhóm từ tác động của nó lên một cây.

Phần III, các Chương 7 và 8, dùng giải tích trên các nhóm. Chương 7 nghiên cứu các nhóm amenable, trong đó có những tập hữu hạn có biên nhỏ so với kích thước của chúng. Chương 8 nghiên cứu tính chất (T), nằm ở phía đối lập: một nhóm vô hạn có tính chất này không bao giờ amenable. Các thương hữu hạn của nó là các đồ thị giãn nở.

Phần IV, các Chương 9 đến 11, là về độ cong không dương và các mặt. Chương 9 định nghĩa độ cong không dương bằng các tam giác, không dùng đạo hàm nào. Chương 10 nghiên cứu các ánh xạ từ một mặt đến chính nó, sai khác một phép đẳng luân. Chương 11 dán các khối lập phương, và tìm ra những nhóm có các nhóm con mà bạn đọc được từ một đồ thị hữu hạn.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa các mục mà các định nghĩa và chứng minh của nó dùng, và chương trình của @fig:g17-chapter-graph kiểm tra điều này theo từng mục. Một vài ví dụ và nhận xét trích dẫn các mục khác, và bạn có thể bỏ qua chúng.

- Cột mốc: các Mục 1.1 đến 1.4, 1.6, 1.7, 2.1, 2.2 và 3.1 đến 3.8.
- Lộ trình đến A25 Nhóm hyperbolic và nhóm lập phương hóa: các Chương 1, 2, 4, 5, 6, 9 và 11.
- Lộ trình đến G18 Tôpô chiều thấp: các Chương 1, 2, 4, 5, 6 và 10.
- Lộ trình đến G30 Dàn và tính cứng: các Chương 1 đến 3, các Mục 5.1 đến 5.7 và 6.1 đến 6.8, và các Chương 7 đến 9.
- Lộ trình đến G33 Nhóm vi phôi: các Chương 1 và 2, các Mục 4.1 đến 4.6 và 6.1 đến 6.6, và Chương 10.
- Nhóm trên cây: các Chương 1, 2, 5 và 6.
- Giải tích trên nhóm: các Mục 1.1 đến 1.4, 1.6 đến 1.8, 2.1, 2.2, 3.1 đến 3.5 và 3.9, và Chương 7. Sau đó là các Mục 6.1 đến 6.6 và 6.8, và Chương 8.
- Một khóa học một học kỳ: Chương 1, và các Mục 2.1 đến 2.6, 3.1 đến 3.4 và 3.9. Sau đó là các Mục 4.1 đến 4.6, 5.1 đến 5.4, 6.1 đến 6.6 và 7.1 đến 7.5.
