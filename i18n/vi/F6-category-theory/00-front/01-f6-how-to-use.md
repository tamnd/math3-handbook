---
title: Cách dùng cuốn sách này
source: content/F6-category-theory/00-front/01-f6-how-to-use.md
source_hash: "b5a5d338"
translator: agent
reviewed_by: ""
---

Cuốn A3 đã chứng minh rằng một ánh xạ từ các phần tử sinh của một nhóm tự do vào một nhóm $G$ mở rộng được thành đúng một đồng cấu vào $G$. Cuốn A4 đã chứng minh rằng một đồng cấu vành từ $R$ đến $S$ cùng với một phần tử được chọn của $S$ cho đúng một đồng cấu vành từ $R[x]$ đến $S$. Cuốn G1 đã chứng minh rằng hai ánh xạ liên tục vào $X$ và vào $Y$ cho đúng một ánh xạ liên tục vào tích $X \times Y$. Mỗi kết quả này được chứng minh riêng, trong cuốn sách riêng của nó. Chúng là cùng một phát biểu, và cuốn sách này chứng minh nó một lần. Lý thuyết phạm trù là ngôn ngữ trong đó “cùng một phát biểu” có một nghĩa chính xác. Một phạm trù có các vật và các mũi tên giữa chúng. Các nhóm và các đồng cấu tạo thành một phạm trù, các vành và các đồng cấu vành tạo thành một phạm trù khác, các không gian và các ánh xạ liên tục tạo thành phạm trù thứ ba, và các phần tử của một tập sắp thứ tự bộ phận cùng quan hệ thứ tự của nó tạo thành phạm trù thứ tư. Một phát biểu về các mũi tên đúng trong mọi phạm trù thì đúng trong cả bốn phạm trù đó. @fig:f6-chapter-graph cho thấy năm phần của cuốn sách và các phần phụ thuộc nhau thế nào.

