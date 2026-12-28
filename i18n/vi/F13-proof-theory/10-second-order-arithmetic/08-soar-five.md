---
title: "Năm hệ"
source: content/F13-proof-theory/10-second-order-arithmetic/08-soar-five.md
source_hash: "9ec1bbca"
translator: agent
reviewed_by: ""
---

Một số định lý cần những tập mà không công thức số học nào định nghĩa được. Thêm hai tiên đề nữa là đủ cho nhiều định lý trong số đó. Các định lý về hai tiên đề này, và các số thứ tự trừ $\varepsilon_0$, chỉ được *phát biểu* trong mục này. Mỗi lần như vậy, ta nói rõ rằng ta không chứng minh chúng ở đây, và chỉ ra nơi có chứng minh.

## Hai tiên đề mạnh hơn

Trong $\mathsf{ACA}_0$, từ $X$ ta có được các bước nhảy $X'$, $X''$, $X'''$ và cứ thế tiếp tục, từng bước nhảy một. Theo cách này, ta không có được một tập chứa tất cả các bước nhảy ấy, vì các công thức cho các bước nhảy có ngày càng nhiều lượng từ. Để có tập đó, ta lặp lại một bước dọc theo một thứ tự.

Một *thứ tự tốt* $\prec$ trên một tập $A$ các số là một thứ tự tuyến tính, được cho dưới dạng một tập các cặp, sao cho mỗi tập khác rỗng $Z \subseteq A$ có một phần tử đầu tiên. Với một tập $Y$ các cặp $(n, a)$, gọi $Y^{\prec a}$ là tập mọi cặp $(m, b) \in Y$ với $b \prec a$. Tập này chứa những gì đã có trước bước $a$.

