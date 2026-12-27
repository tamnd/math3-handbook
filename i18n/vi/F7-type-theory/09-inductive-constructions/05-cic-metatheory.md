---
title: "Siêu lý thuyết"
source: content/F7-type-theory/09-inductive-constructions/05-cic-metatheory.md
source_hash: "3a04a2b4"
translator: agent
reviewed_by: ""
---

Siêu lý thuyết của Chương 7 chuyển sang phép tính này, với hai trường hợp cần thêm cho các hằng và các hàm đệ quy nguyên thủy, và một định lý khó, tính chuẩn hóa, được phát biểu ở đây.

::: theorem thm:cic-confluence (Tính hợp lưu) {lean="none: chứng minh tính hợp lưu cho beta, delta và iota cùng eta trên các hạng thức có kiểu là dài"}
1. Quan hệ $\to$ gồm các bước β, bước δ và bước ι là hợp lưu trên mọi hạng thức. Vậy $A \equiv B$ đúng, trong phép chuyển đổi không có η, khi và chỉ khi $A$ và $B$ rút gọn về một hạng thức chung.
2. Với đẳng thức η, tính hợp lưu đúng trên các hạng thức có kiểu của hệ trong @thm:cic-sn, và sai trên các hạng thức không có kiểu [@werner1994].
:::

Ý tưởng của phần 1 là phép rút gọn song song trong chứng minh của Church và Rosser ở Chương 1. Các bước không bao giờ chồng lên nhau: một β-redex có một λ ở đầu, một δ-redex có một định nghĩa, và một ι-redex có một hàm đệ quy nguyên thủy với một hàm tạo làm tiền đề chính. Mỗi vế trái có mỗi biến đúng một lần. Một hệ như vậy là hợp lưu, theo cùng phương pháp. Đẳng thức η phá vỡ điều này trên các hạng thức không có kiểu. Hạng thức $\lambda x{:}A.\,(\lambda y{:}B.\,y)\,x$ là $\lambda x{:}A.\,x$ qua một bước β dưới λ, và là $\lambda y{:}B.\,y$ qua η. Nếu $A$ và $B$ là hai kiểu chuẩn tắc khác nhau, hai kết quả không có dạng rút gọn chung. Trong một hạng thức có kiểu thì $A \equiv B$, và Werner chứng minh tính hợp lưu cho các hạng thức có kiểu sau tính chuẩn hóa.

Phần 1 cho tính đơn ánh của Π: nếu $\Pi x{:}A.B \equiv \Pi x{:}A'.B'$ trong phép chuyển đổi không có η, thì cả hai rút gọn về một kiểu Π, nên $A \equiv A'$ và $B \equiv B'$. Nó cũng cho thấy $\mathrm{Sort}\,u \equiv \mathrm{Sort}\,v$ chỉ khi $u = v$. Bổ đề thế, bổ đề sinh và việc định kiểu các kiểu trong @lem:dept-pts-basic đúng cho phép tính này với cùng các chứng minh, với $\equiv$ là đẳng thức β và thêm một trường hợp cho quy tắc của các hằng.

::: theorem thm:cic-subject-reduction (Tính bảo toàn kiểu qua rút gọn) {lean="none: thư viện này chỉ có trường hợp một mảnh với kiểu đơn và Nat, chưa có phép tính đầy đủ"}
Nếu $\mathcal{E}; \Gamma \vdash t : C$ và $t \to t'$, thì $\mathcal{E}; \Gamma \vdash t' : C$.
:::

::: proof
Ta chứng minh nó cho phép chuyển đổi không có η, khi tính đơn ánh của Π đến từ phần 1 của @thm:cic-confluence. Với η, nó cần tính đơn ánh của Π, điều mà phần 2 chỉ cho đối với hệ trong @thm:cic-sn. Bằng quy nạp trên dẫn xuất, các trường hợp mà bước nằm bên trong một phần của $t$ diễn ra như trong @thm:dept-subject-reduction. Giả thiết quy nạp định kiểu lại phần đó, và quy tắc áp dụng được với cùng kiểu, hoặc với một kiểu chuyển đổi được với nó. Còn lại ba trường hợp, với bước ở gốc.

