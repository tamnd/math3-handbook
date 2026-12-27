---
title: Cách dùng cuốn sách này
source: content/G5-algebraic-topology/00-front/01-g5-how-to-use.md
source_hash: "bc3cb54d"
translator: agent
reviewed_by: ""
---

Lấy một hình vuông và dán các cạnh đối diện của nó, sao cho mũi tên của mỗi cặp chỉ cùng một hướng. Bạn được một mặt xuyến, bề mặt của một chiếc bánh vòng. Bề mặt của một hình lập phương là một mặt cầu được ghép từ các ô: nó có 8 đỉnh, 12 cạnh và 6 mặt, và $8 - 12 + 6 = 2$. Mặt xuyến dựng từ hình vuông có một đỉnh, vì bốn góc trở thành một điểm. Nó có hai cạnh và một mặt, và $1 - 2 + 1 = 0$. Giả sử số $V - E + F$ không phụ thuộc vào cách bạn cắt một mặt thành các ô. Khi đó mặt xuyến không phải là mặt cầu, dù bạn uốn nó thế nào. Cuốn sách này chứng minh rằng số đó không phụ thuộc vào các ô, ở Chương 8. Các vòng cho một chứng minh thứ hai. Trên mặt cầu, mỗi sợi dây thun khép kín có thể co lại thành một điểm mà không rời khỏi mặt. Trên mặt xuyến, một sợi dây vòng quanh lỗ thì không thể. Chương 2 biến các vòng thành một nhóm, nhóm cơ bản, và tìm ra rằng nhóm này là $\mathbb{Z}^2$ với mặt xuyến và $0$ với mặt cầu. Phương pháp của cả cuốn sách đều như vậy: gán cho mỗi không gian một đối tượng đại số không đổi khi không gian bị uốn, và tính đối tượng đó bằng tay. @fig:g5-chapter-graph cho thấy mười hai chương của cuốn sách trong ba phần và cách chúng phụ thuộc vào nhau.

