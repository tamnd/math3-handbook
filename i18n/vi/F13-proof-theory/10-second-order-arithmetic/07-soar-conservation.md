---
title: "Thêm tập hợp mà không mất gì"
source: content/F13-proof-theory/10-second-order-arithmetic/07-soar-conservation.md
source_hash: "ff2a4ac8"
translator: agent
reviewed_by: ""
---

Lý thuyết $\mathsf{ACA}_0$ nói được về các số thực và các cây vô hạn, còn $\mathsf{PA}$ thì không. Vì vậy $\mathsf{ACA}_0$ trông mạnh hơn nhiều. Nó có biết nhiều hơn về các số không? Lấy một câu không có tập hợp, chẳng hạn một khẳng định về các số nguyên tố. Có thể $\mathsf{ACA}_0$ chứng minh được câu ấy bằng một đường vòng qua các tập hợp, còn $\mathsf{PA}$ không chứng minh được.

Điều này không thể xảy ra. Lý do là một phép dựng dài vài dòng: ta có thể thêm các tập hợp vào một mô hình cho trước của $\mathsf{PA}$ và giữ nguyên các số của mô hình ấy.

## Thêm các tập định nghĩa được

Bây giờ ta cần các mô hình $(M, \mathcal{S})$ có thể chứa các số không chuẩn. Cho $M$ là một cấu trúc của ngôn ngữ số học $\mathcal{L}_A$. Một tập con của $M$ là *định nghĩa được* nếu có một công thức $D(x)$ của $\mathcal{L}_A$ định nghĩa nó, trong đó $D$ có thể chứa các phần tử của $M$ làm tham số. Tập con ấy là *$\Delta_1$-định nghĩa được* nếu cả một công thức $\Sigma_1$ lẫn một công thức $\Pi_1$ đều định nghĩa nó theo cách này.

::: lemma lem:soar-definable-sets (Thêm các tập định nghĩa được) {lean="none: Mathlib không có các mảnh của số học và không có các lý thuyết về số và tập hợp"}

1. Nếu $M$ là một mô hình của $\mathsf{I}\Sigma_1$ và $\mathcal{S}$ là họ các tập con $\Delta_1$-định nghĩa được của nó thì $(M, \mathcal{S})$ là một mô hình của $\mathsf{RCA}_0$.
2. Nếu $M$ là một mô hình của $\mathsf{PA}$ và $\mathcal{S}$ là họ các tập con định nghĩa được của nó thì $(M, \mathcal{S})$ là một mô hình của $\mathsf{ACA}_0$.
3. Cho $(M, U)$ là một mô hình của $\mathsf{PA}(X)$ (@def:gent-pax), trong đó tập $U \subseteq M$ là nghĩa của ký hiệu $X$. Cho $\mathcal{S}$ là họ mọi tập con mà các công thức của $\mathcal{L}_A(X)$ định nghĩa trong $(M, U)$, với các tham số lấy từ $M$. Khi đó $U \in \mathcal{S}$, và $(M, \mathcal{S})$ là một mô hình của $\mathsf{ACA}_0$.
:::

@fig:soar-conservation cho thấy phần 2.

::: figure fig:soar-conservation {fig=f13-soar-conservation width=0.9}
Một mô hình của $\mathsf{PA}$ và các tập mà ta thêm vào. Các số của mô hình vẫn giữ nguyên: trước hết là các số chuẩn, sau đó là các số không chuẩn. Mỗi công thức có một biến tự do, và có thể có các số của mô hình làm tham số, cho ta một tập. Trong hình, $c$ là một số chẵn không chuẩn. Tập các số chuẩn, ở hàng cuối, không thuộc họ này.
:::

