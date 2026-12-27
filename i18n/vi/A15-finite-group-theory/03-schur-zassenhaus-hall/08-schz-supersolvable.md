---
title: "Dãy chính và nhóm siêu giải được"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/08-schz-supersolvable.md
source_hash: "6e7a5b89"
translator: agent
reviewed_by: ""
---

Các chứng minh của chương này đi lên qua các nhóm con chuẩn tắc tối tiểu. Nếu làm như thế cho đến khi tới $G$, ta được một dãy trong đó mọi thành viên đều chuẩn tắc trong cả nhóm. Dựa vào cỡ của các bước trong dãy, ta phân loại được các nhóm giải được. Nếu mọi bước đều nhỏ nhất có thể, thì các nhóm con tối đại lớn nhất có thể.

## Dãy chính

::: definition def:schz-chief (Dãy chính) {lean="none: không có trong Mathlib"}
Một **dãy chính** của một nhóm hữu hạn $G$ là một dãy $1 = G_0 < G_1 < \dots < G_n = G$ các nhóm con chuẩn tắc của $G$ sao cho không có nhóm con chuẩn tắc nào của $G$ nằm thực sự giữa $G_{i-1}$ và $G_i$. Các thương $G_i/G_{i-1}$ là các *nhân tử chính* của nó.
:::

Vậy $G_i/G_{i-1}$ là một nhóm con chuẩn tắc tối tiểu của $G/G_{i-1}$. Theo @thm:prim-minimal-normal, một nhân tử chính là một tích của các nhóm đơn đẳng cấu với nhau. Trong một nhóm giải được, nó là một $p$-nhóm abel sơ cấp. Mọi dãy các nhóm con chuẩn tắc của $G$ đều làm mịn được thành một dãy chính, vì $G$ hữu hạn. Trong một dãy hợp thành, $G_{i-1}$ chỉ chuẩn tắc trong $G_i$, nên các nhân tử của nó có thể nhỏ hơn. Với $S_4$, một dãy chính là $1 < V_4 < A_4 < S_4$ với các nhân tử $V_4$, $\mathbb{Z}/3$ và $\mathbb{Z}/2$. Một dãy hợp thành có các nhân tử $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/3$ và $\mathbb{Z}/2$. Định lý Jordan-Hölder cũng đúng cho các dãy chính, nên hai dãy chính của $G$ có cùng các nhân tử, sai khác thứ tự và phép đẳng cấu [@huppert1967, Chapter I]. Ta không cần điều này.

## Các nhóm siêu giải được

::: definition def:schz-supersolvable (Nhóm siêu giải được) {lean="none: không có trong Mathlib"}
Một nhóm hữu hạn $G$ là một **nhóm siêu giải được** nếu nó có một dãy $1 = G_0 \le G_1 \le \dots \le G_n = G$ các nhóm con chuẩn tắc của $G$ sao cho mỗi thương $G_i/G_{i-1}$ là cyclic.
:::

Điều kiện mỗi $G_i$ chuẩn tắc trong $G$, chứ không chỉ trong $G_{i+1}$, tạo ra sự khác biệt với các nhóm giải được. Các thương của các nhóm siêu giải được là siêu giải được, với dãy gồm các ảnh của dãy ban đầu.

::: proposition prop:schz-chief-prime (Các nhân tử chính nhỏ) {lean="none: không có trong Mathlib"}
Một nhóm hữu hạn $G$ là siêu giải được khi và chỉ khi mọi nhân tử chính trong mọi dãy chính của $G$ có cấp nguyên tố.
:::

