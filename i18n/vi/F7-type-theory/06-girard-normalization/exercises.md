---
title: Bài tập
source: content/F7-type-theory/06-girard-normalization/exercises.md
source_hash: "01c4f990"
translator: agent
reviewed_by: ""
---

::: exercise exr:girsn-sets {level=1}
Những tập nào dưới đây là ứng viên? Với mỗi tập không phải là ứng viên, hãy gọi tên điều kiện bị vi phạm và một hạng thức tại đó điều kiện bị vi phạm.

1. Tập các hạng thức của SN ở dạng chuẩn tắc.
2. Tập các hạng thức trung tính của SN.
3. Tập các hạng thức của SN có dạng chuẩn tắc không phải là $\lambda x.\lambda y.y$.
4. Tập các hạng thức $M \in \mathrm{SN}$ với $\nu(M) \le 3$.
:::

::: exercise exr:girsn-universe {level=1}
Hãy chạy `girsn -least` trên $(\lambda x.x\,x)\,(\lambda y.y)$, trên $(\lambda x.\lambda y.y)\,((\lambda z.z)\,w)$ và trên $x\,((\lambda y.y)\,z)$. Với mỗi hạng thức của mỗi tập nền, hãy giải thích vì sao nó thuộc hoặc không thuộc $\mathrm{N}_0$.
:::

::: exercise exr:girsn-arrow-example {level=1}
Hãy chứng tỏ rằng $\lambda x.x\,x$ thuộc $\mathrm{N}_0 \to \mathrm{N}_0$ và không thuộc $\mathrm{SN} \to \mathrm{SN}$.
:::

::: exercise exr:girsn-church-steps {level=1}
Hãy cho một hạng thức $M$ của Hệ F theo phong cách Church với một phép rút gọn ba bước mà bản xóa kiểu của nó có một bước. Những bước nào của phép rút gọn làm giảm số đếm $\Lambda(M)$ của @lem:girsn-erasure?
:::

::: exercise exr:girsn-k {level=1}
Không dùng @thm:girsn-adequacy, hãy chứng tỏ rằng $\lambda x.\lambda y.x$ thuộc $[\![\forall X.\forall Y.X \to Y \to X]\!]\rho$, còn $\lambda x.\lambda y.y$ thì không.
:::

::: exercise exr:girsn-neutral {level=1}
Những hạng thức nào trong số $x$, $\lambda x.x$, $x\,(\lambda y.y)$, $(\lambda x.\lambda y.y)\,z$, $(\lambda x.x\,x)\,y$ và $\lambda x.(\lambda y.y)\,x$ là trung tính? Những hạng thức nào trong số đó thuộc $\mathrm{N}_0$?
:::

::: exercise exr:girsn-cr-graph {level=1}
Hãy vẽ đồ thị rút gọn của $M = (\lambda x.x\,y)\,((\lambda z.z)\,((\lambda u.u)\,w))$, và cho $\nu$ của mỗi hạng thức của nó. Sau đó hãy chỉ dùng CR3 để chứng tỏ rằng $M$ thuộc mọi ứng viên, như trong @fig:girsn-conditions. CR3 đặt các hạng thức vào theo thứ tự nào?
:::

::: exercise exr:girsn-tait-agree {level=2}
Hãy đọc các kiểu nguyên tử của phép tính λ có kiểu đơn giản như các biến kiểu. Cho $\rho X = \mathrm{SN}$ với mọi $X$. Hãy chứng tỏ rằng $[\![A]\!]\rho = \mathrm{Red}_A$ của @def:stlc-reducible với mọi kiểu đơn giản $A$. Khi đó những bước nào của chứng minh @thm:girsn-girard trở thành chứng minh của @thm:stlc-tait?
:::

::: exercise exr:girsn-reach {level=2}
Cho $E$ là một tập các phép trừu tượng hóa, và cho $R_E$ là tập các hạng thức $M \in \mathrm{SN}$ sao cho không phép rút gọn nào của $M$ kết thúc ở một hạng thức của $E$.

1. Hãy chứng tỏ rằng $R_E$ là một ứng viên.
2. Hãy chứng tỏ rằng $R_E = \mathrm{N}_0$ khi $E$ là tập mọi phép trừu tượng hóa, và $R_E = \mathrm{SN}$ khi $E$ rỗng.
3. Hãy tìm hai tập phép trừu tượng hóa $E$ và $E'$ sao cho $R_E$ và $R_{E'}$ không chứa nhau.
:::

::: exercise exr:girsn-nu {level=2}
Hãy tính $\nu((\lambda x.x\,x)\,((\lambda y.y)\,z))$ bằng tay, và cho một phép rút gọn có độ dài đó. Sau đó hãy viết phép rút gọn dài nhất của $\overline{2}\,\overline{0}$ đã xóa kiểu, và giải thích vì sao thứ tự chuẩn ngắn hơn. Hãy kiểm tra cả hai giá trị bằng `girsn -nu`.
:::

::: exercise exr:girsn-ack-steps {level=2}
`ExampleAckF` cho số bước của $\mathrm{ack}\,\overline{3}\,\overline{n}$ với $n \le 3$. Hãy tìm số bước của $\mathrm{ack}\,\overline{3}\,\overline{4}$ và của $\mathrm{ack}\,\overline{4}\,\overline{0}$ bằng `girsn -ack`. Hãy so sánh tỉ số giữa số bước và giá trị dọc theo hàng $m = 3$, và giải thích vì sao phép tính $\mathrm{ack}\,\overline{4}\,\overline{1}$ nằm ngoài tầm với.
:::