::: example ex:soar-cut (Một tập mà ta không có được)
Cho $M$ là một mô hình của $\mathsf{PA}$ có các số không chuẩn. Các số chuẩn $0, 1, 2, \dots$ là một tập con $N$ của $M$. Tập $N$ có thuộc họ $\mathcal{S}$ không? Tập này chứa 0, và cùng với $n$ nó chứa $n + 1$. Nếu có một công thức $D(x)$ định nghĩa $N$ thì tiên đề quy nạp cho $D$, vốn đúng trong $M$, sẽ cho ta $N = M$. Vậy $N \notin \mathcal{S}$. Nếu ta thêm $N$ vào thì tiên đề quy nạp sẽ trở thành sai. Vì vậy ta thêm các tập định nghĩa được và không thêm gì hơn.
:::

::: proof {of=lem:soar-definable-sets}
Ta lập luận về các mô hình. Trong mỗi phần, $M$ là một mô hình của $\mathsf{Q}$. Vậy có hai điều phải kiểm tra: tiên đề nội hàm, và quy nạp cho các công thức có tham số từ $\mathcal{S}$.

*Phần 2 và 3.* Cho $A(n)$ là một công thức số học có các tham số từ $M$ và các tham số tập hợp $Z_1, \dots, Z_r \in \mathcal{S}$. Cho $D_i$ là một công thức định nghĩa $Z_i$. Thay mỗi công thức nguyên tử $t \in Z_i$ trong $A(n)$ bằng $D_i(t)$. Kết quả $A^*(n)$ là một công thức của $\mathcal{L}_A$, hoặc của $\mathcal{L}_A(X)$ trong phần 3. Ví dụ, cho $Z$ là tập các số nguyên tố của $M$. Khi đó $\exists y \, ( y \in Z \wedge n = y + y )$ trở thành $\exists y \, ( D(y) \wedge n = y + y )$, trong đó $D(y)$ nói “$y$ là một số nguyên tố”. Công thức $A^*(n)$ đúng với cùng những $n \in M$ như $A(n)$. Vậy tập $\{ n : A(n) \}$ thuộc $\mathcal{S}$, và đây chính là tiên đề nội hàm. Quy nạp cho $A$ cũng là quy nạp cho $A^*$, và đây là một tiên đề của $\mathsf{PA}$ hoặc $\mathsf{PA}(X)$. Trong phần 3, công thức $X(x)$ định nghĩa $U$.

*Phần 1.* Ta dùng cùng phép thay ấy, nhưng bây giờ ta phải theo dõi lớp của công thức. Ta khẳng định: mỗi công thức *bị chặn* $\theta$ của $\mathcal{L}_2$ có tham số từ $M$ và $\mathcal{S}$ tương đương trong $M$ với một công thức $\Sigma_1$ và cũng tương đương với một công thức $\Pi_1$ của $\mathcal{L}_A$. Ta chứng minh bằng quy nạp theo $\theta$.

- Một công thức nguyên tử không có tập hợp là công thức bị chặn, nên nó thuộc cả hai lớp. Đối với $t \in Z$, lấy hai công thức định nghĩa $Z$.
- Đối với $\neg \theta$, lấy phủ định của hai công thức của $\theta$. Việc này đổi chỗ hai lớp.
- Đối với $\theta \wedge \theta'$ và $\theta \vee \theta'$, đưa các lượng từ ra phía trước.
- Xét công thức $\forall x \le t \, \theta$. Ta có ngay công thức $\Pi_1$, vì $\forall x \le t$ là thêm một lượng từ với mọi. Đối với công thức $\Sigma_1$, lượng từ $\forall x \le t$ đứng trước một công thức $\Sigma_1$. Ở đây ta cần lược đồ thu thập: $M$ thỏa mãn $\mathsf{B}\Sigma_1$ theo @thm:frag-collection, và do đó @lem:frag-bounded cho ta một công thức $\Sigma_1$. Trường hợp $\exists x \le t \, \theta$ suy ra bằng cách lấy phủ định.

Vậy trong $M$, mỗi công thức $\Sigma^0_1$ có tham số từ $\mathcal{S}$ tương đương với một công thức $\Sigma_1$, và mỗi công thức $\Pi^0_1$ tương đương với một công thức $\Pi_1$. Do đó quy nạp cho các công thức $\Sigma^0_1$ là đúng. Nếu một công thức $\Sigma^0_1$ và một công thức $\Pi^0_1$ có cùng giá trị chân lý với mọi $n$ thì chúng định nghĩa một tập $\Delta_1$-định nghĩa được. Vậy tiên đề nội hàm đệ quy là đúng.
:::

