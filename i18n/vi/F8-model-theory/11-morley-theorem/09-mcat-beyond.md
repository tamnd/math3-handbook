---
title: "Các mô hình đếm được, và xa hơn nữa"
source: content/F8-model-theory/11-morley-theorem/09-mcat-beyond.md
source_hash: "86851cef"
translator: agent
reviewed_by: ""
---

Định lý Morley nói về các mô hình không đếm được. Chứng minh của nó cũng cho biết một điều về các mô hình đếm được. Mục này đếm các mô hình ấy, rồi xem xét những câu hỏi nảy sinh từ định lý.

## Các mô hình đếm được

::: corollary cor:mcat-countable-models (Số các mô hình đếm được nhiều nhất là đếm được)
Một lý thuyết phạm trù ở các cỡ không đếm được có nhiều nhất $\aleph_0$ mô hình đếm được, sai khác một đẳng cấu.
:::

::: proof
Theo @thm:mcat-baldwin-lachlan, lý thuyết là ω-ổn định và không có cặp Vaught nào. Vậy ta áp dụng được @lem:mcat-dimension-decides. Trong mỗi mô hình đếm được $\mathfrak{M}$, ta chọn một bản sao $a'$ của $a$. Số chiều $\dim(\mathfrak{M}, a')$ là một trong các số $0, 1, 2, \dots, \aleph_0$. Theo phần 2 của bổ đề, hai mô hình có cùng số ấy thì đẳng cấu với nhau.
:::

Các không gian vectơ trên $\mathbb{Q}$ cho thấy có thể có $\aleph_0$ mô hình đếm được, và các tập vô hạn cho thấy có thể có đúng một. Một nghiên cứu kỹ hơn về số chiều cho thấy không thể có trường hợp nào khác.

::: theorem thm:mcat-one-or-all (Một hoặc vô hạn)
Một lý thuyết phạm trù ở các cỡ không đếm được có đúng một mô hình đếm được hoặc có đúng $\aleph_0$ mô hình đếm được, sai khác một đẳng cấu. [@baldwinlachlan1971; @kruckman2022]
:::

Ta không chứng minh điều này. Khó khăn nằm ở các tham số. Một mô hình đếm được có thể chứa nhiều bản sao $a'$ của $a$, và các số $\dim(\mathfrak{M}, a')$ với các bản sao khác nhau có thể khác nhau. Vậy các số chiều khác nhau không cho ta ngay các mô hình khác nhau. Nếu công thức cực tiểu mạnh không có tham số thì khó khăn này biến mất, và @exr:mcat-infinitely-many chứng minh trường hợp này.

Khi không có tính phạm trù ở một lực lượng không đếm được, có thể có nhiều mô hình đếm được hơn. Trong @exr:mcat-chain-classes có một lý thuyết ω-ổn định có $2^{\aleph_0}$ mô hình đếm được. Lý thuyết ấy có một cặp Vaught.

## Các ngôn ngữ lớn hơn

Chứng minh trong chương này đếm các công thức, vì thế ngôn ngữ phải đếm được. Shelah đã bỏ được giả thiết này.

::: theorem thm:mcat-shelah (Định lý Shelah cho các ngôn ngữ lớn hơn)
Cho $T$ là một lý thuyết đầy đủ trong một ngôn ngữ $\mathcal{L}$, có mô hình vô hạn. Nếu $T$ là $\kappa$-phạm trù với một bản số $\kappa > \lvert \mathcal{L} \rvert$ nào đó, thì $T$ là $\lambda$-phạm trù với mỗi bản số $\lambda > \lvert \mathcal{L} \rvert$. [@shelah1974a; @kruckman2022]
:::

Với một ngôn ngữ đếm được, đây là định lý Morley. Trong trường hợp tổng quát, chứng minh không thể bắt đầu bằng “$T$ là ω-ổn định”. Các không gian vectơ trên một trường không đếm được $K$ cho thấy điều này. Trên $\emptyset$ có ít kiểu. Nhưng trên một vectơ $v \neq 0$ đã có $\lvert K \rvert$ kiểu, đó là các kiểu của các vectơ $rv$ với $r \in K$. Tuy vậy, lý thuyết này phạm trù ở mỗi cỡ lớn hơn $\lvert K \rvert$.

## Có những tập cực tiểu mạnh nào?

Mỗi lý thuyết phạm trù ở các cỡ không đếm được đều dựa trên một tập cực tiểu mạnh. Vì thế ta muốn biết các tập cực tiểu mạnh. Các ví dụ trong tập sách này thuộc ba loại.

1. Trong một tập vô hạn, hoặc trong $(\mathbb{Z}, S)$, bao đóng của một tập $X$ là hợp của các bao đóng của từng phần tử của nó.
2. Trong một không gian vectơ, bao đóng là bao tuyến tính.
3. Trong một trường đóng đại số, bao đóng là bao đóng đại số theo nghĩa của lý thuyết trường.

Zilber nêu giả thuyết rằng đó là tất cả, nếu ta tính các không gian afin và không gian xạ ảnh trên các vành chia (division ring) vào loại thứ hai [@zilber1993; @kruckman2022]. Hrushovski đã tìm ra các tập cực tiểu mạnh thuộc một loại mới [@hrushovski1993]. Ông xây dựng chúng bằng một dạng sửa đổi của phép xây dựng Fraïssé trong Chương 9 [@kruckman2022].

Giả thuyết ấy đúng với các tập có nhiều cấu trúc hơn. Hrushovski và Zilber đã chứng minh nó cho các hình học Zariski, trong đó có các tập đóng như trong hình học đại số [@hrushovskizilber1996]. Năm 2023, Castle đã chứng minh một dạng của giả thuyết cho các cấu trúc diễn giải được trong một trường đóng đại số có đặc số $0$ [@castle2024].

## Ngoài logic bậc nhất

Nhiều lớp cấu trúc không phải là lớp các mô hình của một lý thuyết bậc nhất, nhưng vẫn có một khái niệm tốt về cấu trúc con và đóng đối với hợp của các xích. Ta có thể đặt câu hỏi của Morley cho chúng. Một lớp phạm trù ở một cỡ lớn thì có phạm trù ở mọi cỡ lớn không? Ở đó ta không có định lý compact, mà ta đã dùng định lý này trong hầu hết các mục. Giả thuyết Shelah nói rằng câu trả lời là “có” với một họ rộng gồm các lớp như vậy. Phần ghi chú ở cuối chương nói thêm về giả thuyết này.

Theo một hướng khác, ta giữ logic bậc nhất và hỏi về tất cả các lý thuyết có ít kiểu trên các tập, dù phạm trù hay không. Chương tiếp theo làm điều này, và cuốn sách dự kiến F19 đi tiếp tới việc phân loại các lý thuyết theo các mô hình của chúng.

::: check chk:mcat-beyond

1. Cho $T$ là một lý thuyết phạm trù ở các cỡ không đếm được có đúng một mô hình đếm được. Lý thuyết $T$ phạm trù ở những cỡ nào?
2. Một lý thuyết đầy đủ trong một ngôn ngữ đếm được có đúng ba mô hình đếm được. Lý thuyết ấy có thể phạm trù ở các cỡ không đếm được không?
3. Cho $K$ là một trường có $\aleph_1$ phần tử. Có bao nhiêu không gian vectơ trên $K$ cỡ $\aleph_1$, sai khác một đẳng cấu? Điều này có mâu thuẫn với @thm:mcat-shelah không?
:::
