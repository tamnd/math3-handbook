---
title: Lời giải
source: content/F7-type-theory/06-girard-normalization/solutions.md
source_hash: "0f2280f9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:girsn-candidates
1. $(\lambda x.x)\,y$ thuộc $\mathrm{N}_0$: các phép rút gọn của nó kết thúc ở $(\lambda x.x)\,y$ hoặc ở $y$. $(\lambda x.x)\,(\lambda y.y)$ không thuộc, vì nó rút gọn về phép trừu tượng hóa $\lambda y.y$.
2. Hạng thức $x\,y$ trung tính và ở dạng chuẩn, nên nó không có kết quả rút gọn nào, và CR3 đặt nó vào mỗi ứng viên.
3. CR2 không thỏa: $(\lambda x.x)\,(\lambda y.y)$ trung tính và thuộc SN, còn kết quả rút gọn $\lambda y.y$ của nó không trung tính.
:::

::: answer chk:girsn-interpretation
1. Không. Tập đó là $\mathrm{SN} \to \mathrm{SN}$, và $\lambda x.x\,x \in \mathrm{SN}$, nhưng $(\lambda x.x\,x)\,(\lambda x.x\,x)$ là $\Omega$, không thuộc SN.
2. $[\![\forall Y.X]\!]\rho[X \mapsto R] = \bigcap_{S \in \mathcal{C}} R = R$, vì $Y$ không tự do trong $X$. Vậy $[\![\forall X.\forall Y.X]\!]\rho = \bigcap_{R \in \mathcal{C}} R = \mathrm{N}_0$ theo @prop:girsn-forall.
3. Theo phần 1 của @prop:girsn-substitution: hai phép gán bất kỳ trùng nhau trên tập rỗng $\operatorname{FTV}(A)$.
:::

## Bài tập

::: solution exr:girsn-sets
1. Không phải một ứng viên. CR3 không thỏa tại $(\lambda x.x)\,y$, hạng thức trung tính có kết quả rút gọn duy nhất $y$ thuộc tập, như `ExampleUniverse` cho thấy.
2. Không phải một ứng viên. CR2 không thỏa tại $(\lambda x.x)\,(\lambda y.y)$, với kết quả rút gọn $\lambda y.y$.
3. Là một ứng viên. CR1 đúng theo định nghĩa, và CR2 đúng vì một hạng thức và kết quả rút gọn của nó có cùng dạng chuẩn. Với CR3, cho $M$ trung tính với mọi kết quả rút gọn của nó thuộc tập. Khi đó $M \in \mathrm{SN}$. Nếu $M$ ở dạng chuẩn, dạng chuẩn của nó là $M$, là trung tính. Nếu không, dạng chuẩn của nó là dạng chuẩn của một kết quả rút gọn, và dạng chuẩn đó không phải là $\lambda x.\lambda y.y$.
4. Không phải một ứng viên. CR3 không thỏa tại $(\lambda z.z)^4\,x$, phép áp dụng liên tiếp bốn bản sao của $\lambda z.z$ vào $x$, viết là $(\lambda z.z)\,((\lambda z.z)\,(\cdots\,x))$. Nó trung tính với $\nu = 4$, và mỗi kết quả rút gọn của nó có ba bản sao, với $\nu = 3$.
:::

::: solution exr:girsn-universe
Vũ trụ của $(\lambda x.x\,x)\,(\lambda y.y)$ gồm hạng thức này, $(\lambda y.y)\,(\lambda y.y)$ và $\lambda y.y$, và không hạng thức nào thuộc $\mathrm{N}_0$: phép trừu tượng hóa không trung tính, và hai phép áp dụng rút gọn về nó. Vũ trụ của $(\lambda x.\lambda y.y)\,((\lambda z.z)\,w)$ gồm hạng thức này, $(\lambda x.\lambda y.y)\,w$ và $\lambda y.y$, và không hạng thức nào thuộc $\mathrm{N}_0$ vì cùng lý do. Trong vũ trụ của $x\,((\lambda y.y)\,z)$ cả hai hạng thức, hạng thức đã cho và $x\,z$, đều thuộc $\mathrm{N}_0$: chúng trung tính, và mọi kết quả rút gọn đều có biến đầu $x$.
:::

