---
title: "Cắt các đa giác"
source: content/G26-convex-geometry/12-valuations/01-vltn-opening.md
source_hash: "14b3a7a4"
translator: agent
reviewed_by: ""
---

Cắt hình chữ nhật $[0, 2] \times [0, 1]$ dọc theo đường thẳng $x = 1$, và đặt nửa bên phải lên trên nửa bên trái. Kết quả là hình chữ nhật $[0, 1] \times [0, 2]$ có chiều rộng $1$ và chiều cao $2$, nên hai hình chữ nhật $2 \times 1$ và $1 \times 2$ được tạo từ cùng các mảnh. Mục này chỉ ra rằng có thể cắt mỗi đa giác thành các mảnh ghép lại thành một hình vuông có cùng diện tích. Trong không gian, cùng câu hỏi đó có câu trả lời là không, và phần còn lại của chương xuất phát từ lý do của câu trả lời này.

## Các cách cắt

Trong chương này, một đa diện lồi trong $\mathbb{R}^n$ là bao lồi của hữu hạn điểm, và một đa giác là một đa diện lồi trong mặt phẳng. Một phép dời hình thuận là một ánh xạ $g(x) = \rho x + t$ với $\rho \in SO(n)$ là một phép quay và $t \in \mathbb{R}^n$. Phép dời hình thuận giữ nguyên độ dài, góc và thể tích, và nó biến đa diện lồi thành đa diện lồi.

::: definition def:vltn-scissors (Cách cắt và đồng dư cắt ghép) {lean="none: Mathlib không có đồng dư cắt ghép"}
Một *cách cắt* của một tập $A \subseteq \mathbb{R}^n$ là một danh sách các đa diện lồi $A_1, \dots, A_m$ có điểm trong sao cho $A = A_1 \cup \dots \cup A_m$ và không có hai tập $A_i$ nào có chung một điểm trong. Hai tập $A$ và $B$ là **đồng dư cắt ghép** nếu có một cách cắt $A_1, \dots, A_m$ của $A$, một cách cắt $B_1, \dots, B_m$ của $B$ và các phép dời hình thuận $g_1, \dots, g_m$ sao cho $g_i A_i = B_i$ với mỗi $i$. Ta viết $A \sim B$.
:::

Một tập có một cách cắt là một hợp hữu hạn của các đa diện lồi có điểm trong. Ta gọi một tập như vậy là một tập đa diện ghép, hay một tập đa giác ghép nếu $n = 2$. Các tập đồng dư cắt ghép có cùng thể tích, vì biên của một đa diện lồi có thể tích $0$, nên thể tích của $A$ là tổng các thể tích của các mảnh.

::: lemma lem:vltn-transitive (Đồng dư cắt ghép là một quan hệ tương đương) {lean="none: Mathlib không có đồng dư cắt ghép"}
Quan hệ $\sim$ có tính phản xạ, đối xứng và bắc cầu trên các tập đa diện ghép. Cho $A = A' \cup A''$ và $B = B' \cup B''$, trong đó $A'$ và $A''$ không có điểm trong chung nào, và $B'$ và $B''$ cũng vậy. Nếu $A' \sim B'$ và $A'' \sim B''$, thì $A \sim B$.
:::

::: proof
Tính phản xạ và tính đối xứng là rõ ràng; với tính đối xứng ta dùng các phép dời hình $g_i^{-1}$. Cho $A \sim B$ với các mảnh $A_i$, $B_i = g_i A_i$, và $B \sim C$ với một cách cắt $B'_1, \dots, B'_k$ của $B$ và các phép dời hình $h_j$. Theo @cor:pltp-operations, các tập $B_i \cap B'_j$ là các đa diện lồi. Giữ lại các tập có điểm trong.