::: definition def:soar-atr (Lý thuyết ATR₀) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Lý thuyết $\mathsf{ATR}_0$ là $\mathsf{ACA}_0$ cùng với *đệ quy siêu hạn số học*: với mỗi công thức số học $\theta(n, Z)$, có thể có tham số, ta có tiên đề “với mỗi thứ tự tốt $\prec$ trên một tập $A$ có một tập $Y$ các cặp sao cho
$$ (n, a) \in Y \leftrightarrow \theta(n, Y^{\prec a}) \quad \text{với mọi } n \text{ và mọi } a \in A \text{”.} $$ {#eq:soar-atr}
:::

::: example ex:soar-all-jumps (Mọi bước nhảy hữu hạn cùng một lúc)
Cho $\theta(n, Z)$ nói $n \in Z'$, và lấy thứ tự thông thường của $\mathbb{N}$. Bước 0 cho ta $\emptyset'$, và bước $a + 1$ cho ta bước nhảy của một tập chứa kết quả của bước $a$. Vậy từ cùng một tập $Y$, ta tính được tất cả các tập $\emptyset', \emptyset'', \emptyset''', \dots$. Không công thức số học nào định nghĩa $Y$, vì mỗi tập số học tính được từ một trong các bước nhảy này (@thm:ahier-post), còn bước nhảy tiếp theo thì không tính được từ bước nhảy ấy. Vậy họ các tập số học không phải là một mô hình của $\mathsf{ATR}_0$. Nó là một mô hình của $\mathsf{ACA}_0$ (@exr:soar-arithmetical-sets).
:::

Chương 6 đã khẳng định rằng $\mathsf{ATR}_0$ chứng minh quy nạp đến $\varepsilon_0$, và chứng minh định lý Ramsey cho mọi $k$ cùng một lúc. Lý do, không kèm chi tiết, là như sau: $\mathsf{ACA}_0$ có một chứng minh cho từng tháp $\omega_n$ riêng lẻ và từng $k$ riêng lẻ, nhưng chứng minh ấy cần nhiều bước nhảy hơn khi $n$ hoặc $k$ tăng. Khi mọi bước nhảy nằm trong một tập, nhiều chứng minh ấy trở thành một phép quy nạp.

Tiên đề thứ hai cho phép một lượng từ trên các tập hợp.

::: definition def:soar-pi-one-one (Lý thuyết Π¹₁-CA₀) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Một công thức là $\Pi^1_1$ nếu nó có dạng $\forall Z \, \theta$ với một công thức số học $\theta$. Lý thuyết $\Pi^1_1\text{-}\mathsf{CA}_0$ là $\mathsf{RCA}_0$ cùng với tiên đề nội hàm cho mọi công thức $\Pi^1_1$, có thể có tham số.
:::

Ví dụ, “chương trình $e$ quyết định một thứ tự tốt trên một tập các số” là $\Pi^1_1$, vì mệnh đề này nói về *mọi* tập $Z$. Vậy lý thuyết này có tập mọi $e$ như vậy. Nó chứng minh mọi tiên đề của $\mathsf{ATR}_0$, còn $\mathsf{ATR}_0$ không chứng minh được tất cả các tiên đề của $\Pi^1_1\text{-}\mathsf{CA}_0$ (Simpson [@simpson2009], Mục I.11; ta không chứng minh điều này ở đây).

## Một định lý cho mỗi hệ

::: theorem thm:soar-five (Bốn sự tương đương) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Trên $\mathsf{RCA}_0$, các điều sau đây đúng.

1. Lý thuyết $\mathsf{WKL}_0$ tương đương với định lý Heine và Borel.
2. Lý thuyết $\mathsf{ACA}_0$ tương đương với “mỗi dãy số thực không giảm bị chặn trên có một giới hạn”.
3. Lý thuyết $\mathsf{ATR}_0$ tương đương với “trong hai thứ tự tốt bất kỳ trên các tập hợp số, có một thứ tự đẳng cấu với thứ tự kia hoặc với một đoạn đầu của thứ tự kia”.
4. Lý thuyết $\Pi^1_1\text{-}\mathsf{CA}_0$ tương đương với “mỗi nhóm abel đếm được là tổng trực tiếp của một nhóm chia được và một nhóm không có nhóm con chia được nào trừ $\{0\}$”.
:::

Phần 1 và phần 2 là @thm:soar-heine-borel và @thm:soar-aca. Ta không chứng minh phần 3 và phần 4 ở đây. Đó là các Định lý I.11.5 và I.9.4 trong cuốn sách của Simpson, với các chứng minh ở Chương V và VI. Một nhóm abel là *chia được* nếu mỗi phương trình $n x = a$ với $n \ge 1$ có một nghiệm $x$. Nhóm $\mathbb{Q}$ là chia được.

Bây giờ ta có thể hoàn thành bảng của @sec:soar-opening, và @fig:soar-five cho thấy các hệ dưới dạng các bậc thang. Số thứ tự đo sức mạnh, như ở Chương 4.

::: figure fig:soar-five {fig=f13-soar-five width=0.95}
Năm hệ dưới dạng các bậc thang. Mỗi bậc sau bậc đầu tiên nêu tên một định lý tương đương với tiên đề mới. Ở chân mỗi bậc là số thứ tự của lý thuyết. Hai lý thuyết đầu tiên có cùng số thứ tự.
:::

| Lý thuyết | Một mô hình của lý thuyết đứng trước nó, nhưng không phải của nó | Số thứ tự |
| --- | --- | --- |
| $\mathsf{RCA}_0$ | | $\omega^\omega$ |
| $\mathsf{WKL}_0$ | các tập tính được | $\omega^\omega$ |
| $\mathsf{ACA}_0$ | một họ các tập bậc thấp (@cor:soar-wkl-not-aca) | $\varepsilon_0$ |
| $\mathsf{ATR}_0$ | các tập số học | $\Gamma_0$ |
| $\Pi^1_1\text{-}\mathsf{CA}_0$ | xem Simpson, Mục I.11 | $\psi_0(\Omega_\omega)$ |

Ta chỉ chứng minh số thứ tự $\varepsilon_0$ (@cor:soar-aca-ordinal). Các số còn lại nằm trong các Định lý 5.10 và 5.13 của một bài tổng quan của M. Rathjen và W. Sieg [@rathjensieg2024]. Ta không chứng minh chúng ở đây. Hai lý thuyết đầu tiên không chứa $\mathsf{PA}(X)$, điều mà @def:gent-proof-theoretic-ordinal đòi hỏi, nhưng ta có thể đo theo cùng một cách xem chúng chứng minh được những thứ tự tốt nào. Chương 11 nói về $\Gamma_0$. Số thứ tự cuối cùng lớn hơn số thứ tự mà Chương 12 tìm được cho một định nghĩa quy nạp duy nhất.

## Bao nhiêu phần của giải tích là hữu hạn?

Tiên đề về các cây cho ta các định lý mới về tập hợp. Kết quả sau đây nói rằng nó không cho ta câu $\Pi^1_1$ mới nào. Một câu không có biến tập hợp là một trường hợp đặc biệt của các câu này.

::: theorem thm:soar-harrington (Harrington, phát biểu) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Mỗi câu $\Pi^1_1$ mà $\mathsf{WKL}_0$ chứng minh đều chứng minh được trong $\mathsf{RCA}_0$.
:::

Ta không chứng minh điều này ở đây. Một chứng minh nằm ở Mục IX.2 trong cuốn sách của Simpson. Chứng minh ấy thêm các đường đi vào một mô hình đếm được của $\mathsf{RCA}_0$ và giữ cho quy nạp vẫn đúng.

::: corollary cor:soar-friedman (Friedman) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Mỗi câu $\Pi_2$ của ngôn ngữ số học mà $\mathsf{WKL}_0$ chứng minh đều chứng minh được trong $\mathsf{PRA}$.
:::

::: proof
Giả sử $\mathsf{WKL}_0$ chứng minh một câu $A$ như vậy. Có ba bước, và bước đầu tiên dựa trên định lý mà ta không chứng minh.

1. Câu $A$ không có biến tập hợp, nên $\mathsf{RCA}_0$ chứng minh $A$, theo @thm:soar-harrington.
2. Lý thuyết $\mathsf{I}\Sigma_1$ chứng minh $A$, theo @thm:soar-rca-conservative.
3. Lý thuyết $\mathsf{PRA}$ chứng minh $A$, theo @thm:frag-parsons.
:::

Lý thuyết $\mathsf{PRA}$ chỉ nói về các số và các hàm đệ quy nguyên thủy. Vậy ta có thể loại bỏ các tập vô hạn khỏi một chứng minh như thế, và đây là một phần của điều mà Hilbert hy vọng. Nhưng kết quả này có hai giới hạn. Nó chỉ nói về các câu $\forall x \, \exists y \, \theta$ với $\theta$ bị chặn, và chỉ nói về các định lý của $\mathsf{WKL}_0$. Định lý về các dãy không giảm bị chặn trên không nằm trong số đó.

## Một định lý ngoài danh sách

Tô mỗi cặp số tự nhiên bằng màu đỏ hoặc màu xanh lam. Định lý Ramsey vô hạn cho các cặp nói: có một tập vô hạn các số mà mọi cặp của nó có cùng một màu. Lý thuyết $\mathsf{ACA}_0$ chứng minh định lý này, còn $\mathsf{WKL}_0$ thì không (C. Jockusch). Trên $\mathsf{RCA}_0$, định lý này không kéo theo $\mathsf{ACA}_0$ (D. Seetapun và T. Slaman [@seetapunslaman1995]) và cũng không kéo theo bổ đề König yếu (J. Liu). Vậy nó không tương đương với hệ nào trong năm hệ. Ta không chứng minh điều này ở đây. Bài tổng quan của B. Eastaugh có các tài liệu tham khảo [@eastaugh2024].

Cùng với $\mathsf{RCA}_0$, định lý này chứng minh những câu $\Pi^1_1$ nào? Nếu $\theta$ trong $\forall Z \, \theta$ là $\Pi^0_4$ thì đã có câu trả lời: chính là những câu chứng minh được trong $\mathsf{RCA}_0$ cùng với lược đồ thu thập cho các công thức $\Sigma^0_2$ [@lehouerou2026]. Đối với toàn bộ các câu $\Pi^1_1$, câu hỏi này còn mở trong các tài liệu đã qua phản biện, theo những gì ta tìm được đến ngày 28 tháng 12 năm 2026. Một văn bản ngày 3 tháng 10 năm 2026 của Y.-S. Hwang trên ResearchGate (số 415180723) khẳng định cùng câu trả lời ấy cho chúng. Ta không tìm thấy phiên bản nào đã qua phản biện của văn bản này, và không có gì trong cuốn sách này dựa trên nó.

Cuốn sách dự kiến F20 đi tiếp với các lý thuyết này.

::: check chk:soar-five

1. Trong @ex:soar-all-jumps, vì sao $Y$ không tính được từ $\emptyset'''$?
2. Bổ đề König yếu, viết đúng như nó đã được phát biểu, có phải là một câu $\Pi^1_1$ không?
3. Một người bạn dùng định lý Heine và Borel, trên $\mathsf{RCA}_0$, để chứng minh rằng một chương trình dừng trên mỗi đầu vào. Chương trình ấy tính loại hàm nào?
:::