::: solution exr:girsn-arrow-example
Cho $N \in \mathrm{N}_0$. Hạng thức $(\lambda x.x\,x)\,N$ là trung tính, nên theo CR3 cho $\mathrm{N}_0$ chỉ cần các kết quả rút gọn của nó thuộc $\mathrm{N}_0$, và ta dùng quy nạp theo $\nu(N)$. Các kết quả rút gọn là $(\lambda x.x\,x)\,N'$ với $N \to_\beta N'$, thuộc $\mathrm{N}_0$ theo giả thiết quy nạp, và $N\,N$. Hạng thức $N\,N$ thuộc SN: một phép rút gọn của $N\,N$ không bao giờ tạo ra redex ở gốc, vì $N$ không bao giờ rút gọn về một phép trừu tượng hóa, nên nó gồm các phép rút gọn của hai bản sao của $N$. Vì cùng lý do, nó không bao giờ kết thúc ở một phép trừu tượng hóa. Vậy $N\,N \in \mathrm{N}_0$. Với phần thứ hai, $\lambda x.x\,x \in \mathrm{SN}$ và $(\lambda x.x\,x)\,(\lambda x.x\,x) = \Omega \notin \mathrm{SN}$.
:::

::: solution exr:girsn-church-steps
Cho $z : B$ và $M = (\Lambda X.\lambda x{:}X.x)\,[B]\,((\Lambda Y.\lambda y{:}Y.y)\,[B]\,z)$, có kiểu $B$. Phép rút gọn rút gọn $\beta\forall$-redex thứ nhất, rồi đến cái thứ hai, rồi $\beta$-redex $(\lambda x{:}B.x)\,((\lambda y{:}B.y)\,z)$, cho $(\lambda y{:}B.y)\,z$. Bản xóa kiểu của bốn hạng thức là $(\lambda x.x)\,((\lambda y.y)\,z)$, cũng hạng thức đó thêm hai lần nữa, và $(\lambda y.y)\,z$: một bước. Hai bước $\beta\forall$ hạ $\Lambda$ từ $2$ xuống $1$ và xuống $0$, và bước $\beta$ giữ nó ở $0$.
:::

::: solution exr:girsn-k
Cho $R$ và $S$ là các ứng viên. Với $N \in R$, hạng thức $\lambda y.N$ thuộc $S \to R$ theo @lem:girsn-abstraction, vì $N[y := P] = N \in R$ với mỗi $P \in S$, với $y$ không tự do trong $N$ sau một phép đổi tên. Vậy $x[x := N] = N$ cho, lại theo bổ đề, $\lambda x.\lambda y.x \in R \to (S \to R)$. Điều này đúng với mọi $R$ và $S$, nên hạng thức thuộc cả hai phép giao. Với $\lambda x.\lambda y.y$, lấy $R = \mathrm{N}_0$, $S = \mathrm{SN}$, $N = x \in \mathrm{N}_0$ và $P = \lambda z.z \in \mathrm{SN}$. Hạng thức $(\lambda x.\lambda y.y)\,x\,(\lambda z.z)$ rút gọn về phép trừu tượng hóa $\lambda z.z$, nên nó không thuộc $\mathrm{N}_0$.
:::

::: solution exr:girsn-neutral
Các hạng thức trung tính là $x$, $x\,(\lambda y.y)$, $(\lambda x.\lambda y.y)\,z$ và $(\lambda x.x\,x)\,y$: một biến và ba phép áp dụng. Các hạng thức $\lambda x.x$ và $\lambda x.(\lambda y.y)\,x$ là các phép trừu tượng hóa. Phép rút gọn rỗng của một hạng thức kết thúc ở chính hạng thức đó, nên không phép trừu tượng hóa nào thuộc $\mathrm{N}_0$. Các hạng thức $x$ và $x\,(\lambda y.y)$ là chuẩn và không phải phép trừu tượng hóa, nên chúng thuộc $\mathrm{N}_0$. Hạng thức $(\lambda x.x\,x)\,y$ có một kết quả rút gọn duy nhất $y\,y$, là hạng thức chuẩn, nên nó thuộc $\mathrm{N}_0$. Hạng thức $(\lambda x.\lambda y.y)\,z$ là trung tính, nhưng nó rút gọn về phép trừu tượng hóa $\lambda y.y$, nên nó không thuộc $\mathrm{N}_0$.
:::

