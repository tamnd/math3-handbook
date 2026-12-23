---
title: "Ba literal trong mỗi mệnh đề tuyển"
source: content/D12-algorithms/12-cook-levin/03-ckl-three-sat.md
source_hash: "4c558fe0"
translator: agent
reviewed_by: ""
---

## Từ CNF-SAT về 3-SAT

Các phép quy dẫn của những mục tiếp theo bắt đầu từ các công thức mà mọi mệnh đề tuyển đều có cùng một độ dài nhỏ. Khi đó một khối ghép cho một mệnh đề tuyển là một mảnh cố định của một đồ thị hoặc một số.

::: definition def:ckl-three-sat (3-SAT)
**Bài toán 3-SAT** là hạn chế của CNF-SAT trên các công thức mà mỗi mệnh đề tuyển có đúng ba literal, trên ba biến khác nhau.
:::

::: lean def:ckl-three-sat
:::

::: theorem thm:ckl-three-sat (3-SAT là NP-đầy đủ) {lean="none: chứng minh cần định lý Cook-Levin, mà thư viện này chưa phát biểu"}
3-SAT là NP-đầy đủ.
:::

::: proof
3-SAT thuộc NP, vì nó là một trường hợp riêng của CNF-SAT. Ta quy dẫn CNF-SAT về nó, từng mệnh đề tuyển một. Trước hết bỏ các literal lặp lại khỏi mỗi mệnh đề tuyển, và bỏ mỗi mệnh đề tuyển chứa một literal cùng phủ định của nó, vì mọi phép gán đều thỏa mãn nó. Cho $C = (\ell_1 \vee \dots \vee \ell_k)$ là một mệnh đề tuyển còn lại, và cho $y$, $z$, $y_1, y_2, \dots$ là các biến mới, khác nhau cho mỗi mệnh đề tuyển.

- Nếu $k = 3$, giữ $C$.
- Nếu $k = 2$, dùng $(\ell_1 \vee \ell_2 \vee y) \wedge (\ell_1 \vee \ell_2 \vee \neg y)$.
- Nếu $k = 1$, dùng bốn mệnh đề tuyển $(\ell_1 \vee \pm y \vee \pm z)$ với cả bốn cách chọn dấu.
- Nếu $k = 0$, dùng tám mệnh đề tuyển trên ba biến mới với mọi cách chọn dấu. Không phép gán nào thỏa mãn chúng, và cũng không phép gán nào thỏa mãn mệnh đề tuyển rỗng.
- Nếu $k \ge 4$, dùng chuỗi
$$
(\ell_1 \vee \ell_2 \vee y_1) \wedge (\neg y_1 \vee \ell_3 \vee y_2) \wedge (\neg y_2 \vee \ell_4 \vee y_3) \wedge \dots \wedge (\neg y_{k-3} \vee \ell_{k-1} \vee \ell_k).
$$

Với $k \le 2$, các mệnh đề tuyển mới có cùng phần $\ell$ chỉ khác nhau ở dấu của các biến mới. Vậy có một mệnh đề tuyển mới có mọi literal mới đều sai, và nhóm mệnh đề tuyển đúng với một phép gán khi và chỉ khi phép gán đó thỏa mãn $C$.

Với $k \ge 4$, giả sử một phép gán làm $\ell_t$ đúng. Đặt $y_i$ đúng với $i \le t - 2$ và sai với $i \ge t - 1$. Khi đó mỗi mệnh đề tuyển của chuỗi có một literal đúng: các mệnh đề tuyển trước $\ell_t$ nhờ $y_i$, mệnh đề tuyển của $\ell_t$ nhờ $\ell_t$, và các mệnh đề tuyển sau nó nhờ $\neg y_i$. Ngược lại, giả sử mọi $\ell_i$ đều sai. Khi đó mệnh đề tuyển thứ nhất buộc $y_1$ đúng, mệnh đề tuyển thứ hai buộc $y_2$ đúng, và cứ thế cho tới $y_{k-3}$, và mệnh đề tuyển cuối cùng sai. Vậy chuỗi thỏa được, với các giá trị cho các $y_i$, khi và chỉ khi $C$ được thỏa mãn.

