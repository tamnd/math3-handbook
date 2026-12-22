---
title: "Một chứng minh hình thức của định lý bốn màu"
source: content/D3-graph-theory/12-kuratowski/08-kur-formal-proof.md
source_hash: "f55e3d0a"
translator: agent
reviewed_by: ""
---

Các chứng minh của Mục 6 để lại một câu hỏi: làm sao ta biết các chương trình là đúng? Năm 2005 G. Gonthier, cùng B. Werner, trả lời câu hỏi đó bằng một chứng minh mà một trợ lý chứng minh kiểm tra từ đầu tới cuối [@gonthier2008]. Mục này mô tả các phần của chứng minh đó có liên hệ với chương này.

::: theorem thm:kur-gonthier (Định lý bốn màu, được Coq kiểm tra) {lean="none: a statement about a proof in Coq, so it has no mathematical content to state in Lean"}
Định lý bốn màu cho các bản đồ trong mặt phẳng với hữu hạn miền có một chứng minh trong logic của trợ lý chứng minh Coq, và Coq kiểm tra chứng minh này.
:::

Chứng minh đi theo kế hoạch của N. Robertson, D. Sanders, P. Seymour và R. Thomas (@thm:kur-rsst).

## Bản đồ không cần tôpô

Một trợ lý chứng minh cần các định nghĩa, và tôpô của mặt phẳng khó hình thức hóa. Vì vậy chứng minh làm việc với một đối tượng tổ hợp, một [siêu bản đồ]{.idx}, gần với các hệ quay của Mục 7. Một siêu bản đồ là một tập hữu hạn $D$ các cạnh định hướng cùng ba hoán vị $\alpha$, $\nu$ và $\varphi$ sao cho tích $\alpha \circ \nu \circ \varphi$ là hoán vị đồng nhất. Với một hệ quay, $\alpha$ đảo hướng một cạnh định hướng, $\nu$ quay một cạnh định hướng lùi lại trong thứ tự vòng tại đỉnh đầu của nó, và $\varphi$ là bước tới cạnh định hướng tiếp theo của một đường đi mặt.

Các chu trình của $\alpha$, $\nu$ và $\varphi$ là các cạnh, các đỉnh và các mặt. Một siêu bản đồ là phẳng nếu
$$ E + N + F = |D| + 2C , $$
trong đó $E$, $N$, $F$ và $C$ đếm các chu trình của $\alpha$, $\nu$, $\varphi$ và các thành phần. Với một hệ quay của một đồ thị liên thông, ta có $|D| = 2m$, $E = m$ và $C = 1$, và phương trình trở thành $n - m + f = 2$, tức là giống 0 trong @def:kur-genus. Vậy chứng minh hình thức dùng công thức Euler làm định nghĩa của tính phẳng, và bất đẳng thức của @thm:kur-genus-integer trở thành một định lý về hoán vị. Gonthier chỉ ra rằng định nghĩa này khớp với một dạng tổ hợp của định lý đường cong Jordan, và cuối cùng ông suy ra phát biểu cho các bản đồ trong mặt phẳng thực.

## Tính toán bên trong chứng minh

Tính khả quy của 633 cấu hình cần những phép tính dài. Trong chứng minh hình thức, mỗi phép kiểm tra là một chương trình viết bằng ngôn ngữ của Coq, cùng với một chứng minh rằng chương trình đó đúng. Coq chạy chương trình bên trong bộ kiểm tra của chính nó, và kết quả "true" trở thành một bước chứng minh. Phương pháp này là [chứng minh bằng phản xạ]{.idx}.

Lòng tin chuyển từ các chương trình của năm 1976 và 1997 sang bộ kiểm tra của Coq. Bộ kiểm tra là một chương trình nhỏ, và nó như nhau cho mọi chứng minh trong Coq. Để tin định lý bốn màu, bây giờ ta tin bộ kiểm tra này, chiếc máy tính chạy nó, và phát biểu: các định nghĩa của bản đồ, cách tô màu và mặt phẳng phải nói đúng điều ta muốn nói. Bản thân chứng minh không cần lòng tin.

## Trong Lean

Như D1 đã nhận xét, Mathlib chưa có đồ thị phẳng, và chưa có chứng minh nào của định lý bốn màu. Một phiên bản hình thức sẽ cần các định nghĩa của chương này: bản đồ phẳng, mặt, hoặc hệ quay cùng giống của chúng. Mathlib có các phần về cách tô màu và về đồ thị hữu hạn. F1 Chương 12 cho thấy cách đọc và viết chứng minh trong Lean, và F4 cho thấy một thư viện như vậy phát triển ra sao.

::: check chk:kur-formal-proof
1. Với một hệ quay của một đồ thị liên thông có $m$ cạnh, siêu bản đồ có bao nhiêu cạnh định hướng, và mỗi chu trình của $\alpha$ dài bao nhiêu?
2. Ta phải tin vào điều gì khi tin chứng minh hình thức của định lý bốn màu?
:::