::: solution exr:girsn-cr-graph
Viết $I$ cho $\lambda z.z$ và cho $\lambda u.u$, hai hạng thức chỉ khác nhau ở tên của biến bị buộc, để $M = (\lambda x.x\,y)\,(I\,(I\,w))$. Đồ thị có sáu hạng thức. Hạng thức $M$ có hai kết quả rút gọn: $I\,(I\,w)\,y$, từ redex ngoài, và $(\lambda x.x\,y)\,(I\,w)$, từ redex bất kỳ trong hai redex của $I\,(I\,w)$. Cả hai redex của $I\,(I\,w)\,y$ đều cho $I\,w\,y$. Hạng thức $(\lambda x.x\,y)\,(I\,w)$ có các kết quả rút gọn $I\,w\,y$ và $(\lambda x.x\,y)\,w$. Mỗi hạng thức $I\,w\,y$ và $(\lambda x.x\,y)\,w$ có một kết quả rút gọn duy nhất $w\,y$, là hạng thức chuẩn. Vậy $\nu(w\,y) = 0$, hai hạng thức phía trên nó có $\nu = 1$, hai kết quả rút gọn của $M$ có $\nu = 2$, và $\nu(M) = 3$. Cả sáu hạng thức đều là phép áp dụng, nên chúng trung tính. Cho $R$ là một ứng viên. CR3 đặt $w\,y$ vào $R$, vì nó không có kết quả rút gọn. Khi đó $I\,w\,y$ và $(\lambda x.x\,y)\,w$ có mọi kết quả rút gọn thuộc $R$, nên CR3 đặt chúng vào. Sau đó CR3 đặt hai kết quả rút gọn của $M$ vào, và cuối cùng là $M$. Thứ tự là thứ tự tăng dần của $\nu$.
:::

::: solution exr:girsn-tait-agree
Quy nạp theo $A$. Với một nguyên tử, $[\![X]\!]\rho = \mathrm{SN} = \mathrm{Red}_X$. Với $A \to B$, cả hai vế là tập các $M$ có $M N$ thuộc tập của $B$ với mọi $N$ thuộc tập của $A$. Giả thiết quy nạp làm các tập của $A$ và của $B$ bằng nhau. Khi đó @prop:girsn-arrow là trường hợp $A \to B$ của @prop:stlc-reducible-sn, @lem:girsn-abstraction là @lem:stlc-abstraction, và @thm:girsn-adequacy không có các trường hợp của $\forall$ và với $\rho$ này là @thm:stlc-tait.
:::