## Hai định lý

::: theorem thm:soar-rca-conservative (RCA₀ và IΣ₁) {lean="none: Mathlib không có các mảnh của số học và không có các lý thuyết về số và tập hợp"}
Cho $A$ là một câu của $\mathcal{L}_A$. Khi đó $\mathsf{RCA}_0 \vdash A$ khi và chỉ khi $\mathsf{I}\Sigma_1 \vdash A$.
:::

::: proof
Nếu $\mathsf{I}\Sigma_1$ chứng minh $A$ thì $\mathsf{RCA}_0$ cũng chứng minh $A$, vì nó có các tiên đề của $\mathsf{I}\Sigma_1$. Bây giờ giả sử $\mathsf{I}\Sigma_1$ không chứng minh $A$. Theo định lý đầy đủ, $\mathsf{I}\Sigma_1$ có một mô hình $M$ mà trong đó $A$ sai. Thêm các tập $\Delta_1$-định nghĩa được vào. Theo phần 1 của @lem:soar-definable-sets, ta được một mô hình $(M, \mathcal{S})$ của $\mathsf{RCA}_0$. Câu $A$ chỉ nói về $M$, nên nó vẫn sai. Vậy $\mathsf{RCA}_0$ không chứng minh $A$.
:::

::: theorem thm:soar-aca-conservative (ACA₀ và PA) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}

1. Cho $A$ là một câu của $\mathcal{L}_A$. Khi đó $\mathsf{ACA}_0 \vdash A$ khi và chỉ khi $\mathsf{PA} \vdash A$.
2. Cho $A(X)$ là một công thức của $\mathcal{L}_2$ có biến tập hợp tự do $X$, không có biến tập hợp nào khác, dù tự do hay bị ràng buộc, và không có biến tự do nào dành cho số. Khi đó $\mathsf{ACA}_0 \vdash A(X)$ khi và chỉ khi $\mathsf{PA}(X) \vdash A(X)$. Ở đây $t \in X$ và $X(t)$ là hai cách viết của cùng một công thức nguyên tử.
:::

::: proof
*Phần 1.* Lý thuyết $\mathsf{ACA}_0$ có quy nạp cho mỗi công thức số học, nên nó chứng minh mọi tiên đề của $\mathsf{PA}$ và mọi hệ quả của chúng. Nếu $\mathsf{PA}$ không chứng minh $A$, lấy một mô hình $M$ của $\mathsf{PA}$ mà trong đó $A$ sai. Theo phần 2 của bổ đề, $M$ cùng với các tập con định nghĩa được của nó là một mô hình của $\mathsf{ACA}_0$. Câu $A$ chỉ nói về $M$, nên nó vẫn sai.

*Phần 2.* Lý thuyết $\mathsf{ACA}_0$ chứng minh quy nạp cho mọi công thức số học có tham số $X$, nên nó chứng minh các tiên đề của $\mathsf{PA}(X)$. Bây giờ giả sử $\mathsf{PA}(X)$ không chứng minh $A(X)$. Khi đó có một mô hình $(M, U)$ của $\mathsf{PA}(X)$ mà trong đó $A(X)$ sai. Phần 3 của bổ đề cho ta một mô hình $(M, \mathcal{S})$ của $\mathsf{ACA}_0$ với $U \in \mathcal{S}$. Nếu biến tự do $X$ có giá trị $U$ thì $A(X)$ sai trong mô hình này. Vậy $\mathsf{ACA}_0$ không chứng minh $A(X)$.
:::