::: exercise exr:girsn-ack-stlc {level=2}
Hãy thử gán kiểu cho hạng thức $G$ của @prop:girsn-ackermann trong phép tính λ có kiểu đơn giản, với $f : N_A \to N_A$ cho các số $N_A = (A \to A) \to A \to A$ của Chương 2. Hãy chứng tỏ rằng $G$ không thể có một kiểu $B \to B$ với $B = N_A \to N_A$, nên phép lặp $m\,G\,\mathrm{succ}$ không có kiểu đơn giản nào có dạng này. Thể hiện nào trong $\mathrm{ack}$ dùng tính phi vị từ?
:::

::: exercise exr:girsn-lean-cr2 {level=2}
Hãy thêm vào đoạn mã Lean của @sec:girsn-lean một hàm `App : T → T → T` và giả thiết rằng `Step m m'` cho `Step (App m n) (App m' n)`. Hãy định nghĩa mũi tên `Arrow R S` của @sec:girsn-candidates, và chứng minh CR2 cho nó khi `S` là một ứng viên. Hãy biên dịch nó trên máy của bạn bằng `lake env lean`.
:::

::: exercise exr:girsn-closed {level=2}
Bài tập này chỉ ra vì sao một ứng viên phải chứa các biến.

1. Cho $S_c$ là tập các hạng thức đóng trong SN. Hãy chứng tỏ rằng $S_c$ thỏa CR1 và CR2, và không thỏa CR3.
2. Hãy chứng tỏ rằng tập rỗng thỏa CR1 và CR2, và tập $\emptyset \to \mathrm{SN}$ không thỏa CR1.
3. Hãy nêu hai bước trong các chứng minh của chương này có dùng một biến trong một ứng viên.
:::

::: exercise exr:girsn-adequacy-trace {level=2}
Hãy cho một phép suy dẫn của $\vdash \lambda f.\lambda x.f\,(f\,x) : \mathrm{Nat}$ theo phong cách Curry. Sau đó hãy theo dõi chứng minh của @thm:girsn-adequacy trên phép suy dẫn đó, như @fig:girsn-adequacy làm với $\lambda x.x$: với mỗi phán đoán, hãy nói trường hợp nào của chứng minh được áp dụng và nó cho sự kiện nào.
:::

::: exercise exr:girsn-predicative {level=3}
Cho Hệ F$_0$ là Hệ F với quy tắc ${\forall}\mathrm{E}$ bị giới hạn ở các kiểu $C$ không chứa $\forall$. Hãy định nghĩa các tập hạng thức thuần $\mathrm{Red}_A$ bằng đệ quy theo số ký hiệu $\forall$ trong $A$ rồi theo $A$. Cho $\mathrm{Red}_X = \mathrm{SN}$, $\mathrm{Red}_{A \to B} = \mathrm{Red}_A \to \mathrm{Red}_B$, và cho $\mathrm{Red}_{\forall X.A}$ là tập các hạng thức thuộc $\mathrm{Red}_{A[X := C]}$ với mọi kiểu $C$ không có $\forall$. Hãy chứng minh bằng các tập này rằng mọi hạng thức gán được kiểu trong Hệ F$_0$ là chuẩn hóa mạnh. Hãy giải thích vì sao định nghĩa không cần lượng từ nào trên mọi ứng viên.
:::

::: exercise exr:girsn-monotone {level=3}
Các lần xuất hiện tự do của $X$ trong một kiểu có dấu. Lần xuất hiện $X$ trong kiểu $X$ là dương. Trong $A \to B$, các lần xuất hiện dương là các lần xuất hiện âm của $A$ và các lần xuất hiện dương của $B$, và các lần xuất hiện âm là các lần xuất hiện dương của $A$ và các lần xuất hiện âm của $B$. Trong $\forall Y.A$ với $Y \ne X$, chúng là các lần xuất hiện của $A$. Cho $\rho$ và $\rho'$ là hai phép gán trùng nhau trừ tại $X$, với $\rho X \subseteq \rho' X$.

1. Hãy chứng tỏ rằng $[\![A]\!]\rho \subseteq [\![A]\!]\rho'$ nếu $X$ không có lần xuất hiện tự do âm nào trong $A$, và $[\![A]\!]\rho' \subseteq [\![A]\!]\rho$ nếu $X$ không có lần xuất hiện tự do dương nào trong $A$.
2. Hãy suy ra rằng $[\![\forall Y.(X \to Y) \to Y]\!]\rho$ tăng theo $\rho X$.
3. Hãy chứng tỏ rằng với $\rho X = \mathrm{N}_0$ và $\rho' X = \mathrm{SN}$, không tập nào trong hai tập $[\![X \to X]\!]\rho$ và $[\![X \to X]\!]\rho'$ chứa tập kia.
:::

::: exercise exr:girsn-gallier1990 {level=4 source=gallier1990}
Một tập hạng thức $S$ là bão hòa nếu $S \subseteq \mathrm{SN}$, nếu $x\,N_1 \cdots N_k \in S$ với mọi biến $x$ và mọi $N_1, \dots, N_k \in \mathrm{SN}$, và nếu $(\lambda x.P)\,N\,N_1 \cdots N_k \in S$ mỗi khi $P[x := N]\,N_1 \cdots N_k \in S$ và $N \in \mathrm{SN}$. Hãy chứng tỏ rằng SN là bão hòa, rằng các tập bão hòa đóng dưới mũi tên của @sec:girsn-candidates và dưới các giao khác rỗng, và rằng @lem:girsn-abstraction đúng với các tập bão hòa. Hãy kết luận rằng chứng minh của @thm:girsn-girard vẫn đúng khi dùng các tập bão hòa thay cho các ứng viên. Mọi ứng viên có bão hòa không?
:::