Một bước β $(\lambda x{:}A.b)\,a \to_\beta b[x := a]$ diễn ra như trong @thm:dept-subject-reduction. Bổ đề sinh cho $\Gamma, x : A' \vdash b : B'$ với $\Pi x{:}A'.B' \equiv \Pi x{:}A.B$, và $\Gamma \vdash a : A$ với $C \equiv B[x := a]$. Tính đơn ánh của Π cho $A \equiv A'$ và $B \equiv B'$, và bổ đề thế cho $b[x := a] : B'[x := a]$, kiểu này chuyển đổi được về $C$.

Một bước δ $c \to_\delta d$ cho một định nghĩa $c : A := d$ của $\mathcal{E}$. Bổ đề sinh cho $C \equiv A$. Môi trường là hợp lệ, nên $d : A$ trong phần của $\mathcal{E}$ đứng trước $c$, do đó trong $\mathcal{E}$ và trong $\Gamma$ nhờ làm yếu, và phép chuyển đổi cho $d : C$.

Một bước ι $T.\mathrm{rec}\,\vec{p}\,M\,\vec{f}\,\vec{\imath}\,(c_j\,\vec{q}\,\vec{a}) \to_\iota f_j\,\vec{a}\,\vec{h}$. Bổ đề sinh trên các phép áp dụng cho kiểu của các phần và $C \equiv M\,\vec{\imath}\,(c_j\,\vec{q}\,\vec{a})$. Đây là trường hợp của @thm:indt-recursor-type, định lý cho thấy vế phải có kiểu $M\,\vec{e}\,(c_j\,\vec{p}\,\vec{a})$, với $\vec{e}$ là các chỉ số mà $c_j$ cho. Kiểu của tiền đề chính cho $T\,\vec{q}\,\vec{e} \equiv T\,\vec{p}\,\vec{\imath}$, và theo phần 1 của @thm:cic-confluence các đối số chuyển đổi được, nên $\vec{q} \equiv \vec{p}$ và $\vec{e} \equiv \vec{\imath}$, và hai kiểu chuyển đổi được với nhau.
:::

::: proposition prop:cic-unique-type (Tính duy nhất của kiểu) {lean="none: tính duy nhất chỉ được chứng minh trong Lean cho một mảnh với các kiểu đơn, nơi phép chuyển đổi là đẳng thức, và phép tính với sort và kiểu Π chưa có trong Lean"}
Nếu $\mathcal{E}; \Gamma \vdash t : A$ và $\mathcal{E}; \Gamma \vdash t : B$, thì $A \equiv B$.
:::

::: proof
Bằng quy nạp trên $t$, với bổ đề sinh. Một loại $\mathrm{Sort}\,u$ có các kiểu chuyển đổi được với $\mathrm{Sort}\,(u+1)$, một biến có các kiểu chuyển đổi được với kiểu của nó trong $\Gamma$, và một hằng với kiểu của nó trong $\mathcal{E}$. Với $\Pi x{:}A_0.B_0$, cả hai kiểu đều chuyển đổi được với các loại $\mathrm{Sort}\,(\mathrm{imax}(u, v))$, trong đó $u$ và $v$ là các mức của loại của $A_0$ và $B_0$. Theo giả thiết quy nạp các loại này chuyển đổi được, nên các mức của chúng bằng nhau theo phần 1 của @thm:cic-confluence. Với $\lambda x{:}A_0.b$, cả hai kiểu đều chuyển đổi được với $\Pi x{:}A_0.B$ cho các kiểu $B$ của $b$, và các kiểu này chuyển đổi được với nhau theo giả thiết quy nạp. Với $f\,a$, cả hai kiểu của $f$ đều chuyển đổi được với các kiểu Π, và các kiểu Π này chuyển đổi được với nhau theo giả thiết quy nạp. Tính đơn ánh của Π cho các đối miền chuyển đổi được $B$ và $B'$, và khi đó $B[x := a] \equiv B'[x := a]$.
:::

Định lý tiếp theo là định lý khó. Tính chuẩn hóa mạnh của phép tính các cấu trúc (@thm:dept-coc-sn) dùng các ứng viên khả quy, như ở Chương 6. Các hàm đệ quy nguyên thủy vào $\square$ định nghĩa các kiểu bằng đệ quy, nên các ứng viên cũng phải được định nghĩa bằng đệ quy. Werner đã làm điều này trong luận án của ông, cho hệ sau đây.