::: solution exr:girsn-reach
1. CR1 đúng theo định nghĩa. Với CR2, một phép rút gọn của một kết quả rút gọn $M'$ của $M$, với bước $M \to_\beta M'$ ở đầu, là một phép rút gọn của $M$. Với CR3, cho $M$ trung tính với mọi kết quả rút gọn của nó thuộc $R_E$. Khi đó $M \in \mathrm{SN}$. Phép rút gọn rỗng kết thúc ở $M$, hạng thức không phải là một phép trừu tượng hóa nên không thuộc $E$, và mọi phép rút gọn khác của $M$ đi tiếp từ một kết quả rút gọn, nên nó không kết thúc trong $E$.
2. Với $E$ là tập mọi phép trừu tượng hóa, đây là định nghĩa của $\mathrm{N}_0$. Với $E$ rỗng, điều kiện đúng với mọi hạng thức.
3. $E = \{\lambda a.a\}$ và $E' = \{\lambda a.\lambda b.b\}$. Hạng thức $\lambda a.\lambda b.b$ thuộc $R_E$ và không thuộc $R_{E'}$, còn $\lambda a.a$ thuộc $R_{E'}$ và không thuộc $R_E$.
:::

::: solution exr:girsn-nu
Cho $I = \lambda y.y$ và $M = (\lambda x.x\,x)\,(I\,z)$. Phép rút gọn $M \to (I\,z)\,(I\,z) \to z\,(I\,z) \to z\,z$ có ba bước. Không phép rút gọn nào dài hơn: bước đầu tiên còn lại cho $(\lambda x.x\,x)\,z$, rồi $z\,z$, và từ $(I\,z)\,(I\,z)$ mỗi bước loại bỏ một trong hai redex. Vậy $\nu(M) = 3$, và `girsn -nu` cho $\nu = 3$ với $6$ hạng thức. Với $\overline{2}\,\overline{0} = (\lambda f.\lambda x.f\,(f\,x))\,(\lambda f.\lambda x.x)$ một phép rút gọn dài nhất là
$$ \overline{2}\,\overline{0} \to \lambda x.\overline{0}\,(\overline{0}\,x) \to \lambda x.\overline{0}\,(\lambda x'.x') \to \lambda x.\lambda x'.x', $$
với ba bước. Thứ tự chuẩn rút gọn $\overline{0}\,(\cdots)$ bên ngoài trước, việc này bỏ đi redex bên trong, và cần hai bước. `girsn -nu` cho $\nu = 3$ với $4$ hạng thức.
:::

::: solution exr:girsn-ack-steps
`girsn -ack 3,4` cho $A(3, 4) = 125$ trong $15765$ bước, và `girsn -ack 4,0` cho $A(4, 0) = 13$ trong $195$ bước. Dọc theo hàng $m = 3$, tỉ số giữa số bước và giá trị vào khoảng $7.4$, $14.7$, $30.4$, $62.2$ và $126.1$. Vậy tỉ số tăng nhanh xấp xỉ như giá trị, và số bước tăng xấp xỉ như bình phương của giá trị. $A(4, 1) = A(3, 13) = 2^{16} - 3 = 65533$, nên theo tỉ số này phép tính cần hơn $10^9$ bước trên các hạng thức có hơn $10^5$ ký hiệu, vì riêng số Church của $65533$ đã có hơn $1.3 \cdot 10^5$ ký hiệu.
:::

::: solution exr:girsn-ack-stlc
Trong $G = \lambda f.\lambda n.n\,f\,(f\,\overline{1})$ với $f : N_A \to N_A$, hạng thức $n$ được áp dụng vào $f$ và vào $f\,\overline{1} : N_A$, nên $n : (N_A \to N_A) \to N_A \to N_A = N_{N_A}$, và $G : (N_A \to N_A) \to N_{N_A} \to N_A$. Với kiểu $B \to B$ trong đó $B = N_A \to N_A$, ta sẽ cần $N_{N_A} = N_A$. Kiểu $N_{N_A}$ chứa $N_A$ như một phần thực sự, nên hai kiểu khác nhau. Trong $\mathrm{ack}$ có hai phép thế thể hiện dùng tính phi vị từ. Trong $m\,[\mathrm{Nat} \to \mathrm{Nat}]$ và trong $n\,[\mathrm{Nat}]$, lượng từ của $\mathrm{Nat} = \forall X.(X \to X) \to X \to X$ được thể hiện bằng một kiểu chứa $\mathrm{Nat}$. Thể hiện $n\,[\mathrm{Nat}]$ là thể hiện chặn phép định kiểu đơn giản ở trên, vì nó làm kiểu của $n$ bằng kiểu của kết quả.
:::

::: solution exr:girsn-lean-cr2
Bên trong namespace `Girsn` của @sec:girsn-lean:

```lean
variable (App : T → T → T)

def Arrow (R S : T → Prop) : T → Prop :=
  fun m => ∀ n, R n → S (App m n)

theorem arrow_cr2 (hApp : ∀ m m' n, Step m m' → Step (App m n) (App m' n))
    (R S : T → Prop) (hS : Candidate Step Neutral S) :
    ∀ m m', Arrow App R S m → Step m m' → Arrow App R S m' :=
  fun m m' h hs n hn => hS.cr2 _ _ (h n hn) (hApp m m' n hs)
```

Chứng minh là trường hợp CR2 của @prop:girsn-arrow: với `n` thuộc `R`, `App m n` thuộc `S`, và nó bước tới `App m' n`. Với Lean 4.36.0 tệp được kiểm tra thành công, và `#print axioms Girsn.arrow_cr2` báo không có tiên đề nào. CR1 cần một biến thuộc `R`, và CR3 cần một phép quy nạp theo $\nu$, phép quy nạp này cần các kết quả rút gọn của `App m n` và vì thế cần thêm cấu trúc trên `T`.
:::

::: solution exr:girsn-closed
1. CR1 đúng theo định nghĩa. Một kết quả rút gọn của một hạng thức đóng là đóng, vì phép rút gọn không thêm biến tự do nào, và một kết quả rút gọn của một hạng thức trong SN thuộc SN, nên CR2 đúng. Biến $x$ là trung tính và không có kết quả rút gọn nào, nên mọi kết quả rút gọn của nó thuộc $S_c$, nhưng $x$ không đóng. Vậy CR3 bị vi phạm tại $x$.
2. CR1 và CR2 đúng với tập rỗng, vì chúng là các phát biểu về các phần tử của tập. CR3 bị vi phạm tại $x$, như trong phần 1. Điều kiện của $\emptyset \to \mathrm{SN}$ đòi hỏi một điều về mỗi $N \in \emptyset$, nên mọi hạng thức thuộc $\emptyset \to \mathrm{SN}$, trong đó có $\Omega$, hạng thức không thuộc SN.
3. Chứng minh CR1 trong @prop:girsn-arrow đặt một biến $x$ vào $R$ để có $M\,x \in S$. Chứng minh của @thm:girsn-girard đặt biến $x_i$ vào $[\![A_i]\!]\rho$ để áp dụng @thm:girsn-adequacy với $N_i = x_i$. Cả hai bước dùng CR3, qua nhận xét sau @def:girsn-candidate.
:::

::: solution exr:girsn-adequacy-trace
Cho $\Gamma = f : X \to X, x : X$. Phép suy dẫn có bảy phán đoán khác nhau: $\Gamma \vdash f : X \to X$, được dùng hai lần, và $\Gamma \vdash x : X$ theo var, $\Gamma \vdash f\,x : X$ và $\Gamma \vdash f\,(f\,x) : X$ theo ${\to}\mathrm{E}$, $f : X \to X \vdash \lambda x.f\,(f\,x) : X \to X$ và $\vdash \lambda f.\lambda x.f\,(f\,x) : (X \to X) \to X \to X$ theo ${\to}\mathrm{I}$, và $\vdash \lambda f.\lambda x.f\,(f\,x) : \mathrm{Nat}$ theo ${\forall}\mathrm{I}$, vì ngữ cảnh rỗng. Cho $R$ là một ứng viên và cho $\rho X = R$. Lấy $F \in R \to R$ và $N \in R$, với $x$ không tự do trong $F$. Ba trường hợp var cho $F$, $N$ và lại $F$. Trường hợp ${\to}\mathrm{E}$ thứ nhất cho $F\,N \in R$, và trường hợp thứ hai cho $F\,(F\,N) \in R$. Điều này đúng với mỗi $N \in R$, nên trường hợp ${\to}\mathrm{I}$ thứ nhất cho $\lambda x.F\,(F\,x) \in R \to R$ theo @lem:girsn-abstraction. Điều này đúng với mỗi $F \in R \to R$, nên trường hợp ${\to}\mathrm{I}$ thứ hai cho $\lambda f.\lambda x.f\,(f\,x) \in (R \to R) \to R \to R$, lại theo bổ đề đó. Trường hợp ${\forall}\mathrm{I}$ lấy mọi ứng viên $R$, và đặt hạng thức vào $\bigcap_{R \in \mathcal{C}} (R \to R) \to R \to R = [\![\mathrm{Nat}]\!]\rho$, tập tại gốc của @fig:girsn-interpretation.
:::

::: solution exr:girsn-predicative
Cho $d(A)$ là số ký hiệu $\forall$ trong $A$. Nếu $C$ không có $\forall$, thì $d(A[X := C]) = d(A) < d(\forall X.A)$, nên phép đệ quy theo $d(A)$, và bên trong đó theo $A$, là có cơ sở. Mỗi tập $\mathrm{Red}_A$ là một ứng viên, bằng quy nạp theo cùng thứ tự. SN là một ứng viên (@prop:girsn-sn-candidate), mũi tên theo @prop:girsn-arrow, và phép giao theo phần 1 của @prop:girsn-forall, vì họ khác rỗng (lấy $C = X$). Cho một phép thế $\theta$ đặt một kiểu không có $\forall$ vào mỗi biến kiểu. Chứng minh bằng quy nạp theo phép suy dẫn của $x_1 : A_1, \dots, x_n : A_n \vdash M : B$ trong Hệ F$_0$: với mọi $\theta$ như vậy và mọi $N_i \in \mathrm{Red}_{A_i\theta}$, $|M|[\vec{x} := \vec{N}] \in \mathrm{Red}_{B\theta}$. Các trường hợp một biến, ${\to}\mathrm{I}$ (với @lem:girsn-abstraction) và ${\to}\mathrm{E}$ như trong @thm:girsn-adequacy. Với một kiểu $\forall X.A$, đổi tên $X$ để nó không xuất hiện trong kiểu $\theta Y$ nào với $Y \ne X$, và cho $\theta_X$ là $\theta$ với $X$ được giữ nguyên; khi đó $(\forall X.A)\theta = \forall X.A\theta_X$. Trong trường hợp ${\forall}\mathrm{I}$, $B = \forall X.A$ với $X$ không tự do trong $A_i$ nào. Với mỗi $C$ không có $\forall$, giả thiết với $\theta[X \mapsto C]$, phép thế này không đổi $A_i\theta$, cho hạng thức thuộc $\mathrm{Red}_{(A\theta_X)[X := C]}$, nên nó thuộc phép giao $\mathrm{Red}_{\forall X.A\theta_X}$. Trong trường hợp ${\forall}\mathrm{E}$, $B = A[X := C]$ với $C$ không có $\forall$, và giả thiết đặt hạng thức vào $\mathrm{Red}_{\forall X.A\theta_X} \subseteq \mathrm{Red}_{(A\theta_X)[X := C\theta]} = \mathrm{Red}_{B\theta}$, vì $C\theta$ không có $\forall$. Lấy $\theta$ là phép thế đồng nhất và $N_i = x_i$, biến này thuộc mỗi ứng viên theo CR3. Khi đó $|M| \in \mathrm{Red}_B \subseteq \mathrm{SN}$, và @lem:girsn-erasure cho $M \in \mathrm{SN}$. Phép giao trong mệnh đề cho $\forall$ chạy trên một họ đánh chỉ số bởi các kiểu không có $\forall$, mỗi tập của họ được định nghĩa trước tập của $\forall X.A$, chứ không chạy trên mọi ứng viên. Vậy mỗi $\mathrm{Red}_A$ được định nghĩa như trong phương pháp của Tait, từ các tập đứng trước nó.
:::

::: solution exr:girsn-monotone
1. Quy nạp theo $A$, cho mọi cặp $\rho$, $\rho'$ như trong phát biểu cùng một lúc. Nếu $A = X$, lần xuất hiện là dương và $\rho X \subseteq \rho' X$. Nếu $A = Y \ne X$, cả hai vế là $\rho Y$. Cho $A = B \to C$ không có lần xuất hiện tự do âm nào của $X$. Khi đó $B$ không có lần xuất hiện dương nào và $C$ không có lần xuất hiện âm nào, nên giả thiết quy nạp cho $[\![B]\!]\rho' \subseteq [\![B]\!]\rho$ và $[\![C]\!]\rho \subseteq [\![C]\!]\rho'$. Cho $M \in [\![B \to C]\!]\rho$ và $N \in [\![B]\!]\rho'$. Khi đó $N \in [\![B]\!]\rho$, nên $M\,N \in [\![C]\!]\rho \subseteq [\![C]\!]\rho'$. Vậy $M \in [\![B \to C]\!]\rho'$. Cho $A = \forall Y.B$, với $Y$ được đổi tên để khác $X$. Với mỗi ứng viên $R$, các phép gán $\rho[Y \mapsto R]$ và $\rho'[Y \mapsto R]$ trùng nhau trừ tại $X$, và giả thiết quy nạp cho $[\![B]\!]\rho[Y \mapsto R] \subseteq [\![B]\!]\rho'[Y \mapsto R]$. Các giao trên $R$ giữ bao hàm thức này. Trường hợp không có lần xuất hiện dương nào là như vậy, với các bao hàm thức đảo chiều; ở đó không thể có $A = X$, vì $X$ là dương trong $X$.
2. Trong $(X \to Y) \to Y$, lần xuất hiện của $X$ là âm trong $X \to Y$, nên nó là dương trong toàn bộ kiểu. Nó vẫn dương dưới $\forall Y$, và phần 1 áp dụng được.
3. Hạng thức $\lambda x.x\,x$ thuộc $\mathrm{N}_0 \to \mathrm{N}_0$ và không thuộc $\mathrm{SN} \to \mathrm{SN}$, theo @exr:girsn-arrow-example. Hạng thức $\lambda x.\lambda y.y$ thuộc $\mathrm{SN} \to \mathrm{SN}$: với $N \in \mathrm{SN}$, một phép rút gọn của $(\lambda x.\lambda y.y)\,N$ rút gọn $N$ trong một số bước và sau đó có thể rút gọn redex đầu, việc này cho hạng thức chuẩn $\lambda y.y$, nên phép rút gọn đó hữu hạn. Nó không thuộc $\mathrm{N}_0 \to \mathrm{N}_0$, vì $x \in \mathrm{N}_0$ và $(\lambda x.\lambda y.y)\,x$ rút gọn về phép trừu tượng hóa $\lambda y.y$. Ở đây $X$ xuất hiện trong $X \to X$ với cả hai dấu.
:::

::: solution exr:girsn-gallier1990
SN chứa mỗi $x\,N_1 \cdots N_k$ với $N_i \in \mathrm{SN}$, vì các phép rút gọn của nó là các phép rút gọn của các $N_i$. Với điều kiện thứ ba, một phép rút gọn của $(\lambda x.P)\,N\,\vec{N}$ hoặc rút gọn redex đầu tại một thời điểm nào đó và đi tiếp từ một kết quả rút gọn của $P[x := N]\,\vec{N}$. Hoặc nó chỉ rút gọn $P$, $N$ và các $N_i$, và mỗi hạng thức này thuộc SN. Vậy không thể có một phép rút gọn vô hạn. Với mũi tên $S \to T$ của các tập bão hòa: một biến $x$ thuộc $S$, nên $M \in S \to T$ cho $M\,x \in T \subseteq \mathrm{SN}$ và $M \in \mathrm{SN}$. Hạng thức $x\,\vec{N}$ áp dụng vào $P \in S \subseteq \mathrm{SN}$ cho $x\,\vec{N}\,P \in T$. Nếu $P[x := N]\,\vec{N} \in S \to T$, thì với $Q \in S$ hạng thức $P[x := N]\,\vec{N}\,Q$ thuộc $T$, nên $(\lambda x.P)\,N\,\vec{N}\,Q \in T$. Mỗi điều kiện được giữ qua các phép giao khác rỗng. Với @lem:girsn-abstraction, nếu $P[x := N] \in T$ với mọi $N \in S$, thì $(\lambda x.P)\,N \in T$ theo điều kiện thứ ba với $k = 0$, vì $N \in \mathrm{SN}$. Với ba sự kiện này thay cho @prop:girsn-arrow, @prop:girsn-forall và @lem:girsn-abstraction, và với $\mathcal{C}$ được thay bằng tập các tập bão hòa, @thm:girsn-adequacy và @thm:girsn-girard vẫn đúng mà không cần thay đổi. Mọi ứng viên $R$ đều bão hòa. Một hạng thức $x\,\vec{N}$ là trung tính, và các kết quả rút gọn của nó có cùng dạng, nên nó thuộc $R$ theo CR3 và một phép quy nạp theo $\sum \nu(N_i)$. Với $(\lambda x.P)\,N\,\vec{N}$ có $P[x := N]\,\vec{N} \in R$ và $N \in \mathrm{SN}$, dùng CR3 và một phép quy nạp theo $\nu(P[x := N]\,\vec{N}) + \nu(N)$. Bước ở đầu cho một hạng thức của $R$, và mọi bước khác cho một hạng thức cùng dạng có kết quả rút gọn ở đầu thuộc $R$ theo CR2 và có độ đo nhỏ hơn. Điều ngược lại sai: tập bão hòa nhỏ nhất chứa $\lambda a.(\lambda b.b)\,a$ không chứa kết quả rút gọn $\lambda a.a$ của nó, nên nó không phải là một ứng viên.
:::
