---
title: "Cách dùng cuốn sách này"
source: content/G13-schemes/00-front/01-g13-how-to-use.md
source_hash: "0586c7ab"
translator: agent
reviewed_by: ""
---

Phương trình $x^2 + y^2 = 1$ có hệ số nguyên, nên bạn có thể tìm nghiệm của nó trong mọi vành giao hoán. Trên $\mathbb{R}$ chúng tạo thành một đường tròn. Trên trường $\mathbb{F}_5$ có 4 nghiệm, trên $\mathbb{F}_7$ có 8, và modulo 8 có 16. Trên $\mathbb{F}_2$ có điều khác xảy ra: đa thức $x^2 + y^2 - 1$ là bình phương $(x + y + 1)^2$. Vì vậy các nghiệm tạo thành một đường thẳng, và phương trình đếm mỗi điểm của nó hai lần.

G7 Đa tạp đại số mỗi lần làm việc trên một trường đóng đại số, và chỉ giữ lại tập không điểm. Vì vậy nó coi các tập nghiệm này là nhiều đối tượng riêng rẽ, và nó không thấy được rằng đường thẳng kia được đếm hai lần. Một lược đồ giữ tất cả chúng trong một đối tượng. Lược đồ của phương trình $x^2 + y^2 = 1$ nằm trên phổ của $\mathbb{Z}$, không gian có các điểm là các số nguyên tố và thêm một điểm cho trường $\mathbb{Q}$. Phần của lược đồ trên số nguyên tố 5 là đường cong trên $\mathbb{F}_5$, và phần trên số nguyên tố 2 là đường thẳng kép.

Điểm $(3/5, 4/5)$ nằm trên đường tròn, và nó có một giá trị modulo mỗi số nguyên tố trừ 5. Tại 5 nó rời khỏi mặt phẳng. Bây giờ hãy thêm các điểm ở vô cực và lấy phương trình $x^2 + y^2 = z^2$. Điểm đó trở thành $(3 : 4 : 5)$, và modulo 5 nó là $(3 : 4 : 0)$, một điểm ở vô cực. Theo cách này mọi điểm hữu tỉ có một giá trị modulo mọi số nguyên tố, nên không điểm nào bị mất. Đây là một trường hợp của cột mốc của cuốn sách: các cấu xạ xạ ảnh là riêng. @fig:g13-chapter-graph cho thấy mười hai chương của cuốn sách và bốn cách đọc chúng.