Các tập này phủ $B_i$. Thật vậy, một đa diện lồi không có điểm trong nằm trong một siêu phẳng. Vì vậy phần $U$ của $B_i$ mà các tập được giữ lại không chứa là một tập mở trong $B_i$ và nằm trong hữu hạn siêu phẳng. Nếu $U$ khác rỗng, thì $U$ cắt phần trong của $B_i$, vì $B_i$ là bao đóng của phần trong của nó. Khi đó $U$ chứa một hình cầu, và hữu hạn siêu phẳng không thể phủ một hình cầu, vì chúng có thể tích $0$. Vậy $U = \emptyset$.

Do đó các tập $g_i^{-1}(B_i \cap B'_j)$ là một cách cắt của $A$, các tập $h_j (B_i \cap B'_j)$ là một cách cắt của $C$, và các phép dời hình $h_j g_i$ là thuận. Hai mảnh mới nằm trong hai mảnh của một cách cắt cũ, nên chúng không có điểm trong chung nào. Khẳng định cuối suy ra khi ta ghép hai cách cắt của $A$ và hai cách cắt của $B$.
:::

## Định lý Bolyai và Gerwien

::: theorem thm:vltn-bolyai-gerwien (Bolyai và Gerwien) {lean="none: Mathlib không có đồng dư cắt ghép"}
Hai tập đa giác ghép trong mặt phẳng là đồng dư cắt ghép khi và chỉ khi chúng có cùng diện tích.
:::

::: proof
Như đã nhận xét sau @def:vltn-scissors, diện tích bằng nhau là điều kiện cần. Để chứng minh chiều ngược lại, ta chỉ ra rằng mỗi tập đa giác ghép $A$ đồng dư cắt ghép với hình chữ nhật $[0, 1] \times [0, \operatorname{area}(A)]$. Khi đó @lem:vltn-transitive cho khẳng định. Ta dùng bốn bước, được minh họa trong @fig:vltn-cut.

Bước 1: cắt $A$ thành các tam giác. Viết $A = P_1 \cup \dots \cup P_k$ với các đa giác $P_i$. Các đường thẳng qua mọi cạnh của mọi $P_i$ cắt mặt phẳng thành hữu hạn ô lồi, mỗi ô là một giao của các nửa mặt phẳng đóng. Theo @thm:pltp-facets, mỗi $P_i$ là giao của các nửa mặt phẳng của các cạnh của nó. Một ô có một điểm trong nằm trong $P_i$ thì nằm về cùng phía với $P_i$ đối với mỗi đường thẳng chứa một cạnh của $P_i$, nên ô đó nằm trong $P_i$. Mỗi ô khác chỉ gặp $P_i$ trên các đường thẳng. Vì vậy các ô nằm trong $P_i$ phủ các điểm của $P_i$ không nằm trên các đường thẳng, mà các điểm này trù mật trong $P_i$; hợp của các ô này đóng, nên hợp đó bằng $P_i$. Do đó các ô bị chặn nằm trong $A$ là một cách cắt của $A$. Cắt mỗi ô thành các tam giác bằng các đường chéo xuất phát từ một đỉnh.

Bước 2: một tam giác đồng dư cắt ghép với một hình bình hành. Gọi $a$, $b$, $c$ là các đỉnh của tam giác, và gọi $M$ và $N$ là trung điểm của $ac$ và $bc$. Phép quay một góc $\pi$ quanh $N$ biến $c$ thành $b$ và biến $M$ thành $M' = 2N - M = b + (M - a)$. Vậy tam giác $MNc$ đi đến $M'Nb$, và hình thang $abNM$ ghép với $M'Nb$ là hình bình hành $abM'M$.

Bước 3: một hình bình hành đồng dư cắt ghép với một hình chữ nhật. Đặt $P(x) = \operatorname{conv}\{(0, 0), (b, 0), (b + x, h), (x, h)\}$ với $b, h > 0$, để $P(0)$ là một hình chữ nhật. Lấy $x$ thực và $0 < r \le b$. Điểm $(x + r, h)$ nằm trên cạnh trên của $P(x)$, và đoạn thẳng từ $(0, 0)$ đến điểm đó cắt $P(x)$ thành $T = \operatorname{conv}\{(0, 0), (x + r, h), (x, h)\}$ và $Q = \operatorname{conv}\{(0, 0), (b, 0), (b + x, h), (x + r, h)\}$. Tam giác $T + (b, 0)$ nằm bên phải cạnh của $Q$ từ $(b, 0)$ đến $(b + x, h)$, và $P(x + r) = Q \cup (T + (b, 0))$. Vậy $P(x) \sim P(x + r)$, và một chuỗi các bước như vậy cho $P(0) \sim P(s)$ với mỗi số thực $s$.