::: proof
Nếu một dãy chính có các nhân tử cấp nguyên tố, thì $G$ siêu giải được theo định nghĩa. Ngược lại, cho $G$ siêu giải được với một dãy $G_0, \dots, G_n$ như trong định nghĩa. Các thương của $G$ là siêu giải được, nên chỉ cần chứng minh rằng một nhóm con chuẩn tắc tối tiểu $N$ của $G$ có cấp nguyên tố. Cho $i$ là chỉ số dưới nhỏ nhất với $N \cap G_i \ne 1$. Nhóm $N \cap G_i$ chuẩn tắc trong $G$, nên nó là $N$, và $N \le G_i$. Vì $N \cap G_{i-1} = 1$, nhóm $N$ đẳng cấu với một nhóm con của $G_i/G_{i-1}$. Vậy $N$ là cyclic. Với một ước nguyên tố $p$ của $|N|$, nhóm con cấp $p$ của $N$ đặc trưng trong $N$. Vậy nó chuẩn tắc trong $G$, và nó là $N$.
:::

Mọi nhóm lũy linh đều siêu giải được. Nó có một dãy tâm, và mỗi nhóm con nằm giữa hai số hạng kề nhau của một dãy tâm đều chuẩn tắc trong $G$. Vậy ta có thể làm mịn dãy này thành các bước cấp nguyên tố. @fig:schz-supersolvable vẽ các lớp nhóm, với một ví dụ cho mỗi khoảng giữa hai lớp.

::: figure fig:schz-supersolvable {fig=a15-schz-supersolvable width=0.9}
Sáu lớp nhóm hữu hạn, lớp này nằm trong lớp kia. Nhóm ghi trong mỗi vành thuộc lớp ấy và không thuộc các lớp nhỏ hơn.
:::

Nhóm $A_4$ không siêu giải được, vì $V_4$ là một nhóm con chuẩn tắc tối tiểu cấp 4. Nó cũng có một nhóm con tối đại chỉ số 4, là nhóm con ổn định của một điểm. Định lý tiếp theo nói rằng hai sự kiện này đi cùng nhau.

## Định lý Huppert

Ta cần hai nhận xét nhỏ. Cho $N$ là một nhóm con chuẩn tắc tối tiểu của $G$, và cho $W \trianglelefteq G$ với $N \cap W = 1$. Khi đó $NW/W \cong N$ là một nhóm con chuẩn tắc tối tiểu của $G/W$. Thật vậy, nếu $X$ chuẩn tắc trong $G$ và $W \le X \le NW$, thì $X = W(N \cap X)$ theo @lem:schz-dedekind, và $N \cap X$ là $1$ hoặc $N$. Nhận xét thứ hai là một bổ đề về các ánh xạ tuyến tính.

::: lemma lem:schz-scalars (Các ánh xạ giao hoán có cấp là ước của $p - 1$) {lean="none: không có trong Mathlib"}
Cho $N$ là một nhóm con chuẩn tắc tối tiểu của $G$ và là một $p$-nhóm abel sơ cấp. Nếu $G/C_G(N)$ là abel và $x^{p-1} = 1$ với mọi phần tử $x$ của nó, thì $|N| = p$.
:::

::: proof
Nhóm $B = G/C_G(N)$ tác động lên không gian vectơ $N$ trên $\mathbb{F}_p$ bằng các ánh xạ tuyến tính giao hoán với nhau. Cho $x \in B$. Đa thức $X^{p-1} - 1$ là tích của các $X - c$ với $c \in \mathbb{F}_p$, $c \ne 0$. Vậy $\prod_c (x - c) = 0$ trên $N$, nên với một $c$ nào đó, $x - c$ không đơn ánh. Do đó $x$ có một giá trị riêng $c \in \mathbb{F}_p$. Không gian riêng của nó được cả $B$ biến thành chính nó, vì các ánh xạ giao hoán. Vậy không gian riêng ấy là một nhóm con chuẩn tắc khác 1 của $G$, và nó là $N$. Do đó mọi $x \in B$ tác động như phép nhân với một vô hướng. Khi đó mọi đường thẳng trong $N$ chuẩn tắc trong $G$, và $N$ là một đường thẳng.
:::

::: theorem thm:schz-huppert (Huppert) {lean="none: không có trong Mathlib"}
Một nhóm hữu hạn là siêu giải được khi và chỉ khi mỗi nhóm con tối đại của nó có chỉ số nguyên tố.
:::