::: figure fig:f6-chapter-graph {fig=f6-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này trong năm phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Các Phần III, IV và V đều dùng Phần II, và chúng không dùng nhau, nên sau Phần II bạn có thể đọc chúng theo thứ tự nào cũng được.
:::

## Vì sao nên đọc

Những cách dựng giống nhau xuất hiện lặp lại trong đại số, tôpô và logic: tích, thương, vật tự do, đối ngẫu, hạt nhân, việc dán các mảnh lại với nhau. Lý thuyết phạm trù gọi tên mỗi cách dựng một lần, bằng tính chất làm cho nó duy nhất, và chứng minh các sự kiện về nó một lần. Nhóm tự do trên một tập, abel hóa của một nhóm, môđun tự do trên một tập và compact hóa Stone-Čech của một không gian đều là các liên hợp trái. Vì vậy chúng đều bảo toàn đối giới hạn, và một định lý thay cho bốn chứng minh. Bổ đề Yoneda nói rằng ta biết một vật khi ta biết các ánh xạ vào nó, và đó là lý do vì sao một tính chất phổ dụng xác định một vật sai khác đúng một đẳng cấu. Lý thuyết phạm trù cũng là ngôn ngữ của các cuốn sách đi sau cuốn này. Đại số đồng điều (A10), lược đồ (G13), lý thuyết topos (F10) và phạm trù monoidal (F14) được viết bằng ngôn ngữ đó, và phần lớn toán học nghiên cứu cũng vậy. Thư viện Mathlib của Lean có một phần lớn về lý thuyết phạm trù, với các phạm trù nhóm, vành, môđun và không gian, và Chương 13 đọc phần đó.

Khi học xong cuốn sách, bạn có thể:

- nhận ra một phạm trù, một hàm tử và một phép biến đổi tự nhiên trong đại số, tôpô và thứ tự, và kiểm tra các tiên đề trên một ví dụ hữu hạn;
- xác định những cấu xạ nào là đơn cấu, toàn cấu và đẳng cấu trong Set, Grp, Ring, Top và trong một tập sắp thứ tự bộ phận, và dùng tính đối ngẫu để giảm một nửa công việc;
- chứng minh rằng một hàm tử là một tương đương bằng cách chứng minh nó đầy và trung thành, và toàn ánh trên các vật sai khác đẳng cấu, và tính một khung;
- phát biểu và chứng minh bổ đề Yoneda, và dùng nó để chứng minh rằng một vật có một tính chất phổ dụng là duy nhất sai khác một đẳng cấu duy nhất;
- tính giới hạn và đối giới hạn trong Set, Grp, Top và trong một tập sắp thứ tự bộ phận, dựng mọi giới hạn từ tích và bộ cân bằng, và đọc các tích, không gian con, thương và phép dán của G1 như giới hạn và đối giới hạn;
- tìm các hàm tử liên hợp của một hàm tử, chứng minh rằng liên hợp phải bảo toàn giới hạn, và đọc nhóm tự do, abel hóa, compact hóa Stone-Čech và luật mũ như các phép liên hợp;
- chứng minh định lý hàm tử liên hợp tổng quát của Freyd và dùng nó để có nhóm tự do và compact hóa Stone-Čech mà không cần một cách dựng;
- tính các đại số trên đơn tử danh sách, đơn tử tập lũy thừa và đơn tử siêu lọc, và dùng định lý Beck để xác định một hàm tử có tính đơn tử hay không;
- săn biểu đồ trong một phạm trù abel: chứng minh bổ đề năm và bổ đề con rắn, và kiểm tra các hàm tử có khớp trái và khớp phải hay không;
- đưa ra các cấu trúc monoidal trên Set, trên các không gian vectơ và trên các tự hàm tử của một phạm trù, và xác định một phạm trù có đóng Descartes hay không;
- tính một mở rộng Kan bằng công thức theo từng điểm, và viết một tiền bó thành một đối giới hạn của các tiền bó biểu diễn được;
- kiểm tra điều kiện bó, tính các thớ, bó hóa một tiền bó, và chuyển qua lại giữa bó và không gian étalé;
- đọc và viết các định nghĩa cơ bản của lý thuyết phạm trù trong Mathlib.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong A4 Vành và G1 Tôpô. Nó cũng dành cho người lớn tự học muốn nắm ngôn ngữ mà các cuốn sách sau năm thứ ba dùng để viết. Đây là cuốn sách về lý thuyết phạm trù của bộ sách. A10 Đại số đồng điều, G13 Lược đồ, F10 Lý thuyết topos, F14 Phạm trù monoidal và F15 Lịch sử toán học hiện đại bắt đầu từ nó.

Cuốn sách không bắt đầu từ con số không. Nhiều ví dụ của nó là các định lý bạn đã biết, và cuốn sách nhắc lại chúng bằng nhãn của chúng mà không chứng minh lại. Bạn cần những điều sau.

- Từ A3 Nhóm: Chương 3 về đồng cấu, nhóm thương và abel hóa, Chương 4 về tác động nhóm, Chương 8 về nhóm abel tự do, và Chương 11 về nhóm tự do.
- Từ A4 Vành: các Chương 1 và 2 về iđêan và vành thương, Chương 3 về trường các thương, Chương 5 về vành đa thức, và Chương 8 về môđun, môđun tự do và dãy khớp chẻ ra.
- Từ A2 Đại số tuyến tính nâng cao: Chương 2 về không gian thương và dãy khớp, Chương 3 về không gian đối ngẫu, ánh xạ đối ngẫu và không gian song đối ngẫu, và Chương 11 về tích tensor.
- Từ G1 Tôpô: các Chương 1 đến 3 về không gian, ánh xạ liên tục, không gian con, tích và thương, và Chương 5 về không gian compact. Bạn cũng cần các Chương 8 và 9 về siêu lọc, định lý Tychonoff và compact hóa Stone-Čech, và Chương 12 về luật mũ.
- Từ F3 Lý thuyết tập hợp: Chương 1 về lớp và về sự kiện rằng không có tập của mọi tập, và các Chương 6, 7, 9 và 11 về bản số, bổ đề Zorn, siêu lọc và vũ trụ trong Lean.

Hãy làm bài kiểm tra @sec:f6-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án ghi tên mục của A2, A3, A4, G1 hoặc F3 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục mở đầu bằng các ví dụ mà bạn đã biết từ các cuốn sách trước, rồi đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong các bước đánh số. Một chứng minh bằng săn biểu đồ được viết thành một danh sách các bước đánh số, và mỗi bước ghi tên mũi tên hoặc hình vuông mà nó dùng. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, với một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/F6` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng dựng các phạm trù hữu hạn và kiểm tra các tiên đề của chúng, liệt kê các hàm tử và các phép biến đổi tự nhiên giữa các phạm trù nhỏ, và tính giới hạn và đối giới hạn của các biểu đồ hữu hạn. Chúng cũng tìm các hàm tử liên hợp giữa các tập sắp thứ tự bộ phận hữu hạn, tính mở rộng Kan bằng công thức theo từng điểm, và kiểm tra điều kiện bó trên các không gian hữu hạn.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của các Chương 1 đến 12 cũng được chứng minh trong thư viện Lean Mathlib. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và mỗi chương có một bài tập bằng Lean. Cuốn F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6, và Chương 13 của cuốn sách này dạy cách Mathlib viết phạm trù, hàm tử, giới hạn và phép liên hợp. Một vài định lý của cuốn sách được phát biểu mà không chứng minh, và mỗi lần như vậy chương đều nói rõ. Đó là định lý nhất quán của Mac Lane, định lý nhúng Freyd-Mitchell, và định lý của Gaifman và Hales về các đại số Boole đầy đủ tự do.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Lý thuyết phạm trù rất trừu tượng, và ba quy tắc sau giúp bạn giữ nó cụ thể.

- Hãy tìm ba ví dụ của mỗi định nghĩa mới trước khi đọc các định lý về nó. Cuốn sách đưa ra các ví dụ đó, và ít nhất hai trong ba ví dụ đến từ các phần khác nhau của toán học. Các phần đó là tập hữu hạn, nhóm và vành, không gian vectơ, không gian tôpô, và thứ tự và vị nhóm được xem như các phạm trù nhỏ. Năm họ ví dụ trở lại trong mọi chương. Đó là Set và phần FinSet của nó, Grp và Ab, các không gian vectơ $\mathrm{Vect}_K$ và các môđun $R$-Mod, Top, và các phạm trù dựng từ một tập sắp thứ tự bộ phận hoặc một vị nhóm. Khi một chương phát biểu một định lý, hãy thử nó trên một trong các họ đó.
- Hãy vẽ biểu đồ. Mỗi định nghĩa và mỗi định lý của cuốn sách đi kèm một biểu đồ giao hoán trong một hình. Hãy chép lại biểu đồ, rồi điền vào đó các tập và các ánh xạ của một ví dụ nhỏ, và kiểm tra rằng hai đường đi quanh mỗi hình vuông cho cùng một ánh xạ. Các hình của cuốn sách là các chương trình trong thư mục `figs/F6`; chúng vẽ biểu đồ và kiểm tra rằng nó giao hoán trên một ví dụ hữu hạn.
- Hãy chạy chương trình của chương. Các chương trình Go tính toán với các phạm trù đủ nhỏ để kiểm tra bằng tay, chẳng hạn các ước của 12 sắp thứ tự theo quan hệ chia hết, với 6 vật và 18 cấu xạ. Hãy làm các trường hợp nhỏ bằng tay trước, rồi so sánh.

## Ký hiệu

Phạm trù được ký hiệu là $\mathcal{C}$, $\mathcal{D}$ và $\mathcal{E}$, vật là $X$, $Y$ và $Z$, và hàm tử là $F$, $G$ và $H$. $\operatorname{Hom}(X, Y)$, hoặc $\mathcal{C}(X, Y)$ khi cần nói rõ phạm trù, là tập các cấu xạ từ $X$ đến $Y$. Hợp thành của $f \colon X \to Y$ và $g \colon Y \to Z$ là $g \circ f$. Lean viết cùng hợp thành đó là $f \gg g$, theo thứ tự của các mũi tên, và Chương 13 dùng dạng này. $1_X$ là cấu xạ đồng nhất của $X$. $\mathcal{C}^{\mathrm{op}}$ là phạm trù đối, và $[\mathcal{C}, \mathcal{D}]$ là phạm trù các hàm tử từ $\mathcal{C}$ đến $\mathcal{D}$ với các phép biến đổi tự nhiên làm cấu xạ. Một phép biến đổi tự nhiên được viết là $\alpha \colon F \Rightarrow G$, với các thành phần $\alpha_X$.

$F \dashv G$ nói rằng $F$ là liên hợp trái của $G$, và $\eta$ và $\varepsilon$ là đơn vị và đối đơn vị của phép liên hợp. $\lim$ và $\operatorname{colim}$ là giới hạn và đối giới hạn của một biểu đồ. $X \times Y$ là một tích, $X \sqcup Y$ là một đối tích, và $X \oplus Y$ là một song tích trong một phạm trù cộng tính. $\operatorname{Lan}_K F$ và $\operatorname{Ran}_K F$ là mở rộng Kan trái và mở rộng Kan phải của $F$ dọc theo $K$. $\int F$ là phạm trù các phần tử của một tiền bó $F$. Với một tiền bó $F$ trên một không gian, $F_x$ là thớ của nó tại một điểm $x$, và với một ánh xạ liên tục $f$, $f_*$ và $f^{-1}$ là ảnh trực tiếp và ảnh ngược của các bó. Tên của các phạm trù được viết bằng chữ đứng: Set, FinSet, Grp, Ab, Ring, CRing, $\mathrm{Vect}_K$, $R$-Mod, Top, Haus và Pos. Một tham chiếu như “A3, Định lý 11.2” chỉ đến một phát biểu của A3.

## Năm phần

Phần I, các Chương 1 đến 4, đưa ra ngôn ngữ. Nó bắt đầu với các phạm trù dựng từ nhóm, vành, không gian và thứ tự, cùng với đơn cấu, toàn cấu và tính đối ngẫu. Nó tiếp tục với hàm tử, phép biến đổi tự nhiên, tương đương phạm trù và bổ đề Yoneda. Phần II, các Chương 5 đến 7, là phần cốt lõi của lý thuyết: giới hạn và đối giới hạn, phép liên hợp, và định lý rằng liên hợp phải bảo toàn giới hạn. Phần này kết thúc với định lý hàm tử liên hợp tổng quát của Freyd ở Chương 7, định lý chính của cuốn sách. Phần III, các Chương 8 đến 10, đưa ra ba loại cấu trúc trên một phạm trù. Đó là đơn tử và các đại số trên đơn tử, với định lý Beck; phạm trù cộng tính và phạm trù abel, với bổ đề năm và bổ đề con rắn; và phạm trù monoidal và phạm trù đóng Descartes. Phần IV, các Chương 11 và 12, đưa ra mở rộng Kan và định lý trù mật, cùng tiền bó và bó trên một không gian tôpô. Phần V, Chương 13, đọc các định nghĩa của cuốn sách trong Mathlib.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn đến một nhóm sách về sau. @fig:f6-chapter-graph cho thấy mỗi phần dùng những phần nào. Mỗi lộ trình dưới đây chứa các chương của các phần trước mà các chương sau của nó dùng đến.

- Phần cốt lõi, cho mọi người đọc: các Chương 1, 2, 4, 5 và 6.
- Lộ trình hướng tới đại số đồng điều (A10): phần cốt lõi, rồi các Chương 3, 9, 11 và 12.
- Lộ trình hướng tới lược đồ (G13): phần cốt lõi, rồi các Chương 10 và 12.
- Lộ trình hướng tới lý thuyết topos và logic (F10): phần cốt lõi, rồi các Chương 7, 8, 10 và 12.
- Lộ trình hướng tới phạm trù monoidal (F14): phần cốt lõi, rồi các Chương 8, 10 và 11.
- Lộ trình hướng tới toán học hình thức (F7 và F24): các Chương 1, 2, 4, 5, 6 và 13.
- Một khóa học một học kỳ: các Chương 1 đến 7 và 9.
