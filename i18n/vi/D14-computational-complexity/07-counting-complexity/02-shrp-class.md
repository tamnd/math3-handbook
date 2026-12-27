---
title: "Đếm chứng chỉ"
source: content/D14-computational-complexity/07-counting-complexity/02-shrp-class.md
source_hash: "b75f8454"
translator: agent
reviewed_by: ""
---

Một tập trong $\mathrm{NP}$ hỏi có một chứng chỉ hay không. Bây giờ ta hỏi về số chứng chỉ. Ta đo số này bằng một đa thức và một tập trong $\mathrm{P}$, nên mọi chứng chỉ cho $x$ có cùng một độ dài.

::: definition def:shrp-class (Lớp #P) {lean="none: Mathlib chưa có lớp nào gồm các hàm đếm"}
[[sharp-p-class|**Lớp #P**]] là tập tất cả các hàm $f \colon \{0, 1\}^* \to \{0, 1, 2, \dots\}$ mà có một đa thức $q$ và một tập $B \in \mathrm{P}$ sao cho với mọi $x$
$$ f(x) = \# \{ y \in \{0, 1\}^{q(|x|)} : \langle x, y \rangle \in B \} . $$
Trong các công thức, ta viết $\mathrm{\#P}$.
:::

Vậy $0 \leq f(x) \leq 2^{q(|x|)}$, và $f(x)$ có không quá $q(|x|) + 1$ chữ số nhị phân. Nếu các chứng chỉ có độ dài khác nhau, không vượt quá $p(|x|)$, hãy viết $y \, 1 \, 0^{p(|x|) - |y|}$ thay cho $y$. Số chứng chỉ không đổi.

Các lớp cũ là những câu hỏi về các hàm trong $\mathrm{\#P}$. Một tập $A$ thuộc $\mathrm{NP}$ khi và chỉ khi $A = \{x : f(x) \geq 1\}$ với một hàm $f \in \mathrm{\#P}$ nào đó. Tập $A$ thuộc $\mathrm{PP}$ (@def:bppr-classes) khi và chỉ khi $A = \{x : f(x) > 2^{q(|x|) - 1}\}$ với một hàm $f$ nào đó có đa thức $q$, vì các kết quả tung đồng xu của một máy là một từ $y$.

::: example ex:shrp-members (Các hàm trong #P)
1. Với một công thức $\varphi$, gọi $\mathrm{\#SAT}(\varphi)$ là số phép gán thỏa mãn $\varphi$. Một phép gán là một từ có một bit cho mỗi biến, được viết thêm các chữ số $0$ cho đủ độ dài. Ta viết $\mathrm{\#3SAT}$ nếu $\varphi$ là một công thức 3-CNF (@def:ckl-three-sat).
2. Vĩnh thức của một ma trận có các phần tử là $0$ và $1$ thuộc $\mathrm{\#P}$: một chứng chỉ là một danh sách $\sigma(1), \dots, \sigma(n)$, và ta kiểm tra rằng danh sách này là một hoán vị có $m_{i \sigma(i)} = 1$ với mọi $i$.
3. Mỗi hàm $f \geq 0$ mà một máy Turing tính được trong thời gian đa thức đều thuộc $\mathrm{\#P}$ (@exr:shrp-fp).
4. Số cây khung của một đồ thị thuộc $\mathrm{\#P}$. Một định thức tính số này trong thời gian đa thức (@thm:gmx-matrix-tree).
:::

Một từ không phải là mã của một công thức, một ma trận hay một đồ thị thì nhận giá trị $0$.

## Phép quy dẫn giữa các hàm

::: definition def:shrp-reductions (Phép quy dẫn bảo toàn số nghiệm, #P-đầy đủ) {lean="none: Mathlib chưa có phép quy dẫn trong thời gian đa thức giữa các hàm"}
Cho $f, g \colon \{0, 1\}^* \to \{0, 1, 2, \dots\}$.

1. Một [[parsimonious-reduction|**phép quy dẫn bảo toàn số nghiệm**]] từ $f$ về $g$ là một hàm $h$ tính được trong thời gian đa thức và có $f(x) = g(h(x))$ với mọi $x$.
2. Một máy *có lời sấm cho* $g$ viết một từ $z$ lên băng câu hỏi, và trong một bước máy nhận được $g(z)$ dưới dạng nhị phân. Lớp các tập mà những máy như vậy quyết định trong thời gian đa thức là $\mathrm{P}^g$. Ta đặt $\mathrm{P}^{\mathrm{\#P}} = \bigcup_{g \in \mathrm{\#P}} \mathrm{P}^g$.
3. Một hàm $g$ là *#P-khó* nếu với mỗi $f \in \mathrm{\#P}$, có một máy có lời sấm cho $g$ tính $f$ trong thời gian đa thức. Hàm này là [[sharp-p-complete|**#P-đầy đủ**]] nếu ngoài ra $g \in \mathrm{\#P}$.
:::

Với $g \in \mathrm{\#P}$, có thể thay lời sấm này bằng một lời sấm cho một tập: tập các từ $\langle z, 1^i \rangle$ sao cho chữ số nhị phân thứ $i$ của $g(z)$ là $1$. Vậy ký hiệu này phù hợp với @def:phie-relativized. Tính khó cũng được định nghĩa cho các hàm có giá trị nguyên, với một chữ cái dành cho dấu.

Phần 3 cho phép nhiều câu hỏi và cho phép tính toán với các câu trả lời. Một phép quy dẫn bảo toàn số nghiệm $h$ cho nhiều hơn: $h$ cũng là một phép quy dẫn từ tập các $x$ có $f(x) > 0$ về tập các $x$ có $g(x) > 0$ (@def:npc-reduction).

::: theorem thm:shrp-sharp-sat (Đếm phép gán thỏa mãn) {lean="none: dựa trên phép quy dẫn từ máy về công thức, chưa có trong Mathlib"}
Với mỗi $f \in \mathrm{\#P}$ có một phép quy dẫn bảo toàn số nghiệm từ $f$ về $\mathrm{\#3SAT}$. Các công thức của phép quy dẫn này là hội của các mệnh đề tuyển có đúng ba literal trên ba biến khác nhau. Vậy $\mathrm{\#3SAT}$ và $\mathrm{\#SAT}$ là #P-đầy đủ.
:::

Chứng minh của định lý Cook-Levin trong @sec:npcr-short vốn đã giữ nguyên số nghiệm.

::: proof
Cho $f$ ứng với đa thức $q$ và tập $B \in \mathrm{P}$. Cho máy $N$ làm như sau với một đầu vào $x$. Máy tính $1^{q(|x|)}$, đoán từng chữ cái của một từ $y$ có độ dài này, viết $\langle x, y \rangle$, rồi quyết định mà không đoán thêm xem từ này có thuộc $B$ hay không. Một nhánh của $N$ được xác định bởi các chữ cái mà máy đoán, vì ở mọi bước khác cả hai lựa chọn của $N$ đều làm cùng một việc (@def:tihi-ntime). Vậy $N$ có đúng $f(x)$ nhánh chấp nhận trên $x$.

Máy $N$ chạy trong thời gian đa thức. Chọn một đa thức $T(n) = n^k + k$ làm một cận cho thời gian, sai khác một thừa số hằng. Đa thức này dựng được theo thời gian. Theo @thm:npcr-short-cook-levin, ta tính được trong thời gian đa thức một công thức $\varphi_x$ với các mệnh đề tuyển có không quá ba literal, sao cho các phép gán thỏa mãn $\varphi_x$ tương ứng một một với các nhánh chấp nhận của $N$ trên $x$. Cách làm trong @rem:npcr-three-sat bổ sung các mệnh đề tuyển ngắn cho đủ ba literal trên các biến khác nhau, và số phép gán thỏa mãn vẫn như cũ. Vậy $f(x) = \mathrm{\#3SAT}(\varphi_x)$.

Hai hàm $\mathrm{\#3SAT}$ và $\mathrm{\#SAT}$ thuộc $\mathrm{\#P}$ theo @ex:shrp-members. Giá trị của $\mathrm{\#SAT}$ tại $\varphi_x$ cũng là số đó, nên cả hai hàm đều là #P-đầy đủ.
:::

Bảy mệnh đề tuyển cố định các biến mới trong @rem:npcr-three-sat là quan trọng ở đây: các biến mới tự do sẽ làm thay đổi số đếm.

::: pitfall pit:shrp-count-lost (Những phép quy dẫn làm mất số đếm)
Một phép quy dẫn giữa hai tập trong $\mathrm{NP}$ không nói gì về số chứng chỉ. Phép quy dẫn thường dùng từ $\mathrm{3SAT}$ về bài toán tập độc lập của một đồ thị (@prop:ckl-independent-set) lấy một đỉnh cho mỗi literal trong mỗi mệnh đề tuyển. Một phép gán thỏa mãn làm cho nhiều literal của một mệnh đề tuyển cùng đúng thì cho nhiều tập độc lập. Trong @exr:shrp-independent-sets, ta đếm các tập độc lập bằng một cách dựng khác.
:::

## Dễ quyết định nhưng khó đếm

Một phép tìm kiếm quyết định trong thời gian đa thức xem một đồ thị có hướng có chu trình hay không. Ở đây một chu trình không đi qua đỉnh nào hai lần, và ta không cho phép khuyên. Đếm số chu trình là chuyện khác.

::: proposition prop:shrp-cycles (Đếm chu trình) {lean="none: giả thiết nói về các máy chạy trong thời gian đa thức"}
Nếu có một máy Turing tính được số chu trình của mỗi đồ thị có hướng trong thời gian đa thức, thì $\mathrm{P} = \mathrm{NP}$.
:::

Ta thay mỗi cung bằng một đường đi mà ở nhiều chỗ trên đó có thể chọn một trong hai đường. Khi đó một chu trình đi qua mọi đỉnh được tính nhiều hơn tất cả các chu trình ngắn hơn gộp lại.

::: proof
Cho $G$ là một đồ thị có hướng có $n \geq 2$ đỉnh và không có khuyên. Bằng một máy như vậy, ta quyết định xem $G$ có một chu trình Hamilton hay không. Bài toán này là NP-đầy đủ (@thm:ckl-hamiltonian).

Đặt $L = n \lceil \log n \rceil$, nên $2^L \geq n^n$. Một *hình thoi* từ $u$ tới $v$ có hai đỉnh mới $a$ và $b$ và các cung $u \to a \to v$ và $u \to b \to v$. Thay mỗi cung của $G$ bằng một chuỗi gồm $L$ hình thoi, với các đỉnh mới giữa chúng. Đồ thị mới $G'$ được tính trong thời gian đa thức. Một chu trình của $G'$ không thể ở mãi bên trong một chuỗi, nên chu trình này đi qua trọn các chuỗi và tương ứng với một chu trình của $G$. Một chu trình có $k$ cung trong $G$ cho $2^{Lk}$ chu trình trong $G'$, một chu trình cho mỗi cách chọn đường trong $Lk$ hình thoi.

Nếu $G$ có một chu trình Hamilton, thì $G'$ có ít nhất $2^{Ln}$ chu trình. Nếu $G$ không có chu trình Hamilton nào, thì mọi chu trình của $G$ có không quá $n - 1$ cung. Một chu trình được xác định bởi danh sách các đỉnh của nó kể từ một điểm xuất phát cố định, nên có không quá $n + n^2 + \dots + n^{n-1} < n^n$ chu trình. Vậy số chu trình của $G'$ nhỏ hơn $n^n \cdot 2^{L(n-1)} \leq 2^{Ln}$. Số chu trình của $G'$ quyết định câu hỏi.
:::

::: example ex:shrp-cycles (Ba đỉnh)
Cho $G$ có ba đỉnh và đủ sáu cung. Đồ thị này có ba chu trình gồm hai cung và hai chu trình gồm ba cung. Ở đây $L = 3 \cdot 2 = 6$. Vậy $G'$ có $3 \cdot 2^{12} + 2 \cdot 2^{18} = 536\,576$ chu trình, nhiều hơn $2^{18} = 262\,144$.
:::

Có thể tìm một cặp ghép hoàn hảo trong thời gian đa thức, và @sec:shrp-zero-one chỉ ra rằng bài toán đếm số cặp ghép hoàn hảo là #P-đầy đủ. Với các công thức có hai literal trong mỗi mệnh đề tuyển, $\mathrm{SAT}$ thuộc $\mathrm{P}$ (@prop:ckl-two-sat) còn $\mathrm{\#SAT}$ là #P-đầy đủ (@exr:shrp-two-sat).

::: check chk:shrp-class
1. Cho $f \in \mathrm{\#P}$ sao cho $f(x) \geq 1$ với mọi $x$. Vì sao tập $B$ của $f$ không cho ngay một tập cho hàm $f - 1$?
2. Có bao nhiêu phép gán thỏa mãn $x_1 \vee x_2$, và có bao nhiêu phép gán thỏa mãn $(x_1 \vee x_2 \vee z)$ với một biến mới $z$? Vì sao công thức thứ hai không giúp được gì trong chứng minh của @thm:shrp-sharp-sat?
3. Trong chứng minh của @prop:shrp-cycles, lấy $L = 1$ và $n = 4$. Nêu một đồ thị không có chu trình Hamilton mà với đồ thị này $G'$ có ít nhất $2^4$ chu trình.
:::