::: proof
*Các nhóm siêu giải được.* Cho $G$ siêu giải được và $M$ là một nhóm con tối đại. Ta quy nạp theo $|G|$. Cho $N$ là một nhóm con chuẩn tắc tối tiểu của $G$. Cấp của nó là một số nguyên tố theo @prop:schz-chief-prime. Nếu $N \le M$, thì $M/N$ là một nhóm con tối đại của nhóm siêu giải được $G/N$, và chỉ số của nó là nguyên tố theo giả thiết quy nạp. Nếu không, thì $G = NM$, và $|G : M| = |N : N \cap M| = |N|$.

*Chiều ngược lại.* Giả sử mỗi nhóm con tối đại của $G$ có chỉ số nguyên tố. Ta quy nạp theo $|G|$, và giả sử $G \ne 1$. Giả thiết đúng cho mọi thương của $G$, nên $G/N$ siêu giải được với mỗi nhóm con chuẩn tắc $N \ne 1$. Nếu $N$ có cấp nguyên tố, thì $G$ cũng siêu giải được. Vậy kế hoạch là tìm một nhóm con chuẩn tắc tối tiểu có cấp nguyên tố. Ta xét số nguyên tố lớn nhất.

*Bước 1.* Cho $p$ là ước nguyên tố lớn nhất của $|G|$, và cho $P$ là một $p$-nhóm con Sylow. Ta khẳng định rằng $P$ chuẩn tắc trong $G$. Nếu không, thì $N_G(P)$ nằm trong một nhóm con tối đại $M$, và $|G : M| = q$ là một số nguyên tố. Ta có $N_M(P) = N_G(P)$. Theo @thm:syl-third, các số $|G : N_G(P)|$ và $|M : N_G(P)|$ đều đồng dư với 1 modulo $p$. Số thứ nhất bằng $q$ lần số thứ hai, nên $q$ đồng dư với 1 modulo $p$. Khi đó $q > p$, trái với cách chọn $p$.

*Bước 2.* Cho $N \le P$ là một nhóm con chuẩn tắc tối tiểu của $G$. Theo @lem:pgrp-basic, $N \cap Z(P) \ne 1$. Nhóm $N \cap Z(P)$ chuẩn tắc trong $G$, nên $N \le Z(P)$. Ta chứng minh $|N| = p$. Cho $\Phi = \Phi(P)$. Nó đặc trưng trong $P$, nên nó chuẩn tắc trong $G$.

*Trường hợp A: $N \le \Phi$.* Nhóm $G/\Phi$ siêu giải được theo giả thiết quy nạp. Vậy có các nhóm con chuẩn tắc $\Phi = P_0 < P_1 < \dots < P_r = P$ của $G$ với $|P_i/P_{i-1}| = p$. Nhóm $G$ tác động lên mỗi $P_i/P_{i-1}$ bằng phép liên hợp. Cho $K$ là nhóm con gồm các phần tử tác động như phép đồng nhất trên tất cả các thương ấy. Nhóm tự đẳng cấu của một nhóm cấp $p$ là cyclic cấp $p - 1$. Vậy $G/K$ là abel, và $x^{p-1} = 1$ với mọi phần tử $x$ của nó. Ta khẳng định rằng mọi phần tử của $K$ giao hoán với mọi phần tử của $N$. Khi đó @lem:schz-scalars cho $|N| = p$.

