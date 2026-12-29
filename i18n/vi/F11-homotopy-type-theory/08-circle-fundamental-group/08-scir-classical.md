---
title: "Những gì đã biết"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/08-scir-classical.md
source_hash: "f257f4d5"
translator: agent
reviewed_by: ""
---

Chương này đã chứng minh $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$ từ các quy tắc của Chương 1, đường tròn của Chương 6 và tiên đề đơn trị. Mục này so sánh kết quả với định lý của tôpô và nêu những gì các công trình khác cho ta. Ta trích dẫn các kết quả này. Không chứng minh nào của chương dùng chúng.

**Hai chứng minh có cùng một hình dạng.** @thm:fgrp-circle của G5 chứng minh $\pi_1(S^1, (1, 0)) \cong \mathbb{Z}$ cho không gian $S^1$, và @prop:fgrp-circle-classes phân loại các ánh xạ $S^1 \to S^1$, sai khác một đồng luân, theo bậc của chúng. Chứng minh ở đó nâng mỗi vòng lên đường thẳng thực dọc theo $x \mapsto (\cos 2\pi x, \sin 2\pi x)$, và bậc là khoảng cách mà đường nâng di chuyển. Trong chương này, họ $\mathrm{code}$ đóng vai trò của đường thẳng thực. Không gian toàn phần của nó co rút được theo @prop:scir-cover-contractible, giống như $\mathbb{R}$. Phép vận chuyển trong $\mathrm{code}$ đóng vai trò của phép nâng đường, và @thm:scir-self-maps cùng với @cor:scir-classes đóng vai trò của @prop:fgrp-circle-classes. Chứng minh trong tôpô cần tính liên tục, tính compact và một lưới các hình vuông nhỏ. Chứng minh ở đây không cần thứ nào trong số đó, vì mỗi ánh xạ giữa các kiểu đều bảo toàn các đường. Đổi lại, nó cần một vũ trụ và tiên đề đơn trị để định nghĩa $\mathrm{code}$.

**Các bó đường tròn và định lý van Kampen.** @prop:svk-wedge của G5 tính nhóm cơ bản của một tổng nêm các đường tròn và được một nhóm tự do, như một trường hợp của @thm:svk-van-kampen. @thm:scir-bouquet làm điều tương tự cho $W_A$, với mỗi kiểu $A$ có đẳng thức quyết định được. Chứng minh của nó dùng một họ mã và không dùng định lý van Kampen. Licata và Shulman cho biết rằng Hou (Favonia), Kapulkin, Angiuli và Licata đã dùng cùng phương pháp đó cho một bó gồm $n$ đường tròn [@licatashulman2013].

**Kiểu và không gian.** Hai định lý nói về hai đối tượng khác nhau. Như @sec:hits-known nói, một mô hình gồm các không gian đọc kiểu đường tròn là đường tròn của tôpô [@lumsdaineshulman2020]. Trong một mô hình như thế, có một vũ trụ đơn trị, @thm:scir-loops trở thành một phát biểu về không gian vòng của đường tròn tôpô. Ta chỉ phát biểu cách đọc này và không chứng minh nó. Theo chiều ngược lại, định lý của tôpô không cho @thm:scir-loops. Kiểu $S^1$ không phải là một không gian, và các quy tắc của nó cũng đúng trong những mô hình không dựng từ các không gian, chẳng hạn mô hình lập phương của [@coquandhubermortberg2018].

**Những chứng minh đầu tiên.** Shulman đưa ra chứng minh đầu tiên trong lý thuyết kiểu rằng các vòng của đường tròn là các số nguyên. Licata và Shulman trích dẫn nó như một bài viết vào tháng 4 năm 2011 trên blog homotopytypetheory.org, và họ mô tả nó là chứng minh qua một không gian toàn phần co rút được [@licatashulman2013]. Đó là chứng minh thứ hai của @thm:scir-loops. Licata tìm ra chứng minh bằng mã hóa và giải mã [@hottbook2013, Chapter 8, Notes], và bài báo của Licata và Shulman hình thức hóa nó trong Agda [@licatashulman2013]. Họ nhấn mạnh rằng chứng minh này cũng là một chương trình đổi một vòng thành số vòng quấn của nó và ngược lại.

**Một đường tròn không cần các kiểu quy nạp bậc cao.** Bezem, Buchholtz, Grayson và Shulman chỉ ra rằng kiểu các $\mathbb{Z}$-torsor có tính chất phổ dụng phụ thuộc của đường tròn [@bezemetal2021]. Một $\mathbb{Z}$-torsor là một tập hợp có phần tử theo nghĩa tồn tại thuần túy, với một tác động tự do và bắc cầu của $\mathbb{Z}$. Phép dựng của họ dùng tính đơn trị và các phép chặt cụt mệnh đề, và không dùng kiểu quy nạp bậc cao nào. @exr:scir-total-contractible có liên quan: một cặp $(X, e)$ có không gian toàn phần trên $S^1$ co rút được khi và chỉ khi nó bằng $(\mathbb{Z}, \mathrm{succ})$ theo nghĩa tồn tại thuần túy.

**Bài toán mở.** Với một tập hợp $A$, kiểu $\Omega \Sigma(A + \mathbf{1})$ là nhóm bậc cao tự do trên $A$ theo nghĩa của Kraus và Altenkirch, và $\Sigma(A + \mathbf{1}) \simeq W_A$ theo @exr:scir-bouquet-suspension. Họ chứng minh rằng mọi nhóm cơ bản của nó đều tầm thường, và rằng nó là một tập hợp khi $A$ có đẳng thức quyết định được [@krausaltenkirch2018]. Họ hỏi liệu nó có là một tập hợp với mọi tập hợp $A$ hay không. Tính tới tháng 12 năm 2026, bản thảo [@warn2024], chưa được bình duyệt, đưa ra một câu trả lời khẳng định. Bản thảo mô tả các kiểu đường của một đối tích thớ như đối giới hạn của một dãy các xấp xỉ. Từ đó nó chứng minh rằng một đối tích thớ của các tập hợp là một $1$-kiểu. Ta không dùng khẳng định này.

**Phần tiếp theo.** Chương 9 dựng phân thớ Hopf, có các thớ là các đường tròn, và thu được $\pi_2(S^2) \simeq \mathbb{Z}$ từ @thm:scir-loops. Chương 10 chứng minh định lý Freudenthal và $\pi_n(S^n) \simeq \mathbb{Z}$. Cả hai chương dùng phương pháp của chương này: một họ mã trên một kiểu, và một không gian toàn phần co rút được hoặc một ánh xạ mã hóa và một ánh xạ giải mã.

::: check chk:scir-classical

1. Đối tượng nào trong chứng minh của @thm:fgrp-circle ứng với họ $\mathrm{code}$?
2. Vì sao @thm:fgrp-circle không chứng minh @thm:scir-loops?
3. Kết quả nào của chương này sẽ suy ra được cho mọi tập hợp $A$ từ khẳng định của [@warn2024]?
:::
