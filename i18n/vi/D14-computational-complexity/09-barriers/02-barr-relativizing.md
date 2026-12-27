---
title: "Các chứng minh tương đối hóa được"
source: content/D14-computational-complexity/09-barriers/02-barr-relativizing.md
source_hash: "29488fb9"
translator: agent
reviewed_by: ""
---

Bây giờ ta nói chính xác khi nào một định lý vượt qua phép thử, và ta áp dụng phép thử cho các định lý của các Chương 1 đến 7.

## Các phát biểu có lời sấm

::: definition def:barr-relativizing (Đúng với mọi lời sấm) {lean="none: Mathlib chưa có các lớp thời gian và không gian"}
Cho $S$ là một phát biểu về các lớp được định nghĩa bằng máy hoặc bằng mạch. Với $A \subseteq \{0, 1\}^*$, gọi $S^A$ là phát biểu trong đó mọi máy và mọi mạch của mọi lớp của nó có lời sấm $A$. Phát biểu $S$ *đúng với mọi lời sấm* nếu $S^A$ đúng với mỗi $A$. Các chi tiết như sau.

1. Một máy có thêm một băng câu hỏi và ba trạng thái mới, như trong @def:phie-relativized. Nếu không gian của máy bị chặn, thì các ô của băng câu hỏi mà máy ghé qua được tính vào không gian.
2. Một mạch có thêm các cổng cho $A$. Một cổng như vậy có một số bất kỳ $m \geq 0$ nút đầu vào, và cho $1$ nếu từ gồm các giá trị của các nút đó thuộc $A$. Cổng này được tính là $m + 1$ cổng.
3. Một phép quy dẫn ($\leq_p$ hoặc $\leq_\ell$) được tính mà không có lời sấm.
:::

Một [[relativizing-proof|**chứng minh tương đối hóa được**]] là một chứng minh vẫn đúng, từng dòng một, nếu mọi máy và mọi mạch của nó có cùng một lời sấm. Khái niệm thứ hai này nói về một văn bản, và nó không chính xác. Ta chỉ dùng nó theo một chiều: nếu ta có một chứng minh tương đối hóa được, thì định lý của nó đúng với mọi lời sấm.

::: proposition prop:barr-relativization (Rào cản tương đối hóa) {lean="none: Mathlib chưa có các lớp thời gian"}
Cả $\mathrm{P} = \mathrm{NP}$ lẫn $\mathrm{P} \neq \mathrm{NP}$ đều không đúng với mọi lời sấm. Vậy không có chứng minh tương đối hóa được nào quyết định được $\mathrm{P} = \mathrm{NP}$ có đúng hay không.
:::

::: proof
Phát biểu thứ nhất sai với lời sấm $B$ của @thm:phie-baker-gill-solovay, và phát biểu thứ hai sai với $\mathrm{TQBF}$.
:::

Đây là [[relativization-barrier|**rào cản tương đối hóa**]]. Một câu hỏi có rào cản này nếu hai lời sấm cho nó hai câu trả lời khác nhau. Với $\mathrm{P}$ và $\mathrm{PSPACE}$, cùng hai lời sấm đó dùng được. Ta có $\mathrm{NP}^B \subseteq \mathrm{PSPACE}^B$. Và $\mathrm{PSPACE}^{\mathrm{TQBF}} = \mathrm{PSPACE}$, vì băng câu hỏi được tính vào không gian, nên các câu hỏi có độ dài đa thức và một máy có thể tự tính các câu trả lời. Với $\mathrm{NP}$ và $\mathrm{coNP}$, lời sấm thứ nhất lại là $\mathrm{TQBF}$, và @sec:barr-random-oracle cho lời sấm thứ hai.

::: example ex:barr-hierarchy (Phân cấp thời gian, từng dòng một)
@sec:tihi-hierarchy liệt kê bốn sự kiện mà chứng minh của @thm:tihi-time-hierarchy cần. Cho mọi máy có lời sấm $A$.