Công thức mới có nhiều nhất $8$ mệnh đề tuyển cho mỗi mệnh đề tuyển ngắn và $k - 2$ mệnh đề tuyển cho một mệnh đề tuyển độ dài $k \ge 4$, nên kích thước của nó là $O(|\varphi|)$, và một lần duyệt viết ra nó. Công thức ban đầu thỏa được khi và chỉ khi công thức mới thỏa được, vì các biến mới của mỗi mệnh đề tuyển không xuất hiện trong mệnh đề tuyển nào khác.
:::

Hàm `ToThreeSAT` của gói đi theo chứng minh, từng trường hợp một. Các phép kiểm thử áp dụng nó cho các công thức ngẫu nhiên với các mệnh đề tuyển có từ 0 tới 6 literal. Chúng kiểm tra rằng mỗi kết quả có ba literal trên các biến khác nhau trong mỗi mệnh đề tuyển, và rằng nó thỏa được khi và chỉ khi đầu vào thỏa được.

Cận ba là chặt theo một nghĩa mạnh. Năm 1984 C. A. Tovey chỉ ra rằng 3-SAT vẫn là NP-đầy đủ khi mỗi biến xuất hiện trong nhiều nhất bốn mệnh đề tuyển [@tovey1984]. Ông cũng chỉ ra rằng một công thức của 3-SAT mà mỗi biến xuất hiện trong nhiều nhất ba mệnh đề tuyển luôn thỏa được. @exr:ckl-four-occurrences yêu cầu chứng minh nửa thứ nhất.

## Hai literal trong mỗi mệnh đề tuyển

Với hai literal trong mỗi mệnh đề tuyển, bài toán thuộc P. 2-SAT là hạn chế của CNF-SAT trên các mệnh đề tuyển có nhiều nhất hai literal.

::: proposition prop:ckl-two-sat (2-SAT thuộc P) {lean="none: chứng minh cần đồ thị kéo theo của một công thức và các thành phần liên thông mạnh của nó, mà thư viện này chưa phát biểu"}
2-SAT được quyết định trong $O(n + m)$ bước với $n$ biến và $m$ mệnh đề tuyển.
:::

::: proof
Một mệnh đề tuyển gồm một literal $\ell$ cũng là $(\ell \vee \ell)$. Chương 6 dựng đồ thị kéo theo, với một cung từ $\neg a$ tới $b$ và từ $\neg b$ tới $a$ cho mỗi mệnh đề tuyển $(a \vee b)$. Nó chỉ ra rằng công thức thỏa được khi và chỉ khi không biến nào nằm trong cùng một thành phần liên thông mạnh với phủ định của nó (@exr:gra-two-sat). Các thành phần liên thông mạnh tốn $O(n + m)$ bước.
:::

Vậy bước từ hai lên ba literal trong một mệnh đề tuyển là bước từ thời gian tuyến tính lên NP-đầy đủ, trừ khi $\mathrm{P} = \mathrm{NP}$. Lý do thấy được trong phép quy dẫn: một mệnh đề tuyển gồm hai literal là hai phép kéo theo, và các phép kéo theo nối thành chuỗi dọc theo các đường đi của một đồ thị. Một mệnh đề tuyển gồm ba literal nói rằng “nếu $a$ và $b$ sai thì $c$ đúng”, và một điều kiện trên hai literal cùng lúc không đặt vừa vào một đồ thị của các literal đơn lẻ. Cùng một mẫu hình xuất hiện với các phép tô màu trong @sec:ckl-colouring: hai màu thì dễ và ba màu thì khó.

::: check chk:ckl-three-sat
1. Viết chuỗi cho mệnh đề tuyển $(x_1 \vee x_2 \vee x_3 \vee x_4 \vee x_5)$, và cho các biến mới giá trị khi chỉ $x_4$ đúng.
2. Vì sao các biến mới của các mệnh đề tuyển khác nhau phải khác nhau?
3. Viết đồ thị kéo theo của $(x_1 \vee x_2) \wedge (\neg x_1 \vee x_2) \wedge (\neg x_2 \vee x_1)$. Công thức có thỏa được không?
:::