Bước 4: một hình chữ nhật có các cạnh $b$ và $a$ đồng dư cắt ghép với một hình chữ nhật có các cạnh $1$ và $ab$. Cắt nó thành hai nửa như ở đầu mục, và lặp lại cho đến khi $a \le 1$. Đặt $s = \sqrt{1 - a^2}$. Theo Bước 3, hình chữ nhật đồng dư cắt ghép với $P(s)$ với $h = a$, và cạnh của $P(s)$ từ $(0, 0)$ đến $(s, a)$ có độ dài $1$. Nhìn từ cạnh này, $P(s)$ là một hình bình hành có cạnh đáy $1$ và chiều cao $ab$. Lại theo Bước 3, nó đồng dư cắt ghép với một hình chữ nhật có các cạnh $1$ và $ab$.

Bây giờ đặt các hình chữ nhật của mọi tam giác của $A$ chồng lên nhau, thành các hình chữ nhật $[0, 1] \times [y_{i-1}, y_i]$. Theo @lem:vltn-transitive, $A \sim [0, 1] \times [0, \operatorname{area}(A)]$.
:::

::: example ex:vltn-rectangle-square (Một hình chữ nhật trở thành một hình vuông)
Hình chữ nhật $R = [0, 3] \times [0, 1]$ và hình vuông cạnh $\sqrt{3}$ là đồng dư cắt ghép. Phần `cut` của chương trình trong `examples/G26/valuations` làm theo Bước 3 và Bước 4 và tạo cách cắt mịn chung của @lem:vltn-transitive. Chương trình tìm một cách cắt chung thành $6$ mảnh và kiểm tra rằng tổng các diện tích bằng $3$.
:::

## Câu hỏi trong không gian

Với các khối đa diện, cùng một định lý như vậy sẽ biến thể tích thành một vấn đề cắt và di chuyển. Hilbert yêu cầu một chứng minh rằng điều này không thể xảy ra, trong bài toán thứ ba của bài giảng năm 1900 của ông [@hilbert1902b]. Trong bản dịch tiếng Anh, bài toán đòi "hai tứ diện có đáy bằng nhau và chiều cao bằng nhau mà không có cách nào chia thành các tứ diện đồng dư". Bài toán cũng đòi rằng hai tứ diện vẫn như vậy sau khi ta ghép thêm các tứ diện đồng dư vào cả hai. Các tứ diện như vậy có cùng thể tích. Dehn tìm ra các tứ diện như vậy và công bố chứng minh của ông năm 1901 [@dehn1901]. @sec:vltn-dehn đưa ra một chứng minh theo hướng của Dehn, và @ex:vltn-hilbert-pair đưa ra hai tứ diện thuộc loại mà Hilbert yêu cầu.

Công cụ của Dehn là một hàm trên các khối đa diện có tính cộng theo các mảnh của một cách cắt. Thể tích là một hàm như vậy. @sec:vltn-valuations nghiên cứu các hàm có tính chất này trên các vật thể lồi, tức là các hàm định giá.

::: check chk:vltn-opening

1. Cắt một tam giác có cạnh đáy $4$ và chiều cao $1$ thành các mảnh ghép lại thành một hình chữ nhật, và cho biết các cạnh của hình chữ nhật đó.
2. Hai tập đồng dư cắt ghép có luôn cùng chu vi không? Hãy nêu một lý do hoặc một ví dụ.
3. Trong Bước 3, lấy $b = h = 1$, $x = 0$ và $r = 1$. Cho biết các đỉnh của $T$, $Q$ và $T + (b, 0)$.
:::