1. *Danh sách các máy.* Bây giờ một mã còn mô tả cả băng câu hỏi và ba trạng thái của nó. Mã vẫn là một từ hữu hạn, và nó có thể có mọi độ dài đủ lớn.
2. *Phép mô phỏng.* Máy phổ dụng $U$ giữ băng câu hỏi của $M$ như một băng làm việc nữa. Khi $M$ hỏi, $U$ chép câu hỏi sang băng câu hỏi của chính nó và hỏi $A$. Một câu hỏi có độ dài $l$ tốn của $M$ ít nhất $l$ bước, vì băng câu hỏi trống sau mỗi câu hỏi. Vì vậy một lần chạy $t$ bước có các câu hỏi với tổng độ dài không quá $t$, và việc chép tốn nhiều nhất bằng $O(t)$ bước nữa của $M$. Cận cho $U$ chỉ thay đổi một hằng số nhân.
3. *Đồng hồ.* Đồng hồ chạy trên các băng riêng và không hỏi gì.
4. *Câu trả lời ngược lại.* Việc này đổi hai trạng thái và không liên quan gì đến $A$.

Vậy định lý đúng với mọi lời sấm. Nếu băng câu hỏi giữ lại từ của nó sau một câu hỏi, thì sự kiện thứ hai cần một chứng minh khác: $M$ có thể đổi một chữ cái và hỏi lại.
:::

## Các định lý của các Chương 1 đến 7

Một phép mô phỏng chỉ chạy một máy từng bước một, hoặc dùng máy như một chương trình con, vẫn đúng khi có một lời sấm. Bảng dưới đây xét một số định lý chính.

| Định lý | Với mọi lời sấm | Lý do |
| --- | --- | --- |
| các định lý phân cấp thời gian, @thm:tihi-time-hierarchy và @thm:tihi-ntime-hierarchy | đúng | các máy chạy các máy khác với một đồng hồ |
| các tập nằm giữa $\mathrm{P}$ và các tập đầy đủ, @thm:npcr-ladner | đúng | như trên, với một tập đầy đủ của $\mathrm{NP}^A$ thay cho $\mathrm{SAT}$ |
| Savitch và Immerman-Szelepcsényi, @thm:spcx-savitch và @thm:spcx-immerman-szelepcsenyi | đúng | một cấu hình chứa băng câu hỏi, nên một câu hỏi kiểm tra một bước |
| nếu $\Sigma_k^p = \Pi_k^p$ thì hệ phân cấp sụp đổ, @thm:phie-collapse | đúng | các lượng từ được ghép lại; máy là một chương trình con |
| $\mathrm{BPP} \subseteq \Sigma_2^p \cap \Pi_2^p$, @thm:bppr-sigma-two | đúng | máy là một chương trình con |
| $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}}$, @thm:shrp-toda | đúng | các chứng chỉ được ghép lại và được đếm |
| mỗi tập của $\mathrm{NP}$ quy dẫn được về $\mathrm{SAT}$, @thm:ckl-cook-levin và @thm:npcr-short-cook-levin | không | @prop:barr-fails, Phần 1 |
| mỗi tập của $\mathrm{PSPACE}$ quy dẫn được về $\mathrm{TQBF}$, @thm:spcx-tqbf | không | @prop:barr-fails, Phần 1 |
| $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(\sqrt{T \log T})$, @thm:spcx-williams | không | @prop:barr-fails, Phần 2 |
| hàm chẵn lẻ không thuộc $\mathrm{AC}^0$, @thm:ckts-parity | không | nếu $A$ là hàm chẵn lẻ, thì một cổng cho $A$ là đủ |

::: proposition prop:barr-fails (Ba định lý cần nhiều hơn một phép mô phỏng) {lean="none: Mathlib chưa có các lớp thời gian và không gian"}
1. Có một tập $A \in \mathrm{P}^A$ mà cả $A \leq_p \mathrm{SAT}$ lẫn $A \leq_p \mathrm{TQBF}$ đều không đúng.
2. Đặt $T(n) = n^2 + 2$. Có một tập quyết định được $A$ với $\mathrm{DTIME}^A(T) \not\subseteq \mathrm{SPACE}^A(\sqrt{T \log T})$.
:::