::: figure fig:g13-chapter-graph {fig=g13-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên gọi ngắn, trong các dải cho bốn phần. Ở mỗi cột, một hàng có một ô vuông cho mỗi mục của chương, theo thứ tự từ trái sang phải. Một ô được tô là một mục của lộ trình đọc mà cột nêu tên, và một ô trống là một mục mà lộ trình bỏ qua. Mỗi chương dùng chương đứng trước nó, nên hãy đọc mọi lộ trình từ trên xuống dưới.
:::

## Vì sao nên đọc

Một đường cong phẳng có các điểm, và có các hàm trên nó mà bạn có thể cộng và nhân. Các số nguyên cũng cộng và nhân được, và các số nguyên tố trông hơi giống các điểm. Lớp của 90 modulo số nguyên tố $p$ giống như giá trị của một hàm tại $p$. Hàm này bằng không tại 2, 3 và 5, và tại 3 nó bằng không hai lần. Vào thế kỷ mười chín, Dedekind và Weber đã dùng sự giống nhau này giữa các trường số và các đường cong. Ngôn ngữ lược đồ, mà Grothendieck xây dựng từ khoảng năm 1958, biến nó thành một định lý: cả hai bên là cùng một loại không gian.

Một lược đồ khác một đa tạp ở ba điểm. Nó có một điểm cho mỗi iđêan nguyên tố, nên bản thân một đường cong bất khả quy là bao đóng của một điểm. Các hàm của nó có thể lũy linh, nên nó nhớ rằng một tiếp tuyến gặp một đường cong hai lần. Nó có thể nằm trên bất kỳ vành nào, nên một phương trình trên $\mathbb{Z}$ là một họ với một đường cong cho mỗi số nguyên tố. Mỗi điểm trong ba điểm này làm cho một mệnh đề nào đó của G7 ngắn hơn và một mệnh đề nào đó của số học có tính hình học.

Cột mốc của cuốn sách là định lý rằng các cấu xạ xạ ảnh là riêng. Một cấu xạ kiểu hữu hạn là riêng khi các giới hạn tồn tại, là duy nhất, và vẫn như vậy sau mỗi phép đổi cơ sở. Chứng minh dùng tiêu chuẩn định giá của tính riêng, vốn chỉ đòi hỏi các giới hạn như vậy trên các vành định giá. Trên $\mathbb{Z}$ nó nói rằng một nghiệm hữu tỉ của các phương trình thuần nhất có thể được rút gọn modulo mọi số nguyên tố.

Khi học xong cuốn sách, bạn có thể:

- mô tả các điểm, tôpô và các hàm của phổ của một vành đến từ số học hay từ hình học;
- dán các lược đồ và các cấu xạ, và quyết định một lược đồ có afin hay không;
- tính các tích thớ và các thớ, và tìm các số nguyên tố xấu của một phương trình trên $\mathbb{Z}$;
- quyết định một cấu xạ có afin, hữu hạn, tựa hữu hạn, kiểu hữu hạn, tách hay riêng hay không;
- dùng các tiêu chuẩn định giá, và mở rộng một điểm trên một trường thành một điểm trên một vành định giá;
- dựng Proj của một vành phân bậc, và chứng minh rằng một cấu xạ xạ ảnh là riêng;
- đi lại giữa các môđun và các bó tựa mạch lạc, và giữa các môđun phân bậc và các bó trên không gian xạ ảnh;
- tính các nhóm lớp và các nhóm Picard, và biến một phân thớ đường cùng các lát cắt thành một cấu xạ đến $\mathbb{P}^n$;
- tính các vi phân, và quyết định một cấu xạ có trơn hay étale hay không;
- nhận ra các họ phẳng, và tính giới hạn phẳng của một họ bằng một cơ sở Gröbner;
- biểu diễn một hàm tử bằng một lược đồ, và tính một không gian tiếp xúc bằng các số đối ngẫu;
- đọc các định nghĩa trong sách của Hartshorne, của Stacks Project và của Mathlib.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong G7 Đa tạp đại số và F6 Lý thuyết phạm trù. Sách cũng dành cho người lớn tự học, cùng bạn bè hay trong một nhóm học. Hai cuốn sách sau bắt đầu trực tiếp từ cuốn này: G14 Đối đồng điều của lược đồ và X6 Toán học cô đặc. Nhiều cuốn khác cần nó qua G14.

Bạn không cần đa tạp trơn, hàm tử dẫn xuất, đối đồng điều của bó hay số học đại số. Bạn cần các phần sau của những cuốn trước.

- Từ G7: lộ trình của nó đến cuốn sách này. Đó là các Chương 1 đến 8, các Mục 9.1 đến 9.4 và Chương 12. Hãy đọc cả các Mục 10.1 và 10.2 về đa tạp Grassmann, cho Chương 12.
- Từ F6: các Chương 1 đến 6 cho hàm tử, tương đương và đối ngẫu, bổ đề Yoneda, giới hạn và hàm tử liên hợp. Hãy đọc cả Chương 9 cho các dãy khớp trong phạm trù abel, và Chương 12 cho bó, thớ của bó và bó hóa.
- Từ A7: các Chương 1 đến 9, các Mục 10.1 đến 10.6 và Chương 11, chỉ thêm các iđêan phân và nhóm lớp iđêan so với những gì G7 cần. Hãy đọc cả Chương 12 về tính phẳng, cho các Chương 8, 9 và 11, và Chương 13 về cơ sở Gröbner, cho các Mục 5.9, 7.9 và 11.10.
- Từ A6: Chương 2 cho các dãy khớp, Chương 3 cho các môđun xạ ảnh, Chương 5 cho tích tensor của các môđun và của các đại số, và Mục 12.3 cho bổ đề Nakayama.

Bao đóng của cuốn sách này cũng chứa A1 đến A5, F1, F3, G1, N1 và N3, và các tập phổ thông trừ S22. Hãy làm bài kiểm tra @sec:g13-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu. @sec:g13-recall liệt kê những gì bốn chương đầu nhắc lại từ các tập trước.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà G7 không trả lời được. Thường thì câu hỏi là về một điểm kép, một họ hay một phương trình trên $\mathbb{Z}$.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Một ý tưởng mới được thấy lần đầu trong một ví dụ với các con số. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một định nghĩa về một tính chất của cấu xạ đi cùng một phép thử trên các mảnh afin, một ví dụ, và một cấu xạ không có tính chất đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Ví dụ là các thớ của một phương trình trên các số nguyên tố, các rút gọn của một điểm hữu tỉ, iđêan của một giới hạn phẳng và các điểm của một đa tạp Grassmann trên một trường hữu hạn. Các chương trình nằm trong thư mục `examples/G13` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có lược đồ, tích thớ, các tiêu chuẩn định giá, bó tựa mạch lạc và cấu xạ phẳng. Mỗi chương nối các định lý của nó với Mathlib khi chúng có ở đó, và nói định lý nào không có. Mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và sách kinh điển. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần đối đồng điều hay cả một cuốn sách đại số. Việc các vành địa phương chính quy là miền phân tích duy nhất là một định lý như vậy, và định lý chính của Zariski là một định lý khác. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Ở chỗ mà câu hỏi tự nhiên tiếp theo cần đối đồng điều, một câu nêu tên G14. Mục 10.11 là mục “Liên kết” duy nhất. Nó cho thấy chỗ các cấu xạ trơn gặp các phép ngập của G4 Đa tạp, và không mục nào khác dùng nó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Một mệnh đề về lược đồ thường trở thành một mệnh đề về vành qua hai bước. Trước hết bạn chứng minh rằng câu hỏi có tính địa phương, rồi bạn trả lời nó cho một mảnh afin bằng A7. Hãy viết hai bước trên hai dòng riêng. Phần lớn lỗi xảy ra ở bước thứ nhất, vì nó cần một phủ mà các giả thiết cho phép. Văn bản viết “Noether” hay “tựa compact” trong một định lý khi chứng minh dùng đến điều đó, và nói khi nào định lý đúng mà không cần nó.

Hãy vẽ hình, nhưng mỗi lần hãy hỏi hình vẽ bỏ qua điều gì. Một hình của $\operatorname{Spec}\mathbb{Z}[x]$ cho thấy vài số nguyên tố và vài điểm trên mỗi số đó. Nó không thể cho thấy một điểm tổng quát như một dấu chấm ở đúng chỗ của nó, vì điểm này trù mật trong cả một đường cong. Văn bản nói những điểm nào mà một hình bỏ qua.

Một vài lược đồ trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới và mỗi định lý trên chúng.

- Đường thẳng $\operatorname{Spec}\mathbb{Z}$, và đường cong $\operatorname{Spec}\mathbb{Z}[i]$ trên nó. Trên 2 có một điểm kép, trên 3 có một điểm với trường thặng dư lớn hơn, và trên 5 có hai điểm.
- Đường thẳng afin trên $\mathbb{Z}$, có các điểm là các iđêan nguyên tố của $\mathbb{Z}[x]$.
- Điểm cùng với một phương, $\operatorname{Spec} k[\varepsilon]$ với $\varepsilon^2 = 0$. Một ánh xạ từ nó đến một lược đồ là một điểm cùng với một vectơ tiếp xúc.
- Đường thẳng có hai gốc, nơi một giới hạn không duy nhất, và mặt phẳng bỏ đi gốc tọa độ, vốn không afin.
- Họ $xy = t$, một hyperbol khi $t \neq 0$ và hai đường thẳng khi $t = 0$.
- Đường conic $x^2 + y^2 = z^2$ trên $\mathbb{Z}$, là một đường thẳng kép trên 2.
- Phép nổ của mặt phẳng tại một điểm, có các thớ nhảy từ một điểm thành một đường thẳng.
- Mặt nón $uv = w^2$, nơi một đường thẳng trên mặt nón không được cho bởi một phương trình.

Hãy tính theo hai cách. Nhiều mệnh đề của cuốn sách này là những phép đếm, và một chương trình có thể kiểm tra chúng trên một vành hữu hạn. Đường thẳng xạ ảnh trên $\mathbb{Z}/4$ có 6 điểm, và nhóm $\operatorname{GL}_2(\mathbb{Z}/4)$ có 96 phần tử. Hãy làm một trường hợp nhỏ bằng tay trước khi chạy chương trình của chương.

## Ký hiệu

Các vành là giao hoán và có phần tử đơn vị 1, trừ khi văn bản nói khác. $A$ và $B$ là các vành, $M$ và $N$ là các môđun, $\mathfrak{p}$ và $\mathfrak{q}$ là các iđêan nguyên tố, còn $\mathfrak{m}$ là một iđêan tối đại. $k$ là một trường với đặc số bất kỳ. Trong G7 nó đóng đại số, còn ở đây nó chỉ như vậy khi văn bản nói rõ.

$X$, $Y$ và $Z$ là các lược đồ, và $S$ là một lược đồ cơ sở. A7 dùng $S$ cho một tập nhân, và G7 dùng nó cho một vành đa thức. Ở đây một vành phân bậc là $S_\bullet$. $x$, $y$ và $\eta$ là các điểm của các lược đồ, và $\eta$ là một điểm tổng quát. $\mathcal{F}$ và $\mathcal{G}$ là các bó, $\mathcal{L}$ là một phân thớ đường và $\mathcal{I}$ là một bó iđêan. Các lát cắt của $\mathcal{F}$ trên một tập mở $U$ tạo thành $\mathcal{F}(U)$, cũng được viết là $\Gamma(U, \mathcal{F})$. $\mathcal{O}_X$ là bó cấu trúc của $X$. $\mathcal{O}_{X, x}$ là vành địa phương tại điểm $x$, $\mathfrak{m}_x$ là iđêan tối đại của nó, và $\kappa(x)$ là trường thặng dư của nó.

Một cấu xạ $f : X \to Y$ có một ánh xạ các bó $f^\flat : \mathcal{O}_Y \to f_\ast\mathcal{O}_X$, mà phần lớn các sách viết là $f^\sharp$. F6 dùng $\mathcal{F}^{\#}$ cho bó hóa của một tiền bó. Như trong F6, $f_\ast$ là ảnh trực tiếp và $f^{-1}$ là ảnh ngược của một bó. $f^\ast$ là phép kéo lùi của một bó môđun. Trong G7 cùng ký hiệu $f^\ast$ là phép kéo lùi các hàm.

$D(f)$ và $V(I)$ là các tập mở cơ sở và các tập đóng của $\operatorname{Spec} A$. $D_+(f)$ và $V_+(I)$ là các tập tương ứng của $\operatorname{Proj} S_\bullet$. Vành $S_{(f)}$ là phần bậc 0 của $S_\bullet$ sau khi nghịch đảo $f$. $\widetilde{M}$ là bó của một môđun $M$. $\mathbb{A}^n_S$ và $\mathbb{P}^n_S$ là không gian afin và không gian xạ ảnh $n$ chiều trên $S$, và $(x_0 : \dots : x_n)$ là một điểm của không gian xạ ảnh, mà G7 viết bằng ngoặc vuông. $X(T)$ là tập các ánh xạ $T \to X$, và $X(A)$ là tập các ánh xạ $\operatorname{Spec} A \to X$. $X_s$ là thớ trên một điểm $s$, và $X_T$ là phép đổi cơ sở sang $T$.

Trong các Chương 1, 6, 7 và 12, $R$ là một vành định giá và $K$ là trường các thương của nó. $K(X)$ là trường hàm của một lược đồ nguyên, mà G7 viết là $k(X)$. $D$ không kèm đối số là một ước, $\operatorname{Cl}(X)$ là nhóm lớp và $\operatorname{Pic}(X)$ là nhóm Picard. $\Omega_{X/S}$ là bó các vi phân, $\omega_X$ là bó chính tắc và $K_X$ là một ước chính tắc. $\mathcal{O}_X(D)$ là bó của một ước $D$, $\mathcal{L}^\vee$ là đối ngẫu của một phân thớ đường, và $\mathcal{H}om_{\mathcal{O}_X}$ là bó các đồng cấu. $\mathbb{P}(\mathcal{E})$ là phân thớ xạ ảnh có các điểm là các phân thớ đường thương của $\mathcal{E}$. Một tham chiếu như “A7, Mục 1.5” chỉ đến một mục của A7.

## Bốn phần

Phần I, các Chương 1 đến 3, là về bó, vành và lược đồ. Chương 1 lấy các bó của F6 và thêm các vành hàm cùng các giá trị của chúng tại các điểm. Chương 2 đặt một bó vành lên phổ của một vành, nhờ đó một vành trở thành vành các hàm trên một không gian. Chương 3 dán các không gian như vậy thành lược đồ, dựng không gian xạ ảnh trên một vành bất kỳ, và cho thấy các đa tạp của G7 là các lược đồ.

Phần II, các Chương 4 đến 7, là về các cấu xạ, và nó chứa cột mốc. Chương 4 dựng các tích thớ, và cùng với chúng là phép rút gọn modulo một số nguyên tố, phép mở rộng trường và các thớ của một cấu xạ. Chương 5 phân loại các cấu xạ theo các thớ và ảnh của chúng, và nghiên cứu số chiều và phép chuẩn hóa. Chương 6 định nghĩa các cấu xạ tách và các cấu xạ riêng, và chứng minh rằng có thể kiểm tra cả hai trên các vành định giá. Chương 7 dựng một lược đồ từ một vành phân bậc, chứng minh cột mốc và nổ một lược đồ con đóng.

Phần III, các Chương 8 và 9, là về các bó môđun. Chương 8 cho thấy các bó tựa mạch lạc đối với lược đồ cũng như các môđun đối với vành, và chứng minh rằng một bó mạch lạc trên không gian xạ ảnh có đủ lát cắt sau một phép xoắn. Chương 9 nghiên cứu các bó hạng 1. Chúng hợp nhất các lớp iđêan của số học với các ước của hình học, và chúng mô tả mọi ánh xạ đến không gian xạ ảnh.

Phần IV, các Chương 10 đến 12, là về các họ và các hàm tử. Chương 10 định nghĩa đạo hàm không cần giới hạn và tìm xem những cấu xạ nào là trơn. Chương 11 nói những họ lược đồ nào là họ tốt, và dựng lại các đối tượng trên một trường nhỏ từ các đối tượng trên một trường lớn hơn. Chương 12 mô tả một lược đồ bằng các điểm của nó trong mọi vành, và dùng điều này để dựng các đa tạp Grassmann, các lược đồ nhóm và các không gian tiếp xúc.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:g13-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: các Chương 1 đến 4, và các Mục 5.1 đến 5.4, 6.1 đến 6.7 và 7.1 đến 7.6.
- Lộ trình đến G14 Đối đồng điều của lược đồ: các Chương 1 đến 11.
- Lộ trình đến X6 Toán học cô đặc: các Chương 1 đến 4, và các Mục 8.2 đến 8.4, 11.2, 11.8 và 12.1 đến 12.3. Trong Mục 11.2, một đường cong chính quy là một đường cong có các vành địa phương tại các điểm đóng là các vành định giá rời rạc, như trong A7.
- Một khóa học một học kỳ: các Chương 1 đến 7, và các Mục 8.1 đến 8.7 và 9.1 đến 9.5.