::: figure fig:g5-chapter-graph {fig=g5-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này với tên rút gọn, trong các khung cho ba phần. Các Chương 1 đến 4 và 6 đến 8 được tô đậm là phần cốt lõi, cùng các Mục 5.1 đến 5.4 của Chương 5 được tô nhạt. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó, nên Chương 12 dùng các Chương 1 đến 10. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này. Chỉ những mũi tên không được cho bởi một đường đi khác theo các mũi tên mới được vẽ.
:::

## Vì sao nên đọc

Cuốn G1 Tôpô cho bạn biết khi nào hai không gian đồng phôi, nhưng nó cho ít cách để chứng tỏ rằng hai không gian không đồng phôi. Tính liên thông chứng tỏ rằng $\mathbb{R}$ và $\mathbb{R}^2$ khác nhau, và G1 để trường hợp tiếp theo, $\mathbb{R}^2$ và $\mathbb{R}^3$, lại cho cuốn sách này. Tôpô đại số gán cho mỗi không gian một nhóm, hoặc một vành, mà một phép đồng phôi giữ nguyên. Nếu các nhóm khác nhau thì các không gian khác nhau. Các nhóm cũng không đổi khi một không gian bị biến dạng, nên chúng nắm được hình dạng của một không gian chứ không phải kích thước của nó. Nhóm cơ bản đếm các vòng không thể co lại. Các không gian phủ trải phẳng một không gian, như đường thẳng trải phẳng đường tròn. Đồng điều đếm các lỗ ở mỗi số chiều, và dễ tính từ các ô. Đối đồng điều thêm một phép nhân, và đối ngẫu Poincaré, cột mốc của cuốn sách, chứng tỏ rằng đối đồng điều của một đa tạp đóng đã định hướng có tính đối xứng. Với các công cụ này bạn có thể chứng minh rằng $\mathbb{R}^m$ và $\mathbb{R}^n$ không đồng phôi khi $m \neq n$. Bạn có thể chứng minh rằng mỗi ánh xạ từ một đĩa đóng vào chính nó có một điểm bất động, và rằng có hai điểm xuyên tâm đối trên Trái Đất có cùng nhiệt độ và áp suất.

Khi học xong cuốn sách, bạn có thể:

- xác định hai không gian có cùng kiểu đồng luân hay không, và tìm một phép co rút biến dạng hoặc chứng tỏ rằng không có phép nào như vậy;
- tính nhóm cơ bản của một phức tế bào có số chiều 2 từ các ô của nó, và dùng phép abel hóa để xác định hai nhóm như vậy có khác nhau hay không;
- dựng các không gian phủ của một đồ thị hoặc một mặt từ các nhóm con của nhóm cơ bản của nó, và dùng tiêu chuẩn nâng;
- phân loại các mặt đóng bằng một từ của một đa giác, và gọi tên một mặt từ tính định hướng được và đặc trưng Euler của nó;
- tính đồng điều đơn hình, đồng điều kỳ dị và đồng điều tế bào, và dùng dãy khớp dài, phép cắt bỏ và dãy Mayer-Vietoris để tìm đồng điều của một không gian được dán từ các không gian đơn giản hơn;
- tính bậc của một ánh xạ giữa các mặt cầu, và chứng minh các định lý của Brouwer, của Borsuk và Ulam, và định lý bất biến miền;
- tính đối đồng điều với hệ số trong $\mathbb{Z}$ và $\mathbb{Z}/2$ bằng định lý hệ số phổ dụng, và vành tích cup của các mặt, các xuyến và các không gian xạ ảnh;
- chứng minh đối ngẫu Poincaré, và dùng nó để tìm vành đối đồng điều của $\mathbb{C}P^n$ và dạng giao của một mặt;
- tính một số Lefschetz, và đếm các điểm bất động và các điểm tuần hoàn của một ánh xạ tuyến tính của mặt xuyến.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong G1 Tôpô và A4 Vành. Nó cũng dành cho người lớn tự học ngoài trường đại học, cùng bạn bè hoặc trong một nhóm học. Đây là cuốn sách tôpô của năm thứ ba. Mười hai cuốn sách về sau bắt đầu từ nó, về hình học, lý thuyết đồng luân, phân tích dữ liệu, đồ thị, logic và giải tích. @sec:g5-where-next ở cuối cuốn sách nêu tên các cuốn đó và nói mỗi cuốn lấy gì từ cuốn sách này.

Từ G1, bạn cần các Chương 1 đến 7, các Mục 10.1, 10.2 và 10.4, và Mục 12.4, như G1 nói trong lộ trình của nó đến cuốn sách này. Chúng cho không gian thương, với đường tròn, mặt xuyến, chai Klein và mặt phẳng xạ ảnh được dán từ một hình vuông, cùng tổng nêm và không gian quỹ đạo. Chúng cũng cho các không gian liên thông đường, các không gian compact và Hausdorff, đa tạp, và các phép đồng luân xem như các đường đi trong một không gian các ánh xạ. Từ A4, bạn cần các Chương 1, 2 và 4 cho vành và miền iđêan chính, và các Chương 8 và 9 cho môđun, dãy khớp và dạng chuẩn Smith.

Bao đóng các kiến thức cần có của cuốn sách này còn gồm A3, A2, A1, N3, N1, F3 và F1, và các cuốn sách phổ thông. Từ A3, bạn cần các Chương 1 đến 4, Chương 8 và Chương 11. Chúng cho phép abel hóa của một nhóm, tác động nhóm, nhóm abel tự do với dạng Smith trên $\mathbb{Z}$, và nhóm tự do với phép trình bày nhóm và định lý Nielsen-Schreier. Từ A2, bạn cần các dãy khớp của Mục 2.6, không gian đối ngẫu của Chương 3, tích tensor của Chương 11 và đại số ngoài của Chương 12. Từ A1, bạn cần vết và định thức, và từ N1, các điểm bất động của một ánh xạ. Từ N3, bạn cần bổ đề số Lebesgue của Mục 4.4 và các đường đi của Mục 6.5. Bổ đề Zorn, của F3, Mục 7.3, và A2, Mục 1.4, xuất hiện ở các Chương 3 và 9.

Hãy làm bài kiểm tra @sec:g5-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án ghi tên mục của G1, A3, A4 hoặc A2 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một không gian mà bạn tính toán được bằng tay. Sau đó nó đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước được đánh số, và chứng minh đi theo kế hoạch đó. Các chứng minh dài là định lý Seifert-van Kampen, phân loại các không gian phủ và các mặt, phép cắt bỏ, sự bằng nhau của đồng điều tế bào và đồng điều kỳ dị, định lý hệ số phổ dụng, đối ngẫu Poincaré và định lý xấp xỉ đơn hình. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với các chương trình bằng ngôn ngữ Go. Ví dụ là việc loại bỏ các điểm đập khỏi một không gian tôpô hữu hạn và việc đếm các nhóm con chỉ số $n$ của một nhóm tự do. Một ví dụ khác là đồng điều của một phức đơn hình tính bằng dạng chuẩn Smith của các ma trận biên của nó. Các chương trình nằm trong thư mục `examples/G5` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số của chúng với các giá trị mà bạn tính được bằng tay.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có phép đồng luân, nhóm cơ bản và grupoit cơ bản, ánh xạ phủ, phức xích và đồng điều. Nhiều định nghĩa và định lý của cuốn sách này được gắn với tên của chúng trong Mathlib, và mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng dài hoặc cần các công cụ của các cuốn sách về sau. Định lý Radó rằng mỗi mặt có một phép tam giác phân, và định lý Adams về bất biến Hopf nằm trong số đó. Văn bản đánh dấu từng định lý như vậy, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các ví dụ. Phần lớn các chương kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chương gặp một cuốn sách ngoài bao đóng ở đâu, chẳng hạn N2 Giải tích nhiều biến, G3 Đường cong và mặt, G4 Đa tạp hay N10 Hệ động lực. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy tính toán trước khi đọc một định lý. Sáu không gian trở lại trong mọi chương, và mỗi không gian là một đa giác hoặc một phức có ít ô.

- Đường tròn $S^1$: một đỉnh và một cạnh. Nhóm cơ bản của nó là $\mathbb{Z}$, và đồng điều của nó là $\mathbb{Z}$ ở bậc 0 và 1.
- Hình số tám $S^1 \vee S^1$: một đỉnh và hai cạnh. Nhóm cơ bản của nó là nhóm tự do trên hai chữ cái $a$ và $b$, trong đó $ab \neq ba$.
- Mặt xuyến $T^2$: hình vuông với từ $aba^{-1}b^{-1}$. Nhóm cơ bản của nó là $\mathbb{Z}^2$, và đồng điều của nó là $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$.
- Mặt phẳng xạ ảnh thực $\mathbb{R}P^2$: đĩa với từ $aa$. Nhóm cơ bản của nó có cấp 2, và $H_1(\mathbb{R}P^2) = \mathbb{Z}/2$. Hình vuông với từ $abab$ cũng cho $\mathbb{R}P^2$, nhưng các góc của nó rơi vào hai điểm, và văn bản báo cho bạn biết chỗ nào điều này quan trọng.
- Chai Klein $K$: hình vuông với từ $abab^{-1}$. Nhóm cơ bản của nó là $\langle a, b \mid abab^{-1} \rangle$, có phép abel hóa là $\mathbb{Z} \oplus \mathbb{Z}/2$.
- Các mặt cầu $S^n$: một điểm và một ô có số chiều $n$. Với $n \geq 2$ nhóm cơ bản là $0$, và đồng điều là $\mathbb{Z}$ ở bậc $0$ và $n$.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các không gian này. Sau đó hãy hỏi chứng minh tổng quát phải làm gì mà ví dụ không cho thấy. Văn bản cũng làm như vậy.

Hãy vẽ mỗi không gian. Phần lớn các không gian của cuốn sách này là các đa giác có các cạnh được dán theo từng cặp, hoặc được dựng từ một vài ô. Hãy vẽ đa giác, đánh dấu các mũi tên trên các cạnh của nó, và đi theo các góc để thấy những góc nào trở thành một điểm. Một hình vẽ các ô thường là toàn bộ phép tính.

Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Mặt xuyến với 7 đỉnh, 21 cạnh và 14 tam giác cho đồng điều $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$. Nhóm tự do hạng 2 có 1, 3, 13, 71 và 461 nhóm con chỉ số 1 đến 5. Bạn có thể kiểm tra các trường hợp nhỏ bằng tay và để các chương trình làm các trường hợp lớn hơn.

## Ký hiệu

$X$ và $Y$ là các không gian tôpô, và các ánh xạ là liên tục. $I$ là đoạn $[0, 1]$. $X \simeq Y$ nói rằng $X$ và $Y$ có cùng kiểu đồng luân, và $f \simeq g$ nói rằng các ánh xạ $f$ và $g$ đồng luân. $[X, Y]$ là tập các lớp đồng luân của các ánh xạ từ $X$ đến $Y$. $\pi_1(X, x_0)$ là nhóm cơ bản của $X$ tại điểm $x_0$, và $f_*$ là đồng cấu mà một ánh xạ $f$ cảm sinh. $G * H$ là tích tự do của hai nhóm, và $X \vee Y$ là tổng nêm của hai không gian. $S^n$ là mặt cầu đơn vị trong $\mathbb{R}^{n+1}$ và $D^n$ là đĩa đơn vị đóng trong $\mathbb{R}^n$. $\mathbb{R}P^n$ và $\mathbb{C}P^n$ là các không gian xạ ảnh thực và phức, và $L(m, r)$ là một không gian thấu kính. $T^n$ là mặt xuyến có số chiều $n$, $K$ là chai Klein, và $M \# N$ là tổng liên thông của hai mặt hoặc hai đa tạp.

$C_n(X)$ là nhóm các $n$-xích kỳ dị của $X$ và $\partial$ là ánh xạ biên. $H_n(X)$ là đồng điều kỳ dị của $X$, $\tilde{H}_n(X)$ là đồng điều rút gọn, $H_n(X, A)$ là đồng điều của một cặp, và $H_n(X; G)$ là đồng điều với hệ số trong một nhóm abel $G$. $H^n(X; G)$ là đối đồng điều, và $\delta$ là ánh xạ đối biên. Trong cuốn sách này $\delta$ luôn là một đối biên, và văn bản viết delta Kronecker bằng lời. $\operatorname{Ext}$ và $\operatorname{Tor}$ là các nhóm của Chương 9, và $\otimes$ là tích tensor của các nhóm abel. $\alpha \smile \beta$ là tích cup và $\alpha \frown \mu$ là tích cap. $[M]$ là lớp cơ bản của một đa tạp đóng đã định hướng $M$. $\chi(X)$ là đặc trưng Euler, $\deg f$ là bậc của một ánh xạ giữa các mặt cầu, và $L(f)$ là số Lefschetz của một ánh xạ $f$. Như vậy chữ $L$ vừa chỉ một không gian thấu kính vừa chỉ một số Lefschetz, và các đối số phân biệt chúng: một không gian thấu kính có hai số, một số Lefschetz có một ánh xạ. Ở Mục 12.7, $\ell_k$ với một chỉ số là số Lucas. Một tham chiếu như “G1, Mục 12.4” chỉ đến một mục của G1. Một phát biểu được đánh số của một cuốn sách trước được trích dẫn theo cùng cách, với tên cuốn sách đứng trước, như “A3, Định lý” và số của nó.

## Ba phần

Phần I, các Chương 1 đến 4, nói về đồng luân và nhóm cơ bản. Chương 1 định nghĩa tương đương đồng luân, phép co rút biến dạng, nón và phép treo, và kết thúc với các không gian tôpô hữu hạn, nơi kiểu đồng luân là một câu hỏi về các thứ tự hữu hạn. Chương 2 dựng nhóm cơ bản, tính nó cho đường tròn, và chứng minh định lý điểm bất động Brouwer trong số chiều 2 và định lý cơ bản của đại số. Chương 3 chứng minh định lý Seifert-van Kampen, định lý tính nhóm cơ bản của một không gian được dán từ các mảnh, và tìm các nhóm của cả sáu không gian thử và của nút ba lá. Chương 4 phân loại các không gian phủ của một không gian theo các nhóm con của nhóm cơ bản của nó, và đưa ra các chứng minh tôpô cho các định lý của A3 về nhóm tự do.

Phần II, các Chương 5 đến 8, nói về phức tế bào và đồng điều. Chương 5 dựng các phức CW và phân loại các mặt đóng bằng các từ của đa giác. Chương 6 định nghĩa đồng điều đơn hình và đồng điều kỳ dị và chứng minh rằng các ánh xạ đồng luân cảm sinh cùng một ánh xạ trên đồng điều. Chương 7 chứng minh phép cắt bỏ, với dãy khớp dài và dãy Mayer-Vietoris, và tính đồng điều của các mặt cầu. Các hệ quả của nó là tính bất biến của số chiều và định lý bất biến miền. Chương 8 tính đồng điều từ các ô, với bậc của một ánh xạ, và chứng minh rằng đặc trưng Euler không phụ thuộc vào các ô.

Phần III, các Chương 9 đến 12, nói về đối đồng điều và đối ngẫu. Chương 9 định nghĩa đối đồng điều và chứng minh định lý hệ số phổ dụng với các nhóm Ext và Tor. Chương 10 đặt một phép nhân lên đối đồng điều, tích cup, và chứng minh công thức Künneth và định lý Borsuk-Ulam trong mọi số chiều. Chương 11 định nghĩa định hướng và lớp cơ bản của một đa tạp, và chứng minh đối ngẫu Poincaré. Chương 12 chứng minh định lý điểm bất động Lefschetz, với xấp xỉ đơn hình, và đếm các điểm bất động của các ánh xạ tuyến tính của mặt xuyến.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và phần lớn các lộ trình sau phần cốt lõi dẫn đến một nhóm sách về sau. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến.

- Phần cốt lõi, cho mọi bạn đọc: các Chương 1 đến 4, các Mục 5.1 đến 5.4, và các Chương 6 đến 8.
- Lộ trình đến cột mốc: phần cốt lõi, rồi các Mục 5.5 đến 5.7 và các Chương 9 đến 11.
- Lộ trình đến G17 Lý thuyết nhóm hình học: các Chương 1 đến 5.
- Lộ trình đến G6 Mặt Riemann: các Chương 1 đến 8, các Mục 9.1 đến 9.5, các Mục 10.1 đến 10.3, và Chương 11.
- Lộ trình đến G9 Tôpô vi phân, G10 Lý thuyết đồng luân và G11 Các lớp đặc trưng: tất cả các chương.
- Lộ trình đến C30 Phân tích dữ liệu tôpô: phần cốt lõi, rồi Chương 9.
- Một khóa học một học kỳ: phần cốt lõi, với các Mục 5.5 và 5.6 làm một đồ án.