::: proof
*Phần 1.* Cho $A$ là một tập không quyết định được. Một máy chép đầu vào của nó lên băng câu hỏi và hỏi, nên $A \in \mathrm{P}^A$. Một tập quy dẫn được về một tập quyết định được thì quyết định được, nên $A$ không quy dẫn được về $\mathrm{SAT}$, cũng không quy dẫn được về $\mathrm{TQBF}$.

*Phần 2.* Ý tưởng là: một máy không thể đặt một câu hỏi dài hơn không gian của nó. Đặt $L_A = \{ 1^n : 1^{n^2} \in A \}$. Trên $1^n$, một máy viết $1^{n^2}$ và hỏi, trong thời gian $O(T)$. Vậy $L_A \in \mathrm{DTIME}^A(T)$. Đặt $s(n) = \sqrt{T(n) \log T(n)}$. Hàm này tăng chậm hơn $n^2$.

Cho $M_1, M_2, \dots$ là một danh sách mọi cặp gồm một máy có lời sấm và một hằng số $c_i$. Ở giai đoạn $i$, lấy $n_i > n_{i-1}$ nhỏ nhất với $c_i \, s(n_i) < n_i^2$, trong đó $n_0 = 0$. Chạy $M_i$ trên $1^{n_i}$ với tập $A$ hiện có, chừng nào máy dùng không quá $c_i \, s(n_i)$ ô, và dừng nếu có một cấu hình xuất hiện hai lần. Nếu máy không chấp nhận, đưa $1^{n_i^2}$ vào $A$. Lần chạy không hỏi từ nào dài bằng $1^{n_i^2}$, và mọi từ của các giai đoạn sau đều dài hơn. Vì vậy các câu trả lời của nó vẫn đúng với tập $A$ cuối cùng, và $M_i$ không quyết định $L_A$ trong không gian này. Mỗi giai đoạn là một phép tính hữu hạn, và các số $n_i$ tăng dần. Vậy $A$ quyết định được.
:::

Trong ba dòng của bảng về các máy có câu trả lời “không”, chứng minh nhìn vào bên trong một bước. Định lý Cook và Levin viết một lần chạy thành một công thức, và một bước chỉ chạm đến một số chữ cái bị chặn. Một câu hỏi tới $A$ chạm đến toàn bộ băng câu hỏi trong một bước, và không có tập chữ cái bị chặn nào cho biết câu trả lời có đúng hay không. Đây là dòng không còn đúng. Với $\mathrm{TQBF}$ và với @thm:spcx-williams, đó cũng là dòng này.

Một định lý có câu trả lời “không” không phải là một định lý yếu hơn. Đó là loại định lý mà một chứng minh của $\mathrm{P} \neq \mathrm{NP}$ cần ít nhất một lần. Định lý Shamir trong Chương 10 là một ví dụ nữa.

Hai định lý cần một nhận xét. @thm:spcx-cook-mertz vẫn đúng nếu máy $F$ tính cây hỏi một lời sấm, vì chứng minh của nó chỉ dùng $F$ như một chương trình con. @thm:ckts-barrington biến các mạch thành các chương trình, và với các cổng cho $A$, trước hết nó cần một định nghĩa cho một chương trình có câu hỏi.

::: pitfall pit:barr-fixed-set (Cách phát biểu có ý nghĩa)
“$\mathrm{SAT}$ là NP-đầy đủ” sai với một số lời sấm, vì $\mathrm{SAT}$ là một tập cố định. “$\mathrm{NP}$ có một tập đầy đủ” đúng với mọi lời sấm. Các phần tử của một tập đầy đủ của $\mathrm{NP}^A$ là các bộ ba: mã của một máy, một đầu vào $x$ và một từ $1^t$. Máy có lời sấm $A$ phải chấp nhận $x$ trên một nhánh có không quá $t$ bước.
:::

::: check chk:barr-relativizing
1. Tập $A$ trong Phần 1 của @prop:barr-fails có thể là tập rỗng không? Nó có thể quyết định được không?
2. Vì sao trong dòng của định lý Savitch, băng câu hỏi phải được tính vào không gian? Nếu không, một máy có $O(\log n)$ ô làm việc có thể làm gì?
3. “$\mathrm{NP} \subseteq \mathrm{EXP}$” có đúng với mọi lời sấm không?
:::