Mỗi phần tử của $K$ là tích của hai lũy thừa của nó, một lũy thừa có cấp là lũy thừa của $p$ và một lũy thừa có cấp nguyên tố cùng nhau với $p$. Phần tử thứ nhất nằm trong $P$, nên nó giao hoán với mọi phần tử của $N \le Z(P)$. Cho $x$ là phần tử thứ hai. Trên không gian vectơ $P/\Phi$, nó tác động như một ánh xạ tuyến tính thỏa mãn $(x - 1)^r = 0$. Do đó $x^{p^s} - 1 = (x - 1)^{p^s} = 0$ trên $P/\Phi$ nếu $p^s \ge r$. Cấp của $x$ nguyên tố cùng nhau với $p$, nên $x$ tác động như phép đồng nhất trên $P/\Phi$. Theo @thm:pgrp-coprime-automorphism, $x$ giao hoán với mọi phần tử của $P$, do đó với mọi phần tử của $N$.

*Trường hợp B: $N \not\le \Phi$.* Khi đó $N \cap \Phi = 1$. Trong tác động lên $P/\Phi$ bằng phép liên hợp, $P$ giữ cố định mọi phần tử, vì $P/\Phi$ là abel. Vậy $P/\Phi$ là một biểu diễn của $G/P$ trên $\mathbb{F}_p$. Cấp của $G/P$ nguyên tố cùng nhau với $p$. Theo định lý Maschke, @thm:msk-maschke, không gian con $N\Phi/\Phi$ có một phần bù bất biến $W/\Phi$. Vậy $W$ chuẩn tắc trong $G$ với $NW = P$ và $N\Phi \cap W = \Phi$. Do đó $N \cap W \le N \cap \Phi = 1$.

Nếu $W \ne 1$, thì $G/W$ siêu giải được theo giả thiết quy nạp, và $N \cong NW/W$ là một trong các nhóm con chuẩn tắc tối tiểu của nó. Vậy $|N| = p$.

Cho $W = 1$, nên $P = N$. Nếu $G = N$, thì $G$ là abel và là nhóm đơn, nên cấp của nó là $p$. Nếu không, cho $R/N$ là một nhóm con chuẩn tắc tối tiểu của nhóm siêu giải được $G/N$. Cấp của nó là một số nguyên tố $r$, và $r \ne p$ vì $N$ là một nhóm con Sylow của $G$. Cho $R_0$ là một $r$-nhóm con Sylow của $R$, nên $R = NR_0$. Nếu $R_0$ chuẩn tắc trong $G$, thì $G/R_0$ siêu giải được và có nhóm con chuẩn tắc tối tiểu $NR_0/R_0 \cong N$, nên $|N| = p$. Nếu không, thì $N_G(R_0)$ nằm trong một nhóm con tối đại $M$. Lập luận Frattini cho $G = R\,N_G(R_0) = N\,N_G(R_0) = NM$. Nhóm $N \cap M$ được chuẩn hóa bởi $M$ và bởi nhóm abel $N$. Vậy nó chuẩn tắc trong $G$, và nó không phải là $N$. Do đó $N \cap M = 1$, và $|N| = |G : M|$ là một số nguyên tố.
:::

::: example ex:schz-huppert (Các nhóm con tối đại của $S_4$)
Các nhóm con tối đại của $S_4$ là $A_4$ chỉ số 2, ba nhóm $D_4$ chỉ số 3 và bốn nhóm $S_3$ chỉ số 4. Bốn nhóm cuối cùng cho thấy $S_4$ không siêu giải được. Trong $S_3 \times D_5$, các nhóm con $1 < \mathbb{Z}/3 < \mathbb{Z}/15$ chuẩn tắc, và thương $\mathbb{Z}/2 \times \mathbb{Z}/2$ là abel. Vậy $S_3 \times D_5$ siêu giải được, và các nhóm con tối đại của nó có các chỉ số 2, 3 và 5.
:::

::: check chk:schz-supersolvable
1. Tìm một dãy chính của $\mathrm{SL}_2(3)$. Nhóm này có siêu giải được không?
2. Chứng minh rằng mọi nhóm cấp $pq$ với các số nguyên tố $p < q$ đều siêu giải được.
3. Cho $G$ siêu giải được, và cho $p$ là ước nguyên tố lớn nhất của $|G|$. Chứng minh rằng $G$ có một nhóm con chuẩn tắc cấp $p$.
:::
