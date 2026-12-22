---
title: "Vì sao phương pháp của Tait thất bại"
source: content/F7-type-theory/06-girard-normalization/01-girsn-failure.md
source_hash: "d776fd90"
translator: agent
reviewed_by: ""
---

Phương pháp của Tait định nghĩa một tập $\mathrm{Red}_A$ cho mỗi kiểu $A$ bằng đệ quy theo $A$, và tập của $A \to B$ dùng các tập của các kiểu nhỏ hơn $A$ và $B$. Mục này thử mở rộng định nghĩa cho $\forall X.A$, gặp một vòng luẩn quẩn, và mô tả cách Girard đi vòng qua nó.

## Các hạng thức của chứng minh

Như trong @sec:stlc-tait, chứng minh làm việc với các λ-hạng thức thuần túy và với Hệ F theo phong cách Curry (@sec:sysf-rules). Hạng thức của một phán đoán định kiểu là một hạng thức thuần túy, và hai quy tắc cho $\forall$ không thay đổi nó. SN là tập các hạng thức thuần túy chuẩn hóa mạnh, và với $M \in \mathrm{SN}$, $\nu(M)$ là độ dài của phép rút gọn dài nhất của $M$. Một kết quả cho phong cách Curry cho một kết quả cho phong cách Church qua bản xóa kiểu $|M|$, theo bổ đề sau.

::: lemma lem:girsn-erasure (Phép xóa kiểu và tính chuẩn hóa mạnh)
Cho $M$ là một hạng thức của Hệ F theo phong cách Church. Nếu $|M|$ chuẩn hóa mạnh thì $M$ cũng vậy.
:::

::: proof
Cho $\Lambda(M)$ là số ký hiệu $\Lambda$ trong $M$. Một bước $\beta\forall$ $(\Lambda X.P)\,[B] \to_\beta P[X := B]$ bỏ đi một $\Lambda$ và không thêm $\Lambda$ nào, vì phép thế một kiểu cho $X$ không đặt hạng thức nào vào đâu cả. Vậy nó giảm $\Lambda(M)$ đi $1$, và nó không thay đổi bản xóa kiểu. Một bước $\beta$ của $M$ cho một bước $\beta$ của $|M|$ (@sec:sysf-rules). Giả sử $M$ có một phép rút gọn vô hạn. Giữa hai bước $\beta$ chỉ có hữu hạn bước $\beta\forall$, vì mỗi bước như vậy giảm $\Lambda$, nên phép rút gọn có vô hạn bước $\beta$. Các bản xóa kiểu của chúng tạo thành một phép rút gọn vô hạn của $|M|$, điều này không thể xảy ra.
:::

::: lean lem:girsn-erasure
:::

Vậy chỉ cần chứng minh rằng mọi hạng thức định kiểu được theo phong cách Curry đều thuộc SN. Trong phần còn lại của chương, “hạng thức” có nghĩa là một λ-hạng thức thuần túy.

## Vòng luẩn quẩn

Mệnh đề đầu tiên để thử cho $\forall$ đọc một hạng thức đa hình như một hạng thức khả quy ở mọi thể hiện:
$$ M \in \mathrm{Red}_{\forall X.A} \quad\text{if}\quad M \in \mathrm{Red}_{A[X := B]} \text{ for every type } B. $$ {#eq:girsn-tait-forall}
Theo phong cách Curry, quy tắc ${\forall}\mathrm{E}$ không thay đổi hạng thức, nên mệnh đề này đòi hỏi $M$ khả quy ở mọi kiểu $A[X := B]$. Đây không phải là một định nghĩa bằng đệ quy theo kiểu. Thể hiện $A[X := B]$ có thể lớn hơn $\forall X.A$, và với $B = \forall X.A$ nó chứa chính $\forall X.A$. Với $A = X \to X$, tập $\mathrm{Red}_{\forall X.X \to X}$ sẽ được định nghĩa bằng một điều kiện trên $\mathrm{Red}_{(\forall X.X \to X) \to (\forall X.X \to X)}$, tập này lại được định nghĩa từ $\mathrm{Red}_{\forall X.X \to X}$ (@fig:girsn-circle). Tính phi vị từ của @sec:sysf-impredicative là nguyên nhân: lượng từ chạy trên một lớp kiểu chứa chính kiểu đang được định nghĩa.

::: figure fig:girsn-circle {fig=f7-girsn-circle width=1.0}
Vòng luẩn quẩn trong mệnh đề của Tait cho $\forall$. Bên trái, định nghĩa của $\mathrm{Red}_{A \to B}$ dùng các tập của hai kiểu nhỏ hơn, và các mũi tên đi xuống. Bên phải, tập của $\forall X.X \to X$ sẽ dùng tập của mỗi thể hiện $B \to B$, và thể hiện tại $B = \forall X.X \to X$ dùng chính tập đang được định nghĩa, nên mũi tên quay ngược lại.
:::

## Lối thoát của Girard

Chứng minh của @thm:stlc-tait chỉ dùng ba tính chất của các tập $\mathrm{Red}_A$: CR1, CR2 và CR3 của @prop:stlc-reducible-sn. Girard gọi mọi tập hạng thức có các tính chất này là một ứng viên khả quy, và cho $\forall X$ chạy trên các ứng viên thay vì trên các kiểu [@girard1971]. Khi đó tập của $\forall X.A$ là giao, trên mọi ứng viên $R$, của tập của $A$ với $X$ được đọc là $R$. Định nghĩa này là bằng đệ quy theo $A$: vế phải dùng $A$ chứ không dùng $A[X := B]$. Các ứng viên là các tập, không phải các kiểu, nên định nghĩa không phụ thuộc vào tập đang được định nghĩa. Vòng luẩn quẩn đã chuyển vào các ứng viên: tập của $\forall X.A$ tự nó là một ứng viên, và do đó nó là một trong các tập mà giao của chính nó được lấy trên đó. Điều này vô hại cho định nghĩa, vì định nghĩa lượng hóa trên mọi tập hạng thức có một tính chất, như một định nghĩa trong lý thuyết tập hợp được phép làm. Nó không vô hại cho sức mạnh của chứng minh, và @sec:girsn-consistency quay lại điều này.

Khi đó chứng minh có kế hoạch của @fig:girsn-opening. Các ứng viên đóng với mũi tên và với phép giao (@sec:girsn-candidates). Một kiểu, cùng với một ứng viên cho mỗi biến kiểu tự do, được đọc như một ứng viên, và phép thế trong các kiểu khớp với cách đọc này (@sec:girsn-interpretation). Mọi hạng thức có kiểu đều nằm trong cách đọc của kiểu của nó, và do đó thuộc SN (@sec:girsn-girard).