::: theorem thm:cic-sn (Chuẩn hóa mạnh, theo Werner) {lean="none: chứng minh tính chuẩn hóa mạnh cho phép tính có kiểu quy nạp là dài"}
Lấy phép tính các cấu trúc của @def:dept-coc, với các kiểu quy nạp trong $*$ thỏa mãn @def:cic-inductive cùng các hàm đệ quy nguyên thủy của chúng vào $*$. Thêm các hàm đệ quy nguyên thủy vào $\square$ cho mỗi kiểu quy nạp mà các hàm tạo không nhận đối số nào có kiểu trong $\square$. Với phép chuyển đổi bằng β, ι và η, mọi hạng thức có kiểu đều chuẩn hóa mạnh đối với $\to$ [@werner1994].
:::

Các hàm đệ quy nguyên thủy vào $\square$ là phép khử mạnh. Định lý không bao gồm phân cấp $\mathrm{Sort}\,u$ của chương này, lý thuyết của Coq, hay lý thuyết của Lean. Với Lean nó sai, theo @prop:cic-abel-coquand. Các định nghĩa không thêm gì: hãy thay mỗi hằng bằng giá trị của nó, từ khai báo cuối cùng ngược về khai báo đầu tiên. Khi đó mỗi bước δ biến mất, mỗi bước khác trở thành ít nhất một bước, và chỉ có hữu hạn bước δ liên tiếp, vì mỗi định nghĩa chỉ dùng các hằng đứng trước nó.

::: theorem thm:cic-decidable (Tính quyết định được của việc kiểm tra kiểu) {lean="none: tính quyết định được chỉ được chứng minh trong Lean cho một mảnh với các kiểu đơn, không cần chuẩn hóa, và trường hợp của phép tính, từ chuẩn hóa mạnh và tính hợp lưu, chưa có trong Lean"}
Cho $\mathcal{E}$ là một môi trường hợp lệ của một hệ trong đó mọi hạng thức có kiểu đều chuẩn hóa mạnh và các hạng thức có kiểu là hợp lưu, như trong @thm:cic-sn và @thm:cic-confluence. Khi đó, với một ngữ cảnh $\Gamma$ và các hạng thức $t$ và $A$, việc $\mathcal{E}; \Gamma \vdash t : A$ hay không là quyết định được, và việc một khai báo có chấp nhận được trong $\mathcal{E}$ hay không cũng quyết định được.
:::

::: proof
Chứng minh của phần 3 trong @thm:dept-decidable chuyển sang được. Suy ra một kiểu của $t$ bằng các quy tắc đọc từ dưới lên. Một loại, một biến hoặc một hằng có kiểu của nó. Với Π, suy ra loại của hai phần và lấy $\mathrm{imax}$. Với λ, suy ra kiểu của thân. Với $f\,a$, rút gọn kiểu của $f$ về một kiểu Π $\Pi x{:}A'.B$, suy ra kiểu của $a$, kiểm tra rằng nó chuyển đổi được với $A'$, và trả về $B[x := a]$. Mỗi bước là một trường hợp của bổ đề sinh, nên kiểu tìm được tồn tại khi $t$ có kiểu, và theo @prop:cic-unique-type nó là kiểu duy nhất sai khác chuyển đổi. Thuật toán chỉ rút gọn kiểu của các hạng thức có kiểu, vốn bản thân có kiểu, nên mỗi lần rút gọn đều dừng. Phép thử chuyển đổi trên hai hạng thức có kiểu rút gọn cả hai về dạng chuẩn tắc và so sánh chúng sai khác η và tên các biến bị buộc; nhờ tính hợp lưu, điều này quyết định $\equiv$. Khi đó $\mathcal{E}; \Gamma \vdash t : A$ đúng khi và chỉ khi $A$ có một loại và kiểu tìm được chuyển đổi được với $A$.

Với một khai báo, các điều kiện 1, 2 và 5 của @def:cic-inductive là các phép kiểm tra kiểu và so sánh mức. Các điều kiện 3 và 4 là các phép thử trên cú pháp của các hàm tạo, mà chương trình của Chương 8 thực hiện.
:::

Nhân của mục tiếp theo không rút gọn về dạng chuẩn tắc đầy đủ. Nó dùng dạng chuẩn tắc đầu yếu và so sánh các phần, cách này nhanh hơn và cho cùng câu trả lời trên các hạng thức có kiểu. Phân cấp loại của nó nằm ngoài @thm:cic-sn, nên như trong @rem:dept-sn-hypothesis, tính dừng của nó dựa trên một giả thuyết về tính chuẩn hóa mạnh.