Các định lý này áp dụng được cho những câu nào? Trong @thm:soar-rca-conservative và trong phần 1 của @thm:soar-aca-conservative: *mọi* câu không có biến tập hợp, dù tự do hay bị ràng buộc. Có bao nhiêu lượng từ trên các số là điều không quan trọng, nên kết quả này mạnh hơn một định lý chỉ nói về các câu $\Pi_2$. Nhưng chúng không áp dụng được cho một câu có nhắc đến một tập hợp, chẳng hạn “mỗi dãy không giảm bị chặn trên có một giới hạn”. Lý thuyết $\mathsf{PA}$ thậm chí không viết được câu này.

Có ngay hai hệ quả. Lý thuyết $\mathsf{ACA}_0$ không chứng minh $\mathrm{Con}_{\mathsf{PA}}$, vì $\mathsf{PA}$ không chứng minh câu ấy. Và $\mathsf{RCA}_0$ không chứng minh quy nạp cho mọi công thức $\Sigma^0_2$, như ta đã nói ở @sec:soar-omega-models. Thật vậy, $\mathsf{I}\Sigma_1$ không chứng minh mọi tiên đề của $\mathsf{I}\Sigma_2$ (@thm:frag-consistency), và các tiên đề này là những câu không có biến tập hợp. Mọi ω-mô hình đều thỏa mãn các câu ấy. Vậy không ω-mô hình nào có thể cho ta thấy khoảng cách này.

## Số thứ tự của ACA₀

Chương 4 đo $\mathsf{PA}$ bằng số thứ tự $\varepsilon_0$. Số thứ tự của $\mathsf{ACA}_0$ là gì? Ta muốn nói: “nó chứng minh những gì $\mathsf{PA}$ chứng minh, nên nó có cùng số thứ tự”. Nhưng nói vậy là quá vội. Theo @def:gent-proof-theoretic-ordinal, số thứ tự ấy nói về các chứng minh của công thức $\mathrm{TI}_\sqsubset(X)$, công thức này nói rằng quy nạp dọc theo thứ tự $\sqsubset$ đúng cho tập $X$. Công thức này có một biến tập hợp. Vì vậy phần 1 của @thm:soar-aca-conservative không nói gì về nó. Ta cần phần 2.

::: corollary cor:soar-aca-ordinal (Số thứ tự của ACA₀) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Số thứ tự chứng minh của $\mathsf{ACA}_0$ là $\varepsilon_0$.
:::

::: proof
Định nghĩa nói về các lý thuyết trong ngôn ngữ $\mathcal{L}_A(X)$. Vì vậy, gọi $T$ là tập mọi câu $A(X)$ của $\mathcal{L}_A(X)$ sao cho $\mathsf{ACA}_0 \vdash A(X)$, trong đó $X$ là một biến tập hợp tự do. Số thứ tự của $\mathsf{ACA}_0$ có nghĩa là số thứ tự của $T$. Theo phần 2 của @thm:soar-aca-conservative, $T$ là tập mọi định lý của $\mathsf{PA}(X)$. Vậy $T$ chứa các tiên đề của $\mathsf{PA}(X)$, các định lý của $T$ đúng trong $(\mathbb{N}, U)$ với mỗi $U \subseteq \mathbb{N}$, và số thứ tự của $T$ là số thứ tự của $\mathsf{PA}(X)$. Theo @cor:gent-ordinal-of-pa, số này là $\varepsilon_0$.
:::

Một công thức $A(X)$ có một biến tập hợp tự do chứng minh được khi và chỉ khi $\forall X \, A(X)$ chứng minh được. Vậy $\mathsf{ACA}_0$ không chứng minh câu “mỗi tập đều thỏa mãn quy nạp đến $\varepsilon_0$”.

::: check chk:soar-conservation

1. Có áp dụng được @thm:soar-rca-conservative cho câu $\forall X \, \exists Y \, \forall n \, ( n \in Y \leftrightarrow n \notin X )$ không?
2. Phần 1 của @lem:soar-definable-sets cần lược đồ thu thập. Phần 2 và phần 3 cần lược đồ này ở đâu?
3. Một người bạn chứng minh bằng $\mathsf{ACA}_0$ rằng một chương trình nào đó dừng trên mỗi đầu vào. Lý thuyết $\mathsf{PA}$ có chứng minh được điều đó không?
:::
